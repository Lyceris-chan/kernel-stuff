---
name: patch-cleanup
description: Compares real kernel patches with the selected PKGBUILD and finds orphans, missing files, stale symlinks and build debris before an authorized cleanup.
---

# Reconcile a patch tree

Start with a report. Select `sleepy-rc` or `sleepy-next` independently.
Run this at the repository root after reviewing the local PKGBUILD.
The verifier evaluates both recipes in Bash and can refresh generated
basename symlinks. It reports source parity for the selected package.

```bash
pkg=sleepy-rc
python3 .claude/skills/kernel-verify/scripts/verify.py --tier fast --pkg "$pkg"
git status --short -- "$pkg"
```

1. Compare expanded `source=()` entries with real files under `$pkg/patches`.
   Use full relative paths. Ignore root `*.patch` symlinks. An empty or
   incomplete list is a failed check. Look at untracked work before
   classifying a file as an orphan.
2. For each difference, search the exact basename, ID, subject, ledger and
   git history. A skipped patch can still be a required preview carry.
   A missing file might be an in-progress rename. Match its intended
   revision before restoring it. Never overwrite another change.
3. Remove only explicitly authorized, confirmed files. Preserve live source
   entries, downloaded inputs, built packages, `repos/`, `retained/`, config
   tools, services and user work. Inspect rejects and logs before discarding
   build debris. Avoid wildcard removal or broad checkout commands.
4. Refresh checksums in the package if patch contents or sources changed.
   Run the fast tier again, audit the series after any change in membership
   and inspect the resulting diff. Report remaining mismatches explicitly.
