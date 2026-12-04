---
name: kernel-version-bump
description: >
  Bumps sleepy-kernel to a new Linux RC or release and refreshes the CachyOS 01xx squashes that no longer apply. Use when asked to move to a new -rcN or release, or to regenerate the CachyOS branch squashes.
---

> Targets **`sleepy-rc/`** (mainline RC boot default). `sleepy-next/` moves on its own `next-YYYYMMDD` cadence (`CLAUDE.md` → Two packages).
>
> For a `sleepy-next/` snapshot bump, update `_srctag=next-YYYYMMDD` (the
> derived `_snapver`, `pkgver` and source URL follow), reset `pkgrel`, and
> follow the dotted-date versioning rules in `sleepy-next/PATCH_SOURCES.md`.
> The mainline RC steps below target `sleepy-rc/`.

# Kernel version bump

## 1. Verify the target tag exists

```bash
curl -I -s "https://git.kernel.org/torvalds/t/linux-<X.Y-rcN>.tar.gz"
```

Stop and report if it 404s — never guess or round to an existing tag (final
releases omit `-rcN`). Use `https://git.kernel.org/torvalds/t/linux-<tag>.tar.gz`
in `source=()`; `cdn.kernel.org` lags behind new RC tags.

## 2. Bump PKGBUILD

Update `_major`, `_minor`, `_rcver`, `pkgver`, `pkgrel`, `_srctag` (`_srcname`
derives from `${_srctag}`), and the tarball URL in `source=()` to match the
verified tag. Leave everything else untouched first.

## 3. Rebase every patch

Create a clean detached worktree at the target tag (`v<X.Y-rcN>` or `v<X.Y>`)
and test every patch in order with **both** `git apply --check` and GNU `patch`:

```bash
git -C repos/linux-next worktree add --detach "$PWD/repos/_ref" <tag>
git -C repos/_ref apply --check "$PWD/sleepy-rc/patches/<range>/<patch>.patch"
(cd repos/_ref && patch -p1 --forward --dry-run) < "$PWD/sleepy-rc/patches/<range>/<patch>.patch"
```

- Reverse-apply (`apply --check -R`) is only a hint: confirm recent hits in `git log`
  before dropping; on older commits check symbols (`rg`) and `base + 1` counts.
- Context drift → regenerate from source (`patch-audit`).
- `01xx` conflicts → refresh via `patch-cachy-branches` (keep an existing squash
  only if it applies cleanly AND its `origin/<branch>` `-sep` diff is unchanged —
  never compare against a stale local `master`).

Run `python3 .claude/skills/kernel-build/scripts/audit_series.py` before
building. Report every dropped or regenerated patch with reasons (Google doc
style: `.claude/style-guides/google-docguide/`) before step 4.

## 4. Refresh CachyOS squashes

Invoke `patch-cachy-branches` to regenerate any broken `01xx` squashes from the
live series state (read branch versions from `repos/sirlucjan-kernel-patches`).

## 5. Finish

Run `updpkgsums`, then hand off to `patch-sweep` (if running the full maintenance
cycle) or `kernel-build` to build and verify.

## Don't

- Clone with `--depth=1` — it breaks `git log --grep` during rebase (`CLAUDE.md` YOU MUST 7).
- Drop any patch without explicit user approval (`CLAUDE.md` YOU MUST NOT 8).
