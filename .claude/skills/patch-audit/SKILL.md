---
name: patch-audit
description: Audits, adds or replaces a named kernel patch, commit or series. Checks provenance, upstream reversions, duplicate code, dependencies and applicability at the correct series position.
---

# Audit a specific patch

## Establish the baseline

- Read the target `PKGBUILD` and ledger. Find the original commit or mail,
  revision, author, trailers, review thread and later reverts. See
  [upstream sources](../patch-sweep/references/sources.md).
- Resolve `linux-X.Y[-rcN]` to `vX.Y[-rcN]` or keep the exact `next-YYYYMMDD`
  tag. Use `repos/torvalds` for mainline or `repos/linux-next` for preview.
  Set `repo`, `tag`, an unused absolute `tree` under `repos/` and an absolute
  `candidate` path. Protect existing scratch trees.

```bash
git -C "${repo:?}" rev-parse --verify "${tag:?}^{commit}"
git -C "$repo" worktree add --detach "${tree:?}" "$tag"
```

Check the new worktree's root, HEAD and Makefile. Compare the clean tag to
the patch and inspect every touched symbol, member, caller and config guard.
Trace missing prerequisites. A staging-only file can mean a later API.
Check [hardware and hybrid constraints](../patch-sweep/references/triage.md).

## Prove the change

Replay preceding entries in order in the scratch tree. For a replacement,
stop before the old revision. Check both tools at the actual insertion point.

```bash
test -f "${tree:?}/Makefile" && git -C "$tree" apply --check "${candidate:?}"
(cd "${tree:?}" && test -f Makefile && patch -p1 --forward -F2 --dry-run < "${candidate:?}")
```

Read both statuses and full diagnostics. Investigate fuzz, rejects,
`Reversed` or `Skipping patch` before accepting a new carry. Check reverse
applicability as a clue. Search both series for related symbols, subjects
and authors. A clean forward check once duplicated `DB_RING_CONTROL`.
Compare actual definitions, call sites and resulting behavior against
the clean base and earlier carries. A miscounted hunk can silently omit
the rest of a file. Verify the last intended change in the applied tree.

For large subsystem ports, follow [host-hook rebasing](references/marie-rebase.md).
Never invent a diff, sign-off or missing prerequisite.

## Number and record an approved change

Use the next unused ID in the category. Inspect both ledgers and history
for retired gaps. Preserve the existing number for a revision.

| Range | Purpose |
|---|---|
| `0001–0049`, `0050–0099` | Local patches, then EDID and display mail |
| `01xx` | CachyOS squashes and singles |
| `09xx`, `92xx` | Preview PRT before GPU carries, then Salkim UserQ |
| `10xx`, `13xx`, `15xx` | GPU core and follow-ups |
| `11xx`, `14xx`, `12xx` | Display, display follow-ups, AMD power management |
| `19xx`, `20xx` | Block and I/O follow-ups, block and networking |
| `21xx`, `28xx`, `27xx` | Memory, follow-ups, preview zswap history |
| `22xx`, `23xx`, `24xx` | CPU idle, kbuild, core scheduler |
| `25xx`, `26xx` | x86 and PCI, reserved timers |
| `29xx`, `30xx` | VFS, platform and USB |
| `90xx`, `91xx`, `93xx` | Staging and UserQ, retry faults, local fixups last |

Keep upstream `From`, `Date`, `Subject` and `Signed-off-by` intact. For
authentic locally authored patches follow the project's human author and
matching sign-off convention (`Sleepy <sleepy@localhost>`). Include
`Assisted-by: Claude <noreply@anthropic.com>` for Claude assistance and
omit series numbering in local subjects. Verify authorization for sign-off.

Record provenance in `PATCH_SOURCES.md` before inserting the real path
`patches/<range>/NNNN-description.patch` in `source=()`. Refresh checksums.
Repeat the full cumulative audit and fast checks. Remove only the worktree
created for this audit when finished.
