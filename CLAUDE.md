# sleepy-kernel

Custom Arch Linux kernels for a single AMD Zen 4 + RDNA 4 desktop, built from a
sanitized CachyOS patchset plus upstream and local patches filtered to this
hardware.

## Two packages

| Directory | Package | Base | Role |
|---|---|---|---|
| `sleepy-rc/` | `linux-sleepy-rc` | `_major`/`_minor`/`_rcver` (mainline RC) | **boot default**; every workflow targets it unless stated otherwise |
| `sleepy-next/` | `linux-sleepy-next` | `_srctag` (linux-next snapshot) | preview carrying incoming merge-window work early |

Distinct `_pkgsuffix` values keep `pkgbase`, kernel releases, module dirs, and
package names separate so both install side by side. They share one patch
series (copied into each `patches/` tree); preview-only deltas and tolerated
base-absorbed skips live in `sleepy-next/PATCH_SOURCES.md`.

**Never copy values from a `PKGBUILD` or ledger — read them directly.**
Versions, patch counts, `_jobs`, config symbols, and branch revisions live in
`sleepy-rc/PKGBUILD`, `sleepy-next/PKGBUILD`, `PATCH_SOURCES.md`, and
`sleepy-rc/docs/README.md` / `sleepy-next/docs/README.md`.

## Target hardware

| Component | Hardware | Kernel identifiers |
|---|---|---|
| CPU | AMD Ryzen 7 7700 (Zen 4) | `MZEN4`, `amd-pstate`, `CPPC`, `k10temp` |
| GPU | AMD Radeon RX 9070 XT (Navi 48, RDNA 4) | `gfx1201`, `DCN401` (DCN 4.0.1), `SMU 14.0.3` (`smu_v14_0_2`), `PSP14`, `GC 12.0`, `SDMA 7.0`, `VCN 5.0`, `MMHUB 4.1` |
| NIC | Realtek RTL8125B 2.5 GbE | `r8169` (in-kernel driver) |
| NVMe | Phison E16 PCIe 4.0 | `kyber` (CachyOS `60-ioschedulers.rules`) |
| Scheduler | `scx_cake` (`sched_ext`) | live `sched_ext`, BORE disabled (`sleepy-rc/PKGBUILD`, `sleepy-rc/config`) |
| CPUIdle | NAP governor | enabled in `sleepy-rc/config` and `sleepy-rc/PATCH_SOURCES.md` |

**If a patch does not target one of these components, it does not go in.**

## Repository layout

| Path | Purpose |
|---|---|
| `sleepy-rc/PKGBUILD` | Arch build script — version vars, `source=()`, `prepare()` applies series + config overrides |
| `sleepy-rc/config` | Base `.config` (from CachyOS) |
| `sleepy-rc/disable_configs.py` | Strips unwanted driver configs before `olddefconfig` |
| `sleepy-rc/patches/<range>/NNNN-*.patch` | Patch series by category (root `NNNN-*.patch` symlinks are auto-created and gitignored) |
| `sleepy-rc/net-tune/` | Unified CAKE SQM + latency tuning systemd service |
| `sleepy-rc/docs/` | User-facing package docs (`README.md`, `GUIDE.md`) |
| `sleepy-next/` | Preview package — same layout, snapshot base |
| `repos/` | Cloned upstream git repos (gitignored, shallow, user-managed — missing is intentional; never clone into `/tmp`) |
| `*/src/`, `*/pkg/` | Build artifacts — never commit |

## Documentation

`README.md` is the entry point; `sleepy-rc/docs/` holds package docs;
`CHANGELOG.md` is per-release. Authoritative records: `sleepy-rc/PATCH_SOURCES.md`
(with preview deltas in `sleepy-next/PATCH_SOURCES.md`) for patch provenance, and
**`LESSONS.md` for incidents and durable findings — read the named section before
repeating a mistake.**

## Skills

Task workflows live in `.claude/skills/` (one workflow per skill) — invoke the
matching skill by its description instead of re-deriving steps.

## Patch numbering

`0001`–`0049` is the own/local range (`verify.py` and `checkpatch` target it);
all higher ranges are backports. **Read the authoritative range table in
`patch-audit`** rather than duplicating it here:

```bash
rg -n 'xx` *\|' .claude/skills/patch-audit/SKILL.md
```

Generate CachyOS `01xx` squashes against the live series state via
`patch-cachy-branches`.

## Full maintenance cycle

Run matching phases in order ("check for new patches" = phase 2; "build it" = phase 3):

1. **Version bump** — update PKGBUILD version vars, rebase patches, regenerate broken `01xx` squashes; report every drop/regeneration with reason. → `kernel-version-bump`
2. **Patch sweep** — check all upstream/list/distro sources plus drm/amd work items; list candidates with source and priority before adding anything. → `patch-sweep`
3. **Build and fix** — `rm -rf src pkg && makepkg -f -s -c`; iterate until it succeeds or a MUST NOT rule blocks. → `kernel-build`

## YOU MUST

1. Compile with `CC=clang LD=ld.lld LLVM=1 LLVM_IAS=1` and the PKGBUILD's own kernel.org LLVM toolchain — never change it.
2. `rm -rf src pkg` before every build — old patched files cause false conflicts.
3. `updpkgsums` after any `source=()` change **or any patch-file edit**.
4. Keep every patch's original `From:`/`Date:`/`Subject:`/`Signed-off-by:` intact. Our **own** patches need a named human author (`Sleepy <sleepy@localhost>`), a matching `Signed-off-by:`, an `Assisted-by: Claude <noreply@anthropic.com>` trailer, and no `[PATCH n/N]`.
5. `patch --dry-run -Np1` (and `git apply --check`) before adding any patch.
6. Resolve conflicts yourself — fix offsets, regenerate, or drop the patch; do not stall waiting on the user.
7. Clone with `--shallow-since="YYYY-MM-DD"` — never `--depth=1` (use `--depth=N` only where `--shallow-since` fails server-side; see `patch-sweep`).
8. Document every new patch in `PATCH_SOURCES.md` before adding it to `PKGBUILD`.
9. Verify BTF after every build — keep legacy `TCP_CONG_BBR` disabled alongside `BBR3` (both define the same BTF kfunc symbol); see `sleepy-rc/PKGBUILD`.
10. Keep explicit `DEBUG_INFO_DWARF5` (not toolchain default) so Clang and `pahole` emit valid BTF — see `sleepy-rc/PKGBUILD`.

## YOU MUST NOT

1. Never use `ld.mold` — it cannot link the kernel.
2. Never access `lore.kernel.org` with a browser-like client — the web UI is anti-bot gated. Use lore **git mirrors**, `lists.freedesktop.org`, or the **drm/amd work-items tracker** (plain `curl`, **no User-Agent**).
3. Never hand-write or fabricate a patch diff — no traceable commit or mailing-list submission means tell the user, not invent one. AI-assisted patches **are** allowed with a named human author, `Signed-off-by`, an `Assisted-by:` trailer and traceable provenance. Every patch must pass both `git apply --check` and `patch -p1 --dry-run` against the reference tree; one needing heavy fuzz, lacking a source, or referencing invented symbols gets reported, not carried.
4. Never use `pip --break-system-packages`, or `pip install --user` against a managed Python — use a venv, or pacman/AUR.
5. Never add patches for hardware we do not have (Intel/Nvidia, ARM/SoC, Apple T2, laptop amps, TV tuners).
6. Never clone into `/tmp` — use `repos/`.
7. Never run `make menuconfig`/`nconfig` unless explicitly asked.
8. Never remove a patch without explicit user approval.
9. Never use `8.8.8.8` in network scripts — use Quad9 (`9.9.9.9`).
10. Never set `LLVM` to a path — `tools/bpf/resolve_btfids/Makefile` checks `ifeq ($(LLVM),1)`, so a path breaks BTF ID resolution. Prepend the LLVM `bin/` to `$PATH` and set `LLVM=1`.
11. **AGY is opt-in only** — never invoke `agy`, or add it as a default step, fallback, or subagent in any workflow or skill, unless the user explicitly asks to use AGY.

## Tooling

Use `rg` (ripgrep), never `grep` — it respects `.gitignore` and skips `repos/`, `src/`, and `pkg/`.

## Critical traps

One-line pointers; read the named section in `LESSONS.md` before repeating a mistake:

- **DCN 4.0.1, not DCN42B.** `dcn42`/`dcn42b`/`dcn60` only run under `AMDGPU_FAMILY_GC_11_5_0` (Strix APUs) — inert here. → *Hardware traps*.
- **SMU 14.0.3 dispatches to `smu_v14_0_2`, not `smu_v14_0_0`.** Live dmesg logs `<smu_v14_0_0>` as the family block, but `amdgpu_smu.c` maps `IP_VERSION(14, 0, 3)` to `smu_v14_0_2_set_ppt_funcs()`. → *Hardware traps*.
- **GC 12.0 ≠ GC 12.1.** Navi 48 → `gfx_v12_0.c`; check `IP_VERSION`. → *Hardware traps*.
- **Never carry `9051`/`9052`** (DCN4 flip-schedule) — AMD reverted both. → *Hardware traps*.
- **Audit with `audit_series.py`** (cumulative apply) — single-patch dry-runs and `git apply --check` give false negatives, and `Skipping patch`/`Reversed` is an inert no-op, not a pass.
- **A patch that applies can still do nothing.** `select`ed symbols, `--set-str` on removed symbols, and MGLRU under `lru_cast` are inert; `fair.c` is inert while `scx_cake` full-switch is active (an inert hunk ≠ an inert patch). → *Behaviour that silently does nothing*.
- **A patch that applies can still be a duplicate** — absorption inserts a second copy. Count the identifier: expect `base + 1`. → *A patch that applies cleanly can be installing a duplicate*.
- **Reverse-apply is not authoritative** — it fails both ways. Count the identifier. → *Reverse-apply is not authoritative for older commits*.
- **"Exists in no tree or mirror" ≠ fabricated** — check GitHub's commit search. → *"No tree or mirror has it"*.
- **A newer posting is not a supersession**; a revert is the opposite. Read the thread for maintainer objections. → *A revert is not a supersession*.
- **Every clone in `repos/` is shallow**, so `merge-base --is-ancestor` lies; use `git cat-file -e` plus a content probe. → *Every clone here is shallow*.
- **`… | head && echo OK` always reports OK** — exit status is `head`'s. → *Exit codes disappear through a pipe*.
- **Before calling a patch new, search the series with `rg`** for subject, author, and changed function — it may sit under another subject. → *Dead carries, kind 3*.
- **A tunable can be set, readable, and still overridden** — `rg` the series for the sysctl name. → *A tunable you set can be silently overridden*.
- **A README claim is not evidence, including ours.** → *A README claim is not evidence, even in this repo*.
- **A build is not an install** — check `pacman -Qi` and the installed module, not just artifact mtimes. → *A successful build is not an installed kernel*.
- **Disabling a detector is a claim about the detector** — prove its inputs are misread, not another metric. → *CORRECTION: the watchdog was right*.
- **Attribute by measurement, not narrative**, and check whether a "fix" worsens symptoms. → *"The logs disprove it" beats "the mechanism fits"*.
- **A scan whose input is missing reports success** — assert the tree exists before any dry-run loop. → *A scan whose input is missing reports success*.
- **Serial build stages dominate**, so `_jobs` is a poor lever — read it from the PKGBUILD. → *The build itself was the bug*.

## Configuration & local routing

- `scripts/config` rationale, `net-tune`, and version-string mechanics live in `kernel-build/reference.md`, `sleepy-rc/net-tune/README.md`, and `sleepy-rc/docs/GUIDE.md`.
- `.claude/settings.json` sets `ANTHROPIC_BASE_URL`, `ANTHROPIC_AUTH_TOKEN`, and `ANTHROPIC_MODEL` when using a local LLM server. On compaction, preserve the current patch series, `PATCH_SOURCES.md` status, and uncommitted diff. Run heavy one-shot cloning/diffing in subagents; treat each version bump as its own session.
