---
name: kernel-verify
description: Checks sleepy-kernel patch lists, checksums, ledgers, packaged claims, skill files and cumulative applies before a commit or release. Interprets known preview skips and deep kernel tool results.
---

# Verify both packages

From the repository root start with the local fast tier. It covers both
packages by default. Narrow it with `--pkg sleepy-rc` or `--pkg sleepy-next`.

```bash
python3 .claude/skills/kernel-verify/scripts/verify.py --tier fast
```

- Check source parity, unique numbers, positional BLAKE2 sums, patch headers
  and hunk syntax, provenance, README counts and versions, symlinks and
  skill structure. The commit hook runs this tier only.
- Read every `WARN`, `KNOWN` and `SKIP`. An identifier warning still needs a
  provenance check. A baselined hunk error still needs a correct re-export.
  Retire exceptions after verifying a repair. Never broaden the baseline to
  make an unexpected failure green.
- Exit 0 means no required check failed. Exit 1 means failures and exit 2
  means an unusable environment. Use `--json` for structured results.

## Additional checks after patch or base changes

1. Run `python3 .claude/skills/kernel-verify/scripts/verify.py --tier series`.
   Both tags must exist in `repos/linux-next` for this wrapper. If mainline is
   missing, run the direct audit with `--repo repos/torvalds` per `kernel-build`
   and disclose the wrapper limitation. The direct script flags every skip.
2. Compare the exact set of failed IDs, their reasons and the resulting code
   to `.claude/skills/kernel-verify/known-issues.json` and the selected ledger.
   The wrapper accepts subsets
   of known preview skips. Investigate a vanished skip as well as a new one.
   Recheck absorbed and conflicting patches at every tag.
3. Use `--tier tools` to see installed analyzers. For deep checks prepare
   the matching tree with `(cd "$pkg" && makepkg -C -o)` after checking for
   local changes under `src/`. Set `tree` to the actual `$pkg/src/$_srcname`
   from the recipe and confirm the Makefile and configured headers exist.

```bash
python3 .claude/skills/kernel-verify/scripts/verify.py --tier deep --pkg "${pkg:?}" --tree "${tree:?}"
```

Use kernel `checkpatch.pl` on local patches, `sparse` and `W=1` on touched
directories. Avoid `cppcheck` for kernel macros. Deep checks can compile code.
Run `--tier all` for release verification with the proper tree for each
package. A single `--tree` covers only one deep build. Report omitted tools,
skipped checks and the separate packaged BTF check from `kernel-build`.
