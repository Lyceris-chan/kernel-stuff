---
name: docs-maintenance
description: >
  Updates sleepy-kernel documentation and commits the result after a maintenance session: README, GUIDE, PATCH_SOURCES.md, and CHANGELOG.md. Use when asked to update the docs, record patch provenance, write a commit message, or commit a maintenance result.
---

> Targets **`sleepy-rc/`** unless a step says otherwise (see `CLAUDE.md` → Two packages).

# Docs maintenance & commit

Run this AFTER the patch work (version bump, sweep, or audit) is done and the
build is verified — not before.

## Google developer style: apply to every doc edit

Consult the local Google documentation style guides before editing:
`.claude/style-guides/google-docguide/` (index in
`.claude/style-guides/README.md`). They are committed reference copies (CC-By
3.0, attribution in the index). Read `style.md` (Markdown formatting),
`best_practices.md`, and
`philosophy.md`, and apply them to every README/GUIDE/PATCH_SOURCES edit and
every commit message. Quick rules that always apply:

- **Second person**: "You can build with ..." — never "One can build".
- **Active voice**: "Run `makepkg`" — never "makepkg should be run".
- **Imperative for instructions**: "Run:", "Add:", "Verify:".
- Short sentences; shell commands in fenced blocks, copied exactly.

## 1. Keep README.md sections accurate

The per-patch manifest lives **only** in `PATCH_SOURCES.md` — never duplicate
per-patch rows into README.md or GUIDE.md. Keep the remaining README sections
in sync (headings as they actually exist in `sleepy-rc/docs/README.md` — read
the file, do not trust this list):

- **"Target hardware"** — one machine: Ryzen 7 7700 (Zen 4), RX 9070 XT
  (Navi 48 / RDNA 4), RTL8125B NIC; not a general-purpose distro kernel.
- **"Highlights"** — the one-line summary of every category the series carries.
  There is no "Over vanilla Linux" / "Over stock CachyOS" subsection; fold that
  framing into existing bullets instead of re-introducing it.
- **"Patch series"** — the compact range table; update it when a category range
  changes.

On any patch add/remove/renumber, update `PATCH_SOURCES.md` (`sleepy-rc/PATCH_SOURCES.md`
for the boot default, `sleepy-next/PATCH_SOURCES.md` for preview deltas). Update
`README.md` / `GUIDE.md` counts, versions, and compact range tables in both
packages whenever series metadata or hardware behavior changes — read the files
directly rather than copying counts or headings here. Do not invoke `agy` as a
default writer/reviewer subagent unless the user explicitly asks (AGY is opt-in
only).

## 2. Record provenance in PATCH_SOURCES.md

Every changed patch gets a ledger entry BEFORE committing: file name, author,
subject, source URL or commit hash; note revisions (for example, `0004` ... **v4**
(2026-08-02): ...). Sweep results: list "already in rc5", "duplicate of
existing", and "deferred" candidates.

## 3. Commit message format

- Subject: `type(scope): imperative summary`, under ~72 chars.
- Body: **Why** first (the problem, hardware impact), then **How** (concrete
  change and files touched).

Example:

```
refactor(pm): split PROFILE_PEAK changes into 0003 and 0004

Why: one patch mixing the GFXCLK ceiling float with the deep-sleep toggle was
hard to review and broke the COMPUTE profile path.

How: 0003 floats the GFXCLK ceiling; 0004 guards deep-sleep control to never
touch COMPUTE mode. Updated PKGBUILD/GUIDE.md/README.md/PATCH_SOURCES.md.
```

## 4. Commit the maintenance result

Stage only explicit intended files — **never run `git add -A` or `git add .`**,
which sweeps untracked tarballs, binaries, `.rej`/`.orig` files, and `repos/_*`
directories into the commit:

```bash
git add sleepy-rc/PKGBUILD sleepy-rc/PATCH_SOURCES.md ...
git status --short  # review: only expected .patch, docs, PKGBUILD, skill edits
python3 .claude/skills/kernel-verify/scripts/verify.py --tier fast
git commit -m "<subject>

<Why/How body>"
```

## 5. Validate the skills

Any session that adds or edits a skill must validate it against the Agent Skills
specification before committing:

```bash
python3 .claude/skills/docs-maintenance/scripts/validate_skills.py
```

It checks the rules that actually break discovery or loading: `name` length,
character set, hyphen rules and **whether it matches the directory name**;
`description` length and third-person voice; unrecognised frontmatter keys; body
length under 500 lines; and whether reference files stay one level deep and
carry a table of contents past 100 lines. Exit status: `0` clean, `1`
violations, `2` no skills directory found.

The specification is the authority, not this script — it is at
<https://agentskills.io/specification>. The authoring guidance, including the
third-person description rule and the progressive-disclosure patterns, is at
<https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices>.
