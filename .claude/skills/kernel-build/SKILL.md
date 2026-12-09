---
name: kernel-build
description: >
  Builds sleepy-kernel with makepkg and verifies the result — BTF, net-tune, and the built-in cmdline. Use when asked to build the kernel, when a build fails on a patch or hunk, or to verify BTF/vmlinux after a build.
---

> Targets **`sleepy-rc/`** unless stated otherwise (`CLAUDE.md` → Two packages).

# Kernel build

## Build

```bash
cd sleepy-rc            # or sleepy-next/ when targeting preview
rm -rf src pkg
updpkgsums              # after any source=() change or patch-file edit
makepkg -f -s -c
sudo pacman -U linux-sleepy-*.pkg.tar.zst   # name exact files if older builds stay in dir
```

Verify artifact sizes stay within normal kernel/headers bounds — abnormal bloat
usually means `disable_configs.py` did not run in `prepare()`. Confirm in-kernel
`r8169` (no `r8125` package), `uvcvideo`, and `net-tune` (CAKE SQM + latency tuning).

Read `_jobs` directly from the PKGBUILD. Serial stages dominate wall-clock time,
so prefer rebuilding over tuning `_jobs`; run in background and watch for
`Finished making` / `ERROR:`.

Compile flags are fixed: `CC=clang LD=ld.lld LLVM=1 LLVM_IAS=1` (see
`reference.md` for why `ld.mold` breaks).

## Patch application mechanics

- ALL patches — including GPU/userq ranges — apply through `patch -Np1 --forward`
  in `prepare()`. Never add a `git apply` or reverse-apply bypass (`1164` and
  other revert patches apply forward; if reverse-apply is needed, series order is wrong).
- Patches live in `patches/<range>/NNNN-*.patch`. When sourced, the PKGBUILD
  auto-creates gitignored root symlinks (`NNNN-*.patch -> patches/<range>/...`)
  for makepkg 7.1.0 basename resolution. If makepkg reports a patch "not found in
  the build directory", run `updpkgsums`. Never commit root `*.patch` files.

## Series audit before building

Run the bundled cumulative audit before building — it is faster than a failed build:

```bash
python3 .claude/skills/kernel-build/scripts/audit_series.py                # sleepy-rc
python3 .claude/skills/kernel-build/scripts/audit_series.py --pkg sleepy-next
```

Exits `0` clean, `1` failed/skipped, `2` environment error. Flags: `--pkg`,
`--pkgbuild`, `--repo`, `--tag`, `--worktree`, `--keep`, `--quiet`.

- Default runs delete the scratch worktree on exit — pass `--keep --worktree
  repos/<name>` to inspect it, and always assert the directory exists before
  running follow-up commands.
- Both `git apply --check` (false negatives) and standalone `patch --forward`
  (returns 0 on inert `Skipping patch`) miss real failures that `audit_series.py` catches.

## Failure triage (in order)

### 1. Patch failures
- Read rejects first: `find src -name "*.rej" -exec head -n 60 {} +`
- "Already applied" → drop conflicting patch and update `PATCH_SOURCES.md`.
- Context shifted → regenerate from source (`patch-audit`).
- Test independently against the clean base tree (capture exit code directly,
  never through `| head`):
  ```bash
  git -C repos/linux-next apply --check "$PWD/<patch>"
  (cd repos/linux-next && patch -p1 --forward --dry-run) < "$PWD/<patch>"   # matches prepare()
  ```

### 2. BTF failures (`Failed to generate BTF for vmlinux`)
1. **Duplicate BTF kfunc symbol**: `tcp_bbr.c` and `tcp_bbr3.c` both define
   `BTF_KFUNCS_START(tcp_bbr_check_kfunc_ids)`, making `resolve_btfids` exit 255
   silently. Disable legacy BBR after `olddefconfig`:
   ```bash
   scripts/config -d TCP_CONG_BBR
   ```
2. **DWARF mismatch**: Clang toolchain default can emit DWARF `pahole` rejects:
   ```bash
   scripts/config -d DEBUG_INFO_DWARF_TOOLCHAIN_DEFAULT -e DEBUG_INFO_DWARF5
   ```
3. **LLVM path vs boolean**: set `LLVM=1` (never a path) and prepend LLVM `bin/` to `$PATH`.
4. **Missing pahole**: `sudo pacman -S pahole`.

### 3. Linker failures
- `ld.mold` error → force back to `ld.lld`.
- `ld.lld: error: undefined symbol` in vDSO → ensure PKGBUILD's LLVM `bin/` is on `$PATH`.

## Post-build verification

Run from the extracted tree (`src/<_srcname>`, `_srcname` from the PKGBUILD):

```bash
cd sleepy-rc/src/<_srcname>      # e.g. linux-7.3; next: next-YYYYMMDD
scripts/config --state <OPT>     # n/y/m/undef; compare against PKGBUILD prepare()
file vmlinux | rg BTF            # confirm BTF is present
```

Read `reference.md` in this skill directory before modifying `prepare()`,
`scripts/config` calls, version strings, or `net-tune`.
