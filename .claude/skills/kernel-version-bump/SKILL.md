---
name: kernel-version-bump
description: Moves sleepy-rc to a verified mainline release or RC, or sleepy-next to a published snapshot. Handles base absorption, API drift, skip lists and release numbering.
---

# Change one kernel base

1. Record the current tag, package release, patch list and ledger before
   editing. For an availability question, stop after checking upstream.
   Check the remote tag, peeled commit and matching archive. If a day has
   no published snapshot, report the latest confirmed one. Distinguish a
   failed lookup from an absent tag.

```bash
git -C repos/linux-next ls-remote --tags --refs origin 'next-*'
git -C repos/torvalds ls-remote --tags origin "refs/tags/${tag:?}" "refs/tags/$tag^{}"
```

2. Update the requested package only. Reset `pkgrel` for a new version.
   Increment it for a new release on the same base. Verify the archive
   root matches `_srcname` and the Makefile matches the intended source.
   - Mainline uses `_major`, `_minor`, `_rcver`, `pkgver` and `_srctag`.
     Final `vX.Y` maps to `linux-X.Y` with empty `_rcver`. Match the literal
     `https://git.kernel.org/torvalds/t/` archive URL to the tag.
   - Preview uses `_srctag=next-YYYYMMDD`. **Update the literal snapshot
     URL too.** Only `_snapver` and `pkgver` follow the tag automatically.
     Keep dotted `YYYY.MM.DD` in the package and kernel release.
3. Run the direct `kernel-build` audit on the exact new tag. Separate
   absorbed, superseded, reverted, incompatible and genuinely broken
   patches. For each, compare the code on the clean base and at the
   patch's series position. Recheck even the ones that apply cleanly.
   Record the evidence before an authorized drop. Refresh a broken `01xx`
   via `patch-cachy-branches` and verify later dependents again.
4. A preview patch that applies on mainline can still call the wrong API.
   The `2036` networking port required `__sk_mem_raise_allocated` on the
   final base where preview used `__sk_mem_raise_allocated_reason`. Check
   signatures, config and the actual build before reusing a port.
5. Update the package ledger, release notes and counts. Run `updpkgsums`
   inside the package and repeat the cumulative audit. Reconcile preview
   skip IDs and reasons individually with the verifier. Run `kernel-verify`
   and, for a requested build, `kernel-build`. Report each regeneration,
   drop and deferral, including any unverified source.
