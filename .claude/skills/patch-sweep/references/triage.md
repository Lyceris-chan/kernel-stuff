# Decide whether a change applies

## Match the active machine

Check the matching GPU's `ip_discovery` nodes under `/sys/class/drm/`,
the current boot log and the base's IP dispatch. Generic family labels
can select a different implementation.

| Block | Match on this desktop | Common false match |
|---|---|---|
| Navi 48 | GC 12.0.1, `gfx_v12_0.c` | GC 12.1 and datacenter ASICs |
| Display | DCN 4.0.1, `dcn401` | DCN30, DCN42, DCN42B and DCN60 |
| Power | MP1 14.0.3 selects `smu_v14_0_2_set_ppt_funcs` | generic `smu_v14_0_0` log label |
| Engines | MP0 14.0.3, SDMA 7.0.1, VCN 5.0 | SDMA 7.1 or VCN 4 |
| CPU | single-CCD Zen 4, CPPC and AMD P-state | multi-CCD scheduling and laptop quirks |

Inspect the packaged config and running state. Full `scx_cake` switching,
CAST reclaim, disabled ASPM or an absent zram device change the value of
a candidate. Follow shared code paths too. Check `select` dependencies,
built-in versus runtime command lines, and overrides in carried patches.

## Check the preview PRT and Salkim combination

Read the latest hybrid audit and open holds in `sleepy-next/PATCH_SOURCES.md`.
PRT `0900–0909` owns the VM update context, rollback and VA2. Kept Salkim
`92xx` patches supply UserQ lifecycle work. The competing VA_BATCH state
machine was removed. Trace every dependency and writer. A reader of
`completed_bind_seq` was useless without the omitted completion path.
Re-evaluate against upstream VM_BIND developments before lifting the hold.
Keep preview-specific fixups separate from mainline.

## Check a teardown hang

A bounded fence wait in `9311` left a second failure. After SIGKILL,
`amdgpu_flush` could stop VM entities while UserQ restore was still
submitting work. `9320` guards restore and `9321` completes late submissions
under the scheduler lock. Recheck both halves after rebasing. Inspect
`vm->last_seq_flush`, TLB flush and TTM waiters. Separate a stuck teardown
from a GPU reset. Verify the actual boot and loaded code before calling
a hang fixed. Use a disposable reproducer only when testing is authorized.

## Check upstream intent

Look for maintainers' objections and explicit reverts in commits and mail.
A newer posting or a clean reverse apply is inconclusive. Confirm hardware,
dependencies and actual code on the target tag. Document missing files or
prerequisites and defer unverified ports. Never silently omit a failed hunk.
