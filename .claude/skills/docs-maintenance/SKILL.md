---
name: docs-maintenance
description: >
  Updates sleepy-kernel documentation and commits the result after a maintenance session: README, GUIDE, PATCH_SOURCES.md, and CHANGELOG.md. Use when asked to update the docs, record patch provenance, write a commit message, or commit a maintenance result.
---

> Targets **`sleepy-rc/`** unless stated otherwise (`CLAUDE.md` → Two packages).

# Docs maintenance & commit

Run AFTER patch work and build verification complete.

## Google developer style

Read `.claude/style-guides/google-docguide/` (`style.md`, `best_practices.md`,
`philosophy.md`; index in `.claude/style-guides/README.md`) before editing docs
or writing commit messages:

- **Second person** ("You can build with ...") — never "One can build".
- **Active voice** ("Run `makepkg`") — never "makepkg should be run".
- **Imperative** for instructions ("Run:", "Add:", "Verify:").
- Short sentences; exact shell commands in fenced blocks.

## 1. Keep docs and provenance in sync

- Keep the per-patch manifest **only** in `PATCH_SOURCES.md` — never duplicate
  per-patch rows into `README.md` or `GUIDE.md`.
- On any patch add/remove/renumber, update `PATCH_SOURCES.md`
  (`sleepy-rc/PATCH_SOURCES.md` for boot default; `sleepy-next/PATCH_SOURCES.md`
  for preview deltas) **before** committing: file name, author, subject, source
  URL or commit hash, revisions (for example, `0004 ... **v4** (YYYY-MM-DD): ...`),
  and sweep verdicts ("already in `<base>`", "duplicate of existing", "deferred").
- Update `sleepy-rc/docs/README.md`, `sleepy-next/docs/README.md`,
  `sleepy-rc/docs/GUIDE.md`, `sleepy-next/docs/GUIDE.md`, and root `README.md`
  counts, versions, hardware behavior, and compact range tables — read those
  files directly instead of
  copying numbers from memory. Re-derive patch counts independently for **each**
  package: count `patches/**/*.patch` files and the `source=()` entries, and do
  not copy a previous total or the other package's count. A `PKGBUILD` also
  matches its own `patches/*.patch` symlink loop, so exclude that string when
  counting entries. Keep `Highlights` flat (do not re-introduce an
  "Over vanilla Linux" / "Over stock CachyOS" subsection).

## 2. Commit format and execution

- Subject: `type(scope): imperative summary` (under ~72 chars).
- Body: **Why** first (problem, hardware impact), then **How** (changes and files).

```
refactor(pm): split PROFILE_PEAK changes into 0003 and 0004

Why: one patch mixing the GFXCLK ceiling float with deep-sleep control was hard
to review and broke the COMPUTE profile path.

How: 0003 floats GFXCLK ceiling; 0004 guards deep-sleep on COMPUTE. Updated
PKGBUILD, GUIDE.md, README.md, and PATCH_SOURCES.md.
```

Stage explicit files only — **never run `git add -A` or `git add .`** (sweeps
tarballs, binaries, `.rej`/`.orig`, and `repos/_*`):

```bash
git add sleepy-rc/PKGBUILD sleepy-rc/PATCH_SOURCES.md ...
git status --short
python3 .claude/skills/kernel-verify/scripts/verify.py --tier fast
git commit -m "<subject>

<Why/How body>"
```

## 3. Validate skills

Run after any skill add or edit (exits `0` clean, `1` violations, `2` missing dir):

```bash
python3 .claude/skills/docs-maintenance/scripts/validate_skills.py
```

Authoritative rules: <https://agentskills.io/specification> and
<https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices>.
