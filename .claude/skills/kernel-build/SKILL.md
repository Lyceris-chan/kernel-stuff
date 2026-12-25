---
name: kernel-build
description: Builds sleepy-rc or sleepy-next with makepkg and diagnoses skipped patches, LLVM linker errors, BTF failures and incorrect kernel or headers artifacts.
---

# Build a kernel package

From the repository root, set `pkg=sleepy-rc` for mainline or `pkg=sleepy-next`
for the preview.
Read [configuration and packaging](reference.md) for config, version or SQM changes.

## Prepare a clean build

1. Read `$pkg/PKGBUILD`, including the toolchain flags, `_jobs`, source URL,
   patch order and `prepare()`. Run `(cd "$pkg" && updpkgsums)` after source
   or patch changes. This also refreshes the makepkg basename symlinks.
2. Run the cumulative audit for this target. It sources the local PKGBUILD
   and creates a detached scratch worktree. Use the exact clone containing
   the tag. The script derives the tag from `_srctag`.

```bash
(
  case "${pkg:?}" in
    sleepy-rc) repo=repos/torvalds ;;
    sleepy-next) repo=repos/linux-next ;;
    *) exit 2 ;;
  esac
  python3 .claude/skills/kernel-build/scripts/audit_series.py --pkg "$pkg" --repo "$repo"
)
```

   Exit 1 means at least one failure or skip. Compare each to the ledger
   and `.claude/skills/kernel-verify/known-issues.json`. Exit 2 means the
   check could not run.
   Use `--keep --worktree repos/UNUSED_NAME` to inspect a fresh result.
3. Check disk and memory pressure and inspect `$pkg/src` and `$pkg/pkg` for
   local work. Start clean with `makepkg -C`. Keep builds serial across
   packages because both overwrite `/tmp/sleepy-patch.log`. Run as the
   build user. Use `-s` only when dependency installation is in scope.

```bash
(cd "$pkg" && makepkg -C -f -c)
```

## Diagnose failures

- Keep the full log and actual exit status. Pair every `SKIPPED` with its
  preceding `Applying patch`. The next patch overwrites the log and
  `prepare()` deletes rejects. Reproduce in a separate tree at that position.
  Use `patch-audit` to check hunk counts and resulting code even after exit 0.
  Apply reverts forward in order. Never add a reverse-apply bypass.
- Use the PKGBUILD's kernel.org LLVM `bin/` first in `PATH` and
  `CC=clang LD=ld.lld LLVM=1 LLVM_IAS=1`. A path as `LLVM` breaks
  `resolve_btfids`. `ld.mold` fails on the vDSO linker script.
- For BTF failures check `pahole`, explicit DWARF5 and legacy BBR after
  `olddefconfig`. Enabling BBR and BBR3 together duplicates a BTF symbol.
  Measure the stage of a freeze before touching `_jobs`.

## Verify the actual outputs

`-c` removes the prepared tree. Select the exact new headers archive in
`headers`. Set `release` to the expected kernel release including suffix.

```bash
(
  set -euo pipefail
  scratch=$(mktemp -d)
  trap 'rm -rf -- "$scratch"' EXIT
  member="usr/lib/modules/${release:?}/build"
  bsdtar -xOf "${headers:?}" "$member/vmlinux" > "$scratch/vmlinux"
  readelf -SW "$scratch/vmlinux" | rg '\.BTF[[:space:]]'
  bsdtar -xOf "$headers" "$member/.config" > "$scratch/config"
  rg 'CONFIG_(DEBUG_INFO_(BTF|DWARF5)|TCP_CONG_BBR3?|R8169|USB_VIDEO_CLASS)\b' "$scratch/config"
)
```

Expect BTF, DWARF5, BBR3 and `r8169` enabled, legacy BBR off and UVC present.
Check kernel contents for the matching release and net-tune files. If asked
to install, use exact matching kernel and headers archives, verify package
versions, module path and initramfs hooks, then report `uname -r` separately.
A same-version rebuild requires comparing bytes or build IDs too.
