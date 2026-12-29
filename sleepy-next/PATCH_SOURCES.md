# sleepy-next patch provenance

`sleepy-next` builds `linux-sleepy-next`, the **linux-next snapshot preview**
package. It carries a copy of the same patch series as `sleepy-rc` in its own
`patches/` tree, but applies it to a linux-next daily snapshot instead of a
mainline `-rc` tag.

Per-patch provenance — source, upstream sha, mailing-list link, review status,
drop reasons — lives in **`sleepy-rc/PATCH_SOURCES.md`**, which stays the
authoritative ledger for the series. This file records only what differs in the
preview package. A patch's provenance does not change because the preview base
moved, so the full ledger is not duplicated here.

## Base

| | |
|---|---|
| Snapshot | `next-20261229`, commit `7fb701e686ca` (tag object `546307c6c647`) |
| Source | `https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/snapshot/next-20261229.tar.gz` |
| Snapshot tree `Makefile` | `7.4.0` — the base release, **deliberately not used in the release name** |
| Kernel release | `2026.12.29-1-sleepy-next` |
| Package | `linux-sleepy-next-2026.12.29-1` |

### Versioning: the snapshot date, not the base rc

`pkgver` is the snapshot date, derived from `_srctag` — `_snapdate=${_srctag#next-}`
(`20261019`) and `_snapver` respells it dotted (`2026.10.19`) — so a bump cannot
move the tag without moving the version.

**The dots are load-bearing, not cosmetic.** Both tools that consume the release
string require it to *begin* with dotted decimal notation:

| Tool | Requirement | Failure without it |
|---|---|---|
| `depmod` (kmod 34.2) | an `N.N` prefix; a bare `20261019-1-sleepy-next` is rejected as `Bad version passed` | post-install depmod hook fails, no module dependencies generated |
| `mkinitcpio` (42.2) | `kver()` validates the release extracted from the image against `^[[:digit:]]+(\.[[:digit:]]+)+` | initramfs build fails — **the kernel is left with no initramfs at all** |

A bare `20261019` therefore cannot be the release name. Dots are legal in
`pkgver`; only `-` is reserved, as the pkgver/pkgrel separator.

`prepare()` rewrites the snapshot's `Makefile` so `KERNELVERSION = 2026.10.19`.
Left alone, the tree composes `KERNELVERSION` from
`VERSION`/`PATCHLEVEL`/`SUBLEVEL`/`EXTRAVERSION` and stamps its **base** release
into the name: `next-20261019` is cut from `v7.3`, so the kernel would announce
itself as `7.3.0-1-sleepy-next` — the same upstream release as
`linux-sleepy-rc`'s genuine `7.3.0-1-sleepy-rc`, colliding with it in tools that
compare only the upstream version.

Only the release *string* moves. `version.h` derives `LINUX_VERSION_CODE` from
`VERSION`/`PATCHLEVEL`/`SUBLEVEL` (`Makefile`: `filechk_version.h`), **not** from
`KERNELVERSION`, so those stay `7`/`3`/`0` and out-of-tree version checks keep
working. `include/generated/utsrelease.h` and every `modules_install` path read
`KERNELRELEASE`, which is regenerated from `KERNELVERSION`, so `uname -r`, the
module directory and the packaged paths all agree.

`prepare()` asserts the rewrite landed and aborts the build if it did not, rather
than shipping a kernel that misreports its own release.

The tree's own `localversion-next` (containing `-next-20261019`) is still
deleted: the date is already `KERNELVERSION`, so keeping it would print it
twice.

## Preview-specific deltas

### 1. Patches that do not apply are SKIPPED, not failed

`prepare()` dry-runs every patch and skips it outright when it does not apply, so
a snapshot that has moved past the series still produces a build. The series is
reconciled on every snapshot bump: on `next-20261019`, **139 patches apply in
order** and the absorbed or superseded carries are no longer listed (see *Base
bump to `next-20261019`* at the end of this file). The skip mechanism remains as
a safety net for a snapshot that moves again before the next reconciliation.

Skipping is only safe for a **self-contained** patch. A patch that *declares* a
symbol another patch *uses* must not be skipped while its consumer applies —
that yields a compile error rather than a clean miss. Where the series had such
an interdependent group, the whole group is excluded instead (see 2).

### 2. Excluded from `source=()`: the amdgpu TLB-invalidation rework

`1008`, `1012`, `1013`, `1014` and `1017` are **not listed** in the preview
`source=()`. All five are retained in full in `sleepy-rc`.

| Patch | Role | Applies to `next-20261019`? |
|---|---|---|
| `1008` | adds `amdgpu_buffer_funcs::tlb_inv_num_dw` and `amdgpu_emit_tlb_inv()` | no (1 of 2 hunks fails) |
| `1012` | sdma7 TLB-invalidation consumer | yes |
| `1013` | core TLB-invalidation helper | yes |
| `1014` | further gmc tlb-inv helpers | no (fails both directions) |
| `1017` | gmc12 TLB-invalidation consumer | yes |

`1008` still does not apply, while `1012`/`1013`/`1017` do — and those consume
exactly the struct member and helper that `1008` introduces. Carrying the group
partially does not compile:

```
drivers/gpu/drm/amd/amdgpu/amdgpu_ttm.c:2634:42: error: no member named
    'tlb_inv_num_dw' in 'struct amdgpu_buffer_funcs'
drivers/gpu/drm/amd/amdgpu/amdgpu_ttm.c:2641:2: error: call to undeclared
    function 'amdgpu_emit_tlb_inv'
```

Excluding the whole group is the coherent choice — a partially applied rework is
worse than none of it. Checked before excluding: no other carried patch
references `tlb_inv_num_dw`, `amdgpu_emit_tlb_inv` or `gmc_v12_0_tlb_inv*`.

### 3. Excluded from `source=()`: the amdkfd fault-window carry (`9060`)

`9060` ("drm/amdkfd: skip migration when the fault window is already in VRAM") is
**not listed** in the preview `source=()`; `sleepy-rc` retains it.

The snapshot already contains the change, so the patch applied anyway — its
context anchors survived — and inserted a *second* copy of
`svm_range_window_resident()` into `kfd_migrate.c`:

```
drivers/gpu/drm/amd/amdgpu/../amdkfd/kfd_migrate.c:437:1: error:
    redefinition of 'svm_range_window_resident'
```

**This is the "applies, therefore fine" trap.** A clean apply is not evidence
that a patch is still needed: when upstream absorbs a carry, the hunk's context
survives and the patch becomes a duplicate rather than failing. Confirmed by
content, not by subject — the pristine snapshot's `kfd_migrate.c` already
defines the function, and the patched tree ends up with two bodies.

A whole-series check for duplicated function *bodies* — matching a definition
line to a following `{`, so prototypes and macros are not miscounted — flags
`9060` and nothing else among the 100 applied patches.

### 4. `2419` (BORE) rebased for the snapshot's `update_protect_slice()`

One hunk was **added** to the carried BORE patch. This is a rebase of our own
series, not a new patch; it reuses BORE's existing idiom verbatim.

The snapshot gained `update_protect_slice()` (base `kernel/sched/fair.c:1142`),
which reads `normalized_sysctl_sched_base_slice`. BORE wraps the sibling
`set_protect_slice()` in `#ifdef CONFIG_SCHED_BORE` / `#else` and supplies its
own `sysctl_sched_base_slice`; under `CONFIG_SCHED_BORE=y` the `#else` arm is
dead, so `normalized_sysctl_sched_base_slice` is never declared:

```
kernel/sched/fair.c:1174:14: error: use of undeclared identifier
    'normalized_sysctl_sched_base_slice'; did you mean 'sysctl_sched_base_slice'?
```

The added hunk gives `update_protect_slice()` the same wrapper
`set_protect_slice()` already has, so both resolve to BORE's slice under BORE,
and to upstream's normalized slice otherwise. Applying the rebased patch to a
pristine snapshot `fair.c` leaves no `.rej`, and neither remaining
`normalized_sysctl_sched_base_slice` use sits outside an `#else` arm.

### 5. `0101` (BBR3) and `2101` (LRU-MARIE) rebased onto the snapshot

> **Historical — this is the `next-20261009` rebase.** The base has since
> moved to `next-20261016`, where both were rebased again; see *Base bump to
> `next-20261016`* at the end of this file. The method notes here still hold.

Both carries failed to apply to this base and were skipped. Both are now rebased
and apply with **zero failed hunks**. Method for each: reproduce the tree at the
patch's exact position in `source=()` (`0101` is entry 17, `2101` entry 122),
apply, fix the tree so it is *correct*, then regenerate the patch from
`git diff HEAD`. Working at the end state instead reports failures that are not
real — later patches touch the same files, and `2033` also edits
`tcp_output.c`.

**`0101-cachy-bbr3` — 6 failing hunks, all the same change.** Upstream has
already converted the `min_tso_segs` congestion-control callback to
`tso_segs`: `include/net/tcp.h` declares `u32 (*tso_segs)(struct sock *sk, u32
mss_now)` (identical type — `u32` is `unsigned int`), `tcp_output.c`'s
`tcp_tso_segs()` already calls `ca_ops->tso_segs`, and both `tcp_bbr.c` and
`bpf_tcp_ca.c` already register it. So those five hunks are dropped.

The sixth **had to be dropped for a different reason**: it applied, and added a
*second* `bbr_tso_segs()` next to upstream's — two file-scope definitions, the
same redefinition trap as `9060`. It is redundant because `tcp_bbr3.c` is
self-contained: it has its own `bbr_tso_segs()` and its own
`tcp_congestion_ops` named `"bbr3"`.

`tcp_bbr.c` and `bpf_tcp_ca.c` therefore drop out of the patch entirely. But
**one hunk could not simply be deleted**: the `tcp.h` hunk also adds
`skb_marked_lost`, which upstream does *not* have and which `tcp_input.c:1342`
and `tcp_bbr3.c` (definition, registration, `BTF_ID_FLAGS`) all require. It was
rewritten to add only that field.

`bbr_tso_segs` now exists in both `tcp_bbr.c` and `tcp_bbr3.c`, both
`__bpf_kfunc static` — that is the documented BBR/BBR3 kfunc-symbol situation,
and it stays safe only while `CONFIG_TCP_CONG_BBR` is unset, which it is.

**`2101` LRU-MARIE — 5 failing hunks.** Four are context drift:

- `mm/Kconfig` — upstream added `def_bool y` to `LRU_GEN_WALKS_MMU`, so the
  anchor moved. Block re-inserted before `config LOCK_MM_AND_FIND_VMA`.
- `mm/swap.h` — `__swap_writepage()`, the original anchor, no longer exists;
  the `kcompressd()` declaration (definition is `mm/page_io.c:455`) now follows
  `swap_write_submit()`.
- `include/linux/memcontrol.h` — upstream rewrote
  `mem_cgroup_get_zone_lru_size()`: `const` lruvec, `long val`, a
  `WARN_ON_ONCE(val < 0)` guard. MARIE's hook was re-expressed against the new
  body, which required `const`-qualifying `lru_marie_zone_size_read()` and its
  static helper `marie_lruvec_zone_size()` — both read-only.
- `mm/page_alloc.c` — two real merges, not just drift. Upstream added an
  `unsigned int reclaim_order` parameter *and* a `reclaim_order == order`
  term to the progress condition, so MARIE's `bool did_some_progress` ->
  `unsigned long nr_progress` change had to be carried alongside both, and the
  call site updated. MARIE's refault-treadmill accounting and its
  `#ifdef CONFIG_LRU_MARIE` swap-backend-failure OOM trigger are both retained.
  **The refault half is not cosmetic**: an applied hunk already writes
  `ac->last_refaults`, so dropping it would leave the counter written and never
  read — silently disarming the thrash detector, which `LESSONS.md` records
  being wrongly muted once already.
- `mm/vmscan.c` `move_folios_to_lru()` — upstream gained a `do_rotate`
  tail-add: `if (...) lruvec_add_folio_tail(); else lruvec_add_folio();`. That
  axis is orthogonal to MARIE's tracked-vs-orphan axis, and
  `lru_marie_orphan_add()` already takes a `bool tail` (MARIE's own `folio.c`
  passes both `true` and `false`), so the two merge cleanly: an untracked
  orphan takes the tail path through the helper's `@tail`, a tracked folio is
  warned about and handed back to Marie, and the non-Marie path keeps upstream's
  tail behaviour.

### 6. Added — `2700`/`2701`, the zswap request-contention series

`[PATCH v2 0/2] mm: zswap: reduce request contention on loads` (Usama Arif).
Carried in the **preview only**; it does not apply to `v7.3-rc6`, which is why
`sleepy-rc` does not have it.

| | |
|---|---|
| `2700` | *mm: zswap: use separate compression and decompression requests* |
| `2701` | *mm: zswap: use stack requests for synchronous decompression* |

**v2, not v1.** The ledger originally recorded only the v1 posting (2026-10-05,
`<20261006002307.2669023-1-usama.arif@linux.dev>`). Usama Arif posted **v2 on
2026-10-09** (`c98f639a22`, `e9b4a3996d`), with further review from Nhat Pham and
Sergey Senozhatsky on 2026-10-10. Always check for a later revision before
carrying a series.

Provenance: `Signed-off-by: Usama Arif <usama.arif@linux.dev>`; `Acked-by: Nhat
Pham <nphamcs@gmail.com>` on `2701`. Nhat Pham maintains zswap.

The problem, from `2700`'s message: stores and loads serialize on the same
per-CPU acomp request and mutex, so a low-priority store preempted after the
codec drops its stream lock keeps holding the mutex, and a higher-priority load
on that CPU waits. The fix gives compression and decompression their own
request, completion wait and mutex; synchronous codecs then decompress on an
on-stack request. **All in-tree software compressors qualify, and zstd is what
this machine runs.**

**Verified at its real series position, not against a pristine tree.** Eight
carried patches also touch `mm/zswap.c` (`2173`, `2174`, `2177`, `2190`-`2193`,
`2196`), so a pristine-tree test would prove nothing. The tree was rebuilt with
`source=()` indices 0-170 applied, and both patches then pass `git apply
--check` **and** `patch -p1 --forward -F2 --dry-run` with zero failed hunks.
The result carries `struct zswap_comp_ctx` and `MAX_SYNC_COMP_REQSIZE`.

**New range `2700-2799`** (mm/swap: zswap, xswap). `21xx` is full apart from
`2199`, and every other gap in it is a *vacated* number — the dropped MGLRU
batch (`2131`-`2137`), absorbed carries — which must not be reused, since the
gap is the evidence that something was tried. The series opens a new range
rather than splitting across one.

**Also noted in the same thread, not triaged**: `[PATCH v8 14/30] mm: zswap:
reject high-order swap cache allocations backed by zswap` (Usama Arif), and
Baoquan He's xswap v4 series.

### 7. Cmdline

`amdgpu.dcdebugmask=0x800` (DC_DISABLE_IPS) is **dropped in the preview only**;
`sleepy-rc` keeps it. The preview exists to exercise the snapshot's display code
with IPS left enabled rather than masked off by the 7.3-era workaround.

```
cpuidle.governor=nap amd_pstate.epp_boost=1 pcie_aspm=off amdgpu.aspm=0 amdgpu.runpm=0
```

### 8. sched_ext disabled on `next-20261019`

`CONFIG_SCHED_CLASS_EXT` and `CONFIG_EXT_SUB_SCHED` are disabled in the preview
for this snapshot. The snapshot's sched_ext tree has two merge gaps:

- `free_dsq_irq_workfn()` in `kernel/sched/ext/ext.c` uses `dsq->pcpu`, but the
  field is `pcpu_user` in `include/linux/sched/ext.h`.
- `scx_reenq_wait_dispatching()` is called in `ext.c` but defined nowhere in the
  tree.

BORE is the live scheduler on this machine and sched_ext is unused, so the
preview builds without it; `sleepy-rc` keeps `CONFIG_SCHED_CLASS_EXT=y`.
Re-enable when a later snapshot's sched_ext tree is consistent.

## Base bump to `next-20261016` — 2026-10-17

The move staged on 2026-10-15 and reverted on 2026-10-16 is now done, with the
BORE hunk deletion, the LRU-MARIE rebase and the CachyOS `0101` refresh landed
as one atomic step, as the earlier entry prescribed.

**Measured cost, full series, `patch -p1 --forward --dry-run` at the series
position (the same loop `prepare()` runs): 109 applied, 147 skipped, 0 failed**
— for 256 `source=()` entries. (The 253/145 figures recorded when the bump
landed were re-measured after the cleanup at the end of this file; the applied
count is unchanged because dropping `9040` and adding `1176` cancel out.) The earlier sizing tables (`next-20261009`: 102
applied of 241 carries) were taken before the 13 patches adopted on 2026-10-17,
so the counts are not directly comparable; what matters is `failed=0`, because
`prepare()` skips rather than fails and a silent skip is the failure mode this
ledger exists to catch.

### 1. `0101` (bbr3) regenerated for this base

One hunk or the whole squash fails on `include/linux/tcp.h`: the base gained an
`#ifdef CONFIG_BPF` block (`bpf_tcp_ops_flags`) between `recvmsg_inq : 1` and
`__cacheline_group_end(tcp_sock_read_txrx)`, so the anchor for the
`fast_ack_mode:1` bitfield moved. The bitfield was re-spliced into the new
layout and the squash regenerated from the tree at its series position (the 17
preceding `00xx` entries), per the `patch-cachy-branches` skill.

**Regenerated from this package's own text, not from sirlucjan.** The source
(`bbr3-cachyos-patches-sep`, `9c29aa44556d`, unchanged since 2026-10-15) was
applied fresh at the same position to check, and it reintroduces the
`net/ipv4/tcp_bbr.c` hunks the previous rebase deliberately dropped — the
`min_tso_segs` → `tso_segs` conversion this base already has. Re-squashing from
source would have to re-derive that adaptation; regenerating from the adapted
text does not.

**Dry-run against a *pristine* tree is not a verdict here.** The failing
`include/net/tcp.h` hunk (`Hunk #9 FAILED at 1390`) appears only against a
pristine `next-20261016`; at the real series position the 17 preceding patches
have already changed that region and it applies. This is the skill's "generate
the squash against the actual series state" rule, observed live.

### 2. `2419` (BORE) — hunk #7 deleted

The hunk added on 2026-10-12 (`@@ -1142,5 +1171,9 @@`, wrapping
`normalized_sysctl_sched_base_slice` in `#ifdef CONFIG_SCHED_BORE` inside
`update_protect_slice()`) is **obsolete on this base**: the scheduler rework
landed in the 15→16 window and `update_protect_slice()` no longer reads that
symbol. Verified both directions at `2419`'s position on `next-20261016`:

| Patch | Result |
|---|---|
| preview `2419` (hunk #7 deleted) | **0 rejects**, 0 fuzz |
| `sleepy-rc` `2419` (hunk #7 kept) | **2 rejects** — the hunk has no anchor |

The deletion is still base-specific and must not be copied to `sleepy-rc`:
`v7.3-rc7` keeps the old `update_protect_slice()`, where the wrapper is still
required. **This is a live preview-only delta** — if a later `sleepy-rc` bump
takes the scheduler rework, the same deletion must be applied there.

### 3. `2101` (LRU-MARIE 0.12.0) rebased onto the snapshot — six sites

> **Historical — superseded by §4 (LRU-MARIE 1.0.0-rc1) below.**

The `sleepy-rc` copy (the author's own `0.12.0` for `7.3-rc7`) applies to its
base with zero rejects; this base needs six host hooks re-anchored, exactly the
set diagnosed on 2026-10-16. Applied at its position in a graft tree, fixed,
regenerated with `git diff` against a committed baseline.

| # | Site | What was done |
|---|---|---|
| 1 | `include/linux/memcontrol.h` | **Correction to the earlier diagnosis:** the body is *not* in `mm/folio.c` — the accessor is a `static inline` in the header itself, rewritten upstream to `long val` + `container_of_const()` + a `WARN_ON_ONCE(val < 0)` guard. MARIE's hook was re-expressed against that body |
| 2 | `mm/Kconfig` | `LRU_MARIE` / `LRU_MARIE_DEFAULT_ON` / `LRU_MARIE_DEFRAG` block re-anchored after `config LRU_GEN_WALKS_MMU`'s closing `# }`, before `config LOCK_MM_AND_FIND_VMA` |
| 3 | `mm/page_alloc.c` | `should_reclaim_retry()` — MARIE's `unsigned long nr_progress` + refault-treadmill body merged **with upstream's new `!order_defrag_promoted(order, ac)` term**, which must survive; anchor now at `:4646` |
| 4 | `mm/page_alloc.h` | `unsigned long last_refaults;` added to `struct alloc_context` after the `reclaim_compact_order` field upstream added |
| 5 | `mm/swap.h` | `int kcompressd(void *p);` declared after `__swap_writeout()`; the reject's `__swap_writepage` anchor no longer exists in the tree |
| 6 | `mm/vmscan.c` | `move_folios_to_lru()`'s tail now has the `do_rotate` pair, so **both** branches are wrapped — `lruvec_add_folio_tail()` with `lru_marie_orphan_add(..., true)` and `lruvec_add_folio()` with `..., false` |

**Three more sites only surfaced at compile time, not as rejects.** The
seven-window churn removes symbols the author's `7.3-rc7` text names, and a hunk
that references a removed symbol still *applies* — its context is unchanged.
The build stopped in `mm/page_io.o`; the third would have hit one object later:

| Symbol | Site | Fix |
|---|---|---|
| `__swap_writepage()` | `mm/page_io.c`, in the `do_swapout()` Marie adds | renamed to `__swap_writeout()` |
| `PF_KSWAPD` | `mm/page_io.c`, `kcompressd()`'s flag setup | dropped; upstream's own `kswapd()` now sets only `PF_MEMALLOC` |
| `VM_SPECIAL` | `mm/lru_marie/walker.c` | the composite macro is gone; spelled out as `VM_IO \| VM_DONTEXPAND \| VM_PFNMAP \| VM_MIXEDMAP`, which is exactly what it expanded to (`VMA_SPECIAL_FLAGS` on `v7.3-rc7`) |

The first two are the ones this ledger already recorded as rebase traps; the
previous rebase made the identical changes, so the wording of the `PF_KSWAPD`
comment is reused verbatim. Confirmed by compiling `mm/page_io.o` and the whole
`mm/lru_marie/` directory (including the four SIMD `.S` files) before the full
rebuild, rather than by another seven-minute build cycle.

**And then scan the whole patch for symbols the base no longer has.** Every
function-like identifier the patch's *added* lines call (1014 of them) was
resolved against the applied tree with `rg -w` — none is undefined — which is
the check that would have caught all three of the above before the build did.
Note this must run against the **filesystem**, not `git grep`: the patch creates
`mm/lru_marie/*` as untracked files in a graft tree, and `git grep` cannot see
them.

**Running the previous rebase's diff against the new one is the cheapest way to
find these.** Both the `__swap_writeout` rename and the `PF_KSWAPD` removal were
already solved once in this package's own history; diffing the old and new
`2101` showed them immediately.

**The `memcontrol.h` hook needed a const-qualification, as it did on the last
bump.** The host accessor takes `const struct lruvec *`, MARIE's
`lru_marie_zone_size_read()` takes `struct lruvec *`, so the declaration in
`include/linux/memcontrol.h` and both the helper `marie_lruvec_zone_size()` and
`lru_marie_zone_size_read()` in `mm/lru_marie/core.c` are const-qualified. This
is the standing exception to "`mm/lru_marie/*` stays byte-identical to the
author's" — it is a type adaptation to the host, not a change to Marie's
algorithm, and it has now been applied on two consecutive bumps. `lruvec_pgdat()`
already takes a const pointer, so nothing else in the helper needed changing.

**Git-diff hygiene:** `git diff HEAD` in a graft tree picks up the `.orig` files
GNU patch leaves on an offset. One regeneration came out 156 KB instead of
14 KB with 44 `*.orig` deletions in it. Purge `.orig`/`.rej` **before**
`git add -A`, and if it is already too late, `git diff HEAD -- . ':(exclude)*.orig'`.

### 4. `2101` upgraded to LRU-MARIE 1.0.0-rc1 — nine host sites and three compile fixes

The 0.12.0 carry in §3 is superseded. The author's 1.0.0-rc1 patch (against
7.3-rc7) was applied at the same position — entry 134, 133 preceding — and
rebased against `next-20261016`. `mm/lru_marie/*` stays byte-identical except
the standing const fix; everything else is a host hook.

| # | Site | What was done |
|---|---|---|
| 1 | `include/linux/memcontrol.h` | declaration const-qualified; `lru_marie_zone_size_read()` call re-expressed against the preview's `long val` + `WARN_ON_ONCE()` body |
| 2 | `mm/lru_marie/engine/hooks.c` | `marie_lruvec_zone_size()` and `lru_marie_zone_size_read()` const-qualified (the same one-line fix as 0.12.0; the helper moved from `core.c` to `engine/hooks.c`) |
| 3 | `include/linux/zswap.h` | `zswap_folio_reused()` declaration and `!CONFIG_ZSWAP` stub added around the preview's range-based `zswap_invalidate()` signature |
| 4 | `mm/Kconfig` | `LRU_MARIE` block re-anchored before `config LOCK_MM_AND_FIND_VMA` |
| 5 | `mm/page_alloc.h` | `last_refaults` added to `struct alloc_context` after `reclaim_compact_order` |
| 6 | `mm/swap.h` | `kcompressd()` declared after `__swap_writeout()` (`__swap_writepage` does not exist here) |
| 7 | `mm/page_alloc.c` | `should_reclaim_retry()` takes `unsigned long nr_progress` and keeps the preview's `!order_defrag_promoted(order, ac)` term |
| 8 | `mm/vmscan.c` | both `move_folios_to_lru()` putback arms carry the MARIE orphan/tail split (the §3 block reused verbatim) |
| 9 | `mm/zswap.c` | incompressible-slot logic adapted to the preview's folio-based `zswap_store_page()` and range `zswap_invalidate()`; `zswap_folio_reused()` added after `zswap_store()` |

**Three compile-only fixes, exactly the §3 set.** They apply — the context
matches — but name symbols this base removed; a targeted grep and the
added-line identifier scan found them before a build:

| Symbol | Site | Fix |
|---|---|---|
| `__swap_writepage()` | `mm/page_io.c`, `do_swapout()` | renamed to `__swap_writeout()` |
| `PF_KSWAPD` | `mm/page_io.c`, `kcompressd()` | dropped; the comment reuses §3's wording |
| `VM_SPECIAL` | `mm/lru_marie/engine/walker.c` | spelled out as `VM_IO \| VM_DONTEXPAND \| VM_PFNMAP \| VM_MIXEDMAP` |

**Verified on a fresh `next-20261016` graft:** the 133 preceding entries
applied with prepare semantics (59 applied, 74 skipped as already present),
then `2101` applied with **0 failed hunks and 0 `.rej`**; the three compile
symbols are present in the fixed tree. Hooks checked:
`lru_marie_zone_size_read` in `memcontrol.h`, `kcompressd` in `swap.h` and
`page_io.c`, `nr_swap_write_failed` in `page_io.c`, `include/linux/lru_marie.h`
created. Every function-like identifier on the patch's added lines resolves in
the applied tree.

**Three of the other new carries also skip on this snapshot, for reasons that
are not absorption:**

| Patch | Why it skips here |
|---|---|
| `2046` (nvme clamp revert) | `drivers/nvme/host/pci.c` already calls `dma_max_mapping_size()` — the revert's result is present; only its hunk context drifted, so neither forward nor reverse is clean |
| `2049` | The snapshot's `struct nvme_uring_cmd_pdu` is `{ req, bio }` only; status/result moved to `io_uring_cmd_set_res32()` in `end_io`. The patch's `pdu->status` propagation needs a semantic port, not a rebase |
| `2050` | Same API change: the local-IOPOLL path completes via `__io_uring_cmd_done()` and the pdu carries no status/result. Deferred |

`2047`/`2048` apply here, so the request-freeing half of the copyback series
is live in the preview; the error-propagation half is not.

The zswap range patches `2191`–`2193` are copied from `sleepy-rc`, where they
were rebased around 1.0.0-rc1's zswap changes; here all three are absorbed by
the snapshot and skip.

### 5. Dead carries still in `source=()`

Three patches in this package are now **fully absorbed upstream** and skip on
every build — reverse-applicability confirms the content is in the pristine
`next-20261016` tree:

| Patch | Subject | Evidence |
|---|---|---|
| `1174` | display: Fix direct scanout alpha on some DRM_FORMATs | `amdgpu_dm_plane.c` has `per_pixel_alpha`; reverse-applies |
| `9078` | userq: only accept doorbell BOs as queue doorbell | reverse-applies; the ledger already recorded the content as present |
| `9079` | userq: return the `memdup_user()` error | `mes_userqueue.c` has all three `memdup_user()` calls; reverse-applies |

They are **left in place** — removing a patch needs explicit user approval
(`CLAUDE.md` YOU MUST NOT 8). They cost nothing at build time (they are
skipped) but they are dead weight in the series, and their numbers could not be
reused even if they were removed, since a vacated number is evidence.

## Cleanup 2026-10-17 — three dead carries removed, `9040` excluded

The user authorised dropping what upstream has made irrelevant.

### Removed — `1174` (scanout alpha), `9078`, `9079`

All three were **preview-only** (sleepy-rc never carried any of them), and all
three reverse-apply cleanly against the pristine `next-20261016` tree — the
snapshot already contains the changes. Deleted from `patches/` and `source=()`.
Their numbers are **vacated**: `1174` is the runtime-PM patch in `sleepy-rc`
only, and `9078`/`9079` must not be reused.

### Excluded from `source=()` — `9040`

`9040` (free userptr HMM ranges on the CS error path) is still needed by
`sleepy-rc`, but this snapshot supersedes it: the base's `amdgpu_cs_ioctl()`
already has an `error_free_user_pages:` label that frees the ranges and NULLs
`e->range` before `amdgpu_cs_parser_fini()` runs. Applying `9040` on top adds a
second free loop that always sees NULL — harmless (`amdgpu_hmm_range_free()`
returns on NULL) but redundant. The file stays in `patches/` as part of the
shared series, which is the same treatment `9060` gets.

### Restored — the runtime-PM `1174`

The preview's `1174` was the scanout-alpha patch, a *different* patch from
`sleepy-rc`'s `1174` (the runtime-PM leak fix adopted on 2026-10-16), so the
preview had been **missing** the runtime-PM fix since it was adopted — the two
packages were carrying different files under the same number. With the dead one
deleted, the rc's `1174` now has its own file here and is listed in `source=()`;
it applies cleanly to the pristine snapshot. The number is now consistent across
both packages.

### Everything else stays listed

81 of the preview's carries are already present in the snapshot (see the
matching section in `sleepy-rc/PATCH_SOURCES.md`). They remain in `source=()`
and skip at build time — that is the preview's design, and removing them would
break the shared-series invariant for no runtime gain.

### Fourth pass 2026-10-17 — seven shared additions, six skip here

The seven patches adopted in `sleepy-rc/PATCH_SOURCES.md` (fourth pass) are
copied here per the shared-series invariant. On the `next-20261016` base:

| # | Preview result |
|---|---|
| `1090` | Skipping — the drm_exec fix is already in the snapshot |
| `1091` | **Applies and builds** — the only new code on this base |
| `2802` | Skipping — the swap-readahead change is already in the snapshot |
| `2900` | FAILED context — the snapshot's `copy_fs()` signature already differs; `2901` is detected as applied, so the net change is present |
| `2901` | Skipping — already in the snapshot |
| `9087` | Skipping — already in the snapshot |
| `9088` | FAILED context — the snapshot already has the staging variant of the SDMA padding change; the shared patch's `sdma_v7_0` hunk does not match its `sdma->burst_nop` guard |

`prepare()` skips every non-applying entry, so none of these is a build
failure. The new range `2900–2999` is the shared VFS/core range.

### 2026-10-18 — shared addition `2508`

`2508` (x86/insn-eval: fix shadowed segment index in
`get_seg_reg_override_idx()`, torvalds `32c52ec87d62`) is copied here per the
shared-series invariant. It applies cleanly to the `next-20261016` series tree —
forward clean with both `git apply --check` and GNU `patch`, reverse fails — so
the preview builds it too. It is absent from the snapshot's own `insn.h`.
(`2507` is not used: it belonged to the vacated September x86 PAT group.)

### Current shape

| | |
|---|---|
| Files in `patches/` | 150 |
| Entries in `source=()` | 143 |
| Excluded from `source=()` | 7 — `1008`, `1012`, `1013`, `1014`, `1017`, `9060`, `9040` |
| Preview-only adds | none; the zswap request stack (`2700`/`2701`) is absorbed by this snapshot |
| Preview-only carries | none; the 7.3-bump carries are absorbed and removed (see *Base bump to `next-20261019`*) |

## 2026-10-19 — 7.3 bump: nine preview-only carries, four shared additions, `1084` v2

`sleepy-rc` moved to `Linux 7.3` final and dropped nine patches that the release
absorbed. The preview base is unchanged (`next-20261016`), so those nine stay
in this package. The rc-bump section in `sleepy-rc/PATCH_SOURCES.md` records
their upstream commits.

| # | Result on this base |
|---|---|
| `1086`–`1090` | Already in the snapshot; `prepare()` skips them |
| `2508` | Applies; the snapshot's `insn.h` still lacks the fix |
| `2900` | Context failure; the snapshot's `copy_fs()` already differs |
| `2901` | Detected as applied; the net change is present |
| `9085` | Already in the snapshot; skips |

Four shared additions are copied here:

| # | Result on this base |
|---|---|
| `1092` | Applies after `1082`; both are in `source=()` in numeric order |
| `1178` | Applies |
| `1179` | Applies |
| `9089` | Applies |

`1084` moved from v1 to v2 (Christian König's requested unification). The
snapshot does **not** contain v1, and the v2 patch applies cleanly to the
pristine base, so the preview builds v2 as well. `pkgrel` moves from 2 to 3 to
reflect the new package contents.

`9082` (amdkfd: wait for a GPU reset before freeing a BO) was removed from both
packages on 2026-10-19 after Christian König's NAK. See the governance finding
in `sleepy-rc/PATCH_SOURCES.md`. The number is vacated.

### Retry-fault v1 → v4 (2026-10-19)

The shared series now carries upstream v4 (`9100`–`9110`) in place of the v1
series (`9011`–`9016`, `9018`–`9024`). The preview follows the rc ledger's
replacement section; `prepare()` applies or skips the v4 patches on this
snapshot exactly as it does the rest of the series.

`1093` (the gfxoff debugfs out-of-bounds write) is copied here too; it applies
to the pristine snapshot base. The earlier "already in the base" verdict was
wrong — the `0x7` guard it matched belongs to other gfxoff handlers.

## Base bump to `next-20261019` — 2026-10-19

Linux 7.3 was released on 2026-10-18 and the first post-release snapshot,
`next-20261019`, is cut from `v7.3`. The package moves from `2026.10.16-3` to
`2026.10.19-1`, and the series is reconciled against the new base rather than
left to skip at build time.

### Method

Test every entry in the 275-patch preview series against a pristine
`next-20261019` worktree in both directions with GNU `patch -F2`, then confirm
every apparent absorption with a content probe: the `+` lines a patch introduces
must be present in the base. The final series applies in order: **129/129
clean**.

The reverse test alone is not authoritative. `1093` reverse-applied at a
different `gfxoff` handler, the same wrong-function match that misled the
2026-10-15 sweep; the identifier probe kept it. The content-probe fraction
alone also misclassified it: its added lines (`size & 0x7`, `buf += 8`) exist in
the other `gfxoff` handlers, so the fraction was high while `count_read()` still
had `0x3` and `+= 4`. The function-specific check kept it. `9109`/`9110`
reported `Skipping patch` individually but failed in sequence on the old audit;
the individual content probe showed their merged form in the base, so they are
dropped.

### Dropped — 153 patches

| Group | Count | Reason |
|---|---|---|
| Reverse-applies to the base | 89 | the change is already in `next-20261019` |
| Forward `Skipping patch` | 26 | same; GNU patch detected the post-image |
| Content ≥ 85 % present | 16 | superseded by the base's newer form of the same change |
| Explicit supersession / absorption | 22 | listed below |

The absorbed set includes most of the 7.4 AMD DRM pull (`8e2d7e8d7580`,
`amd-drm-next-7.4-2026-10-08`): the retry-fault v4 `9100`–`9108`, the display
HDMI/VRR set (`0050`, `0055`, `0058`, `0059`, `0061`, `1136`, `1152`, `1154`,
`1165`, `1168`, `1171`, `1172`), and the userq lifecycle fixes. The base's
`pm` tree carries the merged CPPC hardening (`1210`–`1229`); its `mm` tree
carries the zswap rework (`2173`, `2174`, `2177`, `2190`–`2196`, `2700`,
`2701`) and the GUP/khugepaged changes; its `kbuild` tree carries the
toolchain and kallsyms work (`2302`–`2312`). The preview-only absorbed carries
`1086`–`1090`, `2508`, `2700`/`2701`, `2900`/`2901` and `9085` are gone too.

Patches superseded by a newer implementation, rather than absorbed verbatim:
`2009` (`__bh_submit` already has the `bh->b_folio` guard), `2018`
(`io_req_put_file()` unification), `2048`–`2050` (the 7.4 nvme/io_uring
completion API no longer has `pdu->status`/`pdu->result`), `2140` (the base
clears `__GFP_DIRECT_RECLAIM` for costly `__GFP_NORETRY` callers), `2150`
(`has_deposited_pgtable()` is gone), `2182` (`mod_ct++` already present),
`2311`/`2312` (the base has `init/Kconfig.toolchain` and the
`CONFIG_CC_OPT_WNO_*` form), `2400` (the trace placement is already in
`sched/core.c`), `9038` and `9072` (the checks and the SDMA callback moved to
`amdgpu_sdma_types.h`).

### Audit correction — five drops restored

A second pass checked every dropped patch for the change in its **intended
function**, not just for its added lines somewhere in the file. Four patches
had those lines in other functions of the same file and were wrongly classified
as absorbed:

| Patch | Fix that was still missing |
|---|---|
| `0034` | `dcn401_resource_destruct()` destroys the IRQ service inside the plane loop; the fix moves it after the loop. |
| `1018` | `amdgpu_discovery_set_ip_blocks()` still initializes Display before GC; the fix puts GC first. |
| `1142` | The DCE I2C setup-failure path did not close the DDC or clear `dce_i2c_hw->ddc`. |
| `9057` | `amdgpu_vm_clear_freed()` frees the mapping before checking the update result; the fix keeps it on `vm->freed` for a retry. |
| `9071` | `amdgpu_userq_create()` still publishes the queue with `xa_alloc()` without an extra kref, leaving a concurrent free able to race. |

All five apply to the base and are restored. The series is 129 patches.

### Added — seven patches

| # | Subject | Author, source | Evidence |
|---|---|---|---|
| `1094` | sdma7: don't access registers in MQD setup | Alex Deucher, `<20261019190659.2773961-4-alexander.deucher@amd.com>` | On-target SDMA 7.0; applies (2 hunks, offsets +21). The other four parts of the series target SDMA 5/5.2/6/7.1 and are not carried. |
| `1095` | call hw_fini for IP blocks whose hw_init failed (v2) | Leo Liu, `<20261019174039.9771-1-leo.liu@amd.com>` | Applies (4 hunks). Fixes a use-after-free when a block's `hw_init()` fails and its idle work fires after `sw_fini()`. |
| `1096` | Enable SDMA IB processing | Yongqiang Sun, `<20261019175807.970192-1-Yongqiang.Sun@amd.com>` | The thread has `Reviewed-by: Mukul Joshi` (conditional on a commit-message rewrite) and `Acked-by: Alex Deucher`; the carried patch keeps the original message. Partial port of the v12 hunk only (GC 12.0); the v12_1 hunk fails and targets GC 12.1. |
| `2052`–`2055` | cake v7: classifier result, split-GSO iterator, backlog cap, hash before segmenting | Jamal Hadi Salim, cover `<QDISC-BA27.v7.r0.20261019115505@mojatatu.com>` | `Reviewed-by: Victor Nogueira` on all four; `Acked-by: Toke Høiland-Jørgensen` on 2/4. Applies cumulatively in this order. net-next 7.4 content, so this snapshot is the right base. |

Considered and not adopted: `SWITCH_INSIDE_IB` (its own message says the bit is
the hardware default; no-op hardening), the userq engine-reset `13/13` series
(no review yet), and the x86/mce cache-hierarchy patch (Intel/Zhaoxin only).

### Rebased — seven patches

| Patch | Change |
|---|---|
| `1058` | call site now passes `p->adev` and uses `p->vm`/`p->adev` locals; the base's signature already takes `adev`. |
| `1070` | `sdma_v7_0_ring_pad_ib()` now uses `const bool burst_nop`; the pointer-emission rewrite was ported onto it. |
| `1202` | the per-core EPP fields were appended after the new `cpu_type` member of `struct amd_cpudata`. |
| `2036` | `find_tcp_vma()` now uses `vma_start_read_unlocked()` and one check; the `tcp_zc_vma_valid()` replacement was ported. |
| `2037` | `pneigh_queue_purge()` lost the `net` argument; the lock now wraps the base's two-argument call. |
| `2046` | the base uses `dma_max_opt_mapping_size()`; the revert now targets `dma_max_mapping_size()`. |
| `9069` | suspend/resume were rewritten on the base's function bodies with `amdgpu_userq_xa_find()`/`amdgpu_userq_put()`. |

### Compile fixes the apply audit cannot see

Two patches applied cleanly but failed to compile on the new base, the failure
mode an apply-only audit cannot detect:

- `2419` (BORE): the snapshot's new `update_protect_slice()` uses
  `normalized_sysctl_sched_base_slice`, which BORE's `#else` block removes.
  The patch now gives that function the same `CONFIG_SCHED_BORE` branch as
  `set_protect_slice()`.
- `1202` (per-core EPP boost): the base removed `AMD_CPPC_EPP_PERFORMANCE`.
  The patch now writes the CPPC EPP performance value (`0`) directly.

The first build also exposed the snapshot's sched_ext merge gaps (see section
8 above), which the config override handles.

### Still excluded from `source=()`

`1008`, `1012`, `1013`, `1014` and `1017` (the TLB-invalidation rework; `1008`
and `1014` still do not apply), `9040` (the base's `error_free_user_pages` label
already covers it; applying adds a redundant free loop), and `9060` (absorbed
upstream; applying would redefine `svm_range_window_resident()`).

### Reverts and revisions

No `Revert "..."` in `next-20261019` targets a carried patch. The only subject
match is `2046` itself, which is our revert of the nvme-pci clamp and is kept.

A full version re-check over the 16 lore mirrors (postings since 2026-01-01)
found higher-numbered postings for ten kept subjects. All but two are
content-identical resends or comment-only changes: `1175` v4, `1233` v2,
`2037` v2, `2313`/`2315`/`2317` v4 and `9063` V2. `2314` v4's additions
(`add_asm_ksymtab` and the CRC dependency emission) are already present in the
tree; `2316` v4, a 90-line relocation-cache rework, does not apply to this
base; and the `1151` v4 posting is dated 2026-02-16, older than our carried
2026-09-01 revision. No carried patch needs a newer revision.

### Verification

A pristine `next-20261019` worktree with the 129 patches applied in order
reports no failures, no `Skipping patch` and no `Reversed` hunk under GNU
`patch -p1 --forward -F2`. The build follows.

## 2026-10-20 — ten shared carries, CAKE v8, `2057` stays rc-only

The 2026-10-20 sweep adopted the same safe carries as `sleepy-rc`, minus the one
the snapshot already contains, and brought the preview-only CAKE set to v8. The
snapshot does **not** move: `next-20261020` adds no AMD GPU content, and a bump
would need `2046` dropped (absorbed) plus `0101` and `2419` rebased.

### Added — ten shared carries

`1097` (GFXOFF for compute on GFX12), `1098` (CS user fence BO in GTT), `1180`
(VRR inactive vtotal), `1181`/`1182` (drm_crtc fence lifetime), `2056`
(`tcp_wmem_schedule()` clamp), `2058` (blk-mq stale `INACTIVE` flag), `2059`/
`2060` (io_uring schedule points) and `2803` (memcg null-before-put). All apply
to the pristine snapshot. Provenance is in `sleepy-rc/PATCH_SOURCES.md`.

The eleventh rc carry, `2057` (block misaligned-bio iterator), is **not** here:
it reverse-applies cleanly to `next-20261019`, so the snapshot already has it.

### Revised in place

`1084` and `9083` move to their v3 postings, and `9084` to v3 2/2, matching
`sleepy-rc`. The changes are comment-only for `1084`/`9083`; `9084` v3 bounds
SVM ranges by the smallest GPUVM limit.

`2052`–`2055` move from CAKE v7 to **v8** (2026-10-20). v8 is a restructure:
`fq_codel` keeps its original classify shape, and its backlog guard moves inline
into `2054`; `2052` becomes cake-only and the guard sits before
`codel_set_enqueue_time()`. Tested cumulatively on a preview tree with the v7
four removed, then the v8 four applied in order — clean.

`1095` stays. Its maintainer-approved replacement (cancel the idle work in the
`hw_init()` error paths) is still under review and touches `vcn_v5_0_2`, which
this machine does not own.

### 2026-10-21 sweep — two carries and four revision refreshes

`1099` (reject CS chunks too large for `kvmalloc()`) and `1300` (KFD SMI events
only to allowed clients) join both packages. `1084` moves to v4, `9083`/`9084`
to v4 1/2 and 2/2, and `1177` to its 10-21 list posting, matching `sleepy-rc`.
The preview series is now **141** patches, all applying to `next-20261019`
(141/141).

`2804` (page_vma_mapped) and `2805` (THP `MADV_COLD`) are **not** here: both
reverse-apply cleanly to `next-20261019`, so the snapshot already contains them.
Full triage is in the 2026-10-21 sweep in `sleepy-rc/PATCH_SOURCES.md`.

### 2026-10-21 second pass — six carries, `1095` and the r8169 trio retired

`1301`–`1303` (KFD VRAM-page reuse, SVM restore backoff, mmap downgrade),
`1304` (cancel idle work in the `hw_init()` error paths), `1305`/`1306` (gfx12
queue-priority fix) join both packages. `1095` is removed: its `hw_fini`
approach was rejected upstream, and `1304` — now with `Reviewed-by: Alex
Deucher` — is the replacement Alex asked for. `2028`–`2030` (r8169 firmware
error handling) are also removed: the author withdrew the approach after
Andrew Lunn's review and no v2 followed. All four numbers are retired, not
reused.

`1303` depends on `1302` and follows it directly. The preview takes the full
`1304`; the rc copy strips only the `vcn_v5_0_2` hunk (not this IP). The preview
series is now **143** patches and all apply to `next-20261019`.

## Base bump to `next-20261021` — 2026-10-21

`sleepy-next` moves to `next-20261021` (tag `2ca9a319abef`, tip
`9a482184d910`), release `2026.10.21-1-sleepy-next`, `pkgrel=1`. The snapshot
adds **62 non-merge AMD commits** over `next-20261019` and **1066 non-merge
commits overall**. The AMD additions include the reviewed KFD doorbell-race,
GPU-reset BO-free, CWSR-reference and pinned-object-accounting fixes, plus
`set VRR_EN for inactive state`. They are now **base content** and are not
carried as patches.

### Dropped as absorbed

`1063`, `1082`, `1083`, `1085`, `1091`, `1092`, `1176`, `1181`, `1182`, `1233`,
`2046`, `2058`, `2803`. Each reverse-applies cleanly to `next-20261021` or is
present under a superseding commit. `1063`'s RCU documentation is in the base
with different wording; `1082`'s condition is in the base as
`bo_va->base.bo && !bo_va->base.moved` from `22763a52e089` (the absorbed
`1092`); `2046`'s `dma_max_mapping_size()` intent is in the base.

### Rebased

- **`0101` (bbr3):** the base added `obj-$(CONFIG_TCP_CONG_ROCCET) += tcp_roccet.o`
  at the `Makefile` anchor. Regenerated from the carried squash against the
  series state; the BBRv3 content is unchanged.
- **`2419` (BORE 7.0.0):** dropped the `update_protect_slice()` hunk. The new
  base reworked that function around `cfs_rq_min_slice()`, which already uses
  BORE's `se->slice`; forcing the old `#ifdef CONFIG_SCHED_BORE` would override
  the min-slice logic.
- **`1175` (debugfs `memdup_user_nul`):** dropped the `hdmi_automation_enable`
  hunk. The base replaced that handler with `debugfs_create_bool`; the other 18
  hunks, which fix the OOB reads, still apply.

### Added

`1307` — `gpu/buddy: do not pass caller list to __alloc_contig_try_harder()`
(commit `fb26cf4f1df4`, `Reviewed-by: Arunpravin Paneer Selvam`). This is
preview-only: the `v7.3` `drivers/gpu/buddy.c` context differs, so the rc copy
needs a rebase before it can take the patch.

### Verification

At the 2026-10-21 bump the reconciled series was **131 patches** and applied
**131/131** to `next-20261021`. The 2026-10-22 section below records the
current state: **132 patches, 132/132** to `next-20261022`. Build and BTF
results are recorded in `CHANGELOG.md`.

## Sweep 2026-10-22 — `1098` v3 and `1308` adopted; bumped to `next-20261022`

The 2026-10-22 all-source sweep re-ran the cumulative audit against
`next-20261021`: **131/131 clean**. The same-day follow-up added two patches
and bumped the snapshot:

- `1098` was replaced with v3 (Jesse Zhang,
  `<20261022024407.4187271-1-...>`). The CS user-fence BO is now accepted only
  when its preferred or allowed domain is exactly GTT, and userptrs are
  detected with `amdgpu_ttm_tt_is_userptr()`. Christian König's review asks for
  `Cc: stable` in place of the disputed `Fixes:` tag; the file keeps the
  original trailers.
- `1308` was added:
  `drm/amdgpu: don't wait for the SPM VMID's jobs under the VMID manager lock`
  v3 (Jesse Zhang, `<20261022024343.4187095-1-...>`,
  `Reviewed-by: Christian König`, `Fixes: 9b47649cabf4`). Preview-only: the
  snapshot has the `_spm` VMID rework; the rc base does not.

`_srctag` is now `next-20261022` (`bd1ecbb61afe`, cut 10-22 13:26 UTC) and the
series is **132 patches**, applying **132/132** with the cumulative audit. The
1021→1022 delta is 194 non-merge commits; no AMD target file changed. The
target-adjacent changes are the r8169 TX-LPI fix and four `sch_cake` fixes,
both covered in `sleepy-rc/PATCH_SOURCES.md`.
`updpkgsums` was run. Build and BTF results are recorded in `CHANGELOG.md`.

The full triage, including the rejected candidates and the seven orphaned
patch files on disk, is in the 2026-10-22 sweep in
`sleepy-rc/PATCH_SOURCES.md`.

## Sweep 2026-10-23 — bumped to `next-20261023`; `1309`–`1311`

`_srctag` is now `next-20261023` (`20a33c6b6cbe`, tag `77cb3534193b`, cut
10-23 16:23 +0100) and the series is **135 patches**, applying **135/135**
with the cumulative audit. The 1022→1023 delta is 167 non-merge commits
(parisc, tpm, smb, ocfs2, stackdepot, one `nvme-pci` dma-buf change); **no AMD
target file changed**.

Three patches were adopted for both packages in the same session, all from
Jesse Zhang on amd-gfx:

- `1309` — `gfx12: flush the scratch register write in the ring test`,
  `Reviewed-by: Lijo Lazar`. Five lines in `gfx_v12_0.c`; stops a measured
  39/10000 false ring-test failure on Navi 48 that escalates to a full GPU
  reset.
- `1310` — sign extend the addresses `GEM_OP(GET_MAPPING_INFO)` returns.
- `1311` — wait for the `GEM_VA` input fences interruptibly.

The same series' 2/3 (`parse CS IBs at the BO offset their VA mapping starts
at`) is already carried as `9035`; its forward dry-run fails only because the
carried line is `kptr += m->offset + …`, and the identifier probe shows the
change is present.

Preview-specific state is unchanged: `1307` (gpu/buddy) and `1308` (SPM VMID)
remain preview-only. The base already carries AMD's own HDMI FRL timeout pair
(`7f8585e6b79e`, `378e09642326`), so the external 300 ms patch is not carried
here; the rc base lacks both and keeps `1168`.

The full sweep — version pass, rejected candidates, revert scan, tracker and
Phoronix triage — is the 2026-10-23 section in `sleepy-rc/PATCH_SOURCES.md`.

## Sweep 2026-10-26 (second pass) — bumped to `next-20261026`; CAST v0.2.5 ported

`next-20261026` was cut at 13:51 UTC (`f1ac44c32cba`, tag `9269ad8f22bc`),
after the morning pass's 08:30 UTC refresh. `_srctag` is `next-20261026`
(pkgver `2026.10.26`, pkgrel 2), the series is **135 patches** and the
cumulative audit is **135/135**.

The first build of this bump (`2026.10.26-1`) still carried LRU-MARIE, with
`2101` hunk 6 rebased for `81c49e3a6848` — the commit that removed the
`comp_ret = comp_ret ? comp_ret : -EINVAL;` anchor in `zswap_compress()`.
Later the same day the package moved to **lru_cast 0.2.5**, so that rebase is
historical and `2101` is no longer carried here. The tag delta is unchanged:
**722 non-merge commits across 320 files, no AMD or DRM file changed**.

### Version sweep — resends only, again

The normalized-subject pass over all sixteen mirrors found four higher-version
postings, all already triaged in the morning pass and all content-identical or
comment-only: `1179` v2 (resend), `1309` v2 (comment wording only), `2056` v4
(delta empty), `2800` v4 (comment-only). No carried patch has a functional
update waiting.

### New candidates since the morning pass

| Candidate | Source | Verdict |
|---|---|---|
| `drm/amdgpu: reset dGPU on resume if it kept power across s2idle` (Maharshii Patel, 09-24; Mario Limonciello reply 10-26) | amd-gfx | **Inert here.** The machine boots with `mem_sleep_default=deep` and `amdgpu.runpm=0`; the patch targets s2idle-only desktops. Alex's suggested `dgpu_s0i3` branch is the same s2idle runtime-PM class |
| `drm/amdgpu: Fix DC scanout position handling` (Erhan Bilgili, 10-25; Michel Dänzer reply 10-26) | amd-gfx | **Watch, do not carry yet.** Real VRR bug: the 13-bit mask truncates scanout/vblank positions above 8191 lines at high vtotal. The reviewer agrees on the 16-bit DC decode but asked for `lower_16_bits()`/`upper_16_bits()` instead of the posted masks. Wait for v2 |
| `drm/amd/display: Fix logger leak on perf trace allocation failure` (Jackie Liu, 10-26) | amd-gfx | **Watch, no carry.** Two-line error-path leak with `Fixes:` + stable; no review yet and only reachable when `dc_perf_trace_create()` fails |
| `drm/amdkfd: Force perfmon clock on for profiler PMC requests` (Apurv Mishra, 10-26) | amd-gfx | **Rejected — feature + ABI.** 198 lines, bumps `KFD_IOC_PROFILER_VERSION_NUM`; fixes PMCs reading 0 at DPM AUTO, not a regression on this machine |
| `drm/amdkfd: bound SVM migration fence wait and guard with drm_dev_enter` v5 | amd-gfx | **Rejected — NAK.** Christian König: the entity lifetime problem is "essentially unfixable" in drm_sched and the proposed fence workaround would cause data corruption; big NAK on the series |
| `drm/amdgpu: Ensure that harvest information gets set` | amd-gfx | **Watch.** Alex Deucher still asking whether other IP-discovery tables are missed; review open |
| `drm/amd/display: Add null DC check to hpd init` | amd-gfx | **Rejected — test-only.** KUNIT calls `amdgpu_dm_hpd_init()` with `adev->dm.dc == NULL`; production never does |
| `[PATCH 00/49] DC Patches Oct 26 2026` | amd-gfx | **Rejected — 7.5 feature set.** Core 2 BLS scaffolding, staged dcn401 init splits and DCN401 PHY state reading are merge-window work, not stable fixes |
| `PCI: Preserve the initial bus number` 3/3 | amd-gfx/dri-devel | **Rejected — inert.** Only changes `pci=realloc` handling; this machine does not boot with it |
| `drm/amdgpu: Harden against potential deadlock` | amd-gfx | **Rejected — no live bug.** The author states the deadlock cannot occur today because `amdkfd_fence_ops` does not implement `signaled` |

### Tracker and Phoronix, second pass

Fifteen `drm/amd` work items moved after the morning refresh. The on-target
ones remain reports, not fixes: `#5994` (Navi 48 resume MODE1 failure, still
reproducible on 7.3.0-4, VRR path implicated), `#5965` (Navi 48 SMU hang with
hwmon `ENOTSUP`; no fan/clock control is set by the reporter), `#6011` (7.3
display flicker across Navi 3x/7900 XTX, October firmware does not help),
`#6039` (Navi 44 eGPU) and `#6038` (Raphael iGPU s2idle SMU, asking for a 7.3
repro; the dGPU here is on the deep path). No comment cites a new fix commit.

Phoronix through 10-26 15:17 EDT: the only kernel-relevant items are 7.4
merge-window summaries, the Core MM tree split, an EFI improvement, and the
cache-aware-scheduling regression fix for the Zen 5 / Zen 5C Ryzen AI 9 HX 370.
That fix is hybrid-asymmetric-packing-specific and EEVDF-side; this machine is
an eight-core homogeneous Zen 4 running BORE, so it is inert here.

### Reclaim policy — both packages now carry lru_cast 0.2.5

Later on 2026-10-26 the rc package replaced `2101` (LRU-MARIE) with
**`2102` (lru_cast)**, Marie's successor, and the preview followed. The author
shipped **v0.2.5** (`71c94c9`, 2026-10-27 00:18 +0900) while this was in
progress — a substantial update (measured per-device refault cost, anon
write-out cost, loop tie-breaking; the author's QEMU runs now show 0.28×
MGLRU's swap-ins and 12% more throughput) — so both packages carry v0.2.5,
not the v0.2.0 first evaluated.

- **rc**: the author's `0001-7.3-rc7-lru_cast-v0.2.5.patch`, byte-identical,
  zero offsets/fuzz on `v7.3`. `7.3.0-8`, 294 patches, 294/294.
- **preview**: the same patch **ported to `next-20261026`**, 135 patches,
  135/135. The port is recorded below.

### The preview port — 7.3 patch → next-20261026

The preview copy is the author's header plus a diff regenerated against
`next-20261026`, so it applies with zero fuzz. **Every difference from the
author's patch is listed here, with the upstream commit that forced it.** No
CAST logic is added, removed or invented.

| Adaptation | Why | Upstream evidence |
|---|---|---|
| `mm/migrate.c`: move the `lru_cast_migrate()` insertion to the start of `folio_migrate_flags()` | 7.4 replaced the reference-flag copy with `folio_migrate_lru_refs()` | the call is the author's, only its context moved |
| `mm/swap.h`: declaration block next to `__swap_writeout()` | base function renamed | `a6479602b783` (`__swap_writepage` → `__swap_writeout`) |
| `mm/page_io.c`: write-timing hooks after 7.4's dropbehind loop | base function restructured; `bio_associate_blkg_from_page` renamed | `48d54b07157c` (`_from_page` → `_from_folio`) |
| CAST's private helper `__swap_writeout()` renamed `cast_swap_writeout()` | the rename above gave the base function that name; a static helper of the same name with a different signature cannot compile | `a6479602b783` |
| `present_section_nr()` → `valid_section_nr()` | `SECTION_MARKED_PRESENT` removed; "present" folded into "valid" | `da7acb8982ed` |
| `is_vm_hugetlb_page()` → `vma_is_hugetlb()` | renamed | `c911e7ebebf5` |
| `PF_KSWAPD` dropped; `PF_MEMALLOC` kept | the flag was removed; `current_is_kswapd()` now checks the kthread function | `27517f701ff3` |
| augmented rbtree: `RB_DECLARE_CALLBACKS(…, size, compute)` → `RB_AUG_FUNC(oone, size, oadd)` | the macro now declares per-field augmenters and generates the compute; the `1 + left + right` aggregate is expressed by `oone()`/`oadd()` | `c2c620f4345c` |
| `VM_SPECIAL` → `VM_IO \| VM_DONTEXPAND \| VM_PFNMAP \| VM_MIXEDMAP` | the composite macro was eliminated; the explicit set is exactly its old definition | `72a993449cb0` |
| direct `#include`s of `<linux/mm.h>`, `<linux/hugetlb.h>`, `<linux/mmzone.h>` | 7.4 removed transitive includes the 7.3 build happened to rely on | header hygiene, no code change |

`lru_cast_tune_osize()` is kept although the new rbtree macro no longer calls
it: `sim.c` uses it in its own size fix-up. `lru_cast_tune_ocompute()` is
replaced by the macro-generated compute, which implements the same
early-exit-on-unchanged test.

A check for invented code: the port's diff against the author's patch yields
only the rows above; every other added line is byte-identical to the author's
added line. The rc copy is byte-identical to
`0001-7.3-rc7-lru_cast-v0.2.5.patch` (sha256
`288386b09f673d0d8d713d2398bb6c064145c063805946047a4d85bf53093ce3`).
All touched objects (`mm/lru_cast/`, `mm/page_io.o`, `mm/migrate.o`,
`mm/vmscan.o`, `mm/folio.o`, `mm/memory.o`, `mm/huge_memory.o`,
`mm/memcontrol.o`, `mm/shmem.o`, `mm/rmap.o`, `mm/workingset.o`,
`mm/page_alloc.o`, `mm/swapfile.o`, `mm/swap_state.o`, `mm/khugepaged.o`,
`kernel/sched/core.o`) compile on `next-20261026` with the port. The full
package built with Clang 23.1.4 and the installed kernel reports
`lru_cast v0.2.5 by Masahito Suzuki` with `.BTF`/`.BTF_ids`. A line-set diff
of the port against the author's patch yields only the rows above (and the
author's email `-- ` separator, which is not code).

`vm.swappiness` stays **1** in both packages: CAST's file-first promise, not
the measured split. The compatibility evidence and swappiness rationale are
in `sleepy-rc/PATCH_SOURCES.md`.

## Bump to `next-20261027` — 2026-10-27

`next-20261027` was cut at 14:33 UTC on 2026-10-27 (`151a134a4e6e`, tag object
`27e28adce2ba`). `_srctag` is `next-20261027`, pkgver `2026.10.27`, pkgrel 1.
The snapshot delta from `next-20261026` is **460 commits across 196 files**
(5,111 insertions, 11,071 deletions). No `drivers/gpu/drm/amd` file changed;
the touches inside this build's target paths are `block/`, `io_uring/`,
`kernel/sched/ext`, `mm/` (including `mm/migrate.c` and `mm/swapfile.c`),
`net/sched` and `mm/vmalloc.c`.

The series is **136 patches** and the cumulative audit is **136/136** against
`next-20261027`. All 135 pre-existing patches still apply; nothing needed a
rebase for this snapshot. Two additions/changes from the 2026-10-27 sweep:

- **`1312`** — `drm/amdgpu: check amdgpu_vm_ready() in dma-buf move notify`
  (Dariusz Marcinkiewicz, `Reviewed-by` and "Applied!" from Alex Deucher).
  Applies to both bases.
- **`1309` v2** — comment-wording refresh of the gfx12 ring-test flush; the
  code is unchanged and `Reviewed-by: Lijo Lazar` is retained.

### lru_cast v0.2.6 port

The author released **v0.2.6** (`2b1e212`, 2026-10-27 07:31 +0900) on top of
v0.2.5. The only source change is in `mm/lru_cast/policy/balance.c`:
`lru_cast_pick()` reads each type's size from the LRU lists with
`lru_cast_lru_size()` instead of `lruvec_page_state()`, because a memcg's
counters can still read zero for a cgroup new to its limit and leave reclaim
with nothing to scan. `version.h` moves to `0.2.6`.

The preview copy is the v0.2.5 port with exactly that delta — the six-line
comment above `lru_cast_pick()`, the four `lru_cast_lru_size()` calls and the
version string. `mm/lru_cast/policy/balance.c` and `version.h` produced by
applying it are byte-identical to the author's v0.2.6 patch. The ten 7.4
adaptations recorded in the previous section are unchanged: a line-set diff
against the author's v0.2.6 yields only those rows and the author's `-- `
separator. The rc copy is byte-identical to
`0001-7.3-rc7-lru_cast-v0.2.6.patch`.

The port applies cleanly to a pristine `next-20261027` tree with `git apply
--check` and GNU `patch`, and the rc copy applies to `v7.3` the same way. Both
packages built with Clang 23.1.4 and are installed side by side; the integrity
checks are recorded in the rc ledger.

## Bump to `next-20261028` — 2026-10-28

`next-20261028` was cut at 14:40 UTC on 2026-10-28 (`6d0933ae9d46`, tag object
`5fed66a6fde4`). `_srctag` is `next-20261028`, pkgver `2026.10.28`, pkgrel 2
after `1313` was added.
The snapshot delta from `next-20261027` is **613 commits across 355 files**
(12,563 insertions, 16,890 deletions), 143 of the files in this build's target
paths. Unlike the previous snapshots, this delta carries the AMD merge-window
content: nine patches the preview was carrying are now in the base.

The series is **128 patches** and the cumulative audit is **128/128** against
`next-20261028`.

### Absorbed — nine patches dropped

Each patch below failed forward and reverse-applied cleanly against the
pristine snapshot, and its upstream commit is in `next-20261028`:

| Drop | Upstream commit |
|---|---|
| `1084` drop the gang leader reference when freeing gang jobs | `df4d6d404d44` |
| `1096` Enable IB execution for user-mode SDMA queues | `1ac3b84e10d2` |
| `1097` re-enable GFXOFF for compute on GFX12 | `f6d97ecb68b8` |
| `1099` reject CS chunks too large for kvmalloc() | `dab5f5280406` |
| `1174` take a runtime PM reference only when a CRTC turns on | `59ef9a435499` |
| `1300` send SMI process and VM fault events only to allowed clients | `77f5f4eae104` |
| `1308` don't wait for the SPM VMID's jobs under the VMID manager lock | `55ca06a52a09` |
| `9086` validate SRAT subtables before parsing | `d76b655c98e8` |
| `9089` split vram_pages of SVM ranges prefetched without a GPU mapping | `7ca6f3359b55` |

The nine above are removed from `source=()` and from this package's `patches/`
tree only — `sleepy-rc` keeps them, because `v7.3` does not contain the
upstream commits. The preview tree still holds seven files that are not in
`source=()`: `1008`/`1012`/`1013`/`1014`/`1017` (excluded by the PKGBUILD's
own comment) and the retired `9040`/`9060`; they are not part of the series.

### `2152` superseded — dropped

`2152` (Nguyen Ngoc Thang, "khugepaged: hold invalidate_lock across
collapse_file() readahead") is no longer needed. `next-20261028` contains
`f1ce4414a570` ("khugepaged: fix readahead lock inversion in collapse_file()",
Lance Yang, `Reviewed-by: Pedro Falcato`, `Acked-by: David Hildenbrand` and
`Acked-by: Zi Yan`), a different implementation of the same fix that releases
the folio locks and retries after rollback. The two conflict, and the merged
revision is the reviewed one. `sleepy-rc` keeps `2152`: the merged fix does not
apply to `v7.3` (two hunks fail), so the carried form is still the only fix
there.

### `1302` rebased

`next-20261028` contains `266fab831396` ("drm/amdkfd: stop restore retries on
device unplug"), which changes the same `svm_range_restore_work()` reschedule
block and adds the `r != -ENODEV` guard. The preview copy of `1302` is rebased
onto that state: the added `restore_delay_ms` backoff is unchanged, the
reschedule now runs only under the upstream guard, and the debug message
reports the current delay. The changed-line set is identical to the original
posting (no lines added or removed). `sleepy-rc` keeps the original `1302`,
which applies to `v7.3` where the guard does not exist.

### lru_cast v0.2.8 port

The author released v0.2.7 and v0.2.8 on 2026-10-28, after the v0.2.6 carried in
the 2026-10-27 release. The preview copy is the v0.2.6 port plus the author's
v0.2.6 → v0.2.8 delta, applied as a three-way merge; all hunks applied cleanly.
The result differs from the author's v0.2.8 patch only in the same 7.4 API
adaptations recorded for v0.2.6 (rbtree augment macro, `__swap_writeout()`
rename, `valid_section_nr()`, `vma_is_hugetlb()`, expanded `VM_SPECIAL`, and
the `PF_KSWAPD` removal). The rc copy is the author's
`0001-7.3-rc7-lru_cast-v0.2.8.patch` byte-for-byte. Both series audit clean
with it.

The same source check covered the author's NAP governor: **v0.5.1** (stable,
2026-10-11) replaces v0.5.0 in both packages. It applies to this snapshot at
zero fuzz and its delta is recorded in the rc ledger.

### Base churn — `group_cpus` dropped from the 1028 mm tree

`next-20261027` carried `d39303f30314` ("lib/group_cpus: snapshot cluster masks
to keep grouping hotplug invariant", the v1–v4 content) in its mm tree. The
1028 mm tree was rebuilt without it, and `lib/group_cpus.c` is back to the
pre-fix content. The other mm commits that appear in
`next-20261027 ^ next-20261028` are re-hashed copies present in 1028
(`mm/zswap` dlen `9ebe19ab4762`, `mm/vmalloc` `4685a28187f4`, `mm/ksm`
`041b9b7eb14f`, `mm/migrate` `930eec1958e9`, swapoff `b779ef016df0`);
`group_cpus` is the only on-target one lost.

This is the NVMe managed-IRQ affinity fix that `sleepy-rc` carries as `2044`,
and the failure mode is this machine's NVMe across an s2idle cycle, so the
preview now carries **`2044` v5** as well. It applies to the pristine
`next-20261028` tree with zero fuzz and takes the series to 127 patches.

`1313` (`drm/amdkfd: use the queue's process info for the WPTR BO eviction
fence`, Jesse Zhang, `Reviewed-by: Felix Kuehling`) is the one new carry of
this sweep. It fixes a NULL dereference when a WPTR BO exported with
`AMDKFD_IOC_EXPORT_DMABUF` is imported on a second render node, applies to this
base with offsets only, and is carried by both packages. The series is **128
patches**.

`2800` stays rc-only: `next-20261028` already carries its fix
(`sync_with_folio_pmd_zap()` in `mm/internal.h` and `mm/memory.c`).

### Series state

Both packages passed `audit_series.py` after the changes: **295/295** on
`v7.3` and **128/128** on `next-20261028`.

## Sweep 2026-10-29 — `next-20261029`; six new carries, 134 patches

The preview bumps from `next-20261028` to `next-20261029` (`557` commits) and
takes the six patches adopted by the 2026-10-29 sweep: `1234`, `1235`, `1236`,
`2061`, `2062` and `2806`. Five apply byte-for-byte; `2806` is the form
regenerated over `2102`'s lru_cast hooks, shared with the rc series. Their
provenance, sources and review status are recorded once in
`sleepy-rc/PATCH_SOURCES.md` under *Sweep 2026-10-29*.

### Base churn

No carried patch was absorbed by the snapshot: the full 128-patch series
applied unchanged, and a reverse-applicability scan found no real duplicate
(`1093` reverse-matches only through a context accident at offset -745; its
target still has `size & 0x3` in the base).

The new snapshot pulls the `amd-drm-next-fixes-7.4-2026-10-28` merge into its
base. That is merge-window content the preview gets for free; the patches that
also exist in the rc series (for example `1097`, `1099`, `1174`, `1300`,
`9086`, `9089`) remain rc-only because the preview base already provides them.

### Series state

Both packages passed `audit_series.py` after the changes: **302/302** on
`v7.3` and **134/134** on `next-20261029`.

## Sweep 2026-10-30 — `next-20261030`; one absorption, 133 patches

The preview bumps from `next-20261029` to `next-20261030` (`534` commits). The
snapshot absorbs `2062` (`io_uring/net: fix multishot recv length limit
accounting`, upstream `3e3aebb7570c`): the patch no longer applies to the new
base, so it leaves the preview series, which falls from 134 to 133 patches.
`sleepy-rc` keeps `2062`.

No other carried patch was absorbed; the remaining 133 apply cleanly. The
preview gains the base's versions of the three patches adopted rc-only this
sweep (`2063`, `2064`, `2065`), along with the `mm/zswap` dlen validation, the
`fixes_shmem-v4` series and the `amd-drm-next-fixes-7.4-2026-10-28` merge.

### Series state

Both packages passed `audit_series.py` after the changes: **305/305** on
`v7.3` and **133/133** on `next-20261030`.

## Bump 2026-11-02 — `next-20261102`; GUP moves rc-only, three carries, `2047`/`2048` restored, 130 patches

The preview bumps from `next-20261030` to `next-20261102` (`1404` commits). This
is the `v7.4-rc1` rebase: the snapshot's `Makefile` now reads `7.4.0-rc1`, so
the preview base jumps from `v7.3` to the 7.4 merge-window tree. The base is
still named by the snapshot date, never by the rc.

### Dropped — `2120`–`2127` (mm/gup batching)

The preview's eight-patch `mm/gup` series no longer applies. `v7.4-rc1`'s
`mm/gup.c` changed `follow_page_mask()`'s signatures (`int flags` became
`unsigned int flags`), reworked `follow_pud_mask()`/`follow_pmd_mask()`, and
added the five `mm/gup` fixes now in the snapshot. The revised series posted on
2026-11-02 (`<20261102193026.3860700-2-riel@surriel.com>`) is the same code
reworked, and it applies cleanly to `v7.3` but not to the 7.4 base: `2121`
fails at hunks 4, 13 and 16, and the later patches depend on it. The series is
therefore **rc-only on this snapshot** and was removed from `source=()`. The
preview base keeps its own GUP implementation; revisit when a 7.4-based
revision is posted.

### Added — `2066`, `2700`, `1314`

| Patch | Change | Why |
|---|---|---|
| `2066` | `r8169: enable the RxOverflow interrupt again` (Jure Rebernik) | The NIC is an RTL8125B XID 641, the exact chip in the report. `next-20261030` and `next-20261102` both contain `6994520a3328`, which removed RxOverflow from the interrupt mask. On the RTL8125B the receiver stops when the ring empties and does not restart until IntrStatus clears RxOverflow; if the ring refills while NAPI runs with the mask cleared, the stop is permanent until an unrelated interrupt clears the status. The patch adds RxOverflow back to the single-vector mask. Message-ID `<20261101102720.702600-1-jure.rebernik@luxonis.com>`; `Fixes: 6994520a3328`. Preview-only: `v7.3` already has the old mask layout and the posting does not apply there. |
| `2700` | `mm: bypass swap readahead for zswap` **v4** (Alexandre Ghiti) | zswap is a synchronous in-memory backend like zram, but it still enters `swapin_readahead()`. The author measured a 15.6% build-time drop and 93% fewer readahead pages under sustained thrash, with `R-b: Barry Song`, `A-b: Yosry Ahmed`. Message-ID `<20261102144835.304017-1-alex@ghiti.fr>`; v4 is the settled single-patch shape after the August review. Preview-only: the `v7.3` context differs, and the preview is where the zswap stack is exercised. The hunk was rebased over `2102`'s `lru_cast_wait_swapin()` insertion (context only; the semantic change is unchanged). |
| `1314` | `drm/amdgpu: rewrite all PTEs of the BOs after a VM reset` (Jesse Zhang) | `amdgpu_vm_bo_reset_state_machine()` moves idle vm_bos to `needs_update`, but since `5be7f6720a0f` `amdgpu_vm_bo_needs_update()` no longer sets `moved`, so `amdgpu_vm_bo_update()` writes nothing for kernel and always-valid BOs and an SDMA write after a VRAM-losing reset faults. The patch sets `moved` for all vm_bos on the needs_update lists. `Reviewed-by: Christian König` in the reply `<4bdd68bf-9168-40db-8c00-0a82f86a532a@amd.com>`; `Fixes: 5be7f6720a0f`. Carried by both packages. |

`2044` is also updated in place to **v6** in both packages (`<20261102070930.1803698-1-Vishal.Badole@amd.com>`):
it now snapshots the SMT sibling masks as well as the cluster masks and uses the
snapshot in `grp_spread_init_one()`, which closes the same offline-CPU
affinity drift that the v5 cluster-only snapshot left in the sibling path.

### Restored — `2047` and `2048` (nvme passthrough)

The 2026-10-19 preview reconcile dropped the `2047`–`2050` nvme copyback
series as "absorbed or superseded". That was wrong for the first two parts:
the base still runs `blk_rq_unmap_user(bio)` before `blk_mq_free_request(req)`
in `nvme_submit_user_cmd()`, and still discards `blk_rq_unmap_user()`'s return
value. A content probe matches the pre-existing `blk_rq_unmap_user(bio)` line,
but the change is the **reordering**, not the line.

`2047` saves the request-backed result, frees the request and finishes the
command-effect serialization before the user copyback; `2048` preserves the
controller status and returns `-EFAULT` when the bounce-buffer copy fails.
Both reproduce on this class of hardware (queue depth two, same-namespace
destination) and carry `Fixes: d29ec8241c10`, `Cc: stable`. `2049`/`2050`
remain deferred: the snapshot's `nvme_uring_cmd_pdu` moved status/result to
`io_uring_cmd_set_res32()`, so they need a semantic port, not a rebase. The
rc package has carried `2047`/`2048` all along.

### Series state

Both packages passed `audit_series.py` after the changes: **306/306** on
`v7.3` and **130/130** on `next-20261102`.

## 2026-11-02 (later) — lru_cast v0.2.9, ported to `next-20261102`

`2102` moves from v0.2.8 to **v0.2.9** (author release 2026-11-01, `lru_cast`
`a05e9b0`). The rc package takes the author's 7.3-rc7 patch unchanged; this
package carries the port to the 7.4 base, `2102-mm-7.4-lru_cast-v0.2.9.patch`.

The port applies the same 7.4 adapters as v0.2.8 — `present_section_nr` →
`valid_section_nr`, `is_vm_hugetlb_page` → `vma_is_hugetlb`, the old
`RB_DECLARE_CALLBACKS` compute callback replaced with
`RB_AUG_FUNC(lru_cast_tune_oone, size, lru_cast_tune_oadd)`, `VM_SPECIAL`
expanded, `__swap_writepage` → `__swap_writeout`, the local helper renamed
`cast_swap_writeout`, `PF_KSWAPD` dropped, and the `mm/migrate.c` hook's
`newfolio`/`folio` arguments renamed to 7.4's `dst`/`src` — plus the
v0.2.9-specific `swap_bdev_submit_write` eviction accounting placed around the
7.4 dropbehind loop, and the `mm/swap.h` handoff declarations around
`__swap_writeout`.
The port applies to the clean snapshot and to the full 130-patch series.

### Series state

Both packages passed `audit_series.py` after the update: **306/306** on
`v7.3` and **130/130** on `next-20261102`.

## Bump 2026-11-03 — `next-20261103`; seven carries, 137 patches

The preview moves from `next-20261102` to **`next-20261103`**
(`6eeac5a2a558`, 1208 commits). All 130 patches of the old series apply to the
new snapshot unchanged; reverse-applying the whole series against a clean
`next-20261103` tree succeeds for none, so the snapshot absorbed nothing.

### Added — seven patches

The full rationale, provenance and Message-IDs are in the
`sleepy-rc/PATCH_SOURCES.md` sweep entry for 2026-11-03. Both packages carry
`1237`, `1315`, `1316`, `2807` and `9090`; this package additionally carries the
two preview-only patches below.

| Patch | Change | Why here |
|---|---|---|
| `1237` | `drm/amd/pm: restore the forced performance level after a reset` v3 | `smu_late_init()` does not reprogram a retained level after a reset. Both bases. |
| `1315` | `drm/amdgpu: don't walk the CS chunks when allocating them failed` | NULL-array free in `amdgpu_cs_parser_fini()` on allocation failure; the oops is on navi48. Both bases. |
| `1316` | `drm/amdkfd: Check ownership of device pages for DMA mapping` (Felix Kuehling, AMD; replaces the community v1) | Checks `page->zone_device_data == prange->svm_bo` under `prange->lock` instead of comparing pgmaps, which are per device or XGMI hive. Message-ID `<20261105185828.85367-1-felix.kuehling@amd.com>`. Both bases. |
| `2807` | `mm, swap: fix large swap-in across swap file extents` v2 2/4 | A large swap-in can read blocks of another file across a swap-file extent boundary. This copy's context reflects `2700`'s rewrite of the same `do_swap_page()` guard; added lines unchanged. |
| `9090` | `drm/amdgpu/userq: validate evicted BOs on the individual idle list on restore` | Idle-list BOs can keep invalid PTEs across a user-queue restore. Context-regenerated against the series (`evicted` list name). |
| `1317` | `gpu/buddy: restore two-pass clear/dirty guard for range-biased allocation` v3 | **Preview only** — the visible-VRAM range-bias path is 7.4 code; five of six hunks fail on `v7.3`. |
| `1318` | `drm/amdgpu: stop GPU recovery wait for the JPEG/VCN idle work` | **Preview only** — needs 7.4's `early_fini` IP-block hook; the `vcn_v5_0_0`/`jpeg_v5_0_0` hunks are the on-target ones. |

### NAP v0.5.1 → v0.6.6

`2200` moves to the author's **v0.6.6** release (2026-11-01, `firelzrd/nap`
`9803912`, `patches/testing/0001-6.12-nap-v0.6.6.patch`) in both packages. The
v0.6 line is a rewrite — smaller network, SIMD variants self-verified at boot,
new sysfs surface — and it applies unchanged to `next-20261103`. Full rationale
in the rc ledger.

### Deferred

`1547492d` (MES dbgext work init) needs the unmerged dbgext drain/notify series
in `amdgpu_mes_init()`; `eb16046a` is already carried as `1064`. Both are
recorded in the rc ledger.

### Series state

`audit_series.py`: **137/137** on `next-20261103` and **311/311** on `v7.3`.

## Bump 2026-11-04 — `next-20261104`; `2061` absorbed; the sweep carries

The preview moves from `next-20261103` to **`next-20261104`**
(`8b7179210b22`, tag object `4004549ef9cf`, 959 commits). All 139
patches of the old series apply to the new snapshot except `2061`, whose
change is now in the base; it was removed from this package with user approval
(the rc package keeps it, because `v7.3` does not have the fix). The remaining
138 apply in order.

### Added and updated

- `1237` v4, `1317` v4, `2419` BORE 7.0.1, `2102` lru_cast 0.2.10 (the 7.4
  port replaces the same three files as the v0.2.9 port), `0101` CachyOS
  7.4/bbr3 refresh (the `bbr_tso_segs()` zero-MSS guard), `1319` JPEG 5.0.0
  unwind (this package's copy calls `amdgpu_jpeg_cancel_idle_work()` because
  the carried `1318` replaced `amdgpu_jpeg_suspend()`), and `2808` swapfile
  large-folio fix. Full rationale and provenance in the rc ledger's 2026-11-04
  sweep entry.

### Absorption check

Reverse-applying all 138 patches against a clean `next-20261104` tree flags
only `1093` (`amdgpu_debugfs_gfxoff_count_read`), and that is a false positive:
the actual function still has `size & 0x3`, and the reverse matched a similar
8-byte block in another debugfs reader. `2061` is the only real absorption: the
base now has `blk_zone_write_plug_init_request()` before the keyslot call and
`blk_mq_end_request(rq, ret)` on failure.

### Series state

`audit_series.py`: **138/138** on `next-20261104` and **313/313** on `v7.3`.

## 2026-11-04 (pkgrel 2): scheduler back to sched-ext; BORE dropped; `2421`

User decision: drop BORE and run sched_ext (`scx_cake` via `scx_loader`)
again. The preview keeps its earlier `2061` absorption, the series is **137
patches**, and the build was not rebooted into; the running kernel keeps BORE
until the next boot.

### Removed

- `2419` BORE 7.0.1 and `2420` (`sched/fair: do not scan twice in
  detach_tasks()`), plus `scripts/config -e SCHED_BORE`. `2420` was adopted
  only because BORE made `fair.c` live; under scx full-switch `fair.c` does not
  schedule, so it leaves with BORE.
- `scripts/config -d SCHED_CLASS_EXT -d EXT_SUB_SCHED`. The disable was a
  next-20261019 workaround; this snapshot is consistent (below).

### Changed

- `0110` regains its pre-BORE `fair.c` hunk (base-slice 400000 and
  migration_cost 400000 under `CONFIG_CACHY`). It applies in series order; it
  is inert while scx owns scheduling, as it was before 2026-09-30, and correct
  whenever sched_ext is not loaded.

### Added — `2421` (new sched-ext fix)

`sched_ext: Read exit_kind before flushing in scx_flush_disable_work()`
(Kuba Piecuch, posted 2026-11-04, Message-ID
`20261104111449.3984318-1-jpiecuch@google.com`, `[PATCH
sched_ext/for-7.4-fixes]`). Reads `exit_kind` with acquire ordering before
`irq_work_sync()`/`kthread_flush_work()`, closing the window where a
`disable_work` queued after the flush lets `bpf_scx_unreg()` return while
`scx_root_disable()` still runs. `Fixes: d99f7a32f09d`, `Cc: stable # v7.1+`.
Applies to `next-20261104` at offset -9 and to `v7.3` at offset -984 (GNU
`patch -p1 --forward --dry-run`). This is the only new sched-ext fix in the
2026-11-04 sweep that is not already in the snapshot.

### Not re-added — the seven 2026-09-30 carries are upstream here

The seven patches removed when BORE landed are all in `next-20261104`; adding
them back would duplicate the change. Verified by symbol, not by subject:

| Our number | Upstream commit | Probe in `next-20261104` |
|---|---|---|
| `2005` | `92344fad5b54` | `dsq->pcpu_user` (`ext.h:94`, `ext.c:1338`) |
| `2413` | `8b9b3698796a` | `guard(irqsave)` in `ext/idle.c:166` |
| `2414` | `8848333264b7` | `in_nmi()` in `scx_locked_rq()` (`internal.h:2483`) |
| `2415` | `c659e506f9a7` | `__scx_kf_allowed_ctx()` (`internal.h:2376`) |
| `2416` | in base | `list_add_tail() must be used` (`ext.c:2136`) |
| `2417` | `84a0d325b0b7` | `dispatch_dequeue_locked(p, src_dsq)` (`ext.c:3067`) |
| `2418` | `a87743bd9e9b` | `dsq_vtime` beside `dsq_priq` (`ext.h:229-230`) |

### sched_ext tree consistency (the 2026-10-19 blocker)

Both merge gaps are gone: the DSQ paths use `dsq->pcpu_user`, and
`scx_reenq_wait_dispatching()` no longer exists in the snapshot.

### Series state

`audit_series.py --tag next-20261104`: **137/137**.

### Sweep — sched-ext sources (2026-11-04)

Queried, and what each returned:

- **`linux-next` `next-20261104`** — the base. All sched_ext fixes merged
  through 2026-11-02 are already in it.
- **tj/sched_ext** `for-7.4-fixes`, `for-7.4`, `for-7.5` and `for-next` — all
  four tips are `4c2e0751d5e6` (2026-11-02, "Reject scx_bpf_destroy_dsq() in
  tracing programs"), already in the base. No branch carries a newer commit.
- **`lore-sched-ext`** — the only post-base fix is the 2026-11-04 `exit_kind`
  patch adopted as `2421`. The 2026-11-03 `6.18.y` backports are stable-only
  (the 7.x base already has the underlying fix); "Say hosting instead of
  running" is comment-only; the 2026-11-02 `proxy_reset_donor()` fix is inert
  because `CONFIG_SCHED_PROXY_EXEC` is unset.
- **NUMA preferred-node series (2026-10-27)** — not in the base, and this is a
  single-socket / one-NUMA-node machine, so it earns nothing. Rejected.
- `repos/torvalds` and `repos/tip` are stale (last fetched 2026-09-21) and were
  not used for the verdict; `linux-next` is the current merged view.

## Sweep 2026-11-05 — seven shared carries and two preview-only

The shared carries — `1238`, `1320`–`1325` — are documented with full
provenance in `sleepy-rc/PATCH_SOURCES.md`, "Sweep 2026-11-05". The preview
also carries two patches the rc base cannot take:

| Patch | Change | Why |
|---|---|---|
| `1326` | `drm/amdgpu/gfx12: program the SPM VMID once the RLC runs` (Jesse Zhang; `Reviewed-by: Christian König`) | `Fixes: 38e07c072833`; program the `gfx_v12_0` SPM VMID after the RLC starts. `v7.3` still has the old 4-argument runtime update, so the bug does not exist there and the patch fails the rc base. Commit `fde467d9112b`. |
| `2507` | `Revert "iommu/amd: Force identity mode for selected GPUs only"` (CachyOS `cf18d488df9d`) | Reverts `bf5bdfd1f8d4`; discrete GPUs behind an ATI PCIe switch stay in a translated domain and amdgpu PSP firmware loading faults. This machine's RX 9070 XT (`1002:7550`) is behind an ATI bridge (`1002:1479`) and the preview runs `DMA-FQ`; the rc base predates the commit and runs the old identity logic. Applies to `next-20261104` at offset -6. `Closes: https://github.com/CachyOS/linux-cachyos/issues/1095`; the author is a GitHub handle, so provenance is the CachyOS commit plus the issue. |

The preview's `1326` and `2507` are absent from `sleepy-rc`; all seven shared
patches apply to both clean bases and both series. The SCDC scrambling fixes
are preview-only in shape but inert (no amdgpu caller), the UCLK DPM patch
returns early on DCN 4.0.1, and the lz4/zstd candidates remain unready — all
rejected for the same reasons recorded in the rc ledger.

`audit_series.py`: **146/146** on `next-20261104`; the rc series is
**324/324** on `v7.3`.

## Sweep 2026-11-05 (second pass) — bumped to `next-20261105`; 150 patches

The second pass adopts the shared `1183`, `1327` and `3001` (documented with
full provenance in `sleepy-rc/PATCH_SOURCES.md`, "Sweep 2026-11-05 (second
pass)"), the preview-only `1184`, and updates `2808` to v3.

| Patch | Change | Why |
|---|---|---|
| `1183` | `drm/amd/display: drop RGBA8888 from plane format lists` (MuXian Chen) | DC rejects RGBA8888 with `-EINVAL` but the plane format lists advertise it; remove the two entries to stop the `Unsupported screen format RA24` flood (work item #5339, including RX 9070 XT reports). Applies to the preview series. Message-ID `<20261030164327.8461-1-a18165943161@gmail.com>`. |
| `1184` | `drm/amd/display: Remove DCN401 RDPCS PHY state reads` (Tony Cheng; `Reviewed-by: Leo Li`) | DMCUB can gate REFCLK; reading RDPCS with REFCLK off can hang. Removes the reads added by `4b21ed5d08af` (merged as `c775493b6dc0`). ASDN commit `1dc7605abf45`; preview only because `v7.3` lacks the read commit. |
| `1327` | `drm/amdgpu: release the IMU firmware with the other GFX microcode` (Jesse Zhang; `Reviewed-by: Alex Deucher`) | `gfx_v12_0_free_microcode()` leaked `adev->gfx.imu_fw`. Message-ID `<20261105091632.954712-1-Jesse.Zhang@amd.com>`. |
| `3001` | `usb: pci-quirks: always assert xHCI OS ownership` (Rishabh Jain; `Reviewed-by: Mario Limonciello (AMD)`) | Assert the HC OS Owned semaphore for the standard xHCI handoff; without it the AMD PROM21 xHCI (`1022:43fc`) fails S3 Controller Restore State with `USBSTS 0x401` and resets its root hubs. v6 Message-ID `<179338900780.73175.16604680938007633313@gmail.com>`. |
| `2808` | **v2 → v3** — `mm/swapfile: drop a large unmapped swap-in folio in unuse_pte()` (Mani Tofigh; `Reviewed-by: Nhat Pham`) | v3 lets the helper warn on a dirty folio and drops it unconditionally; comment wording from David Hildenbrand. Message-ID `<20261105-swapin-large-unmapped-v3-1-d5906e4cf18d@columbia.edu>`. |

Everything else in the second pass is rejected or already carried; the reasons
are in the rc ledger. RA24 and IMU apply to the rc series as well; RDPCS and
`2808` v3 are preview-only.

`audit_series.py`: **150/150** on `next-20261105`; the rc series is
**327/327** on `v7.3`.

The follow-up build `2026.11.05-2` replaces `1316` with Felix Kuehling's
maintainer version (`Message-ID
<20261105185828.85367-1-felix.kuehling@amd.com>`); the replacement applies in
place, so the series count is unchanged. The same pass rechecked every carried
patch for newer revisions and found only the known kbuild v5 rework, `1175` v5
and `2806` v2 resends, and found no revert of carried work.

Sashiko posted an unrebutted automated review of Felix's patch: its High
findings concern the `WARN_ON_ONCE()` branch for a foreign device-private page,
which returns without clearing `addr[i]` and can therefore double-unmap on a
later range teardown. The branch is WARN-gated; the maintainer version still
fixes the community v1's wrong VRAM computation. Watch for a v2. RA24's KUnit
finding is inert because `CONFIG_KUNIT` is not built.

## Sweep 2026-11-06 — `1316` v2, official CAST 7.4 port, swap fixes `2809`–`2811`

Sources refreshed on 2026-11-06: torvalds `origin/master` `a91337fb5e8e`,
linux-next `next-20261105` `ddfe51b0a0f5` — **`next-20261106` had not been
published** when the sweep finished — drm-next `6628e7d4c6b2`, agd5f and
amd-staging `178d00b16ddb`, drm-misc `de30740dccd8`, akpm-mm `95c0281e304d`,
tip `8d4a63625d78`. The sixteen lore mirrors and both freedesktop archives were
queried; none failed. The preview therefore stays on `next-20261105` and takes
the patches below on top of it.

### Changed — both packages

- **`1316` v1 → v2** (Felix Kuehling). v2 clears `addr[i]` before the
  foreign-device-private `-EINVAL` return, which closes Sashiko's double-unmap
  finding against v1, and drops the `WARN_ON_ONCE()`. Message-ID
  `<20261105204748.100841-1-felix.kuehling@amd.com>`. Applies in place.

### Adopted — both packages

- **`2809`**, **`2810`** and **`2811`** — the zswap swapcache-writeout fix, the
  swap nonfull-cluster preference v2, and the cluster-table publication race.
  Same patches, provenance and reasons as the rc ledger; all three apply to
  `next-20261105` as well as to `v7.3`.

### Changed — preview only

- **`2102` moves to the author's official 7.4 port.** The carried file was the
  local 7.3-rc7 patch hand-ported to 7.4 (documented under "lru_cast v0.2.9,
  ported to `next-20261102`"). `firelzrd/lru_cast` commit `ce117bb` adds
  `patches/0001-7.4-rc1-lru_cast-v0.2.10.patch`, the same v0.2.10 release
  written against 7.4-rc1 (2026-11-06 08:04 +0900). The vendor port replaces the
  hand port; it applies in position in the preview series and audits clean.
  The rc keeps the author's 7.3-rc7 patch, since its base is `v7.3`.
  - Delta against the hand port: the vendor patch uses
    `LRU_CAST_RB_COUNT_CALLBACKS()` for the tune-tree augmentation, keeps
    `swap_writeout_common()` instead of the renamed `cast_swap_writeout()`,
    and identifies the kswapd context from `spin_is_contended(pvmw->ptl)`
    rather than a function-pointer comparison. Every 7.4 API adapter the hand
    port needed (`valid_section_nr`, `vma_is_hugetlb`, `__swap_writeout`,
    `dst`/`src`, `VM_HUGETLB` flags) is present in the vendor patch.
  - Verified: `audit_series.py` **153/153** on `next-20261105` with the file in
    `2102`'s position.

### Not adopted

The rc ledger carries the full rejection list. Preview-specific notes:

- The io_uring close(2) fix (`2028` in the rc) is already merged in
  `next-20261105` as `cf6542493e35`; the preview does not carry it.
- The `cpufreq` boost-lock fix, the two other io_uring fixes and the tip
  scheduler/locking fixes from `tip`'s 2026-11-06 queue are merged in
  `next-20261105`, so they are base content here.
- The AMD SPM IB-path pair and the CWSR fixes are absent from this snapshot;
  see the rc ledger for why they are deferred rather than carried.
- `sched_ext` CID sharding fix: inert on a machine with all SMT siblings online;
  it will arrive with a later snapshot.

### Series state

**153 patches** (150 + 3). `audit_series.py`: **153/153** on `next-20261105`.
The rc series is **331/331** on `v7.3`.

## Sweep 2026-11-08 — `drm-fixes-2026-11-07`; six shared carries, `9093` preview only

No `next-20261106`, `-1107` or `-1108` tag was published, so the snapshot
stays at `next-20261105` and this pass only adds patches on top of it.

Shared with the rc series (same provenance and reasons in its ledger):
`1185` (`f3afbf7d832a`, DCN401 DET), `1328` (`733389cb31e2`, recovery
callbacks before sched resume), `1329` (`5b40c07c7ae9`, stop schedulers
before the reset), `1330` (`75709a35da45`, `rq_priority` on runtime priority
change) and `9091` (`623507b8f4fe`, userq map/unmap waits for a reset).

Preview only:

| Patch | Change | Why |
|---|---|---|
| `9093` | `drm/amdgpu/userq: validate the moved individual BOs on restore` (`ce5f2a25bdf6`) | The regression it fixes comes from `18decfc9e8cc`, which is in this snapshot but not in `v7.3`: the individual evicted list was narrowed to imported DMA-bufs of compute VMs, so user-queue BOs were no longer validated, locked or fenced on restore. The rc keeps `9090` instead, which covers its idle list. |

The rc-only `1331` (gfx12 SPM VMID/GFXOFF) does not apply here: this
snapshot has the 7.4 SPM-series form of `gfx_v12_0_update_spm_vmid()` and
the patch classifies neither direction. The rc-only `2422` (sched_ext reenq
UAF) is already in this snapshot.

**159 patches** (153 + 6). `audit_series.py`: **159/159** on
`next-20261105`. The rc series is **338/338** on `v7.3`.

## 2026-11-08 — experimental salkim userq series (`9200`–`9239`, preview only)

At the user's request the preview carries nanomatters/kernel-salkim's local
user-queue series **in full** — including the VM/VA-batch rework that the
userq batch completion needs. It is **not upstream**. Source:
`https://github.com/nanomatters/kernel-salkim`, branch `salkim-7.4`, tip
`0940b82e7d10` (2026-11-08). All commits are authored by Erhan Bilgili except
`9201` (Jesse Zhang) and `9239` (this tree). **None of the salkim commits
carries a `Signed-off-by` trailer**, so their provenance rests on the public
commit hashes below; this is a deliberate deviation from the sweep's usual
Check 4, accepted because the carry is preview-only and experimental. The rc
does not carry any `92xx` patch.

The commits were cherry-picked in order onto the exact 159-patch series state
(`next-20261105` + the 2026-11-08 series) and exported as `9200`–`9239`; each
file keeps its original author, date, subject and a
`(cherry picked from commit …)` trailer. `9239` is this tree's own adaptation
patch for the two interfaces that differ; it is the only `92xx` entry without
a cherry-pick trailer.

| Patch | Original commit | Subject | Port note |
|---|---|---|---|
| `9200` | `62a6b0edc972` | drm/amdgpu: Enable UserQ by default. |  |
| `9201` | `bc6f5f3cceae` | drm/amdgpu/userq: reject imported dma-bufs as WPTR BO |  |
| `9202` | `51f92810b64c` | drm/amdgpu: Preserve UserQ mappings during restore. |  |
| `9203` | `27f2e9658fc4` | drm/amdgpu: Validate pending UserQ mappings. | Kept both lists: the loop walks `individual.evicted` and `individual.needs_update`. Supersedes the `needs_update`-only loop from `9093`. |
| `9204` | `e28465e9720b` | drm/amdgpu: Avoid skipping BOs during VM locking. |  |
| `9205` | `3f46f5a2898a` | drm/amdgpu: Identify failed TLB invalidations. |  |
| `9206` | `9acc5e7264d8` | drm/amdgpu: Skip implicit UserQ waits within a client. |  |
| `9207` | `20012050854a` | drm/amdgpu: Report explicit UserQ wait failures. |  |
| `9208` | `19c0697b1f4f` | drm/amdgpu: Drop UserQ eviction fences on BO release. |  |
| `9209` | `943593f1d1d7` | drm/amdgpu: Revalidate UserQ watchdog timeouts. | Kept our `destroy_work` next to the new watchdog state; both the reset-semaphore and `state_mutex` guards are held in map/unmap; the suspend loop keeps the carried kref `put` and iteration and calls `amdgpu_userq_request_reset()` before dropping the reference. |
| `9210` | `cdcd0845980c` | drm/amdgpu: Trace UserQ restore and mapping clears. |  |
| `9211` | `d7f2ef62acb6` | drm/amdgpu: Reject UserQ signals after cancelled work. |  |
| `9212` | `6918d668e3ae` | drm/amdgpu: Correct UserQ slot availability checks. |  |
| `9213` | `0c65a779b90f` | drm/amdgpu: Add MES gang priority updates. |  |
| `9214` | `41cef94209e7` | drm/amdgpu: Report TLB completion failures. | Ported to this tree's 3-argument `amdgpu_vm_tlb_fence_create(adev, vm, fence)`: `*fence` is the dependency, so `dep` is dropped and the function returns `int`. Adds `amdgpu_tlb_fence_flush()`. |
| `9215` | `01665009ae32` | drm/amdgpu: Cancel suspended compute queues safely. | Keeps our doorbell lookup and its kref `put` on every path, and adopts the watchdog stop plus the `CANCELED` state check in `mes_userq_reset_queue()`. |
| `9216` | `4eab3be7bfd8` | drm/amdgpu: Preserve submitted SDMA fences on rollover |  |
| `9217` | `d9a1af319720` | drm/amdgpu: Keep failed VM clears pending. | Kept the failed clear pending on the list (`break` + `list_del`) instead of aborting the whole update. |
| `9218` | `dd9dc655b927` | drm/amdgpu: Complete prepared VM updates after errors. |  |
| `9219` | `bc7f3af14f16` | drm/amdgpu: Factor VM update setup and completion. | Adapted the TLB flush call to this tree's `amdgpu_vm_tlb_flush(params, fence, cb)` signature. The call passes `fence ? *fence : NULL`, as in `bc7f3af14f16` and `fa9723cc2514` (restored 2026-12-02), so a `fence == NULL` caller does not dereference the out-parameter. |
| `9220` | `940ee844a9b8` | drm/amdgpu: Batch pending mappings per BO. |  |
| `9221` | `7d83fa6e4146` | drm/amdgpu: Batch freed VM range clears. |  |
| `9222` | `47b10740affd` | drm/amdgpu: Batch sparse VA operations. |  |
| `9223` | `5851101c24e6` | drm/amdgpu: Share page-table update batches across BOs. |  |
| `9224` | `bed1ffd8d827` | drm/amdgpu: Include PRT mappings in shared update |  |
| `9225` | `39c0c05f42d9` | drm/amdgpu: Grow delayed VM update IBs on rollover. |  |
| `9226` | `895699f29291` | drm/amdgpu: Scope sparse batch retirement records. |  |
| `9227` | `824afde5e486` | drm/amdgpu: Honor completed batch dependencies. |  |
| `9228` | `f251fcea0aca` | drm/amdgpu: Propagate KFD unmap clear failures. |  |
| `9229` | `c5aba8010ccc` | drm/amdgpu: Retry pending clears before replacement | Kept our SVM GPU-VA-limit bounds check and added `amdgpu_vm_clear_freed()` before the replacement mappings. |
| `9230` | `2d255bd79245` | drm/amdgpu: Clean up failed page-table allocations. |  |
| `9231` | `be71c8d93165` | drm/amdgpu: Avoid duplicate GEM close error messages. | Dropped the duplicate GEM-close error message (the `out_unlock` block still logs) and kept our fence-path structure. |
| `9232` | `93e0b4b20cfa` | drm/amdgpu: Restrict sparse batches to supported VMs. |  |
| `9233` | `937c6da5776a` | drm/amdgpu: Preserve mappings after partial VA | Added the batch-boundary helper and `amdgpu_gem_va_update_fence()`; kept both the `fence` and `i` declarations. |
| `9234` | `510830536008` | drm/amdgpu: Retain VM batch failures. |  |
| `9235` | `5d64c2646acf` | drm/amdgpu: Add UserQ VA batch completion. |  |
| `9236` | `fb21eba1bbd2` | drm/amdgpu: Resume the device before sparse VA batches. |  |
| `9237` | `f0de1dafec7b` | drm/amdgpu: Preserve UserQ write-pointer offsets. |  |
| `9238` | `e63069042512` | drm/amdgpu: Take UserQ fence references before |  |
| `9239` | `port fixup` | drm/amdgpu: adapt the userq batch rework to this tree | **This tree's adaptation**, not from salkim: maps `last_tlb_inv` to this tree's `last_tlb_flush`, adapts `amdgpu_vm_tlb_fence_create()` to the 3-argument form, derives `adev` in `amdgpu_vm_bo_update_done()` for the carried `amdgpu_vm_bo_needs_eviction()` logic from `1058`, and restores the `out:` label. |

### Coverage

This is the complete userq/VM kernel set from the branch: **39 of 39** such
commits, plus this tree's `9239` adaptation. The branch's remaining commits
are 3 display commits (`939d96c95`, `aafab763c`, `710c48fc9`) and 9 standalone
test commits; the tests attached to kernel commits came along with them. The
VM/VA-batch block (`9216`–`9235`) is a large refactor of the page-table update
path: batched span mapping, shared update batches, delayed IB growth, batch
retirement and the `DRM_AMDGPU_GEM_VA_BATCH` ioctl. It is experimental and
preview-only.

### Series state

**199 patches** (159 + 40). `audit_series.py`: **199/199** on
`next-20261105`. The rc series remains **338/338** on `v7.3`.

## 2026-11-10 — bump to `next-20261109`; 31 absorbed drops, two ports, four carries

No `next-20261110` tag existed by 18:30 UTC; `next-20261109` (tag object
`0941356091e3`, commit `630059a5a632`) is the newest snapshot. The base moves
from 7.4.0-rc1 to 7.4.0-rc2 plus the 2026-11-09 `-next` merges, and the package
becomes `2026.11.09-1`.

### Dropped — absorbed or superseded by the new base (31)

The base now contains all of these; reverse-applying them to the clean base
succeeds or the identifiers they introduce are already present. Their files
were deleted and the pre-existing seven orphans (`1008`, `1012`–`1014`,
`1017`, `9040`, `9060`) were removed with them.

- **Display:** `1177` (FreeSync PQ for DP HDR), `1178` (DCN401 clock DTO NULL
  deref), `1179` (`allow_freesync`), `1180` (nominal VTOTAL while VRR is
  inactive), `1184` (DCN401 RDPCS PHY reads), `1185` (DCN401 DET reset).
- **GPU and KFD:** `1064` (gang fence), `1098` (CS user-fence BO in GTT),
  `1310` (sign-extended GEM_OP addresses), `1312` (`amdgpu_vm_ready()` in
  dma-buf move notify), `1313` (WPTR BO process info), `1314` (rewrite PTEs
  after VM reset), `1315` (CS chunk walk), `1318` (JPEG/VCN idle work; the
  base has the newer `early_fini`/`cancel_idle_work` form), `1321` (MES ring
  wait timeouts), `1322` (KFD dma-buf ref), `1323` (KFD BO attach unlock),
  `1328` (GPU recovery callbacks), `1329` (stop schedulers before reset),
  `1330` (drm/sched run-queue priority).
- **Scheduler and mm:** `2421` (sched_ext `exit_kind`), `2700` (zswap
  readahead bypass), `2806` (stale zswap entry), `2807` (large swap-in across
  extents), `2808` (`unuse_pte()` large folio).
- **USB and userq:** `3001` (xHCI OS ownership), `9035` (BO VA mapping offset;
  the base has the `m->offset` term), `9091` (userq reset semaphore), `9093`
  (userq restore BO validation).
- **`1304`** (cancel idle work in hw_init failure paths) and **`1326`** (SPM
  VMID once the RLC runs) are also dropped. `1304` is absorbed by the base's
  newer idle-work rework. `1326` is *not* absorbed: `next-20261109` still has
  the runtime `update_spm_vmid()` call in `amdgpu_ib.c`, so `2fb5a4572c76` has
  not landed and the bug does not exist there; re-add it when the 7.4 SPM
  series merges.

### Ported (2)

- **`2102` lru_cast v0.2.10.** Four hunks needed rebasing to the new mm
  internals: the `defer_sync_submit` field moved inside `struct swap_io_ctx`
  after the new pressure-window fields; the `lru_cast_wait_swapin()` call in
  `do_swap_page()` now sits after the zswap readahead bypass; `struct
  scan_control` (and its new `clean_below_min` bit) moved from `mm/vmscan.c` to
  `mm/vmscan.h`; and the zero-folio `lru_cast_evict_cpu()` call moved past the
  new `swp_entry_t entry` / `zswap_invalidate()` block in `swap_writeout()`.
  The `trace_mm_vmscan_lru_isolate()` call in the CAST isolate path was also
  adapted: the 7.4 tracepoint now takes `(sc, nr_requested, nr_scanned,
  nr_skipped, nr_taken, lru)` instead of `(highest_zoneidx, order, …)`, so the
  call passes `sc` and `nr_to_scan` where the old form passed `sc->reclaim_idx`
  and `sc->order`. The regenerated patch keeps the author, date, subject and
  Message-ID; it applies to both `git apply --check` and GNU `patch -F2`.
- **`2507` AMD-Vi identity revert.** Rebuilt over `2cf4be57b301`'s
  `pci_upstream_bridge()` NULL check: the base's `quirks_force_identity_mapping()`
  now carries `struct pci_dev *bridge` and checks it before `->vendor`. The
  revert semantics are unchanged (discrete GPUs behind an ATI bridge lose
  identity mode and fail PSP firmware loading otherwise). Its header diffstat
  was corrected to 11 insertions / 39 deletions.

### Adapted (1)

- **`1175` `drm/amd/display: Use memdup_user_nul in debugfs code`.** The new
  7.4 base adds `hdmi_automation_enable()`, which still calls
  `parse_write_buffer_into_params()` with the old six-argument form. The first
  build failed there: `too many arguments to function call, expected 5, have
  6`. One hunk was added, converting the new function to `memdup_user_nul()`
  and the five-argument helper. The rc base does not have the function and
  keeps the original patch.

### New carries (4)

`1186` (PSP footer sizes), `1333` (`amdgpu_vm_init_entities()` error handling),
`1334`/`1335` (set_perfcount double-lock fix and single runlist preempt) — the
same numbers, provenance and reasons as the rc ledger. `1332` (TLB fence v4)
is **rc-only**: the salkim userq/VM batch rework already owns that path here.

### Updated (1)

`2044` v6 → v7, the same replacement as the rc: v7 propagates `-ENOMEM` from
the cluster snapshot instead of falling back to a different grouping algorithm.

### Rejected in the preview

The SPM re-enable/reemit pair, the CWSR reverts, the MES context-slot series,
the idle-optimization v1, the MES queue-reset trio and the perfmon clock API
are deferred for the reasons in the rc ledger. No preview-only candidate
survived triage; the display idle-optimization v1 has confirmed Sashiko
findings and waits for v2.

### Series state

**172 patches** (199 - 31 + 4). `audit_series.py`: **172/172** on
`next-20261109`. The rc series is **343/343** on `v7.3`.

## 2026-11-11 — bump to `next-20261110`; six absorbed drops, three ports, CAKE v9

`next-20261110` (`793807ca13bf`) was pushed at 01:36 UTC on 2026-11-11, after
the 2026-11-10 sweep's 18:30 UTC check. The base moves from `next-20261109`;
the package becomes `2026.11.10-1`. The snapshot adds 3324 non-merge commits,
357 under `drivers/gpu/drm/amd` — the `amd-drm-next-7.5-2026-10-28` pull.
Sources and the full triage are recorded in the rc ledger's 2026-11-11
section; this entry covers only what differs here.

### Dropped — absorbed by the new base (6)

Removed from `source=()` and from disk with the user's explicit approval:

- **`1236`** `Update stapm_power_limit values in gpu_metrics for SMU14` —
  base commit `d2e028160b1c`.
- **`1307`** `gpu/buddy: do not pass caller list to __alloc_contig_try_harder()` —
  base commit `fb26cf4f1df4`.
- **`1309`** `gfx12: flush the scratch register write in the ring test` —
  base commit `ea449fd526d2` (same `RREG32(scratch)` flush, longer comment).
- **`1324`** `amdkfd: Don't check for vm ready on svm unmap` — base commit
  `974b87766921`.
- **`1325`** `amdgpu_fence: remove ops->release()` — base commit
  `769496d3bcc8`.
- **`2810`** `mm, swap: only prefer nonfull clusters on synchronous devices` —
  base commit `fefaa69d498b`.

`sleepy-rc` keeps all six; `v7.3` lacks every one of them.

### Ported (3)

- **`0101` bbr3.** Regenerated against the series state from CachyOS
  `origin/7.4/bbr3` (`5e201ec1d3c9` + `f5b7232063fb`). The
  `tcp_disconnect()` hunk gained the new `tp->rcv_collapse_credit = 0;`
  context line. The rc keeps its 7.3 squash.
- **`1175`.** Hunk #17 (`hdmi_automation_enable()`) dropped — the new base
  replaced that debugfs writer with `debugfs_create_bool()` in
  `e3b643d7864d`. The remaining 18 hunks apply.
- **`9207`.** Hunk #4 context rebased for the series tree: the salkim
  adaptation has no blank line before the loop's closing brace.

### Updated (4)

**`2052`–`2055` CAKE v8 → v9** (cover
`<QDISC-BA27.v9.r0.20261108195325@mojatatu.com>`, 2026-11-10). The classifier
helper comment is reworded; `2054` replaces the v8 `qstats_backlog_sub()`
undo with a snapshot-based re-derivation of the aggregate backlog and passes
the child's actual growth up the RED chain; `2055` passes `flow_mode`
explicitly and uses `qdisc_drop_reason()`. Verified as a cumulative
four-patch swap on a CAKE-less preview tree.

### Not carried here

The thirteen rc carries (`1187`, `1188`, `1336`–`1346`) are already in the
`next-20261110` base, so they are rc-only. The new salkim userq follow-ups and
the vblank/flip series are deferred for the reasons in the rc ledger.

### Series state

**166 patches** (172 - 6). `audit_series.py`: **166/166** on
`next-20261110`. The rc series is **356/356** on `v7.3`.

## 2026-11-11 (second pass) — bump to `next-20261111`; nine absorbed drops, five ports

`next-20261111` (`aaa2f954c21b`, tag object `6aa7dbf8ad5e`) was tagged at
17:42 UTC on 2026-11-11, thirteen hours after `next-20261110`. The base moves
one snapshot; the package becomes `2026.11.11-1`. The delta is 1424 commits
(1061 non-merge), 43 under `drivers/gpu/drm/amd` (36 non-merge). The one material change for
this series is `892f46c7ae70` ("drm/amdgpu: fix TLB invalidation fence
handling v4"), which replaces `vm->last_tlb_flush` with `vm->last_seq_flush`
plus `vm->last_tlb_inv` and gives `amdgpu_vm_tlb_fence_create()` a `dep`
argument — the model the salkim userq rework was written against.

### Dropped — absorbed by the new base (9)

Removed from `source=()` and from disk:

- **`1186`** `drm/amd/display: Add support for more PSP footer sizes` — base
  commit `a6836fcbb5b2`.
- **`1238`** `drm/amd/pm: time SMU metrics caches with ktime` — base commit
  `5c6732aa3abb`.
- **`1301`** `drm/amdkfd: Don't reuse a VRAM page that is still referenced` —
  base commit `1f19aa7acacb`.
- **`1327`** `drm/amdgpu: release the IMU firmware with the other GFX
  microcode` — base commit `ae8aff53de90`.
- **`1333`** `drm/amdgpu: fix the error handling of amdgpu_vm_init_entities()`
  — base commit `2f538f57501a`.
- **`1334`** `drm/amdkfd: fix double lock acquisition in set_perfcount` — base
  commit `471ec8156aeb`.
- **`1335`** `drm/amdkfd: preempt the HWS runlist once in set_perfcount` —
  base commit `eb47f647cf66`.
- **`2809`** `mm: vmscan: allow writeout of swapcache folios without anon
  mappings` — base commit `9b4df0dbda5a`.
- **`2811`** `mm/swap: publish cluster tables after reacquiring allocator
  locks` — base commit `45d3f24c31f4`.

Each was detected by the audit as `Skipping patch` against `next-20261111` and
confirmed by subject in the snapshot history. `sleepy-rc` keeps all nine;
`v7.3` lacks every one of them.

### Ported (5)

- **`9214`** — replaced with salkim's `9ba223fce66a`, which carries the
  TLB-completion reporting forward onto the `dep` signature. The `int` return,
  the `dma_fence_unwrap_for_each()` status walk and the selftest are unchanged
  in intent.
- **`9215`** — hunks #1 and #3 rebased over `d9b840682476` (the new `xcp`
  argument in `amdgpu_gfx_reset_mes_compute()`) and `3e88b710bb68` (the
  `dev_dbg()` block); the `mes_userqueue.c` hunks still applied. The added
  cancel-before-reset gate is unchanged.
- **`9219`** — the `amdgpu_vm_update_end()` helper passes the caller's fence to
  `amdgpu_vm_tlb_flush()`; the v4 rework changed that function to take a plain
  fence, so the added line reads `fence ? *fence : NULL` (restored 2026-12-02
  from `bc7f3af14f16`/`fa9723cc2514`) while the removed context line stays
  `*fence` to match `next-20261201`. One context line and one added line, no
  behaviour change for non-NULL callers.
- **`9233`** — the tail of `amdgpu_gem_va_update_vm()` is the v4 merged-fence
  block rather than the old `dma_fence_get(vm->last_update)`, so the hunk now
  removes that block and returns
  `amdgpu_gem_va_update_fence(vm, bo_va, operation, survivors)`. The added
  survivors loop branches to the existing `error` label instead of a new
  `out` label, and the now-unused `fence` local is dropped.
- **`9239`** — reduced from the TLB-field mapping to its remaining tree
  adaptation: the `adev`/`current_domain` locals in
  `amdgpu_vm_bo_update_done()`. The v4 base now supplies `last_tlb_inv` and the
  four-argument fence helper itself, so the mapping and the extra `out:` label
  are gone.

### Added (1)

- **`1189`** — `drm/amd/display: Fix dm i2c adapter lifetime on teardown` v2
  (Lu Yao, `<20261111021925.63610-1-yaolu@kylinos.cn>`, 2026-11-11). The same
  patch is in the rc series; see the rc ledger for the triage.

### Series state

**158 patches** (166 - 9 absorbed + 1189). `audit_series.py`: **158/158** on
`next-20261111`. The rc series is **359/359** on `v7.3`.

## 2026-11-13 — bump to `next-20261113`; `2044` absorbed, `1317` skipped

`next-20261113` (`84abb955b101`, tag object `1b7a128c0c0f`) was tagged at
17:44 UTC on 2026-11-13. The base moves one snapshot; the package becomes
`2026.11.13-1`. The delta is 1792 commits (1431 non-merge), still cut from
`7.4.0-rc2`.

The package lists **158 patches**; **156 applied**. Two were skipped:

- **`2044`** `lib/group_cpus: snapshot cluster masks to keep grouping hotplug
  invariant` — absorbed by the base commit `8e36c3f38cea`;
  `__try_group_cluster_cpus()` is present in `lib/group_cpus.c`. The rc keeps
  `2044`; `v7.3` lacks it.
- **`1317`** `gpu/buddy: restore two-pass clear dirty guard` — context drift.
  It is inert here anyway: `amdgpu_dm_update_memclk_states()` returns early
  unless DCN 3.2/3.21, so DCN 4.0.1 never runs it.

Both remain in `source=()` and are skipped on every build; removing them needs
explicit approval (CLAUDE.md, YOU MUST NOT 8). No preview-only patch was added
this cycle — the UserQ slot fix is already `9212`.

Build: `linux-sleepy-next 2026.11.13-1`, 23 MB kernel and 34 MB headers. BTF
verified: `CONFIG_DEBUG_INFO_BTF=y`, `CONFIG_DEBUG_INFO_BTF_MODULES=y`,
`CONFIG_DEBUG_INFO_DWARF5=y`, module `.BTF` present; `CONFIG_TCP_CONG_BBR` is
unset and `CONFIG_TCP_CONG_BBR3=y`; NAP and sched_ext remain enabled.

A toolchain-only rebuild on 2026-11-13 moved both packages to
ClangBuiltLinux **23.1.5** (`llvm-23.1.5-x86_64.tar.xz`, SHA-256
`b69433120ad62420d789f601c58a5472873c724be088c99a70b72fd30ca4af3c`,
matching the signed kernel.org `sha256sums.asc`). The preview becomes
`2026.11.13-2`; no patch changes.

### Series state

**158 listed / 156 applied** on `next-20261113`. The rc series is **366/366**
on `v7.3`.

## Sweep 2026-11-16 — preview deltas for the FRL, elevator and userq carries

The authoritative per-patch provenance for this pass is the `## Sweep
2026-11-16` section in `sleepy-rc/PATCH_SOURCES.md`. This section records only
what differs in the preview.

### Base: `next-20261116`, tagged at 20:59:59 UTC

The tag appeared late, after this sweep's `2026.11.13-3` release had already
been built (which is why that release exists with `pkgrel` 3). It is cut from
`7.4.0-rc3` and adds **1712 commits (1331 non-merge)** over `next-20261113`.
The series was re-audited against it with
`audit_series.py --tag next-20261116`: **173 listed, 171 applied**, the same
two skips — `2044` (absorbed by `8e36c3f38cea`) and `1317` (context drift,
inert). A subject probe of the 1331 new non-merge commits found no other match
with a carried patch, so nothing new was absorbed into a duplicate. All nine
new carries (`1190`–`1198`), `1353`, `1354`, `2068`, `2069`, `2425` and `9240`
remain unmerged upstream on this snapshot.

### Carried as posted, not as the rc ports

- **`1195`** and **`1196`** are carried **as the author posted them** on this
  base. The rc copies are ports (the `v7.3` tree still uses the `max_polls`
  loop and carries `1136`'s `flt_no_timeout` reset in the TxFFE block); the
  preview base has the `poll_timeout_ns` loop the series was written against.
  Same numbers, same subjects, same authors — different diff, by base.
- **`1198`** is carried in full, including the `amdgpu_dm_ism_test.c` KUnit
  cases. The rc copy drops those two hunks because that file's layout differs;
  the functional `amdgpu_dm_ism.c` hunk is identical.

### `2200` (NAP v0.6.6) ported to the `7.4-rc3` cpuidle API

`next-20261116` is cut from `7.4.0-rc3`, which **moved the latency request out
of the public header**: `cpuidle_governor_latency_req()` is no longer declared
in `include/linux/cpuidle.h` (it moved to the private
`drivers/cpuidle/cpuidle.h`) and the cpuidle core now stores the per-device
value in `struct cpuidle_device.latency_req`, refreshed in `cpuidle_select()`
*immediately before* the governor's `select()` runs. NAP v0.6.6's in-tree path
still calls the old function, so the first build of this snapshot failed with
`call to undeclared function 'cpuidle_governor_latency_req'` in `nap.c:283`.

The preview copy is ported: the in-tree branch drops the
`#define nap_latency_req cpuidle_governor_latency_req` line and the select path
reads `dev->latency_req` directly. The value and its timing are identical —
same computation, same point in the flow. The `NAP_OOT` test-harness branch is
untouched. The rc keeps the original v0.6.6 because `v7.3` still has the
function in the public header. Upstream NAP has no newer release (v0.6.6,
2026-11-01), so this port is ours and is the one to re-check when firelzrd
publishes v0.6.7.

### Preview-only carries

| Patch | Subject | Why preview only |
|---|---|---|
| `2425` | `sched_ext: Block a retained donor before PI deboost routes it back to sched_ext` (Tao Cui) | `v7.3` has no `scx_prepare_task_sched_change()` or proxy-donor infrastructure; the patch cannot apply there. |
| `9240` | `drm/amdgpu: Handle UserQ restore allocation failures` (Erhan Bilgili, salkim `fb85af1fa1ea`) | The UserQ restore path exists only in the 7.4 tree. |
| `9241` | `drm/amdgpu: Enable TLB fences on first UserQ creation` (Erhan Bilgili, salkim `e45eee6487c8`) | The first-UserQ TLB flush is only needed where UserQ is enabled; the 7.3 base has no UserQ stack. |

### Applied in order

`1190` → `1191` → `1192` → `1193` → `1194` → `1195` → `1196` → `1197` →
`1198`. `1193` depends on `1192` having moved the polling block; its guard is
anchored on the moved block. `1195`–`1197` are independent of the polling
lifetime fixes but share `link_hdmi_frl.c` with `1194`, which is why `1194`
precedes them.

### Series state

**173 listed / 171 applied** on `next-20261116`; the two skips are `2044`
(absorbed by `8e36c3f38cea`) and `1317` (context drift, inert on DCN 4.0.1).
The rc series is **382/382** on `v7.3`.

## Bump 2026-11-18 — `next-20261117`

`next-20261117` (`7cfbf79c66c6`, tag object `5ddd72f9b85f`, tagged 2026-11-17
23:43 UTC) is the newest linux-next tag; no `next-20261118` existed as of
14:36 UTC on 11-18. It adds 1,758 non-merge commits over `next-20261116`. The
preview release is **2026.11.17-1**.

### Ported — `2036` to the new socket-memory API

The snapshot renamed `__sk_mem_raise_allocated()` to
`__sk_mem_raise_allocated_reason()`, which returns `enum skb_drop_reason` and
uses `SKB_NOT_DROPPED_YET` for success. The first build failed at
`net/ipv4/tcp.c:1935` with `call to undeclared function
'__sk_mem_raise_allocated'`. The preview copy now calls the new helper and
tests `reason != SKB_NOT_DROPPED_YET`; the `net/core/sock.c` hunk's context
line was updated to `return SKB_NOT_DROPPED_YET;`, which is the base's return
in that block. Both `git apply --check` and GNU `patch -F2` are clean. The rc
copy keeps the old API because `v7.3` still has `__sk_mem_raise_allocated()`.

### Updated — CAST (`2102`) v0.2.10 → v0.2.11

The author's `0001-7.4-rc3-lru_cast-v0.2.11.patch` does not apply to
`next-20261117` as produced (the snapshot's 7.5 MM changes drift
`mmzone.h`, `swap_ops.h`, `page_io.c` and `vmscan.c`). The preview copy is the
author's 7.4-rc3 **content** with those base adaptations kept from the
previous local port; the four v0.2.11 regions (`mm/filemap.c` include,
`mm/rmap.c` `pte_present()` guard, `compat/kernel.h` memcg-off branch,
`policy/balance.c` zspages removal) were transplanted and verified against a
clean `next-20261117` worktree. `LRU_CAST_VERSION` is `0.2.11`; the zspages
helpers are gone.

### New carries

| Patch | Subject | Why preview |
|---|---|---|
| `1239`–`1243` | amd-pstate v2 correctness fixes | The driver is present and the fixes are not in the snapshot. `1243` is the author's unported 7.4 patch here; the rc copy is the v7.3 port. |
| `2078` | `r8169: fix RTNL deadlock in runtime suspend` | Posted after the snapshot; the preview's RTL8125B uses the same driver. |
| `2426` | `sched: Lift cgroup update locking to core` | Merged in tip `342fe98c3431` after the snapshot; `scx_cake` is live. Preview uses the same v7.3-style port as the rc. |
| `2427` | `sched_ext: Don't route tasks to SCX before __scx_enabled is fully patched` | `for-7.4-fixes`, not in the snapshot; `scx_cake` uses this path. |
| `2509` | `x86/mce/amd: Don't poll unpopulated SMCA banks` | Posted 11-17 after the snapshot; Zen 4 SMCA. |
| `1199` | `drm/amd/display: Keep FreeSync flip timing across plane resets` | agd5f 11-17, not in the snapshot; VRR. Applies with fuzz 2 in the commit-planes hunk, and the inserted call lands on the same `dc_plane` block. |
| `1355` | `drm/amdgpu: don't take a per VM kernel BO for a page table` | agd5f 11-17, not in the snapshot; exact navi48 reset-then-submit `-EINVAL` failure. |

`2073`–`2075`, `2508` and `2812` are rc-only because the snapshot already
contains them.

### Series state

**184 listed / 182 applied** on `next-20261117`; the two skips are `1317`
(context drift, inert on DCN 4.0.1) and `2044` (absorbed by the base). The rc
series is **398/398** on `v7.3`.

## 2026-11-18 (second pass) — PRT explicit-sync carried; salkim VA-batch replaced

The preview now carries Natalie Vock's **PRT explicit-sync v2** as
`0900`–`0909` in a new preview-only range. The series applies cleanly to
`next-20261117` **after the salkim stack is reduced to its UserQ/lifecycle
half**. The release is `2026.11.17-2`.

### Why the salkim VA-batch half is not carried

Erhan Bilgili's `9217`, `9220`–`9227`, `9229`, `9231`–`9236` and `9239`
implement a second VA-batch design: `AMDGPU_GEM_VA_BATCH`,
`amdgpu_gem_va_batch_ioctl()`, `amdgpu_vm_update_batch`,
`amdgpu_vm_bo_update_done()`. PRT rewrites the same
functions around `amdgpu_vm_update_ctx` and `AMDGPU_GEM_VA2`. A three-way merge
of the two trees produced 78 semantic conflicts in `amdgpu_vm.c`,
`amdgpu_vm.h`, `amdgpu_gem.c`, `amdgpu_gem.h`, `amdgpu_amdkfd_gpuvm.c` and
the UAPI header: both designs want to own the VM update state machine. Keeping
both would mean one batch path running on top of the other's pending lists.
The preview keeps PRT's upstream batching and drops the duplicate salkim
block.

**What is lost:** the `AMDGPU_GEM_VA_BATCH` ioctl and its cookie/query UAPI.
Userspace that calls that ioctl must move to `AMDGPU_GEM_VA2`. The rest of
the salkim Proton work is kept.

### Kept salkim work (UserQ and lifecycle)

`9200`–`9216`, `9218`, `9219`, `9228` (ported, see below), `9230`, `9237`,
`9238`, `9240`, `9241`. These are the UserQ enablement, restore/validation,
TLB-invalidation reporting, MES gang priority, fence and SDMA-rollover,
page-table allocation, KFD unmap error propagation, restore-failure fixes and
the first-UserQ TLB-fence setup.
All apply cleanly after PRT; UserQ stays enabled by default.

### Ports

- **`1058`** — `amdgpu_vm_bo_update()` now takes the PRT context, so the
  `current_domain` local and the `amdgpu_vm_bo_needs_eviction(ctx->adev, …)`
  call were adapted to `ctx`. The other 11 hunks are unchanged.
- **`9057`** — `amdgpu_vm_clear_freed(ctx)` now re-adds a failed mapping to
  `ctx->freed` instead of freeing it; `amdgpu_vm_update_ctx_fini()` moves it
  to `vm->delayed_freed`, so the clear is retried.
- **`9081`** — the userq restore path's seq64 update was written against the
  old `amdgpu_vm_bo_update(adev, …)` signature. It now wraps the same update
  in `amdgpu_vm_update_ctx_init()`/`_fini()` and passes the context.
- **`9228`** — `unmap_bo_from_gpuvm()` now keeps and returns the error from
  `amdgpu_vm_clear_freed(&update_ctx, …)` instead of discarding it with
  `(void)`. The rest of the salkim function is unchanged. This is an
  independent KFD error-propagation fix that was not batch-specific.
- **`9241`** — `amdgpu_vm_enable_tlb_fences()` and the
  `need_tlb_fence = false` initialisation apply unchanged. The
  `amdgpu_gem.c` hunk (a `READ_ONCE()` in `amdgpu_gem_va_batch_supported()`)
  and the `test_va_batch.py` hunk are dropped: both belong to the salkim
  VA-batch design removed with `09xx`. The new function flushes pending
  `AMDGPU_FENCE_OWNER_VM` page-table writes and the PASID TLB before the
  first user queue can submit, then sets `need_tlb_fence` so later updates
  publish completion fences.
- **`1311` is dropped in the preview.** PRT replaces the synchronous
  input-fence wait with `amdgpu_sync_fence(&ctx->sync, …)`, so there is no
  `dma_fence_wait()` left to make interruptible. The rc keeps `1311`.
- `1317` and `2044` remain the two skipped patches.

### Series state

**177 listed / 175 applied** on `next-20261117`; the skips are `1317` and
`2044`. The rc is unchanged at **398/398** on `v7.3`.

## 2026-11-18 (third pass) — salkim TLB-fence fix ported; unmap/restore fixes deferred

Context: a Predecessor session on `2026.11.17-3-sleepy-next` hit a UserQ
hang at 20:12:55. The hang-detect worker tried a per-queue
`MES_SCH_API_RESET` and MES answered with
`status=0x81000800` (`MES_ERROR_API`, opcode 8, api_err 0), so the driver
escalated to a full mode1 reset (`AMDGPU_RESET_SRC_USERQ`); VRAM loss then
took down cosmic-comp and the session. Predecessor had run fine on the same
kernel earlier, so the hang is intermittent. The audit below re-checks the
salkim branch against the preview's current userq/VM carries.

### Ported

- **`9241`** — `e45eee6487c8` "Enable TLB fences on first UserQ creation"
  (2026-11-08, cherry-picked from `d305fb5f579f`). Applies on top of `09xx`
  with two hunks dropped (see *Ports* above). Verified forward with both
  `git apply --check` and `patch -p1 --forward --dry-run -F2` against the
  series-applied tree; the reverse check fails, so it is genuinely new.

### Deferred, with reasons (checked against this tree, not the salkim tree)

- **`072b48bf564d` "Add explicit synchronization for VM unmaps"**
  (2026-11-11) cannot land on the PRT hybrid. It changes
  `amdgpu_vm_bo_unmap()` to take a `bool explicit_sync` and threads a
  second `freed_explicit` list through `amdgpu_vm.c`; this tree's signature
  is `amdgpu_vm_bo_unmap(struct amdgpu_vm_update_ctx *, …)`, and PRT's
  `AMDGPU_GEM_VA2` is already the explicit-sync VA path. Its
  `amdgpu_amdkfd_gpuvm.c`, `amdgpu_csa.c` and `amdgpu_gem.c` hunks fail on
  those signatures. Re-owning the unmap state machine would repeat the
  two-design conflict that removed the salkim VA-batch block. radv-salkim
  queries `AMDGPU_IDS_FLAGS_VM_UNMAP_EXPLICIT_SYNC`; without the flag it
  keeps the legacy path, so this is a loss of an optimization, not of
  correctness.
- **`e49ec4b5bdb` "Fix UserQ userptr restoration" and `0d1c6d5c53c59`
  "Allow interrupting UserQ restore retries"** (2026-11-12) are a ~1.2k-line
  rework of `amdgpu_userq_vm_validate_and_restore_queue()`. The
  eviction-fence rearm and the `amdgpu_vm.c` lock/validate hunks apply, but
  four `amdgpu_userq.c` hunks and the `amdgpu_vm_lock_individual()` prototype
  hunk assume the batch-era restore code; this tree's function carries
  PRT's update context, the seq64 restore update and
  `amdgpu_vm_spm_update()`. Deferred to the next port pass rather than
  dropped: the fix is real, but it needs the restore state machine re-owned,
  and `next-20261118` is the safer base.

### Next base

`next-20261118` exists (tag ref `66d427575d0a`); the follow-up is the version
bump, which must re-validate this 177-patch series and the 398-patch rc
series against the new snapshot. The bump is a separate pass per `CLAUDE.md`.

## Bump 2026-11-18 — `next-20261118`

`next-20261118` (tag ref `66d427575d0a`, peeled commit `e8017d29067f`) is the
new preview base. `_srctag` moves to `next-20261118`, `pkgrel` resets to `1`
and the release becomes **2026.11.18-1**. The rc series is unchanged
(398/398 on `v7.3`).

The snapshot is one day newer and pulls the next drm-next merge. The diff in
the files our carries touch is small but decisive: `amdgpu_kms.c` gains the
corrected UserQ slot checks and a revised vblank-cached read, `amdgpu_vm_pt.c`
gains `amdgpu_vm_pt_clear_flags()`, and `kfd_svm.c` gains an `evict_lock`
around the first SVM eviction. That absorbs five carries and shifts three
more.

### Absorbed by the new base — now skipped, removal pending approval

Each of these fails forward and reverse-applies cleanly or is present in the
new base's own form; none was removed from `source=()` without sign-off.

| Patch | Evidence |
|---|---|
| `1192` | The base's `amdgpu_dm.c` already queues the FRL poll outside `dc_lock`; `patch` reports "Reversed (previously applied)". |
| `1194` | Reverse-applies cleanly against the series tree; the base keeps patched HDMI panels on FRL across detect. |
| `1320` | The base's `amdgpu_kms.c` contains the fix in a newer form (`in_task()` branch and the `drm_WARN_ON_ONCE` rationale). |
| `1355` | Reverse-applies cleanly; the base allocates no per-VM kernel BO for the page table. |
| `9212` | The base's `amdgpu_kms.c` already carries the corrected `adev->gfx.disable_uq` / `adev->sdma.disable_uq` checks. |
| `1199` | **Removed from `source=()`** — it applied but installed a *second* `dm_plane_inherit_flip_time()`; the base already defines it (3 occurrences in the base, 5 in the series tree). The build failed on the redefinition, which is the duplicate-insertion trap. The file is kept under `retained/` for provenance and is not scanned as an active patch. |

`1317` and `2044` remain the two long-standing inert skips.

### Regenerated

- **`1302`** — the retry-backoff hunk moved into the base's new
  `if (evicted_ranges == 1)` block under `evict_lock`; the assignment is now
  three tabs deep. The rest of the patch is unchanged.
- **`9218`** — `amdgpu_vm_pt_clear()` was rebased onto the base's
  `amdgpu_vm_pt_clear_flags()` helper. The patch's intent is preserved: the
  commit still runs after a failed `update`, and the update error wins
  (`ret = commit; if (!r) r = ret;`).
- **`9219`** — applies unchanged once `9218` is in place; the earlier skip was
  a cascade from the missing `9218` context, not a snapshot change.
- **`9237`** — the kernel hunks applied unchanged. The `test_userq_upstream.py`
  hunk was merged with the snapshot's new inline `userq_props` layout and
  keeps the added `wptr_bo_offset` field.

### Series state

**176 listed / 169 applied** on `next-20261118`. Seven skips: `1317` and
`2044` inert, and `1192`, `1194`, `1320`, `1355`, `9212` absorbed by the new
base (removal awaits explicit approval). `1199` was removed from `source=()`
because it applied as a duplicate definition and broke the build. The rc
remains **398/398** on `v7.3`.

### Revision check (2026-11-18, after the bump)

Every carried patch was compared with the newest posting in the lore git
mirrors. `1198`, `1239`–`1243`, `1354`, `2509`, `2068`/`2069`, `2427` and the
PRT `0900`–`0909` series match the latest postings (v2/v3 where applicable).
One newer revision exists: **`2044` is v7 here, v8 was posted 2026-11-14**
(the `cluster_snapshot` NULL check moved from `goto no_cluster` to an early
`return 0`). It is deferred: the preview skips `2044` because the snapshot
already carries the fix, and the rc's `v7.3` copy applies and is not being
rebuilt in this pass. No revert of any carried subject appeared in the lore
mirrors, linux-next or mainline; the two SPM reverts in `next-20261118`
(`amdgpu_fence.c`, `amdgpu_ib.c`) do not touch a carried patch (the preview
does not carry `1331`).

### Oldest-first carry check for the next sweep

The salkim `salkim-7.4` tip is `5882e6cba106` (2026-11-14). Everything after
our sync point is accounted for: `e45eee6487c8` is `9241`; `e49ec4b5bdb` and
`0d1c6d533c59` are the deferred restore pair; `072b48bf564d` is the deferred
unmap-sync patch (PRT owns that path here); `82255a55fc4b`, `54e057e7902b`,
`1ef3dc7c8d57`, `f3fdd23a079c`, `6ca88a0094aa`, `29831c84c558`,
`d9608d20cfb0` and `ef3bd4ad390e` build on the removed batch/private-gateway
design and are not applicable.

## 2026-11-18 (fourth pass) — Sashiko review of PRT v2; local fixups `9300`–`9301`

Sashiko reviewed the carried PRT explicit-sync v2 series (`0900`–`0909`;
7 of the 10 patches) on 2026-11-17: **1 Critical, 23 High, 12 Medium and
5 Low** findings, unrebutted at the time of this pass. The only human reply
was Dave Airlie's request to name the new ioctl VM_BIND rather than
`AMDGPU_GEM_VA2`.

Two preview-only fixups now sit in the new `9300`–`9399` range, applied
after the whole series. Release **`2026.11.18-2`** (pkgrel 2, the same
`next-20261118` base):

- **`9300`** — `amdgpu_vm_update_ctx_rollback()` unlinks `ctx->cleared`
  and frees the mappings on `ctx->new` (Critical from patch 08, High from
  patch 06); an unmap of a mapping already staged for clearing moves it to
  `ctx->deleted` (High, patch 05); `amdgpu_vm_bo_del()` unlinks a still-dirty
  `update_link` before freeing the `bo_va` (High, patch 05);
  `unmap_bo_from_gpuvm()` commits the context before clearing freed PTEs
  (High, patches 04/08); `amdgpu_vm_bo_map()` walks every overlapping
  mapping and rejects overlaps not covered by the ranges cleared in the
  context (High, patch 08).
- **`9301`** — `DRM_IOCTL_AMDGPU_GEM_VA2` uses the 56-byte
  `drm_amdgpu_gem_va2` (High — it previously copied 8 bytes past the user
  struct); VA2 unmaps pass the VA, not the flags (High); runtime PM is
  acquired (High); the gobj and fence references are released on the error
  paths (High); the output fence is initialized when `clear_freed()` fails
  (High); `amdgpu_gem_add_input_fence()` returns the right error and drops
  the fence on failure, and the legacy ioctl releases the context on that
  path (High); the timeline handle array is freed on success (High).

Still deferred, with reasons: the `clear_freed()` span clamp (patch 04 —
needs the freed-mapping split reworked), the stale `vm->delayed_freed`
overwrite (patch 02 — deferred-update semantics), the 32-bit PFN truncation
(patch 03 — x86_64-only target), and the VA2 dirty-BO locking and
`last_pt_update` merge (patch 09 — needs the lock set reworked). Carry these
forward to the next PRT revision (v3).

### Series state

**178 listed / 171 applied** on `next-20261118`; the seven skips are
unchanged. The rc remains **398/398** on `v7.3`.

## Bump 2026-11-20 — `next-20261120`; salkim syncobj BO-lock fix `9242`

`next-20261120` (tag ref `2c0da72bad56`, peeled commit `909ef7a9a30f`) is
the new preview base. `_srctag` moves to `next-20261120`, `pkgrel` resets to
`1`, and the release becomes **2026.11.20-1**. The rc series is unchanged.

The two-day range (`next-20261118` → `next-20261120`, 2,572 commits) pulls
the next drm-next and sched_ext merges. In our files that absorbs four more
carries and leaves one context failure.

### Newly absorbed by the base — now skipped, removal pending approval

| Patch | Evidence |
|---|---|
| `2068` | The base's elevator rework carries the “don't request a module for the none elevator” behaviour; `patch` reports “Skipping patch”. |
| `2069` | Same: the base's `elevator_change()` returns early when the elevator does not change. |
| `2426` | The base has tip commit `342fe98c3431` (“Lift cgroup update locking to core”); the patch reverse-matches. |
| `2427` | The base carries the `__scx_enabled` task-switch gate; the patch reverse-matches. |

These join `1192`, `1194` and `1355` from the previous bump, and the two
long-standing inert skips `1317` and `2044`.

### Regenerated

- **`9212`** — the kernel hunks are fully absorbed by the base (the corrected
  `disable_uq` checks are already there), so the patch now carries only its
  selftest half: the `struct userq_props` split and the slot-availability test
  cases. This makes the patch a clean one-file apply in both the cumulative
  audit and `prepare()`, which previously skipped the whole patch and left the
  named-struct layout uninstalled.
- **`9237`** — the selftest hunk now targets that named `struct userq_props`
  layout; the previous revision expected the anonymous inline struct. Kernel
  hunks are unchanged.

### Hard failure — absorbed, left in place

- **`1320`** no longer reverse-matches after the display merge; hunk #1 fails
  at `amdgpu_kms.c:1699`. The base still contains the fix in its newer
  `in_task()` form, so the patch stays listed and `prepare()` skips it.

### Added — `9242`, salkim syncobj-only UserQ waits

`9242` carries Erhan Bilgili's `6d5962449a37` (2026-11-19) from
`nanomatters/kernel-salkim` `salkim-7.4`: when a UserQ wait has neither read
nor write BO handles, skip `drm_exec_init()` and go straight to counting or
returning fences. The kernel hunks applied unchanged; the selftest's
`check_empty_bo_lists()` call site was rebased onto this tree's
`check_reference_publication()` context, and the call itself moved with the
rejected hunk. The patch is experimental salkim work with no
`Signed-off-by`, consistent with `9200`–`9241`. The
`(cherry picked from commit 6d5962449a37e8f9cf29837d5835956789d19296)` line was
restored on 2026-12-02; it matches the commit pinned in `repos/linux-salkim`
(`linux-salkim-7.4/PKGBUILD:88`) and `origin/salkim-7.4` HEAD `9e0fa315de9a`.

Rejected from the same branch: `7e56dcf10ab5` (prioritize revalidation of
evicted private BOs) and `0504f1c07a19` (validate high-priority BO-list
entries first). Both build on the `amdgpu_salkim.c` private-gateway design
removed with the VA-batch block on 2026-11-18; `7e56dcf10ab5` edits
`amdgpu_salkim.c` directly. **Correction (2026-12-02):** the kernel hunk of
the high-priority BO-list change (`78fb3c6d5616` on `salkim-7.3`) uses the
upstream `drm_amdgpu_bo_list_entry.priority` and does not depend on
`amdgpu_salkim.c`; only its `test_bo_priority.py` hunk depends on the rejected
`95e404fa2309`. It stays deferred because it affects only the legacy
`AMDGPU_CS` BO-list path, which the live UserQ submission/restore path does
not use.

### Source sweep

- **drm/amd work items** (79 open and 12 closed issues updated in the window):
  the two threads that produced patches are already carried — `#6115`
  (DCN401 cursor stutter) is `1198` v2, and `#6116` (RX 9070 XT reset after
  suspend) is `1354` v2. `#6051`/`#5217`'s `63e19ef3ddab` is in both bases.
  Six fixes merged upstream on 2026-11-17/18 are all in `next-20261118`; each
  is on a path this machine does not use (DP, MST, eDP/PSR) or cosmetic. No
  new adoptable commit.
- **Watch, not carried**: `#6141` (uncleared VRAM after GPU reset, security)
  and `#6151` (zero-sized AUX transactions) have patch attachments under
  review, not commits. `#6169` (VCN forces MCLK), `#6161` (HDMI FRL
  `FLT_UPDATE` timeout), `#6154` (HDMI 4K120 blinking) and `#6156` (GFX12 ring
  timeout) are on-target bug reports with no fix.
- **New on-target postings, triaged and deferred**: the r8169 MDIO-bus lock
  (`<20261117060120.1175-2-javen_xu@realsil.com.cn>`, v3 1/3), the NVMe
  passthrough doorbell fix (`<20261117130743.2871972-1-houtao@huaweicloud.com>`)
  and the zswap root-memcg shrinker fix
  (`<20261114002822.1043378-2-joannelkoong@gmail.com>`, v3 1/4) all apply
  cleanly to the series tree, but each is an early part of a series still under
  review. Keep the current carries and re-check at the next sweep.
- **CAKE v11 3/4** (`<QDISC-BA27.v11.r0.20261116134053-3@mojatatu.com>`)
  expands `2054` from 12 to 29 qdiscs. The archive copy is corrupted at
  `sch_plug.c` (a wrapped line decodes as `...+<`), so it needs a deliberate
  reconstruction against the base, not a drop-in. Deferred.
- **UserQ gang and doorbell-range query** (Alex Deucher, 2026-11-18, 11
  patches) adds new UAPI and is not carried. **io_uring drain** is now complete
  in the archive; the ledger's half-archived note is stale. **sched_ext 7.5
  fixes** (idle stacking, `dispatch_max_batch`) target a newer base than
  `7.4-rc3`. All deferred.
- **CAST** (`lru_cast`) is v0.2.11 (`fe915da3`, 2026-11-18), already carried
  as `2102`; no newer posting.
- **NAP** is v0.6.6 (`5092cfd`, 2026-11-01), already carried as `2200`; no
  newer posting.
- **CachyOS** `7.4/*` moved on 2026-11-15/16, but the deltas are hybrid-only
  (amd-pstate CAS / HFI) or already in the base (zswap request stack); `0101`
  already contains the `7.4/bbr3` head's content. No new on-target carry.
- **sirlucjan** has no `7.4` line; its newest branch is the 2026-10-20 `7.3`
  update. Nothing to regenerate.
- **Phoronix** 2026-11-17–20: the only relevant kernel story is the PRT
  explicit-sync v2 write-up — already carried as `0900`–`0909` plus the local
  `9300`/`9301` fixups. No Navi 48 / DCN 4.0.1 / amd-pstate / zswap kernel
  news.

### Series state

**179 listed / 169 applied** on `next-20261120`; the ten skips are
`1192`, `1194`, `1317`, `1320`, `1355`, `2044`, `2068`, `2069`, `2426`
and `2427`. The rc remains **398/398** on `v7.3`.

## Bump 2026-11-23 — `next-20261123`; lru_cast v0.3.0, CAKE v12, rc bbr3 guard

`next-20261123` (tag ref `1422acaa190f`, peeled commit `3191063649db`) is the
new preview base. `_srctag` moves to `next-20261123`, `pkgrel` resets to `1`,
and the release becomes **2026.11.23-1**. The range (`next-20261120` →
`next-20261123`, 2,415 commits) carries the net-next 7.4-rc4 window; the
snapshot `Makefile` still names `7.4.0-rc3`.

### Series changes

- **`0101` regenerated.** The base gained `bytes_acked_syn:1;` in
  `struct tcp_sock` (net-next `a25df726c715`, “tcp: do not accept ACK of our
  ISS on active opens”), which moved the `fast_ack_mode` anchor. The bitfield
  was re-spliced at `0101`'s series position (after the twelve `0001`–`0034`
  entries) and the squash regenerated. The regenerated patch differs from the
  previous one by one added line: `fast_ack_mode:1,` replaces the previous
  `recvmsg_inq : 1,` + `fast_ack_mode:1;` pair.
- **`2102` → lru_cast v0.3.0** in both packages.
- **`2054`/`2055` → CAKE v9 → v12** (preview only; the rc does not carry
  CAKE).

### CAST v0.3.0 (`2102`)

The author's release `c2aed944f2b7` (“lru_cast v0.3.0”, 2026-11-24 02:48
+0900, i.e. 2026-11-23 17:48 UTC) replaces v0.2.11. It is a redesign, not a
version bump: walks are demand-driven (at most one per 250 ms) instead of
once a tick; an unmapped file page is known after its first read and waits on
a separate arrival-order list; a mapped newcomer waits four walks before it
is weighed; the newcomer window is allowed to grow past its share while
memory is free and is trimmed by a worker; an ended swap write is freed from
the window's tail first; and the reclaim entry points moved into
`mm/page_io.c` and `mm/page_alloc.c`.

- **rc:** `2102-mm-7.3-lru_cast-v0.3.0.patch`, byte-identical to the author's
  `0001-7.3-rc7-lru_cast-v0.3.0.patch`. Verified at `2102`'s position (after
  the 248 preceding patches): `patch -p1 --forward -F2 --dry-run` exits 0
  with no fuzz and no rejects; the series then audits **398/398** on `v7.3`.
- **preview:** `2102-mm-7.4-lru_cast-v0.3.0.patch`, the author's 7.4-rc3
  patch ported to the `next-20261123` series state (position 110, after
  `2101`). Five hunks needed the port:
  - `include/linux/swap_ops.h` — this base's `struct swap_io_ctx` carries the
    swap pressure-window fields, so `defer_sync_submit` is inserted after
    `sis` rather than before the closing brace.
  - `mm/vmscan.h` — `struct scan_control` moved out of `mm/vmscan.c` on this
    base, so the `clean_below_min` bitfield is added to the header.
  - `mm/memory.c` — `do_swap_page()` tests `swap_entry_synchronous()` here;
    `lru_cast_wait_swapin()` is inserted at the same point in the swap-in
    path.
  - `mm/page_io.c` — the zero-filled branch keeps a local `entry`; the
    `lru_cast_evict_cpu(t0, nr)` call is added after
    `swap_zeromap_folio_set()`.
  - `mm/vmscan.c` — the patch's
    `trace_mm_vmscan_lru_isolate(sc->reclaim_idx, sc->order, …)` applied with
    fuzz, but this base's tracepoint takes `(sc, nr_to_scan, …)`; the call is
    adapted to the base's prototype.

  The adapted patch differs from the author's by exactly that tracepoint
  line; the changed-line sets otherwise match byte for byte. The round trip
  was re-applied at the series position and reproduced the same diff. The
  preview series audits **169/179**, unchanged.

### CAKE v12 (`2054`, `2055`)

`[PATCH net-next v12 3/4]` (`442ba1dd9ded`) and `4/4` (`d0424b2c947d`),
2026-11-21. `2052` and `2053` are content-identical to v12 and stay as
carried. `2054` reworks the accounted-backlog guards through v10–v12 review;
`2055` compares the batched length against `U32_MAX` instead of the removed
`QDISC_MAX_BACKLOG`. Both apply at their series positions with at most fuzz 1
and no rejects. This closes the “CAKE v11, archive copy corrupted” item the
2026-11-20 sweep deferred.

### rc bbr3 zero-MSS guard (`0101`)

The rc's `0101` was byte-identical to CachyOS `7.3/bbr3`, whose
`bbr_tso_segs()` lacks the guard that the `7.4/bbr3` head
(`84f7d94553f6`) carries: a BPF caller can pass `mss_now == 0` into
`bbr_tso_segs_generic()`, which divides by it. The rc copy now matches the
7.4 head exactly (`u32 mss_now`, the `unlikely(!mss_now)` early return of
`sysctl_tcp_min_tso_segs`). Regenerated at `0101`'s position; the only
changed lines are the guard and `unsigned int` → `u32`. The preview already
had the guard.

### Not adopted, recorded

- **gup v6** — `[PATCH v6 0/9] mm/gup: walk and batch whole PTE tables in
  slow GUP` (Rik van Riel, 2026-11-23). Our `2120`–`2127` are RFC v3; v6 adds
  a ninth part (`unshare-check every page of a pte batch`) and is under
  active review. A nine-part swap with renumbering is a dedicated pass, not a
  bump add-on.
- **drm/amd work items** (160 open and 28 closed issues updated in the
  window): #6116's TBA/TMA revert is already carried as `1354` v2 and #6115
  is `1198` v2. #6141 (uncleared VRAM after reset) and #6151 (zero-sized AUX
  transactions) are attachments under review, not commits. #4773 (Chrontel
  CH7218 VRR) is a specific adapter this machine does not have. #5988's
  >255 Hz VRR fix is merged in this base but is not in `v7.3`.
- **salkim 2026-11-23 SVM series** — six `kfd_svm.c`/`kfd_migrate.c` fixes
  and one HDMI FRL line, authored today on `salkim-7.3`, none of them on
  `salkim-7.4`. A new design area, deferred.
- **CachyOS** `7.4/amd-pstate` hybrid CAS and `7.4/cachy` `ni_random` work are
  hybrid-only or inert under scx. The `7.4/bbr3` guard is adopted for the rc
  (above).
- **sirlucjan** still has no `7.4` line; its newest refs are the 2026-10-20
  `7.3` update.
- **NAP** v0.6.6 (`5092cfd`, 2026-11-01) is current.
- **BORE** 7.0.1 for 7.4-rc4 exists, but BORE is dropped from this stack.

### Source sweep — trees, lists, tracker

- **Trees** (torvalds `b6a9fa34`, linux-next `3191063649`, drm-next
  `ce0b5a66`, agd5f `8dd68a79`, drm-misc `711f63bd`, linux-pm, akpm,
  tip): no carried work was reverted in the window. The agd5f CWSR
  user-queue reverts (2026-11-09) and the RLC SPM reverts target
  infrastructure we do not carry; `1331` is a different GFXOFF/SPM change.
  New upstream commits in `next-20261123` that are not in `v7.3` —
  `654c2646522a` (GFX12 pipe reset with new CP firmware),
  `6d8e70991275` (PSP firmware signing scheme), the ACPI CPPC EPP-width
  fixes — are rc-backport candidates, not preview ones; the preview base
  already has them.
- **Mailing lists** (all 16 lore mirrors refreshed; freedesktop amd-gfx and
  dri-devel cross-checked by Message-ID): new on-target postings are all
  early-series work. Deferred with reasons: the RTL8125B RSS RFC (11-11),
  the r8169 RxOverflow clear (11-21) and MDIO-lock v3 (11-17), the
  x86/mm CPA robustness series (11-12), the CWSR/trap-handler v7
  rework (11-20), the UserQ doorbell-range/gang UAPI (11-17/18), the
  DCN401 DC2/BLS builders (already in the preview base), the zswap batching
  and xswap phase-I series, and gup v6 (above). None is a merged fix at
  this point.
- **Work items**: 160 open and 28 closed issues updated in the window; the
  on-target fix threads resolve to carries already present (`63e19ef3ddab`,
  `1354`, `1198`) or to attachments still under review (#6141, #6151).
- **Phoronix** 2026-11-10–23: the only in-window kernel story touching this
  hardware is the Valve/Natalie Vock PRT explicit-sync v2 series, already
  carried as `0900`–`0909` plus `9300`/`9301`.

### Series state

**179 listed / 169 applied** on `next-20261123`; the ten skips are
`1192`, `1194`, `1317`, `1320`, `1355`, `2044`, `2068`, `2069`, `2426`
and `2427`. `1320` is fully absorbed (the base carries the fix in its
`in_task()` form); it stays listed until removal is approved. The rc is
**398/398** on `v7.3`.

## Bump 2026-11-24 — `next-20261124`; same ten skips

`next-20261124` (tag object `ecfab21e114b`, peeled commit `3dd8c790a7b7`) is
the new preview base. `_srctag` moves to `next-20261124`, `pkgrel` resets to
`1`, and the release becomes **2026.11.24-1**. The range from
`next-20261123` is 1,442 non-merge commits; the snapshot `Makefile` names
`7.4.0-rc4`.

### Series changes

No patch needed regeneration or removal. The series still lists **179** and
applies **169**; the same ten patches skip for the reasons recorded on
2026-11-23: `1192`, `1194`, `1317`, `1320`, `1355`, `2044`, `2068`, `2069`,
`2426` and `2427`. A normalized-subject match against the 1,442 new commits
found only `2044` (already skipped) plus one false positive, so the range
absorbed no new carry. The build produced
`linux-sleepy-next-2026.11.24-1`; `pahole -F btf` decodes `task_struct` from
the installed `build/vmlinux`.

### Sweep findings

The full report is in `sleepy-rc/PATCH_SOURCES.md` under *Sweep 2026-11-24*.
Preview-relevant items:

- **kbuild build-speedups v6** — seven patches posted 2026-11-24, mapping 1:1
  to the carried `2309`, `2310`, `2313`, `2314`, `2315`, `2319` and `2320`
  (v3). The v6 series applies cleanly at the same series positions on
  `next-20261124`; `2310`, `2313` and `2314` carry substantive changes. It
  replaces seven carried patch files and needs a dedicated preview rebuild,
  so it is recorded as the next update, not adopted in this bump.
- **New amd-gfx series** — the UserQ restore-worker v3 and freezable-workqueue
  v2 postings, and the nine-part MES queue-lifecycle series (multi-GPU), all
  posted 2026-11-24 and still under review. Not merged in this base.
- **sched_ext for-7.4 fixes** — unlocked-kfunc, private-stack, RCU and
  `exit_dump_len` fixes posted 2026-11-24; not merged here. Deferred until
  they land.
- **CAST** v0.3.0 (`c2aed94`) and **NAP** v0.6.6 (`5092cfd`) are current.
  **CachyOS** and **sirlucjan** have no new on-target carries; **salkim** tips
  are unchanged (`ed9c3d67` on 7.3, `6d5962449a37` on 7.4).
- **Phoronix** 2026-11-22–24 — the CachyOS November ISO, Zstd 1.6 and the
  7.4-rc5 HID pull add no on-target kernel patch.

### Series state

**179 listed / 169 applied** on `next-20261124`. The rc is **398/398** on
`v7.3`.

## Bump 2026-11-27 — `next-20261127`; PRT rebase, 20 skips

`next-20261127` (tag object `7922eb284658`, peeled commit `e5aad2bdbbee`) is
the new preview base. `_srctag` moves to `next-20261127`; the release is
**2026.11.27-1**, then **2026.11.27-2** with the approved carries below. The
snapshot `Makefile` still names `7.4.0-rc4`;
the tree diff from `next-20261124` touches 2,176 files.

### Series changes

The base absorbed AMD's move-fence and `amdgpu_bo_fence` rework, which removed
the `tmp->start`/`tmp->last` clamping from `amdgpu_vm_bo_clear_mappings()`.
`0901`'s hunk expected that block and `0903` rewrote the whole function
including it; both are rebased. With them, `0902`–`0909`, `1058`, `9057`,
`9228`, `9300` and `9301` apply again. `0901` also needed a corrected hunk
count after the edit: with the count off by one, `patch` applied hunk 28 and
silently ignored every hunk after it, exiting 0. The missing
`amdgpu_vm_bo_del()` identifier caught it.

### pkgrel 2 — approved carries

- **`1095`/`1096` — userptr BO unlink UAF** (Jesse Zhang, 2026-11-26,
  `20261126021124.3809452-1-Jesse.Zhang@amd.com` and `-2`). The first unlinks
  userptr `bo_va` structures under `notifier_lock`; the second rejects userptr
  BOs at address 0. The report is a Navi 48 KASAN slab-use-after-free in
  `amdgpu_vm_bo_needs_update()` when a userptr close races `MADV_DONTNEED`.
  Christian König reviewed the V3 series on the list (the review is in the
  reply, not in the patch mails).
- **`2079` — r8169 RxOverflow v3** (Jure Rebernik, 2026-11-26,
  `20261126083755.1530514-1-jure.rebernik@luxonis.com`). Clears `RxOverflow`
  in `rtl8169_poll()` before `napi_complete_done()`, including when busy
  polling keeps NAPI from completing. It **replaces `2066`**, the same
  author's earlier approach of re-enabling the interrupt; `2066` was removed
  with approval. The patch applies cleanly to the preview series.
- Preview-only: the rc keeps `2066`. The userptr pair and `2079` are 7.4-era
  fixes and are candidates for a future rc release.

### pkgrel 3 — work-items follow-up

- **Removed `1183`** (drop RGBA8888 from the plane format lists). The base now
  carries the proper support: `e111f3c7258d` ("Add RGBA8888 surface pixel
  format support", including `dcn401_dpp.c` and `dcn401_hubbub.c`) and
  `e7ea5fde5017` ("Fix DCE crossbar for RGBA8888"), both 2026-11-24. `1183`'s
  workaround would now remove a format the base supports, so it is retired
  here. The rc still needs it: `v7.3` has neither commit.
- **Added `1097` — fix VRAM clearing after GPU reset** (Arunpravin Paneer
  Selvam, 2026-11-26, `20261126144240.598627-1-Arunpravin.PaneerSelvam@amd.com`,
  `Suggested-by: Christian König`, `Closes: #6141`). Clear jobs ignore the
  entity error, cleared state is invalidated when `vram_lost_counter` changes,
  and blocks whose wipe was dropped are not freed as cleared. The reporter
  tested the two attachments on #6141: the entity-error half stops the
  reproducer; this is the consolidated three-part posting. It applies cleanly
  in series order and is preview-only for now.

The preview lists **181** and applies **161**. Twenty skip:

| Patch | Reason |
|---|---|
| `0010` | Base added `HAVE_LDS_STORE_ACK_WA`; the generated `cwsr_trap_handler.h` needs re-encoding |
| `1141`, `1237`, `1354` | Absorbed upstream between the snapshots |
| `1192`, `1194`, `1317`, `1355`, `2044`, `2068`, `2069`, `2426`, `2427` | Already skipped; content is in the base |
| `1320` | Base carries the `in_task()` form; inert |
| `2309`, `2315`, `2317` | Base has the newer kbuild work |
| `2313`, `2314`, `2318` | Carried v3 differs from the base's newer `modpost`/`objtool` work |

### Sweep findings

The full report is in `sleepy-rc/PATCH_SOURCES.md` under *Sweep 2026-11-27*.
Preview-relevant items:

- **Version sweep** — `1317` v5 and kbuild v6 are already in this base; gup
  v5 needs the 7.5 `gup_must_unshare` form; `1198` v2, `2044` v8 and `2811`
  v2 add tests, a one-line change, or comments.
- **New candidates** — the V3 userptr `notifier_lock` UAF pair applies and is
  reviewed; r8169 RxOverflow v3 applies but replaces `2066`'s approach; VRAM
  clearing after reset and the VRR vtotal rebuild apply; König's `tlb_seq` v3
  conflicts with the PRT/salkim fence work.
- **CAST** v0.3.0 (`c2aed94`) and **NAP** v0.6.6 (`5092cfd`) are current.
  CachyOS adds BORE and handheld fixes only. salkim 7.4 is unchanged; 7.3 is a
  rebase of already-triaged content.
- No upstream revert of carried work.

### Series state

**181 listed / 161 applied** on `next-20261127` (pkgrel 3). The rc is
**398/398** on `v7.3`.

## Bump 2026-12-01 — `next-20261201`; `1316` v3, `2044` v8, CAKE v15

`next-20261201` (tag object `7de7fb8ebb0c`, peeled commit `d138596e9f82`) is
the new preview base. `_srctag` moves to `next-20261201`; the release is
**2026.12.01-1**. The snapshot `Makefile` names `7.4.0-rc5`; the tree diff from
`next-20261127` touches 1,879 files.

### Series changes

- **`1316` v2 → v3** (Felix Kuehling, 2026-12-01,
  `<20261201001418.26904-1-felix.kuehling@amd.com>`). v3 snapshots
  `prange->svm_bo` under `prange->lock` once per DMA map instead of taking the
  lock in the inner page loop, compares `page->zone_device_data` against that
  snapshot, and rejects device-private pages owned by another device or range
  with `-EINVAL` after clearing `addr[i]`. The patch also keeps the v2
  behaviour for pages from other GPU hives and for DAX pages.
- **`2044` v7 → v8** (Vishal Badole, 2026-11-14,
  `<20261114151403.1379591-1-Vishal.Badole@amd.com>`). `__try_group_cluster_cpus()`
  returns 0 before allocating the temporary cluster mask when no snapshot was
  captured, so the caller falls back to CPU-order grouping without the
  allocation. `next-20261201` already carries v8; the preview keeps the patch
  as a documented no-op, and the rc adopts v8.
- **`2052`–`2055` CAKE v9/v12 → v15** (Jamal Hadi Salim, 2026-11-30, cover
  `<20261130183825.229246-1-jhs@mojatatu.com>`). `2052` and `2053` are
  unchanged; `2054` is rewritten around a shared `QDISC_MAX_BACKLOG`,
  `qdisc_backlog_overflow()` and `qdisc_ancestors_backlog_room()` and adds the
  enqueue guard to 31 qdisc files; `2055` hashes before segmenting, commits the
  flow only after admission, and checks the ancestors' headroom for the split
  sum. `Reviewed-by: Victor Nogueira` and `Acked-by: Toke Høiland-Jørgensen`
  are on the series.

No patch was dropped. The series is unchanged at **181 listed / 161 applied**.
Twenty skip, the same set as `next-20261127` except that `1183` is no longer
in the preview and `2318` now skips under the build's `-F2` dry-run (the base's
newer `objtool` work; the no-fuzz cumulative audit applies it):

| Patch | Reason |
|---|---|
| `0010` | Base added `HAVE_LDS_STORE_ACK_WA`; the generated `cwsr_trap_handler.h` needs re-encoding |
| `1141`, `1237`, `1354` | Absorbed upstream between the snapshots |
| `1192`, `1194`, `1317`, `1355`, `2044`, `2068`, `2069`, `2426`, `2427` | Already skipped; content is in the base |
| `1320` | Base carries the `in_task()` form; inert |
| `2309`, `2315`, `2317` | Base has the newer kbuild work |
| `2313`, `2314`, `2318` | Carried v3 differs from the base's newer `modpost`/`objtool` work |

### Sweep findings

The full report is in `sleepy-rc/PATCH_SOURCES.md` under *Sweep 2026-12-01*.
Preview-relevant items:

- **Version sweep** — 60 higher-version hits across every lore mirror. The real
  updates are the three above; `1190` v2, `1193` v2, `1198` v2, `1354` v2,
  `1355` v3, `2068` v3, `2069` v3, `3000` v3 and gup v5 are content-identical
  or only touch test/comment/changelog lines. gup v5 still needs the 7.5
  four-argument `gup_must_unshare()` and remains deferred.
- **Work items** — 87 open issues moved since 2026-11-24. `#6141` is covered by
  `1097`; `#5671` has a reporter fix for a stale SST/MST stream on a shared HPO
  link that AMD asked to send to amd-gfx; `#2969` has a DP2 MST VRR patch from
  AMD; `#5949` is a Navi 48 HDMI-audio `EnableAudioStutterWA` patch still under
  test. None is adopted here.
- **Upstream reverts** — the only revert that touches carried work is James
  Zhu's `Revert "drm/amdkfd: move TBA/TMA back to system memory"` series
  (2026-12-01). `1354` is already inert in this base, and the series has
  open Sashiko findings, so it is watch-only.
- **CAST** v0.3.0 (`c2aed94`) and **NAP** v0.6.6 (`5092cfd`) are current.
  salkim 7.4 has no new functional commit; salkim 7.3 has a six-patch KFD SVM
  eviction/split series and an HDMI FRL training-pattern patch. CachyOS adds
  one x86 `RDSEED32` warning fix and inert `sched/fair` work.

### Series state

**181 listed / 161 applied** on `next-20261201`. The rc is **398/398** on
`v7.3` with the same `1316` v3 and `2044` v8 updates.

## Audit and apply 2026-12-02 — preview holds, salkim decisions applied

`next-20261202` was not published during the run, so the preview stays on
`next-20261201`. The audit pass added no patch. The apply pass added `9243`,
restored the `9219` fence guard and the `9242` cherry-pick line, and left
`9238` and the versions memo's removals for explicit user approval.

- **PRT v2 (`0900`–`0909` + `9300`/`9301`) is not internally consistent.**
  Keep preview-only and **HOLD — do not promote to `sleepy-rc`**. The full
  defect list is under *PRT hold detail* below.
- **`1097` v1** has two High; the v2 three-part is not accepted (renaming,
  design, Sashiko); no v3. HOLD.
- **`1316` v3** High (shared) and **CAKE `2054`** (conditional) remain.
- **salkim `9200`–`9243`:** mostly matches `origin/salkim-7.4`; `9219` now
  passes `fence ? *fence : NULL` as in `bc7f3af14f16`/`fa9723cc2514` (origin
  expression, restored 2026-12-02), and `9242` carries its `6d5962449a37`
  cherry-pick line. 26 of the 27 `92xx` patches lack `Signed-off-by` (only
  `9201` has it); the provenance gap is recorded for each.
- **Verification:** the 19 documented preview skips are `KNOWN` in
  `verify.py`; an unexpected non-apply fails. `1199` is under `retained/`.

### Restored — `9219` fence null guard (2026-12-02)

The added line in `amdgpu_vm_update_end()` now reads
`amdgpu_vm_tlb_flush(params, fence ? *fence : NULL, batch->tlb_cb)`. The
removed context line keeps `*fence` because that is what `next-20261201`
contains (`892f46c7ae70`). The expression is the one in the carried commit
`bc7f3af14f1690526db06456b81a2f542fef217c` and in `origin/salkim-7.4` HEAD
`fa9723cc25145ef9516176b3de03656701131552`; this is a restore of the origin,
not a hand-written hunk. It prevents a NULL dereference when
`amdgpu_vm_handle_fault()` calls `amdgpu_vm_update_range(..., NULL)` and
`params->needs_flush` is set, because `amdgpu_vm_tlb_fence_create()` accepts
a NULL dependency.

### Restored — `9242` cherry-pick line (2026-12-02)

`9242` again records
`(cherry picked from commit 6d5962449a37e8f9cf29837d5835956789d19296)`. The
commit exists in `repos/kernel-salkim-74`, is pinned in `repos/linux-salkim`
(`linux-salkim-7.4/PKGBUILD:88`), and matches `origin/salkim-7.4` HEAD
`9e0fa315de9a`. The kernel and selftest hunks and the rebased
`check_reference_publication()` call site are unchanged.

### Added — `9243`, wait for TLB invalidation before UserQ restore

| Patch | Original commit | Subject | Port note |
|---|---|---|---|
| `9243` | `5d8aaf0b3f21` (`origin/salkim-7.3`) | drm/amdgpu: Wait for TLB invalidation before UserQ restore. | One-line addition after `9081`'s `seq64_va` wait: `dma_fence_wait(vm->last_tlb_inv, false);`. The commit has no `Signed-off-by`; provenance rests on the public hash, as for `9200`–`9242`. |

`9241` sets `vm->need_tlb_fence`, so `vm->last_tlb_inv` tracks the asynchronous
invalidation work. The restore path waited on `prt_va`, `seq64_va` and
`vm->last_update` but not on the TLB fence. `vm->last_tlb_inv` is initialised
to `dma_fence_get_stub()`, so the wait is cheap when no fence was queued. The
patch applies cleanly at its position after `9242`.

### Not applied — approval-gated removals

`9238` stays carried: dropping it needs explicit user approval, and the
`9242` selftest rebase that would follow is not prepared. The versions memo's
preview `0010`, `1317`, `1055` and `0005` retirements also stay pending.

### Not applied — deferred salkim commits

`d554be741d51` (UserPtr restore on `vm->individual.*`),
`e38af355f910` (interruptible restore retries, gated on `d554be741d51`),
`bb1086abfa65` (PRT lifetime across TLB invalidation, gated on the PRT
decision), `ac1898053cd0` (TLB completion on BO close, review-gated),
`78fb3c6d5616` (legacy-CS BO-list priority), and the selftest-only pair
`52c2034914bb`/`981be6f658fe` remain deferred. Rejected: `95e404fa2309`,
`0573afa565a3`, the VA-batch/`amdgpu_salkim.c` stack, `259d55ee61b6` (SR-IOV),
`d90c67cac3dd` (dropped in 7.4), the KFD SVM set, `acb0e65bb726`
(superseded by `9057`/`0901`), `3add7c31eeb4` and the branch commits already
in `next-20261201`.

### PRT hold detail (`0900`–`0909`, `9300`/`9301`)

PRT stays preview-only and **DO NOT PROMOTE TO `sleepy-rc`**. No v3 posting
exists in `lore-amdgfx`, `lore-dri-devel`, `repos/pixelcluster-kernel`,
`repos/agd5f-linux` or the slice06 archives. Dave Airlie
(`<CAPM=9tzeLEgavoAwjp2H0Y55STxRr6P8_LHHM5YWLkr9qJ2Lwg@mail.gmail.com>`) and
Christian König (`<c91ef770-e8f1-4100-a9a7-ec59864cf749@amd.com>`) rejected
`AMDGPU_GEM_VA2` in favour of `VM_BIND`/`drm_gpuvm`.

Open defects in the carried stack:

- `9301`/`0908`: a stale pre-update `fence` overwrites
  `bo_va->last_pt_update` and omits `last_tlb_inv`.
  `dma_fence_unwrap_merge()` misses the real per-BO fences and
  `fpriv->vm.last_tlb_inv` (`amdgpu_gem.c:1406–1441`).
- `0908`: `delay` is never set to `true`, so `AMDGPU_VM_DELAY_UPDATE` batches
  fail `-EINVAL` or execute immediately (`amdgpu_gem.c:1243,1293–1308,1390`).
- `9300`: `unmap_bo_from_gpuvm()` skips `amdgpu_vm_update_ctx_commit()` when
  `!amdgpu_vm_ready(vm)`, rolling back the unmap
  (`amdgpu_amdkfd_gpuvm.c:1298–1314`).
- `0901`: a stale `vm->delayed_freed` overwrites active PTEs;
  `amdgpu_vm_delayed_free()` is not drained in the UserQ restore and KFD
  paths.
- `0903`: `clear_freed()` wipes the full cleared span, including surviving
  gaps; `cur_end` rewinds on nested ranges.
- `0908`: `amdgpu_vm_bo_find()` runs before `drm_exec_lock_obj()`; `CLEAR`
  and `REPLACE` update unlocked BOs; `drm_exec_retry_on_contention()` runs
  before `drm_gem_object_put(gobj)`; `mappings[i].va` is masked in place
  inside the retry loop.
- `0901`: `amdgpu_cs_vm_handling()` leaks `update_ctx.sync`;
  `amdgpu_vm_handle_moved()` drops an error; delayed `GEM_VA` silently drops
  input fences; shared `ctx->sync` accumulates cross-BO fences.
- `0902`: a dead duplicate `interval_tree_iter_first()` check follows the
  allocation.

Operational warning: do not target `AMDGPU_GEM_VA2`. If an
`AMDGPU_VM_DELAY_UPDATE`, partial `AMDGPU_VA_OP_CLEAR` or KFD stopped-VM
unmap fault appears on `sleepy-next`, boot the default `sleepy-rc`
(`7.3.0-32`) and wait for upstream `VM_BIND` v3. König's `tlb_seq` v3 overlaps
these fence paths and must not be stacked on PRT.

### Series state

`audit_series.py`: **185 listed / 162 applied** on `next-20261204`; the 23
documented skips are the nineteen pre-existing ones plus `1081`, `1095`,
`1096` and `2079` (newly absorbed). The build's `prepare()` uses `-F2` and
skips **24**, so it applies **161** (`2318` is the extra skip; it applies to
GNU `patch` without fuzz). The rc is **400/400** on `v7.3`.

## Bump 2026-12-02 — `next-20261202`; CAST `2102` rebased

`next-20261202` (tag object `368dbf53b0d2`, peeled commit `799dd9365531`) is
the new preview base. `_srctag` moves and `pkgrel` resets to 1 (release
`2026.12.02-1`). The snapshot `Makefile` still names `7.4.0-rc5`.

- **`2102` (lru_cast v0.3.0) regenerated:** the base changed
  `lru_gen_add_folio()` from a boolean to a five-argument
  `(lruvec, folio, min_seq, max_seq, tail)` API and wrapped the tail call in
  `#ifdef CONFIG_LRU_GEN`. Only the `include/linux/mm_inline.h` host section was
  regenerated with `diff -u` from the pristine tag; the
  `lru_cast_add_folio()` hooks in `lruvec_add_folio()` and
  `lruvec_add_folio_tail()` are preserved, with `lru` initialized after the
  hooks. `mm/lru_cast/` is unchanged. A fresh-tree apply and the cumulative
  series audit both pass; no patch was dropped.
- The 19 documented skips are unchanged; `prepare()` still applies 162 of 182
  (`2318` is the `-F2`-only extra skip).

## Bump 2026-12-04 — `next-20261204`; pstate `1244`/`1245`; `9215`/`9218` rebased

`next-20261204` (tag object `43e43ba26bd6`, peeled commit `29beb21c21ad`) is
the new preview base. `_srctag` moves and `pkgrel` resets to 1 (release
`2026.12.04-1`). The snapshot `Makefile` still names `7.4.0-rc5`.

### Newly absorbed by this snapshot (still listed, skipped by prepare())

| Patch | What absorbed it |
|---|---|
| `1081` | `drm/amdgpu: allow dispatch tunneling on GFX12` is in the base |
| `1095` | userptr bo_va unlink under `notifier_lock` is in the base |
| `1096` | reject userptr BOs at address zero is in the base |
| `2079` | r8169 RxOverflow clear is in the base (commit `9d71a9bfd9cb`) |

All four applied on `next-20261202` and now report `Skipping patch`. The
series lists **185** entries; `audit_series.py` reports **162 applied / 23
skipped**, and `prepare()` applies 161 of 185 (`2318` again applies without
fuzz but is skipped by the `-F2` dry-run).

### Rebased for this base

- **`9215`** — rebased over the base's `dev_dbg()` and
  `if (!amdgpu_gpu_recovery)` additions, and the missing upstream hunk
  (`suspended ? mes_userq_cancel(uq) : mes_userq_reset(uq)`) was restored.
  That makes `suspended` live again instead of an unused set variable.
- **`9218`** — adapted to the base's `amdgpu_vm_pt_clear()` API
  (`value` out-parameter, five-argument `update()`), preserving the
  commit-even-on-error semantics.

### Updated to the latest postings

| Patch | Revision |
|---|---|
| `1190` | v2 `<20261118-frl-polling-wq-teardown-v2-1-957e61c0b698@protonmail.com>` — the work function stays static; `INIT_DELAYED_WORK` moves to `amdgpu_dm_init()` |
| `1193` | v2 `-2-` — adds the `hdmi_frl_status_polling_wq` NULL guard |
| `1317` | v5 `<20261111044910.333192-1-arunpravin.paneerselvam@amd.com>`; it now skips because the base already carries the v5 two-pass guard |
| `2806` | v2 `<20261104-swap-fixes-v2-1-204be064be5b@tencent.com>` — adds the missing `zswap_invalidate()`; adapted to the CAST block (`lru_cast_evict_cpu()`) |

`1198`'s driver hunk is already the v2 content; the rc carries the v2 driver
hunk without the KUnit test file, whose host file differs on `v7.3`.

### New adaptation

- **`9310`** — own patch: `amdgpu_trap.c` (new in this base) still calls
  `amdgpu_vm_bo_map/update/unmap()` with the device pointer, but the PRT
  explicit-sync series changed them to take `struct amdgpu_vm_update_ctx`.
  The patch wraps the trap TBA/TMA map and unmap in a context and follows the
  `amdgpu_gem_va_update_vm()` order (commit the mapping, update the BO's PTEs,
  clear freed mappings after an unmap, update PDEs).

### Newly adopted

- **`1244`/`1245`** — two amd-pstate fixes from linux-pm 2026-12-03; see the
  rc ledger rows. Added to both packages after `1243`.

### Sweep findings (2026-12-04)

- **Work items `#6243`/`#6232`** (RDNA4 HDMI VRR lost on native HDMI with a
  v1/v2 AMD VSDB) are already covered: `1163`/`1164` keep
  `freesync_capable` when `display_info.hdmi.vrr_cap.supported` is set, the
  same guard CachyOS/linux PR #23 adds. No action.
- **Work item `#5949`** (SMU 14.0.3 `EnableAudioStutterWA`) has a new
  attachment from Kenneth Feng (AMD), but the GitLab upload is login-gated
  (404 anonymous / 302 sign-in), so it is not adoptable without provenance.
- **`#5294`** (RDNA4 GFXOFF ring hangs), **`#6213`** (1–3 s black screens) and
  **`#6239`** (VRAM-full `-ENOMEM`) are watched; no patch posted.
- **Salkim** — the new SVM eviction fixes on `salkim-7.3`/`salkim-7.4`
  (2026-11-23, six commits) were not adopted: they assume salkim's VM-update
  design, which the PRT hybrid deliberately rejects. No newer revisions of the
  carried `92xx` patch bodies.
- **CAST / NAP** — no new release (CAST v0.3.0, NAP v0.6.6 remain newest).
- **Reverts** — no upstream revert targets a carried patch.
- **Phoronix** — nothing new applies to this hardware; the SR-IOV host-driver
  series and the Zen 6 VMScape item are out of scope.

## Adopted 2026-12-09 — devcoredump/reset fixes `1356`–`1358`

Matt Turner's three-patch devcoredump and reset series, Acked-by Pierre-Eric
Pelloux-Prayer (AMD). It applies cleanly to the `next-20261208` series tree;
the first patch does not apply to `v7.3`, so the series is preview-only.

| Patch | Subject | Source |
|---|---|---|
| `1356` | drm/amdgpu: fix IB content read in the devcoredump | `<20261202-amdgpu-devcoredump-fixes-v1-1-59f622a29769@gmail.com>` |
| `1357` | drm/amdgpu: clear stale JPEG and VCN1 IP dump pointers | `-2-` of the same series |
| `1358` | drm/amdgpu: don't unmap legacy queues through MES during reset | `-3-` of the same series |

`1356` reads IB content through `amdgpu_device_vram_access()` and kmaps only
the IB's own pages; it fixes the PRT/null-BO and non-zero-offset cases in
`amdgpu_devcoredump_print_ibs()`. `1358` skips the legacy-queue MES unmap
during a GPU reset, which the KIQ path already does, removing about 2.1 s per
queue from a hung-MES recovery.

## Added 2026-12-09 — UserQ fence waits on eviction and teardown `9311`

Own fix, preview only. `amdgpu_userq_wait_for_signal()` waits for every mapped
queue's `last_fence` in the eviction suspend worker, and
`amdgpu_userq_wait_for_last_fence()` waits again on queue destroy. Both use
`dma_fence_wait()` with no timeout, but userspace advances the fence through
`amdgpu_userq_fence_driver_process()`. When the submitting task exits or is
killed first, nobody signals it: the suspend worker blocks holding
`userq_mutex`, so `amdgpu_evf_mgr_shutdown()` and
`amdgpu_evf_mgr_flush_suspend()` never return and the DRM file release hangs
before any destroy worker is queued. The destroy path has the same unbounded
wait. This is the 2026-12-09 `libdiscord` / `steam.exe` wedge: six D-state
processes, no device reset, all hardware rings idle. The orphaned drm_sched
job behind a killed entity is the upstream root; this patch only bounds
teardown.

`9311` waits the engine's normal hang timeout
(`amdgpu_userq_hang_timeout()`), then forces completion through the existing
`amdgpu_userq_fence_driver_force_completion()` helper — the same recovery the
hang-detect worker uses — and waits briefly for the signal. A failed MES unmap
still schedules `reset_work`. Preview only: only the preview enables UserQ.
`9066` is adapted in the preview to queue its destroy worker on
`system_dfl_wq`, which removes the kernel's deprecated-workqueue warning.
Provenance: own patch, Sleepy, `Assisted-by: Claude`; applies with
`git apply --check` and `patch -p1 --forward -F2 --dry-run` on the
`next-20261208` series tree.

## Adapted 2026-12-09 — trap error path `9312`

`next-20261208` added an `amdgpu_trap_alloc()` error path that walks
`vm->freed`. The PRT series (`0901`) renames that list to `vm->delayed_freed`
in `struct amdgpu_vm`; the new base hunk was not in the patch's context, so the
1208 tree does not compile. `9312` is a one-line preview-only fixup that points
the error path at the PRT list. Own patch, Sleepy, `Assisted-by: Claude`.

## Added 2026-12-09 — UserQ restore vs killed VM entities `9320`, `9321`

Own fixes, preview only, follow-up to `9311`. The 2026-12-09 boot of
`2026.12.08-1` reproduced the wedge with a different signature: `steam.exe`
and `Paladins.exe` stuck in `amdgpu_vm_fini()` on `vm->last_seq_flush`, two
`kworker/*+events` in `amdgpu_tlb_fence_flush()`, and two `kworker/u65:*+ttm`
in `ttm_bo_delayed_delete()`. Live-kernel inspection showed each
`vm->delayed` scheduler entity with `stopped=1`, and the wait fences were
drm_sched update jobs (`ctx 0x1741/0x2a856`, `seq 0x9/0x24c4/0x24c5`) whose
SIGNALED bit was clear. `amdgpu_drm_release()` runs after the VFS `.flush`
callback; `amdgpu_flush()` calls `amdgpu_vm_wait_idle()`, which calls
`drm_sched_entity_flush()` and, for a SIGKILLed file, kills both VM entities.
The userq resume work can still run (it is cancelled later in release) and
submits `amdgpu_vm_update_pdes()` / `amdgpu_vm_bo_update()` page-table
updates into the stopped entity queues. Those jobs are never scheduled, so
their fences never signal: `amdgpu_vm_fini()` waits on `last_seq_flush`
before it destroys the entities that would drain them, the TLB worker waits
on the same fence, and TTM waits on the BOOKKEEP TLB fence attached to the VM
root BO.

`9320` skips the userq restore when the VM update entities are stopped, so a
dying file submits no new page-table updates. `9321` fixes the interface at
the scheduler layer: `drm_sched_entity_push_job()` checks `entity->stopped`
under the same `entity->lock` that `drm_sched_entity_kill()` uses and
completes the job through the existing kill-jobs work item instead of
stranding it in the queue; this also covers the check-then-push race and any
other late submitter. Provenance: own patches, Sleepy, `Assisted-by: Claude`;
`audit_series.py --pkg sleepy-next` applies both in order on the
`next-20261208` series, with the 24 pre-existing documented skips unchanged.

## Bump 2026-12-08 — `next-20261208`; CAST/2059 rebased; UserQ `9311`/`9312`

`next-20261208` (tag object `acdfbd9e79e3`, peeled commit `9506959bd8b3`) is
the new preview base; `_srctag` moves, `pkgrel` resets to 1, and the release is
**2026.12.08-1** (the snapshot `Makefile` names `7.4.0-rc6`). It was built
because `next-20261209` was still unpublished when a bootable kernel was
needed.

### Series changes

- **`1198`/`9237` absorbed** by the base and removed from the preview series
  (files moved to `retained/`); sleepy-rc keeps both.
- **`2102` (CAST v0.3.0) rebased** for the 1208 API: include order with
  `page_idle.h`, `mm/filemap.c` already includes `mm_inline.h`, and
  `mm/shmem.c` uses `swap_entry_synchronous()`. The `page_idle.h` context line
  also required bumping the first hunk's counts (`-9,7 +9,8`); without that,
  GNU patch silently dropped the `lru_gen_caps` guard hunk and the build
  failed on a duplicate static key.
- **`2059` rebased** from `io_req_add_to_cache()` to `io_free_batch_req()`.
- **`0010` skips**: the 1208 base reworked the gfx12.1 trap handler
  (`b2266b5ca3bf`); the patch targets GC 12.1 and its gfx12 hunk is inert.
- **`1356`–`1358` adopted** (devcoredump/reset, preview only).
- **`9311` own fix**: bound the UserQ eviction and destroy fence waits.
- **`9312` own fixup**: adapt the new trap error path to PRT's
  `vm->delayed_freed`.
- **`9066` adapted** to queue the destroy worker on `system_dfl_wq`; the
  kernel's deprecated-workqueue warning is gone.
- **Built-in CMDLINE**: `amd_pstate=active` pinned before `epp_boost=1`.

### Series state

**190 listed.** The corrected dry-run-first audit and the build report the 24
documented skips (`0010`, `1081`, `1095`, `1096`, `1141`, `1192`, `1194`,
`1237`, `1317`, `1320`, `1354`, `1355`, `2044`, `2068`, `2069`, `2079`,
`2309`, `2313`, `2314`, `2315`, `2317`, `2318`, `2426`, `2427`). The package
first built and installed as `2026.12.08-1-sleepy-next` with 188 entries; the
first boot still wedged after `9311`, so `9320`/`9321` were added and the
same-version package was rebuilt and installed (**190 listed**).
`.BTF`/`.BTF_ids` are present in the installed vmlinux.

## Bump 2026-12-09 — `next-20261209`; seven amd-pstate fixes absorbed

`next-20261209` (tag object `0e01c5826b37`, peeled commit `15908e5a3143`) is
the new preview base; `_srctag` moves, `pkgrel` resets to 1, and the release is
**2026.12.09-1** (the snapshot `Makefile` still names `7.4.0-rc6`). 2361
commits entered the snapshot relative to 1208, almost all merge commits.

### Series state

**190 listed / 159 applied.** The 31 dry-run failures are all documented
skips: the 24 the 1208 base already had, plus seven newly absorbed by the
base. No patch was dropped or regenerated.

### Newly absorbed — `1234`, `1235`, `1239`–`1243` (amd-pstate)

The 1209 snapshot merges the amd-pstate queue; the exact subjects are in
`next-20261208..next-20261209` under `drivers/cpufreq/amd-pstate.c`:
`e1737a75a580` (keep minimum requests within policy limits), `d2047ad9b525`
(clamp desired perf on resume), `23773e67dc3a` (NULL deref in
`amd_prefcore_param`), `75671705cd2b` (EPP extraction in `shmem_get_epp`),
`93126e87a44a` (unit mismatch in `amd_pstate_init_freq`), `8d9adede822e`
(exact mode string match) and `3d136ec37493` (snapshot policy limits in
`update_min_max`). All seven now report `Skipping patch` and stay listed, per
the shared-series invariant; the rc keeps carrying them for 7.3. The base
also picks up `320d3b0a3b95` (preserve names for aliased EPP values), which
the series does not carry.

### Other audit movement

- `1320` (cached hw vblank count) is now in the 1209 base:
  `amdgpu_get_vblank_counter_kms()` returns
  `drm_crtc_vblank_crtc(crtc)->last` when the reset semaphore is held. The
  carry matches neither direction and joins the skip set.
- `2313`/`2314`/`2318` (kbuild/objtool build-speedup v3) moved from
  `Skipping` to hard context failures because the 1209 base merged newer
  kbuild-for-next and objtool/core revisions (`mismatch_cache`,
  `write_mod_S_file`, `INSN_CHUNK_MAX` are all present). They remain inert
  and documented as superseded; `2309`/`2315`/`2317` still skip cleanly.
- `0010` continues to fail its gfx12 hunks; it targets GC 12.1 and remains a
  documented no-op on this hardware.

### Sweep delta — after the morning 2026-12-09 sweep

- **Trees:** no new on-target commits. `linux-next` moved to
  `next-20261209` (the amd-pstate queue above is its only hardware-relevant
  content). `akpm-mm` `mm-everything` advanced to `19fa4df9d8ae` (12-09
  17:42); the MM delta is zswap memcg-writeback renaming, MGLRU noise and
  hugetlb/sparse-vmemmap work — nothing adoptable on this base. `drm-next`
  `500905638f35`, `agd5f-linux` `64181d5f84b5`, `drm-misc` `d2764084563d`,
  `linux-pm` `292ac9b693fa` and `tip` `55db4eee52f2` are unchanged.
- **Work items:** 11 updated since 12-08; no adoptable patch. `#5294`
  (RDNA4 OCuLink) added that vkd3d-proton wedges too — still no fix.
  `#6107` got an agd5f gfx11 pipe1 backport (gfx1151; login-gated);
  `#5949` maintainers now lean on `EnableAudioStutterWA` as the fix
  (attachment still login-gated); `#5975` confirms the 7.3.8 TLB fence fix
  we carry as rc `1332`.
- **Lore:** the day's new postings are the *DC Patches December 7, 2026*
  52-patch batch (Ivan Lipski, amd-gfx; Sashiko bot reviewed it) and new
  mm/swap series. No subject in the 52-batch overlaps a carried patch; the
  batch targets the 7.5 display tree and is not adoptable here. Watch.
- **CachyOS/salkim/CAST/NAP:** no new commits since the morning sweep
  (`cachyos-kernel-patches` `60397cf2`, `7.3/fixes` `25b5fab390b7`,
  salkim `d2849fce9d`/`9e0fa315`/`866773d`, lru_cast `c2aed94`, NAP
  `5092cfd`). `cachymod` moved to `7.4.0-rc6-4`, updating CachyOS's BORE
  7.0.1 patches — off-target; BORE is disabled here.
- **Phoronix:** 7.5 GFX13/DCN6 enablement and the APU-sysfs attribute, plus
  the Dec 5 last AMD 7.5 feature pull. Nothing target-specific.


## Sweep 2026-12-14 — preview deltas

Full sweep findings are in `sleepy-rc/PATCH_SOURCES.md` under *Sweep
2026-12-14*. Preview-specific changes:

- **`1246` EnableAudioStutterWA** (preview copy): same target-hardware hunks
  as rc; the `smu_types.h` hunk keeps the 7.4 context (`SetNpmLimit` /
  `PrepareNodeForUnload` present), unlike the rc's v7.3-context hunk. Applies
  cleanly to the preview series.
- **`1356`/`1358` v3** (both updated): Matt Turner's 2026-12-14 v3 series,
  `<20261214-amdgpu-devcoredump-fixes-v3-1-27bdb51dc5af@gmail.com>` and
  `-2-`. `1356` v3 reads VRAM through the BO's own device, kmaps only GTT or
  system-memory BOs with allocated pages, skips GDS/GWS/OA/doorbell/MMIO
  placements, and drops the `memcpy_fromio()` path after Sashiko review;
  `1358` v3 points `Fixes:` at `f7fb9d677faf` and keeps the direct MES unmap
  in `gfx_v11_0_cp_resume()` (`amdgpu_user_queue=2`). `1357` (v1 2/3) was
  dropped by the author in v2 saying Alex Deucher applied it, but a fresh
  check of the `next-20261211` base and `origin/amd-staging-drm-next` shows
  `amdgpu_jpeg_reg_dump_fini()`/`vcn_v1_0_sw_fini()` still lack the NULL
  stores; it applies cleanly and is retained (user approved drops, but there
  is nothing to drop it for yet). v3 is Acked-by Pierre-Eric Pelloux-Prayer.
- **`2052`–`2055` CAKE v18** (preview only): Jamal Hadi Salim's 2026-12-13
  v18 series, cover `<5235ffc3...>` / `a13d023c...`. `2052` and `2053` are
  content-identical to v15. `2054` is reworked around `QDISC_MAX_BACKLOG`,
  `qdisc_ancestors_backlog_room()` and per-qdisc `reconcile_backlog()` (adds
  guards across 31 qdisc files); `2055`'s subject changes to "resolve the
  flow only after the split is admitted" (file renamed) and now refuses
  ancestor-overflowing splits with side-effect-free hash key extraction.
  Sequential apply passes on the `next-20261211` base; `2055` depends on `2054`.
- **`1400` VRR flip completion tracking** (both): salkim `bfcb28527e`, same
  file in both packages; see rc ledger.
- **`2813` zswap_pools xarray lock IRQ-safe** (preview only): Masaharu
  Noguchi `<nogunix@gmail.com>`, `[PATCH v3] mm/zswap: make zswap_pools
  xarray lock IRQ-safe`, `<20261213-zswap-pools-xa-irq-v3-1-ae34b0074e4f@gmail.com>`,
  2026-12-13. Converts `zswap_pools` from `XA_FLAGS_LOCK_BH` /
  `xa_alloc_bh()` / `xa_erase_bh()` to `XA_FLAGS_LOCK_IRQ` /
  `xa_alloc_irq()` / `xa_lock_irqsave()` + `__xa_erase()`, because
  `__zswap_pool_empty()` can run from `percpu_ref_put()` with hard IRQs
  disabled via `zswap_invalidate()` under `swap_cluster_info::lock`
  (syzbot `8c0d16449ca24f4c9d82`; Fixes `2732acda82c9`). The 7.4 preview
  base converts zswap pools to an xarray; the 7.3 rc base still uses the
  list-based pool code, so this is preview-only. Applies cleanly to the
  preview series.
- **`2200` NAP v0.7.1** (both; preview file ported): see rc ledger. Preview
  file named `2200-6.12.74-nap-v0.7.1.patch`, with the v7.4-rc3
  `dev->latency_req` port.
- **LUT `1401` and io_uring `2080`–`2083`** are rc-only: the preview base
  already contains the upstream commits (`4ad0aaf8f75e`,
  `bdaa32b0ed9d`, `9ba31d002f5f`, `493c20769696`, `b24e8943f901`).


- **`1359` ring backup pointer:** same file in both packages; see rc
  ledger. `2084` NVMe physical block size is rc-only (preview base has
  `23d20e47c809`).

## Bump 2026-12-14 — `next-20261211`; preview series rebased; Clang 23.1.7

`next-20261211` (tag object `aa03f4a2a38462d1f5efdf1b47f7b68b70388459`,
peeled commit `b9e6e52465c9671bf006314041a9f8fd5277f9b1`) is the latest
published linux-next snapshot as of 2026-12-14 (`next-20261214` was not yet
published); `_srctag` moves from `next-20261209`, `pkgrel` resets to 1, and the
release is **2026.12.11-1** (the snapshot `Makefile` still names `7.4.0-rc6`).
The build switches to the current kernel.org ClangBuiltLinux toolchain
**23.1.7** (`llvm-23.1.7-x86_64.tar.xz`; was 23.1.5).

### Series state

**200 listed / 168 applied.** The 32 dry-run failures are all documented skips
and are baselined in `known-issues.json`: the 31 prior entries plus `1316`,
newly absorbed by upstream `4f29c96e9f07` (`drm/amdkfd: Check ownership of
device pages for DMA mapping`, present in the 1210/1211 snapshot). No patch was
dropped from `source=()`; skipped patches stay listed as inert no-ops.

### Rebased / ported

- **`0901`, `9214`:** mechanically regenerated against the 1211 context (same
  changed-line sets; 9214 preserves the selftest new-file mode).
- **`2102` (lru_cast v0.3.0):** re-ported to the 1211 context preserving all 58
  new-file modes. The first fuzzy rebase placed the `mm/migrate.c` hook inside
  `migrate_huge_page_move_mapping()` (build error: undeclared `newfolio`); it
  was moved back into `folio_migrate_flags()` after `int cpupid;`, and the
  resulting tree matches the original patch applied at `-F2` plus that
  corrected hunk.
- **`9216`, `9218`, `9219`:** manually ported to the 7.4 VM update API changes
  in this base (`0b6048d` commit returns void, `1dbcc74` `k_job_id` in params,
  `512bf5c` `tlb_seq` `dma_fence_chain` v4). `9216` splits
  `amdgpu_vm_sdma_submit()` from the void `amdgpu_vm_sdma_commit()` and uses
  `amdgpu_vm_sdma_alloc_job()` without a job-id arg; `9218` makes commit
  unconditional on the error paths and propagates `amdgpu_vm_pte_update_flags()`
  failures; `9219` factors `amdgpu_vm_update_batch`/begin/pages/end around the
  new void commit and chain type. Cumulative apply passes through both `9218`
  and `9219` (fresh `next-20261211` worktree check: only the 32 documented
  failures remain).

### Preview-only patch updates in this sweep

- `1246` EnableAudioStutterWA (7.4 `smu_types.h` context), `1356`/`1358` v3,
  `1359`, `1360`–`1365` KFD ioctl validation/exit-race patches (`1365` is the
  original 7.4 posting; the rc copy is ported to v7.3), `1400` VRR flip tracking, `2052`–`2055` CAKE v18 (`2055` renamed),
  `2813` zswap_pools xarray IRQ-safe v3, `2200` NAP v0.7.1 (ported to
  `dev->latency_req`). `1401`, `2080`–`2084` and `1402` are rc-only because
  this base already carries their upstream commits.

### Verification

`.BTF`/`.BTF_ids` verified in the installed `2026.12.11-1-sleepy-next`
vmlinux; built with ClangBuiltLinux clang/LLD 23.1.7. `next-20261214` remains
unpublished at release time; the next bump should recheck its delta.

### Late lore pass — KFD `1360`–`1365`, devcoredump v3

The post-morning amd-gfx pass (2026-12-14 14:00–17:00 UTC) found Matt
Turner's v3 devcoredump/reset series (adopted for `1356`/`1358`), Praneeth
Vallem's v4 KFD ioctl argument-check series (adopted as `1360`–`1364`), and
Chris Mason's reviewed `kfd_create_process()` exit-race fix (adopted as
`1365`; preview uses the original 7.4 posting, rc the v7.3 port). New
postings rejected/deferred in the same pass: HPD-pulse debounce series
(Sashiko High/Medium issues; monitor-specific quirk), KFD eviction-fence v2
(Sashiko 11 findings, four Critical), KFD doorbell-control-bit restore
(GFX9/10/11 only), UCLK S3/min-UCLK (Navi 21/DCN 3), UserQ status-query UAPI
(new feature, watch), NVE v6 (future hardware), and SDMA v2 (1094 already
carries patch 5; patch 1 is no-op hardening). Both packages' cumulative apply
is re-run after these additions; expected failures remain the 32 documented
skips.

## Bump 2026-12-18 — `next-20261217`, 211 listed / 175 applied

`next-20261217` (tag object `1f6b8c751c49f6cf78ad0c60a6b3ac39692afbc0`,
peeled commit `4ec6bc80cce1534fe02ad10f031a47952b7affa7`) is the latest
published linux-next snapshot as of 2026-12-18 (`next-20261218` had not been
tagged when the bump was cut; the next sweep should recheck its delta).
`_srctag` moves from `next-20261211`, `pkgrel` resets to 1, and the release is
**2026.12.17-1** (the snapshot `Makefile` names `7.4.0-rc7`). The build stays on
the kernel.org ClangBuiltLinux toolchain **23.1.7**.

### Series state

**211 listed / 175 applied.** The 36 dry-run failures are all documented skips
and are baselined in `known-issues.json`: the prior 32-entry set plus `1175`,
`1357`, `1359` and `2507`, newly absorbed or superseded in the 1217 base. No
patch was dropped from `source=()`; skipped patches stay listed as inert
no-ops. Cumulative apply (`audit_series.py`) confirms the 175 applied and 36
skips.

Newly absorbed/superseded in `next-20261217`:

- `1175` superseded by base `5e8c4ec10d77` ("debugfs: terminate the write buffer") + `0e387d83953b` ("test the bound before dereferencing in the debugfs parser").
- `1357` absorbed by base `80d2118414f0` ("clear stale JPEG and VCN1 IP dump pointers"); this supersedes the 2026-12-14 note that it stayed carried at v1.
- `1359` absorbed by base `ae2f68e630bd`/`1fe77ae4352d` ("clear ring backup pointer on init failure"); kept in rc at v2 because `v7.3` lacks those base commits.
- `2507` superseded by the 1217 IOMMU fixes `18886e37a23d`, `7f24f90d33af`, `2cf4be57b301`.

### New preview-only carries (11)

- `1366` drm/amdgpu: read devcoredump IBs according to their placement — Matt Turner — `<20261216-amdgpu-devcoredump-fixes-v7-2-e74b556769ce@gmail.com>` (v7 2/8)
- `1367` drm/amdgpu: fix reading devcoredump IBs from VRAM — Matt Turner — `<20261216-amdgpu-devcoredump-fixes-v7-3-e74b556769ce@gmail.com>` (v7 3/8)
- `1368` drm/amdkfd: rebuild CWSR TBA/TMA in VRAM after system resume — James Zhu — `<20261217223506.462594-2-James.Zhu@amd.com>` (v7 1/3)
- `1369` drm/amdkfd: allocate the CWSR buffer in contiguous CPU visible VRAM — James Zhu — `<20261217223506.462594-3-James.Zhu@amd.com>` (v7 2/3; adapted, dropping an unrelated comment-removal hunk)
- `1370` Revert "drm/amdkfd: move TBA/TMA back to system memory" — James Zhu — `<20261217223506.462594-4-James.Zhu@amd.com>` (v7 3/3; adapted to `>= IP_VERSION(9, 4, 2)`)
- `1403` drm/amd/display: Check the FRL link again while a Samsung TV wakes up — Andrzej Piątysek — `<20261217193842.1626986-3-andrzej.piatyszek@gmail.com>` (v2 2/2, full posting including KUnit tests; the rc carries the production hunks only)
- `1409` drm/amd/display: Test connector init with FRL status polling pending — Eren Özen — `<20261216-frl-polling-wq-teardown-v3-3-b874cd1bc668@protonmail.com>` (v3 3/3 KUnit test for `1190`/`1191`/`1193`; preview-only because the v7.3 KUnit test file differs)
- `2085` net/sched: sch_cake: initialize cobalt rec_inv_sqrt in cobalt_vars_init — Beyonme Devnak — `<20261217202748.8783-1-devnakx@gmail.com>`
- `2086` net/sched: sch_cake: count the arriving packet in the autorate window — Julius Bairaktaris — `<20261218085957.1308631-1-julius@bairaktaris.de>` (v2 1/2)
- `2087` net/sched: sch_cake: charge an SCTP GSO packet by its own segments — Julius Bairaktaris — `<20261218085957.1308631-2-julius@bairaktaris.de>` (v2 2/2; adapted for `2045`'s `if (segs <= 1) goto err;`)
- `2433` sched_ext: Keep the PM bypass balanced across root replacement — Andrea Righi — `<20261216232109.2625703-1-arighi@nvidia.com>` (v2, `for-7.4-fixes`; the PM-bypass/root-replacement infrastructure exists only in 7.4, absent from v7.3)

### Preview-only updates

- **`0104`** regenerated against `next-20261217` (from CachyOS `7.4/base`
  `4767a40a6f1d`) for the 1217 `mm.h` `atomic_long` context; the empty
  `membarrier` stub stays `static inline`.
- **`2102` (lru_cast v0.3.0)** adapted to the 1217 zswap helper rename:
  `kcompressd_store()` now calls `folio_memcg_zswap_writeback_enabled(folio)`
  (the 1217 inline wrapper holds `guard(rcu)()`) instead of the removed
  `mem_cgroup_zswap_writeback_enabled(folio_memcg(folio))`; the edited patch
  applies cleanly to clean `next-20261217`.
- **`1356` and `1358`** -> Matt Turner's devcoredump v7 1/8 and 8/8 (replacing
  v3, which agd5f reverted in `5bef27ddf08d` / `53835266b256` "in favor of a
  newer version"). v7 4/8–7/8 are deferred: Sashiko reports Medium TOCTOU/Low
  on 4, two Medium on 5, two High UAF/race on 6, and Low on 7.
- **`2052`–`2055`** -> CAKE v19 (`QDISC-BA27.v19.r0.20261217123841-1..4@mojatatu.com`,
  Jamal Hadi Salim, 2026-12-17): return classifier result, split-GSO list
  iterator, cap accounted backlog, resolve flow after split admitted.
- **`1190`/`1193`** -> FRL polling v3 1/3 and 2/3 (`20261216-frl-polling-wq-teardown-v3-*`, Eren Özen); **`1195`** -> v2 1/2; **`1359`** -> v2. All four are shared with the rc; the preview carries the postings as posted (rc carries its v7.3/7.3-compatible ports where noted in the rc ledger).
- **`1368`–`1370`** are preview-only: `1370` reverts `1354` ("move TBA/TMA back to system memory"); rc keeps `1354` as its own fix until removal is explicitly approved.
- **`2433`** preview-only: depends on 7.4 PM-bypass code absent from v7.3.
- Verified skips: the 36 documented cumulative-apply entries in
  `.claude/skills/kernel-verify/known-issues.json` (32 prior + `1175`, `1357`,
  `1359`, `2507`).

### Verification

See root `CHANGELOG.md` for build and `.BTF` verification results after the
clean `makepkg` run.

## Audit 2026-12-18 — MUSE Wonder 1.0 hybrid PRT/salkim review

MUSE Wonder 1.0 (via the `muse` CLI) reviewed the hybrid PRT + salkim preview
stack against all fetched salkim branches (`kernel-salkim` `origin/salkim-7.3`
`f63a8f8a23`; `kernel-salkim-74` `origin/salkim-7.4` `52a81e7d0a89`,
`origin/salkim-7.3` `bfcb28527eff`; `linux-salkim` `9b43f5d`) and the local
upstream trees. Verdict: **keep the hybrid unchanged**. Full report:
`_ember-audit/muse-wonder-2026-12-18/report.md` (untracked scratch).

- The 2026-12-16 salkim force-rebase kept the same subjects and design with
  new hashes (for example `9242` `6d5962449a37` -> `5855b6626ef8`; `9243`
  `5d8aaf0b3f21` -> `3e55f2aff3bf`; `9241`
  `d305fb5f579f`/`e45eee6487c8` -> `7d91b2d84568`). No new hybrid-relevant
  kernel fix appeared after 2026-11-14: the delta is the omitted VA-batch /
  `amdgpu_salkim.c` private-gateway stack, selftests, and inert Replay/PSR or
  KFD-SVM work.
- `e01b9cbf8ef3` ("Count VM updates that complete out of order") depends on
  `vm->completed_bind_seq`, which only the omitted salkim batch completion
  increments; rejected for the PRT hybrid. `52a81e7d0a89` (HDMI automation
  debugfs buffer termination) is already covered in the base by
  `5e8c4ec10d77`/`0e387d83953b` (the `1175` absorption); reject.
- Replay/PSR (`00e65cd69ffd`, `b35ee8239e7a`) and the 7.3-only KFD SVM
  series are deferred; the VA-batch/private-gateway/explicit-unmap/priority
  stack and the userptr-restore pair remain rejected/deferred on their design
  base. No December salkim commit addresses any of the eight documented PRT
  hold defects; PRT stays v2, preview-only, HOLD, with `VM_BIND` as the
  upstream direction.
- All local fixups `9300`, `9301`, `9310`, `9311`, `9312`, `9320`, `9321` and
  ported carries `9228`, `9240`-`9243` stay; none is superseded. `9218`/`9219`
  stay at the carried PRT-adapted versions; `9238` remains approval-gated with
  no new reason to drop.
- Watch-only candidate: Prike Liang `e0db043adbae` (7.3 counterpart
  `c469b08315`), "drm/amdgpu/userq: wait for cross-device fences in the
  kernel", posted 2026-12-15, `Reviewed-by: Christian König`, saved at
  `_ember-audit/muse-wonder-2026-12-18/candidates/9244-candidate-userq-cross-device-fence-wait.patch`.
  It is inert on this single-GPU desktop; adopt only if upstream merges it or
  a second GPU is installed. Next free slot if adopted is `9244`.

## Bump 2026-12-23 — `next-20261221`, 220 listed / 184 applied

`next-20261221` (tag object `da58f0caf497f17db1ef075a89cf22f6f66499dd`,
peeled commit `742bc5bf1c12d4ca86de3d45fc3347781332dd54`; snapshot `Makefile`
`7.4.0`; tag dated 2026-12-21 and `next-20261222`/`next-20261223` snapshots
were not published at sweep time). `_srctag` moves from `next-20261217`,
`pkgrel` resets to 1, release **2026.12.21-1**; toolchain unchanged at
kernel.org ClangBuiltLinux 23.1.7.

### Series state

**220 listed / 184 applied.** The 36 dry-run failures are exactly the previously
baselined skips in `known-issues.json` (no new skip, no unexpected non-apply;
cumulative apply confirms 184 applied / 36 skipped). Nine new shared carries
were added to the preview series and all apply: `1247`, `1410`-`1413`,
`2097`-`2099`, `2815`. Revisions carried here: `2085` v2, `2102` lru_cast
v0.3.2 (ported to the 1221 mm layout), `2433` v3 (Tejun applied v3 to
`sched_ext/for-7.5-fixes`; regenerated against `next-20261221`). The rc-only
stable 7.3.10/7.3.11 backports (`1414`-`1421`, `1500`-`1503`, `1900`-`1903`,
`2816`, `2817`, `2900`) are already in the 1221 base (7.4.0) and are not
listed in the preview series.

### Preview-specific notes

- `2102` **lru_cast v0.3.2** ports the upstream `7.4-rc7` patch to the 7.4.0 /
  linux-next mm layout (adapted context in `mm_inline.h`, `swap_ops.h`,
  `filemap.c`, `memory.c`, `migrate.c`, `page_io.c`, `shmem.c`, `vmscan.h`,
  `vmscan.c` 6-arg `trace_mm_vmscan_lru_isolate(sc, ...)` 7.4-final signature,
  and `folio_memcg_zswap_writeback_enabled(folio)` in `kcompressd_store()`;
  regenerated; see the `[sleepy]` note in the patch).
- `2433` **v3** replaces v2; applies cleanly on the 1221 base.
- `2085` **v2** replaces the 12-18 cobalt `rec_inv_sqrt` posting; carries the
  same init fix plus the `drop_next` schedule recompute.
- `1247` applies the posted 7.4 SMU patch as-is (the rc carries the v7.3 port).
- `1410`-`1413` are the work-item/display fixes as posted (rc ports `1413`'s
  dcn31 hunk for v7.3).

### Verification

See root `CHANGELOG.md` for build and `.BTF` verification results.

## Sweep 2026-12-25 — base unchanged (`next-20261221`), 7 shared carries (`2026.12.21-2`)

No new linux-next tag was published through 2026-12-25 17:20 UTC; the latest
remains **`next-20261221`** (`da58f0caf497`, peeled `742bc5bf1c12`, snapshot
`Makefile` 7.4.0). `pkgrel` moves 1 -> 2 for the new patch set. Series state:
**227 listed / 191 applied / 36 documented baseline skips** — the skip set is
the same 36 entries as `2026.12.21-1`, with no new skip or unexpected failure.

### Added (7, shared with rc; provenance in `sleepy-rc/PATCH_SOURCES.md`)

- `1425` drm/vblank: Fix vblank count jumps from early restore timestamps — upstream `56077dbc85d0` (drm-misc-fixes; Cc stable).
- `1504` drm/sched: Preserve entity->rq when no schedulers are ready — upstream `eb161a4bea1e` (drm-misc-fixes; Cc stable).
- `1505` drm/amdkfd: Add checkpoint callbacks for GFX12.0 MQDs — Perry Yuan, `<20261225084018.125027-1-perry.yuan@amd.com>` (posted 2026-12-25; Sashiko Low only).
- `1904` net/sched: sch_cake: only update tin_deficit in unlimited mode — Baiting Jiang, `<20261223181249.372508-1-jbt24@mails.tsinghua.edu.cn>`.
- `1905` io_uring: defer request file release for task completions — Ruofan Zhu, `<20261223170200.76021-1-zhuruofan.zrf@alibaba-inc.com>` v2; applied to io_uring-7.5 as `d8d90e5c1d36` (posted 7.5 diff applies verbatim here; rc carries an adapted copy).
- `1906` io_uring: don't get stuck on a 32b CQE in a 2 entry CQE_MIXED ring — Sidong Yang, `<20261225032131.1539912-1-sidong.yang@furiosa.ai>`.
- `1907` io_uring/timeout: post the CQE before starting the next link — Sidong Yang, `<20261225032131.1539912-2-sidong.yang@furiosa.ai>`.

Not listed in the preview: `2513` (x86/mm SafeRET) and `1506` (KFD procfs queue
release) because `next-20261221` already contains both changes; verified from the
base source tree and by reverse-apply/`git apply --check` behavior.

### Preview-specific notes

- `1905` uses the posted 7.5 completion-flush layout (lockless-CQ two-loop
  function) and applies cleanly to the snapshot; the rc copy is ported to
  v7.4's single-loop function with a `[sleepy]` note. Both keep the same
  SQPOLL synchronous / task-deferred semantics.
- `1504`, `1425`, `1505`, `1904`, `1906`, `1907` apply cleanly and cumulatively;
  no preview-only drops, rebases or held patches changed. The carried salkim
  stack `9200`–`9243` and `0900`–`0909` PRT series stay unchanged; the
  2026-12-24 salkim-7.3 rebase is 7.3-only and `salkim-7.4` is unchanged (see
  rc ledger).
- Preview candidate dispositions match the rc ledger: no new CAST/NAP release;
  work-item `#6361` (userq fences on EXPLICIT_SYNC BOs) remains watch-only for
  this hybrid; `#6333`/`#6346`/`#6347` have no patch.
- Verification: see root `CHANGELOG.md` under `2026.12.21-2`.


## Sweep and bump 2026-12-29 — `next-20261229`, 234 listed / 189 applied / 45 skips (`2026.12.29-1`)

Linux-next published **`next-20261229`** (tag object
`546307c6c6473bcfb27624f046b71dad4f017313`, peeled commit
`7fb701e686ca2395cb196a473617499557d0e56c`, snapshot `Makefile` 7.4.0, archive
HTTP 200). The preview base moves from `next-20261221` to `next-20261229`;
`pkgrel` resets to 1, release **`2026.12.29-1`**. Series state: **234 listed /
189 applied / 45 documented baseline skips**. The nine new skips are carries
whose changes landed in the snapshot base; they remain in the rc series and in
preview `source=()` for consistency, and are baselined in
`.claude/skills/kernel-verify/known-issues.json`.

### Added (7, shared with rc; provenance in `sleepy-rc/PATCH_SOURCES.md`)

- `1507` drm/amdgpu: escalate if shader stays busy after a compute pipe reset —
  Dominic Jackson Young, v4 `<20261228-fix3-staging-v4-1-ae207a570009@proton.me>`
  (Fixes `913c0d83be57`, Cc stable). Preview copy adapted to the salkim UserQ
  `amdgpu_gfx_reset_mes_compute()` context and placed **after `9321`** at the
  end of `source=()` so the `if (uq)` state guard and `remove_bad_queue:` block
  are present when it applies.
- `1509` drm/amdgpu: don't set the valid bit for GDS/GWS/OA PTEs — Gyula Sebok,
  v2 `<20261229124042.63203-2-gyula.sbk@gmail.com>` (Fixes `d38ceaf99ed0`,
  Cc stable).
- `1510` drm/amdgpu: don't set the valid bit for doorbell PTEs — Gyula Sebok,
  v2 `<20261229124042.63203-3-gyula.sbk@gmail.com>` (Fixes `5f2f78314c5c`,
  Cc stable).
- `1908` io_uring: start a linked timeout before a blocking io-wq attempt —
  Dominik Frisch, `<20261227180629.76244-1-dominik.a.frisch@icloud.com>`
  (Fixes `b53e523261bf`, Cc stable).
- `1909` io_uring/poll: don't reissue a request that is still queued — Dominik
  Frisch, `<20261228223547.67226-1-dominik.a.frisch@icloud.com>`
  (Fixes `6e5aedb9324a`).
- `2828` mm/swap: don't retry swap table allocation from reclaim context —
  Joshua Hahn, upstream `0547b69ed82e` (Fixes `07adc4cf1ecd`; also CachyOS).
- `2829` mm/swap: make swap table allocation more reliable for defrag_mode —
  Joshua Hahn, upstream `1a76a1489a8b` (Fixes `07adc4cf1ecd`; also CachyOS).

### Newly absorbed in `next-20261229` (9 baseline skips; 8 shared with rc + preview-only `2433`)

| Patch | Upstream commit in `next-20261229` |
|---|---|
| `1425` | `56077dbc85d0` drm/vblank restore-timestamp delta |
| `1504` | `eb161a4bea1e` drm/sched preserve `entity->rq` |
| `1905` | `d8d90e5c1d36` io_uring defer request file release |
| `1906` | `b8d0f9b9c426` io_uring 2-entry CQE_MIXED ring |
| `1907` | `d59d080b7061` io_uring timeout/link CQE order |
| `2097` | `e53149d85385` io_uring/net polled accept wakeup |
| `2098` | `604734cca858` io_uring local task_work retry |
| `2099` | `f7abcf846258` io_uring announce local task_work |
| `2433` | `d719027408fe` sched_ext PM bypass balance |

The 45 skips are the previous 36 plus these nine; the verifier and
`audit_series.py` report no unexpected failure.

### Preview-only adaptations

- **`2003` `block/bfq: serialize request dispatching`** was refreshed for
  `next-20261229`: `bfq_dispatch_request()` now calls
  `bfq_update_dispatch_stats(bfqd, rq, ...)` with the new signature, and
  `clear_bit_unlock(BFQ_DISPATCHING, &bfqd->run_state)` runs before dispatch
  statistics; hunk offsets/context updated. The rc copy is unchanged.
- **`1164` (both packages):** the MCCS clear condition was tightened to
  `freesync_vcp_code && !mccs_freesync_supported`, so zero-VCP HDMI sinks are
  not cleared (aligning with upstream `d19964f7f912`/`205484ebf07f`) while the
  MSI MAG251RX still clears.
- The 10 rc-only mainline/stable carries (`1426`, `1427`, `1911`-`1913`,
  `2017`, `2514`-`2516`, `2827`) and the 18 rc-only `queue-7.4` io_uring
  backports (`1914`-`1931`; details in `sleepy-rc/PATCH_SOURCES.md`) are not
  listed in the preview because `next-20261229` already contains their upstream
  commits. `1507`/`1509`/`1510`/`1908`/`1909`/`2828`/`2829` are absent from the
  base and remain listed here.
- The carried PRT (`0900`-`0909`) and salkim UserQ (`9200`-`9243`, `9300`-`9321`)
  stacks are unchanged. Preview candidate dispositions match the rc ledger:
  no new CAST/NAP release; CAKE v20, DMUB wait v3, userq trylock v2, I2C
  serialize, VRR throttling v6 and the other deferred items remain deferred;
  work items `#6364`, `#6369`, `#6154`, `#6359`, `#6368`, `#6383` and `#6343`/
  `#6111` have no on-target accepted patch beyond what is carried.
- Sources checked, Phoronix, work items, Salkim (all branches) and CachyOS
  details are recorded in `sleepy-rc/PATCH_SOURCES.md` under this date.
- Verification: see root `CHANGELOG.md` under `2026.12.29-1`.
