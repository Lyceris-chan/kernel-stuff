---
name: patch-audit
description: >
  Ingests or upgrades one named kernel patch — adds a commit or series, swaps a revision, and verifies provenance, symbol existence, and that it applies cleanly. Use when given a specific patch, commit, or series to bring into the tree, or to audit an existing entry. For the periodic all-source sweep, use patch-sweep instead.
---

> Targets **`sleepy-rc/`** unless stated otherwise (`CLAUDE.md` → Two packages).

# Patch Audit & Ingestion

## Reference tree

Run apply checks and symbol greps against a clean detached worktree of
`repos/linux-next` at the PKGBUILD `_srctag` (`linux-7.3` → `v7.3`,
`next-YYYYMMDD` → `next-YYYYMMDD`; keep worktrees under `repos/`, never `/tmp`):

```bash
git -C repos/linux-next worktree add --detach "$PWD/repos/_ref" <git-base-tag>
# Remove when done:
git -C repos/linux-next worktree remove --force "$PWD/repos/_ref"
```

Pass absolute `$PWD/...` paths because `git -C` changes CWD. A tree that
already has the series applied is the wrong target for a forward check (reset
with `git checkout -- . && git clean -fdq` or use a fresh worktree).

## Source access

For upstream repo URLs, fetch/search commands, mailing-list/lore extraction, and
GitLab REST/GraphQL access (never scrape `lore.kernel.org` web UI), see
[`../patch-sweep/references/sources.md`](../patch-sweep/references/sources.md).

## Ingestion & validation workflow

1. **Verify target hardware**: Confirm the patch targets hardware in `CLAUDE.md` →
   Target hardware. Reject non-target hardware (`i915`, `xe`, `nouveau`, WiFi,
   Bluetooth, laptop audio).
2. **Check symbol & dependency presence**:
   ```bash
   rg -n "<symbol_or_member>" <base-tree>/drivers/gpu/drm/amd/
   ```
   Check **every** referenced function, macro, and `->field`/`.member` in the
   clean base `.h`/`.c` files. Absent symbols/members (or missing `amdgpu_dm`
   split files like `amdgpu_dm_connector.c` / `amdgpu_dm_freesync.c`) mean the
   patch targets staging/newer code — DROP and defer; do not backport a
   prerequisite series during a bump. If context depends on an earlier carried
   backport (e.g., `1152` after `1151`), number it **after** that dependency
   and test sequentially.
3. **Forward apply check** — must pass **both** (capture real exit status,
   never through `| head`):
   ```bash
   git -C <base-tree> apply --check "$PWD/<patch>"
   (cd <base-tree> && patch -p1 --forward --dry-run) < "$PWD/<patch>"
   ```
   `exit 0` with no `Skipping patch` / `Reversed` → proceed. `git apply --check`
   and GNU `patch` disagree on ambiguous context, missing files, or stripped
   headers — always run both.
4. **Already-applied / duplicate check**:
   ```bash
   git -C <base-tree> apply --check -R "$PWD/<patch>"
   ```
   Reverse-apply is only a fast hint: confirm recent hits with `git log` /
   diff compare; if it fails on older commits, search distinctive symbols (`rg -n`)
   and check `base + 1` counts before assuming unmerged.
5. **Number assignment**: Match the category prefix and use the next unused number
   (add a new range row here if creating one):
   | Prefix | Category |
   |--------|----------|
   | `00xx` | Local / hand-selected (0001–0049) or EDID/display ML (0050–0099) |
   | `01xx` | CachyOS branch squashes (0101–0113; carried set in `patch-cachy-branches`) |
   | `09xx` | amdgpu VM update context / PRT explicit-sync (Natalie Vock) — `sleepy-next/` preview only, applied before the GPU carries |
   | `10xx` | GPU core (GFX12, GMC, SDMA, PSP, TTM, TLB) |
   | `11xx` | AMD Display (DCN4/DCN401, FRL, colorops) |
   | `12xx` | AMD Power Management (amd-pstate, CPPC) |
   | `13xx` | GPU core follow-ups (KFD SMI/VM/ioctl validation, CS validation; opened 2026-10-21 when `10xx` filled; **1300–1399 full as of 2026-12-18** — open a new hundred-block + row for further GPU-core follow-ups; vacated numbers stay gaps, do not reuse) |
   | `14xx` | AMD display follow-ups (VRR flip tracking, color LUT, HDMI RGB range, MST/DSC/DMCUB, EDID, vblank; opened 2026-12-14 when `11xx` filled) |
   | `15xx` | GPU core follow-ups II (amdkfd, SDMA firmware, debugger; opened 2026-12-23 when `13xx` was full) |
   | `19xx` | Block / I/O follow-ups (io_uring; opened 2026-12-23) |
   | `20xx` | Block / I/O / net (bfq, mq-deadline, zram, io_uring, r8169) |
   | `21xx` | Memory management (zstd, `lru_cast` / CAST, MGLRU, gup batching, zswap) |
   | `22xx` | CPU idle (NAP governor) |
   | `23xx` | Build system / kbuild (the build-speedup series) |
   | `24xx` | Core scheduler, non-CachyOS (`sched_ext`; BORE retired) |
   | `25xx` | x86 / arch / PCI core |
   | `26xx` | Time / timers — reserved |
   | `27xx` | zswap request stack — `sleepy-next/` preview only (absorbed by current snapshot; dir empty) |
   | `28xx` | Memory management follow-ups (swap, memcontrol, truncation) — opened when `21xx` filled |
   | `29xx` | VFS / core filesystem (initramfs pinning, fs_struct, splice FMODE_NOWAIT) |
   | `30xx` | Platform, USB and hwmon (PROM21 chipset temperature) |
   | `90xx` | agd5f staging + userq lifecycle backports |
   | `91xx` | Retry-fault handling v4 (agd5f staging) |
   | `92xx` | salkim userq lifecycle series — `sleepy-next/` preview only (VA-batch block replaced by `09xx` PRT) |
   | `93xx` | Local fixups to carried series (PRT v2 fixups preview-only; `9320`/`9321` UserQ wedge fix carried in both packages), applied last |
   ```bash
   cp <source.patch> patches/<range>/NNNN-short-description.patch
   ```
6. **Document provenance**: Update the target package's `PATCH_SOURCES.md`
   (`sleepy-rc/PATCH_SOURCES.md`, or `sleepy-next/PATCH_SOURCES.md` for
   preview-only deltas) **BEFORE** editing `PKGBUILD` (file name, author,
   subject, source URL or commit hash; Google doc style:
   `.claude/style-guides/google-docguide/`).
7. **Update PKGBUILD & checksums**: Insert `patches/<range>/NNNN-....patch` into
   `source=()` in numeric order, run `updpkgsums` (also refreshes root symlinks),
   then hand off to `kernel-build`.

## Auditing the whole series

```bash
python3 .claude/skills/kernel-build/scripts/audit_series.py   # or --pkg sleepy-next
```

See `kernel-build` for flags and worktree behavior. `Skipping patch` / `Reversed`
means already in base (inert no-op → drop); `FAILED` means rebase or drop.

### Dead carries (the blind spot)

If an upstream absorption leaves anchor lines intact, `git apply` inserts a
**second copy** (historical case: removed `9007` re-inserted `DB_RING_CONTROL`)
and the audit still prints `ok`. Automated reverse-apply, presence, count, and
sliding-window checks
all gave false results — verify by counting the patch's distinctive symbol with
`rg -n <symbol> <tree>` against the base (`base + 1` expected; `base + 2` = duplicate).

**Rebasing a large subsystem patch (`lru_cast`, legacy `LRU-MARIE`)**: see
[`references/marie-rebase.md`](references/marie-rebase.md).

## Replacing / upgrading an existing patch

Run from the target package directory (`sleepy-rc/` or `sleepy-next/`).
`repos/_ref` must exist per *Reference tree* above:

```bash
cp ~/Downloads/<new-revision>.patch patches/<range>/NNNN-short-description.patch
updpkgsums
git -C ../repos/_ref apply --check "$PWD/patches/<range>/NNNN-short-description.patch"
python3 ../.claude/skills/kernel-build/scripts/audit_series.py   # add --pkg sleepy-next for preview
rm -rf src && makepkg -o
```

Update `PATCH_SOURCES.md` with the new revision, date (`**v4** (YYYY-MM-DD)`),
and summary of changes.
