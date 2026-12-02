---
name: patch-audit
description: >
  Ingests or upgrades one named kernel patch — adds a commit or series, swaps a revision, and verifies provenance, symbol existence, and that it applies cleanly. Use when given a specific patch, commit, or series to bring into the tree, or to audit an existing entry. For the periodic all-source sweep, use patch-sweep instead.
---

> Targets **`sleepy-rc/`** unless a step says otherwise (see `CLAUDE.md` → Two packages).

# Patch Audit & Ingestion

Never scrape `lore.kernel.org` — its anti-bot protection blocks agents.

## Reference tree

All apply-checks and symbol greps target the **base tree**: a `git worktree` of
`repos/linux-next` checked out at the PKGBUILD's `_srctag` (read it from
`sleepy-rc/PKGBUILD` — it moves with every bump).
Create one with

```bash
git -C repos/linux-next worktree add --detach "$PWD/repos/_ref" <git-base-tag>
```

Keep worktrees under `repos/` — never in `/tmp`. Pass an **absolute path** (`$PWD/repos/_ref`) because `git -C` changes CWD into `repos/linux-next`, and pass a real git ref (`_srctag` `linux-7.3` maps to tag `v7.3`; `next-YYYYMMDD` maps to `next-YYYYMMDD`). Remove temporary worktrees with `git -C repos/linux-next worktree remove --force "$PWD/repos/_ref"` when done. Remember that a worktree which already has the series applied is the *wrong* tree for a forward check: use a fresh one, or `git checkout -- . && git clean -fdq` first.

## Source access

Per-source fetch commands, archive workarounds, and extraction gotchas:
see [`references/sources.md`](references/sources.md).

## Step-by-Step Ingestion & Validation Workflow

Run these in order. Copy the commands exactly — do not improvise.

1. **Verify Target Hardware**: Confirm candidate patch targets a hardware
   component in `CLAUDE.md`'s target table (Zen 4, RDNA 4 / `gfx1201` /
   `DCN401` / `SMU 14.0.3` (`smu_v14_0_2`, not `smu_v14_0_0`), Realtek RTL8125,
   Phison E16, `scx_cake`, `lru_cast`, `NAP`). Reject all non-target hardware
   (`i915`, `xe`, `nouveau`, Intel WiFi, Bluetooth, laptop audio).

2. **Check Symbol Presence**:
   ```bash
   rg "<unique_symbol>" <base-tree>/drivers/gpu/drm/amd/
   ```
   Run this for EVERY function/macro the patch references. If any symbol is
   absent from the clean base tree, the patch depends on staging infrastructure
   and must be DROPPED (see the agd5f staging lesson in `LESSONS.md`). **Cover
   struct members too**: a patch can apply cleanly yet not compile when it
   references a `struct` field added by an uncarried prerequisite series. For
   every `->field` / `.member` the patch touches, search that member name in the
   clean tree's `.h`/`.c` with `rg -n` (`rg -n "<member>" <base-tree>/...`).
   Absent member → DROP and defer to the next version move; do not backport a
   prerequisite series during a bump.

3. **Forward apply check** — patch must pass **both** `git apply --check` and
   GNU `patch -p1 --forward --dry-run` against the clean base tree (note absolute
   paths because `git -C` changes CWD):
   ```bash
   git -C <base-tree> apply --check "$PWD/<patch>"
   (cd <base-tree> && patch -p1 --forward --dry-run) < "$PWD/<patch>"
   ```
   - Clean (`exit 0`, no output / no `Skipping patch` / no `Reversed`) → proceed.
   - Error output = context shifted or prereqs missing (or malformed hunk/header —
     fix or regenerate from source, never silently force it).
   - `git apply --check` can PASS where GNU `patch -p1 --forward` REJECTS the
     same patch (ambiguous context or absent file); conversely, stripped trailing
     context/headers can make `git apply` reject what `patch` tolerates. Always
     check **both** and capture real exit codes directly, never via `| head`.

4. **Already-applied / duplicate check** — confirm it is NOT already in the base:
   ```bash
   git -C <base-tree> apply --check -R "$PWD/<patch>"
   ```
   **Reverse-apply is only a fast pre-screen, never authoritative:**
   - If reverse-check succeeds cleanly on a recent patch, verify with `git log` /
     changed-line compare — if already merged, DROP and report why.
   - If reverse-check fails on an older commit whose surrounding context shifted,
     that does **not** prove the change is unmerged — verify by searching for
     the distinctive function/symbol (`rg -n`) and checking `base + 1` symbol
     counts.

5. **Number Assignment**: The prefix MUST match the category. Copy the file in
   with the next unused number:
   | Prefix | Category |
   |--------|----------|
   | `00xx` | Local / hand-selected (0001–0049) or EDID/display ML (0050–0099) |
   | `01xx` | CachyOS branch squashes (0101–0113; carried set in `patch-cachy-branches`) |
   | `09xx` | amdgpu VM update context / PRT explicit-sync (Natalie Vock) — `sleepy-next/` preview only, applied before the GPU carries |
   | `10xx` | GPU core (GFX12, GMC, SDMA, PSP, TTM, TLB) |
   | `11xx` | AMD Display (DCN4/DCN401, FRL, colorops) |
   | `12xx` | AMD Power Management (amd-pstate, CPPC) |
   | `13xx` | GPU core follow-ups (KFD SMI/VM, CS validation; opened 2026-10-21 when `10xx` filled) |
   | `20xx` | Block / I/O (bfq, mq-deadline, zram, io_uring) |
   | `21xx` | Memory management (zstd, `lru_cast` / CAST, MGLRU, gup batching, zswap) |
   | `22xx` | CPU idle (NAP governor) |
   | `23xx` | Build system / kbuild (the build-speedup series) |
   | `24xx` | Core scheduler, non-CachyOS (`sched_ext`; BORE retired) |
   | `25xx` | x86 / arch core |
   | `26xx` | Time / timers — reserved |
   | `27xx` | zswap request stack — `sleepy-next/` preview only |
   | `28xx` | Memory management follow-ups (swap, memcontrol, truncation) — opened when `21xx` filled |
   | `29xx` | VFS / core filesystem (initramfs pinning, fs_struct) |
   | `30xx` | Platform, USB and hwmon (PROM21 chipset temperature) |
   | `90xx` | agd5f staging + userq lifecycle backports |
   | `91xx` | Retry-fault handling v4 (agd5f staging) |
   | `92xx` | salkim userq lifecycle series — `sleepy-next/` preview only (VA-batch block replaced by `09xx` PRT) |
   | `93xx` | Local fixups to carried series (e.g. PRT v2 fixups) — `sleepy-next/` preview only, applied last |

   A new category gets a new range; add it to this table when you create one.
   ```bash
   cp <source.patch> patches/<range>/NNNN-short-description.patch
   ```

6. **Document Provenance**: Update `PATCH_SOURCES.md` **BEFORE** modifying
   `PKGBUILD`. Include file name, author, subject, and source URL or commit
   hash. A patch that is in `PKGBUILD` but not in `PATCH_SOURCES.md` is a
   provenance failure. Write the entry in Google doc style — see
   `.claude/style-guides/google-docguide/`.

7. **Update PKGBUILD & Checksums**: Add the patch to the `source=()` array in
   `PKGBUILD` in the correct numeric order (entry is
   `patches/<range>/NNNN-....patch`), then:
   ```bash
   updpkgsums
   ```
   Checksums must match 1:1 — forgetting `updpkgsums` makes makepkg refuse to
   build. `updpkgsums` also recreates the gitignored root symlinks makepkg needs
   to resolve folder-stored patches. After this, hand off to the `kernel-build`
   skill.

---

## Auditing the whole series (is every patch still needed + clean?)

Run this after a base bump or before a release (also do not invoke `agy` as a
default auditor, reviewer, or fallback — AGY is opt-in only):

```bash
python3 .claude/skills/kernel-build/scripts/audit_series.py
```

(Run it from the repository root — pass `--pkg sleepy-next` for the preview
series.)

See the `kernel-build` skill for what it does and what its exit codes mean. It
applies the series cumulatively in order and flags `FAILED`, `Skipping patch`,
and `Reversed`.

- **`Skipping patch` / `Reversed`** = already in the base → drop it (a skipped
  patch is inert, not a success).
- **`FAILED`** = needs rebasing or dropping; check whether the base superseded
  it.
- **`ok` does not mean the patch is wanted.** See "Dead carries" below.

Each invocation uses its own unique scratch worktree under `repos/` unless you
pass an unused `--worktree repos/<name>`, and removes only the worktree it
created.

### Dead carries — the failure mode the audit cannot see

When upstream absorbs a patch we still carry, the audit reports **`ok`**. It is
not measuring whether the patch does anything — only whether the hunk applies.
If the hunk's *context anchor* survives (the lines preceding the change are
still there), `git apply` finds a valid anchor and inserts a **second copy**
instead of failing.

`9007` did exactly this: rc4 already had the `DB_RING_CONTROL` block, and our
copy re-inserted it, so `gfx_v12_0_gfx_init()` programmed the register twice.

**Detect it by counting, not by applying.** After a rebase, for each patch take
the distinctive symbol or register it is named after and count its occurrences
in the series tree against the base. The expected count is `base + 1`; a
duplicate reads `base + 2`. Automated detection was attempted four ways and
**all four failed** (reverse-apply: false negatives; content-presence: false
negatives from context lines inside the added block *and* false positives from
generic lines; count-based: false positives when a patch legitimately adds the
same line twice; sliding-window: false positives on every inserted block).
Grep checks should use `rg` (`rg -n <symbol> <base-tree>`).

**Rebasing a large subsystem patch (`lru_cast`, formerly `lru_marie`)**: see
[`references/marie-rebase.md`](references/marie-rebase.md) — never hand-edit
hunk headers; regenerate changed host sections with `diff -u`.

## Replacing / upgrading an existing patch

Local patches (`00xx`) and carried series can be updated in place (same number,
filename, and `source=()` slot). Run from the target package directory (`sleepy-rc/`
or `sleepy-next/`):

```bash
# 1. Overwrite the patch file in place:
cp ~/Downloads/<new-revision>.patch patches/<range>/NNNN-short-description.patch

# 2. Recompute checksums (always required after any patch edit):
updpkgsums

# 3. Re-validate against the clean reference tree (absolute path under git -C):
git -C ../repos/_ref apply --check "$PWD/patches/<range>/NNNN-short-description.patch"

# 4. Re-validate cumulative apply + full prepare():
python3 ../.claude/skills/kernel-build/scripts/audit_series.py --pkg sleepy-rc
rm -rf src && makepkg -o
```

Then update the `PATCH_SOURCES.md` entry: note the new version and date (for example, `0004` ... **v4** (2026-08-02): ...) and what changed.
