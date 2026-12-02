---
name: kernel-build
description: >
  Builds sleepy-kernel with makepkg and verifies the result — BTF, net-tune, and the built-in cmdline. Use when asked to build the kernel, when a build fails on a patch or hunk, or to verify BTF/vmlinux after a build.
---

> Targets **`sleepy-rc/`** unless a step says otherwise (see `CLAUDE.md` → Two packages).

# Kernel build

## Build

```bash
cd sleepy-rc            # or sleepy-next/ when targeting preview
rm -rf src pkg
updpkgsums              # after any source=() change or patch-file edit
makepkg -f -s -c
sudo pacman -U linux-sleepy-*.pkg.tar.zst
```

Verify artifact sizes match normal kernel/headers bounds rather than bloated
unstripped builds — if the core kernel package grows abnormally large, check that
`disable_configs.py` actually ran during `prepare()`. The NIC uses in-kernel
`r8169` (no `r8125` package); webcams use `uvcvideo`; the build ships the
`net-tune` service (CAKE SQM + latency tuning).

**Read `_jobs` from the PKGBUILD** (top of the file) rather than assuming a
value. Rebuilds are cheap — the build is dominated by its serial stages, so the
job count is a poor lever; prefer rebuilding over guessing. Run it in the
background and watch for `Finished making` / `ERROR:`.

Compile flags are fixed: `CC=clang LD=ld.lld LLVM=1 LLVM_IAS=1`. Never
substitute these (see `reference.md` for why `ld.mold` specifically breaks).

## How patches apply (important)

ALL patches — including the GPU/userq ranges (enumerate them from
`patches/` or `PATCH_SOURCES.md`, never from a copied list here) — apply through
the normal `patch -Np1 --forward` loop in `prepare()`. There is **no** special
`git apply` case for `90xx`/`92xx` patches. If a patch fails, diagnose it like
any other — do not invent a `git apply` bypass.

**Patch layout (2026-08-11):** patches live in `patches/<range>/NNNN-*.patch`
folders. makepkg 7.1.0 cannot resolve subdirectory local sources (it strips the
directory prefix), so the PKGBUILD body auto-creates **root-level symlinks**
`NNNN-*.patch -> patches/<range>/NNNN-*.patch` when it is sourced, before source
resolution. These symlinks are gitignored (`/*.patch`). If a build reports a
patch source "not found in the build directory", re-run `updpkgsums` (or source
the PKGBUILD) — the symlinks may be missing after a fresh clone. Never commit
root-level `*.patch` files; they are always symlinks.

There is no reverse-apply special case in `prepare()` — every patch, including
the ones whose net effect is a revert (for example `1164`), is applied forward
like any other. If a patch needs reverse-apply semantics, that is a sign the
series order is wrong, not a reason to add a bypass.

## Audit the full series before building

Run the bundled script rather than rebuilding the loop by hand — it is the
authoritative check, and it is faster than a failed build:

```bash
python3 .claude/skills/kernel-build/scripts/audit_series.py                # sleepy-rc
python3 .claude/skills/kernel-build/scripts/audit_series.py --pkg sleepy-next
```

It reads `source=()`, creates an isolated scratch worktree at the base tag derived
from `_srctag` (`linux-X` → `vX`, `next-YYYYMMDD` → `next-YYYYMMDD`), applies all
patches in order, and removes the worktree it created afterwards. Exit status: `0`
clean, `1` one or more patches failed or were skipped, `2` an environment problem
(or pre-existing `--worktree` path collision). Flags: `--pkg`, `--pkgbuild`,
`--tag`, `--worktree`, `--keep`, `--quiet`.

**A normal run deletes the scratch worktree it created.** Only `--keep` leaves
that worktree on disk (or pass an unused `--worktree repos/<name>`), so never
run subsequent commands against a stale `repos/_audit` path without asserting it
exists first — `patch -d <missing-dir>` prints an error yet can leave a shell
classifier branching on nothing. Always assert the tree exists and treat "no
verdict" as an error.

It exists because neither of the obvious shortcuts is sufficient —
`git apply --check` gives false negatives, and `patch --forward` returns
success when it *skips* a patch that is already applied, which is an inert
no-op rather than a pass.

## On failure, in this order (triage checklist)

### 1. Patch application failures
- Read the `.rej` file first:
  ```bash
  find src -name "*.rej" -exec head -n 60 {} +
  ```
- "Already applied" by an earlier patch or a CachyOS branch → remove the
  conflicting patch, note it in `PATCH_SOURCES.md`.
- Context lines shifted → regenerate from the source repo (see `patch-audit`).
- Test a patch independently against the clean tree (note `git -C` changes CWD,
  so pass an absolute path for the patch):
  ```bash
  git -C repos/linux-next apply --check "$PWD/<patch>"
  (cd repos/linux-next && patch -p1 --forward --dry-run) < "$PWD/<patch>"   # authoritative — matches prepare()
  ```
  `git apply --check` can PASS where GNU `patch -p1 --forward` REJECTS the same
  patch (ambiguous context or absent file). Capture the real exit status directly
  (`git -C ... apply --check ... > log 2>&1; echo $?`), never through a pipe.

### 2. BTF failures (`Failed to generate BTF for vmlinux`)
Check in this order:
1. **Duplicate BTF kfunc symbol**: both `tcp_bbr.c` and `tcp_bbr3.c` define
   `BTF_KFUNCS_START(tcp_bbr_check_kfunc_ids)`. If both are built-in,
   `resolve_btfids` exits 255 silently. Fix — disable old BBR AFTER
   `olddefconfig` (which re-enables it via dependency resolution):
   ```bash
   scripts/config -d TCP_CONG_BBR
   ```
2. **DWARF format mismatch**: Clang 23 with `DEBUG_INFO_DWARF_TOOLCHAIN_DEFAULT`
   produces DWARF that pahole 1.31 can't convert to BTF. Fix:
   ```bash
   scripts/config -d DEBUG_INFO_DWARF_TOOLCHAIN_DEFAULT -e DEBUG_INFO_DWARF5
   ```
3. **LLVM path vs boolean**: `LLVM` must be `1`, never a directory path
   (a path makes `resolve_btfids` skip compilation). Set `LLVM=1` and prepend
   the LLVM `bin/` to `$PATH`.
4. **Missing pahole**: `sudo pacman -S pahole` (package: `dwarves`).

### 3. Linker failures
- `ld.mold` error → someone changed the linker; force back to `ld.lld`.
  `ld.mold` crashes on kernel vDSO linker scripts — never adopt it.
- `ld.lld: error: undefined symbol` in vDSO → ensure the custom LLVM `bin/` is
  on `$PATH`.

Resolve conflicts yourself — fix hunk offsets, regenerate from source, or drop
the patch. Do not stall waiting on the user, and do not invoke `agy` as a
default step, fallback, or subagent (AGY is opt-in only). Report what you did
once it builds.

## Verify BTF and required tracers after a build

Verify required tracing/BPF symbols against `sleepy-rc/PKGBUILD` (`prepare()`)
after `olddefconfig`, and inspect the built `vmlinux`:

```bash
scripts/config -g <OPT>          # check built .config against PKGBUILD requirements
file vmlinux | rg BTF            # confirm BTF is actually present
```

Missing BTF almost always means stale `pahole` or missing explicit `DWARF5` /
`LLVM=1`, not a random config regression.

Full `scripts/config` rationale, version-string mechanics, and config traps
live in `reference.md` in this skill directory — read it before touching
`prepare()`, `scripts/config` calls, or `net-tune`.
