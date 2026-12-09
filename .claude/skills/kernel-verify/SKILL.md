---
name: kernel-verify
description: >
  Runs the sleepy-kernel verification suite — patch hygiene, checksums, provenance, documented claims, skill-spec compliance, the cumulative apply, plus checkpatch and sparse in the deep tier. Use before committing or releasing, when asked to verify the series or the packaging, or when a change to patches, PKGBUILD, or docs needs checking.
---

> Checks **both `sleepy-rc/` and `sleepy-next/`** by default (`--pkg all`); pass `--pkg sleepy-rc` or `--pkg sleepy-next` to narrow.

# Verify the series and the packaging

```bash
python3 .claude/skills/kernel-verify/scripts/verify.py            # fast tier (both packages)
python3 .claude/skills/kernel-verify/scripts/verify.py --pkg sleepy-rc
python3 .claude/skills/kernel-verify/scripts/verify.py --tier series
python3 .claude/skills/kernel-verify/scripts/verify.py --tier deep --tree <prepared-tree>
python3 .claude/skills/kernel-verify/scripts/verify.py --tier tools
python3 .claude/skills/kernel-verify/scripts/verify.py --tier all --tree <tree>
```

Exits `0` clean, `1` failed, `2` unusable environment (`--json` emits machine output).
Reviewed pre-existing exceptions in `known-issues.json` report `KNOWN` (not `PASS`).

## Tiers

| Tier | Cost | Needs | Checks |
|---|---|---|---|
| `fast` | seconds | nothing | `source=()` vs `patches/` parity; unique patch numbers; positional `b2sums`; `From:`/`Date:`/`Subject:` (`0001–0049` also enforces `Signed-off-by` and no `[PATCH n/N]`); unified-diff hunk/header syntax; valid commit/Message-ID shape; `PATCH_SOURCES.md` provenance; `docs/README.md` counts/versions/`_srctag` match PKGBUILD; Agent Skills spec; no dangling symlinks |
| `series` | minutes | `repos/linux-next` | cumulative series apply to base tag (via `audit_series.py`) |
| `deep` | minutes | prepared `--tree` | `checkpatch.pl --strict` on `0001–0049`; `coccinelle` availability; `sparse` (`make C=1`) and `make W=1` over touched dirs |

Missing optional tools or missing `repos/linux-next` under `--tier all` record
`SKIP` with reason, never a silent pass. Explicit `--tier series` without
`repos/linux-next` exits `2`.

## Kernel tooling (never `cppcheck`)

Never run `cppcheck` on the kernel — it chokes on kernel macros/headers and
floods false positives. Use kernel tooling:

| Tool | Role | Availability here |
|---|---|---|
| `checkpatch.pl` | style & commit conformance | extracted from source tarball to `/tmp/kverify` |
| `sparse` | semantic checker (`make C=1`) | installed (`pacman -S sparse` elsewhere) |
| `scan-build` | clang static analyzer | installed |
| `coccinelle` (`spatch`) | `scripts/coccinelle/` semantic checks | not installed (`pacman -S coccinelle`) |
| `smatch` | deeper static analyzer | external (`smatch.kernel.org`) |

## Why these checks exist

- **`b2sums` / `PATCH_SOURCES.md` / `docs/README.md` drift** — catches forgotten `updpkgsums`, undocumented carries, and stale README counts/versions.
- **Duplicate numbers** — set-based checks miss collisions (e.g., two `1140` patches).
- **Identifier shape & dangling symlinks** — catches `From nobody`/placeholder IDs and stale `NNNN-*.patch` symlinks after drops.
- **Cumulative apply & own-range `checkpatch`** — single-patch dry-runs give false negatives (`kernel-build`); limiting `checkpatch` to `0001–0049` avoids upstream backport noise.

## Deep tier setup

`--tree` needs a configured/built tree so `sparse` and `make W=1` have headers and `.config`:

```bash
cd sleepy-rc && rm -rf src pkg && makepkg -o
python3 .claude/skills/kernel-verify/scripts/verify.py --tier deep --tree sleepy-rc/src/linux-7.3
# <_srcname> comes from the PKGBUILD (linux-7.3 for rc, next-YYYYMMDD for preview).
```

Run `--tier all` before a release; the commit gate (`.claude/settings.json`
PreToolUse hook → `commit-gate.sh`) runs `fast` automatically.
