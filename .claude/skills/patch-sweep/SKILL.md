---
name: patch-sweep
description: Surveys upstream trees, patch mail, distro branches and drm/amd work items for hardware-relevant kernel changes, newer revisions, reverts and dropped carries. Produces a source-by-source triage report.
---

# Sweep upstream changes

Use the previous completed sweep in each target ledger as the starting
point. Overlap the time window to catch delayed postings and rebased refs.
Track the verified base, cutoff, source tip and failures. A discovery
request ends with a report. Apply candidates only within the requested scope.

## Cover all three passes

1. **Find new work.** Follow the [source inventory](references/sources.md).
   Include branches beyond the default, current and incoming DRM pulls,
   stable queues, mailing lists, distro series and Phoronix leads. For
   `drm/amd` inspect recently updated older issues, closed items, comments,
   commits and attachments. A successful response for page one is partial.
2. **Check every carry.** Follow the [revision checks](references/version-sweep.md).
   Search for withdrawals, objections and upstream reverts as well as newer
   versions. Compare content across force-pushes. Verify an apparent removal
   against history and the actual base.
3. **Check coverage.** Compare remote refs with local refs. Inspect non-tip
   commits, unmerged branches and the newest published linux-next tag.
   Verify each fetch independently. An empty result after a failed command,
   a missing tree or a stale shallow range is an incomplete check.

## Decide and report

Apply [hardware and dependency checks](references/triage.md). Verify
provenance and both apply tools at the correct series position with
`patch-audit`. Distinguish an inert hunk from an entirely inert patch.
Use separate verdicts when mainline and preview differ.

For each source report the checked range, new or updated candidates,
reverts, exclusions and gaps. Separate no relevant changes, failed fetch
and unchecked. For each proposal give its SHA or Message-ID, hardware effect,
dependencies, risk and recommendation. State what could change the decision.
Persist adopted work and important deferrals in the relevant ledger when
the task includes edits. Keep review-only requests read-only.
