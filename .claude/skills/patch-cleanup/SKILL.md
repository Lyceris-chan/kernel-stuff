---
name: patch-cleanup
description: >
  Reconciles the on-disk patch tree with the PKGBUILD source=() array, then removes orphaned patch files and build artifacts. Use when asked to clean up the workspace, remove leftover patch files, or check the series against source=().
---

> Targets **`sleepy-rc/`** unless stated otherwise (`CLAUDE.md` → Two packages).

# Patch Cleanup

Run at the end of a maintenance session to remove orphaned patch files and
build artifacts.

## Rules

- **Never delete a patch in `PKGBUILD`'s `source=()`**, and **never remove a
  patch from `source=()` yourself** without explicit user approval (`CLAUDE.md`
  YOU MUST NOT 8).
- Work inside `sleepy-rc/` (or `sleepy-next/` for preview) and confirm each
  command's output before proceeding.
- Ignore root-level `*.patch` symlinks (auto-created by PKGBUILD); compare only
  real files under `patches/`.

## 1. Find orphaned patches

```bash
cd sleepy-rc
rg -o '"patches/[0-9]+-[0-9]+/[0-9]+-[^"]+\.patch"' PKGBUILD | tr -d '"' | sort -u > /tmp/pkgsrc.txt
find patches -name '*.patch' -type f | sort > /tmp/ondisk.txt

echo "=== ON DISK but NOT in PKGBUILD (orphan candidates) ==="
comm -23 /tmp/ondisk.txt /tmp/pkgsrc.txt
```

If `/tmp/pkgsrc.txt` is empty, check the actual `source=()` path format before
continuing. Confirm every candidate is unreferenced (`0` hits in `PKGBUILD` and
marked dropped/deferred in `PATCH_SOURCES.md`):

```bash
rg -c "<candidate>.patch" PKGBUILD
rg -n "<candidate>.patch" PATCH_SOURCES.md
```

## 2. Delete confirmed orphans and build artifacts

Delete real files under `patches/<range>/` explicitly (never wildcards):

```bash
rm patches/<range>/<candidate1>.patch patches/<range>/<candidate2>.patch
```

Remove scratch files and build outputs (never delete `disable_configs.py`,
`PKGBUILD`, `config`, `docs/`, `net-tune/`, `swap-stack/`, `retained/`, or `repos/`):

```bash
rm -rf src pkg tmp_build usr
rm -f *.log
ls *.pkg.tar.zst 2>/dev/null   # built packages — confirm before rm -f
# Keep source archives referenced by source=() (for example next-*.tar.gz,
# linux-*.tar.*, llvm-*.tar.xz); remove them only after confirming they are not
# a current source entry.
find . -maxdepth 1 -type f \( -name "*.rej" -o -name "*.orig" \) -delete
ls *_helper.sh extract_*.py sweep_notes.sh 2>/dev/null   # confirm before rm -f
```

## 3. Reconcile both directions and wrap up

```bash
find patches -name '*.patch' -type f | sort > /tmp/ondisk2.txt
comm -23 /tmp/ondisk2.txt /tmp/pkgsrc.txt   # on disk missing from PKGBUILD (must be empty)
comm -13 /tmp/ondisk2.txt /tmp/pkgsrc.txt   # in PKGBUILD missing on disk (must be empty)
```

If `comm -13` prints a file, restore it immediately (`git checkout -- <file>.patch`).
Finish with checksum refresh, fast verification, and diff review:

```bash
updpkgsums
(cd .. && python3 .claude/skills/kernel-verify/scripts/verify.py)
git status --short
```
