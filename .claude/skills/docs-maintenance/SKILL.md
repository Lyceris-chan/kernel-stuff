---
name: docs-maintenance
description: Updates sleepy-kernel release notes, package guides, patch ledgers and skill documentation. Checks counts and prepares a scoped commit when requested.
---

# Keep the release record accurate

Use the local Google guide in `.claude/style-guides/google-docguide/`
(`style.md`, `best_practices.md` and `philosophy.md`). Write short active
instructions in the second person. Prefer a single authoritative record.

- Record a patch's filename, author, subject, revision, date, SHA or
  Message-ID and adaptation in the target `PATCH_SOURCES.md` before adding
  it to `source=()`. Keep preview-specific deltas and skip reasons there.
  Include dispositions for rejected, absorbed and reverted candidates.
- Derive the base and counts independently for each package. Compare real
  patch files, expanded source entries, cumulative applies and the build
  log. The root symlink loop can inflate simple text counts. Always separate
  listed, applied and skipped totals.
- Update affected `docs/README.md`, `docs/GUIDE.md`, root `README.md` and
  `CHANGELOG.md` as needed. Keep highlights flat. Put durable incidents in
  `LESSONS.md` with reproducer, evidence and correction. Retain the full
  patch manifest only in the ledger. Verify claims against the actual code.
- For release reports compare against the requested baseline, which may be
  the booted kernel. Distinguish what changed, what was tested and what
  still needs a reboot. Exclude credentials and private endpoints.

```bash
python3 .claude/skills/docs-maintenance/scripts/validate_skills.py
python3 .claude/skills/kernel-verify/scripts/verify.py --tier fast
git diff --check
git status --short
```

If a commit is requested, inspect existing staged work and stage explicit
paths only — never run `git add -A` or `git add .`. Do not stage generated
root `*.patch` symlinks, source tarballs, package archives, build artifacts,
`.rej`/`.orig` files, `repos/_*` evidence or `_ember-audit/`. Review
`git diff --cached` for unrelated changes before committing. Use a short
`type(scope): imperative summary` subject. Explain the problem and impact
before implementation and verification. Push only when requested.
