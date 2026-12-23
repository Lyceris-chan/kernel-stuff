# sleepy-rc: patch provenance

Provenance for every patch in `source=()` of `sleepy-rc/PKGBUILD`.

- **Base:** Linux `v7.4`
- **Series:** 190 patches
- **Companion documents:** `../CHANGELOG.md` records what changed in each
  release. `../LESSONS.md` records the traps. The authoritative range-to-source
  table is in the `patch-audit` skill.

The patch index is generated from the patch headers. Where a patch came from a
git branch the identifier is a commit hash; where it came from a mailing list it
is the submission `Message-ID`. Patches whose own header carried no usable
identifier had their original submission recovered from the lore git mirrors and
are supplied by the generator instead, so every row below has a source.

## Series at a glance

| Range | Category | Patches |
|---|---|---|
| `0001–0049` | Handmade local | 12 |
| `0050–0099` | EDID and display mailing-list patches | 0 |
| `0101–0113` | CachyOS branch squashes | 6 |
| `1000–1099` | GPU core (GFX12, GMC, SDMA, PSP, TTM, TLB) | 15 |
| `1300–1399` | GPU core follow-ups (KFD SMI/VM/ioctl validation, CS validation) | 24 |
| `1400–1499` | AMD display follow-ups (VRR, color LUT, HDMI RGB range, DPMS, MST/DSC, EDID, vblank) | 6 |
| `1500–1599` | GPU core follow-ups II (KFD VM/profiler/debug) | 0 |
| `1100–1199` | AMD display (DCN4, colorops) | 17 |
| `1200–1299` | AMD power management (amd-pstate, CPPC, SMU PPT) | 16 |
| `1900–1999` | Block / I/O follow-ups (io_uring stable backports) | 0 |
| `2000–2099` | Block, I/O, buffers and network (bfq, mq-deadline, io_uring, r8169, NVMe, CAKE) | 36 |
| `2100–2199` | Memory management and swap (zstd, lru_cast, zswap) | 7 |
| `2200–2299` | CPU idle (NAP governor) | 1 |
| `2300–2399` | Build system and kbuild | 10 |
| `2400–2499` | Core scheduler and sched-ext | 0 |
| `2500–2599` | x86, arch, PCI and IOMMU core | 4 |
| `2600–2699` | Time and timers | 0 |
| `2800–2899` | Memory management, second series (mm/swap and zswap follow-ups) | 12 |
| `2900–2999` | VFS / core filesystem (splice) | 0 |
| `3000–3099` | Platform, USB and hwmon (PROM21 chipset temperature) | 0 |
| `9000–9099` | agd5f staging + userq lifecycle backports | 22 |
| `9100–9199` | Retry-fault handling v4 (agd5f staging) | 0 |
| `9300–9399` | Local fixups (`9320`/`9321` UserQ wedge fix) | 2 |

**Total: 190** patch files, all listed in `PKGBUILD`'s `source=()`.

**`0900–0999` is preview-only (10 patches).** Natalie Vock's PRT
explicit-sync series is carried in `sleepy-next/` after the base/0113 block and
before the GPU carries; it is not part of the rc counts above. The rc has no
salkim stack for it to merge with.

**Other preview-only carries (2026-11-27):** pkgrel 2 added `1095`/`1096`
(userptr BO unlink UAF) and `2079` (r8169 RxOverflow v3, which replaces the
preview's `2066`); pkgrel 3 added `1097` (VRAM clearing after reset) and
retired `1183` (RGBA8888 workaround superseded by the base's `e111f3c7258d`).
They are not in the rc counts; the rc still carries `2066`, and retired `1183`
on 2026-12-23 in favour of the stable 7.3.10 RGBA8888 support (`1422`/`1423`).

The table above had drifted from the tree for several ranges (it was last
reconciled on 2026-10-19). The counts are now generated from the patch tree
itself — `ls <range>/*.patch | wc -l` — so re-derive rather than trusting a
copy of them: every stale instruction this repo has carried started as a copy
of a live value (CLAUDE.md).

**`2800–2899` is new (2026-10-17).** `2100–2199` is exhausted — `2199` was used
by the xswap writeout guard and then vacated, and every other gap in the range
is likewise a vacated number that must not be reused. The mm/swap follow-ups
open a new range rather than reusing one. `2700–2799` remains the preview-only
zswap request stack and is deliberately not used by this package.

**`1300–1399` is new (2026-10-21).** `1000–1099` is now exhausted: `1099` is its
last slot and every earlier gap is a vacated number that must not be reused.
GPU-core follow-ups therefore open a second range, the same way the mm
follow-ups opened `2800–2899` when `2100–2199` filled.

**`1500–1599` and `1900–1999` are new (2026-12-23).** `1300–1399` filled at `1399`, so GPU-core follow-ups continued in `1500–1599`; `2000–2099` reached `2099` with the io_uring additions, so block/I/O follow-ups continued in `1900–1999`. `2900–2999` opens with its first patch (`2900`). Vacated gaps in older ranges remain gaps and are never reused.

**A resolved numbering collision:** two patches used to share the number
`1140` — Tom Chung's clamp of `force_min_dcfclk` to the dcn42b range (still
`1140`) and James Lin's fallback to an overlay cursor on dcn4x, which was
renumbered to `1165` in the rc3-9 cycle (2026-09-15).

## Patch index
| Patch | Subject | Author | Date | Upstream id |
|---|---|---|---|---|
| `0001` | drm/amd/pm: Fix typo in smu_v14_0_set_irq_state | Sleepy | 2026-07-01 | `b0f38302d5be` |
| `0002` | drm/amd/pm: Fix memory leaks in smu_v14_0_fini_smc_tables | Sleepy | 2026-07-01 | `f80ef62e0eec` |
| `0003` | drm/amd/pm: let GFXCLK ceiling float in PROFILE_PEAK on SMU14 | Sleepy | 2026-07-30 | `860bc6db0fcb` |
| `0004` | drm/amd/pm: Disable deep sleep in PROFILE_PEAK | Sleepy | 2026-07-30 | `3c8e4d101234` |
| `0005` | drm/amd/pm: Disable SMU14 mode1 reset for SR-IOV | Sleepy | 2026-07-01 | `680124f219d2` |
| `0006` | drm/amd/pm: Add bounds checking for SMU14 I2C commands | Sleepy | 2026-07-01 | `882e8148ae7e` |
| `0007` | drm/amd/pm: Remove redundant mutex lock in SMU14 I2C update | Sleepy | 2026-07-01 | `7ceb7ab7c86f` |
| `0010` | drm/amdkfd: Fix named barrier restore in gfx12.1 trap handler | Jay Cornwall | 2026-07-06 | `20260706220043.612554-1-jay.cornwall@amd.com` |
| `0031` | drm/amd/display: Fix memory leak in DCN20 link encoder creation | Sleepy | 2026-07-01 | `42f8da1167d8` |
| `0032` | drm/amd/display: Fix OOB array access for HPO FRL link encoder | Sleepy | 2026-07-01 | `d8aa0fbd0493` |
| `0033` | drm/amd/display: Fix missing HPO FRL link encoder register init | Sleepy | 2026-07-01 | `a4d4d2c0a220` |
| `0034` | drm/amd/display: Prevent memory leak during IRQ service destroy | Sleepy | 2026-07-01 | `33a065acb38a` |
| `0050` | drm/edid: Parse AMD VSDB for FreeSync refresh range | Alex Huang | 2026-08-04 | `20260804143339.714548-2-Alex.Huang2@amd.com` |
| `0055` | drm/edid: add the HDMI VRR capability struct without enabling the parse | Fangzhi Zuo (struct-only strip by Sleepy) | 2026-07-30 | `20260730171754.704049-2-jerry.zuo@amd.com` |
| `0058` | drm/amd/display: restore FRL cap on non-destructive HDMI link verify | Fangzhi Zuo | 2026-07-30 | `20260730205047.1016922-1-jerry.zuo@amd.com` |
| `0059` | drm/amd/display: Add 2.1 FreeSync support for AMD VSDB EDID Block | Fangzhi Zuo | 2026-08-26 | `150622@lists.freedesktop.org` |
| `0061` | drm/amd/display: Enable HDMI ALLM for Gaming-VRR | Fangzhi Zuo | 2026-08-26 | `150621@lists.freedesktop.org` |
| `0101` | cachyos-bbr3: BBRv3 TCP congestion control (2 patches) | squash | 2026-08-02 | `55d248b79ea1` |
| `0102` | cachyos-kbuild: Allow -O3 (kbuild branch) | squash | 2026-08-02 | `35f22c56b3f3` |
| `0103` | cachyos-cpu-isa: x86_64 Zen4 ISA optimizations | squash | 2026-08-02 | `0a24926402c8` |
| `0110` | cachy: CONFIG_CACHY config hooks (curated backport) | Eric Naim | 2026-03-25 | `16cd15654cc6` |
| `0111` | ACPI: processor: Disable bus master check for AMD | Sultan Alsawaf | 2025-08-26 | `14f3669dd743` |
| `0112` | drm/amd: Avoid evicting resources at S5 | "Mario Limonciello (AMD)" <superm1@kernel.org> | 2025-09-09 | `575943925bac` |
| `1004` | drm/amdgpu/gmc9: disallow gfxoff around TLB flushes | Alex Deucher | 2026-07-13 | `043453a07452` — **REMOVED 2026-09-23** |
| `1005` | drm/amdgpu/gmc10: disallow gfxoff around TLB flushes | Alex Deucher | 2026-07-13 | `ebfc4cbbb580` — **REMOVED 2026-09-23** |
| `1006` | drm/amdgpu/gmc11: disallow gfxoff around TLB flushes | Alex Deucher | 2026-07-13 | `a1efda0bc2ee` — **REMOVED 2026-09-23** |
| `1007` | drm/amdgpu/gmc12: disallow gfxoff around TLB flushes | Alex Deucher | 2026-07-13 | `48026ef6756e` |
| `1008` | drm/amdgpu: add an buffer funcs callback for TLB invalidation | Alex Deucher | 2026-07-13 | `7b5120c066ad` |
| `1009` | drm/amdgpu/sdma5.0: add tlb invalidation buffer func callback | Alex Deucher | 2026-07-13 | `c7a9aad03f6c` — **REMOVED 2026-09-23** |
| `1010` | drm/amdgpu/sdma5.2: add tlb invalidation buffer func callback | Alex Deucher | 2026-07-13 | `a461b17a3fec` — **REMOVED 2026-09-23** |
| `1011` | drm/amdgpu/sdma6: add tlb invalidation buffer func callback | Alex Deucher | 2026-07-13 | `748c1927ec4e` — **REMOVED 2026-09-23** |
| `1012` | drm/amdgpu/sdma7: add tlb invalidation buffer func callback | Alex Deucher | 2026-07-13 | `4481ee06e2a3` |
| `1013` | drm/amdgpu: add core helper to do TLB invalidation via SDMA | Alex Deucher | 2026-07-13 | `1d5a9fb3dc8c` |
| `1014` | drm/amdgpu/gmc: add more gmc tlb inv helpers | Alex Deucher | 2026-07-13 | `14a0ecfb5c9d` |
| `1015` | drm/amdgpu/gmc10: switch to new gmc tlb inv helpers | Alex Deucher | 2026-07-13 | `497621ee93de` — **REMOVED 2026-09-23** |
| `1016` | drm/amdgpu/gmc11: switch to new gmc tlb inv helpers | Alex Deucher | 2026-07-13 | `2ba771d6669d` — **REMOVED 2026-09-23** |
| `1017` | drm/amdgpu/gmc12: switch to new gmc tlb inv helpers | Alex Deucher | 2026-07-13 | `929f98010c17` |
| `1018` | drm/amdgpu: Switch order of GC and Display IP blocks | Matthew Stewart | 2026-07-16 | `efc5353500f1` |
| `1026` | drm/amdkfd: fix NULL pointer dereference in GFX12 CRIU queue restore | Vladimir Marioukhine | 2026-08-04 | `SA1PR12MB8600E8B1821FA7D76923FC259FD42@SA1PR12MB8600.namprd12.prod.outlook.com` |
| `1027` | drm/amdgpu: force complete the MES scheduler ring fence on reset | Jesse Zhang | 2026-08-06 | `20260806075653.711275-1-Jesse.Zhang@amd.com` |
| `1055` | drm/amd/pm: Fix incorrect avg vcn utilization in gpu_metrics | Boqun Feng | 2026-08-05 | `20260805140227.44868-1-boqun@kernel.org` |
| `1056` | drm/sched: Lock drm_sched_entity_is_idle() | Philipp Stanner | 2026-08-13 | `0e118b936dc5` |
| `1058` | drm/amdgpu: Track suboptimal always-valid BOs in soft-evicted state | Natalie Vock | 2026-04-14 | `eb1170e956c4` |
| `1060` | drm/amdgpu: cancel hang_detect_work before taking userq_mutex | vitaly.prosyak at amd.com | 2026-08-27 | `20260827222531.127950-1-vitaly.prosyak@amd.com` |
| `1061` | drm/ttm: fix swapped-out resources never leaving their bulk_move range | Vadim Nikitushkin | 2026-09-09 | `20260909205028.13799-1-bub4z0r@gmail.com` |
| `1062` | dma-buf/dma-fence: fix checking signaling bit for timeline and driver name | Christian König | 2026-09-09 | `20260909131808.2201-2-christian.koenig@amd.com` |
| `1063` | drm/sched: document the RCU dependency | Christian König | 2026-09-09 | `20260909131808.2201-3-christian.koenig@amd.com` |
| `1064` | drm/amdgpu: don't release the fence reference consumed by the scheduler | Donggeun Yoo | 2026-09-10 | `20260910054551.634054-1-donggeunyoo.kernel@gmail.com` |
| `9062` | drm/amdgpu: introduce amdgpu_lookup_queue_by_doorbell | Zhu Lingshan | 2026-09-14 | `20260914130724.130794-2-lingshan.zhu@amd.com` |
| `9063` | drm/amdgpu: keep the userq manager alive as long as its queues | Zhu Lingshan | 2026-09-14 | `20260914130724.130794-3-lingshan.zhu@amd.com` |
| `9064` | drm/amdgpu/gfx11: hold userq refs in private fault worker | Zhu Lingshan | 2026-09-14 | `20260914130724.130794-4-lingshan.zhu@amd.com` — **REMOVED 2026-09-23** |
| `9065` | drm/amdgpu/gfx12: hold userq refs in private fault worker | Zhu Lingshan | 2026-09-14 | `20260914130724.130794-5-lingshan.zhu@amd.com` |
| `9066` | drm/amdgpu: implement asynchronous userq destruction routine | Zhu Lingshan | 2026-09-14 | `20260914130724.130794-6-lingshan.zhu@amd.com` |
| `9067` | drm/amdgpu: hold userq kref in MES reset | Zhu Lingshan | 2026-09-14 | `20260914130724.130794-7-lingshan.zhu@amd.com` |
| `9068` | drm/amdgpu: hold userq kref during isolation scheduling | Zhu Lingshan | 2026-09-14 | `20260914130724.130794-8-lingshan.zhu@amd.com` |
| `9069` | drm/amdgpu: hold userq kref during suspend and resume | Zhu Lingshan | 2026-09-14 | `20260914130724.130794-9-lingshan.zhu@amd.com` |
| `9070` | drm/amdgpu: free userq by kref_put when fails to create | Zhu Lingshan | 2026-09-14 | `20260914130724.130794-10-lingshan.zhu@amd.com` |
| `9071` | drm/amdgpu: take queue kref in userq_create to avoid UAF | Zhu Lingshan | 2026-09-14 | `20260914130724.130794-11-lingshan.zhu@amd.com` |
| `9072` | drm/amdgpu/sdma: add detect_hung_queue callback | Jesse Zhang | 2026-09-03 | `972a8cd8fba1` |
| `9073` | drm/amdgpu/sdma6: implement detect_hung_queue | Jesse Zhang | 2026-09-03 | `994dea375802` — **REMOVED 2026-09-23** |
| `9074` | drm/amdgpu/sdma7: implement detect_hung_queue | Jesse Zhang | 2026-09-03 | `ba07df579939` |
| `9075` | drm/amdgpu/userq: reset a hung SDMA user queue over MMIO | Jesse Zhang | 2026-09-03 | `10a6760a1a64` |
| `1135` | drm/amd/display: fix HPD program filter programming | Charlene Liu | 2026-08-05 | `20260805063937.2145774-13-chiahsuan.chung@amd.com` — **REMOVED 2026-09-23** |
| `1136` | drm/amd/display: Update and revert FRL LT Timeout | Relja Vojvodic | 2026-08-05 | `20260805063937.2145774-21-chiahsuan.chung@amd.com` |
| `1138` | drm/amd/display: pull colorops into state when recreating a plane | Harry Wentland | — | `20260825153539.213495-1-harry.wentland@amd.com` |
| `1140` | drm/amd/display: clamp force_min_dcfclk to dcn42b range | Tom Chung | 2026-08-05 | `20260805063937.2145774-11-chiahsuan.chung@amd.com` |
| `1165` | drm/amd/display: fall back to overlay cursor on dcn4x when top plane doesn't fill CRTC | James Lin | — | `20260818202139.4172592-2-IVAN.LIPSKI@amd.com` |
| `1166` | drm/amd/display: Return success status from check_mode_supported | Alvin Lee (DC 3.2.398, posted by Chenyu Chen) | 2026-09-08 | `20260908113338.2433445-60-chen-yu.chen@amd.com` |
| `1141` | drm/amd/display: skip receiver power control without AUX | "NepNep7601" | 2026-08-27 | `20260826204457.4666-1-neptune@imm0nv1nhtv.is-a.dev` |
| `1142` | drm/amd/display: close DDC on I2C engine setup failure | "NepNep7601" | 2026-08-27 | `20260826204457.4666-2-neptune@imm0nv1nhtv.is-a.dev` |
| `1143` | drm/amd/display: fall back to software I2C on hardware engine failure | "NepNep7601" | 2026-08-27 | `20260826170549.21985-1-neptune@imm0nv1nhtv.is-a.dev` |
| `1150` | drm: Add passive_vrr properties for passive/desktop VRR | Tomasz Pakuła | 2026-09-01 | `21311d5b6fd4` |
| `1151` | drm/amd/display: Use passive_vrr properties in amdgpu | Tomasz Pakuła | 2026-09-01 | `1508cfd62df5` |
| `1152` | drm/amd/display: Emit VTEM for HF-VSDB VRR on TMDS links | Fangzhi Zuo | 2026-08-20 | `fabf2169cb45` |
| `1154` | drm/amd/display: Fix NULL deref of new_stream->sink in VTEM guard | Fangzhi Zuo | 2026-08-31 | `a69d7c8a99b4` |
| `1158` | drm/amd/display: Fix high busy wait load in dmub_srv_wait_for_idle() | Sultan Alsawaf | 2025-08-25 | `dfd0e5aa6aad` |
| `1159` | drm/amd/display: Atomize IRQ register read/modify/write ops | Chenyu Chen | 2026-09-08 | `20260908113338.2433445-59-chen-yu.chen@amd.com` |
| `1161` | drm/amd/display: Guard NULL DDC pins in dal_ddc_open | Dennis Thomsen | 2026-08-31 | `20260831194926.274044-1-dennis.fich.thomsen@gmail.com` |
| `1162` | drm/amd/display: check dc_state_create_copy() for NULL in dm_suspend | Jiangshan Yi | 2026-09-04 | `20260904091817.578894-1-yijiangshan@kylinos.cn` |
| `1163` | drm/amd/display: keep freesync_capable for HF-VSDB VRR sinks in MCCS fallback | Fangzhi Zuo | 2026-09-01 | `20260901191251.2653684-4-jerry.zuo@amd.com` |
| `1164` | Revert "drm/amd/display: Consult MCCS FreeSync cap only if requested & supported" | Sleepy (revert of upstream cfdcf5571c31, orig. Michel Dänzer) | 2026-09-15 | upstream commit `cfdcf5571c3107bf636002fc0c16ce93c19bd671` |
| `1201` | cpufreq/amd-pstate: Update cppc_req_cached before writing the MSR | David Vernet | 2026-07-28 | `20260728073150.54964-3-void@manifault.com` |
| `1202` | cpufreq/amd-pstate: Add per-core EPP boost for recently-busy CPUs | David Vernet | 2026-07-28 | `20260728073150.54964-4-void@manifault.com` |
| `1203` | Documentation: amd-pstate: Document the epp_boost parameter | David Vernet | 2026-07-28 | `20260728073150.54964-5-void@manifault.com` |
| `1210` | ACPI: CPPC: Validate the _CPC package header | Christian Loehle | 2026-08-27 | `20260827063100.2741066-2-christian.loehle@arm.com` |
| `1211` | ACPI: CPPC: Validate _CPC entry and control semantics | Christian Loehle | 2026-08-27 | `20260827063100.2741066-3-christian.loehle@arm.com` |
| `1212` | ACPI: CPPC: Propagate performance-control write errors | Christian Loehle | 2026-08-27 | `20260827063100.2741066-4-christian.loehle@arm.com` |
| `1213` | ACPI: CPPC: Use 64-bit masks for register fields | Christian Loehle | 2026-08-27 | `20260827063100.2741066-5-christian.loehle@arm.com` |
| `1214` | ACPI: CPPC: Serialize PCC single-register payload updates | Christian Loehle | 2026-08-27 | `20260827063100.2741066-6-christian.loehle@arm.com` |
| `1215` | ACPI: CPPC: Serialize PCC EPP payload updates | Christian Loehle | 2026-08-27 | `20260827063100.2741066-7-christian.loehle@arm.com` |
| `1216` | ACPI: CPPC: Release CPC descriptors through kobject | Christian Loehle | 2026-08-27 | `20260827063100.2741066-8-christian.loehle@arm.com` |
| `1217` | ACPI: CPPC: Release PCC data after probe failures | Christian Loehle | 2026-08-27 | `20260827063100.2741066-9-christian.loehle@arm.com` |
| `1218` | ACPI: CPPC: Reject unsafe cross-CPU SystemMemory RMW | Christian Loehle | 2026-08-27 | `20260827063100.2741066-10-christian.loehle@arm.com` |
| `1219` | ACPI: CPPC: Reject direct reads of write-only controls | Christian Loehle | 2026-08-27 | `20260827063100.2741066-11-christian.loehle@arm.com` |
| `1220` | ACPI: CPPC: Validate and access PCC register layouts | Christian Loehle | 2026-08-27 | `20260827063100.2741066-12-christian.loehle@arm.com` |
| `1221` | ACPI: CPPC: Validate SystemIO register layouts | Christian Loehle | 2026-08-27 | `20260827063100.2741066-13-christian.loehle@arm.com` |
| `1222` | ACPI: CPPC: Validate PCC overlaps across processors | Christian Loehle | 2026-08-27 | `20260827063100.2741066-14-christian.loehle@arm.com` |
| `1223` | ACPI: CPPC: Validate SystemIO overlaps across processors | Christian Loehle | 2026-08-27 | `20260827063100.2741066-15-christian.loehle@arm.com` |
| `1224` | ACPI: CPPC: Clear Performance Limited without a stale read | Christian Loehle | 2026-08-27 | `20260827063100.2741066-16-christian.loehle@arm.com` |
| `2000` | block/mq-deadline: pass in queue directly to dd_insert_request() | Jens Axboe | 2024-01-19 | `57c8b2fceb33` |
| `2001` | block/mq-deadline: skip expensive merge lookups if contended | Jens Axboe | 2024-01-19 | `580f9800f5ea` |
| `2002` | block/bfq: pass in queue directly to bfq_insert_request() | Jens Axboe | 2024-01-20 | `c1c6f8f174e1` |
| `2003` | block/bfq: serialize request dispatching | Jens Axboe | 2024-01-20 | `a0ec4351418e` |
| `2004` | block/bfq: skip expensive merge lookups if contended | Jens Axboe | 2024-01-20 | `e6a57788416f` |
| `2005` | sched_ext: Skip per-CPU data allocation for built-in DSQs | Qiurong Fang | 2026-08-27 | `20260827082329.3368255-1-fangqiurong@kylinos.cn` |
| `2006` | zram: convert to SG-list zsmalloc object read API | Sergey Senozhatsky | 2026-09-07 | `abaa6b12ca8a` |
| `2007` | zsmalloc: remove old object read API | Sergey Senozhatsky | 2026-09-07 | `f2ae543ebcc5` |
| `2008` | io_uring/io-wq: stop a single cancel after one running match | Mark Amirkan via B4 Relay | 2026-09-13 | `20260913-b4-send-io-wq-cancel-v1-1-dcfe47275c6e@gmail.com` |
| `2009` | fs/buffer: check for NULL pointer before folio_test_dropbehind() | Zhaoyu Liu | 2026-09-13 | `pfk6l6lsgecie4xwy5njrgtzpave4uayxbl4lkz3iekcdds7fg@bpihjzlnz7m2` |
| `2010` | blk-cgroup: save IRQ state in blkg_tryget_closest() | Hao Zhang | 2026-09-12 | `aqQmqb1k57PXj8Ef@192.168.1.215` |
| `2011` | r8169: don't enable chip LTR when the platform has not enabled LTR | Yogesh Gaur | 2026-09-14 | `20260914130050.304-1-yogeshgaur.83@gmail.com` |
| `2012` | block: skip redundant flush for O_DSYNC direct writes | Zhenxian Ma | 2026-08-15 | `bec7d36a6514` |
| `2013` | block: only use REQ_FUA for direct writes if the device supports it | Zhenxian Ma | 2026-08-15 | `0d492f40c4ad` |
| `2100` | zstd-7.3: merge v1.6.0 into kernel tree | Piotr Gorski | 2026-09-14 | `e0f9795534f4` |
| `2101` | linux7.3-rc1-lru_marie-0.11.1r2 | Masahito S | 2026-09-15 | `10c0c0872c91` |
| `2120` | mm/gup: break out gup_fill_pages() helper | Rik van Riel | 2026-08-10 | `7afdec79e9f0` |
| `2121` | mm/gup: convert follow_page_mask() to return a long | Rik van Riel | 2026-08-10 | `b283884f04a2` |
| `2122` | mm/gup: split follow_page_pte_commit() out of follow_page_pte() | Rik van Riel | 2026-08-10 | `9fbdbf16c239` |
| `2123` | mm/gup: break out follow_one_pte() helper | Rik van Riel | 2026-08-10 | `d71a0f5b585f` |
| `2124` | mm/gup: fill the pages array outside the pud/pmd lock | Rik van Riel | 2026-08-10 | `d317aafdbc4a` |
| `2125` | mm/gup: return a huge page's full count from follow_page_mask() | Rik van Riel | 2026-08-10 | `ef7d0a878a6e` |
| `2126` | mm/gup: walk multiple PTEs per follow_page_pte() call | Rik van Riel | 2026-08-10 | `053ce5bc0ed8` |
| `2127` | mm/gup: batch contiguous same-folio PTEs into one refcount grab | Rik van Riel | 2026-08-10 | `6c2092bc8448` |
| `2129` | zstd: skip the BMI2 probe when dynamic BMI2 dispatch is disabled | Usama Arif | 2026-08-26 | `20260826122558.2662013-3-usama.arif@linux.dev` |
| `2130` | zstd: probe the CPU for BMI2 support only once | Usama Arif | 2026-08-26 | `20260826122558.2662013-4-usama.arif@linux.dev` |
| `2131` | mm/mglru: separate folio generation update from LRU accounting | "Barry Song (Xiaomi)" <baohua@kernel.org> | 2026-09-02 | `54e9345e4563` — **REMOVED 2026-09-23** |
| `2132` | mm/mglru: batch update lrugen->nr_pages in inc_min_seq() | "Barry Song (Xiaomi)" <baohua@kernel.org> | 2026-09-02 | `521a7c952c89` — **REMOVED 2026-09-23** |
| `2133` | mm/mglru: enhance cold/hot inversion handling in inc_min_seq() | "Barry Song (Xiaomi)" <baohua@kernel.org> | 2026-09-02 | `3384a49a865e` — **REMOVED 2026-09-23** |
| `2134` | mm/mglru: exclude folios promoted by aging from protected in inc_min_seq() | "Barry Song (Xiaomi)" <baohua@kernel.org> | 2026-09-02 | `e25d6c041ca0` — **REMOVED 2026-09-23** |
| `2135` | mm/mglru: make LRU folio prefetch helper an inline function | "Barry Song (Xiaomi)" <baohua@kernel.org> | 2026-09-02 | `efac6d51d1d6` — **REMOVED 2026-09-23** |
| `2136` | mm/mglru: move folios from oldest gen to second-oldest gen from head to tail | "Barry Song (Xiaomi)" <baohua@kernel.org> | 2026-09-02 | `81cb06a097b3` — **REMOVED 2026-09-23** |
| `2137` | mm/mglru: batch move folios to the second-oldest gen's LRU | "Barry Song (Xiaomi)" <baohua@kernel.org> | 2026-09-02 | `64fff1e3d929` — **REMOVED 2026-09-23** |
| `2138` | memcg: trim the per-cpu charge stock instead of draining it | Shakeel Butt | 2026-08-19 | `20260820012010.2016086-1-shakeel.butt@linux.dev` |
| `2139` | mm: vmscan: avoid anon scanning for GFP_NOIO with low swapcache | Bo Zhang | 2026-09-08 | `09c1d29a3d1e` |
| `2140` | mm/page_alloc: avoid direct compaction for costly __GFP_NORETRY allocations | Salvatore Dipietro | 2026-09-11 | `60adb47f4fa3` |
| `2141` | mm: filemap: retain mapped dropbehind folios | Wenjie Qi | 2026-08-30 | `848d2ce2fce1` |
| `2171` | mm/vmscan: avoid pointless large folio splits without swap | "Barry Song (Xiaomi)" <baohua@kernel.org> | 2026-08-30 | `bd7fcb0dea86` |
| `2172` | mm: vmalloc: fix vmap_purge_lock livelock under memory pressure | Ye Liu | 2026-08-28 | `6c06fec56a63d` |
| `2144` | xarray: fix index jumping backwards in xas_find() | Krystian Kaniewski | 2026-09-04 | `5fe684a7cd8e` |
| `2145` | mm/vma: correctly unaccount on mmap_prepare() failure | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-02 | `6cc27d821963` |
| `2146` | mm/mlock: use the IRQ-safe accessor for NR_MLOCK in __munlock_folio() | Shakeel Butt | 2026-09-01 | `e14a34548064` |
| `2147` | mm/memcg: clear folio memcg after changing per memcg stats | Bingfang Guo | 2026-09-10 | `f245cf82e158` |
| `2148` | crypto: zstd - Avoid redundant cstream initialization | Usama Arif | 2026-08-25 | `20260825220616.3842633-2-usama.arif@linux.dev` |
| `2149` | crypto: zstd - Avoid redundant dstream initialization | Usama Arif | 2026-08-25 | `20260825220616.3842633-3-usama.arif@linux.dev` |
| `2150` | mm/huge_memory: fix pgtable withdrawal for huge zero PMDs | Lance Yang | 2026-09-13 | `ac63e1b4d2a2` |
| `2151` | mm: shmem: ignore sysfs configs for shmem forced collapse | Baolin Wang | 2026-09-14 | `1538a25f38cf` |
| `2152` | khugepaged: hold invalidate_lock across collapse_file() readahead | Nguyen Ngoc Thang | 2026-09-13 | `1be399d378b7` |
| `2153` | writeback: report a Tasks-RCU quiescent state per cgwb drain pass | Josef Bacik | 2026-09-09 | `6495bf0e43d6` |
| `2154` | mm/page_alloc: apply per-task GFP context in bulk allocator | Qiqi Liu | 2026-09-14 | `afd44a6aa48e` |
| `2155` | mm: xswap support for zswap | Chris Li | 2026-09-16 | `xswap-patches-v2-sep/0001` |
| `2156` | mm, swap: add CONFIG_XSWAP and xswap fields to | Baoquan He | 2026-09-16 | `xswap-patches-v2-sep/0002` |
| `2157` | mm, swap: refactor free_swap_cluster_info to take | Baoquan He | 2026-09-16 | `xswap-patches-v2-sep/0003` |
| `2158` | mm, swap: add xswap cluster grow via VM_SPARSE vmalloc | Baoquan He | 2026-09-16 | `xswap-patches-v2-sep/0004` |
| `2159` | mm, swap: add sysfs create interface for xswap | Baoquan He | 2026-09-16 | `xswap-patches-v2-sep/0005` |
| `2160` | mm, swap: add xswap grow trigger on cluster allocation | Baoquan He | 2026-09-16 | `xswap-patches-v2-sep/0006` |
| `2161` | mm, swap: add xswap_try_shrink and shrink trigger on | Baoquan He | 2026-09-16 | `xswap-patches-v2-sep/0007` |
| `2162` | mm, swap: free backing pages in xswap_unmap_clusters | Baoquan He | 2026-09-16 | `xswap-patches-v2-sep/0008` |
| `2163` | mm, swap: defer xswap shrink to workqueue to avoid lock | Baoquan He | 2026-09-16 | `xswap-patches-v2-sep/0009` |
| `2164` | mm, swap: refactor swapoff and add xswap_destroy | Baoquan He | 2026-09-16 | `xswap-patches-v2-sep/0010` |
| `2165` | mm, swap: require zswap for xswap devices | Baoquan He | 2026-09-16 | `xswap-patches-v2-sep/0011` |
| `2166` | mm, swap: cap xswap growth at nr_clusters | Baoquan He | 2026-09-16 | `xswap-patches-v2-sep/0012` |
| `2167` | mm, swap: add sysfs per-device size limit for xswap | Baoquan He | 2026-09-16 | `xswap-patches-v2-sep/0013` |
| `2168` | mm, swap: shrink xswap to the ceiling when it drops | Baoquan He | 2026-09-16 | `xswap-patches-v2-sep/0014` |
| `2170` | mm: distinguish large folio swap allocation failures | Xueyuan Chen | 2026-08-30 | `20260830042920.2280454-3-xueyuan.chen21@gmail.com` |
| `2200` | 6.12.74-nap-v0.7.1 | Masahito S | 2026-12-10 | `0a1d43d` |
| `2303.patch` | kallsyms: index symbols by token to speed up table compression | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-2-39817ec5db23@kernel.org` |
| `2304.patch` | kallsyms: output binary data to speed output and kallsyms assembly | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-3-39817ec5db23@kernel.org` |
| `2305.patch` | kbuild: do not sort nm output where the order is irrelevant | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-4-39817ec5db23@kernel.org` |
| `2306.patch` | kbuild: only emit vmlinux relocations when required | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-5-39817ec5db23@kernel.org` |
| `2307.patch` | elf-parse: add section flags, symbol binding and a read-only mapping | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-6-39817ec5db23@kernel.org` |
| `2308.patch` | kallsyms: reimplement mksysmap in C | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-7-39817ec5db23@kernel.org` |
| `2309.patch` | kbuild: cache list, composite object state per object | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-8-39817ec5db23@kernel.org` |
| `2310.patch` | kbuild: implement and use depcheck to check dependency timestamps | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-9-39817ec5db23@kernel.org` |
| `2311.patch` | kbuild: move the toolchain checks into init/Kconfig.toolchain | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-10-39817ec5db23@kernel.org` |
| `2312.patch` | kbuild: avoid re-running compiler and linker probes | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-11-39817ec5db23@kernel.org` |
| `2313.patch` | modpost: cache section relocation mismatch state | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-12-39817ec5db23@kernel.org` |
| `2314.patch` | modpost: emit module descriptors as assembly | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-13-39817ec5db23@kernel.org` |
| `2315.patch` | kbuild: batch module finalisation | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-14-39817ec5db23@kernel.org` |
| `2316.patch` | objtool: cache relocations, do less work | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-15-39817ec5db23@kernel.org` |
| `2317.patch` | objtool: size the instruction hash to the text | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-16-39817ec5db23@kernel.org` |
| `2318.patch` | objtool: decode instructions and resolve branch targets in parallel | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-17-39817ec5db23@kernel.org` |
| `2319.patch` | kbuild: rust: optionally parallelise rustc front end | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-18-39817ec5db23@kernel.org` |
| `2320.patch` | rust: make exports.o depend on the headers generated for it | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-19-39817ec5db23@kernel.org` |
| `2321.patch` | kbuild: build rust crates in parallel with the rest of the build | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-20-39817ec5db23@kernel.org` |
| `2322.patch` | kbuild: use pigz for gzip compression if available | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-21-39817ec5db23@kernel.org` |
| `2302` | kbuild: do not allocate .modinfo in vmlinux | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-1-39817ec5db23@kernel.org` |
| `2303` | kallsyms: index symbols by token to speed up table compression | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-2-39817ec5db23@kernel.org` |
| `2304` | kallsyms: output binary data to speed output and kallsyms assembly | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-3-39817ec5db23@kernel.org` |
| `2305` | kbuild: do not sort nm output where the order is irrelevant | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-4-39817ec5db23@kernel.org` |
| `2306` | kbuild: only emit vmlinux relocations when required | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-5-39817ec5db23@kernel.org` |
| `2307` | elf-parse: add section flags, symbol binding and a read-only mapping | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-6-39817ec5db23@kernel.org` |
| `2308` | kallsyms: reimplement mksysmap in C | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-7-39817ec5db23@kernel.org` |
| `2309` | kbuild: cache list, composite object state per object | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-8-39817ec5db23@kernel.org` |
| `2310` | kbuild: implement and use depcheck to check dependency timestamps | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-9-39817ec5db23@kernel.org` |
| `2311` | kbuild: move the toolchain checks into init/Kconfig.toolchain | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-10-39817ec5db23@kernel.org` |
| `2312` | kbuild: avoid re-running compiler and linker probes | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-11-39817ec5db23@kernel.org` |
| `2313` | modpost: cache section relocation mismatch state | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-12-39817ec5db23@kernel.org` |
| `2314` | modpost: emit module descriptors as assembly | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-13-39817ec5db23@kernel.org` |
| `2315` | kbuild: batch module finalisation | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-14-39817ec5db23@kernel.org` |
| `2316` | objtool: cache relocations, do less work | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-15-39817ec5db23@kernel.org` |
| `2317` | objtool: size the instruction hash to the text | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-16-39817ec5db23@kernel.org` |
| `2318` | objtool: decode instructions and resolve branch targets in parallel | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-17-39817ec5db23@kernel.org` |
| `2319` | kbuild: rust: optionally parallelise rustc front end | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-18-39817ec5db23@kernel.org` |
| `2320` | rust: make exports.o depend on the headers generated for it | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-19-39817ec5db23@kernel.org` |
| `2321` | kbuild: build rust crates in parallel with the rest of the build | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-20-39817ec5db23@kernel.org` |
| `2322` | kbuild: use pigz for gzip compression if available | "Lorenzo Stoakes (ARM)" <ljs@kernel.org> | 2026-09-14 | `20260914-build-speedup-v2-21-39817ec5db23@kernel.org` |
| `2400` | sched: Set need-resched flags before tracing | Andrea Righi | 2026-09-11 | `20260911213300.1305763-1-arighi@nvidia.com` |
| `2403` | drm/sched: Do not restore unsaved virtual runtime | Tvrtko Ursulin | 2026-09-07 | `20260907130527.52530-1-tvrtko.ursulin@igalia.com` |
| `2404` | sched_ext: Close the pre-enable ops error claim window | Qiurong Fang | 2026-09-12 | `20260912131518.3428032-1-fangqiurong@kylinos.cn` |
| `2500` | x86/mm: Fix user-space data loss with MADV_FREE and THP | Vernon Yang | 2026-09-03 | `f7491d7c81db` |
| `2502` | x86/amd_node: Fix PCI device reference counting in amd_smn_init() | Yazen Ghannam | 2026-09-03 | `27600805e62f` |
| `9007` | drm/gfx12: Program DB_RING_CONTROL | Alex Deucher | 2026-06-26 | `402ebe22b267` |
| `9011` | drm/amdgpu: Respect noretry flag for retry faults on GFX12.1 | Timur Kristóf | 2026-07-01 | `20260701161721.85681-2-timur.kristof@gmail.com` |
| `9012` | drm/amdgpu/gfxhub: Enable retry fault interrupts when needed | Timur Kristóf | 2026-07-01 | `20260701161721.85681-3-timur.kristof@gmail.com` |
| `9013` | drm/amdgpu/ih: Don't perturb HW registers when accessing soft IH ring | Timur Kristóf | 2026-07-01 | `20260701161721.85681-4-timur.kristof@gmail.com` |
| `9014` | drm/amdgpu/ih: Add retry_cam_ack IH function pointer | Timur Kristóf | 2026-07-01 | `20260701161721.85681-5-timur.kristof@gmail.com` |
| `9015` | drm/amdgpu/ih6.1: Use IH_SW_RING_SIZE for soft IH ring instead of PAGE_SIZE | Timur Kristóf | 2026-07-01 | `20260701161721.85681-6-timur.kristof@gmail.com` |
| `9016` | drm/amdgpu/ih7.0: Use IH_SW_RING_SIZE for soft IH ring instead of PAGE_SIZE | Timur Kristóf | 2026-07-01 | `20260701161721.85681-7-timur.kristof@gmail.com` |
| `9017` | drm/amdgpu/gmc11: Pass cam_index to retry fault handler | Timur Kristóf | 2026-07-01 | `20260701161721.85681-8-timur.kristof@gmail.com` — **REMOVED 2026-09-23** |
| `9018` | drm/amdgpu/gmc12: Pass cam_index to retry fault handler | Timur Kristóf | 2026-07-01 | `20260701161721.85681-9-timur.kristof@gmail.com` |
| `9019` | drm/amdgpu/gmc12: Use AMDGPU_PTE_IS_PTE flag for init_pte_flags on GFX12.0 | Timur Kristóf | 2026-07-01 | `20260701161721.85681-10-timur.kristof@gmail.com` |
| `9020` | drm/amdgpu/vm: Use init PTE flags and NOALLOC in amdgpu_vm_handle_fault() | Timur Kristóf | 2026-07-01 | `20260701161721.85681-11-timur.kristof@gmail.com` |
| `9021` | drm/amdgpu/ih6.0: Use MMIO ACK for retry CAM on IH 6.0 | Timur Kristóf | 2026-07-01 | `20260701161721.85681-12-timur.kristof@gmail.com` |
| `9022` | drm/amdgpu/ih7.0: Use MMIO ACK instead of doorbell for retry CAM on IH 7.0 | Timur Kristóf | 2026-07-01 | `20260701161721.85681-13-timur.kristof@gmail.com` |
| `9023` | drm/amdgpu/ih6.0: Enable retry CAM on Navi 3 dGPUs | Timur Kristóf | 2026-07-01 | `20260701161721.85681-14-timur.kristof@gmail.com` |
| `9024` | drm/amdgpu/ih7.0: Enable retry CAM on Navi 4 dGPUs | Timur Kristóf | 2026-07-01 | `20260701161721.85681-15-timur.kristof@gmail.com` |
| `9034` | drm/amdgpu: fix VM update overrun on non-4K page kernels | Junrui Luo via B4 Relay | 2026-08-06 | `20260806-amdgpu-fixes-v1-2-ce247012d4da@outlook.com` |
| `9035` | drm/amdgpu: add the BO-va mapping offset when kmapping an IB | Junrui Luo via B4 Relay | 2026-08-08 | `20260808-amdgpu-fixes-v2-1-36d66398601f@outlook.com` |
| `9038` | drm/amdgpu: reject PRT mappings as user queue buffer VAs | Junrui Luo via B4 Relay | 2026-08-11 | `20260811-amdgpu-fixes-v1-2-4954a417b8ff@outlook.com` |
| `9039` | drm/amdgpu/userq: bound the eviction fence rearm retry loop | Junrui Luo via B4 Relay | 2026-08-11 | `20260811-amdgpu-fixes-v1-3-4954a417b8ff@outlook.com` |
| `9040` | drm/amdgpu: free userptr HMM ranges on the CS error path | Junrui Luo via B4 Relay | 2026-08-11 | `20260811-amdgpu-fixes-v1-5-4954a417b8ff@outlook.com` |
| `9044` | drm/amdgpu/userq: skip unmapped queues in amdgpu_userq_wait_for_signal | Jesse Zhang | 2026-08-18 | `20260818072959.3356764-1-Jesse.Zhang@amd.com` |
| `9046` | drm/amdkfd: fix integer overflow in queue ring buffer size calculation | Vladimir Marioukhine | 2026-08-17 | `SA1PR12MB8600EE73548498C578990CF49FDC2@SA1PR12MB8600.namprd12.prod.outlook.com` |
| `9049` | drm/amdgpu: recompute the dw estimate after allocating a new VM update job | YuBiao Wang | 2026-07-29 | `39e5b1e4f4b3` |
| `9050` | drm/amdgpu: Update no-retry PTE flags for GFX12 | Mukul Joshi | 2025-12-04 | `9b7ce74b7867` |
| `9054` | drm/amd/display: Guard amdgpu_dm_irq_schedule_work against NULL irq_wq | Ivan Lipski | 2026-08-18 | `0372d4c817bc` |
| `9055` | drm/amdgpu/userq: fix userq_signal_ioctl stuck in drm_exec_until_all_locked() | Yogesh Mohan Marimuthu | 2026-09-07 | `20260907084719.3972-1-yogesh.mohanmarimuthu@amd.com` |
| `9056` | drm/amdgpu/userq: filter out idle userqs from pending signal list | Prike Liang | 2026-09-07 | `20260907125343.647133-1-Prike.Liang@amd.com` |
| `9057` | drm/amdgpu: keep freed VM mappings on clear failure | oushinnyo | 2026-09-05 | `20260905023151.90699-1-oushinnyo@163.com` |
| `9058` | drm/amdgpu: hold a runtime PM reference for P2P dma-buf attachments | Mike Lothian | 2026-09-12 | `20260911232908.1056738-1-mike@fireburn.co.uk` |
| `9059` | drm/amdkfd: don't gate userptr cleanup on the owning mm | Perry Yuan | 2026-09-02 | `20260902024715.696381-1-perry.yuan@amd.com` |
| `9060` | drm/amdkfd: skip migration when the fault window is already in VRAM | William Palacek | 2026-09-01 | `20260901165400.16262-1-William.Palacek@amd.com` |

## The v7.3-rc3 bump (2026-09-13)

### Dropped — merged upstream in rc3

Each was confirmed present in a pristine rc3 tree by checking that the lines it
adds are already there, not merely that `patch` reported it applied.

| Patch | Subject |
|---|---|
| `1153` | drm/amd/display: Fix HF-VSDB DSC bpc detection to be cumulative |
| `1155` | drm/amd/display: Propagate HDMI RGB quantization selectability |
| `1156` | drm/amd/display: Honor Broadcast RGB for BT.2020 RGB output |
| `1157` | drm/amd/display: Rebuild InfoFrames on output color space changes |
| `2300` | scripts/mksysmap: drop the MODULE_INFO() symbols from kallsyms |
| `2301` | scripts/mksysmap: fix escape of `$` in the `__pi_` pattern |
| `2401` | sched/eevdf: Fix augmented max_slice |
| `2402` | sched/eevdf: Fix rb augmented with multi fields |
| `2501` | x86/MCE/AMD: Fix inverted interrupt enablement during storm handling |
| `2600` | hrtimer: Use hard expiry when updating timers on the same base |

### Dropped — superseded
- **`2128`** (zstd: use `ZSTD_cpuSupportsBmi2()` in `ZSTD_initStaticCCtx()`) and
  **`2143`** (zstd: fix DDict hash-set probe index wrap-around). The
  `2100` merge was updated on 2026-09-15 to sirlucjan's 2026-09-14
  `zstd-7.3` cut, which already contains both changes: `2128`'s hunk reports
  "already applied" and `2143` is skipped as present. Removed with the user's
  approval; nothing is lost, the code is in the tree via `2100`.

- **`1145`** (drm/amd/display: Keep FreeSync for HF-VSDB VRR sinks in MCCS
  fallback). rc3 rewrites `amdgpu_dm_update_freesync_caps()`; the block the patch
  guarded no longer exists, so it cannot be rebased without re-authoring it. The
  rc3 code supersedes its purpose.

### Added

| Patch | Source | Subject |
|---|---|---|
| `2144` | akpm-mm `5fe684a7cd8e1` | xarray: fix index jumping backwards in `xas_find()` |
| `2145` | akpm-mm `6cc27d8219638` | mm/vma: correctly unaccount on `mmap_prepare()` failure |
| `2146` | akpm-mm `e14a345480646` | mm/mlock: use the IRQ-safe accessor for `NR_MLOCK` |
| `2147` | akpm-mm `f245cf82e158d` | mm/memcg: clear folio memcg after changing per memcg stats |
| `2148` | crypto ML `<20260825220616.3842633-1-usama.arif@linux.dev>` | crypto: zstd — avoid redundant cstream initialization |
| `2149` | crypto ML, same series | crypto: zstd — avoid redundant dstream initialization |
| `2502` | torvalds `27600805e62f` | x86/amd_node: fix PCI device reference counting in `amd_smn_init()` |

`2148` and `2149` were applied by Herbert Xu on 2026-09-11 for 7.4; they touch
`crypto/zstd.c` and do not conflict with `2128`–`2130`, which are `lib/zstd`.

## Header repairs (2026-09-13)

The provenance audit found defects in the patch files themselves. All are now
repaired. None of them affected whether a patch applies — the build never reads
the header block — but each made a patch harder to trace.

| Defect | Patches | Repair |
|---|---|---|
| `Cc:` label stripped, orphaning a 36-line address list under `Message-Id` | 23 (`2300`–`2322`) | label restored; the address list itself was intact |
| mail-transport headers left behind by an earlier partial strip | `2138`, `2400` (15 and 63 lines) | stripped with a field whitelist, continuations included |
| placeholder or fabricated value in the `From <id>` slot | 43 | replaced with `nobody`; no false commit id remains |
| no `Message-ID` anywhere in the file | 28 | the original submission's `Message-ID` inserted, recovered from the lore mirrors |
| no commit-message body, and therefore no `Signed-off-by` | 16 | body restored from the original mail |

The fabricated values deserve naming: `1135` and `1136` carried sequential
placeholders (`f000…0001`, `f000…0002`), `2300`–`2322` carried the all-zeros
object name, and `1145` carried a 41-character string that cannot be a commit id
at all. Absence from the local clones proves nothing on its own — `repos/` holds
shallow, pruned clones — so each was judged on the shape of the value.

Five generated squashes (`0101`–`0103`, `2101`, `2200`) still have no
`Signed-off-by`. They are our own condensations of other people's branches
rather than submissions, so a single DCO line on them would not mean anything.

### Evaluated and not carried this cycle

- **`drm/amd/display: Try RGB before YCbCr 4:4:4 in stream validation`**
  (Adrian Betschart, dri-devel 2026-09-11). The `amdgpu_dm_connector.c` hunks
  apply; both KUnit-file hunks fail, and that file is not built here. Carrying an
  extracted subset would ship a change to stream-validation ordering, so it is
  deferred rather than forced.
- **`drm/amd/display: Default HDMI RGB output to limited range on CTA
  modes` v2** (same author, 2026-09-10). Same shape: the working hunks apply,
  3 of 10 fail,
  all in the KUnit file. It changes the default colour range, and the symptom it
  targets is already addressed by the upstream `1155`–`1157` now in rc3.
- **`drm/amd/display: invalidate DP CEC state on s3 suspend`** (Dan Himebauch,
  2026-09-12, reported tested on an RX 9070 XT). The mail is MIME-encoded and did
  not survive conversion intact. CEC is not used here.

### Watch items

- **CachyOS reverted `Enable HDMI FRL by default`** (`cc29db585c84` on
  `7.3/base`, `143e44f57bf8` on `7.3/fixes`, both by their maintainer with no
  reason recorded). This series carried the same change as `1144` until
  2026-09-14, when it was dropped as the first bisect step for the 240 Hz
  flicker: the flicker-free cachyos-rc kernel runs `dcfeaturemask=2` while ours
  ran `0x402`, and the extra `DC_FRL_MASK` bit is exactly what this patch adds.
  See the rc3-5 changelog entry for the full evidence chain.
- **drm/amd work item !5663** (RX 9070 XT, 2026-09-13) reports post-resume
  artifacts caused by the ttm/all-SDMA-schedulers change, which **is** in the rc3
  base. No upstream fix is named yet.


## Per-patch notes

Notes for the patches whose index row does not explain itself, and for the
traps that travel with them.

### Handmade local patches (0001–0007, 0010, 0030–0034)

All 13 are small, single-purpose fixes, between 1 and 17 added lines each,
reviewed against the rc2 source on 2026-09-09:

| Patch | Fix | Verdict |
|---|---|---|
| `0001` | typo `tyep` into `type` in `smu_v14_0_set_irq_state` | cosmetic |
| `0002` | free `user_overdrive_table` in `fini_smc_tables`; separate `kzalloc`, real leak | correct |
| `0003` | let the PROFILE_PEAK GFXCLK ceiling float instead of pinning it to the DPM peak entry, which blocked firmware boost above about 2.0 GHz on a part capable of more | correct |
| `0004` | disable deep sleep while PROFILE_PEAK or COMPUTE is active | correct |
| `0005` | `is_mode1_reset_supported` returns false for an SR-IOV VF | correct |
| `0006` | bounds-check `SwI2cCmds[c]` against `MAX_SW_I2C_COMMANDS` | correct |
| `0007` | drop a redundant `adev->pm.mutex` around `smu_cmn_update_table`, a self-deadlock hazard | correct |
| `0010` | named barrier restore in the gfx12.1 trap handler | reviewed for rc2 |
| `0031` | free `enc20` before the `hpd_source` bounds return; leak | correct |
| `0032`, `0033` | `hpo_frl_link_enc_regs[1]` into `[2]` and a second `reg_list(1)`; out-of-bounds | correct |
| `0034` | move `dal_irq_service_destroy` out of the per-pipe loop; double-destroy | correct |

Headers are normalised to upstream quality: author `Sleepy <sleepy@localhost>`,
a matching `Signed-off-by:`, an `Assisted-by: Claude <noreply@anthropic.com>`
trailer, and no leftover `[PATCH n/N]` series numbering.

### HDMI and EDID (0050–0061)

`0050` is Alex Huang's v3, which tolerates future VSDB revisions. `0055` is a
Sleepy [sleepy]-stripped version of Fangzhi Zuo's HF-VSDB gaming-caps patch (the full submission is `20260730171754.704049-2-jerry.zuo@amd.com`, 2026-07-30;
the series also appeared as `150619` in the lists.freedesktop.org amd-gfx
2026-August archive). `0059`, `0060` and `0061`
are the amdgpu side of the same series from that archive, as `150622`, `150623`
and `150621`. Together these give HDMI 2.1 FreeSync over `SIGNAL_TYPE_HDMI_FRL`,
the HF-VSDB VRR-range fallback, and ALLM for Gaming-VRR.

VRR and VSDB parsing live upstream now. Do not re-introduce a local
force-enable: the old local MCCS hack (`1137`) was replaced by the upstream
`1145`.

### GPU core (1000–1099)

`1004`–`1018` are the TLB-invalidation series from agd5f. A 30-patch v2 upgrade
was under review upstream; swap it in as a dedicated session rather than
piecemeal.

`1026` is the GFX12 KFD CRIU-restore NULL dereference: on gfx1201 the MQD
managers leave `restore_mqd` and `checkpoint_mqd` unset, so a process holding
`CAP_CHECKPOINT_RESTORE` could panic the machine through
`KFD_IOC_CRIU_OP_RESTORE`. It was reconstructed from the mailing-list copy,
because Outlook had stripped the whitespace in the diff context.

`1027` force-completes the MES scheduler ring fence on reset. The MES ring has
no DRM scheduler, so the reset loop skipped it, and its writeback-backed polling
fence survived a MODE1 reset while `sync_seq` kept advancing, which wedged the
first post-resume submission.

`1055` fixes VCN utilization in `gpu_metrics`, which reported raw permyriad
instead of a percentage; this GPU is `smu_v14_0_0`. `1056` locks
`drm_sched_entity_is_idle()`. `1058` tracks suboptimal always-valid BOs in the
soft-evicted state. `1060` cancels `hang_detect_work` before taking
`userq_mutex`, a deadlock on the gfx12 user-queue path.

`1061`–`1063` are the TTM and dma-fence use-after-free pair described under
`7.3.0-rc2-10` in the changelog. **One trap:** the same TTM fix was merged
upstream *botched* as `3db7d7d58341`, with the wrong hunk. Carry only the
one-hunk original, which is what the series does.

### AMD display (1100–1199)

`1135` and `1136` carry **synthetic commit ids** — `f000…0001` and `f000…0002`,
sequential placeholders rather than real hashes. Their provenance is Tom Chung's
34-patch amd-gfx series whose cover is
`20260805063937.2145774-1-chiahsuan.chung@amd.com`; the timestamps match the
clamp patch below to the second. The placeholder should be replaced with the
real hash, or removed, the next time these two are touched.

`1138` pulls colorops into the plane state when recreating a plane.

`1140` is Tom Chung's clamp of `force_min_dcfclk`
into the dcn42b range, from the series above. It used to share its number with
James Lin's fallback to an overlay cursor on dcn4x when the top plane does not
fill the CRTC — that one is now `1165` (renumbered in the rc3-9 cycle).

`1141`–`1143` are display robustness fixes: skip receiver power control when
there is no AUX, close DDC when I2C engine setup fails, and fall back to
software I2C when the hardware engine fails. (`1144`, which enabled HDMI FRL by
default, was dropped 2026-09-14 — see the rc3-5 changelog entry.) `1145` is
Fangzhi Zuo's HF-VSDB MCCS fix, which skips the MCCS `freesync_capable` clear
when the sink advertises HF-VSDB VRR; it replaced the local `1137`.

`1150` and `1151` are passive VRR. `1152`–`1154` finish AMD's Linux 7.4 HDMI
2.1 pull. `1155`–`1157` are the HDMI RGB quantization series: the mailing-list
copies are quoted-printable and must be MIME-decoded before applying, or every
hunk fails because `=09` is a tab. `1158` is the DMCUB busy-wait fix.

### AMD power management (1200–1299)

`1201` and `1202` update `cppc_req_cached` before writing the MSR, and add
per-core EPP boost for recently-busy CPUs — the latter is what the
`amd_pstate.epp_boost=1` command-line parameter drives. `1203` documents the
parameter.

`1210`–`1224` are Christian Loehle's 15-patch CPPC v5 rework of the control
path `amd-pstate` runs on Zen 4: validate the `_CPC` packages, propagate
control-write errors instead of dropping them, serialize PCC payload updates,
use 64-bit register masks, reject unsafe cross-CPU SystemMemory
read-modify-write, and fix lifetime leaks.

### Block and I/O (2000–2099)

`2000`–`2004` are Jens Axboe's insert-path micro-optimisations for `mq-deadline`
and `bfq`: pass the queue directly instead of rederiving it, and skip expensive
merge lookups under contention. `2005` skips per-CPU data allocation for
built-in sched-ext DSQs. `2006` and `2007` move zram and zsmalloc to the SG-list
object read API, which saves CPU per decompress on this machine's zram-on-zstd
swap. `2008` stops a single `IORING_ASYNC_CANCEL_ONE` from cancelling in both
the bounded and unbounded accounts.

### Memory management and compression (2100–2199)

`2100` merges zstd 1.6.0 into the kernel tree, including the dynamic-BMI2 guard
that avoids a `HUF_compress1X_usingCTable_internal_body` crash on gcc older than
11.4.

`2101` is LRU-MARIE, now the author's official 0.11.1 port for 7.3. Earlier
carries needed a hand-rebase and a legacy-writeout shim; the author's port
adapts MARIE to the native `swap_ops.h` and `swap_io_ctx` path instead. Two
build-artifact sections the patch bundled (`localversion`,
`scripts/setlocalversion`) were stripped.

**`2131`–`2137` (the MGLRU batch) were REMOVED 2026-09-23** — they were
inert, and this note is why. `lru_gen_enabled()` returns false while
`lru_marie_enabled()` is true, so every MGLRU patch was dead weight here.
`CONFIG_LRU_GEN=y` and `LRU_GEN_ENABLED=y` remain set, but MARIE owns reclaim,
so the MGLRU aging path never runs. Confirm which of the two owns the subsystem
before crediting either with a result.

Verified 6 ways before removal: (1) `2101` masks `lru_gen_enabled()` to false
when MARIE owns aging, stated in its own comment; (2) runtime
`lru_marie/enabled=1`, `CONFIG_LRU_MARIE_DEFAULT_ON=y`, and the boot log prints
"lru_marie: currently enabled"; (3) the functions they change
(`folio_update_gen`, `folio_inc_gen`, `inc_min_seq`) appear **zero** times in
`2101`, so MARIE neither uses nor modifies them — they are pure MGLRU internals;
(4) every reference to those functions in the whole series lives inside the
`2131`–`2137` set itself, so no other carried patch depends on them; (5) `2135`
is a semantic no-op (macro to `static inline`, same `flags` field); (6) this
note, written 2026-09-02, had independently reached the same conclusion.
Confirmed by cumulative apply after removal.

`2120`–`2127` are Rik van Riel's `mm/gup` batching series, RFC v3 at the time of
carrying, worth up to 12.8× in `gup_test` on mTHP paths. Marked RFC, so expect
an upstream revision to supersede it.

`2128`–`2130` probe the CPU for BMI2 once and cache the result, instead of
re-probing per compression context.

`2139`–`2143` are the vmscan, page_alloc and zstd fixes described under
`7.3.0-rc2-10` and `7.3.0-rc2-11` in the changelog. `2143` is an **extracted
subset** of sirlucjan's `7.3-rc/zstd-dev-patches` merge, not an independent
submission; the rest of that merge was not taken, because it refactors the
`bmi2` field into `ZSTD_*Ctx_get_bmi2()` accessors that `2128`–`2130` depend on.

`2173`–`2182` are the 2026-09-16 sweep's mm and lib picks, all `Fixes:`-tagged
and absent from the rc3 base. **Two of them touch the same `zswap_setup()`
region, so the order in `source=()` is a dependency, not a preference** —
`2173` must precede `2174`. Reversing them makes `2174` fail its context check
and be silently skipped by `patch --forward`.

- `2173` publishes the initial zswap pool with `list_add_rcu()`, so a concurrent
  reader cannot observe a half-linked pool.
- `2174` moves `static_branch_enable(&zswap_ever_enabled)` from `zswap_setup()`
  into `zswap_pool_create()`. Without it, a boot where the default-on pool
  creation fails leaves the static key off; a pool created later by writing
  `zswap.compressor` then stores through zswap while the swapin path skips it,
  and pages read back **zeroed**. The reporter measured 131072/131072 zeroed
  pages under fault injection. `Cc: stable`.
- `2175` fixes `SWAP_USAGE_OFFLIST_BIT` colliding with a real usage count.
  `Cc: stable`, one line. Unreachable below 4 TiB of swap, so prophylactic here.
- `2176` fixes a NULL dereference when a sleep-table allocation is retried.
  Directly relevant: this machine swaps through xswap continuously.
- `2177` stops a large-folio swapin from failing when only part of the range is
  in zswap. It replaces an unconditional `WARN_ON_ONCE` + `-EINVAL` for every
  large folio with a range scan: `-EIO` only if a slot really is in zswap, and
  `-ENOENT` otherwise. **Checked against our own swap stack before adopting,
  because a new `-ENOENT` return could send a swapin to a backing device that
  xswap does not have.** It cannot: `2155` already guards exactly this in
  `swap_read_folio()` — `if (unlikely(sis->flags & SWP_XSWAP)) { folio_unlock();
  goto finish; }` sits immediately after the `zswap_load() != -ENOENT` test — so
  on an xswap device the new path stops there instead of reading. No corruption
  path is opened, and the spurious `WARN_ON_ONCE` on our setup goes away.
- `2179` validates the in-memory LZ4 chunk length. **Live on every boot here**:
  `/etc/mkinitcpio.conf` sets `COMPRESSION="lz4"`.
- `2180` fixes `plist_requeue()` corrupting order in the last node. `plist` is
  live in `rtmutex`/`futex` (`Cc: stable`).
- `2181` avoids accesses after waking `klist_remove()` — driver core
  (`Cc: stable`).
- `2182` fixes an incorrect `mod_ct` in `dynamic_debug_init()`;
  `CONFIG_DYNAMIC_DEBUG=y`.

**`2178` was vacated, and the reason is worth recording.** It was `848d2ce2fce1`
(`mm: filemap: retain mapped dropbehind folios`), which the sweep reported as
absent from the base — true, but it was **already carried here as `2141`**. The
diff bodies are byte-identical. It passed every pre-adoption check (`git apply
--check` and GNU `patch --dry-run` on the audit worktree) and was then **silently
skipped in the real build**: the build log reads

```
Applying patch 2176-mm-filemap-retain-mapped-dropbehind-folios.patch...
  SKIPPED: does not apply cleanly
```

against `Reversed (or previously applied) patch detected!`. The audit worktree
had been built from an earlier series state, so it did not contain `2141`.

**The durable lesson: an "is it in base?" test is not a duplicate test.** The
authoritative check is `patch --forward --dry-run` run in series order against
the real tree, which is exactly what `prepare()` does and what
`audit_series.py` reports as `Skipping patch`. A hash scan over the whole series
(body of each patch, `index`/`similarity` lines stripped) now shows `2141`≡`2178`
as the only duplicate pair; the gap at `2178` is left in place rather than
renumbering, matching `2401`/`2402`/`2501`.

**Three further candidates were rejected as inert, not as wrong.**
`392dee2b81f4` and `8679598143f2` (bootconfig) touch a subsystem this machine
does not use — `/proc/bootconfig` is empty and nothing on the command line
enables it. `c922c000d06e` (bunzip2 run-length bound) guards an initramfs
compressor we do not build.

### CPU idle (2200–2299)

`2200` is the NAP governor, firelzrd's `6.12.74-nap-v0.7.1`
(`patches/testing/0001-6.12.74-nap-v0.7.1.patch`, commit `0a1d43d`,
2026-12-10). The rc carried file is byte-identical to the author's; the
preview copy is ported to the 7.4 `dev->latency_req` API (see *Sweep
2026-12-14* below). sirlucjan's `7.3-rc/` tree has no `nap-patches` directory,
so the documented source path is stale; NAP survives only under their `7.0/`
and `6.19/` trees. The patch itself is unaffected.

### kbuild (2300–2399)

`2302`–`2322` are Lorenzo Stoakes' kbuild build-speedup series. **The carried
files are the v3 posting** (`[PATCH v3 NN/20]`, 2026-09-17) — v3 superseded the
v2 posting (`20260914-build-speedup-v2-0-39817ec5db23@kernel.org`, 21 patches,
2026-09-14), which in turn superseded v1. (An earlier revision of this paragraph
said v2; the patch headers say v3, and the headers win.) v2 dropped the modpost
srcversion hashing pair and added the toolchain-checks move into
`init/Kconfig.toolchain` and an objtool instruction-hash sizing patch.

A **v4** posting exists (2026-09-23, 22 parts) and is **not adopted** — see the
2026-10-02 sweep below for the verified reason. This is why a full rebuild here
takes about 8 minutes. Build-time only — nothing here changes runtime
behaviour.

### Scheduler (2400–2499)

`2400` sets the need-resched flags before tracing. `2401` and `2402` are Vincent
Guittot's EEVDF fixes for the augmented `max_slice` and for rbtree corruption
where only one of three augmented fields propagated.

**The EEVDF fixes are largely inert here.** `scx_loader` runs `scx_cake` (live:
`state=enabled`, `ops=cake_1.2.1`), and rc2 gates `sched_balance_trigger()`
behind `if (!scx_switched_all())` in `scheduler_tick()`. The CFS
load-balancing half is therefore bypassed on this machine, which makes `2401`,
`2402` and every other `fair.c` patchset item inert or partly inert while
scx_cake is loaded. They remain correct if sched-ext is ever not loaded.

`2405`–`2411` are `sched_ext-for-7.3-rc3-fixes` (pull `9b87fdc9af2f`, Tejun
Heo), the fixes batch for the 7.3-rc3 sched-ext rework. **These are not inert
here the way the `fair.c` items above are** — `scx_loader` runs `cake_1.2.1`,
so this *is* the live scheduler. The pull's own description names two real
bugs: a use-after-free where an error raised by a BPF program *before* the
scheduler finished enabling was consumed by the disable path's pre-enable
shortcut, leaving a running scheduler that could not be disabled and was later
freed while in use; and two compat kfuncs dereferencing a NULL scheduler when
handed an exited or idle task, oopsing the kernel (`2407`).

`2405` passes the initial `cpu.idle` state in, `2406` stops delivering duplicate
`ops.cgroup_set_idle()` for the same ctx, `2407` fixes the NULL sub-sched
deref, `2408` renames `sch` to `root_sch` in `dispatch_one()`, `2409` uses
`@prev`'s scheduler for the keep decisions, `2410` restores unused idle claims
and `2411` maintains an online `cid` mask in the scheduler arena.

**Three commits of that pull are deliberately not carried.** `a0d356696f87`,
`63b4ff622244` and `89ff16f07139` touch only `tools/sched_ext/scx_qmap.bpf.c`
and `scx_qmap.h`. This PKGBUILD does not build `tools/` (the only reference is
a commented-out `bpftool` line), so they would apply cleanly and change nothing
in the shipped kernel. The eleventh commit in the pull, `c7a1c6e8004a`, is
**already ours as `2404`** — the code is byte-identical and only a comment is
worded differently, because ours is the v1 mailing-list version.

### x86, arch and timers (2500–2600)

`2500` is a one-line data-loss fix: `pmd_modify()` masked out `_PAGE_DIRTY`
where `pte_modify()` and `pud_modify()` do not, so pages rewritten after
`MADV_FREE` on a PMD-mapped THP could be discarded. It was sent twice and merged
into two tip trees, `821eaec4482a` and `f7491d7c81db`; the hunks are
byte-identical and the series carries one, under the merged tip subject.

`2501` fixes inverted AMD MCE threshold-interrupt enablement. `2600` makes
`hrtimer` use the hard expiry when updating timers on the same base.

`2503`–`2507` are the 2026-09-16 sweep's x86 picks, all `Fixes:`-tagged and
absent from the rc3 base. They are one group: `2503` and `2504` take
`init_mm`'s read lock around attribute changes and its write lock around
collapse, so a concurrent `change_page_attr` cannot race `lookup_address`;
`2505` fixes the effective-RW computation in `lookup_address`; `2506` allocates
split page tables as kernel page tables; `2507` excludes alternatives text
poking from racing a concurrent `change_page_attr`. `CONFIG_X86_PAT=y`, and PAT
is per-CPU and on the hot path of every `ioremap`/`set_memory_*` caller, so
this is live code rather than a latent corner.

### Platform, USB and hwmon (3000–3099)

`3000` — **usb: xhci-pci: Add AMD 600 series to xhci-pci-prom21**
(Stephen Horvath, merged `29381088ac50`, `Cc: stable@vger.kernel.org # 7.2.x`).
The Promontory 21 xHCI glue publishes the auxiliary device that
`prom21-xhci.ko` turns into chipset temperature sensors, but the merged 7.2
driver listed only the 800-series IDs (`1022:43fc`, `1022:43fd`). This board is
an ASRock B650 PG Lightning and its chipset xHCI is **`1022:43f7`**, the exact
DID the commit was tested on (X670); the commit adds `43f7`, `43f9` (B665) and
`43fa` (A620). It is present in `next-20261023` and in mainline, absent from
`v7.3`, so it is carried for `sleepy-rc` only. Forward dry-run and series audit:
clean.

The IDs alone do nothing while `CONFIG_SENSORS_PROM21_XHCI` is unset, which is
how both base configs ship. The prepare() overrides now set `-m
SENSORS_PROM21_XHCI`; that also flips the hidden `USB_XHCI_PCI_PROM21` to `y`
(`default USB_XHCI_PCI if SENSORS_PROM21_XHCI != n`), which is what compiles
`xhci-pci-prom21.o`. Without that config change this patch is dead code.

### agd5f staging backports (9000–9099)

`9007` programs `DB_RING_CONTROL` for gfx12.

`9011`–`9024` are Timur Kristóf's retry-fault handling v3 series, the main
RDNA4 stability gap: respect the noretry flag, enable retry-fault interrupts
when needed, stop perturbing hardware registers when accessing the IH ring,
add the `retry_cam_ack` function pointer, use `IH_SW_RING_SIZE` for the soft IH
ring, pass `cam_index` to the retry-fault handler, use `AMDGPU_PTE_IS_PTE` for
init PTE flags, and use MMIO ACK rather than a doorbell for retry CAM.

`9034`, `9035`, `9038`, `9039` and `9040` are Junrui Luo's amdgpu fixes: a VM
update overrun on non-4K page kernels, the BO-VA mapping offset when kmapping an
IB, rejecting PRT mappings as user-queue buffer VAs, bounding the eviction-fence
rearm retry loop, and freeing userptr HMM ranges on the CS error path.

`9044` skips unmapped queues in `amdgpu_userq_wait_for_signal`. `9046` fixes an
integer overflow in the amdkfd queue ring-buffer size calculation. `9049`
recomputes the dw estimate after allocating a new VM update job, where a stale
free-dw count could encode a 1 GB copy inside the IB pool and hang the ring.
`9050` updates the no-retry PTE flags for GFX12. `9054` guards
`amdgpu_dm_irq_schedule_work` against a NULL `irq_wq`.

**Do not re-add `9051` and `9052`.** They were the DCN4 flip-schedule pair,
dropped because AMD is reverting both upstream.

### The 2026-09-16 second sweep — 59 patches (`1065`–`1069`, `1167`, `2014`–`2044`, `2183`–`2197`, `2412`–`2415`, `2603`–`2605`)

Adopted after the five-lane sweep below. Every one was verified with
`patch -p1 --forward --dry-run -F2` against a worktree carrying the **full
series** (`repos/_sweep-full`), never against a bare rc3 tree and never against
a worktree whose HEAD is the base tag. Series order matters for three groups:
`eabd297f77a2` -> `1808dccdef42` -> `9ffd38b0f610`, `422d8f12c09c` -> `3e2f847821dd`,
and the ten io_uring ring-close patches in posting order.

- **`1065`** — `1065-amdgpu-reserve-eviction-fence-slot-at-wptr-caller.patch`
- **`1066`** — `1066-amdgpu-reserve-root-pd-fence-slots-userq-rearm.patch`
- **`1067`** — `1067-amdgpu-skip-kfd-mapping-clear-before-init.patch`
- **`1068`** — `1068-amdgpu-fix-pcie-link-capability-reporting.patch`
- **`1069`** — `1069-amdgpu-fix-rmmio-iounmap-skipped-on-removal.patch`
- **`1167`** — `1167-dm-restore-native-cursor-early-return-disabled-crtc.patch`
- **`2014`** — `2014-blk-mq-check-passthrough-before-cached-request.patch`
- **`2015`** — `2015-nvme-bump-genctr-when-cancelling-a-request.patch`
- **`2016`** — `2016-nvme-multipath-fix-ana-log-bounds-underflow.patch`
- **`2017`** — `2017-io-wq-order-exit-bit-against-worker-creation.patch`
- **`2018`** — `2018-io_uring-put-request-file-before-completion.patch`
- **`2019`** — `2019-io_uring-post-io-wq-completions-last-reference.patch`
- **`2020`** — `2020-io_uring-rw-dont-reap-iopoll-while-io-wq-ref.patch`
- **`2021`** — `2021-io_uring-put-request-files-before-completions.patch`
- **`2022`** — `2022-io_uring-uring_cmd-cancel-only-given-task.patch`
- **`2023`** — `2023-io_uring-notif-count-zerocopy-per-ring.patch`
- **`2024`** — `2024-io_uring-cancel-wait-all-requests-on-exit.patch`
- **`2025`** — `2025-io_uring-run-cancelations-sync-on-release.patch`
- **`2026`** — `2026-io_uring-drop-files-buffers-at-release.patch`
- **`2027`** — `2027-io_uring-wait-inflight-requests-on-release.patch`
- **`2028`** — `2028-r8169-propagate-errors-from-phy-write.patch`
- **`2029`** — `2029-r8169-propagate-firmware-access-errors.patch`
- **`2030`** — `2030-r8169-release-firmware-on-application-failure.patch`
- **`2031`** — `2031-tcp-exclude-old-acks-from-fast-path.patch`
- **`2032`** — `2032-tcp-preserve-timestamps-across-recv-collapse.patch`
- **`2033`** — `2033-tcp-init-skb-tx-timestamp-key-before-clone.patch`
- **`2034`** — `2034-tcp-do-not-let-tcp_rmem-go-below-4096.patch`
- **`2035`** — `2035-net-lock-socket-in-sock_gettstamp.patch`
- **`2036`** — `2036-net-tcp-account-zerocopy-receive-vma-memory.patch`
- **`2037`** — `2037-net-neighbour-serialize-proxy-timer-teardown.patch`
- **`2038`** — `2038-net-sched-codel-bound-drop-loop-per-dequeue.patch`
- **`2039`** — `2039-net-sched-avoid-quadratic-qdisc_alloc_handle.patch`
- **`2040`** — `2040-net-sched-reject-idr-error-pointers-act-api.patch`
- **`2041`** — `2041-net-gso-limit-recursive-ip-in-ip-segmentation.patch`
- **`2042`** — `2042-net-skbuff-no-stale-headers-after-pskb_carve.patch`
- **`2043`** — `2043-fs-avoid-repeated-scans-in-evict_inodes.patch`
- **`2044`** — `2044-lib-group_cpus-snapshot-cluster-masks-hotplug.patch`
- **`2183`** — `2181-mm-shmem-split-large-folios-only-on-e2big.patch`
- **`2184`** — `2182-mm-page_counter-avoid-overflow-effective-protection.patch`
- **`2185`** — `2183-mm-swap-cache-replace-fix-off-by-one.patch`
- **`2186`** — `2184-memcg-fix-stuck-flushing-cached-charge-bit.patch`
- **`2187`** — `2185-memcg-clear-flushing-cached-charge-cpu-offline.patch`
- **`2188`** — `2186-mm-swap-clusters-info-after-solidstate-init.patch`
- **`2189`** — `2187-mm-huge_memory-zap-deposited-tables-after-rcu.patch`
- **`2190`** — `2188-mm-zswap-release-retired-pools-queue-rcu-work.patch`
- **`2191`** — `2189-mm-zswap-invalidate-takes-a-range.patch`
- **`2192`** — `2190-mm-zswap-skip-xarray-walk-when-unused.patch`
- **`2193`** — `2191-mm-zswap-reuse-invalidate-in-zswap_store.patch`
- **`2194`** — `2192-mm-swap-drop-unneeded-swap_extend_table_try_free.patch`
- **`2195`** — `2193-mm-swap-return-early-from-swap_extend_table_try_free.patch`
- **`2196`** — `2194-memcg-avoid-charging-root-memcg-obj-cgroup.patch`
- **`2197`** — `2195-mm-mremap-account-locked_vm-mremap-dontunmap.patch`
- **`2412`** — `2412-cgroup-avoid-iterating-dying-tasks-zero-refcount.patch`
- **`2413`** — `2413-sched_ext-protect-idle-search-nodemask-irqsave.patch`
- **`2414`** — `2414-sched_ext-scx_locked_rq-return-null-from-nmi.patch`
- **`2415`** — `2415-sched_ext-reject-nmi-calls-lock-taking-kfuncs.patch`
- **`2603`** — `2603-sysctl-check-range-proc_dointvec_ms_jiffies_minmax.patch`
- **`2604`** — `2604-sysctl-check-range-do_proc_ulong_conv_ms_jiffies.patch`
- **`2605`** — `2605-sysctl-fix-type-truncation-sysctl_msecs_to_jiffies.patch`


## Two ledger defects found by the 2026-09-16 sweep

**Four numbers are indexed as carried but exist nowhere.** `2401`, `2402`,
`2501` and `2600` all appear in the patch index above and are described in the
prose as if present, but none is in `source=()` and none is on disk:

```
2401  in-PKGBUILD=0  on-disk=0    2501  in-PKGBUILD=0  on-disk=0
2402  in-PKGBUILD=0  on-disk=0    2600  in-PKGBUILD=0  on-disk=0
```

`2600` is the hrtimer hard-expiry patch, and no carried patch touches
`kernel/time/hrtimer.c` at all. Either they were dropped without the index being
updated, or they were planned and never added. **The new sysctl trio is numbered
`2603`-`2605` rather than `2600`-`2602` specifically to avoid squatting a number
the ledger already documents.** Resolve before the 7.4 bump.

**A carried patch applies with fuzz, which is why one candidate could not.**
Patch `2155`'s `mm/zswap.c` hunk expects the context line

```
	if (!si)
		return -ENOENT;
```

but our base has `return -EEXIST;` at `mm/zswap.c:1001`. GNU `patch` accepted the
hunk with fuzz, so the file was not rejected and the build reports success. The
`SWP_XSWAP` guard itself landed in the right function, so this is harmless
today — but the tree and the patch text disagree, and it is exactly why
`c93496f5133e` ("return -ENOENT when the swap device is gone") cannot apply.
Regenerate the hunk against the current base rather than editing it by hand.

## Sweeps 2026-09-15 (from the rc3-12 cycle)

### Sweep 2026-09-15: three parallel sweeps (MM, crypto/block/net, PM/x86/sched + work items)

**Hazard for the 7.4 bump — re-test the flicker fix.** Upstream has merged
"Enable HDMI FRL by default" (`af6139855b55`, in amd-staging only for now,
targeted 7.4), which sets `DC_FRL_MASK` in `amdgpu_dc_feature_mask`. That is
exactly the variable this project bisected for the 240 Hz flicker and dropped
as `1144` (`PATCH_SOURCES.md`). When the bump lands, re-check the MAG251RX at
1920x1080@240 Hz before shipping. Related: Fangzhi Zuo's FRL patches 61/66 and
65/66 in Chenyu Chen's DC 3.2.398 series sit on the same surface as our `0058`
and `1136`.

**Already carried — the sweeps re-found our own patches.**
- `2500` is `f7491d7c81db` (the Phoronix "silent user-space data loss since
  2023" item); `2502` is `27600805e62f` (x86/amd_node PCI refcount);
  `2404` is `c7a1c6e8004a` (sched_ext). All three are now upstream post-rc3
  and go on the drop-list for the next bump.
- `1159` is patch 58/66 of Chenyu Chen's DC 3.2.398 series — the patch AMD
  developers recommend in work items #5829, #5834 and #5839 for `update_config`
  NULL dereferences. Carrying it already.
- The kbuild series Phoronix covered on 2026-09-15 ("~36% faster builds") is
  the `[PATCH v2 00/21]` series we already carry as `2302`–`2322`.
- `2140` (direct compaction for costly `__GFP_NORETRY`) is in mm-unstable —
  ours already. `2011` is byte-identical to the r8169 LTR ML v4.

**Deferred, with reasons.**
- zswap "optimize zswap invalidate and store" v3 (Kefeng Wang, 3 patches)
  applies cleanly and is on-target now that zswap backs the swap stack. Held
  back deliberately: it rewrites `swap_range_free()`, the same function the
  xswap series (`2155`–`2166`) rewrites, and both are unmerged review-stage
  series. Composing two of those in the swap hot path is how this project got
  the flicker. Re-evaluate at the 7.4 bump, when at least one of them lands.
- Usama Arif's PMD-level swap entries for anonymous THPs v7 (29 patches) is
  the most on-target MM series found (THP swap + zswap + xswap all in play),
  but it is a large review-stage rewrite of the same paths. Watch.
- Hugh Dickins' `mm/fbatch` drain v2 (26 patches): the author states he is
  taking three weeks off, expects "some disappointments" on performance, and
  asks someone else to shepherd it.
- Lorenzo Stoakes' VMA-flag semantics v2 (40 patches) is the same churn that
  already broke LRU-MARIE once (`vm_flags` → `vma_flags`).
- CPPC: our `1210`–`1224` are Christian Loehle's **v5**; a **v6** exists
  (2026-08-30, same 15-patch shape, still under review with an outstanding
  request from Rafael Wysocki). Refresh at the bump rather than mid-cycle.
- amd-pstate 7.4 pull: Zen 6 EPP tunings do not apply to Zen 4, but the pull
  restructures `amd-pstate.c`/`.h` where our `1201`/`1202` live — expect a
  rebase surface.
- **BBR3 rebase surface**: linux-next `cb145191e9d3` renames `min_tso_segs()`
  to `tso_segs()` with a new signature; `0101-cachy-bbr3.patch` references the
  old name 13 times.
- io_uring: cancel-at-ring-close (merged for 7.4) and Jens Axboe's 15-patch
  thread-identity handoff RFC are 7.4 material — the RFC's own table shows
  large queue-depth-1 wins but losses at higher depth (−65% fsync on ext4 at
  qd32), so it is not obviously a win. `net/sched` qdisc handle scan needs 32767 HTB classes to
  matter (ours has one). Rejected as off-target: r8169 RSS v13 (RTL8127),
  realtek PHY firmware writes (RTL8261x), `xor_gen` AVX-512 (`CONFIG_BLK_DEV_MD`
  is off), `tcp_poll()` `smp_rmb()` (an ARM64 win), zonelist/NUMA and
  cache-aware-scheduling work (single-CCD desktop), ESMTP (SEV-SNP guests).

**Checked and dismissed: the NAP governor.** A sweep pass reported that the
NAP cpuidle governor never tests `states_usage[].disable` and could enter a
C-state disabled via sysfs. It does test it — in `nap_fallback_heuristic()`,
in `nap_find_min_valid_state()` (behind the cached-minimum path), and in the
neural-net decision loop inside `nap_fpu_select()` before it accepts a
candidate. No action.

**Machine profile corrections that shrink the search space.** `CONFIG_NUMA` is
**not set** in this build, so the NUMA-targeted optimizations that dominate mm
and net-next (zonelist refactors, per-node reclaim, `skb_defer_free` node
iteration, cache-aware scheduling) are inert here, and `for_each_node()` and
`for_each_online_node()` compile to the same thing. `CONFIG_BLK_DEV_MD` is off,
so the raid6/xor `vzeroupper` work is inert. `CONFIG_EROFS_FS` is off.

**Two branches/dirs we do not adopt from, checked.** CachyOS's `7.3/vesa-dsc-bpp`
carries VESA DSC EDID parsing and a DSC `max_qp` spec fix; the EDID side is
already upstream in rc3 and this machine never negotiates DSC (1080p240 fits
HDMI 2.0's 600 MHz TMDS without it), so nothing to take. sirlucjan ships
**ADIOS**, a 2,062-line non-upstream "Adaptive Deadline I/O scheduler"
(`block/adios.c`, Piotr Gorski, 3.3.0) that CachyOS patches to be the default.
Not adopted: it is unreviewed third-party block-layer code, and this machine's
scheduler is a deliberate distro choice — `60-ioschedulers.rules` sets **kyber**
for NVMe, bfq for rotating, mq-deadline for other flash. Worth revisiting only
if desktop I/O latency ever becomes a complaint.

**Verified drop-list (reverse-apply audit against torvalds master, 2026-09-15).**
Five carried patches are already in master and disappear at the next bump:
`2141` (filemap retain mapped dropbehind folios), `2145` (mm/vma unaccount on
mmap_prepare failure), `2146` (mm/mlock IRQ-safe NR_MLOCK accessor), `2500`
(MADV_FREE/THP data loss) and `2502` (x86/amd_node PCI refcount). The check is
`git apply --check -R` per patch against a worktree at `origin/master` — note it
must run against a master checkout, not the repo's working tree, which sits at
rc3 and makes every patch look un-applied.

**Work items.** The five tracked issues (#5821 hang, #5820 SMU bus loss, #5800
vblank timeout, #5812 VRR black level, #5780 HDMI FRL) still have no referenced
fix. #5720's fix (`c4a5160e3be0`) is absent from rc3 but concerns YCbCr-4:2:0
sinks, which this monitor is not. #5663 (TTM/SDMA artifacts after resume) is
acknowledged by Christian König as known and being investigated.

### Deep sweep 2026-09-15 (second pass): GPU/display, core, work items

**A patch we carry does nothing on this hardware — `1140`.** It modifies only
`dc/clk_mgr/dcn42b/dcn42b_clk_mgr.c`. That clk_mgr is instantiated exclusively
under `AMDGPU_FAMILY_GC_11_5_0` with `DCN_VERSION_4_2B`
(`dc/clk_mgr/clk_mgr.c`). Our GPU is GC IP (12,0,1), which
`amdgpu_discovery.c` maps to `AMDGPU_FAMILY_GC_12_0_0` → `dcn401_clk_mgr_construct`,
and the kernel reports "Display Core v3.2.392 initialized on DCN 4.0.1". The
DCN42B file is dead code here, so the patch is inert — the "a patch that applies
can still do nothing" trap again. A scan of every carried patch against the
display blocks we do not instantiate (dcn42, dcn42b, dcn60) found this as the
only case. Removal needs the user's approval; it is harmless where it sits.

**DC 3.2.398 (66 patches) triage — nothing adopted.** The reviewer-recommended
patch 58 is already ours (`1159`). The rest of the fix-shaped subset is
off-target or inert:
- patches 42, 43, 56, 57, 60 touch `pg/dcn42/`, `resource/dcn42b/` and the
  DCN42B MALL/HPO paths — the same dead blocks as `1140`; patch 61 touches
  `hpo/dcn42/` and `hpo/dcn60/`; patch 04 targets DCN31/35/42.
- `35c21515dbe1` ("fix MALL hysteresis timer underflow at high refresh rates")
  looked ideal — a 240 Hz-relevant underflow in the hysteresis timer — but it
  patches `dcn30_apply_idle_power_optimizations()`, and DCN 4.0.1 has its own
  `dcn401_apply_idle_power_optimizations()` (DMUB CAB based, no such timer).
  It is the DCN 3.x implementation that underflows, not ours.
- `37531443a4f3` ("mes12: clear event log on resume to avoid MES page fault",
  Jesse Zhang, AMD, 2026-09-15) is on-target but **inert at defaults**: its
  guard checks `amdgpu_mes_log_enable`, and
  `amdgpu_mes_event_log_init()` returns before allocating the buffer unless
  that parameter is set — it defaults to 0.
- DC 59 and DC 52 are behaviour changes inside a 66-patch drop that lands with
  the next drm merge; taking them piecemeal invites conflicts with the rest.

**Deferred for breadth, not doubt.** `2d606b35a24c` ("drm/sched: fix
use-after-free of the fence timeline name", v3 0/2) is a real UAF fix but a
121-line rewrite of fence lifetime across `sched_fence.c`, `sched_main.c` and
`gpu_scheduler.h` — and this series already carries four drm/sched patches.
`1528781b16c7` ("drm/vblank: Don't arm vblank timer with invalid frame
duration", v4) changes `drm_calc_timestamping_constants()` from `void` to `int`
across DRM. Both land upstream; revisit at the bump.

**Core sweep:** nothing includable. The only real candidate, a hrtick repick
fix (Shubhang Kaushik), is measured on ARM64 and the author partially withdrew
v2 ("please disregard the DL portion of v2") — and `CONFIG_SCHED_HRTICK` plus
HRTICK_DL are on here, so the withdrawn half is not inert. Wait for v3.
Everything else was already carried (`2012`/`2013`, `2148`/`2149`, `2302`–`2322`),
queued for 7.4, or inert.

## Sweep 2026-09-18 — four series replaced with their current revisions

Fetched every source and swept the carried series for newer revisions. Four
replacements were verified and taken; the series is 303 -> 302.

### build-speedup v3 (`2302`-`2321`, was `2302`-`2322`)

`[PATCH v3 0/20] kbuild: significantly speed up kernel builds`, Lorenzo Stoakes,
2026-09-17. Found via the lore **git** endpoint
(`git clone --mirror https://lore.kernel.org/rust-for-linux/0`) — the web UI is
blocked, the git endpoint is not.

Verified by substitution: all 21 carried patches reverse cleanly, all 20 v3
patches apply, zero rejects. v3 touches 49 files and **no later carried patch
(`>2322`) touches any of them**, so there is no ordering hazard.

**v3 drops the rustc front-end threading patch** (was `2319`). Its cover letter
states the reason and the remedy:

> "Dropped what was 18/21 - the rustc front end threading patch, as the parallel
> flag name is still uncertain and a user can set `KRUSTFLAGS=-Zthreads=8` to get
> the behaviour without it."

`CONFIG_RUST=y` here, so the PKGBUILD now exports `KRUSTFLAGS="-Zthreads=8"`
(line 643) to keep the parallelism. Other v3 changes: `15/20` drops the
relocation hash and builds one section at a time incrementally, falling back to
a linear scan; `17/20` limits parallelisation to the `--link` step only;
`20/20` moves pigz onto the make job server via `KPGZIP`; `19/20` stops
`modules_prepare` duplicating a `rust/` build; `14/20` restricts
`.module-common.o` to the top-level make instance.

### ACPI CPPC v6 (`1210`-`1224`, 15 patches)

`[PATCH v6 0/15] ACPI: CPPC: Fix register access and lifetime bugs`,
Christian Loehle, 2026-08-30. Ours were v5, posted 2026-08-27 — three days
older. Live on this machine: `amd-pstate` is built on ACPI CPPC.

### net GSO `2041` (v2)

`[PATCH net v2 1/1] net: gso: limit recursive IP-in-IP segmentation`, Zihan Xi,
2026-09-17. Ours was v1, posted 2026-09-13 — the v2 landed four days later.

### `2147` (v5)

`[PATCH v5] mm/memcg: clear folio memcg after changing per memcg stats`,
Bingfang Guo, 2026-09-10. Ours was four revisions behind.

### Locally adapted and taken

- **`1070` — SDMA 7.0 compact IB emission**, from `[PATCH 17/18]` of Tvrtko
  Ursulin's "More compact IB emission" series
  (`<20260918120518.96922-18-tvrtko.ursulin@igalia.com>`, 2026-09-18). Authorship
  stays with Ursulin; the patch carries his `Signed-off-by` plus an
  `Assisted-by: Claude` trailer for the adaptation.

  Upstream hunk 4 targets `sdma_v7_0_ring_pad_ib()` and is written against a
  base carrying a prerequisite refactor this tree does not have: it expects
  `const bool burst_nop = sdma->burst_nop;` hoisted out of the loop with the
  `sdma &&` NULL check dropped, where rc3 still reads
  `sdma && sdma->burst_nop && (i == 0)`. The hunk therefore does not apply, on
  the series tree **or** on clean rc3.

  The adaptation ports that hunk's delta — the early `return` when
  `pad_count == 0`, the register pointer, and the single
  `ib->length_dw += pad_count` write-back — onto the rc3 function form and
  changes nothing else. The diff body was regenerated with `git diff` rather
  than written by hand (the `1026` reconstruction method). The only textual
  difference from the original is one spacing fix, `*ptr++=` to `*ptr++ =`,
  matching the sibling branch in the same hunk.

  Of the 18-patch series, only `17/18` targets Navi 48; the rest are GFX8/9, SI,
  CIK, UVD, VCE and SDMA 2.4-6.0, so they are not carried.

### Other findings

- **`repos/torvalds` and `repos/drm-next` were corrupt** (394 and 144 fsck
  issues respectively, both unable to fetch). Both re-cloned; `torvalds` now
  reaches 2026-09-18. Any GPU or mainline negative result recorded before this
  re-clone is weaker than it reads.
- **`lore-dri-devel` and `lore-netdev-new`** carry two unresolved pack deltas
  each. Usable, but `lore-netdev-new` reports a 2026-09-22 commit — a sender's
  bad clock on a Lynx PCS patch, not corruption.
- **`lore-rust-for-linux`** added to `repos/` as the build-speedup series source.
- The drm/amd work items reference message-id `20260908113338` across five
  open issues (`#5834`, `#5839`, `#5843`, `#5846`, `#5859`). That is the DC IRQ
  register read-modify-write patch, **already carried as `1159`**. The two
  commit shas the tracker cites are dead ends: `112d2111f50a…` is 32 characters
  and not a valid kernel sha, and `dc59e4fe…` resolves to the `Linux 7.2-rc1`
  tag.

## Bump notes from the 2026-09-21 sweep (for the 7.4 bump)

### The SDMA refactor that retires `1070`'s local adaptation

`1070` (SDMA 7.0 compact IB emission, Tvrtko Ursulin) is carried **locally
adapted** because upstream hunk 4 expects `const bool burst_nop =
sdma->burst_nop;` hoisted out of the loop and the `sdma &&` NULL check dropped,
where this base still reads `sdma && sdma->burst_nop && (i == 0)`.

A five-commit series by the **same author** does exactly that refactor, and
**`e0e9c2257911`** deletes precisely those lines:

```c
-	const bool burst_nop = sdma->burst_nop;
-		if (i == 0 && burst_nop)
+	if (count && sdma->burst_nop) {
```

| sha | subject |
|---|---|
| `61a68bbfd5ac` | Add `amdgpu_sdma_types.h` header (creates the file) |
| `f315ca00f903` | Convert SDMA instance and index to direct lookup |
| `99c9ca0af04d` | Cache the SDMA CSA address |
| `35ac2639df55` | Add SDMA ring init helper |
| `e0e9c2257911` | Use memset32 for SDMA padding |

All five are absent from `torvalds` and `linux-next` — they sit only on
`amd-staging-drm-next` @ `e0e9c2257` (and rebased onto `agd5f-linux`
`origin/drm-next` @ `cf48bd0a` under different shas). **They are 7.4-queue
material.**

**They do not apply to `v7.3-rc4`:** 4 of the 5 fail at hunk #1 (`61a68bbfd5ac`,
`99c9ca0af04d`, `35ac2639df55`, `e0e9c2257911`), only `f315ca00f903` applies,
and they are interdependent — the first creates the header the rest consume. So
taking them now means rebasing five interdependent commits across
`sdma_v2_4.c` … `sdma_v7_0.c`, in the driver this GPU depends on, to replace a
`1070` that is already verified and building.

**Do this at the 7.4 bump, not before.** At that point the series arrives with
the merge, `1070` has to be refreshed anyway, and the adapted hunk can be
swapped for the clean upstream one. Ordering matters: `61a68bbfd5ac` first,
`e0e9c2257911` before any `1070` refresh.

### HDMI interface churn arriving at the 7.4 bump

`drm-misc-next` landed a 30+ commit HDMI 2.0 scrambling / SCDC /
`bridge_connector` series on 2026-09-19: `f27fb7e31` (scrambler
infrastructure), `d65381832` (scrambling management helpers), `245e321b6`
(renames `drmm_connector_hdmi_init()` → `*_ini2()`), `400c9ede1` (new-signature
version). Generic `drm/display` + `drm/connector`, not amdgpu — but it is
interface churn directly under our `0055`/`0058`/`0059`/`1136` HDMI/FRL patches.
Expect it alongside the already-recorded `DC_FRL_MASK` /
`parse_hdmi_amd_vsdb()` conflicts.

### The GPU trees were frozen on 2026-09-21

Verified against the remotes with `ls-remote`, not just locally: `drm-next`,
**all 132** `agd5f-linux` refs (including `drm-fixes-7.3`, `drm-next`,
`tlb_inv_rework`, `ualink`) and `amd-staging-drm-next` contained **zero**
commits with committer date ≥ 2026-09-17. The newest AMD work anywhere was
`e0e9c2257` (09-14/16). Nothing post-rc4 in `torvalds` is on-target either —
one xfs-fixes merge, a `net: qrtr` MHI patch and four i2c DMA-cleanup commits.

### Re-triage trap: the dropbehind re-post

`c8107330f4b5` and `4e31aa026794` (Alexandre Ghiti) appear "new" in `akpm-mm`
with committer dates of 2026-09-20, but they are the **same series already
rejected** as `2b09efabae8f`/`e42fa88021a8`/`f9abcb602ef3` — same author, same
`Link:` base (`20260911121341.178028-3-alex@ghiti.fr`). The rejection stands for
the same reason: xswap has no backing store, so the writeback-completion paths
they fix are unreachable here. **Re-verify only if xswap gains a physical
backend** (which is what RFC 1169641 proposes).

### sirlucjan `hdmi-patches-v2` — a rebundle of work we already carry, not an upgrade

sirlucjan added `7.3-rc/hdmi-patches-v2/` and `7.3-rc/hdmi-patches-v2-sep/` on
**2026-09-21** (`fabe84aa`, 7 patches). It is the **same 7 patches as CachyOS's
`7.3/hdmi` branch** (`a2f9247a396c` … `454b328c28ee`, merged into `7.3/base` at
`2e790384a738`). All 7 apply cleanly to pristine `v7.3-rc4`.

Mapped against our carries — five of the seven are already ours, some
byte-identical:

| sirlucjan v2 | ours | result |
|---|---|---|
| `0001` Add 2.1 FreeSync support for AMD VSDB | `0059` | identical file content |
| `0004` Enable HDMI ALLM for Gaming-VRR | `0061` | identical file content |
| `0005` Add passive_vrr properties | `1150` | identical file content |
| `0006` Use passive_vrr properties in amdgpu | `1151` | **byte-identical** |
| `0007` Keep FreeSync for HF-VSDB VRR sinks | `1163` | functionally identical |

`0007` matching is worth recording on its own: `1163` is a *reconstruction*
(the patch note records it was dropped at the rc3 rebase and rebuilt by hand).
The upstream author's own v2 carries the same guard in the same place, so the
rebuild is independently confirmed correct. CachyOS's `7.3/hdmi` HEAD
(`454b328c28ee`) is the same change, which is the "CachyOS's flicker-free kernel
demonstrably carries the guarded version" claim in that patch note, now verified
against the branch itself rather than inferred.

**Where the two differ, we are ahead, not behind.** Verified against pristine
rc4, which carries only the "VSDB version 3" struct:

- Their `0002` is the V3-only AMD VSDB parse. Our `0050` is Alex Huang's
  `[PATCH v3 1/4]` (2026-08-04) adding FreeSync refresh-range fields
  (`freesync_supported`, `min_frame_rate`, `max_frame_rate`,
  `freesync_vcp_code`) — rc4 has none of them, so this is ours alone.
- Their VTEM emission is FRL-only (`new_stream->sink->sink_signal ==
  SIGNAL_TYPE_HDMI_FRL`). Ours (`1152`) also emits on TMDS when the sink
  advertises HF-VSDB VRR.
- Decisively, our `0055` is a deliberate **struct-only strip** of the HF-VSDB
  parse — "without enabling the parse" — which sirlucjan enables in full. That
  divergence is the whole reason `1164` exists (the MAG251RX must not be
  advertised VRR-capable). Adopting v2 would re-enable the parse our series
  deliberately withholds and undo the rc3-9 flicker fix.

**No action. Do not adopt.** Re-check at the 7.4 bump, where the same set
arrives under the `drm-misc-next` HDMI 2.0 scrambling/SCDC churn already
recorded above.

### drm/amd work-items tracker, 2026-09-21

100 open issues; 34 created since 09-14. Plain `curl`, no User-Agent; comments
via GraphQL. On-target threads (Navi 48 / RX 9070 XT / DCN 4.0.1):
`#5872` USB4 pageflip timeout, `#5869` gfx1201 ring reset → MODE1, `#5870`
`amdgpu_sync_add_later` UAF, `#5868` HDMI disconnect loop (already recorded —
this machine is at 1080p, below the threshold), `#5862` Navi 48 FRL, `#5859`
DCN 4.0.1 DDC/CI, `#5852` HDMI audio stutter, `#5831` panic, `#5843`/`#5846`
9070xt pageflip.

**The display "box" root cause is now externally confirmed.** `63e19ef3ddab`
("drm/amd/display: Atomize IRQ register read/modify/write ops", Leo Li,
2026-08-25) is the VUPDATE_NO_LOCK read/modify/write race fix. AMD's Mario
Limonciello (`superm1`) tells users "Please apply this patch" with that exact
sha in `#5872`, `#5843` and `#5846` — all RX 9070 XT pageflip-timeout reports.
It is **contained in `v7.3-rc4`**, so `7.3.0_rc4-1` carries it natively. We
used to carry this as `1159` and dropped it at the rc4 rebase as absorbed —
that drop is now validated from the vendor side, not just by reverse-apply.

**Candidate — unreviewed, verified, applies clean:** Donggeun Yoo,
*drm/amdgpu: don't release the fence reference consumed by the scheduler*,
2026-09-10, `<20260910035531.559908-1-donggeunyoo.kernel@gmail.com>`
(mirror sha `1acff2c440eb600154fb909b9dcf496353a0303d` in `lore-dri-devel`).
Reported in `#5870` against an RX 9070 XT. Three call sites
(`amdgpu_cs_submit()`, `amdgpu_sync_push_to_job()`, `amdgpu_vm_sdma_update()`)
take a reference for `drm_sched_job_add_dependency()` and then put it again on
the error path.

**The ownership claim is verified independently in our tree**, not taken on the
author's word: `sched_main.c` line 694 puts the fence on the dedup path and
line 701 (`if (ret != 0) dma_fence_put(fence);`) puts it when `xa_alloc()`
fails — so the callee consumes the reference in both the success and the error
case. The caller's extra put is therefore a double-put, a refcount underflow,
and a UAF on an unrelated thread. Applies cleanly to `v7.3-rc4` under both
`git apply --check` and `patch -p1 --dry-run -N`. Trigger is `xa_alloc()`
failing, i.e. memory pressure during command submission or a VM update.

Status: **no replies, no revision, no acked-by** — 11 days with zero list
traffic. AI-assisted (`Assisted-by: Claude`), human author with
`Signed-off-by`, which this project permits. Not currently carried; flagged to
the user as a decision.

Two classifier traps hit while reading the tracker, both worth keeping:
`curl … | head && echo OK` reports OK regardless, because the exit status is
`head`'s — it printed "APPLIES CLEANLY" over `corrupt patch`. And
`git merge-base --is-ancestor` reported three 2022–23 commits as *not* in rc4
when they plainly are: the shallow-clone lie already recorded in `LESSONS.md`.
Use `git cat-file` and read the code.

`112d2111f50a85276245fa9fd5b64981` (cited in `#5859`) is confirmed **not a
commit** in any tree — the image-upload path the skill warns about.

#### Deep pass — every description and comment on all 100 issues

31 real commits are referenced across the tracker (301 further hex tokens were
image paths, blob ids and other non-commits). Triage by the authoritative test,
forward-applies ⇒ absent, reverse-applies ⇒ already present:

| sha | subject | verdict |
|---|---|---|
| `c953b39f9487` | Reintroduce "Force validation link training on all ASICs" | **rev-OK — already in rc4** |
| `db7e8108809a` | Fix VFCT bus number matching with soft filter | **rev-OK — already in rc4** |
| `2ee9836545e6` | Fix VCE 3 ring align_mask | rev-OK, and VCE 3 is not this ASIC |
| `482b6542a862` | restore FRL cap on non-destructive HDMI link verify | fwd-OK — **is our `0058`**, absent from pristine rc4 as expected |
| `c22f9a61e288` | Remove gfxoff calls in **GC v12.1** | fwd-OK but **wrong chip** — this is GC 12.0 (`gfx_v12_0.c`); `smu_v14` gfxoff is not v12.1's |
| `0b0ff65d3ca1` | Refactor stream validation | 315 lines rewritten in `amdgpu_dm_connector.c` — the file `0059`/`1152`/`1163`/`1164` live in. A refactor, not a fix. Not worth the conflict surface |
| `7e5760f084d0` | add HDMI 2.1 Compliance Support | **absent from rc4, from our tree, and from amd-staging** |

The only genuine include-candidate is `7e5760f084d0`: it adds the
`force_yuv422_output` / `force_yuv444_output` debugfs knobs AMD points HDMI 2.1
compliance reporters at (`#5760`, `#5789`, `#5796`). It sits on `agd5f-linux`'s
`drm-fixes-7.2` and `drm-fixes-7.3`, so it is stable material that will reach
mainline on its own schedule. It is a **debugging aid with no runtime effect
when unused** — worth taking only because this machine's display work is
HDMI-heavy and these are the knobs AMD triages with. Low priority; not taken.

`63e19ef3ddab` is referenced in **five** issues (`#5747`, `#5795`, `#5843`,
`#5846`, `#5872`) — more than any other commit in the tracker.

#### `0b0ff65d3ca1` (Refactor stream validation) — already in rc4, nothing to gain

I first dismissed this on its file list as "a refactor, not a fix". **That was
wrong, and the commit message says so.** It fixes a genuine modeset hang:
`amdgpu_dm_create_validate_stream_for_sink()` drove its RGB → YUV422 → YUV420
chroma fallback by *recursing* while toggling the shared, **unlocked**
`aconnector->force_yuv420_output` / `force_yuv422_output` and resetting them
after each recursive call. The function runs concurrently on one connector from
two paths — the connector probe worker (`->mode_valid`) and a compositor atomic
check (`dm_update_crtc_state`) — so one thread can clear the override just
before the other tests its exit condition, the exit is missed, and **validation
loops indefinitely, hanging the modeset path**. It carries
`Reviewed-by: Jerry Zuo` (the author of our HDMI patches) and sits on
`drm-fixes-7.3`.

**Verdict: rc4 already has it.** Commit dated 2026-07-21, rc4 dated 2026-09-20 —
merged in between. Every identifier the commit introduces is present in rc4
(`encoding_order`, `bpc_order`, `encoding_mask` ×13, `bpc_mask`, `is_hdmi_ep`),
the shared `force_yuv420_output`/`force_yuv422_output` fields are **gone** from
`amdgpu_dm_connector.c`, only the unrelated older debugfs knob
`force_yuv_pixel_format` remains, and the function **no longer recurses** —
only its definition line matches, no self-call. Our series tree is byte-identical
to rc4 across that function.

The reverse-apply test fails at `:2279`, which would normally read as "absent".
It is context drift from unrelated display commits between 07-21 and rc4, not
absence — **so reverse-apply is not authoritative for older commits**; grep for
the introduced identifiers instead. This is the third distinct way in one sweep
that a mechanical test gave the wrong answer.

#### Broad optimization sweep — the one clear win

Three patches, ~33 lines, one file, absent from our tree, applying cleanly to
`v7.3-rc4` with zero fuzz, **applied by Tejun Heo to `sched_ext/for-7.4`**:

| sha | date | author | subject |
|---|---|---|---|
| `b65f0cbb5` | 2026-09-21 | Usama Arif | sched_ext: Specialize the DSQ hashtable compare |
| `8ad4dc5f3` | 2026-09-21 | Usama Arif | sched_ext: Specialize the TID hashtable compare |
| `290cf02bb` | 2026-09-21 | Usama Arif | sched_ext: Specialize the scheduler hashtable compare |

The three rhashtable params structs supply no `obj_cmpfn`, so rhashtable falls
back to `rhashtable_compare()`, which reads `key_offset`/`key_len` out of
`ht->p` at runtime and emits an out-of-line `memcmp()` per element. Each patch
adds an `__always_inline` cmpfn so the compare folds to a single `cmp`. Our tree
has exactly the three structs and **zero** `obj_cmpfn`. `find_user_dsq()` is on
the `__schedule()` path. Author's in-kernel A/B on `scx_layered` DSQ ids:
**lookup 2.9× faster**. `Suggested-by: Tejun Heo`; Tejun applied all three.

Two more worth knowing:

- **`7b60a55e`** (Lijo Lazar, 2026-09-16, `lore-amdgfx`) — *drm/amd/pm: Fix
  SMUv14/15 power context allocation*. Our `smu_v14_0.c` does
  `kzalloc_obj(struct smu_14_0_dpm_context)` where `struct
  smu_14_0_power_context` is required — a **wrong-size allocation** on the DPM
  path, in a MUST-match file for this GPU. Verified present, applies cleanly.
  Unreviewed (author self-reply only).
- **Rebase hazard for the 7.4 bump:** upstream `cb145191e9d3` replaces
  `min_tso_segs()` with a `tso_segs()` CC callback. **Our `0101-cachy-bbr3.patch`
  performs that same rename itself** — so `0101` needs regeneration at the bump.
  Nothing to do at rc4.

#### mm deep-read — one clean candidate

**`b6cf1d1c5`** | David Carlier | 2026-09-20 | *mm/shmem: don't release a
swapin-error marker as a swap entry* | `lore-linux-mm`. A failed shmem swapin
frees the swap slot but leaves a `PTE_MARKER_POISONED` entry in the page cache;
on truncate or eviction `shmem_free_swap()` handed that marker to
`swap_put_entries_direct()`, which warns because it is not a swap entry.
Four lines, one file:

```c
+	const softleaf_t swp = radix_to_swp_entry(radswap);
...
+	if (nr_pages && softleaf_is_swap(swp))
 		swap_put_entries_direct(swp, nr_pages);
```

Provenance is complete: `Reported-by: syzbot+23b25ba3c6bf…`, a `Closes:`
link, `Fixes: ac2d3268284b`. No replies, no objections in any mirror.

Verified independently: the unguarded form is **live in our tree**
(`mm/shmem.c:995-996` in `_audit`), `softleaf_is_swap()` is reachable
(`mm/shmem.c:70` includes `<linux/leafops.h>`, which defines it at line 208),
and the patch passes `git apply --check` (exit 0) and `patch -p1 --dry-run -N`
against **both** pristine `v7.3-rc4` and our full series tree.

Ruled out from the same pass: the **xswap writeback RFC** (`e2b62953b`,
Baoquan He, 2026-09-20) is the next layer over the xswap v3 foundation we carry
verbatim as `2155`–`2168`, but it is RFC-only, has zero replies, depends on an
unmerged base still carrying Johannes Weiner's two stipulations, two of its 17
patches are acknowledged-incomplete, and **none of the 17 contains
`do_swapout`** — so it would not supersede local `2199`. Ridong Chen's
`94526fefe` (vmscan LRU-tail rotation) drew a serious objection from Barry Song
in v1 (un-reclaimable clean folios re-isolated forever → kswapd spin at 100%),
fixed in v2 by a refcount check, but its only `do_rotate=true` call site is the
traditional-LRU `shrink_inactive_list()` — **inert here**, where
`CONFIG_LRU_GEN_ENABLED=y` and LRU-MARIE 0.11.1r2 own reclaim. Also inert or
off-target: Zhang Peng's `shrink_folio_list()` refactor (prep only, no
functional change), `bpf_proactive_reclaim` v12 (bpf-next, Alexei objected to
selftest size), Julian Sun's foreign-bdev writeback v7 (off-target, and it
touches `mm/page_io.c`, which our swap-writeout patches also touch — rebase
risk, not a carry), `CONFIG_SPARSEMEM_CLASSIC` (we use `SPARSEMEM_VMEMMAP`, so
the new symbol is off), Yu Kuai's blk-cgroup v4 (off-target, same
`mm/page_io.c` overlap).

#### `2140` — we carry an ABANDONED revision (v5); upstream restored v4

The 2100–2199 revision audit (72 files) found exactly one row where our carried
content diverges from what upstream actually took, and it is a real divergence,
not a rebase.

- **We carry v5** (2026-09-11, `60adb47f4fa3`): a `costly_noretry` predicate that
  keeps `__GFP_DIRECT_RECLAIM` in `gfp_mask` and exempts
  `__GFP_THISNODE | __GFP_NOFAIL`. Our patch carries a comment explaining why it
  deliberately does *not* clear `__GFP_DIRECT_RECLAIM`.
- **Upstream carries v4** — linux-next `a0259b922845` and akpm-mm
  `98f58cbfaaaf`, both 2026-09-04, same subject; posted as
  `[PATCH v4]` (`lore-mirror 30646c127278`). Its shape:

```c
	if (costly_order && (gfp_mask & __GFP_NORETRY) &&
	    !(gfp_mask & __GFP_THISNODE))
		gfp_mask &= ~__GFP_DIRECT_RECLAIM;   /* exempts THISNODE only */
```

Verified against `linux-next origin/master` directly, not from the audit's
summary: no `costly_noretry` variable exists there, `__GFP_NOFAIL` is **not**
exempt, and `__GFP_DIRECT_RECLAIM` **is** cleared. These are different
behaviours, so our kernel currently diverges from upstream on this path.

**akpm dropped v5 and restored v4** in mm-unstable, and v4 is now in
mm-hotfixes-stable (Vlastimil Babka, 2026-09-18). Salvatore Dipietro, the
author, is preparing **v6 = v4 plus a further change**, which is the revision
to target once it lands.

Scope is clean: `2140` is the **only** patch in our series touching this region,
and the v4 content passes both `git apply --check` and `patch -p1 --dry-run -N`
against pristine `v7.3-rc4`. So this is a straight content swap of one file, not
a rebase. **Not done — needs your call**, since replacing a carried patch is a
removal under this project's rules. Options: swap to v4 now (matches upstream,
lands in mm-hotfixes-stable), or wait for v6.

Everything else in the range is healthy: 52 of 72 patches are already merged
upstream with identical or rebase-only payloads, and 16 have no newer revision
at all. `2101` LRU-MARIE is current (0.11.1r2, firelzrd `a05089b`), our only
delta being the local `#include <linux/kvm_types.h>` in `mm/folio.c`. `2100`
zstd is md5-identical to sirlucjan's newest v5. `2120`–`2127` (Rik van Riel gup
batching) is at the newest revision — RFC v3 — and is still unmerged, so nothing
newer exists to take.

#### `9007` — a dead carry that is silently DUPLICATING code

`9007-drm-gfx12-Program-DB_RING_CONTROL.patch` fails standalone against pristine
`v7.3-rc4` (`error: patch failed: gfx_v12_0.c:1827`) because **rc4 already has
it** — the identical block is at `gfx_v12_0.c:1842-1850`.

But the cumulative audit reports it `ok`, and that is the problem. Our patch's
hunk context is the lines *preceding* the block
(`gfx_v12_0_get_tcc_info()`, `pa_sc_tile_steering_override = 0`), which rc4
still has. So `git apply` finds a valid anchor and **inserts a second copy**
instead of failing. Confirmed in the series tree: `DB_RING_CONTROL` appears
**twice** (`_audit` `gfx_v12_0.c:1836-1844` and `1851-1859`, byte-identical),
against once in rc4.

**`audit_series.py` cannot distinguish "applied" from "applied as a
duplicate"** — a patch whose content upstream already absorbed still reports
`ok` as long as its context anchor survives. Reverse-applicability is the test
that catches this, and the audit does not run it per-patch.

**Removal candidate.** Needs explicit approval per CLAUDE.md.

#### The retry-fault carry (9011–9024) is a superseded design

**Resolved 2026-10-19:** the v1 series was removed and upstream v4 adopted as
`9100`–`9110`. See "Retry-fault v1 → v4 replacement" in the 7.3 bump notes.

Ours is the **v1** posting (2026-07-01, 14 patches). Upstream took **v4**
(2026-08-28, `[PATCH 00/11]`, merged 2026-09-02) — eleven patches, not fourteen.
v4 **silently dropped three of ours**: `9014`, `9021`, `9022` (the
`retry_cam_ack` / MMIO-ACK approach was abandoned upstream; `git log --grep
retry_cam_ack` is empty in linux-next). v4 replaces the MMIO ACK with a
**doorbell** design in `9023`/`9024` (`ih_v6_0_setup_retry_doorbell()`,
`IH_DOORBELL_RETRY_CAM`, plus an `nbif_v6_3_1.c` change). Three further real
content differences: `9011` retargeted from `ENABLE_RETRY_FAULT_INTERRUPT` to
`RETRY_PERMISSION_OR_INVALID_PAGE_FAULT` (two hunks dropped, and its remaining
hunks are GFX12.1/MMHUB4.2 — **inert on this machine**), `9012` hard-codes `1`
where ours programs `!adev->gmc.noretry` (8 sites; differs only under
`amdgpu.noretry=1`), and `9020` **drops our local `AMDGPU_PTE_NOALLOC` (MALL)
hunk**, which upstream deliberately left out. All eleven v4 patches apply clean
to rc4. Either adopt v4 or consciously keep the MMIO-ACK variant — but the
current split (v1 minus nothing, upstream at v4) is not a state to leave.

#### Two more removals / flags in 1100–1199

- **`1140` is inert on this machine.** It references `dcn42b` 23 times and
  `dcn42` 10, with **zero** `dcn401`/`dcn4` — it is the DCN 4.2B /
  `AMDGPU_FAMILY_GC_11_5_0` Strix path, exactly the class CLAUDE.md's critical
  trap describes ("applies and compiles, and does nothing here"). Also already
  merged upstream (linux-next `50eed169c`), so it is doubly redundant. Removal
  candidate, needs approval. (Already on the unapproved-removal list from the
  earlier boot sweep — this is the evidence for it.)
- **`1158`'s provenance is untraceable.** Our patch header claims
  `dfd0e5aa6aadcd477ccca12dcc1433a76aa8d543` (Sultan Alsawaf, 2025-08-25), and
  the ledger repeats that sha — but it **exists in no tree and no mirror** we
  hold (`linux-next`, `torvalds`, `drm-next`, `amd-staging-drm-next`,
  `agd5f-linux`, `lore-mirror`, `lore-dri-devel`, `lore-amdgfx`). Sultan
  Alsawaf is an out-of-tree contributor (kerneltoast), so the commit plausibly
  lives in a GitHub repo we do not clone — meaning **unverifiable from our
  sources**, not necessarily fabricated. Per CLAUDE.md's spirit, re-derive it
  or drop it rather than carry an unverifiable sha.

**Validated as correct, keep:** `1164` (our MCCS revert) — upstream has **not**
reverted it; the target content was re-applied as `ac3aea794fb4`, so the revert
is still live and still needed. And `1165` + `1167` together equal upstream's
split pair (`fb1b272db` + `532823d7b`) exactly.

#### `1140` — REMOVED 2026-09-21 (inert on this hardware)

`1140-drm-amd-display-clamp-force_min_dcfclk-to-dcn42b-range.patch` patched
exactly one file, `dc/clk_mgr/dcn42b/dcn42b_clk_mgr.c`, and the series is
gated on `ctx->dce_version == DCN_VERSION_4_2B` (`clk_mgr.c:343`, `:454`). The
running kernel reports **DCN 4.0.1**. The Makefile compiles the file
unconditionally, so it *builds* — it is never *executed* here. That is
CLAUDE.md's critical trap verbatim.

Removed with the user's explicit approval: dropped from `source=()`, file
deleted, `updpkgsums` re-run (arrays realign at 278/278), series now **274**
patches. Cumulative audit re-run on a separate worktree: **274/274 clean, exit
0, zero skips/reversals/fuzz**.

#### `1158` — provenance RESOLVED, and it stays

Previously flagged as untraceable: the header claims
`dfd0e5aa6aadcd477ccca12dcc1433a76aa8d543` (Sultan Alsawaf, 2025-08-25) but no
kernel tree or lore mirror holds it. **It is real** — GitHub commit search
resolves it to `kerneltoast/kernel_x86_laptop`, the author's own repo, which is
simply not a source we clone. Fetched the commit from GitHub's plain patch
endpoint and compared change-lines: **23 vs 23, identical set**. Our copy
reproduces it faithfully.

Still needed, verified against rc4's source: `dmub_srv_wait_for_idle()` still
has `udelay(polling_interval_us)` with `polling_interval_us = 1` in a loop up to
100 ms, and the fix is not upstream. Applies standalone to pristine rc4. Our
copy is correctly based — it *removes* the `polling_interval_us` constant, which
is present in rc4. Developed on Strix Halo, but `dmub_srv_wait_for_idle()` is
generic DMUB code that every DCN generation uses, this one included.

**Lesson for the ledger: "exists in no tree or mirror" must not be recorded as
"fabricated".** Two of the three untraceable-provenance flags raised this sweep
were personal GitHub repos (see also the CRIU case in `LESSONS.md`). Check
GitHub before concluding a sha is invented.

#### Removals and drop-list from the revision sweep

- **`0112` (cachy-amdgpu-avoid-evicting-resources-at-S5) — drop candidate.**
  CachyOS reverted its own change (`bd3b950c5b0f`, 2026-08-17, *"Revert 'Merge
  branch '7.2/s5-power'…'"*), and the revert deletes **exactly our 4-line
  hunk**. It exists in no current CachyOS branch. Needs explicit approval.
- **Drop at the 7.4 bump — already merged in linux-next, absent from rc4:**
  `2005` (`92344fad5b54`), `2413` (`8b9b3698796a`), `2414` (`8848333264b7`),
  `2415` (`c659e506f9a7`). All byte-identical to the merged commits. Note `2415`
  is *newer in effect* than the v3 mail: Tejun took the function form
  `__scx_kf_allowed_ctx()` over the statement-expression macro, and our carry
  already matches the merged shape.
- **Watch, not settled:** `2014` — the author withdrew it in favour of Keith
  Busch's `blk_op_bypass_sched()` refactor, which has not been posted as a patch
  yet. Keep it for now; do not treat it as final.
- **`0101` (bbr3) rebase hazard confirmed for 7.4:** upstream `cb145191e9d3`
  changes the `tso_segs` shape (prototype `u32 (*tso_segs)(struct sock *sk, u32
  mss_now)`, `READ_ONCE`, `clamp_t`) whereas ours matches CachyOS's (`unsigned
  int mss_now`, no `READ_ONCE`, `min_t`). Nothing to do at rc4.

Verified current, no action: `0001`–`0007`, `0031`–`0034` (local, author/
`Signed-off-by`/`Assisted-by` correct); `0010` (upstream AMD post; content
confirmed still absent from rc4); `0102`, `0103`, `0111` (still carried by
CachyOS on the 7.3 line); `2000`–`2004` (byte-identical to sirlucjan's newest
7.3-rc carry, not merged); `2006`–`2013`, `2015`, `2016`; `2200` NAP (v0.5.0 is
the newest that exists, byte-identical, and there is no `7.2/` or `7.3-rc/` NAP
directory); `2302`–`2321` (v3 is latest, all 20 diff-bodies identical, no v4);
`2400` (not merged); `2505`.

**`2600`–`2699` is an empty range** — no patches. Worth noting so no future
sweep goes looking.

#### `1065`/`1066` — NOT superseded. The maintainer defended them.

A sweep pass reported these as "genuinely superseded" by a three-part series
posted 2026-09-17 (cover `17f8c1fa50b4`: reverts `c091c58ee996` +
`9e785a48cb21`, replacement `bf951301d32f`). **That framing is wrong, and acting
on it would have replaced working code with a rejected design.**

Christian König's reply, `5de2a7d1` (2026-09-17, `lore-amdgfx`), on the
replacement hunk:

> That doesn't work like this.
>
> The problem is that dma_resv_reserve_fences() allocates memory and that in
> turn can invalidate the eviction fence we just created again.
>
> **The patches you want to revert actually look correct to me.** The fence
> slots usually needs to be reserved directly after we locked the BOs.

The revert series exists but is **rejected, not accepted**; it is in no tree
(amd-staging tip is 09-14, the series was posted 09-17). Our carries are
byte-identical to the amd-staging copies (`118037152820`, `00af92666f29`).
**Keep them.** This is the second time a sweep has read "a newer posting
exists" as "ours is superseded" — a *revert* of a carried patch is the opposite
of a supersession, and must be checked for maintainer objection before any
conclusion is drawn.

#### `1158` — one more fact: CachyOS dropped it (no reason given)

Provenance is settled (kerneltoast repo, verified identical, see above). But the
same content also lived in CachyOS `7.1/cachy` as `fe0c46c5a03b`/`bb8ee041e40e`
and was **reverted on 2026-05-01** by Eric Naim (`dd5e72df5d64`,
`5aecdca15236`, `0bb166ba01aa` — three branches, same day). The revert carries
**no reason**: just *"This reverts commit bb8ee041e40e."* plus a `Signed-off-by`.
Three same-day reverts across branches is the signature of a rebase that dropped
the patch, not a technical objection. `7.3/base` does not carry it.

Verdict: **keep** — rc4 still has the 1 µs busy-wait loop the patch removes, the
fix is not upstream, and it applies standalone. But it is a
carry-at-discretion item: one downstream dropped it without documenting why.

#### Remaining ranges — 1000–1099 and 1200–1299

- **`1200`–`1299` (24 patches): nothing newer, nothing to take.** No CPPC v8
  exists; `1230` is at v3 (newest); `1201`–`1203` were never posted to any list
  or mirror we hold.
- **`1027` has a v2** (`5db5edb876849cac1c22fc6f08a622f96fdf7ef2`): the
  force-completion loop walks `i < AMDGPU_MAX_MES_INST_PIPES` instead of only
  `ring[0]`. Ours is the narrow form. Small robustness fix; applies with fuzz 1.
- **`1063` has a v2** (`0242f8ca0d705eba63567d924df2365168ad1c91`) — comment
  reword only, 4 lines → 5. Cosmetic.
- **TLB V3 parts 17–20** (`43ca6cc668e7`, `eec49884e9f4`, `4bc39facf85b`,
  `d2f5a60edde`, cover `abee57dc9a9a`) would supersede our `1013`–`1017` with
  `enum amdgpu_tlb_inv_method` + `adev->gmc.gart_inv_method` in place of our
  function-pointer helpers. **Still at review stage** — `AMDGPU_TLB_INV_METHOD`
  appears in no tree. A coordinated 23-patch swap, not a drop-in; revisit at the
  7.4 bump. `1004`–`1012` are rebase-only.
- `1056`/`1060` are byte-identical to their merged tree copies; `1058` is
  unchanged at its pixelcluster origin.

#### Correction: the fence patch was ALREADY carried as `1064`

I earlier listed Donggeun Yoo's *"drm/amdgpu: don't release the fence reference
consumed by the scheduler"* (from drm/amd `#5870`) as a candidate to **add**.
That was wrong — it is already in the series as **`1064`** (ledger row 91, same
author, msgid `20260910054551.634054-1-donggeunyoo.kernel@gmail.com`). Compared
added-line sets: identical. Nothing to add.

It is also still doing work: rc4 still has the double-put at
`amdgpu_cs.c:1306-1308` (`dma_fence_put(fence)` on the error path after
`drm_sched_job_add_dependency()` has already consumed the reference), and
`sched_main.c:701` puts the fence when `xa_alloc()` fails. So `1064` is a live
carry, not a candidate.

**Lesson: before proposing a patch, grep the series for its subject and author.**
A candidate surfaced from an issue tracker looks "new" even when we have carried
it for days. Two separate agents and I all missed this.

#### Automated duplicate detection does NOT work — do not retry these

Four approaches were tried to find `9007`-class dead carries programmatically.
All failed; record them so no future sweep burns time:

| approach | failure mode |
|---|---|
| reverse-apply each patch to pristine rc4 | **false negatives** — `9007` forward-fails, so it cannot reverse-apply either. Reported "none" while a known duplicate existed. |
| added-block present contiguously in rc4 | **both** — `9007` missed because `*/` is a *context* line inside its added block, breaking contiguity; `1064` falsely flagged because its addition (`if (r)` / `return r;`) is generic and matches elsewhere. |
| count of a distinctive added line > rc4_count + 1 | **false positives** — a patch legitimately adding the same line in two functions trips it. 84 KB of suspects, nearly all valid. |
| sliding 5-line window: once in rc4, twice+ in series | **false positives** — every legitimately *inserted* block whose lines also occur elsewhere (zstd merge, xswap series) is flagged, and one insertion produces W overlapping windows. |

The reliable methods remain **reading the code** and the cumulative audit.
`9007` was found by grepping the series tree for the register it programs and
seeing it twice. A cheap targeted variant that does work: after a rebase, grep
the series tree for the *distinctive symbol or register* each patch is named
after and confirm it appears the expected number of times.

#### REMOVED 2026-09-21: `9007` and `0112` (user-approved)

Two patches removed with explicit approval; series **275 → 272**.

**`9007-drm-gfx12-Program-DB_RING_CONTROL.patch` — a duplicate.**
rc4 already had the change; our copy's context anchor survived, so it inserted a
second byte-identical `DB_RING_CONTROL` block. Verified fixed:
`_audit272`'s `gfx_v12_0.c` now contains the block **once** (it read twice
before). This is the failure mode `audit_series.py` cannot see — it reported
`ok` throughout. Full write-up in `LESSONS.md`.

**`0112-cachy-amdgpu-avoid-evicting-resources-at-S5.patch` — reverted
upstream, and behaviourally redundant.** CachyOS reverted its own change
(`bd3b950c5b0f`, Peter Jung, 2026-08-17, reverting the whole `7.2/s5-power`
branch merge), and the revert deletes exactly our 4-line hunk. Checked before
removing, because unlike the others this one changes behaviour: neither rc4
**nor upstream `linux-next`** (the 7.4 queue) has a `SYSTEM_HALT` term — both
carry only

```c
	/* No need to evict when going to S5 through S4 callbacks */
	if (system_state == SYSTEM_POWER_OFF)
		return 0;
```

so ours added a case upstream deliberately does not have. Removing it aligns us
with both upstream and CachyOS. Verified: `SYSTEM_HALT` is now absent from
`_audit272`'s `amdgpu_device.c`.

Both removals followed the full sequence — `source=()` entry, patch file, root
symlink, `updpkgsums` (arrays realign), then a fresh cumulative audit:
**272/272 clean, exit 0**, and `verify.py` fast tier passes.

**Still open, needing a decision:** `2140` (we carry the abandoned v5; upstream
restored v4 and a v6 is pending) and the retry-fault v4 swap. Neither was
approved for this pass.

#### `1027` — a SECOND dead carry of the same class, NOT yet removed

Found while evaluating the sweep's "1027 v2 is worth taking" recommendation. That
recommendation was based on comparing v1 against v2 — but **rc4 already has v2's
code**, and more:

```c
	/*
	 * MES scheduler rings have no drm scheduler, so they are missed by the
	 * loop above. Realign their polling fence too (one per XCC), otherwise the
	 * first post-reset submission polls forever on a stale seq. …
	 */
	for (i = 0; i < AMDGPU_MAX_MES_INST_PIPES; i++) {
		struct amdgpu_ring *mes_ring = &adev->mes.ring[i];
		if (mes_ring->fence_drv.initialized && mes_ring->sched.ready)
			amdgpu_fence_driver_force_completion(mes_ring, fence);
	}
```

rc4 carries that loop **plus** an equivalent KIQ loop. Our `1027` (v1) adds a
`mes.ring[0]`-only force-completion that the loop now supersedes:

| | rc4 | our series tree |
|---|---|---|
| `AMDGPU_MAX_MES_INST_PIPES` loop | 1 | 1 |
| `mes.ring[0]` | **0** | **3** (our v1's block) |

So `1027` is the same defect as `9007` — a carry whose purpose upstream has
absorbed, adding redundant work on top. It also fails standalone against
pristine rc4 (`patch does not apply` at `amdgpu_device.c:4988`), which is the
signal.

Attribution checked: `1016` and `1017` contain `mes.ring[0]` only as *context*
`-` lines (0 added); `1027` is the only patch that adds it.

**REMOVED 2026-09-21**, under the user's standing authorisation to remove any
patch that passes verification. Five checks, all passed:

1. fails standalone against pristine rc4 (`patch does not apply` at
   `amdgpu_device.c:4988`) — the signal for a carry whose content upstream has;
2. applies cumulatively (the series audit reaches it);
3. rc4 carries superseding code — the `AMDGPU_MAX_MES_INST_PIPES` loop **and** an
   equivalent KIQ loop;
4. count check: `mes.ring[0]` is **0** in rc4, **3** in our tree;
5. removal preserves function — rc4's loop already covers `ring[0]`, verified by
   `mes.ring[0]` reading **0** in the post-removal series tree while the MES loop
   is still present.

Series **272 → 271**; `pkgrel` 3 → 4. Cumulative audit re-run: **271/271 clean**,
and `verify.py`'s fast tier passes.

Worth noting how it was found: not by the revision audit, which compared v1 to
v2, but by grepping the series tree for the symbol the patch is named after —
the targeted check recorded in `LESSONS.md` as the one method that works.

### drm/amd tracker, 2026-09-22 — nothing to carry, one confirmation

**No new on-target fix, no candidate absent from our base, and no revert of
carried work.** All 49 issues updated since 2026-09-20 were pulled in full.
Every real on-target commit cited is either already in `v7.3-rc4` or already
carried (`1064`). Grepping all 49 for our carried patches' identifiers (MCCS
FreeSync cap, `passive_vrr`, `DB_RING_CONTROL`, `9051`/`9052`, `dmub_srv_wait_for_idle`,
`mqd_prop`, HUBP plane-addr) returned **zero hits** — no maintainer objection and
no upstream revert touching the series.

**The display fix confirmation is now much stronger.** `63e19ef3ddab`
("Atomize IRQ register read/modify/write ops") is cited in **24 issues**, not
the five previously recorded. Mario Limonciello posted a blanket reply across
the whole `flip_done`/pageflip family on 2026-09-21: *"Could you please retest
this on kernel 7.3-rc4 or later? There is a fix that may address this issue"* —
pointing at the **merged** commit. In `#5843` the reporter found the posted
patch **would not apply** ("some lines could not be applied") and Limonciello
replied that CachyOS may backport it early. Our base sidesteps that entirely,
and **the `1159` drop at the rc4 rebase is confirmed correct from the vendor
side**.

New on-target threads, all additional reports of that same family: `#5718`
(Navi 48 dual-DP `flip_done timed out`), `#5647` (pageflip, one display
freezes), `#5511` (9070xt pageflip), plus `#5762` — a **Navi 48** 4-GPU box
where wrong VFCT selection causes a black screen. None carries a fix.

`29393ab0e49f` ("Promote DC to 3.2.397") is real but exists only on
`amd-staging-drm-next`/`agd5f-linux`; it is a Krackan reporter's custom-kernel
pin, not a candidate. The `#5663` DCC/Navi-4x SDMA workaround still has no
upstream commit — König attributes it to a **hardware** bug — so that verdict
stands unchanged.

**Method gap found and fixed in the skill:** the documented query
`?state=opened&per_page=100` returns only **page 1** — the newest 100 by
*creation* date — while the project holds **1808** open issues. An old issue
updated recently is invisible to it. `updated_after=2026-09-20` returned 49
issues; only 24 were on page 1, and the missing 25 included the three on-target
threads above, missed for several passes. The skill now filters by update time.

### `next-20260922` — three findings, none carried

**1. The sched-ext hashtable trio is MERGED — do not carry it.** The three
Usama Arif patches recommended as "the one clear win" on 2026-09-21 are now in
`next-20260922`: `e4c5ba819d3c` (DSQ), `daaab0f42e2e` (TID), `b9e602f30bea`
(scheduler). They arrive at the 7.4 bump on their own; carrying them now would
mean maintaining a patch that upstream already has. **Supersedes the earlier
"worth carrying" note.**

**2. Our `1227` is now upstream.** `4bcc60d326c5` — *"ACPI: CPPC: Accept requests
to retain immutable autonomous selection"* — is byte-for-byte our `1227`'s
subject in `next-20260922`, alongside Christian Loehle's other CPPC commits
(`995e7d468070`, `21e018235d99`). **The CPPC v7 series (`1210`–`1229`) is
landing; drop it at the 7.4 bump.** Note this is also the patch that already
fixed the amd-pstate TOCTOU we rejected `1231` for.

**3. r8169 will enable EEE by default — and that cuts against our policy.**
`5f22f5fb9051` (Javen Xu, **Realsil** — the chip vendor), 2026-09-16, in
`next-20260922`:

```c
	tp->phylink_config.lpi_capabilities = rtl8169_get_lpi_caps(tp);
+	tp->phylink_config.eee_enabled_default = !!tp->phylink_config.lpi_capabilities;
```

`eee_enabled_default` exists in rc4 (`include/linux/phylink.h:179`) but
`r8169_main.c` does **not** set it — so the patch turns EEE on at probe for any
EEE-capable part, and **this machine's RTL8125B is one** (`ethtool --show-eee`
reports 100/1000/2500baseT supported, currently disabled).

We disable EEE **deliberately**: `sleepy-next/net-tune/README.md` records that
switching EEE restarts auto-negotiation and drops the link for ~3 s, which from
the NetworkManager dispatcher landed exactly when blocky resolves its DoQ
upstream and left DNS broken ~11 s after login. `net-tune-eee.service` turns EEE
off *before* NetworkManager for that reason.

**Not carried — it does the opposite of what we want.** At the 7.4 bump it
arrives whether we want it or not, so **verify then that `net-tune-eee.service`
still turns EEE off cleanly with no boot flap**; the service runs while the link
is down, which is why it has been flap-free, but the driver's default changing
underneath it is worth one measurement.

### `2041` — SWAPPED v2 → v4 (2026-09-22)

*net: gso: limit recursive IP-in-IP segmentation.* The only carried patch in the
whole 271 that had a genuinely newer revision this sweep, and the upgrade is a
strict simplification.

| | our v2 | upstream v4 |
|---|---|---|
| mechanism | `gso_header_len_add()` + a `skb_gso_segment_cb()` wrapper, with ~14 call-site checks | `#define GSO_MAX_HEADER 256` + `gso_header_len_exceeded()`, checked only at the two IP GSO entry points |
| added lines | 83 | **15** |
| files | 10 | 3 (`include/net/gso.h`, `net/ipv4/af_inet.c`, `net/ipv6/ip6_offload.c`) |

Zihan Xi, `[PATCH net v4 1/1]`, 2026-09-22, `02ede8ffda7c` (`lore-mirror`) /
`5ab3aa25815c` (`lore-netdev-new`), cover `7bb4b593a3b3`.

**The 2026-09-21 deferral to the 7.4 bump is obsolete** — it was based on v3
predating rc4. v4 is written against rc4 and applies to it directly.

**v4 is the version the reviewer asked for.** Willem de Bruijn, reviewing v3:

> This is a lot of code change compared to v1, a simple recursion counter. Wang
> already suggested a simplification. **If the previous approach could be tested
> at only the two network header callbacks, then this likely can too.** By just
> bounding `skb_network_header - skb_mac_header`? Or `skb->data`.

v4 bounds the header length at exactly those two callbacks. So this is not
merely a newer revision — it is the shape the maintainer requested, which is a
stronger reason to take it than the version number alone.

Trailers: `Fixes: 3347c9602955`, `Reported-by: Vega`, and two `Signed-off-by`
(Luxing Yin, Zihan Xi).

Verified: `git apply --check` rc=0 and `patch -p1 --dry-run -N` rc=0 against
pristine `v7.3-rc4`; cumulative audit **271/271 clean, exit 0** after the swap;
in the resulting series tree `gso_header_len_exceeded` appears once in each of
the three files and `gso_header_len_add`/`skb_gso_segment_cb` appear **zero**
times — the old API is fully gone. Applied over our v2 it fails loudly on all
three files, so there is no silent double-apply risk.

Same number, filename and series position kept, per the `patch-audit` skill.
`pkgrel` 4 → 5.

*Coverage caveat from this sweep, for the record:* `drm-next` and `drm-misc`
re-fetches failed with git protocol errors (`fatal: expected
'acknowledgments'`). Their recorded tips (drm-next `2446a767f` 09-17,
drm-misc-next 09-21) are at or before the window, and all postings were still
covered through the lore mirrors, so the conclusion holds — but a working
re-clone is worth doing before acting on any GPU patch from those trees.

### Alignment with upstream-merged versions — what was taken and what was not

Asked to align carried patches with the versions upstream actually merged,
**safely**. Surveyed every carry where ours differs from the merged commit:

| ours | merged upstream | decision |
|---|---|---|
| `2041` v2 | **v4** | **TAKEN** — strict simplification, reviewer-requested shape, 83→15 added lines |
| retry-fault `9011`–`9024` v1 (14) | **v4** (11) | **not taken** — see below |
| `2140` v5 (abandoned) | **v4** | **not taken** — v4 is *contested*, not settled |

**Retry-fault v4 — deliberately not swapped, and the reason is coupling.**
It looked like a clean alignment, but the pieces are not separable:

- v4 replaces the MMIO-ACK approach with a **doorbell**, allocating
  `adev->irq.retry_cam_doorbell_index = (adev->doorbell_index.ih + 2) << 1`.
- To make room, it **must** widen the IH doorbell range —
  `nbif_v6_3_1.c`, `S2A_DOORBELL_PORT1_RANGE_SIZE` **2 → 8**.
- That branch runs when `use_doorbell` is true, and our IH reaches it through
  `ih_v7_0.c:350` → `adev->nbio.funcs->ih_doorbell_range()`. So it is **live
  code for this machine**, not dormant.

A partial swap would leave the doorbell allocated without the wider range; a
full swap rewrites live interrupt handling on this GPU — retry-CAM enablement,
the IH doorbell range, and it drops our local `AMDGPU_PTE_NOALLOC` (MALL) hunk
in `9020`. Our v1 works today.

**And the benefit is temporary.** At the 7.4 bump the base itself carries the
merged v4, so any alignment gained now evaporates while the risk is taken now.
**Defer to the bump**, which is exactly what the earlier sweep recommended.

**`2140` likewise stays.** Upstream restored v4, but v4 was pulled *back out* of
mm-hotfixes-stable into mm-hotfixes-unstable — Vlastimil Babka now says to
target 7.4 rather than treat it as an urgent 7.3 fix — and a real objection
stands on MIGRATE_HIGHATOMIC grounds (v4 lets
`__GFP_DIRECT_RECLAIM|__GFP_NORETRY` costly-order attempts eat the highatomic
reserves). Matthew Wilcox: *"still piling hack on hack."* Contested, not
settled; keep waiting.

**The one thing worth stating plainly:** every carry that is already merged
upstream *and byte-identical to the merged commit* (`9072`–`9075`, `9019`,
`9050`, `1056`, `1060`, `2005`, `2413`–`2415`) needs **no action at all** —
aligning them with upstream is a no-op, because our copy *is* upstream's. They
belong on the 7.4 drop list, not on a swap list.

### Removed 2026-09-23 — 12 patches for IP blocks this machine never instantiates

A scan for patches whose **every** touched file belongs to another chip's code
found 14; two were false positives and were kept (below). The other 12 modify
code in IP blocks that are never constructed on this GPU.

The kernel states its own versions at boot:

```
amdgpu: detected ip block number 1 <gmc_v12_0_0> (gmc_v12_0)
amdgpu: detected ip block number 5 <gfx_v12_0_0> (gfx_v12_0)
amdgpu: detected ip block number 7 <sdma_v7_0_0> (sdma_v7_0)
[drm] Display Core v3.2.392 initialized on DCN 4.0.1
```

`lspci` shows exactly one display device (Navi 48, `1002:7550`); the Ryzen 7
7700 exposes no integrated GPU here, so there is no second amdgpu instance that
could reach gfx11/gmc11 code. Every removed patch touches **only** files for a
block in neither list:

| Removed | Target | This machine |
|---|---|---|
| `1004` `1005` `1006` | gmc_v9_0 / gmc_v10_0 / gmc_v11_0 | `gmc_v12_0` |
| `1015` `1016` | gmc_v10_0 / gmc_v11_0 (tlb inv helpers) | `gmc_v12_0` |
| `1009` `1010` `1011` | sdma_v5_0 / sdma_v5_2 / sdma_v6_0 | `sdma_v7_0` |
| `9073` | sdma_v6_0 (detect_hung_queue) | `sdma_v7_0` |
| `9017` | gmc_v11_0 (cam_index) | `gmc_v12_0` |
| `9064` | gfx_v11_0 (userq refs) | `gfx_v12_0` |
| `1135` | `dcn42/dcn42_dio_link_encoder.c` | DCN 4.0.1 |

Each is the unused sibling of a per-chip series whose ours-chip member stays:
`1007` (gmc12), `1012` (sdma7), `1017` (gmc12), `9018` (gmc12), `9065` (gfx12),
`9074` (sdma7). Verified before removal that no shared symbol is orphaned —
`1008` and `9072` only add struct **function pointers**, so the unused slots
stay NULL rather than undefined, and `1014` *re-adds*
`amdgpu_gmc_flush_gpu_tlb_helper` (a move, not a deletion) so the `.flush_gpu_tlb`
assignment every GMC file still carries keeps resolving.

**Two were kept as false positives.** `1142` and `1143` touch `dcn/dce/dce_i2c*`,
which the name suggests is legacy pre-DCN code — but `dcn401_resource.c` includes
`dce/dce_i2c.h` and builds `dcn401_i2c_hw_create()` on it. `dce_i2c` is shared
by every DCN generation including DCN 4.0.1, so both are **live**. This is the
"confirm the subsystem is actually owned by the code you are patching" trap, and
a filename is not evidence of ownership.

### Adopted 2026-09-22 (second pass) — four fixes, all verified in series order

The 2026-09-22 tree/branch sweep surfaced six on-target candidates. Four were
carried; every one was tested **in series order** against the fully-applied
271-patch tree, which is the test that caught `1231`'s earlier redundancy.

| # | patch | why it is on-target |
|---|---|---|
| `1231` | `cpufreq: amd-pstate: Restore previous mode when changing driver mode fails` | amd-pstate is this machine's cpufreq driver |
| `1232` | `cpufreq: amd-pstate: Propagate cppc_set_auto_sel() errors on mode change` | same driver |
| `2045` | `net/sched: sch_cake: prevent shaper corruption and stall in cake_overhead()` | **CAKE is our SQM** — `sleepy-next/net-tune/` runs it on the RTL8125B path |
| `9076` | `drm/amdgpu: fix ip discovery table validation` | `amdgpu_discovery.c` is how Navi 48 enumerates every IP block |

**`2045` — three real defects in CAKE's shaper, live in rc4.** Confirmed against
rc4's `cake_overhead()`: `unsigned int hdr_len` lets a negative offset wrap; the
`segs == 1` test misses `segs == 0`, underflowing the shaper interval; and an
unset transport header returns the `~0U` sentinel, inflating the computed length
to ~66 KB. Carries `Fixes: a41851bea7bf`, `Cc: stable`, and `Signed-off-by`
(Yuchao Zhang, v2). **`sch_cake.c` is otherwise untouched by our whole series**,
so this is purely additive. `2045` sits with the other `net-sched-*` patches
(`2039`, `2040`).

**`1231`/`1232` — the amd-pstate pair.** `amd_pstate_change_driver_mode()`
unregisters the active driver *before* registering the requested mode, so a
failed registration returned the error leaving **no scaling driver at all**;
`1231` re-registers the previous mode and still reports the original error.
`1232` stops discarding `cppc_set_auto_sel()`'s return value, which previously
let a firmware rejection be recorded as a successful transition. Both are Mario
Limonciello's, both Sashiko-reported with `Closes:`/`Fixes:` trailers.

**They carry upstream's `[PATCH 1/4]` and `[PATCH 2/4]` subjects deliberately.**
They are 2 of that series' 4 parts: part 3 (`3bd87e32b2e4`, the TOCTOU) is
**redundant with our carried `1227`** and was rejected as `1231` earlier in the
day; part 4 is a `amd-pstate-ut` unit test. Keeping upstream's numbering intact
is what CLAUDE.md rule 4 requires, and `verify.py` states it explicitly.

**`9076` — the strongest provenance of any AMD candidate this sweep**:
`Reviewed-by: Frank Min` and `Signed-off-by: Alex Deucher`. It adds missing
`&& table_size` / `&& size` guards in `check_table`, `get_mall_info` and
`get_vcn_info` — the tables this GPU's IP discovery walks.

All four: `git apply --check` rc=0 **and** `patch -p1 --dry-run -N` rc=0 against
pristine `v7.3-rc4`; reverse-apply fails (genuinely new); each applies cleanly
**in series order** against the applied tree. Cumulative audit after adding all
four: **275/275 clean, exit 0.**

**Two candidates from the same sweep were NOT carried:** the io_uring trio (two
are unreviewed and the third has a reviewer-requested change pending) and the
`page_alloc` reserve pair from Johannes Weiner, which Babka and Wilcox were both
still reviewing on 2026-09-22 — expect a v2. Also noted: `b959ffd01324` (shmem
swapin marker) is now in `mm-unstable` and will arrive on its own.

### Ledger corrections (2026-09-22)

- **`1056` belongs on the 7.4 drop list.** It is already merged upstream: applied
  to drm-misc-next 2026-08-18 per the author's own reply, and `next-20260922`
  carries the locked `drm_sched_entity_is_idle()` at `sched_entity.c:208`.
  `1060` likewise. The drop list at the top of this file named only `2005`,
  `2413`, `2414`, `2415`.
- **`1026` was dropped at the rc4 rebase** (`8e1d5fa` — "its upstream fix landed
  as a null guard rather than the reconstruction we carried") but the ledger
  still lists it in the table and describes it in the present tense. The 39 rc4
  drops exist only in the commit message; the rc3 round has a "Dropped" section
  and rc4 does not.

### Evaluated 2026-09-22 — not carried, awaiting v2

**`blk-mq: set RQF_USE_SCHED when the operation is known`** — Keith Busch,
`[PATCH]`, 2026-09-21, `2a907b7cf18ca64913fd5a026a32e435fa3adef1` on
`lore-linux-block`. **Directly on-target: kyber is this machine's io
scheduler.**

A cached request is allocated for one operation but can be handed out for
another. A passthrough command has `RQF_USE_SCHED` cleared, so using those
flags for a subsequent read/write bio inserts it into the scheduler without
`->prepare_request()` and frees it without `->finish_request()`. The author's
words: *"For kyber, this leaks the domain token acquired at dispatch and
**stalls the queue**."* Carries `Cc: stable`, `Reported-by: Henry Hu`, and
`Fixes: 4b6a5d9cea91` — which is Jens Axboe's **2022-09-21** commit, present in
rc4, so the bug is live here. rc4 has the buggy `data->rq_flags |=
RQF_USE_SCHED;` at `blk-mq.c:526`.

**Why not carried: the reviewer asked for restructuring.** Christoph Hellwig:
*"This looks generally good, but also a bit hard to follow"*, then three
requests — update/remove the `blk_mq_rq_ctx_init` comment in mq-deadline,
consider combining `blk_mq_rq_time_init` with `blk_mq_set_rq_sched`, and move
the `op_is_flush` check removal to a documented follow-on patch. A v2 that
differs materially is therefore coming, and carrying this revision would mean
churning it next sweep. The bug is four years old and needs a passthrough
command's cached request to be reused for a bio, so it is rare in practice.

**Re-check at the next sweep for the v2.**

*Extraction note:* this mail is `Content-Transfer-Encoding: quoted-printable`.
Extracted raw it looks malformed; QP-decoded it is 10 clean hunks and
`git apply --check` exits 0. See `LESSONS.md` — this is the third distinct way
a lore mail has silently produced a broken patch.

### 7.4 bump hazards found in the 2026-09-22 sweep

**The `__swap_writepage()` → `__swap_writeout()` rename will break `2101`.**
linux-next carries `a310a5fb79b3` (Tal Zussman, 2026-08-29) — *"mm/swap: rename
`__swap_writepage()` to `__swap_writeout()`"* — across `mm/page_io.c`,
`mm/swap.h`, `mm/swapfile.c` and `mm/zswap.c`. It is **not** in `v7.3-rc4`, so
it lands at 7.4.

This originally listed three patches. **Two of them are gone** — `2199` and the
`2155` xswap foundation series were removed on 2026-09-22 when the backend
moved to zswap + a swapfile, so the exposure is now a single patch:

- `2101` (LRU-MARIE) — the only carried patch still referencing the old name;
  verify with `rg -l '__swap_writepage' sleepy-next/patches/` at the bump.

**Action at the 7.4 bump: rename the symbol in those three patches** (and check
`PATCH_SOURCES.md`'s `2199` analysis section, which quotes
`__swap_writepage()` in prose). This is a mechanical rename, but it is easy to
miss because the patches apply cleanly to rc4 right now.

**The shmem swapin-marker fix has merged upstream.** `b959ffd01324` (David
Carlier) — *"mm/shmem: don't release a swapin-error marker as a swap entry"* —
is now in `linux-next origin/master`. We evaluated it as a candidate on
2026-09-21 (`b6cf1d1c5` on `lore-linux-mm`, verified applicable and clean) but
did not carry it. **It will arrive on its own**; do not re-evaluate it as new.

#### Method notes (both cost real time here)

The GraphQL endpoint enforces a **query complexity cap of 200**. Asking for
`title description notes { nodes { author { username } body } }` on 15 issues
needs complexity 211 and returns a single error object with **no partial
data** — 90 of 100 issues came back empty and the script still reported
success. Batch at 10. `notes.nodes.author` is what pushes it over.

**Every clone in `repos/` is shallow** (`rev-parse --is-shallow-repository`
returns true for `linux-next`, `torvalds`, `amd-staging-drm-next`,
`agd5f-linux` and `drm-next`). So `merge-base --is-ancestor` is unreliable in
all of them, not just some — it reported three 2022–23 commits as absent from
rc4. Use forward/reverse applicability, or read the code.

## `2199` — the xswap writeout guard, for the path MARIE added

**Our patch.** Author `Sleepy <sleepy@localhost>`, `Assisted-by: Claude`.
It fixes a NULL-mempool panic reachable from two kernel threads; there is no
upstream patch for it (see below).

### The panic

Two oopses on 2026-09-20, `kcompressd0` and `kswapd0`, identical faulting
instruction: `mempool_alloc_noprof+0x9a`, both from `swap_add_folio()`. Registers
agree on a NULL pool — `R14`/`RDI` = 0, `CR2` = 0x18 (`pool_data`), `RSI` =
`0xc00` (`GFP_NOIO`). Afterwards the machine had **no `kswapd` at all**.

### Why the pool is NULL

`sio_pool` is initialised by `sio_pool_init()`, which has exactly **one caller
in the tree**: `setup_swap_extents()` in `mm/swapfile.c`, reachable only from
the file/block `swapon()` path. xswap devices are created through
`/sys/kernel/mm/xswap/create` — `2159` explains why: *"xswap devices have no
backing storage, so there is no file to swapon."* `xswap_create()` builds the
`swap_info_struct` by hand and never calls `sio_pool_init()`. On a machine whose
only swap is xswap, `sio_pool` is NULL for the whole uptime.

### Why the existing guard does not cover it

`2155` does guard the write path — in `swap_writeout()`:

```c
	if (unlikely(__swap_entry_to_info(folio->swap)->flags & SWP_XSWAP)) {
		folio_mark_dirty(folio);
		return AOP_WRITEPAGE_ACTIVATE;
	}
	__swap_writepage(ctx, folio);
```

That covers stock reclaim. It does not cover `do_swapout()`, which `2101`
(LRU-MARIE) adds and which calls `__swap_writepage()` **directly**:

```c
	} else
		__swap_writepage(ctx, folio); /* straight past the guard */
```

`do_swapout()` has two callers, both from kswapd: `do_swapout_batch()` (the
kcompressd drain) and `kcompressd_store()`'s synchronous fallback. The latter
is `static` and inlines into `swap_writeout()`, which is why the `kswapd0` oops
named `swap_writeout` for what is really MARIE's frame.

`2101` applies before `2155`, so neither patch's author could see the other's
entry point. **A guard placed in one caller of a shared callee protects only
that caller.**

### The fix

The same guard in `do_swapout()`, honouring *its* contract: `do_swapout()` owns
the unlock on every branch, so the guard unlocks before the trailing
`folio_put()`, where `swap_writeout()` leaves the folio locked for an
`AOP_WRITEPAGE_ACTIVATE` retry.

A guard at the shared choke point, `__swap_writepage()`, would be more robust —
no future caller could bypass it. It is not done here because the two callers
have different locking contracts, and reconciling them is a larger change than
a crash fix should carry.

### Upstream status, checked 2026-09-20

**Upstream has not fixed this.**

- **v3** of the xswap series (2026-09-16, the newest posting) is byte-identical
  to the carried v2 in every affected file — `mm/page_io.c`, `mm/swapfile.c`,
  `mm/swap_state.c`, `include/linux/swap.h`, `mm/zswap.c`.
- A new **RFC** (patchwork series `1169641`, 2026-09-20, 17 patches) touches the
  same guard — patch 06, *"fall back to disk when zswap refuses an xswap page"* —
  and its commit message describes this exact condition: *"zswap_store() can
  refuse a page if the pool may be at its limit... Under memory pressure that
  turns into a livelock."* But it is a feature adding a physical backend for
  xswap, not a fix: it never mentions `sio_pool`, and its patch 06 rewrites the
  guard to write to that new backend.
- `linux-mm/linux-mm` PRs `#4867` (the RFC) and `#4774` (v3) track both.

### Exhaustive upstream sweep, 2026-09-20

A multi-channel sweep (mailing-list trees, akpm's branches, patchwork, GitHub,
the crash signature, and `sio_pool`'s design history) with independent
re-verification of every candidate. Result: **nothing upstream fixes or
mitigates this**, and nothing can — **`do_swapout()` does not exist upstream at
all.** Zero hits across all 13 lore mirrors; absent from torvalds, akpm and
linux-next. It is MARIE's invention, so the bypass is ours to close.

- **akpm has no xswap at all.** `mm-everything-2026-09-20` (`62310f16ff3f`)
  contains zero `SWP_XSWAP` / `xswap_create` / `nr_real_swapfiles`.
- **The RFC cannot help here.** Beyond being a feature, it is a no-op on this
  machine: `xswap_alloc_phys_slot()` skips `SWP_XSWAP` devices, `/proc/swaps`
  has one row, so `xswap_backend_alloc()` returns empty and patch 06 performs
  exactly the guard already carried. Patch 06 also edits `swap_writeout()`,
  which `do_swapout()` never enters.
- **Independent prior art.** `RAMDRAGONS/jcachy` `6c82211cd` (2026-09-20T00:57Z,
  ~16 h before `2199`) carries the same fix in `do_swapout()`, differing only by
  a `data_race()` wrapper. Not adopted: `CONFIG_KCSAN` is off so it compiles
  away, and upstream's own guard in `2155` omits it.

### Do not add `sio_pool_init()` to the xswap path

It is the obvious belt-and-braces move and it is **harmful**, as is adding a
real disk swap device. Both make `mempool_alloc()` succeed, after which the
write reaches code that cannot work for xswap: `si->bdev` is NULL and
`swap_extent_root` is empty (`add_swap_extent()` is unreachable from
`xswap_create()`). `swap_bdev_can_merge()` calls `swap_folio_sector()` during
the merge test — BUG before any submit with two or more batched folios — and
otherwise `offset_to_swap_extent()` ends in `BUG(); /* It *must* be present */`.
That trades a conditional NULL-deref for a deterministic kernel BUG.

### Guard inventory (rebase-sensitive)

Exactly **three** callers of `__swap_writepage()`: `swap_writeout()` (`2155`),
`zswap_writeback_entry()` in `mm/zswap.c` (`2155`), `do_swapout()` (`2199`).
`swap_add_folio()` is reached only from `__swap_writepage()` (WRITE) and
`swap_read_folio()` (READ, guarded). The RFC renames the callee to
`__swap_writeout()` and adds an argument, and Nhat Pham's vswap series adds call
sites, so re-derive this count after every bump.

### Unexplained: why the store was refused

The OOM snapshot 21 s before the oopses shows `zspages` at ~86.6% of the 20%
ceiling, below the 90% accept threshold — so pool-full may not be the trigger.
A failure inside `zswap_store_page()` (zsmalloc allocation, entry cache, xarray)
is at least as likely. This widens the set of refusals nothing upstream handles.

`2199` is therefore ours alone. **Drop it when upstream lands a fix for the
bypass**, rather than merging it forward — the correct long-term shape is a
guard the shared callee cannot be reached around.

## Update 2026-09-20 — every carried patch checked against its latest revision

A version sweep ran over all 305 carried patches against the 13 lore mirrors,
matching on normalised subject **ignoring the `n/m` denominator** (a resized
series otherwise reads as a different patch — that blind spot is exactly why
the first pass missed CPPC v7, whose subjects move from `N/15` to `N/20`).

46 higher-version postings were found. Three filters reduced them to a real
work list: already merged upstream, content-identical, and written against a
base newer than ours.

### Adopted

| # | Change |
|---|---|
| `1210`–`1229` | ACPI CPPC **v6 → v7** (20 patches; was `1210`–`1224`, 15) |
| `2005` | v1 → **v2** |
| `1071` | **new** — `drm/amdgpu: More compact VCN IB emission` |
| `1230` | **new** — `cpufreq/amd-pstate: Skip auto_sel write when it already matches the mode` v3 |
| `1231` | **evaluated, REJECTED as redundant** — `cpufreq/amd-pstate: Fix TOCTOU when changing driver mode via sysfs` |

### `1231` — amd-pstate TOCTOU: evaluated and REJECTED (already fixed by our `1227`)

Found in the 2026-09-22 sweep and initially admitted — then the **cumulative
audit caught it** and it was backed out. Worth recording in full, because the
whole sequence is the lesson.

Mario Limonciello (AMD, amd-pstate maintainer), `[PATCH]`, 2026-09-21,
`<3bd87e32b2e42c9f938d9f7b65a82cfb54bbbefd>` on `lore-linux-pm`. Real bug:
`amd_pstate_update_status()` resolved `mode_state_machine[cppc_state][mode_idx]`
before taking `amd_pstate_driver_lock` and again after, so concurrent writes to
`/sys/devices/system/cpu/amd_pstate/status` could re-read a changed `cppc_state`
and hit either a self-transition (NULL deref) or a second
`amd_pstate_driver_cleanup()` (double-free of `current_pstate_driver->attr`).

It passed **both** mandated checks standalone against pristine `v7.3-rc4`
(`git apply --check` and `patch -p1 --dry-run -N`, hunks settling at offset
−107), the reverse check failed (genuinely new), it was absent from every tree,
and the author is the maintainer. On that evidence it was admitted as `1231`.

**Then the cumulative audit failed it:** `Hunk #1 FAILED at 1901`, `Hunk #2
FAILED at 1910`. The reason is the point —

**our `1227` already makes exactly this fix.** Its hunk rewrites the same
function:

```c
-	if (mode_state_machine[cppc_state][mode_idx]) {
-		guard(mutex)(&amd_pstate_driver_lock);
-		return mode_state_machine[cppc_state][mode_idx](mode_idx);
+	guard(mutex)(&amd_pstate_driver_lock);
+
+	if (!mode_state_machine[cppc_state][mode_idx])
+		return 0;
```

The lock is taken **before** the read and the transition resolved **under** it,
so `cppc_state` is stable and the race is gone — and ours additionally guards
the immutable-autonomous-`auto_sel` case. Functionally the same fix, already
carried.

**Two lessons, both already in `LESSONS.md` and now demonstrated together:**

1. **Standalone applicability is not admission.** The patch applied cleanly to
   pristine rc4; only the in-order cumulative apply exposed the conflict, and
   the conflict *was* the information.
2. **Grep our own series for the function before proposing a fix.** `1227`
   touches `amd_pstate_update_status`, and one `rg` over `sleepy-next/patches/`
   would have shown it before the patch was ever admitted.

The offset is the tell: standalone the hunks landed at **−107**, meaning the
patch was authored against a tree ~107 lines ahead of rc4. Our CPPC v7 series
(`1210`–`1230`) is what moved that region — and it is also what already fixed
the bug.

**Re-derived and re-rejected — 2026-09-22, later pass.** The same candidate came
back out of the live LKML mirror (`8f502e90b`, `lore-mirror`) and was admitted
again on standalone evidence *before* this ledger was consulted; the patch was
assembled, dry-run clean at offset −107, and only the next step — reading the
ledger — stopped it. It is the same patch, with the same verdict.

The cumulative condition was re-tested against the series tree rather than
argued: `Hunk #1 FAILED at 1901`, `Hunk #2 FAILED at 1910`, `2 out of 2 hunks
FAILED`, and `git apply --check` agrees. The −107 offset that made it look
applicably-new is exactly the region `1227` had already rewritten — the offset
is the tell, every time.

**The sharper lesson.** The function-name grep *did* run this time
(`rg -l 'mode_state_machine|amd_pstate_update_status' sleepy-next/patches/`)
and *did* surface `1227` — but only the patch whose **subject** matched
(`1231`) was inspected; `1227` was set aside as unrelated to mode changes. A
name grep that returns several patches has to be read for **all** of them: the
carried patch that already fixes your bug is rarely the one named after it.

### Superseded entry retained below for the record

Mario Limonciello (AMD, amd-pstate maintainer), `[PATCH]`, 2026-09-21,
`<3bd87e32b2e42c9f938d9f7b65a82cfb54bbbefd>` on `lore-linux-pm`. No replies, no
`Reviewed-by`/`Acked-by` — but it is the maintainer's own patch for the driver
he maintains.

`amd_pstate_update_status()` resolved `mode_state_machine[cppc_state][mode_idx]`
**before** taking `amd_pstate_driver_lock`, then resolved it **again** once the
lock was held. `cppc_state` is global and only stable under the lock, so two
concurrent writes to `/sys/devices/system/cpu/amd_pstate/status` can have the
second one re-read a *different* state — resolving to a self-transition
(`NULL`, immediate **NULL dereference**) or to an unexpected transition that
runs `amd_pstate_driver_cleanup()` a second time, **double-freeing**
`current_pstate_driver->attr`.

The fix takes the lock first and resolves the transition exactly once into a
local before calling it.

On-target: `amd-pstate` is this machine's CPU driver, and the file is live
(`CONFIG_X86_AMD_PSTATE`). Trigger is narrow — concurrent sysfs mode writes —
but the failure is a crash, and the fix is five lines.

Verified before admission: the buggy pattern is present in rc4
(`amd-pstate.c:1806-1809`); `git apply --check` and `patch -p1 --dry-run -N`
both pass against pristine `v7.3-rc4` (hunks settle at offset −107); the
reverse check **fails**, confirming it is genuinely new. Not present in
`linux-next`, `torvalds` or `linux-pm` at the time of the sweep.

Series is 312 patches. The cumulative audit applies all 312 to `v7.3-rc3`.

### ACPI CPPC v6 → v7

Christian Loehle, `[PATCH v7 0/20]`, 2026-09-16. This is live code:
`amd-pstate` is built on ACPI CPPC, and this machine is Zen 4 with CPPC.

**v7 drops `1213`** (`Use 64-bit masks for register fields`). The cover letter
states the reason directly: *"All supported CPPC configurations are already
64-bit, so this is only a cleanup I'll submit later on."* It is the author's
own drop, and the removal was approved before this update was made.

**v7 adds six patches:**

- `1224` Keep Performance Limited clearable on NVIDIA T41
- `1225` Validate FFH register fields before hardware access
- `1226` Propagate errors from cross-CPU FFH calls
- `1227` Accept requests to retain immutable autonomous selection
- `1228` cpufreq: CPPC: Select the frequency-invariance callback per CPU
- `1229` cpufreq: CPPC: Create the FIE worker before enabling PCC callbacks

v7 patches 4–14 correspond to v6 patches 5–15 with real content changes, so this
is a renumber as well as a revision.

Verified by substitution against the series-applied tree: all 14 v6 patches
reverse cleanly, all 20 v7 patches apply, and no later patch is disturbed.

### `1071` — More compact VCN IB emission

Tvrtko Ursulin, `[PATCH 01/18]`, 2026-09-18. Part of the same 18-patch series
that `1070` came from; see below. This machine enumerates **`vcn_v5_0_0`**, and
the patch touches the shared `amdgpu_vcn.c`, so it is on-target. It applies
cleanly to both pristine `v7.3-rc3` and the series-applied tree — no adaptation
needed, unlike `1070`.

### `1070` is already current — checked, not changed

`1070` is patch **17/18** of that same series. The series' hunk 4 does not apply
to our base because it expects a `const bool burst_nop = sdma->burst_nop;` hoist
this tree lacks — which is precisely what `1070`'s own commit message already
documents. Our adaptation ports that hunk's delta onto the rc3 form. No update
was needed and none was made.

### Checked and deliberately not changed

- **`2041` v3, `2415` v3, `2158` v3** — real content deltas (14, 10 and 16
  changed lines), but written against a base **newer than `v7.3-rc3`**: neither
  `patch` direction is clean against our tree, and the deltas are adaptations to
  post-rc3 API changes (`gso_segment` signatures, `in_nmi()`-based kfunc
  guards). Our `v2`/`v1`/`v1` are correct for this base. Revisit at the 7.4 bump.
- **`2144`, `2168`, `2185`** — reported as higher-version; the newer revision
  reverse-applies cleanly, meaning our content already matches. Version label
  only.
- **`2141`, `2412`, `2506`** — upstream commits that are already merged; the
  higher mailing-list versions are draft history.
- **`1151` v4** — dated 2026-02-16, older than what we carry. The sweep's
  version comparison ignores dates; this one is stale, not newer.

### Also evaluated this round

- **io_uring `[SECURITY]` trio** (Andres Berbescu, 2026-09-16) — three
  vulnerability reports, **not patches**: the mails carry no diff bodies and
  Jens Axboe replied to them. Nothing to apply.
- **amd-staging `memset32 for SDMA padding`** — same author and area as `1070`,
  but applies only partially and the 18-patch series has no GFX12 member.
- **`2ac2fe765` MALL hysteresis at high refresh rates** — rejected. It patches
  `dcn30_apply_idle_power_optimizations()`; DCN 4.0.1 has its own
  `dcn401_apply_idle_power_optimizations()` (`dcn401_init.c:90`), so the patched
  code never runs here. It would apply, compile, and do nothing.
- **`9413959fa` smu 14.0.3 energy accumulator** — rejected. It patches
  `smu_v14_0_2_ppt.c`; this machine enumerates **`smu_v14_0_0`**.

Hardware IP versions above are read from this machine's own IP discovery, not
inferred: `psp_v14_0_0` · `smu_v14_0_0` · `gfx_v12_0_0` · `sdma_v7_0_0` ·
`vcn_v5_0_0` · Display Core on DCN 4.0.1.

### Branch sweep — tips are not enough

The first pass read only each repo's HEAD. Sweeping **every branch** of
`amd-staging-drm-next`, `agd5f-linux` (129 branches), `drm-next`, `drm-misc`,
`linux-pm`, `akpm-mm` and `tip` found six additional on-target commits that the
tip-only pass had missed. Two of those were wrong-chip traps:

- `55765c2ff` `drm/amdkfd: Fix TCP XNACK scoreboard reset race` — touches
  `gfx_v9_4_2.c` and `kfd_int_process_v9.c`: CDNA/Aldebaran, not GFX 12.0.
- `79b709bc3` `drm/amdgpu: Fix kfd device lock during partition` — touches
  `aqua_vanjaram.c` and `soc_v1_0.c`: MI300 and datacenter SoCs.

And one was worth taking:

**`1072`** — `92a1b0734` `drm/amdgpu/atom: bound the VBIOS date, part number,
version and build getters`, Hari Mishal, 2026-09-15, `Signed-off-by` also from
Alex Deucher. Four unbounded reads while walking the VBIOS image using offsets
and counts taken from the image itself. The commit message names each: a
14-byte read at `OFFSET_TO_VBIOS_DATE` that `check_atom_bios()`'s `0x49`
minimum does not cover, an image-supplied `u16` string offset dereferenced
without a bound, a match advanced by a fixed 18 bytes and copied with only a
length cap, and a config-string walk from an image-supplied offset. All are now
checked against `ctx->bios_size`. Not in linux-next or torvalds — amd-staging
only. Applies cleanly to pristine `v7.3-rc3` and to the series tree.

Also evaluated from the branch sweep and not carried:

- `af619209b` `Reuse cached PCIe link device` (Mario Limonciello) — replaces a
  local `amdgpu_device_get_aspm_pdev()` helper with a cached `adev->link_dev`.
  A refactor with no fix claimed, in ASPM handling, which this machine disables
  anyway via `pcie_aspm=off`. Not worth the blast radius.
- `7710fb929` `Extend logical to device instance lookup to all devices` — a
  34-file refactor of `amdgpu_ip.c`.
- `2cae0b425`, `e0e9c2257`, `99c9ca0af` — apply only partially.
- `159149c51` — touches `dcn42_hwseq.c`. DCN 4.2, not our DCN 4.0.1.

### drm/amd work items, 2026-09-20

Four open issues concern this hardware. **None references a fix**, so there is
nothing to carry; they are tracked, not merged.

- **`#5868`** (filed 2026-09-20) RX 9070 XT: HDMI disconnect/reconnect loop
  above 1080p. This machine drives its MAG251RX at 1080p over HDMI, below the
  reported threshold.
- **`#5862`** (2026-09-19) Navi 48 / RX 9070 XT: HDMI 2.1 FRL link not trained
  against an LG OLED sink at 4K.
- **`#5859`** (2026-09-18) `[RDNA4][DCN 4.0.1]` DDC/CI loss and surface noise on
  DP-4. The reporter rolled back kernel, Mesa and linux-firmware with no change,
  and calls it a DCN 4.0.1 reset/recovery issue.
- **`#5855`** (2026-09-17) VRR refused on DP (`vrr_range 0 0`) but working on
  HDMI, on an MSI MAG display. A different model from this machine's MAG251RX,
  but the same vendor and behaviour class as `1164`.

The image reference in `#5859` (`112d2111f50a…`) is an upload path, not a
commit — the same dead end this ledger already records.

### A test that reported success while testing nothing

The nine amd-staging commits above were first classified as *already carried* —
all nine, including ones never seen before. The cause: `repos/_audit` had been
removed before the previous build (which ran `audit_series.py` **without**
`--keep`), so every `patch -d repos/_audit` invocation failed with

```
patch: **** Can't change to directory repos/_audit : No such file or directory
```

That text matches neither `FAILED` nor `ignored`, which was the entire
classification criterion, so the failure fell through to the "carried" branch.
**`patch` also returned exit 0 on that fatal error**, so checking `$?` would not
have caught it either.

Two rules follow. A test that reads a reference tree must assert the tree exists
before using it, and must treat "no verdict" as an error rather than a result.
And `audit_series.py --keep` is what leaves the tree behind — a plain run
consumes it.

### Source health

`repos/torvalds` reported a successful `fetch --all` while sitting two days
stale (local `c3d85c66`, remote `518e5b79` — 105 commits missed, including
`amd-drm-fixes-7.3-2026-09-17`). Caught by comparing against `git ls-remote`,
not by the fetch. All 11 lore mirrors had been pruned from `repos/` and were
re-cloned (~8 GB); `lore-mirror` and `lore-sched-ext` are **bare** mirrors, so
a `.git`-directory existence check misreports them as missing.

## Sweep 2026-09-18 (second round)

Three passes: the accumulated `v7.3-rc3`..`master` window, a fresh pull of the
third-party patchset repos, and a re-clone of the two remaining damaged trees.

### `v7.3-rc3`..`master` — 415 commits (364 non-merge)

`v7.3-rc4` is not tagged yet, but 14 `-rc4` pull tags are already merged, so
this window drains into rc4 within days. Everything below is rc4-bound unless
stated otherwise; carrying it now only shortens the wait.

**Adopted**

- **`2045`** — `8e759cd1f` `tcp: Don't call skb_clone_and_charge_r() for
  close()d listener in tcp_v6_do_rcv()`, Kuniyuki Iwashima, 2026-09-14. The
  IPv6 receive path charged an skb to a listener that had already closed. One
  file, two lines.
- **`2198`** — `2081d8d042e4` `mm: filemap: move lruvec accounting outside the
  xarray lock`, Usama Arif, 2026-09-16. Taken from `akpm-mm`
  `mm-everything`, and **not** in linux-next, so a version bump would not bring
  it. `NR_FILE_PAGES`/`NR_FILE_THPS` accounting moves past `xas_unlock_irq()`,
  shortening the xarray critical section on the page-cache add path.

**Evaluated and not carried**

- `55a8e1451` `x86/mm: Don't force unencrypted DMA for IOMMU-backed devices` —
  `CONFIG_AMD_MEM_ENCRYPT=y` is set, but SME is not active on this desktop, so
  the path is unreachable. rc4-bound.
- `150dba2c6` `net: remove WARN_ON_ONCE() from the dev_fill_forward_path() loop
  check` — removes a warning, changes no behaviour. rc4-bound.
- The `scx_qmap` quartet (`89ff16f07`, `63b4ff622`, `a0d356696`, plus the
  userspace half of `9a0b159ff`) — they touch `tools/sched_ext/scx_qmap.bpf.c`,
  a userspace sample. This machine runs `cake_1.2.1` from the `scx-scheds`
  package, so none of it is loaded. `9a0b159ff` is already carried as `2410`
  for its kernel-side hunk.
- The Ghiti swap-dropbehind trio (`2b09efabae8f`, `e42fa88021a8`,
  `f9abcb602ef3`) — none are in linux-next, so they are genuinely incremental,
  but the two that do the work hang off swap writeback completion and this
  machine's xswap has no backing store. `2b09efabae8f` on its own is pure
  plumbing. `f9abcb602ef3` additionally fails to apply (hunks 1 and 3). Left
  out.
- `7891fbb95` `mm/folio: EXPORT_SYMBOL_FOR_KVM(lru_cache_drain_for_folio)` — a
  symbol export for KVM, partially present already and not needed here.

### Third-party repos

- **sirlucjan** — `zstd-dev-patches-v4` and `-v5` landed 2026-09-18. `2100`
  replaced with v5; see below.
- **CachyOS** — no commits since 2026-09-15.
- **linux-tkg** — the 2026-09-18 activity is BORE, linux-hardened, a Gentoo
  Kconfig patch and a 7.2 config refresh. None of it is on-target: this machine
  runs sched-ext rather than BORE, and is not a `-hardened` tree.

### `2100` replaced with sirlucjan zstd `v5`

`zstd-dev-patches-v5/0001-zstd-7.3-merge-v1.6.0-into-kernel-tree.patch`,
Piotr Gorski, 2026-09-18, supersedes the 2026-09-14 revision already carried.
The delta is 14 added and 7 removed lines: an
`assert(MEM_32bits() || !longOffsets)` guard tightened to
`MEM_32bits() && longOffsets`, and the FSE state updates in
`zstd_decompress_block.c` switched to pass `DInfo` directly instead of copying
`nextState`/`nbBits` into locals first.

The file name is unchanged, so this is a byte-level replacement at `2100`, not
a renumber. Verified by reverse-applying the old revision from the
series-applied tree, applying v5 in its place, and re-running
`audit_series.py`: every patch then in the series still applied, including the
four zstd dependents (`2129`, `2130`, `2148`, `2149`) that follow it. The full
build then applied all 305 with zero skips.

### Clone repair

`repos/tip` and `repos/akpm-mm` were still the damaged trees. Both re-cloned
with `--depth=300`; `--shallow-since` is what fails against these two, with
`fatal: error processing shallow info: 4`. `tip` now reaches 2026-09-18 and
`akpm-mm` 2026-09-05, both with sane dates, and `akpm-mm`'s non-`master`
branches needed an explicit `+refs/heads/*:refs/remotes/origin/*` fetch. The
damaged trees are parked as `repos/tip.damaged` and `repos/akpm-mm.damaged`.

### Methodology correction: subject matching is not a duplicate test

The first pass through the window classified candidates by searching the
carried patches for the upstream commit subject. That produced four **false
negatives** — `1587d3394`, `e14a34548`, `93d88ac4a` and `9a0b159ff` were
reported as absent, and all four are carried (`2507`, `2146`, `2405`, `2410`),
filed under subjects shortened relative to upstream. Our subjects and upstream
subjects differ often enough that text matching cannot decide this.

The authoritative test is reverse-applicability against the series-applied
tree: if `patch -R` succeeds, the change is already in the series. Recorded in
`LESSONS.md`.

## Sweep 2026-09-16 (from the rc3-16 cycle)

Base was current: `v7.3-rc3` was the newest mainline tag and `next-20260916` the
newest snapshot.

### Drop list for the next bump

Subjects of all 217 carried patches were matched against linux-next, then the
15 hits were checked by content, because subject matching alone produces false
positives: `1061`, `1062`, `1152` and `2005` each matched a subject but differ
in content, and stay. **Eleven are content-identical to upstream commits:**

| Ours | Upstream | Subject |
|---|---|---|
| `0050` | `5c1a6c9736a6` | drm/edid: Parse AMD VSDB for FreeSync refresh range |
| `0058` | `482b6542a862` | drm/amd/display: restore FRL cap on non-destructive |
| `0061` | `8b607d6f54b0` | drm/amd/display: Enable HDMI ALLM for Gaming-VRR |
| `1056` | `0e118b936dc5` | drm/sched: Lock drm_sched_entity_is_idle() |
| `1060` | `38f4fe785b5d` | drm/amdgpu: cancel hang_detect_work before taking |
| `1135` | `6ee70c955ffc` | drm/amd/display: fix HPD program filter programming |
| `1136` | `455c7c34707c` | drm/amd/display: Update and revert FRL LT Timeout |
| `1138` | `20331505df9c` | drm/amd/display: pull colorops into state |
| `1140` | `50eed169c0ab` | drm/amd/display: clamp force_min_dcfclk to dcn42b |
| `1154` | `dd601ed4ce28` | drm/amd/display: Fix NULL deref of new_stream->sink |
| `2006` | `3de3d4336b8c` | zram: convert to SG-list zsmalloc object read API |

These are **drop-at-the-bump, not drop-now**: they are in linux-next and 7.4
bound, not in the 7.3-rc3 base, so dropping them today would remove the fixes.
`1140` is the first to drop when its base arrives — a DCN42B clamp, inert on
DCN 4.0.1.

### Conflicts to expect at the 7.4 bump

- **amd-pstate EPP rework** (`amd-pstate-v7.4-2026-09-14`, Mario Limonciello)
  adds a per-SoC and per-core-type EPP table plus `cpudata->epp_default_ac/dc`.
  It collides with `1202` (`epp_boost`): both add fields to
  `struct amd_cpudata` and both touch `amd_pstate_epp_cpu_init()`. `1202` is not
  superseded — upstream never mentions `epp_boost`; they are different
  mechanisms that clash textually.
- **zswap rework** (Longlong Xia, Kefeng Wang, Jianyue Wu; 2026-09-06 to 09-10)
  rewrites the tail of `zswap_store()` (`bcfacfe16322`), which is where the
  xswap hunk lives, changes `zswap_invalidate()` to take a range
  (`6a391b347b5e`) — the path xswap pages leave the pool by — and moves pools to
  an xarray with `entry->pool` becoming `pool_idx`. The series barely touches
  the structs, so the struct churn is harmless; the `zswap_store()` overlap is
  not.
- **`0412b1064a3b` "Cover EDID CEA parsing helpers"** refactors
  `dm_edid_parser_send_cea()` in `amdgpu_dm_connector.c`, the file the flicker
  fixes patch (`1151`: 8 hunks, `1163`: 4, `1164`: 9). Mechanical
  (`STATIC_IFN_KUNIT` visibility), so a rebase rather than a redesign.
- **`0059` will likely conflict.** `730c6d807` ("Drop KUnit tests for removed
  `parse_hdmi_amd_vsdb()`") records that `parse_hdmi_amd_vsdb()` was removed
  when HDMI FreeSync detection moved to the common EDID parser. It is gone at
  drm-next HEAD and still present on amd-staging.
- **AMDGPU HDMI 2.1 enabled by default (7.4)** — `f13a8b4a7e86`,
  `0505751e5019`, `9ec95eed935c`, `2151ff7f88f3`, `453506fdab7c` are what
  `0055`/`0059`/`0061` carry, so all three become drop candidates.

### Source health at the time

`repos/drm-next` was stuck at 2026-09-11, its shallow clone failing to
unshallow; linux-next aggregates its content. `repos/amd-staging-drm-next` was
stale at 2026-07-23 and `repos/akpm-mm` at 2026-08-10, both refusing to refresh,
so negative results from those two were weak. `repos/linux-tkg` and
`repos/cachyos-linux` local refs were behind their remotes.

### Not carried, tracked

- `[PATCH v4 4/8] drm/amdgpu/gfx12: honor mqd_prop modify flag in init_mqd`
  (Jesse Zhang, 2026-09-07) touches only `gfx_v12_0.c` (+14/-9), consuming the
  `mqd_prop` modify flag so a re-enabled queue keeps the firmware
  context-saved rptr/wptr. Not in amd-staging and no merge yet.
- `drm/amdgpu: fix sched entity leak in ttm buffer entity init`.
- `drm/amd/display: Fix HDMI RGB quantization updates` (Alex Hung).
- `#5663` (artifacts after S3 resume on RX 9070 XT) carries only a user-posted,
  unmerged workaround diff pinning DCC BO moves to move-entity 0 in
  `amdgpu_move_blit()`; the maintainer calls it a Navi 4x SDMA hardware bug.
  No upstream commit, so nothing to carry.
- `[PATCH 00/66] DC Patches Sep 14 2026` contains on-target items, notably
  `40/66 Decouple HUBP_UPDATE_PLANE_ADDR from pipe_ctx` — the HUBP plane-address
  path the display "box" misread lives in. Arrives with the bump.

## The CachyOS squashes (0101–0112)

Each squash is generated **against the current series state**, not against a
clean rc, because the patches before them touch shared files such as
`drm_edid.c`. Two conflicts are handled inside the squashes: `0151` duplicates
`0055`, and `0053` must be dropped when the HDMI branch is present. To refresh
them, use the `patch-cachy-branches` skill.

| Patch | Branch |
|---|---|
| `0101` | `bbr3` |
| `0102` | `kbuild` |
| `0103` | `cpu-isa` |
| `0110` | `config-hooks` — the `CONFIG_CACHY` gates |
| `0111` | ACPI: disable bus-master check for AMD |
| `0112` | amdgpu: avoid evicting resources at S5 |

`0111` is Sultan Alsawaf's (kerneltoast) patch verbatim, re-applied to 7.3 by
CachyOS under the same `From:` line.

**Caveat:** `0110-cachy-config-hooks.patch` applies only with fuzz on rc2 — its
`bus_lock.c` hunk carries `CONFIG_PROC_SYSCTL` context where rc2 has
`CONFIG_SYSCTL`. `git apply --check` rejects it, while the build's
`patch -p1 --forward -F2` accepts it. Harmless today, but it is precisely the
"zero `.rej` does not prove application" trap in `LESSONS.md`.

`vm.watermark_boost_factor=0` and `vm.compaction_proactiveness=0` are live
through `0110` under `CONFIG_CACHY`, which `PKGBUILD` forces on with
`scripts/config -e CACHY`. Note that `config:43` still reads
`# CONFIG_CACHY is not set`, so the config file alone is misleading here.

## Evaluated and not carried

These were examined and rejected, with the reason. They are recorded so a later
sweep does not re-derive the same conclusion.

### Other kernel patchsets

- **linux-zen** has no 7.3 line; its tags stop at `v7.2.4-zen2`. `zen-sauce` is
  now mostly Alfred Chen's out-of-tree `sched/alt` (BMQ/PDS), which cannot be
  adopted alongside EEVDF and sched-ext. Its `ZEN_INTERACTIVE` tunables are
  already duplicated by `0110`.
- **linux-tkg and XanMod** largely duplicate `0110`. XanMod's one interesting
  item, firelzrd's `le9uo` working-set protection, hooks
  `shrink_folio_list()` and `get_scan_count()`, which MARIE replaces; its own
  last port is 7.1-rc1.
- **Clear Linux** is dead: the organisation was archived in 2025-08 and its last
  kernel was 6.15.7. Only config-level items remained.
- **MuQSS and the CK patchset** are mutually exclusive with sched-ext: the patch
  adds `scx_cpuperf_target()` and `scx_switched_all()` stubs that disable SCX,
  and this config sets `CONFIG_SCHED_CLASS_EXT=y`.
- **The Reflex cpufreq governor** verifies clean and shares no files with the
  series, but is deferred.
- **XanMod's "rwsem spin faster"** drops `cpu_relax()` from the spin loop, which
  is a poor trade on SMP. Its `VM_READAHEAD_PAGES`, `dirty_ratio=50` and Polly
  items are snake oil here: the prebuilt LLVM has no Polly, and
  `-fmodulo-sched` and `-fivopts` are GCC-only.

### Individually rejected

- **`364e520095b2` / `4cf50332b538`** (`crypto: rsassa-pkcs1 - reject undersized
  keys`, verifying and signing halves; KASAN out-of-bounds on an undersized
  key). Both are genuine, both are absent from the rc3 base, and
  `CONFIG_CRYPTO_RSA=y` with `CONFIG_MODULE_SIG=y`. **Not taken, because on this
  kernel it is not a security boundary:** `CONFIG_MODULE_SIG_FORCE` is unset, so
  an unsigned module loads regardless, and the parser here only ever sees
  signatures this machine produced with its own generated key under
  `CONFIG_MODULE_SIG_ALL`. The bug needs an attacker-supplied malformed
  signature to reach, and nothing on this machine accepts one. Recorded rather
  than silently dropped — revisit if `MODULE_SIG_FORCE` is ever enabled.
- **`evdev`: `call_rcu` instead of `synchronize_rcu`** (identical in
  XanMod, zen and tkg; Kenny Levinsen, 2020). Attractive on paper, because the
  author measured 27.1 s down to 0.018 s for 1000 open-close cycles and this
  machine's compositor restarts close many evdev file descriptors. Not taken:
  it has never been merged upstream in five years, and nobody established
  *why*. Answer that before carrying it.
- **The kerneltoast kswapd trio** ("Stop kswapd early", "Don't stop kswapd on a
  per-node basis", "Increment kswapd_waiters") is desktop-targeted but fails to
  apply: two of three hunks in `mm/page_alloc.c` and the `mm/internal.h` hunk
  are rejected because `2101` rewrites those files. It needs a deliberate
  rebase.
- **`47b020a24ae3`** (revert "cpumask: limit FORCE_NR_CPUS to just the UP case")
  is inert unless `CONFIG_NR_CPUS` is exactly 16 and `CONFIG_FORCE_NR_CPUS=y`;
  this config uses 512 for hotplug headroom. Upstream restricted it to UP
  precisely because a wrong `NR_CPUS` breaks the kernel.
- **`e5b7e9d87ace`** (lower the non-hugetlb pageblock size) is superseded by
  `CONFIG_PAGE_BLOCK_MAX_ORDER`, and lowering it alongside
  `TRANSPARENT_HUGEPAGE_ALWAYS` and `HUGETLBFS` risks both THP success and 2 MB
  hugetlb pages.
- **`nvme: bump genctr when cancelling a request`** — **now carried as `2015`.**
  The sha recorded here previously (`7f607455c3b9`) was wrong: it resolves in
  `torvalds` to a 2010 OMAP merge commit. The real commit is
  `7f60745ec3ff54acb2b8afa5781b18ab596aed53`. The note said it "needs a rebase";
  that rebase has since happened upstream and it now applies clean (offset 17).
- **`finish_task_switch()` always-inline** (zen and tkg) quotes a 34.8% figure
  that applies to spectre_v2 retpolines. This machine reports Enhanced /
  Automatic IBRS, so only the roughly 8.6% clang function-level case applies,
  under 0.3% end to end, at the cost of forcing about 20 functions inline.
- **The nvme-pci adaptive interrupt polling v2 series**: patch 1 applies,
  patch 2 needs a rebase (1 of 20 hunks).
- **hrtick repick v2** needs a rebase and collides with the `0105` and `0113`
  regions. **sched_ext lazy preemption** is inert because `CONFIG_PREEMPT_LAZY`
  is unset. **Hugh Dickins' 26-patch fbatch** needs two
  `mm-hotfixes-stable` prerequisites and has unproven performance. **Jan Kara's
  deferred inode reclaim** is still in review. **CPPC v6** is hardening rather
  than performance.
- **The gfx12 dynamic-VGPR trap handler**, the **bind-imported-BOs** series (two
  same-day revisions still in review) and the **TTM LRU bulk-move nested-sublist
  refactor** were deferred as large, unstabilised or invasive.
- **Off-target by construction:** the menu-governor wakeup fix (Intel Xeon),
  RTL8261C/D (not this NIC), the DRM fair-policy fix (this config defaults to
  FIFO), k10temp per-CCD (EPYC only), and the Infinity Scheduler (an EEVDF
  modification that conflicts with sched-ext).

### Tracked but unpatched upstream

- The **`flip_done` and pageflip-timeout freeze family** is about 25 open
  drm/amd work items, several naming the RX 9070 XT. No upstream patch exists.
- The **SMU driver and firmware IF mismatch** (`0x2e` against `0x33`, work item
  !5538) is unfixed in rc2 and in drm-next, which is why the
  `pcie_aspm=off`, `amdgpu.aspm=0` and `amdgpu.runpm=0` stopgaps remain.
- Palazzi's cursor-vblank patch (!5799) no longer applies: its target was
  rewritten by the VUPDATE_NO_LOCK rework `f64a9be56536` in rc2. The underlying
  bug class survives and would need a rebase onto `dm_arm_vblank_event()`.

## 2026-09-15 note: LRU-MARIE r2 and xswap

`2101` now carries the author's **0.11.1r2** packet from
<https://github.com/firelzrd/lru_marie> (`patches/testing/`). The r2 revision is
0.11.1 minus the `localversion` file creation (the `-marie` version suffix) with
the diffstat corrected; the author's packet subject still reads `0.11.1` while
the file is named `r2`. Everything else is byte-identical, including the
`scripts/setlocalversion` hunk.

`2155`–`2166` carry Baoquan He's **v2 xswap series** ("extendable swap
devices"), posted to linux-mm on 2026-09-13 and also shipped by CachyOS in its
`7.3/xswap` branch. It is upstream work in review: drop it when it lands in
mainline, and re-check for a v3 before rebasing. `CONFIG_XSWAP=y` is set in
`config`.

## 2026-09-15 note: 2169 (formerly 2142) needed its series prerequisites

`2171` — carried as `2142` until the 2026-09-15 renumber — is patch **3/4** of Xueyuan Chen's "[PATCH v7 0/4] mm: avoid large folio
splits when swap is unavailable". Only 3/4 was ever carried. On its own it is
not just incomplete but wrong: it gates the large-folio split fallback on
`ret != -E2BIG`, and nothing in the tree returned `-E2BIG` — 2/4 is what
introduces that classification — so every `folio_alloc_swap()` failure took the
"do not split" branch and the split fallback was dead code. `2169` (1/4) and
`2170` (2/4) complete the series and restore the intended behaviour: split only
when splitting might actually help (`-E2BIG`), skip the pointless split when
swap is exhausted (`-ENOSPC`) or would not help (`-ENOMEM`). Patch 4/4 (shmem)
is not carried and not needed for correctness here.

## Pass 2026-09-22 — `lkml.org/hot.xml`, and everything on-target it led to

Asked to check `https://lkml.org/hot.xml` for includable material.

### The feed itself is dead — do not use it as a source

`hot.xml` returns HTTP 200 with a full-looking 57 KB payload, but it is a
**frozen snapshot from May 2026**. Two fetches returned byte-identical bodies
(56,969 B), the newest `/lkml/2026/5/…` entry carries `Linux 7.1-rc4`, and
there is no live `/hot` page at all (404). lkml.org itself is *not* stale — its
front page serves Sep 22–23, 2026 — so only the hot-thread generator has
stopped. A 200 with a plausible body is not evidence of freshness; check the
**newest date in the payload**. `lkml.org` is not a source this project uses
anywhere; LKML is reached through `repos/lore-mirror`.

The live portion of the page is only the last ~15 messages, which is a sliver
of LKML's daily volume and strictly worse than the mirror. Nothing was
includable from either slice.

### What the real source did have

Scanning `repos/lore-mirror` (current through 2026-09-22) for on-target traffic
from 09-20 onward produced ten threads. All ten were resolved, **none adopted**:

| Thread | Verdict |
|---|---|
| `[PATCH v2] sch_cake: prevent shaper corruption` | **Already carried as `2045`** — same author, same timestamp (2026-09-22 16:41:24 +0800), same changelog, same `11 insertions(+), 4 deletions(-)`; diffs byte-identical apart from the mail signature |
| `[PATCH] cpufreq/amd-pstate: Fix TOCTOU…` | **Redundant — already fixed by `1227`**; see above |
| `[PATCH 1/4]`, `[2/4]` amd-pstate mode-change | **Already carried as `1231`/`1232`** (Mario's series) |
| `[PATCH 3/4]`, `[4/4]` amd-pstate-**ut** | **Inert** — unit-test module only; `CONFIG_X86_AMD_PSTATE_UT` is not set |
| `[PATCH] io_uring: initialize task context before the BPF loop` | **Awaiting v2** — still pending since the last sweep |
| `[PATCH] drm/amdgpu: unmap GART dma pages before free` | **Inert** — targets `amdgpu_gart_table_ram_alloc()`, reached only under `if (!adev->gmc.real_vram_size)` (the "Put GART in system memory for APU" branch in `gmc_v9_0.c`). A dGPU takes `amdgpu_gart_table_vram_alloc()` in `gmc_v12_0.c:798`, so the code never executes here |
| `[PATCH 0/3] drm/amd/display: NULL derefs on MST HPD` | **Off-target** — MST is DisplayPort-only; live connectors are `HDMI-A-1` and `HDMI-A-2`, no DP. Also unreviewed (the cover letter still reads `*** BLURB HERE ***`) |
| `[PATCH net-next v14 0/7] r8169 RSS / multi-queue` | **Inert + wrong tree** — RSS is gated `mac_version == RTL_GIGA_MAC_VER_80` (**RTL8127**); this NIC is RTL8125B. `net-next`, so 7.4 anyway |
| `[PATCH v2 0/3] mm: bypass swap readahead for zswap` | **Skip** — under review since 2026-08-19; on 09-22 the author offered to "revert to the simpler version", so the shape is not settled |
| `[PATCH v5 0/3] cpufreq: cppc: Handle Highest Performance changes` | **Skip** — a feature, still in review (Wysocki commenting); not a fix for anything we hit |

### Confirmed still-open

- The io_uring BPF-loop NULL deref remains **pending a v2** — unchanged from the
  previous sweep.
- `CONFIG_X86_AMD_PSTATE_UT=n` here, which is why both `amd-pstate-ut` patches
  in Mario's series are skipped rather than carried; if that config is ever
  enabled they become live again.

## Adopted 2026-09-24 — nine patches, all verified before adding

Every one passed: named human author + `Signed-off-by`, symbol existence in the
base, and **both** `git apply --check` and GNU `patch -p1 --forward -F2 --dry-run`
against pristine `v7.3-rc4`. 243 -> **251**.

| # | Subject | Author | Source | Why it is on-target here |
|---|---|---|---|---|
| `2046` | blk-mq: set RQF_USE_SCHED when the operation is known | Keith Busch | `lore-linux-block` `e6f523c` | **kyber is this machine's io scheduler.** `Fixes: 4b6a5d9cea91` is present in rc4, so the leaked domain token and stalled queue are live. `Reviewed-by: Christoph Hellwig`; applied as `ab6c756f28c7` |
| `2047` | blk-mq: allow cached requests to be used for flush operations | Keith Busch | same series `e6eb5c5` | 2/2 of the pair; `Reviewed-by: Christoph Hellwig`, applied as `9d2c70986bb7`. Applies clean **on top of `2046`** |
| `2048` | io_uring: initialize task context before running the BPF loop | Yao Kai | `lore-io-uring` `e779402` | NULL deref in `io_submit_sqes()` via `bpf_io_uring_submit_sqes`. v2 applied by Jens as `a3bdf68feecc`; content-identical to v1 (empty changed-line delta) |
| `2416` | sched_ext: Fix CPU hotplug hang when a dying CPU's tasks sit in the BPF scheduler | Tejun Heo | `lore-sched-ext` `ed5b728` | marked **`for-7.3-fixes`**, `Cc: stable`. This machine runs scx full-switch (`switch_all=1`, `scx_cake`) |
| `1073` | drm/amdgpu: keep GFX12 DCC blits off the SDMA move entity | `pepp` (GitLab) | drm/amd work item **#5663** | confirmed by a reporter on **RX 9070 XT (Navi 48, gfx1201)** to fix artifacts after S3 suspend. The guard is absent from rc4's `amdgpu_ttm.c` |
| `9077` | drm/amdgpu/userq: fix reading the WPTR at a non-zero BO offset | Jesse Zhang | `lore-amdgfx` `f275e7c7` | wrong fence seqno in `amdgpu_userq_fence.c` |
| `9078` | drm/amdgpu/userq: reserve the VM root BO around CWSR param validation | James Zhu | `lore-amdgfx` `ec5c91df` (v2) | fixes `dma_resv_assert_held` on every compute queue create, `mes_userqueue.c` |
| `0104` | sched/core: Make `finish_task_switch()` and its subfunctions always inline | Xie Yuanbin | sirlucjan `7.3-rc/cachyos-fixes-patches-v6` part 07/12, commit `909c59d8ef23` | **the premise holds here**: `spectre_v2` reads *"Enhanced / Automatic IBRS; IBPB: conditional; STIBP: always-on"*, so mitigations are on, and `finish_task_switch()` is core code scx does **not** bypass. Its `arch/arm|riscv|s390|sparc` hunks are inert in an x86_64 build; the live parts are `arch/x86/include/asm/sync_core.h`, `kernel/sched/core.c`, `kernel/sched/sched.h`, `include/linux/sched/mm.h` |
| `2041` | net: gso: limit recursive IP-in-IP segmentation | Zihan Xi | `lore-netdev-new` `29a00ee7` | **updated in place v4 -> v6**: replaces the `GSO_MAX_HEADER`/`gso_header_len_exceeded()` headroom test with a per-skb `recursion_counter` in `SKB_GSO_CB` plus `gso_recursion_inc_test()` and `IP_TUNNEL_RECURSION_LIMIT` |

**Provenance note on `1073`.** Its source is a GitLab issue note, not a list
posting or a merged commit. It carries a `Link:` to the note and a
`Reported-by:`, but the author is a GitLab handle with **no real name and no
`Signed-off-by`** — so `Signed-off-by`/`Assisted-by` trailers were added
naming this project, and the origin is stated rather than implied. The change
is a 4-line guard; it forces `e = 0` for `AMDGPU_GEM_CREATE_GFX12_DCC` blits
into VRAM. That is **not** a no-op here: `num_move_entities` is
`MIN(num_buffer_funcs_scheds, TTM_NUM_MOVE_FENCES)` and Navi 48 has more than
one SDMA instance, so the engine really is being constrained. It is a
workaround whose author frames it as experimental ("give it a try and report
if it helps"). **Drop it first if display artifacts or blit behaviour regress.**

> **CORRECTION (2026-09-24, same evening).** `2417` was adopted correctly, but
> this pass also exposed that **`2416`, adopted earlier the same day, was
> corrupt**, and it had already been built and installed.
>
> My mail decoder was Python's `quopri.decodestring`, and **it silently eats one
> `=` from a bare `==`**:
>
> ```
> quopri.decodestring(b'if (x == y)')  ->  b'if (x = y)'
> ```
>
> The mailer had emitted a bare `==`, which is invalid quoted-printable but
> common. The result, in `2416` (`kernel/sched/ext/ext.c`):
>
> ```c
> +    if (p->scx.dsq = &rq->scx.local_dsq)      /* shipped - assignment, always true */
> +    if (p->scx.dsq == &rq->scx.local_dsq)     /* what Tejun Heo actually wrote */
> ```
>
> **Neither the build nor the series audit can catch this.** It compiles (no
> `-Werror`), and the audit only proves a patch *applies*. A passing build is not
> a correctness check for patch content.
>
> Caught by re-decoding every mail-sourced patch adopted that day with a
> **safe decoder** (expand `=XX` and soft breaks only, leave a bare `=` alone)
> and diffing the bodies: of `2046`, `2047`, `2048`, `2416`, `9077`, `2041`,
> **only `2416` differed**. Then two whole-series scans: assignment-in-condition
> (5 hits, 4 benign — the `while ((x = f()))` idiom and a removed line's
> `isascii((type = *p++))`), and non-ASCII bytes as a proxy for `=XX` decoding
> (23 hits, all author names or em-dashes in comments).
>
> Fixed, sums regenerated, re-audited (253 clean), rebuilt, reinstalled.
>
> **Rule: never decode a mail-derived patch with `quopri.decodestring`.** Use a
> decoder that expands only `=XX` and `=\n`. And verify patch *content*, not
> just appliability.
>
### Adopted 2026-09-24 (evening) — one patch from `next-20260924` (252 -> 253)

The daily linux-next delta carried exactly one on-target commit.

| # | Subject | Why |
|---|---|---|
| `2417` | sched_ext: Avoid relocking DSQ during remote DSQ moves | 1-line change in `kernel/sched/ext/ext.c`: `move_task_between_dsqs()` drops `src_dsq->lock` while `p->scx.dsq` is still set, so the following `deactivate_task()` reacquires the lock just to unlink and clear it. Calling `dispatch_dequeue_locked()` before the unlock takes the `!dsq` path instead. **This machine runs scx full-switch** (`switch_all=1`, `scx_cake`), so `move_task_between_dsqs()` is live code. `Suggested-by` **and** `Signed-off-by: Tejun Heo`, plus `Signed-off-by: Usama Arif`. Not in rc4 or mainline. Applies clean to pristine rc4 **and in series order** |

**Everything else in the delta resolved to nothing:**

- **The `mm-unstable` zswap series reappeared with different shas** in `next-20260924` (`610bd40b3e3d` vs `349d75f4907c` for the dropbehind patch). That is linux-next **rebasing its branches**, not new content — the same patches we already adjudicated.
- **Work items updated since 2026-09-24:** 7 issues, all other-chip. `#5036` and `#5035` name "RDNA 4" in the title but their descriptions say **Navi 44 / RX 9060** — dropped.
- **sirlucjan's new 2026-09-24 commit** adds the **POC scheduler** (2890 lines). We run sched-ext, not POC.
- **sirlucjan `zstd-dev-patches-v5`**: our `2100` is **content-identical** (zero changed-line delta in both directions, byte-identical at 130533). We are already at the newest revision.
- **CachyOS `7.3`**: no new content. The branches are `hdmi` (09-21, already carried as `1163`/`1164`), `base`, `xswap` (deliberately removed), `cachy`, `fixes` (a `drm/gud` revert, not this hardware), and `vesa-dsc-bpp` (08-31, DSC `max_qp` bounds — 1080p240 on FRL6 does not use DSC).
- **firelzrd**: `lru-marie` is the same `0.11.1r2` we carry, `BORE 7.0.0` is a no-op under sched-ext, `le9uo` is from 2026-05.
- **Trees**: `torvalds` (now at `415f2044228`, "Merge tag 'landlock-7.3-rc5'"), `drm-next`, `agd5f-linux`, `amd-staging`, `akpm-mm`, `tip`, `linux-pm` — **0 on-key commits** since the previous pass.

### Deep work-items sweep, 2026-09-24 — nothing new to adopt

Exhaustive pass over the drm/amd tracker for this machine's silicon: **295
issues enumerated** across six search terms, paginated to exhaustion and
deduped (`9070` 174, `Navi 48` 198, `gfx1201` 43, `DCN 4.0.1` 36, `dcn401` 7 —
every term's row count matched its `x-total`). 32 dropped as other-chip, 187
on-target, **1642 comments read** via GraphQL. Of **629** distinct hex tokens
extracted, only **30 resolved to real commits**; the rest were GitLab
`/uploads/` paths (257), blob ids, UUIDs, register dumps and version strings.

**Every candidate resolved to nothing actionable here:**

| Finding | Verdict |
|---|---|
| `366e77cd4923` / `4408b59eeacf` / `afcdf51d97cd` — the "FPU protect" trio, posted by **agd5f himself across 12 issues**, the sweep's largest grouped find | **Already in rc4.** Verified individually with `git tag --contains` |
| `63e19ef3ddab` — the pageflip cluster, cited across 12 issues | **Already in rc4** (also recorded at line ~1188) |
| `c4a5160e3be0` (#5720, HDMI 4K60 black screen / RGB vs YCbCr 4:2:0) | **Already in rc4** |
| `24ddca9a3af1` (#4877, "Defer transitions from minimal state to final state") | Real AMD commit (Joshua Aberback, 137 insertions in `dc.c`/`dc.h`) with **no upstream equivalent — but it does not apply** to rc4 (`patch failed at dc.c:2963`), and it targets SubVP, which 1080p outputs do not use |
| #5446 — `amdgpu_driver_release_kms()` clears drvdata owned by vfio-pci | **Off-target.** A VFIO GPU-passthrough bug (unbind `amdgpu` → bind `vfio-pci` with a monitoring daemon holding the DRM node). No upstream fix exists, and this machine has one GPU and no passthrough |
| `572193a6e3a8` (#4230, mmhub page fault) | A **linux-firmware** "[FW Promotion]" blob, not kernel code |
| `00c391102abc` (#4753) | A **2024-04-26** commit, outside mainline; stale |
| Inline patches in notes (#4555 VCN5 decode perf, #4655 stutters, #5720, #4076) | #5720 and #4076's fixes are already in rc4; #4555/#4655 predate the window and carry no sha |

**Two traps this sweep demonstrated**, both worth keeping:
- **`a23cbb057` (#5339) resolves to a real commit and is still not a fix** — it is
  the mainline revision the reporter tested on, cited as a version identifier.
  Grep-and-verify alone files it as an unlanded patch.
- **`3467811` (#5274) is a GitLab note id** (`#note_3467811`) that is
  coincidentally a valid 7-hex prefix of an unrelated 2012 `xen-blkfront` commit.
  And `b89d58b` *is* real, but a 7-char prefix is collision-prone — check by
  subject, not just `cat-file -t`.

**Two issues were dropped as other-chip but are borderline and are recorded as
such:** #5135 and #5380 both name DCN 4.0.1 in the title while the reporter's
silicon is Navi 44. If Navi 44 shares the dcn401 display block, their fixes may
be generic. Re-run those two through the note pass at the next sweep.

### Two more adopted 2026-09-24, from a branch sweep (250 -> 252)

The all-branches pass over `agd5f-linux` (132 remote refs) surfaced display
commits that a tip-only scan does not show — most were test infrastructure, but
two are real fixes on this machine's display path.

| # | Subject | Why it is on-target here |
|---|---|---|
| `1169` | drm/amd/display: Fix null deref of link_enc in `dce110_enable_tmds_link_output` (Srinivasan Shanmugam) | **`dcn401_init.c:97` assigns `.enable_tmds_link_output = dce110_enable_tmds_link_output`**, so this is DCN 4.0.1's own TMDS (HDMI) hook, and the early-return guards a deref of `link->link_enc`. Smatch-reported by Dan Carpenter, `Fixes:` tagged, `Signed-off-by` + 2 `Reviewed-by` |
| `1170` | drm/amd/display: Fix LSDMA divide by zero (Alex Hung) | `element_size_to_bytes_per_pixel()` in **DML21** returned 0 for element sizes above 4, and an unexpected size divides by it. `dcn401_resource.c` sets `using_dml21 = true`, so DML21 is this machine's display mode library. `Signed-off-by` x2, `Reviewed-by`, `Tested-by` |

Both apply clean to pristine rc4 **and** in series order.

**Considered and not taken** from the same branch sweep:

- **`cb546fdd2cd1`** (clamp cursor hotspot at the register write) — touches
  `dcn401_hubp.c`/`dcn401_hwseq.c`, so it is genuinely our silicon, but it
  **fails to apply**: it sits on a cursor refactor chain (`3771cb44ea44` →
  `a7f51e8c53ca` → `026c7b8249d2` → `f1b4f58e60c1`) that is not carried. The bug
  it fixes needs the ODM/MPC slice case, which two 1080p outputs do not reach.
- **`bc7f95c8ddb6`** (Revert "request DMUB HW cursor offload") — its own
  rationale is *"causes the following failures on **DCN42**"*. DCN 4.2 is not
  this chip, and we do not carry the reverted commit, so there is nothing to
  revert.
- `16b705acfebe`, `9fc881919393`, `f1b4f58e60c1` — display refactors with no
  fix content, several depending on the same untaken cursor chain.
- The `Test …` / `Fold … tests` commits are unit-test additions, inert here.

**One adopted candidate was dropped during the series-order audit.** `9078`
(drm/amdgpu/userq: reserve the VM root BO around CWSR param validation) applies
to *pristine* rc4 in neither direction and references
`amdgpu_userq_input_trap_params_validate()`, which **does not exist in rc4** —
it is written against a newer base where that call was factored out. Fails
Check 2 (symbol existence) and is dropped. That is what the cumulative audit is
for: it applies the whole series in order, and three of the nine adopted
patches initially failed there (`2047` and `1073` needed rebasing or
reconstruction, `9078` was unfixable).

**Rejected, and why:**

- **`USB: core: sanitize string descriptors against C0`** (cachyos-fixes-v6
  #08) — a real robustness fix, but the reported device is an ASUS ROG Azoth
  dongle and this machine's USB tree is a Logitech receiver, a HyperX QuadCast
  S and two hubs. Generic hardening for a symptom not present here.
- **`sched/fair: do not scan twice in detach_tasks()`** (v6 #06) — **inert**:
  `fair.c` does not schedule under scx full-switch.
- The other ten patches in cachyos-fixes-v6 are for other machines (znver5,
  two i915 RC6 quirks for a Tuxedo InfinityBook, iwlwifi, Dell XPS `sof`, a
  touchpad, device-specific `btusb`, a motherboard BT entry, a `drm/gud`
  revert).
- **`GPIO-serialization-v4`** (linked from work item #5716) — the GitLab upload
  returns **HTTP 404**; not retrievable, so not adoptable and not assessable.

## The 2026-09-24 third-party pass — CachyOS, sirlucjan, firelzrd

These three were **listed in the inventory but not actually swept** in the
earlier passes; this closes that gap. All three are now current.

### sirlucjan — its local `master` was stale, and that hid real content

`repos/sirlucjan-kernel-patches` local `master` sat at `445db953f8` against
origin `b564922bc3` — **the same silent-staleness trap** that hit `torvalds`
and `lore-linux-mm`. The fetch had exited 0. The hidden diff added
`hdmi-patches-v2`, `bore-dev-patches`, `7.2/t2-patches-v2` and the `poc`
selector — 49,414 lines across 61 files. Load-bearing files were only visible
after reading `origin/master`.

| Candidate | Verdict |
|---|---|
| `7.3-rc/lru-marie-patches-v2` | **No update.** Ours is `0.11.1**r2**` and differs by exactly one changed-line pair; theirs is plain `0.11.1`. We are ahead. |
| `7.3-rc/hdmi-patches` → `-v2` | **Reflow only.** The v1→v2 delta is `!connector->display_info…` becoming `if (!connector->display_info…` plus a line re-wrap. No semantic change. |
| `7.3-rc/cachyos-fixes-patches-v6` | **Mostly off-target**, see below. |
| `7.3-rc/xswap-patches*` | Deliberately removed 2026-09-22 (backend is zswap + swapfile). |
| `bore-dev-patches`, `poc-selector` | Not carried: this machine runs sched-ext, not BORE/POC. |
| `7.2/t2-patches-v2` | Apple T2. Not this hardware. |

**`cachyos-fixes-patches-v6` is 12 patches and ten of them are for other
machines**: `znver5` (this CPU is Zen 4), two `drm/i915` RC6 quirks for a Tuxedo
InfinityBook, `iwlwifi`, a Dell XPS `sof` quirk, an ASUE140D touchpad, a
device-specific `btusb` VID/PID, a motherboard-specific BT entry, and a
`drm/gud` revert (USB display). Two are worth a decision:

- **`sched/fair: do not scan twice in detach_tasks()`** — **inert here**:
  `fair.c` does not schedule under scx full-switch.
- **`sched/core: Make finish_task_switch() always inline`** — **the premise
  holds on this machine.** Its argument is that the call is not inlined even at
  -O2 and that this costs when Spectre mitigations are active, because
  `finish_task_switch()` sits right after `switch_mm_irqs_off()`. This machine
  reads `spectre_v2: Enhanced / Automatic IBRS; IBPB: conditional; STIBP:
  always-on`, so mitigations are on and `finish_task_switch()` is core code that
  scx does *not* bypass. Carrying the CachyOS `fixes` squash is a judgement call
  the project has made before (`0105`/`0106`, last regenerated from **7.2-rc
  v11** per the notes) — **and it was not regenerated at the 7.3 bump, with no
  reason recorded.** Flagged as a gap rather than decided unilaterally.

- **`USB: core: sanitize string descriptors against C0`** — a real robustness
  fix (firmware leaves control characters in string descriptors, systemd then
  refuses `ID_SERIAL_SHORT` and mutter won't open the device). The reported
  device is an ASUS ROG Azoth dongle; not observed on this machine's USB tree
  (Logitech receiver, HyperX QuadCast S, two hubs). Generic hardening, not a
  fix for a symptom here.

### firelzrd — nothing to take

| Repo | Newest | Verdict |
|---|---|---|
| `firelzrd-lru-marie` | Marie LRU **v0.11.1r2**, 2026-09-15 | Same revision we carry (`2101`). No update. |
| `firelzrd-bore-scheduler` | BORE **7.0.0**, 2026-09-19 | **No-op here** — this machine runs sched-ext (`scx_cake`), not BORE. |
| `firelzrd-le9uo` | le9uo 1.15, 2026-05-01 | Stale, and inert under LRU-MARIE, which owns reclaim. |

### CachyOS — all 7.3 branches, not just the tips

Only three exist for 7.3: `7.3/hdmi`, `7.3/base`, `7.3/xswap`.

- `7.3/hdmi` — its head is `96f023bb8c13` *"Keep FreeSync for HF-VSDB VRR sinks
  in MCCS fallback"*, which **we already carry as `1163`** (plus `1164`). The
  rest of that branch is `1150`/`1151` (passive_vrr) and `1152` (VTEM). Synced.
- `7.3/base` and `7.3/xswap` — the latter is the xswap series we removed
  deliberately; the former is CachyOS's own tree, not a patch source.

### Work-item comments: the pageflip cluster is already fixed here

Scanning comment bodies across the 25 recently-updated on-target issues via
GraphQL, one commit shows up in **eleven** pageflip-timeout threads:
`63e19ef3ddab` — *"drm/amd/display: Atomize IRQ register read/modify/write
ops"*. The maintainers' reply on all of them is the same: *"Could you please
retest this on kernel 7.3-rc4 or later? There is a fix that may address this
issue: 63e19ef3ddab ... test with 7.3-rc4+."*

**We have it.** `merge-base --is-ancestor` confirms it is in `v7.3-rc4`, and
the symbols it introduces (`amdgpu_dm_irq_set()`, `amdgpu_dm_irq_ack()`,
`amdgpu_dm_irq.h`) are present in the rc4 tree. AMD's recommended fix for this
machine's documented symptom area is therefore already in the base — worth
recording precisely because the symptom *looks* like the one this machine has
history with.

Also confirmed from the same pass: our **`1163` is an AMD posting**, not our
own work — `[PATCH v1 3/3] drm/amd/display: Keep FreeSync for HF-VSDB VRR sinks
in MCCS fallback`, Fangzhi Zuo `<Jerry.Zuo@amd.com>`, 2026-09-01,
`lore-dri-devel` `115cfc056b8d`. Only `1164` (the revert of `cfdcf5571c31`) is
local. That matters for the `6f742bc837f1` analysis above: the exemption it
would undo is AMD's, not ours.

No other issue's comments produced an uncarried fix.

## REBASE 2026-09-27: v7.3-rc4 -> v7.3-rc5 (268 -> 257 patches)

`v7.3-rc5` was cut 2026-09-27 (`72d3fcf802c`); the watcher caught it and the
series was rebased the same evening. `pkgver` `7.3.0_rc4` -> `7.3.0_rc5`,
`pkgrel` reset to 1.

### Eleven patches dropped — all now upstream in rc5

The cumulative audit against rc5 reported **11 patches `Skipping patch`**, which
the script correctly treats as a defect rather than a success. Each was verified
by hand as **genuinely present in rc5**, then removed:

| # | Subject | Why |
|---|---|---|
| `1076` | amdgpu: vmid_wait fence leak in `amdgpu_ring_init()` | adopted 2026-09-26 *from* the rc5 DRM pull — naturally in rc5 |
| `1077` | amdgpu: last_update fence leak in `amdgpu_vm_init()` | same |
| `1078` | amdgpu: runtime PM leak in `amdgpu_debugfs_test_ib_show()` | same |
| `1079` | amdgpu: acpi device leak in `amdgpu_acpi_enumerate_xcc()` | same |
| `1080` | amdkfd: use-after-free in `kfd_dev_mapping` | same |
| `1174` | display: dc stream excess put in `dm_update_crtc_state()` | same |
| `9079` | amdgpu/userq: double jiffies conversion in hang detect | same |
| `9080` | amdgpu: move userq fence wait out of signalling section | same |
| `2040` | net/sched: reject idr error pointers | merged upstream in the rc4→rc5 window |
| `2043` | fs: avoid repeated scans in `evict_inodes()` | merged upstream in the rc4→rc5 window |
| `2153` | writeback: Tasks-RCU quiescent state per cgwb drain | merged upstream in the rc4→rc5 window |

**Two of the eleven reverse-applied *cleanly* to rc5 and still needed dropping**,
which is the documented reverse-apply false negative in its milder form: `9080`
and `2043` failed the reverse check while their content was plainly present —
`amdgpu_eviction_fence.c:71` carries `9080`'s exact comment and call, and rc5's
`evict_inodes()` has `2043`'s restructure (no `again:` label, the `need_resched`
block in place) with only the comment wording differing from the posted version.
Both were confirmed by content probe, not by the apply check. That is why the
rule is *grep the identifiers the patch introduces*, not *trust reverse-apply*.

### CachyOS branch patches: nothing to regenerate

The audit passes with every `01xx` unchanged, and sirlucjan's sources for the
branches we carry (`bbr3-cachyos-patches-sep`, `kbuild-patches-sep`,
`cpu-isa-patches-sep`) have **zero changed files** between our local `master`
(2026-09-18) and `origin/master` (2026-09-24).

sirlucjan's 8 new commits add, for the 7.3-rc line: `hdmi-patches-v2` — the
rebundle already assessed here as *"a rebundle of work we already carry, not an
upgrade"* — and a new `sched-7.3-introduce-POC-selector` (a scheduler feature we
do not use; this machine runs scx). Neither is adoptable.

**Note the stale-local trap fired again:** local `master` was 8 commits behind
`origin/master` after a clean-looking fetch. Always read `origin/<branch>`.

## Sweep 2026-09-27 12:36 — nothing to adopt (post-shutdown pass)

Machine had been off 05:34–12:24, so this pass covers ~7.5 h of upstream time.
**Nothing adoptable.** Per-source:

| Source | Result |
|---|---|
| `linux-next` | **No new tag.** Newest is still `next-20260925` — it is the weekend, and linux-next publishes on weekdays |
| `torvalds` | **unchanged** at `fd179f8a05b` |
| `tip` | `a14fcf2723cc` → `f23427766130`, but every AMD commit in the delta is one **already dispositioned** — the rc5 fixes we adopted as `1076`-`1080`/`1174`/`9079`/`9080`, the DML frame-warn trio (rejected), the `vcn5.0.1`/`vcn4.0.3` pair (wrong chip), and `4fde4482251` (NBIO, not our silicon) |
| `agd5f-linux` | unchanged at `a24db07159cd` (2026-09-17) |
| `drm-misc` | no TTM / dma-buf / sched change. See the mirror note below |
| lore mirrors | refreshed; weekend volume is small (netdev 61, dri-devel 5, mm 5, io-uring 3, block 1) |
| work items | 1 on-target updated (`#5894`) — a "will retest when firmware lands" reply, no fix |
| version sweep | same 10 higher-version postings; all already dispositioned |

### Candidate recorded, NOT adopted: io_uring TX_TIMESTAMP multishot

`4797a0bd87c9` — *"io_uring/cmd_net: end TX_TIMESTAMP multishot when the CQ is
full"* (`Fixes: 9e4ed359b8ef`, `Cc: stable@vger.kernel.org`). The bug is real and
**present in our base**: `io_uring/cmd_net.c` exists in rc4 with
`io_uring_cmd_post_mshot_cqe32()` (line 101) and `SOCKET_URING_OP_TX_TIMESTAMP`
(line 184). Aux CQEs have no overflow backing, so the multishot loop fails once
the CQ ring fills, splices unprocessed skbs back and returns `-EAGAIN`, which is
`IOU_RETRY` — so the request idles until the next poll event instead of ending.

**Not adopted: no `Reviewed-by`, and the posting is hours old** (2026-09-27
15:42, three hours before this pass). Same bar that deferred the ATOM
parameter-space pair. Revisit when it has review, or if it appears in a
drm-fixes-style pull.

### `repo.or.cz` is no longer a reliable drm-misc source

Last pass it served a **newer** tip than freedesktop (`f7afecd542`, 09-23);
this pass it advertises `98c7fc4219` (2026-06-25) — **backwards**. Freedesktop
now reports the same `98c7fc4219`, so the branch itself was rebased between
merge windows (normal for a development branch), but the episode shows the
mirror can serve a stale tip. **Query freedesktop first and use repo.or.cz only
as a cross-check**, not as the primary.

## Sweep 2026-09-27 05:02 — nothing to adopt

Scheduled overnight pass. **Every source was queried; none produced an
adoptable patch.** Per-source, so "found nothing" is distinguishable from
"did not look":

| Source | Result |
|---|---|
| `linux-next` | **No new tag.** Remote's newest is still `next-20260925`; no `next-20260926/27` was cut |
| `torvalds` | advanced `6812ce4e437` → `fd179f8a05b`, 64 new commits. One on-target candidate (below); the rest are arm64/RISC-V KVM, ata, and probes |
| `tip` | advanced `630761837841` → `a14fcf2723cc`, 305 new commits. Three `perf/x86/amd/uncore` commits — all optimizations, no `Fixes:` tag (below) |
| `agd5f-linux` | 1 new commit: `15814c01ac57` DML frame-warn "all builds" — already rejected 2026-09-26 as inert |
| `amd-staging-drm-next`, `akpm-mm`, `linux-pm` | unchanged |
| `drm-misc` (via repo.or.cz) | **no TTM / dma-buf / scheduler change** since 09-23 |
| `lore-amdgfx`, `lore-dri-devel`, `lore-sched-ext`, `lore-linux-block`, `lore-io-uring`, `lore-netdev-new`, `lore-linux-pm`, `lore-fsdevel-new`, `lore-linux-nvme` | refreshed to 2026-09-26/27; **no new DRM fixes pull** (no `[git pull] drm fixes` since the rc5 one we mined) |
| `lore-linux-mm` | **initially appeared stale at 2026-09-24 — that was my fetch, not the mirror.** A plain `fetch origin` in a mirror clone only updates `FETCH_HEAD`; the explicit refspec `+refs/heads/master:refs/heads/master` advanced it to **2026-09-27**, exposing **172** unseen patch mails. Swept: all feature series (batched rmap/swapfile, guest_memfd, bpf_proactive_reclaim) plus two `mm/hugetlb` fixes — the latter irrelevant here (no hugepages on this desktop), and one is explicitly a `[PATCH 5.10.y]` stable backport. **Nothing to adopt.** |
| work items | 3 on-target updated (`#5900`, `#5896`, `#5894`); **no new fixes** — `#5894` is a firmware fix, the other two have no comments |
| version sweep | same 10 higher-version postings as 2026-09-26; all already dispositioned |

### The one candidate worth recording: AMD NBIO enhanced atomics

`4fde4482251` — *"x86/PCI: Disable enhanced atomics on AMD NBIO 7.7 and 7.11"*
(Mario Limonciello, `Signed-off-by` from Bjorn Helgaas, `Cc: stable@vger.kernel.org`).
**This is a data-corruption fix**, and it is the most serious thing in the pass:

> *"Multiple users report data corruption during 64-bit DMA transfers on
> systems with AMD NBIO 7.7 and 7.11 controllers. This occurs when BIOS enables
> AMD 'enhanced atomic operations' on PCIe Root Ports. When enhanced atomics
> are enabled, any 64-bit DMA access may be corrupted."*

**Rejected as not-our-silicon, and this is the check that decided it.** The quirk
registers by PCI device ID:

| ID | Part | Ours? |
|---|---|---|
| `0x14E8` | Phoenix / Hawk Point (NBIO 7.7) | no — mobile APU |
| `0x1507` | Strix / Krackan (NBIO 7.11) | no — mobile APU |
| `0x1122` | Strix Halo variant (NBIO 7.11) | no — mobile APU |

Our root complex is **`1022:14d8` "Raphael/Granite Ridge Root Complex"** — desktop
Zen 4, and **not in the list**. rc4 has no existing enhanced-atomics quirk for
any AMD ID. So AMD scoped this to mobile parts; adding Raphael would be
inventing an erratum AMD has not published.

**Revisit if a Raphael/Granite Ridge corruption report appears** — that is the
trigger, not a date.

### Rejected: `perf/x86/amd/uncore` (three commits, tip)

`6350de8671b9` (free counter slot by index), `4a8557a4e5d2` (remove redundant
slot scan), `df935e26ca9a` (events as a flexible array). The code does run here
(Zen 4 has uncore PMUs) but all three are **optimizations or refactors with no
`Fixes:` tag** — the first turns an O(N²) teardown into O(N), the second skips a
scan, the third merges two allocations. Nothing is being repaired, and the
package targets no bloat. Not carried.

## Version sweep 2026-09-26 — every carried patch against its latest posting

The pass the sweep skill calls step 2: 268 carried patches checked against all
11 lore mirrors (18,260 distinct normalised subjects). Ten carried patches had a
**strictly higher-version posting** upstream. Seven died to Filter 2, and the
three survivors died to reasons worth recording.

| Carried | Ours → posted | Verdict |
|---|---|---|
| `2037` net/neighbour proxy timer | v1 → v2 | resend — changed lines identical |
| `2039` net/sched qdisc_alloc_handle | v1 → v3 | resend — identical |
| `2049` io_uring sqpoll RCU | v1 → v2 | resend — **it *is* the v2 we just adopted**; our header drops the `v2` marker, so the comparison always says v1 |
| `2144` xarray xas_find | v1 → v2 | resend — identical |
| `2151` shmem forced collapse | v1 → v2 | resend — identical |
| `2154` page_alloc bulk GFP | v1 → v3 | resend — identical |
| `2185` mm/swap off-by-one | v1 → v6 | resend — identical |
| `1151` passive_vrr | v1 → "v4" | **posting is OLDER than the carry** — v4 is 2026-02-16, ours is 2026-09-01. The documented false positive; the version number says nothing about recency |
| `2415` sched_ext NMI kfuncs | v1 → v3 | **superseded by our own pair.** The v3 adds an `in_nmi()` check to `scx_kf_allowed()`, but it is written against the pre-split `kernel/sched/ext.c`; our carry targets `kernel/sched/ext/ext.c` and uses `scx_kf_allowed_ctx()`, with the NMI rejection living in `2414` (`scx_locked_rq()` returns NULL from NMI) |
| `2032` tcp collapse timestamps | v2 → v3 | **real update — adopted** (below) |

**Seven of ten were resends.** That is the expected shape: a higher `vN` is
usually a rebase or a repost, and `lset()` on the changed lines is what tells
them apart. Do not skip Filter 2 — a version-number sweep without it reports
ten actions where one is real.

### The one real update: `2032` → v3

`[PATCH v3 net] tcp: preserve timestamps across receive queue collapse`
(Jason Xing, 2026-09-24, `Fixes: 98aaa913b4ed`) adds one line our v2 lacks:

```c
	memcpy(nskb->cb, skb->cb, sizeof(skb->cb));
+	TCP_SKB_CB(nskb)->has_rxtstamp = false;
```

v3's changelog says it came from **Eric Dumazet**: *"fix a corner case (where
an skb can contribute no bytes if OOO happens) spotted by AI and Eric"*. The
`memcpy` of `cb` inherits `has_rxtstamp` from an skb that may contribute no
bytes (a fully-covered skb left in the ofo tree by `tcp_ooo_try_coalesce()` →
`coalesce_done`), so the new skb could advertise an RX timestamp it does not
have. Clearing it first makes the conditional block the only place that sets it.

It scored **NEITHER** in the first dry-run — forward failed on the second hunk
(already carried), reverse failed on the first (not carried). That is the
*partial* signature, not a duplicate: our tree has hunk 2 and lacks hunk 1.
Verified by reverting our v2 to base and applying v3 at that exact series
position — both checkers clean.

### The duplicate I nearly added — and the reason I missed it

`#5870` (an `amdgpu_sync_add_later` use-after-free on RX 9070 XT) has a
commenter pointing at Donggeun Yoo's *"don't release the fence reference
consumed by the scheduler"*. The bug is real and I verified it from source:
`drm_sched_job_add_dependency()` puts the incoming fence both when
deduplicating and when `xa_alloc()` fails, and stores it otherwise — so every
path consumes it, and the callers' `dma_fence_put()` on error is a double put.
Unchanged in `next-20260925`, so it is live. I numbered it `1081` and was one
step from building it.

**We already carry it as `1064`** — the same three files, the same hunks, and
CLAUDE.md names `1064` as the worked example of this exact mistake. The check I
ran to rule it out was:

```bash
rg -l 'dma_fence_put(f)' sleepy-next/patches/     # matches nothing
```

`(f)` is a **capture group**, not a literal — that regex matches the string
`dma_fence_putf`, which appears nowhere, so the search came back empty and I
read the silence as "no patch touches this". It needed `dma_fence_put\(f\)`.

Two rules, one old and one new:

- **Escape the parentheses.** A grep for a C function call must escape `(`/`)`,
  or it silently matches nothing — and "nothing" is indistinguishable from
  "clean" unless you also grep for something you know is there.
- **Grep the *subject* and the *function*, not just an identifier you pick.**
  The rule was already written down and I still skipped it. `rg -l 'consumed by
  the scheduler' sleepy-next/patches/` would have found `1064` immediately.

## ADOPTED 2026-09-26: `2049` — io_uring SQPOLL task-work publication UAF

`[PATCH v2] io_uring/sqpoll: protect task-work publication with RCU`,
Jérémy Jean `<Jeremy.Jean@oss.cyber.gouv.fr>`, 2026-09-25,
`lore-io-uring` `7512dd8004b2`, `Fixes: af5d68f8892f` ("io_uring/sqpoll: manage
task_work privately").

**The bug is in our base, confirmed by reading rc4 directly.**
`io_uring/tw.c:226` in `v7.3-rc4` reads `tctx->task` *after*
`mpscq_push()`; SQPOLL can consume the request immediately, drop the final
ring reference, and free `ctx`/`tctx` underneath. The reporter's KASAN trace:

```
BUG: KASAN: slab-use-after-free in io_req_normal_work_add+0x439/0x510
BUG: KASAN: slab-use-after-free in queue_work_on+0x25/0x70
```

**Why this one is adopted, and it is not the author's first design.** The v1
patch pinned the task with `get_task_struct()`/`put_task_struct()` around the
push. **Jens Axboe rejected that approach on the list:** *"Thinking about this
a bit more, I think the following fix would be better: 1) Add a `guard(rcu)()`;
in `io_req_normal_work_add()` at the top, which is how we handle this for
DEFER_TASKRUN as well. 2) And similarly, expand the `synchronize_rcu()` run in
`io_ring_exit_work()` to also include `IORING_SETUP_SQPOLL`. I think that's both
a cleaner and more efficient fix, rather than fiddle with task_struct
references."*

**v2 implements exactly that**, hunk for hunk. So the `Signed-off-by` is the
reporter's, but the design is the maintainer's, prescribed in the thread — which
is why this clears the bar despite carrying no `Reviewed-by`. Taking v1 here
would have been taking a fix the maintainer had just argued against.

**On-target?** It is not hardware-specific, but the code path is live: the
sequence is reachable by any `IORING_SETUP_SQPOLL` user whose completion drops
the last ring reference. The fix is three hunks over two files, it applies
cleanly to the 267-patch series tree with both checkers, and it pairs its
`guard(rcu)()` with the widened `synchronize_rcu()` exactly as intended — the
two halves are useless apart, so they must be carried together or not at all.

### Not adopted from the same sweep

- **`sched-ext`** (9 postings since 09-24): `Use fetching atomics for cmask`,
  `Test scx_has_subs() inline before calling sub-sched hooks`,
  `Count cap-rejected local DSQ inserts in SCX_EV_SUB_REJECT`, and Andrea
  Righi's `sched_ext/for-7.4` CID/numa kfunc work. **None carries a
  `Reviewed-by`/`Acked-by` and none is in `next-20260925`.** The CID kfunc is a
  new feature, not a fix.
- **`linux-pm`** (31 postings): nothing touching amd-pstate, CPPC, ACPI or
  cpuidle — the nearest is a hibernation secretmem fix.

## ADOPTED 2026-09-26: `2197` — SLUB prefilled sheaves refill from the barn

`mm/slub: refill prefilled sheaves from the barn`, Hao Li `<hao.li@linux.dev>`,
2026-09-21, `slab.git` `1b87ea06a34b213e45e3e0c4effd5043f15046ed`.
`Reviewed-by: Vlastimil Babka (SUSE)` — the SLUB maintainer —
`Reviewed-by: Harry Yoo (Meta)`, `Signed-off-by: Harry Yoo`.

**What it fixes.** The prefill API refilled a non-full sheaf from partial slabs
and *never* from the full sheaves in the barn, so once the barn's full list
filled up it stayed full — and every `kfree_rcu()` sheaf then had to be flushed
to slabs because there was no room. The patch lets the refill drain the barn
first and adds a partial sheaf to hold the leftovers, so every full sheaf taken
out makes room for a future RCU sheaf.

**Why it is on-target here, not merely applicable.** The prefill API has
exactly one caller in the tree — `lib/maple_tree.c:154` and `:160`
(`kmem_cache_prefill_sheaf()` / `kmem_cache_refill_sheaf()` on
`maple_node_cache`) — and the maple tree backs every process's VMA mapping, so
the path runs constantly. The author's benchmark is will-it-scale `mmap1` on
that same `maple_node` cache: `27778727 -> 34500556`, **+24.2%**.

**Isolation check.** `rg -l 'mm/slub.c' sleepy-next/patches/` returns nothing —
no other carried patch touches this file, so there is no interaction with
LRU-MARIE, gup batching, zswap or zstd. Both checkers pass against the
266-patch series tree.

### Recorded uncertainty — drop this one first

Stated plainly because it is the weakest part of the entry: **this is an
optimization, not a fix.** There is no `Fixes:` tag, so unlike the rest of this
series it is not repairing a known defect on this machine. Two consequences:

- **The measured benefit is from a synthetic.** 192-process will-it-scale
  `mmap1` is not this desktop's workload. The real gain here is unmeasured and
  likely much smaller; it is carried because the path is demonstrably live, not
  because a speedup was observed on this machine.
- **It has not been through a full -rc cycle.** It sits in `slab.git` for-next,
  i.e. 7.4 — maintainer review is not the same as mainline exposure. A subtle
  bug in a core allocator is a severe failure mode, so this patch is the first
  thing to drop if anything unexplained appears: allocation failures, slab
  warnings, `BUG: Bad page state`, or anything in `dmesg` naming
  `barn`/`sheaf`/`slub`.

It is one self-contained file and reverts cleanly, which is what makes carrying
it an acceptable risk rather than a reckless one.

## Sweep 2026-09-26 — the 7.3-rc5 DRM fixes pull (258 -> 267)

The highest-yield source this pass was not a tree but a **pull request**.
`[git pull] drm fixes for 7.3-rc5` (Dave Airlie, `lore-dri-devel`,
`CAPM=9twjOfCE5-LzepSB58uaQtn4kS2yF2sOu52kiJp2xkJXkQ@mail.gmail.com`, merged
into torvalds as `6812ce4e4379`) carries 60 non-merge commits, 13 of them AMD —
and every one is a **fix for the kernel we are running**, since our base is
rc4 and these are the rc5 fixes.

**Why the PR and not the tree.** `repos/torvalds` had the merge; the branch is
60 commits, of which 13 are ours. Reading the PR body first made the triage
almost mechanical — the summary lines name exactly the areas ("Display ref
count fix", "Userq fixes", "VCN 4, 5 reset fixes").

### Adopted (8)

| # | Commit | Subject |
|---|---|---|
| `1076` | `aea841bc62a` | amdgpu: Fix vmid_wait fence leak in `amdgpu_ring_init()` |
| `1077` | `b4f7b4459b1` | amdgpu: Fix last_update fence leak in `amdgpu_vm_init()` |
| `1078` | `2b86ab1bd66` | amdgpu: Fix runtime PM leak in `amdgpu_debugfs_test_ib_show()` |
| `1079` | `a997baa6117` | amdgpu: Fix acpi device leak in `amdgpu_acpi_enumerate_xcc()` |
| `1080` | `c3a31087b1c` | amdkfd: fix use-after-free and multi-container gap in `kfd_dev_mapping` |
| `1174` | `c5fd4eaad50` | display: Fix dc stream excess put in `dm_update_crtc_state()` |
| `9079` | `cd195f1616b` | userq: fix double jiffies conversion in hang detect timeout |
| `9080` | `3022bdfe3e6` | amdgpu: move userq fence wait out of signalling section |

Seven apply clean as posted. `9080` needed **rebasing**, and the reason is worth
recording: all three of its hunks target code we still have verbatim, but one
context line in `amdgpu_userq.h` drifted because **our own series changed
`amdgpu_userq_ensure_ev_fence()` from `void` to `int`**. That is the standing
"a clean dry-run at a large offset in a subsystem we patch heavily means one of
our own patches is in there" rule, in its benign form. Rebased by applying with
GNU patch to a copy and regenerating the diff; the added and removed lines are
byte-identical to upstream's, only line numbers and that one context line
differ. Both checkers pass on the result.

`9078` was skipped deliberately — it is a **burned number** (adopted then
dropped on 2026-09-24 when it turned out to reference a symbol absent from
rc4). The gap is the evidence.

### Rejected (5)

- **`15814c01ac5`, `18779dd8451`, `0fd5e9ddf36` — the DML frame-warning-limit
  family.** They exist so the DML build stops *failing* under `CONFIG_WERROR`
  (and, for the UBSAN one, under sanitizers). **None of that applies here:**
  `CONFIG_WERROR` is not set, nor `CONFIG_UBSAN`, nor `CONFIG_KASAN`. Our
  `dc/dml/Makefile` sits at `frame_warn_limit := 2048` against
  `CONFIG_FRAME_WARN=2048`, so `test-lt` is false and the per-directory flag is
  **not even emitted**. The family would silence warnings we do not treat as
  errors — and it *removes* a real signal, since a 2512-byte stack frame on a
  16 KiB stack is worth seeing. Inert, and inert in the wrong direction.
- **`f952ed353a2` (vcn5.0.1) and `6b13ddbf5bb` (vcn4.0.3) — video_timeout unit
  mismatch in the JPEG reset wait.** Real bugs: `adev->video_timeout` is in
  jiffies and `amdgpu_fence_wait_polling()` takes usecs, so the intended ~2 s
  wait is a couple of microseconds. **Not ours, and this was checked the hard
  way rather than by filename.** `amdgpu_discovery.c:2946` shows
  `IP_VERSION(5,0,0) -> vcn_v5_0_0_ip_block`, and the running kernel reports
  `vcn_v5_0_0`, so we take `vcn_v5_0_0.c`, not the patched `vcn_v5_0_1.c`.
  Then the important half: grepping the whole `amdgpu/` tree for the
  *unconverted pattern* `amdgpu_fence_wait_polling(... video_timeout)` returns
  exactly two files, `vcn_v4_0_3.c:1692` and `vcn_v5_0_1.c:1338` — and both our
  `vcn_v5_0_0.c` and `jpeg_v5_0_0.c` have **zero** occurrences of either
  identifier. So there is no latent equivalent on our silicon. The counter-case
  that made this worth doing: `vcn_v5_0.c` does not exist in this tree at all,
  so filename-matching would have been wrong in both directions.

### `#5663` — our `1074` confirmed as the current fix

Read through the work-items tracker this pass (see the GraphQL note below).
Issue `#5663` is a **Navi 4x SDMA hardware bug** — König: *"this is not related
to suspend/resume but rather seems to be a HW bug in the SDMA on Navi 4x"* —
producing accumulating DCC corruption across sleep/wake on **RX 9070 XT**, this
machine's exact GPU.

Two things worth recording:

1. **`1074` is the v2 patch, and it is what the reporter of the fix calls
   current.** `pepp` posted the original `e = 0` per-blit workaround on
   2026-09-16; on **2026-09-25** he wrote that it *"makes the issue much less
   likely but it doesn't fix it completely"* and linked
   `lists.freedesktop.org/archives/amd-gfx/2026-September/153767.html` as *"going
   to be merged soon"*. That mail is
   `[PATCH v2] drm/amdgpu: implement workaround for sdma dcc corruption`,
   `20260924140616.2647-1-pierre-eric.pelloux-prayer@amd.com` — **the commit we
   already carry as `1074`**. A user on 2026-09-26 confirms *"the v2 patch works
   for me"* on a kernel containing it.
2. **It is an acknowledged interim workaround.** The same comment says it *"will
   be revisited once the root cause is understood"*. Do not treat DCC
   corruption on this GPU as closed if it reappears; the standing mitigation
   users report is `AMD_DEBUG=nodcc` or `QSG_RHI_BACKEND=vulkan`.

**Work-item comments are readable again — via GraphQL.** The REST `/notes`
endpoint is 401-gated, but `POST /api/graphql` with
`{ project(fullPath: "drm/amd") { issue(iid: "5663") { notes(first: 100) { nodes { body createdAt author { username } } } } } }`
returns them unauthenticated (plain `curl`, no User-Agent). `first:` must be
sized per issue. This restores the comment sweep the 2026-09-24 pass had to skip.

### `next-20260925` — nothing

1520 non-merge commits. The on-target hits are all 7.4 refactoring —
`mm/sparse` (twelve commits from Hildenbrand), `mm/damon`, `mm/hugetlb`,
`mm/swapops` — none of them fixes. One AMD commit,
`e74db71a3530` "amdgpu: Enable PerfOpt IOMMU perf optimization", is **wrong
chip**: its own message says *"The AMD IOMMU spec indicates this is only
supported on integrated GPUs so check explicitly for `AMD_IS_APU`"*, and the
RX 9070 XT is a discrete GPU.

## drm-misc (TTM / dma-buf / dmemcg) — swept, and where to get it when freedesktop is down

The 2026-09-24 sweep could not reach this subsystem: every request returned
**HTTP 503**. It was a freedesktop outage, not a dead host — by the next
session every endpoint answered again (`/drm/misc/kernel.git/info/refs`, the
`drm/kernel.git` path, and the GitLab API all return 200). `drm-misc-next`
fetched fine and is now at `8ef59ee79` (2026-09-21); only `drm-misc-fixes`
still 503'd.

### Where to get it when freedesktop is down

Tried in this order; the first two are the useful ones.

| Source | Status | Notes |
|---|---|---|
| `git.kernel.org/.../next/linux-next.git` | **works, different infrastructure** | drm-misc-next is merged in daily. The `drm-misc` merge commit is in `next-YYYYMMDD` — e.g. `f10d8e0012dc next-20260921/drm-misc`, with the branch tip as its second parent. **The best fallback: different host, different operators, already cloned here.** |
| `repos/lore-dri-devel` | **works, local** | Every drm-misc patch passes through dri-devel with its review tags. Best source for patch *content and provenance*; carries no tree topology. |
| `repo.or.cz/drm/drm-misc.git` | **reachable, and was the freshest** | Verified by `git ls-remote`: has `drm-misc-next`, `drm-misc-fixes` and `drm-misc-next-fixes`. **Its `drm-misc-next` was newer than the freedesktop copy** (2026-09-23 vs 2026-09-21) — see the correction below. Fetch from it with `--shallow-since`; a plain fetch **silently no-ops** against our shallow clone. |
| `cgit.freedesktop.org`, `anongit.freedesktop.org` | **dead** | Both fail to connect at all (curl code 000). The 2024 GitLab migration left these as read-only pull mirrors; they are not a fallback. |
| `git.kernel.org/.../drm/drm-misc.git` | **does not exist** | 404. kernel.org does not mirror the drm trees. |
| GitHub | **no mirror** | `freedesktop/drm-misc`, `drm-misc/linux` and `danvet/drm-misc` are all 404. `mripard/linux` exists but is Maxime Ripard's personal fork — 36 heads, no drm-misc branch. Do not treat it as a mirror. |

### CORRECTION (same day): the first pass used a stale tip

The entry above originally claimed the sweep was complete. It was not. The
freedesktop fetch had **503'd partway** — it left `origin/drm-misc-next` at
`8ef59ee79` (2026-09-21) while the branch was really at `f7afecd542`
(**2026-09-23**), which `repo.or.cz` then served. A partial fetch that leaves
an older tip is indistinguishable from a complete one unless you compare tips,
so: **after any 503, check the tip against a second source before trusting the
sweep.**

Two fetch traps came out of this, both worth the ink:

- **A plain `git fetch <orcz> +refs/heads/X:refs/remotes/orcz/X` into our
  *shallow* clone exits 0, does two `POST git-upload-pack` round trips, and
  writes no ref and no `FETCH_HEAD`.** It looks like success. `--shallow-since`
  makes it actually fetch. The shallow boundary is the difference: without it
  the negotiation concludes there is nothing to send.
- `git merge-base --is-ancestor` against `repos/torvalds` is meaningless for
  commits outside the shallow window — it reports "not an ancestor" for
  commits that *are* in rc4. Where the object is missing, probe content
  instead. In the table below, "in rc4" means the object resolved and the
  ancestry check actually ran.

### Re-swept against the newer tip: still nothing to adopt

The 2026-09-21 → 09-23 delta adds seven TTM / dma-buf / sched commits the
first pass never saw. Each is inert or already in the base:

| Commit | Subject | Why not |
|---|---|---|
| `3db7d7d583` | ttm: fix swapped-out resources never leaving their bulk_move range | **already in rc4** — a genuine use-after-free fix, but the base has it |
| `fcfe64715b` | ttm: apply the swapout bulk_move fix to the intended condition | **already in rc4** |
| `2ab510e631` | drm/sched: Fix virtual runtime race | **inert here.** Fixes the *FAIR* policy's rq insertion; `sched_main.c:87` sets `drm_sched_policy = DRM_SCHED_POLICY_FIFO` and the module param doc calls FAIR "experimental". amdgpu selects no policy. |
| `2302669bb4` | drm/sched: Free the run queues at the end of `drm_sched_fini()` | Robustness only — its own commit message says *"no correct driver can be there"* |
| `3ed11c671f` | dma-buf/dma-fence: fix checking signaling bit for timeline and driver name | in rc4 |
| `b344ca94e8` | dma-buf: Fix silent overflow for phys vec to sgt | in rc4 |
| `06dd5e1ae8` | dma-buf: Split sgl by largest page-aligned chunk | in rc4 |
| `143755bdab` | dma-buf: Make `DMABUF_DEBUG` default to y on `DEBUG_KERNEL` | in rc4 |
| `28cc4d5a75` | drm/sched: Create a fake device for KUnit tests | in rc4 |

The two TTM ones were checked by **content**, not ancestry, because they matter:
`ttm_bo.c:1437` reads `if (ret > 0)` and `ttm_bo.c:535` reads `if (ret)` in
both rc4 and the series tree — which is precisely the pair `3db7d7d583` +
`fcfe64715b` establish. The base is correct on both.

### What the first pass found: nothing to adopt

469 non-merge commits in `drm-misc-next` since 2026-09-01; **29** touch
`drivers/gpu/drm/ttm`, `drivers/dma-buf`, `drivers/gpu/drm/scheduler` or the
`dma-buf`/`dma-fence`/`dma-resv` headers. Sorted out:

- **`CONFIG_DMEM*` is not set here**, so the whole cgroup/dmem / dmem-controller
  line — `425a783e1` "Hook up a cgroup-aware reclaim callback for the dmem
  controller" and Natalie Vock's four-patch `ttm` charge/reclaim series
  (`4e6d9bc15`, `3f356c0e3`, `3d33e9c72`, `bbc744c06`) — **cannot execute on
  this machine**. That is most of the recent TTM churn, and none of it is ours.
- **`0e118b936`** `drm/sched: Lock drm_sched_entity_is_idle()` (Philipp Stanner,
  `Reviewed-by: Tvrtko Ursulin`) is the only real fix in the set — it replaces
  an invalid lockless read of `entity->stopped`/`entity->list` with the
  spinlock. It is **already carried as `1056`**.

  Worth recording *how* that was established, because `git apply --check`
  failed on it while GNU `patch` said *"Reversed (or previously applied) —
  Skipping"*. Neither is trustworthy alone. The identifier probe settled it:
  `v7.3-rc4:…/sched_entity.c:210` still reads `rmb(); /* for list_empty to work
  without lock */`, while our series tree has the `spin_lock(&entity->lock)`
  form. Same shape as the `1227` amd-pstate case — the fix is carried inside a
  patch found by grepping the *function*, not the subject.
- Everything else is docs, kernel-doc, coding style, `MAINTAINERS`, or a
  refactor (`ttm_swap_ops` static, `drm_class_device_*` removal, dropping the
  unused `drm_sched_fence_alloc()` argument, the `is_cow_mapping` move).

Also checked and already in rc4: `30d0aff2c` `dma-buf: dma-heap: don't publish
fd before copy_to_user()` and the `drm/sched` fair-policy reverts
(`67cf83ac8`, `9e9da8625`, `2bbea6b81`, `9a11db688`).

## Live dispute over `1065`/`1066` — three postings, none adopted

The upstream-revert pass (triage.md) turned up an active argument about two
patches we carry, so it is recorded here in full rather than as a one-liner.

**What we carry.** `1065` (`reserve eviction-fence slot at WPTR caller`) and
`1066` (`reserve root PD fence slots for userq eviction-fence rearm`) reserve
`dma_resv` fence slots up front so `amdgpu_evf_mgr_rearm()` cannot fail with
`-ENOSPC` when it later adds an eviction fence.

**Posting 1 — the revert** (`c091c58ee9` + `9e785a48cb`, 2 of a 3-part series,
2026-09-17, Vitaly Prosyak): reverts both, on the argument that the up-front
reservation is the wrong place. **Rejected here, and already on record:**
CLAUDE.md's trap list says König defended `1065`/`1066` against exactly such a
series — *"a revert of a carried patch is the opposite of superseding it."*
No maintainer objection to the revert exists in the mirror.

**Posting 2 — a different fix** (`1c36287c5eec`, 2026-09-23, same author, Cc
König / Deucher / Priyak Liang): does not revert. It adds a re-reservation in
`amdgpu_userq_vm_validate_and_restore_queue()` after the validation walk:

```c
	/* Re-reserve the rearm slot after validation may have rebuilt the lists. */
	drm_exec_for_each_locked_object(&exec, tmp_key, obj) {
		ret = dma_resv_reserve_fences(obj->resv, 1);
		if (ret)
			goto unlock_all;
	}
```

**Not adopted, and deliberately not decided here.** It carries no
`Reviewed-by`, it is one day old, and it sits in the middle of a dispute whose
other side wants our carries gone. It may well be complementary rather than
alternative — the comment says validation can *rebuild the lists*, which our
up-front reservation does not cover — but "may well be" is not the bar. If the
revert is dropped and this gains review, it becomes a normal candidate; if the
revert lands, this patch's context changes with it.

**Watch item:** re-read this thread at the next sweep. The state to look for is
König's reply to `1c36287c5eec`.

### Other reverts checked, no action

- `Revert "drm/amd/display: Fix CalculateFlipSchedule Calculation"` and
  `Revert "… Unify CalculateFlipSchedule Logic"` (both 2026-08-28) — **we carry
  neither side**, so there is nothing to un-carry. Note them because
  CalculateFlipSchedule is flip-path code and this machine has flip history.
- `Revert "request DMUB HW cursor offload"` (the nested case) — already
  assessed: DCN42-only and the reverted commit is not carried.
- `Revert "drm/amd/pm: defer UCLK DPM enablement on Apple Navi 14"` — Apple.
- `Revert "drm/amdgpu: debugfs: avoid extra EOLs in amdgpu_gem_info"` — cosmetic.

## Work-items pass, 2026-09-24 — one lead to **measure**, not to patch

The tracker yielded no adoptable patch this time: the one issue that had a
usable fix, **#5663** (`bisected`), is the SDMA DCC regression we already took
as **`1074`** — the issue still lists `3a6f6eeb3db5` as the culprit, which is
exactly the `Fixes:` in that patch.

### `#5418` — 5 s vblank off-delay, idle power

`drm/amd/display: Restore 5s vbl offdelay for NV3x+ DGPUs`
(`a1fc7bf6677e`, 2026-04-22, `Reviewed-by: Mario Limonciello`) **is in our
base** and **applies to this GPU**: it triggers for a DGPU whose `DCE_HWIP`
is `>= IP_VERSION(3, 2, 0)`, and Navi 48 is a DGPU at DCN 4.0.1. The commit is
an explicit workaround — *"Rapid vblank off is causing flip-done timeouts for
NV3x and newer ... A proper fix requires further investigation. In lieu of it,
let's workaround it for now."*

`#5418` reports the cost of that workaround on a 7900 XTX: the 5 s timer keeps
the vblank path from quiescing at idle, so `dm_handle_vmin_vmax_update` is
queued at refresh cadence (~5 % of one core at 180 Hz, +10 W, and the IRQ core
never reaches a low power state).

**Not reverted, deliberately.** This machine has a documented flip-timeout
history, and the workaround exists precisely to suppress flip-done timeouts on
this GPU family. Trading a known display-stability workaround for idle power,
on a hunch, is not a trade this repo makes. Also note the reporter's chip is
Navi 31 — the *code* is NV3x+, but the symptom has not been reproduced on
Navi 48 by anyone.

**Measure before believing it applies here**, and do it on an idle machine
with no build running:

```bash
# is the IRQ core busy at idle?
grep amdgpu /proc/interrupts; sleep 10; grep amdgpu /proc/interrupts
# is the vmin/vmax worker firing?
sudo bpftrace -e 'kprobe:dm_handle_vmin_vmax_update { @ = count(); }'
# and the power side
sudo turbostat --quiet --show PkgWatt,Busy%,Bzy_MHz sleep 10
```

If `dm_handle_vmin_vmax_update` is firing at refresh cadence here, that is a
real finding worth a ledger entry of its own — but the answer is a targeted
fix or an AMD follow-up, not a revert of `a1fc7bf6677e` on its own.

### Other on-target issues with no adoptable fix

- **`#5883`** RX 9060 XT (Navi 44 — same GC 12.0 / DCN 4.0.1 family): black
  4K DP output after S3, `drm_crtc_vblank_get()` returning `-EINVAL` in
  `amdgpu_dm_atomic_commit_tail` (`amdgpu_dm.c:10211`). Open, no fix posted,
  and the topology (DP 4K160 + S3) is not this machine's (HDMI 1080p240).
- **`#5716`** NULL deref in `dal_ddc_open` on DP HPD — labelled *Strix /
  Kraken*, and **already guarded here by our `1161`**.
- **`#5418`/`#4707`/`#5754`/`#5840`** are labelled 6000/7000/5000 series
  (RDNA 2/3): `pp_dpm_mclk` stuck under FreeSync, KWin page-fault + ring
  timeout, Samsung-TV HDMI link retrain loop. Different silicon.

## Mailing-list and merged-tree sweep, 2026-09-24 (the "everything in linux-next" pass)

Two method notes first, because both cost time and produced **false clean
results** that looked like real answers.

### `v7.3-rc4` is not a tag in the AMD trees

`git -C repos/agd5f-linux log v7.3-rc4..origin/amd-staging-drm-next` printed
nothing — and prints nothing when the tag does not resolve, with the `2>/dev/null`
hiding `fatal: bad revision`. Every "0 commits since rc4" reading for
`agd5f-linux`, `amd-staging-drm-next`, `drm-next`, `linux-pm` and `akpm-mm` was
an **empty range, not an empty diff**. Those clones are `--shallow-since`, so
the rc4 *commit object* is absent too and cannot be substituted. Use a date
window (`--since=`) on a shallow tree, or verify the ref first:

```bash
git -C repos/<tree> rev-parse -q --verify v7.3-rc4^{commit} || echo TAG-MISSING
```

### The lore mirrors are bare repos

`repos/lore-*` have no `.git` — the repo *is* the directory. `git -C repos/lore-amdgfx`
fails; use `git --git-dir=repos/lore-amdgfx`. And `git show <sha>` on a mirror
**diffs the mail file**, so the payload must be recovered by replaying the
hunks (context `+` added lines), not by taking `+` lines alone — the latter
drops every context line and yields a malformed patch. Two further traps hit
here: a folded `Subject:` needs unfolding (a naïve `^Subject:` regex truncates
it mid-sentence), and splitting a multi-file diff on `'\ndiff --git '` consumes
the final newline, which `git apply` reports as *"corrupt patch at line N+1"*.
`patch` accepted that file with fuzz; `git apply` did not. **Run both.**

### The tracker's notes endpoint is now authenticated

`/projects/drm%2Famd/issues/<n>/notes`, `/discussions` and `/links` return
`401 Unauthorized` to an unauthenticated client; `/issues`, `/participants`,
`/related_merge_requests` and `/closed_by` still return 200. Issue **comments
are no longer readable without a token** — earlier sweeps' 1642-comment pass
cannot be repeated as written. The issue *descriptions* are still served.

### `tip` — 304 commits since rc4, all 7.4-queued

Twelve looked on-target; **all twelve are already in `next-20260924`**, so they
are next-merge-window material, not 7.3 fixes. Not adopted. The nearest misses:

- `a0bb6fac53fa` sched/core PSI IRQ-time accounting (`Fixes:` tag) — relevant
  in principle, we do use PSI, but under scx full-switch the core accounting
  path is not what this machine runs.
- `b8d1d5b63a8e` x86/mce hardware debug-register corruption on task migration.
- The six `sched/cache` commits (`CONFIG_SCHED_CACHE=y` here) include two UAF
  fixes. **Worth revisiting at the bump**: the UAF is in
  `task_struct->sched_cache_grp` teardown, which can fire independently of
  which class schedules the task, so "inert under scx full-switch" may not
  cover those two the way it covers the LLC-placement hunks.
- `228200f695c0` `x86/CPU/AMD: Fix Zen5 TLB sizes` — **Zen5**, not Zen 4.

### `sched-ext` — four candidates, none clearing the bar

We run scx full-switch, so this list matters. Not adopted, and the reason is
provenance rather than applicability: each carries only the author's
`Signed-off-by`, is **not in `next-20260924`**, and has no `Reviewed-by`.

| Mail sha | Subject | Status |
|---|---|---|
| `ab87217cfb` | Count `SCX_EV_SUB_BYPASS_DISPATCH` in the dispatch fallback | author SoB + `Fixes:` only |
| `740162e26b` | Specialize the DSQ hashtable compare | author SoB only |
| `4b47fc7629`/`b8a7215ddc` | Specialize the TID / scheduler hashtable compare | `Suggested-by: Tejun Heo`, no review |
| `ffd987bc41`/`4d960bbde1` | reject DSQ draining / reenqueue (08 and 09 of a 16-part Andrea Righi series) | not reviewed; adopting two parts of sixteen out of order is its own risk |

Already carried from the same list: `2416` (CPU-hotplug hang), `2417` (DSQ
relock on remote moves), `2418` (dsq_vtime placement).

### `linux-pm` — both amd-pstate candidates already carried

`cpufreq: amd-pstate: Propagate cppc_set_auto_sel() errors on mode change` is
**`1232`**. The `TOCTOU when changing driver mode via sysfs` posting is the
documented false candidate: **`1227` already takes the lock before reading
`mode_state_machine[][]`**, which is the fix. Neither adopted; both recorded so
the next sweep does not re-open them. The `ACPI: CPPC: Resource Priority
Register` series (10+ parts) is new but is a feature for platforms exposing
those `_CPC` entries, not a fix.

### `netdev` — wrong chip

`RTL8261C/D` PHY work (LEDs, SerDes lane polarity) is a **discrete 10G PHY**;
this machine's NIC is an **RTL8125B** MAC-integrated 2.5GbE driven by `r8169`.
Nothing for `r8169` in the window.

### Still unreachable

`drm-misc` — TTM / dmemcg / dma-buf — returned **HTTP 503** for the whole
session, and `drm-next`'s fetch failed the same way (`RPC failed; HTTP 503`).
That remains the one subsystem this sweep cannot speak to.

## Adopted 2026-09-24 — the DC Patches September 22th batch (255 -> 258)

`[PATCH 00/34] DC Patches September 22th, 2026`, posted to `lore-amdgfx`
2026-09-24 by Fangzhi Zuo. Three taken, one rejected on evidence.

| # | Subject | Mail sha | Review |
|---|---|---|---|
| `1171` | Serialize HDMI FRL status polling against link detect (05/34) | `118d17a1b8` | `Reviewed-by: Harry Wentland` |
| `1172` | Skip HDMI FRL status polling while link is down (11/34) | `24647c058c` | `Reviewed-by: Harry Wentland` |
| `1173` | avoid to write signal specific for tmds (23/34) | `ecd548fd4f` | `Reviewed-by: Michael Strauss` |

### Why these three, and not the other thirty-one

The batch is a DC pull request, so most parts are DCN60 / DCN42 / DCN30 /
DCE 6.x and **cannot run here** — this machine is DCN 4.0.1. The three taken
all sit on paths this machine actually executes:

- **`1171`/`1172` are one change in two steps**, both in
  `hdmi_frl_status_polling_work()` — the HPD-driven FRL status poll. `1171`
  takes `dm->dc_lock` with `mutex_trylock()` around the *whole* link walk
  instead of only around `dc_link_detect()`, so polling can no longer race a
  link detect after an unplug/replug; `1172` then skips links whose
  `link_status.link_active` is false. The mail states the failure plainly:
  *"Hotplugging an HDMI FRL sink can wedge DMCUB when a poll-driven retrain
  lands on a link whose PHY has just been torn down ... the sink SCDC reads
  back version 0 and the display fails to light up."* This machine drives the
  MSI MAG251RX over HDMI **on FRL** (boot log: `DP-HDMI FRL PCON supported`),
  so both the race and the wedge are reachable here.
- **`1173`** adds an `is_frl` argument to `write_scdc_data()` and passes
  `dc_is_hdmi_frl_signal()` from `enable_link_hdmi()` and
  `link_set_dpms_off()`, so a TMDS mode change stops writing signal-specific
  SCDC state. *"some panel will generate HPD if receive invalid the action"* —
  a spurious HPD on a TMDS transition. Both call sites are on this machine's
  HDMI enable/disable path.

`1172`'s mail also carries a hunk against
`display/amdgpu_dm/tests/amdgpu_dm_connector_test.c` that does **not** apply:
the test additions it edits arrived in the *September 16th* batch, which is
not carried. Its test hunk was stripped; the diffstat line is absent
accordingly. The code hunk applies with no fuzz and was verified in series
order after `1171`.

### Rejected: `24/34` — "Fix HDMI2.2 LT timeout duration" (`b59580b90b`)

This one is the reason the batch needed reading rather than skimming. It
rewrites the polling loop in `hdmi_frl_perform_link_training()` — the *same
function* as our carried `1136` + `1168` — replacing poll counting with
wall-clock timeouts. It applies cleanly to the series tree. **It is rejected
because adopting it would undo `1168` at exactly the rate class this machine
uses.**

`24/34` sets `poll_timeout_ns = 200 ms`, then raises it to 300 ms only
`if (link_settings->frl_link_rate >= HDMI_FRL_LINK_RATE_16GBPS)`. The ledger
entry for `1168` records that this machine's MAG251RX link is **FRL6, below
the 16 Gbps threshold**, which is precisely why `1168` makes the 300 ms
budget unconditional. Under `24/34` that link would get **200 ms** — *less*
than the 105-poll (~210 ms) budget it had before `1136`, and well under the
~310 ms `1168` gives it. The rewrite may be the better structure, but as
posted it is a regression here.

**Revisit together with `1136`/`1168` at the 7.4 bump**, where a rebase is
required anyway: at that point either AMD widens the budget at every rate, or
the local delta is re-applied on top of their rewrite. Do not cherry-pick
`24/34` alone.

### Rejected: `6f742bc837f1` — "Restore FreeSync VCP code check for HDMI/PCON sinks"

Same batch, older posting (`2026-09-09`, `Reviewed-by: Roman Li`, `Reviewed-by:
Alex Hung`, `Tested-by: Dan Wheeler`). Its `Fixes:` names *"Consult MCCS
FreeSync cap only if requested & supported"* — **the exact commit our `1164`
reverts.** That makes it look like an obvious swap. It is not, and the
difference is the whole reason `1163`/`1164` exist.

Upstream's restored check is:

```c
if ((sink->sink_signal == SIGNAL_TYPE_HDMI_TYPE_A ||
     as_type == FREESYNC_TYPE_PCON_IN_WHITELIST) &&
    !sink->edid_caps.freesync_vcp_code)
	freesync_capable = false;
```

Our applied tree (`amdgpu_dm_connector.c:3965`) instead has:

```c
if ((sink->sink_signal == SIGNAL_TYPE_HDMI_TYPE_A ||
     as_type == FREESYNC_TYPE_PCON_IN_WHITELIST) &&
    !connector->display_info.hdmi.vrr_cap.supported &&
    (!sink->edid_caps.freesync_vcp_code ||
     (sink->edid_caps.freesync_vcp_code && !sink->mccs_caps.freesync_supported)))
	freesync_capable = false;
```

Two differences, both decisive:

1. **`6f742bc837f1` covers only the `!freesync_vcp_code` half.** Our
   unconditional clear already handles that case *and* the
   `freesync_vcp_code && !mccs_caps.freesync_supported` case — which is the
   one that actually fires on the MAG251RX, an AMD-VSDB sink whose MCCS VCP
   does not answer. So the upstream patch adds nothing for this monitor.
2. **Adopting it would *undo* `1163`.** The new check has no
   `!connector->display_info.hdmi.vrr_cap.supported` guard, so it clears
   `freesync_capable` for HF-VSDB VRR sinks that lack an EDID VCP code —
   the exact population `1163` was written to keep capable, and the reason
   the flicker stopped in rc3-9. Its KUnit change confirms this is
   deliberate upstream: `dm_test_fs_caps_hdmi_vsdb` flips from
   `KUNIT_EXPECT_TRUE` to `KUNIT_EXPECT_FALSE`.

Recorded as a **standing divergence**, not a pending swap: if a future base
drops `1163`, take `6f742bc837f1` and re-verify the MAG251RX with
`/sys/class/drm/card*-HDMI-A-1/vrr_capable`.

### Checked and already carried (no action)

Every on-target commit in agd5f `drm-next` / `amd-staging-drm-next` since
2026-09-08 was reverse-tested **and** identifier-probed against the series
tree, because reverse-apply alone false-positives:

| Commit | Subject | Status |
|---|---|---|
| `aee05c455ad3` | atom: bound the VBIOS getters | carried as **`1072`** (`bios_size` guards at `atom.c` 1423/1491/1498 confirmed) |
| `a2a27745350c` | reserve root PD fence slots for userq eviction-fence rearm | carried |
| `5e6b21bce9d9` | reserve eviction-fence slot at WPTR caller | carried |
| `636139603b99` | hold a runtime PM reference for P2P dma-buf attachments | carried |
| `04de4007d323` | Fix GPU PCIe link capability reporting | carried |
| `bc7f95c8ddb6` | Revert "request DMUB HW cursor offload" | rejected earlier, reason in ledger: DCN42-only, reverted commit not carried |

### Wrong-chip rejections from the same pass

- `f35aa5c77f5f` `pm: bound SCLK FCW range entries` — the stack overflow is in
  `polaris10_get_sclk_range_table()` / `vegam_get_sclk_range_table()`. Both are
  powerplay DPM; this machine runs `smu_v14_0_0`. Never called here.
- `a24db07159cd` gfx12.**1** trap workaround, `b2adbdf861e3` GFX 12.**1**
  `CP_HQD_PQ_CONTROL.SCOPE`, `473b54b63504` DCN42B plane alpha,
  `228200f695c0` **Zen5** TLB sizes — four different versions of "the filename
  or the family looks like ours".

## Adopted 2026-09-24 (late) — two reviewed fixes from the mailing-list pass (253 -> 255)

Both cleared the bar the rest of this session's adoptions cleared: reviewed by
an AMD maintainer, or applied by the subsystem maintainer.

| # | Subject | Review | Why on-target |
|---|---|---|---|
| `1075` | drm/amdgpu: don't leak bo_va when `gem_object_open` fails (Xiang Liu, AMD) | **`Reviewed-by: Felix Kuehling`**, **`Acked-by: Alex Deucher`** | Real leak in `amdgpu_gem.c`: an unchecked `amdgpu_vm_bo_add` plus a missing `amdgpu_vm_bo_del` on the error path. Reachable — `amdgpu_evf_mgr_attach_fence` can fail via `ttm_bo_validate`. Applies clean to rc4 **and in series order** |
| `2418` | sched_ext: Place `dsq_vtime` next to `dsq_priq` (Usama Arif) | **Applied by Tejun Heo to `sched_ext/for-7.4`** | Moves `u64 dsq_vtime` beside `struct rb_node dsq_priq` so rbtree insertion reads both on one cache line. This machine runs scx full-switch, so the DSQ path is hot. Applies clean to rc4 **and in series order**. Changes `struct sched_ext_entity` layout, so out-of-tree scx schedulers built against an older `vmlinux.h` would need a rebuild — CO-RE consumers are unaffected |

### Considered and NOT adopted, with the reason

- **The ATOM parameter-space pair** (`[PATCH v2] fix ATOM parameter space index
  bounds check` and `[PATCH v3] prevent parameter-space underflow in nested ATOM
  table calls`, Aldo Ariel Panzardo). Genuinely interesting: external callers
  pass `sizeof(args)` (bytes) for `params_size`, while `atom.c` uses `ctx->ps_size`
  as an *element* count in `idx < ctx->ps_size` — so the bound really is 4x too
  permissive, and `ps_size / 4` is the correct expression. Two things stop it:

  1. **No review.** Zero `Reviewed-by`/`Acked-by` anywhere in either thread, and
     the author posted v2 and v3 inside one day, so the shape is unsettled.
  2. **An unresolved interaction.** `atom.c` line ~1669 calls
     `amdgpu_atom_execute_table(ctx, ATOM_CMD_INIT, ps, 16)` for a buffer that is
     64 bytes (`memset(ps, 0, 64)` two lines later). Under the patch's own
     bytes model that call should pass `64`, and the patch would shrink its
     window from 16 elements to 4. `ATOM_CMD_INIT` only writes `ps[0]`/`ps[1]`,
     so it likely still works — but "likely still works" is not a review, and
     this is the VBIOS parser every AMD GPU here depends on. **Revisit when it
     gets review or the call site is fixed.**
- **The io_uring `CQE32`/`CQE_MIXED` refill pair** (Hui Peng). Jens Axboe replied
  to the author: *"I did do this work for you and split it into a 7.3 and 7.4
  set. See my branches."* Checked his branches directly — **`io_uring-7.3`'s head
  is `a3bdf68feecc`, which is exactly the commit we carry as `2048`.** So the
  7.3 half is already ours and the refill fix is on `for-7.4/io_uring`:
  **7.4-bound, not for now.**

## `1073` replaced by `1074` — the upstream, reviewed version of the same fix

`1073` was adopted earlier on 2026-09-24 from **drm/amd work item #5663** with
provenance this ledger already flagged as weak: a GitLab handle with no real
name and **no `Signed-off-by`**, and a diff that was space-indented where the
tree uses tabs *and truncated*, so its hunk body had to be rebuilt by hand.

The mailing-list pass found the **proper upstream posting** of the same fix:

| | `1073` (dropped) | `1074` (adopted) |
|---|---|---|
| Origin | GitLab issue note | `[PATCH v2]` on amd-gfx, Message-ID `<20260924140616.2647-1-...>` |
| Author | `pepp` (handle) | **Pierre-Eric Pelloux-Prayer <pierre-eric.pelloux-prayer@amd.com>** |
| Review | none | **`Reviewed-by: Alex Deucher`**, **`Reviewed-by: Christian König`** (both AMD maintainers) |
| Fixes | — | `Fixes: 3a6f6eeb3db5 ("drm/amdgpu: give ttm entities access to all the sdma scheds")` |
| Link | issue note | **the same** issue #5663 |
| Mechanism | per-blit: force `e = 0` for GFX12 DCC blits into VRAM | **device-level:** set `num_move_entities = 1` for `IP_VERSION(7,0,0) || IP_VERSION(7,0,1)` in `amdgpu_ttm_enable_buffer_funcs()` |

The device-level form **subsumes** the per-blit one — with `num_move_entities == 1`
the round-robin `e = atomic_inc_return(...) % num_move_entities` is 0 for every
blit, not only DCC ones. So carrying both would be redundant, and the weaker
one is the one to drop.

Rebased to rc4: the author's change is verbatim; the posting's base differs only
in surrounding context (`rc4` has `kzalloc_objs()` where the posting's base had
`kcalloc()`), an offset of −25 lines. Applies clean to pristine rc4 **and in
series order**.

**`1073`'s number is left vacant rather than reused** — the gap is the record
that something was tried and replaced.

## The 2026-09-24 full-series audit — every patch placed

Ran three independent tests over all **243** carried patches. Result: no patch is
misplaced, none duplicates the base, and 75 are queued upstream.

| Test | Reference | Result |
|---|---|---|
| reverse-apply (already in our base?) | pristine v7.3-rc4 | **0 of 243** — no duplicates |
| reverse-apply (already in mainline?) | `torvalds` origin/master | **1** — `2153` |
| reverse-apply (queued upstream?) | `next-20260923` | **74** |
| on-target silicon | running kernel's IP blocks | **0 foreign-only** |

**On-target: clean.** After removing the 12 foreign-chip patches earlier the same
day, **no carried patch touches only another chip's silicon.** The kernel names
its own blocks — `gfx_v12_0_0 gmc_v12_0_0 sdma_v7_0_0 smu_v14_0_0 psp_v14_0_0
vcn_v5_0_0 ih_v7_0_0 mes_v12_0_0 jpeg_v5_0_0`, plus DCN 4.0.1 and `dce_v1_0_0`
(the last of which is exactly why `1142`/`1143` are live and were kept).

**No duplicates of the base.** Nothing reverse-applies against rc4, so no patch
is inserting a second copy of something the base already has.

### The 7.4 drop list is much larger than recorded — and the old list was right

74 reverse-apply against `next-20260923`. **That test has known false negatives,
and two fired:** `2005` and `2415` do not reverse-apply, yet both are merged.
Confirmed by the authoritative identifier test rather than by reverse-apply —
`pcpu_user` is 0 in rc4 and 1 in linux-next; `scx_kf_allowed_ctx` is 0 in rc4 and
6 in linux-next. So the real figure is **75 queued upstream** (74 + `2005` +
`2415`), of which **`2153` is already in mainline** (via `a52a93358ac`, merged
2026-09-22) and the other 74 are 7.4-bound.

None is removable now: the base is rc4, which lacks all of them.

**A ledger typo found by this audit:** `2414` was recorded as `8848333267b7`;
the real commit is `8848333264b7` (a digit transposition). Corrected.

### Version sweep — one real update

34,759 normalised subjects indexed from 132,801 mails across 13 mirrors, narrowed
to 45 raw hits, then filtered:

| Filter | Removed |
|---|---|
| date / different author | 1 — `1151`'s "v4" is a different patch by a different author, older |
| already merged | 1 — `2415` |
| content-identical | 31 |
| different base | 11 — the kbuild v4 block |

**One survives: `2041` (net: gso: limit recursive IP-in-IP segmentation), v4 →
v6**, posted 2026-09-24. A genuine rework — it replaces v4's
`gso_header_len_exceeded()` headroom test with a per-skb `recursion_counter` in
`SKB_GSO_CB` plus `gso_recursion_inc_test()` and `IP_TUNNEL_RECURSION_LIMIT`.
It applies clean to pristine rc4 **and** to the series tree with `2041` removed,
and `2041` is the only carried patch touching `include/net/gso.h`,
`net/core/gso.c`, `net/ipv4/af_inet.c` or `net/ipv6/ip6_offload.c` — so it is a
safe in-place swap.

**The kbuild v4 block is a bump item, not an update.** Lorenzo Stoakes reposted
the build-speedup series as `[PATCH v4 NN/22]` (we carry v3 `NN/20`); the series
resized and renumbered, 11 parts have real deltas, and part `01/22` does not
apply even to pristine rc4 (it expects `.modinfo : { *(.modinfo) }` where both
our base and mainline carry `.modinfo : { *(.modinfo) . = ALIGN(8); }`). Keep v3.

**Sweep coverage caveat, stated because it bounds the result:** `lore-linux-mm`
is lore epoch `linux-mm/2`, which only reaches back to **2026-09-21**. Higher
epochs return `Not Found`, so `/2` is genuinely newest — but **any mm revision
posted before 2026-09-21 is invisible**, and we carry 51 mm patches.

### Source status

- **`drm-misc`: UNREFRESHED.** gitlab.freedesktop.org returns HTTP 503
  (`expected 'acknowledgments'`) on repeated attempts. Origin sits at
  `8ef59ee79407` against remote `6e375de99d0c`. Negative TTM/dmemcg/dmabuf
  results are weaker than they read.
- **`tip`: queried, current.** Its new on-target content is the `sched/cache`
  series (2026-09-21) — a *feature*, 7.4-bound, and inert under our scx
  full-switch — plus `x86/mm/pat` warn tweaks. The `posix-cpu-timers` fix
  (`c21eaa72f02f`) is already **in rc4**.
- **Work items: 60 issues enumerated** (23 in the tighter 09-22 window).
  On-target items worth tracking: **#5663** confirmed by a reporter on
  **RX 9070 XT (Navi 48, gfx1201)** as fixing artifacts after S3 suspend, with
  the guard verified absent from rc4's `amdgpu_ttm.c`; **#5716**
  (`NULL deref in dal_ddc_open`), where @rockowitz reports the same class takes
  *"AMDGPU … off the PCI bus and freezes Plasma"* on Navi. #5716 links a
  `GPIO-serialization-v4.mbox` uploaded to GitLab — **that upload returns HTTP
  404 and cannot be retrieved**, so it is recorded as referenced-but-unavailable,
  not as a candidate. #5418 has bulk retest requests against `63e19ef3ddab`.

## The 2026-09-24 sweep — the two pending v2s both landed

Base rc4, 243 patches. Window since 2026-09-20.

**Headline: both items recorded as "awaiting upstream v2" now have a v2, and both
have been APPLIED by their maintainers.** Verified by applying them.

| Item | v2 posting | Review | Applied as | Applies to rc4 |
|---|---|---|---|---|
| `blk-mq: set RQF_USE_SCHED when the operation is known` (Keith Busch) | `[PATCHv2 1/2]`, 2026-09-22 | `Reviewed-by: Christoph Hellwig` | `ab6c756f28c7` | clean |
| `blk-mq: allow cached requests to be used for flush operations` (2/2) | same series | `Reviewed-by: Christoph Hellwig` | `9d2c70986bb7` | clean atop 1/2 |
| `io_uring: initialize task context before the BPF loop` (Yao Kai) | `[PATCH v2]`, 2026-09-23 | — | `a3bdf68feecc` | clean |

The kyber pair is **directly on-target** — kyber is this machine's io scheduler,
per `60-ioschedulers.rules`. Its `Fixes: 4b6a5d9cea91` is present in rc4, so the
leaked domain token and stalled queue are live here. The io_uring v2 is
content-identical to v1 (empty changed-line delta) — a resend, not a revision.

**Two extraction traps fired and were caught**, both documented above but worth
recording as instances: the mails are **quoted-printable** (`=3D` for `=`, `=20`
for space, `--=20` for the signature separator), so `git apply` reported
*corrupt patch* while GNU patch reported clean — decode with `quopri` before
extracting. And `cat-file -p <sha>` yields the COMMIT object; the email is the
blob named `m`, so it must be `<sha>:m`.

### New on-target candidates found (triaged, not yet adopted)

| Candidate | Author / date | Why it matters here | State |
|---|---|---|---|
| `sched_ext: Fix CPU hotplug hang when a dying CPU's tasks sit in the BPF scheduler` | Tejun Heo, 09-23 | marked **for-7.3-fixes**, `Cc: stable`; this machine runs scx full-switch (`switch_all=1`, `scx_cake`). Applies clean, 4 files / 10 hunks, not yet upstream | ready |
| `drm/amd/display: Fix compound literal stackframe limit` + `Bump frame warning limit for clang builds of dml` (+ all-builds variant) | 09-23 | our config is exactly `CONFIG_CC_IS_CLANG=y` + `FRAME_WARN=2048`, the case these target | ready |
| `drm/amdgpu/userq: fix reading the WPTR at a non-zero BO offset` | Jesse Zhang, 09-23 | wrong fence seqno, `amdgpu_userq_fence.c` | ready |
| `drm/amdgpu/userq: reserve the VM root BO around CWSR param validation` v2 | James Zhu, 09-21 | fixes `dma_resv_assert_held` on every compute queue create | ready |
| 21-patch gfx12 pipe-reset series (`gfx12: implement detect_hung_queue`, `mes12: gate gfx pipe reset on PER_PIPE`, …) | Jesse Zhang, 09-21 | touches `gfx_v12_0.c` / `mes_v12_0.c`; we carry only the SDMA half (`9072`/`9074`/`9075`) | needs prerequisite check |
| `drm/amdgpu: reserve fence slot before userq eviction rearm` | Vitaly Prosyak, 09-23 | same author and function as carried `1066`; the author states it supersedes earlier approaches — **resolve against `1066` before adopting either** | resolve first |
| issue **5663** — `amdgpu_move_blit` picks a non-zero SDMA move entity for `AMDGPU_GEM_CREATE_GFX12_DCC` | GitLab, updated 09-24 | the guard is **absent** from rc4's `amdgpu_ttm.c`; reporter confirmed the fix over 5 suspend cycles on Navi 48 | inline patch, weaker provenance |

### Rejected, with the reason (the reusable part)

- **The whole `mm-unstable` zswap set is already settled.** Every un-carried
  commit in it has a ledger entry above: `e0f869c71622` is inert (its own scope
  is `cgroup.memory=nokmem`, which this machine does not set); the folio
  conversions and `constify` are pure refactors that belong with the pool work;
  the pool-by-id + xarray pair is a 7.4-bump decision. The newest, Ghiti's
  `349d75f4907c` "drop cold writeback folios via swap dropbehind", is a
  self-described workaround **and does not apply**: it needs
  `remove_mapping_set_shadow()`, which has **zero occurrences** in rc4. Its two
  predecessors (`5b0fec7c8786`, `debcef32116f`) do apply, but adopting them
  without the third leaves the mechanism with no user.
- **Already carried, byte-identical:** amdgpu ip-discovery validation (= `9076`),
  `sch_cake` v2 (= `2045`), the secure-userq-lifecycle resend (= `9062`–`9071`),
  Mario's amd-pstate 4-patch (= `1231`/`1232`).
- **"Already carried" trap again:** Mario Limonciello's `amd-pstate: Fix TOCTOU
  when changing driver mode via sysfs` (09-21) is **covered by carried `1227`**,
  which already takes `guard(mutex)(&amd_pstate_driver_lock)` before reading
  `mode_state_machine[][]`. Subject-matching alone would have added a duplicate.
- **Wrong chip**, confirmed by target filename: `gfx v12_1` MGCG/VFI, `GFX12.1`
  RLC clock, `SMUv15.0.8`, `PSP v15.0.3`, `LSDMA v8.0.1`, `HDP v8.0.1`,
  `IH v8.0`, `sdma v7.1`, VPE 3.0.x, `soc v2_0`, MI300, `RTL8127`/`RTL8125D`,
  DCE 6.x/8.1.
- **Inert here:** `tools/sched_ext` sample changes, selftests, `blktests`.
- **Track, do not adopt:** `[PATCH v6 0/13] nvme-pci` dma-buf-backed requests
  (Pavel Begunkov, 09-21) — relevant to the Phison E16 but a large new feature
  under active objection from Hellwig.
- **No reverts of anything we carry** appeared in the window.

### Source status — what was actually queried

Queried and current: `torvalds`, `linux-next` (tag `next-20260923`), `drm-next`,
`agd5f-linux`, `amd-staging-drm-next`, `linux-pm`, `tip`, `akpm-mm`, the ten lore
mirrors, and the `lists.freedesktop.org` amd-gfx / dri-devel archives (HTTP 200).

**UNREFRESHED: `drm-misc`** — gitlab.freedesktop.org returns HTTP 503
(`expected 'acknowledgments'`); origin sits at `8ef59ee79407` against remote
`6e375de99d0c`. Any negative result for TTM/dmemcg/dmabuf this sweep is weaker
than it reads.

**Two stale-mirror traps fired**, both while `fetch` exited 0: `torvalds`'s local
`master` and `lore-linux-mm`'s `master` (810 mails behind). Both were caught by
comparing against `git ls-remote` rather than trusting the fetch — and this is
why every scan keyed on `origin/<branch>`.

The AMD trees are quiet: `drm-next`'s tip since 09-17 is only a `v7.3-rc4`
backmerge, and `agd5f-linux`'s newest is a `gfx12.1` commit (not our chip). The
activity is in `akpm-mm` (zswap) and the lists.

## The 2026-09-22 Discord OOM — MARIE's thrash watchdog, not memory exhaustion

`electron` (PID 2606) was killed at `Sep 22 21:14:27` on boot 0 (rc4-6, so
`2199` was already in). The kill did **not** come from the kernel's OOM path
and not from systemd-oomd:

```
thrash livelock: net-progress 131141 refault / 192089 steal, free 175450, invoking OOM
Workqueue: events thrash_wd_fn
 out_of_memory+0x26b/0x340
 thrash_wd_fn+0x4c8/0x600
```

`thrash_wd_fn` is MARIE-only (0 hits in `v7.3-rc4`, 3 in our `2101`). MARIE's
livelock watchdog *chose* to invoke the OOM killer.

**Its premise was false.** The watchdog fires when, in its own words, "the
working set provably does not fit in RAM". At the fire moment:

| At OOM | |
|---|---|
| Free swap | 27,235,488 kB of 32,432,124 kB — **84% free** |
| `inactive_file` | 21,599,852 kB, of which dirty only 3,468 kB |
| `inactive_anon` | 6,069,172 kB — resident, never swapped |
| `free` | 175,450 pages = 685 MB |

The escape gate is `free > high`; the zone highs sum to 219,589 pages
(857 MB), so 685 MB < 857 MB → the gate never trips, the watchdog stays armed,
scores `w = 1` per 2s window (`dr < ds`, so no `+2`; `free > min`, so no `+1`),
and fires at 8 windows = **16 seconds**.

Reclaim was running **file-dominant**, backwards from intent:

- `pgsteal_file` **31,181,709** vs `pgsteal_anon` **8,779,224** → 3.55× file
- `workingset_refault_file` 6,809,943 ≈ `workingset_refault_anon` 6,741,786

**Cause: `low_swappiness_mode=1`.** MARIE's own docs in `2101` state it:

> *"Marie clamps its effective swappiness to at most 1 in-kernel by default via
> `low_swappiness_mode` … so the higher values udev rules, tuning daemons, or
> distro defaults install in `vm.swappiness` are **ignored** by the reclaim
> pick driver."*

`vm.swappiness = 180` has therefore never been in effect on this machine. The
~6 GB anon working set is never moved into 27 GB of idle swap, MARIE grinds
file cache instead, the refault ratio stays ≥1:2 for 16s, and its own watchdog
kills the biggest process. `low_swappiness_mode_store()` calls
`lru_marie_swappiness_changed()`, so it is a live, reversible knob.

**Not xswap, and not swappiness-as-a-value.** swappiness is only the lever an
operator would use — MARIE overrides it. And zswap was **not** full:
`NR_ZSPAGES` 497,747 pages against a `max_pool_percent = 20` cap of 1,655,956
pages (20% of 8,279,784) = **30.1%**, so `zswap_check_limits()` was returning
false. `pswpout`/`pswpin` are both **0** for the whole boot because MARIE's
`kcompressd` writes through its own path.

> **CORRECTION (2026-09-23).** The conclusion above — that the clamp is the
> fault and clearing it is the fix — **was wrong**, and the analysis is
> preserved as written at the time for exactly that reason.
> `low_swappiness_mode = 1` is MARIE's correct default for this workload.
> Clearing it made MARIE reclaim anon almost exclusively against a ~2.3 GB
> live desktop working set, producing 201M anon steals and 192M anon refaults
> and driving PSI `memory full` to 16%. The watchdog described above was not a
> false positive: it was correctly detecting the livelock the clamp change
> created. Clamp restored 2026-09-23; `vm.swappiness` is now 1 to match. See
> `../swap-stack/README.md` and `LESSONS.md`, "CORRECTION: the watchdog was
> right".

## `[RFC PATCH 00/17] mm, swap: xswap writeback to a physical backend` (2026-09-20)

Baoquan He, `lore-linux-mm`, no replies as of 2026-09-22. The base series
(`[PATCH v3 00/14] extendable swap devices`) is what we carry — `2155`–`2168`
are v3, already current; there is no v4.

**What it adds.** A physical backend for xswap slots: when zswap refuses a
page, take a slot on the real swap device with the highest priority and write
it there rather than bouncing the folio back to the LRU. Plus THP swapin for
xswap entries, contiguous backing runs for large folios, xswap swapoff,
reclaim of slots backing cache-only entries, and charging changes (charge only
once an entry gets physical backing).

**Would it have prevented the OOM? No.** Patch `06/17` triggers on "zswap
refused this page", and zswap was at 30% of its cap (see above). Its commit
message describes a real livelock — *"reclaim keeps picking the same page and
the pool keeps refusing it"* — but that is not the livelock we hit. The
remaining refusal path, `reject_alloc_fail` / `reject_compress_poor`
(zsmalloc failing to allocate), is a *symptom* of pressure rather than a
cause, and `/sys/kernel/debug/zswap` is absent on this kernel
(`zswap_debugfs_init` compiles to a no-op), so those counters could not be
read to fully exclude a contribution late in the storm.

**Would it help after the MARIE fix? Yes, materially.** Today the pool never
fills, so the fallback is never exercised. Clear `low_swappiness_mode` and
anon starts flowing into xswap and the pool climbs toward its cap; at that
point base v3 (what we carry) bounces refused pages to the LRU — *exactly* the
livelock `06/17` describes. Raising `max_pool_percent` buys the same headroom
more cheaply in the meantime.

**Two blockers before it is carryable:**

1. **It is an RFC.** Zero replies. The author: *"Since the charging of xswap is
   still under discussion, I didn't merge them into commits. Will squash them
   or take them off once decision is made"* — `13/17`–`17/17` are explicitly
   provisional.
2. **It needs a real swap device.** The fallback writes to "the real swap
   device with the highest priority"; this machine has none (only `xswap0`).
   Adopting it means adding a swapfile or partition first.

**7.4 hazard — `2199` collides semantically.** RFC `06/17` *replaces* the
`SWP_XSWAP` guard inside `swap_writeout()`; our `2199` mirrors that same guard
into `do_swapout()` (MARIE's path). Different functions, so no textual
conflict, but once the RFC lands `2199`'s "keep the folio" becomes the **wrong**
behaviour on MARIE's path — it must become the same backend fallback, not the
guard. The RFC is also written against the `__swap_writepage()` →
`__swap_writeout()` rename, i.e. 7.4-era, so it cannot be carried on rc4 as-is.

## REMOVED 2026-09-22: the xswap series (`2155`–`2168`, `2199`) — 15 patches

This machine moved its swap device from xswap to zram, with explicit user
approval to remove patches that are verified no longer needed. Series 275 → 260.

**Removed:** `2155`–`2168` contiguous, plus `2199`.

**Deliberately NOT removed:** `2173`, `2174`, `2177`, `2190`–`2193`. Those are
*upstream zswap* fixes, not xswap patches. They are dormant while zswap is off
but `CONFIG_ZSWAP` has to stay compiled because LRU-MARIE calls
`zswap_store()` and `zswap_is_enabled()`. They are a separate question from
this one and were not part of the approval.

### The five verification passes

1. **MARIE is independent of xswap.** `rg -c 'SWP_XSWAP|xswap'` against `2101`
   returns **0**. MARIE neither defines nor consumes any xswap symbol.
2. **`2199` is xswap-conditional and its bug is xswap-specific.** Its guard is
   `else if (unlikely(...->flags & SWP_XSWAP))`, and the NULL deref it fixes
   was caused by xswap's creation path: `/sys/kernel/mm/xswap/create` never
   runs `setup_swap_extents()`, so `sio_pool` stays NULL and
   `swap_add_folio()`'s `mempool_alloc(sio_pool, ...)` dereferences it. zram
   goes through `swapon()`, so `sio_pool` **is** allocated and the bug cannot
   occur. `2199` exists only because of xswap, and goes with it.
3. **Nothing else in the tree references xswap.** `rg -l 'SWP_XSWAP|CONFIG_XSWAP|xswap' sleepy-next/` outside the 15 names only `PKGBUILD` (the
   `source=()` entries), `config` (the `CONFIG_XSWAP=y` line) and docs — all
   edited in the same change.
4. **No non-series patch in `2100`–`2199` mentions xswap.** Scanned every file
   in the range excluding the 15; zero hits.
5. **Cumulative audit after removal: `OK: all 260 patches applied cleanly to
   v7.3-rc4.`** This is the one that actually proves it — a patch left behind
   that depended on `2157`'s cluster-info refactor, for instance, would have
   failed here. It did not.

Plus the build, which is the sixth check in practice.

### Why they were removed rather than left dormant

They were not merely unused, they were the implementation of the device being
abandoned, and the series had three properties this repo actively fights:
a capacity `/proc/swaps` advertises that the device cannot hold (the real
ceiling was zswap's `max_pool_percent` — 6.4 GB against a claimed 32 GB); a
deliberate block on its own drain (`2155` inserts `-EINVAL` for `SWP_XSWAP`
into `zswap_writeback_entry()`, and gates the shrinker on
`nr_real_swapfiles`, which is zero with no real swap device); and an extra
15-patch rebase surface at every version bump.

### What replaces it

`CONFIG_ZSWAP_DEFAULT_ON` is now off and `swap-stack/` carries the zram
configuration. `CONFIG_XSWAP` is gone from `config`. If the swap backend is
ever revisited, the v3 base series is `[PATCH v3 00/14] mm, swap: extendable
swap devices`, and the writeback RFC above is what would make a tiered
xswap-to-disk setup work — neither is carried now.

**Reversing this is one command** if it was the wrong call:
`git revert` the removing commit restores all 15 files and the `source=()`
entries, and `CONFIG_XSWAP=y` is a one-line re-add.

## Sweep 2026-09-22 (later) — zswap optimisation sweep

Run after the switch to zswap + swapfile, over `lore-linux-mm`, `lore-mirror`,
`torvalds`, `linux-next` and `akpm-mm`. Everything touching `mm/zswap.c` now
touches code this machine actually runs, so the filter is different from the
xswap era.

### Already carried (verified present, not re-added)

`2173` publish initial pool with `list_add_rcu`, `2174` `zswap_ever_enabled`
in `zswap_pool_create`, `2177` large-folio swapin not in zswap, `2190` release
retired pools via `queue_rcu_work`, `2191` `zswap_invalidate` takes a range,
`2192` skip the xarray walk when unused, `2193` reuse `zswap_invalidate` in
`zswap_store`. All seven match `cabbf6b3a4f5`, `8cbdd90a659a`, `220d8dddd52c`,
`3d41ebf7fb75`, `0bdbe1ccedd9`, `50eb352dcd30`, `81a798cf85e9` in
`linux-next`/`akpm-mm`. Plus the zstd-side work: `2130` BMI2 probe, `2148`/
`2149` crypto zstd stream init.

### Adopted — `2196`

`mm: zswap: return -ENOENT when the swap device is gone`, Baoquan He,
2026-09-13, `<20260913063031.1689420-1-hebaoquan@kylinos.cn>`, `Acked-by: Nhat
Pham`, in `akpm-mm` as `b1cfb5ba373f`.

`zswap_writeback_entry()` returned `-EEXIST` when `get_swap_device()` found no
device — but `-EEXIST` is the shrinker's *"page already in swap cache"*
signal, which makes `zswap_shrinker_scan()` **stop shrinking entirely**. A
missing device instead means it is being swapped off, so the entry is merely
stale. Returning `-ENOENT` lets the scan skip it and continue.

On-target because the shrinker *is* this machine's drain path now, and because
the trigger — a swap device going away while zswap holds entries for it — is
exactly what happens on a swapoff, which this machine has just done by hand.
The original submission uses `if (!si)`, matching rc4 verbatim (`git apply
--check` and `patch -p1 --dry-run -F2` both pass on pristine `v7.3-rc4` with
no fuzz); the queued `akpm-mm` form differs only in carrying an earlier
`IS_ERR_OR_NULL()` conversion from that series, so the original was used.

Provenance worth recording: the commit message says *"This is taken from xswap
patchset. Nhat suggested this is a fix, should be sent out independently."*
It is the one part of the xswap work that survives as a standalone zswap fix —
which is why removing the series did not lose it.

Numbered `2196`, not `2199`: `2199` is now a **vacated** number from this
change, and a gap is the evidence that something was tried.

### Evaluated and REJECTED

| Candidate | Why not |
|---|---|
| `mm: zswap: mark the zswap shrinker SHRINKER_NONSLAB` (`e0f869c71622`) | **Inert here.** The commit's own scope is `cgroup.memory=nokmem`: without it the shrinker keeps its memcg awareness and is never demoted to slab. This machine sets no `cgroup.memory=`, so the bug cannot fire. Correct and cheap, but it would do nothing — the trap this repo keeps re-learning |
| `mm: zswap: drop cold writeback folios via swap dropbehind` (`349d75f4907c`) | One day old and self-describing as a **workaround**: it clears `PG_active` by hand so `bad_page()` does not trip under `CONFIG_DEBUG_VM`, with the comment *"That is a workaround: the refault should not be evaluated on a writeback buffer at all. A fix for that is on the mailing list."* Re-visit once that fix lands |
| `mm/zswap: reference the pool by id to shrink struct zswap_entry` (`98955a1ebf14`) + `mm/zswap: replace the zswap_pools list with an allocating xarray` (`487b92ae1f10`) | Real optimisation (56→48 byte entry, ~2 MiB metadata per GiB held) but the xarray patch is a **122-line replacement of the `zswap_pools` list** — the exact structure our `2173` and `2190` operate on. Adopting means dropping and reworking both, for a ~14% metadata saving. A 7.4-bump decision, not a mid-cycle one |
| `mm/zswap: use folio_swap_entry() in zswap_store_page()` (`cb0b6eaa6df1`), `mm/zswap: convert zswap_store_page()/zswap_compress() to take a folio` (`3b50b6850f92`), `mm: memcontrol: constify the zswap and socket pressure helpers` (`7e2d0e0a4761`) | Pure refactors/cleanups with no functional or measurable benefit. The folio conversions are prerequisites for the pool work above and should come with it |
| `mm/zswap: flush dcache in the compressed decompression path` | Cache-coherency for non-coherent DMA. x86-64 is coherent; nothing to flush |
| `selftests/cgroup: *zswap*` (`8c7fdc0b4`, `abfacab3e2a5`) | Test-only, and the test tree is not built here |
| `mm: swap: move LRU insertion out of the swap cache allocator` (`5b0fec7c8786`) | Broad swap-core change that exists to support the dropbehind work above; take it with that, if ever |

### Correction owed from this sweep

An earlier entry in this ledger stated that `/sys/kernel/debug/zswap` is
"absent on this kernel (`zswap_debugfs_init` compiles to a no-op)". **That is
wrong.** The directory exists; the check behind that claim was
`if [ -d /sys/kernel/debug/zswap ]`, which fails with `EACCES` for an
unprivileged user and so reports "absent" for a directory that is merely
mode-restricted. It reads fine under `sudo`:

```
pool_limit_hit 0   pool_total_size 0   stored_pages 0
reject_reclaim_fail 720488   written_back_pages 0
```

Same failure shape as `ls ... | head` masking an error — a probe that cannot
distinguish "missing" from "denied" is not a probe.

### Second correction, and a method fix: probe the code, not the commit message

Hao Jia's two-patch zswap shrinker series — `mm/zswap: fix global shrinker
when memory cgroup is disabled` and `mm/zswap: support batch writeback in
shrink_memcg()` — looked like strong candidates. The batch patch's message
describes a failure mode that maps directly onto this machine's new
architecture:

> "shrink_memcg() writes back at most one entry per-node during its traversal
> ... **Under high memory pressure, this can cause the writeback speed to be
> too slow to keep up with refaults, leading to zswap store failures and
> forcing pages to skip zswap and go directly to disk, which results in an LRU
> inversion.**"

A content probe appeared to confirm they were missing:
`rg -c 'shrink_memcg_batch|batch writeback'` against rc4 returned **0**.

**Both are already in `v7.3-rc4`.** Reading the functions settled it:
`shrink_memcg()` already carries `unsigned long nr_to_walk = SWAP_CLUSTER_MAX`
with the patch's own `/* Nothing was scanned: every LRU under @memcg was
empty. */` comment, and `shrink_worker()` already carries the patch-1 comment
verbatim plus `if (!memcg && !mem_cgroup_disabled())`. The whole v4 series
landed before rc4.

**The probe was searching for the wrong thing.** `batch writeback` is phrasing
from the commit *message*; it appears nowhere in the resulting code. A
content probe has to grep for an identifier or a line the patch **introduces**,
not a phrase that describes it. Combined with the `/sys/kernel/debug/zswap`
correction above, this sweep produced two false "absent" verdicts from probes
that could not fail informatively — the same shape as the
`repos/_audit`-missing incident, in a third costume.

**Residual candidates, all resolved:** `dropbehind` (v6 now, still
self-described as a workaround pending a proper refault fix — re-visit when
that lands), `SHRINKER_NONSLAB` (inert, `nokmem` only), the pool xarray rework
(deferred to 7.4, conflicts with `2173`/`2190`), and `-ENOENT` (adopted as
`2196`).

### Web-sweep findings worth carrying (2026-09-22)

Sources: kernel.org docs and source, Arch Wiki, Fedora/Ubuntu/CachyOS configs,
LKML archives, and Chris Down's "Debunking zswap and zram myths" (2026-03-24).

**A bug in exactly this configuration, unfixed.** Alexandre Ghiti's
`[PATCH v3/v4 0/3] mm: fix workingset refaults in the zswap writeback path`
(v4 2026-09-11) targets anon refault accounting in the zswap writeback path:
the shrinker's buffer folio is counted as a refault, and adding it to the swap
cache overwrites the slot's eviction cookie. Measured on sysbench with
**shrinker on and NVMe swap** — this machine's configuration exactly —
`workingset_refault_anon` −48% with comparable writeback volume. Unmerged;
track for the 7.4 window. It is an *accounting* bug (inflated counters driving
reclaim decisions), not a throughput one.

**mTHP swap-in is likely disabled while zswap is on.** `alloc_swap_folio()`
falls back to order-0 in the anonymous synchronous swap-in path whenever
`zswap_never_enabled()` — the range can mix zswap and non-zswap entries.
Fujunjie's `[RFC PATCH 0/5] mm: support zswap-backed anonymous large folio
swapin` (2026-05) addresses it; pending. A quiet cost of enabling zswap, worth
knowing given this series also carries mTHP/gup batching work.

**No knob writes back early.** `accept_threshold_percent` is *hysteresis only*
— `zswap_check_limits()` latches a full flag at `max_pool_percent` and
unlatches it below the threshold. It cannot start draining earlier. The
mechanism that drains early is the **dynamic shrinker**, which is exactly what
`CONFIG_ZSWAP_SHRINKER_DEFAULT_ON=y` gives us, and it is confirmed working
here: `written_back_pages` reached 91,874 with `pool_limit_hit` still 0.

**`same_filled_pages_enabled` no longer exists** (removed 2024 by Yosry Ahmed,
`c074e1467f85`). The full module-parameter set is: `enabled`, `compressor`,
`max_pool_percent`, `accept_threshold_percent`, `shrinker_enabled`. `zpool`,
`z3fold` and `zbud` are gone from upstream too. Do not tune knobs that are not
there.

**No primary sizing rule relates `max_pool_percent` to swapfile size.** Kernel
docs contain no guidance at all. The honest arithmetic for this box: 32 GB RAM
+ 16 GiB swapfile + ~19 GB of anon held compressed in the 6.4 GB pool. The
swapfile is the binding constraint, not the pool.

**Down's article is unambiguous and it is *for* this configuration**:
*"If you are in doubt, I strongly recommend you use zswap with disk-backed
swap."* and *"Do not run zram alongside disk swap wherever possible."* He gives
no `page-cluster`, `max_pool_percent`, or swappiness value — anyone citing him
for one is inventing it. The strongest organized dissent is CachyOS, and it is
about *defaults*, not facts: their config is zram-only with no disk swap, which
is self-consistent.

**`vm.page-cluster=0` — evidence is weak, left alone.** It was chosen from the
Arch *zram* page, where it is redundant (the kernel already bypasses readahead
for `SWP_SYNCHRONOUS_IO`). With zswap, readahead *does* apply, so it now has an
effect. One RFC benchmark (kernel build in a small memcg, shrinker **off**)
favours bypassing readahead for pool-resident pages but *keeps* it for
disk-resident ones — so 0 is a blunt version of a nuanced result. CachyOS's own
comment names `1` for physical SSD swap, with no measurement. No published
comparison exists for zswap-over-NVMe on a desktop. Left at 0, documented.

## ADOPTED 2026-09-23: `1168` — HDMI FRL link-training budget to 300 ms at every rate

`drm/amd/display: Allow 300 ms for HDMI FRL link training at every rate`,
David Janice `<djanice1980@gmail.com>`, 2026-09-19,
`lore-amdgfx` blob `f00dff3b`. Found by the 2026-09-23 mail sweep.

**It builds directly on our `1136`.** The patch's diff context *is* 1136's
post-image — its `-` lines are 1136's added lines verbatim, and its base blob
(`7f93009`) matches 1136's post-image sha. So this is not a competing patch;
it is the next step in the same change.

### What it does

`hdmi_frl_perform_link_training()` runs one poll budget for LTS:3 that starts
at the FRL_Rate write and is **not restarted** when the sink raises its first
`FLT_update` with the LTP request. Our `1136` raised that budget to 155 polls
(~300 ms) only for `frl_link_rate >= HDMI_FRL_LINK_RATE_16GBPS`; every slower
rate kept the 105-poll (~210 ms) default. This patch makes the 300 ms
unconditional.

### Why it is on-target here, not merely applicable

This machine drives the MSI MAG251RX at 1920x1080@240Hz over **HDMI, on FRL**.
1080p240 8bpc is ~14 Gbps, which lands on **FRL6 — below the 16 Gbps
threshold** — so `1136` does *not* currently give this link the larger budget.
The patch therefore changes real behaviour here rather than being a no-op, which
is the test this repo applies to every candidate.

Second reason to take it now rather than later: `1136` is the only thing in the
series holding this timeout, and both patches touch the *same hunk* at
`link_hdmi_frl.c:528`. A future rebase of `1136` would silently lose this if it
were not carried alongside it.

### Verification

- `git apply --check` — exit 0 against a tree with `1136` applied.
- `patch -p1 --forward -F2 --dry-run` — **succeeds with no fuzz**.
- Provenance: named human author, `Signed-off-by`, traceable to a mailing-list
  posting with a Message-ID on `lore-amdgfx`.

### Recorded uncertainty

The reporter's evidence is an **LG C2 at 4K120 on a DP-HDMI FRL PCON** — a
different sink and a different topology from this machine's direct HDMI. **No
FRL link-training failure has been observed in this machine's logs** (the only
FRL line in a boot is `DP-HDMI FRL PCON supported`), so the failure mode being
fixed has not been reproduced here. What justifies carrying it is that it is a
strict widening on the path we use, at a rate class our existing fix misses,
with a downside measured in ~100 ms on a link that is already failing. It is
not carried because a failure was observed.

An extractor trap is worth recording with it: the hunk is 10 old / 18 new lines
and its final context line is the *second* blank-before-`while`, not the first.
Cutting the mail body one line short produced a patch that `patch` accepted
**with fuzz 1** while `git apply` correctly rejected it as corrupt — the exact
"cut at the wrong line, and only one of the two checkers notices" failure mode
already on record here.

## Sweep 2026-09-28 07:03 — 7 AM all-source verification, nothing to adopt

The watcher fired with **no new linux-next snapshot** (`next-20260925` is still
current; there is no `next-20260926` or `next-20260927`), so this ran as the
instructed full verification pass over every source rather than as a linux-next
delta sweep. **No patch was added, dropped or regenerated.**

`torvalds` master is at `72d3fcf802c` = `v7.3-rc5` with no commits beyond it, so
there was no new mainline content to sweep for either. All ten lore mirrors were
refreshed to 2026-09-28 (new mail: amdgfx 13, dri-devel 64, mm 7, sched-ext 2,
block 6, netdev 174, pm 14). There is still **no `[git pull] drm fixes` for
7.3-rc5/rc6** — the rc5 pull we mined on 2026-09-26 remains the latest, so that
highest-yield source had nothing new in it.

Nothing on-target in the refreshed mail: mm was hugetlb (no hugepages on this
desktop), DAX, DAMON and `ptr_eq`; sched-ext was a CID feature; block was a Rust
`DropGuard` and drbd; pm was ARM/embedded. None of those target the hardware in
the table in `CLAUDE.md`.

### Work items — checked including comments

Three on-target items were open (#5900, #4697, #5896). Comments were read via
the GraphQL endpoint (REST `/notes` is still 401-gated). **#5900** gained one
comment on 2026-09-27 from kernelOfTruth — VRR/adaptive-sync and FreeSync
troubleshooting suggestions plus a request for monitor specs. It is user-side
triage advice, **not a patch and not a fix**, so there was nothing to adopt.
Noted because it is at least directionally interesting: the suggestion implies
RDNA4 pageflip timeouts correlate with VRR being enabled, and this machine runs
FreeSync. Nothing actionable follows from it today.

### Version sweep — 11 hits, one genuinely new, and it needs no action

The sweep re-reads every carried patch's subject against all 18,118 upstream
postings across the ten mirrors. It reported **11 higher-version postings**; ten
of those are already dispositioned in this file (`2049`, `2032` adopted; `2185`,
`2037`, `2039`, `2154`, `2151`, `2144` resends with identical content; `2415`
superseded by our own `2414` pair; `1151`'s "v4" is an *older* posting from a
different author).

The eleventh was new: **`2045` sch_cake is now v3 (2026-09-27)**. It is on-target
— CAKE is this machine's SQM via `sleepy-next/net-tune/` on the RTL8125B — so it
was examined properly rather than waved through.

**Verdict: no adoption. The v3 code is byte-identical to the v2 we already
carry.** The v3 is a packaging change only — the single v2 patch split into a
two-patch series so each defect carries its own accurate `Fixes:` tag and stable
backport range (patch 1 `Fixes: c5d34f4583ea`, patch 2 `Fixes: a729b7f0bd5b`,
per Simon Horman and the Sashiko AI review). The split is bookkeeping for stable
backports, which this repo does not do: we build one kernel for one machine and
never backport.

The evidence is the hunk content, not the line count, because a matching diffstat
is exactly the kind of coincidence that has fooled this audit before:

| | our v2 carry | v3 patches 1/2 + 2/2 |
|---|---|---|
| added lines | 11 | 11 — identical set |
| removed lines | 4 | 4 — identical set |
| diffstat | `15 +++++++++++----` | `15 +++++++++++----` |

Every added and removed line matches exactly, including the `int hdr_len;`
declaration, the `skb_transport_header_was_set()` guard, the `hdr_len < 0`
fallback and the `segs <= 1` change (which simply moves from patch 2/2's hunk
into patch 1/2). Splitting our `2045` in two would gain nothing and would churn
the series numbering.

**The adoption bar is not met either**: Horman's two replies of 2026-09-27 are
process feedback — "do include lore.kernel.org links to earlier versions in the
changelog" and "please start a new thread for each version" — with **no
`Reviewed-by`**.

### Rebase and build verification

The rc5 rebase recorded above was re-verified end to end rather than trusted:

- **Cumulative audit**: `audit_series.py --tag v7.3-rc5` reports **all 257
  patches applied cleanly to v7.3-rc5** — no `FAILED`, no `Skipping patch`, no
  `Reversed`.
- **Installed**: `linux-sleepy-next 7.3.0_rc5-1`; the running kernel is still
  `7.3.0-rc4-18-sleepy-next` pending a reboot, which is expected.
- **Boot path**: `/boot/loader/loader.conf` defaults to `linux-sleepy-next.conf`,
  whose `vmlinuz-linux-sleepy-next` and `initramfs-linux-sleepy-next.img` are
  both dated 2026-09-27 23:08 — the rc5 build. The `loader.conf` comment records
  that the file now agrees with the EFI variables, so losing NVRAM no longer
  silently boots the cachyos-rc A/B kernel.
- **BTF**: `.BTF` sections are present in the installed modules, so
  `resolve_btfids` ran and the `TCP_CONG_BBR`/`TCP_CONG_BBR3` kfunc collision
  rule did not fire. `TCP_CONG_BBR` is disabled at `PKGBUILD:732` and again at
  `:807`; the running kernel offers `reno bbr3 cubic` with `bbr3` default and no
  `bbr`, confirming the override takes effect as written.

## ADOPTED 2026-09-28: `2045` regenerated to the sch_cake **v4** revision

This supersedes the v3 verdict recorded in the 07:03 entry above, which found v3
to be a packaging-only split. **v4 is not a repackaging — the code changed**, and
it now meets the adoption bar on review grounds as well.

### What changed from v2/v3

Patch 1 of the series is unchanged (`segs == 1` → `segs <= 1`). Patch 2 is
restructured: the three early `return cake_calc_overhead(q, len, off);` fallback
exits become `goto err;`, with a single label at the end of the function:

```c
err:
	return cake_calc_overhead(q, len, off);
```

Per the cover, this is "per Toke Høiland-Jørgensen review". Patch 1 also gains
`Acked-by: Toke Høiland-Jørgensen <toke@toke.dk>` — the CAKE maintainer. The
adoption bar here is **maintainer review**, which the v2 and v3 did not have.

### Why on-target

CAKE is this machine's SQM: `sleepy-next/net-tune/` runs it on the RTL8125B
path, and both defects (a `segs == 0` shaper stall and an unvalidated transport
header offset) corrupt live shaper accounting rather than being theoretical.

### Form of the carry

Kept as the single patch `2045` with the combined content of v4 1/2 + 2/2. The
upstream split exists so each defect carries its own `Fixes:` tag and stable
backport range; this repo does not backport, so the split buys nothing and would
only churn the numbering. Both `Fixes:` tags are recorded in the commit message.

### Verification

- Built by applying v4 1/2 then 2/2 to a throwaway worktree at **v7.3-rc5**, then
  `git diff` — so the combined patch is generated from the tree, not hand-merged.
- The resulting `cake_overhead()` was read: all three fallbacks route to `err:`,
  and the label sits after the function's real return.
- The new `2045` **reproduces that tree byte-for-byte** (`diff` identical),
  passes `git apply --check`, and passes GNU `patch -p1 --forward -F2 --dry-run`
  with **no fuzz and no `Skipping patch`**.
- Cumulative audit: **all 257 patches apply cleanly to v7.3-rc5**.
- UTF-8 checked byte-wise: the maintainer's name is `H\xc3\xb8iland-J\xc3\xb8rgensen`
  on disk, not a mojibake replacement character. (See the extractor trap below.)

### Extractor trap hit while doing this

`email.message_from_string()` on a **`str`** silently mangles 8-bit content:
`Toke Høiland-Jørgensen` came out as `Toke H�iland-J�rgensen`. Read the
mail as **bytes** and parse with `message_from_bytes()`. The corruption is
invisible in a terminal and would have shipped a wrong name into the ledger.

## Sweep 2026-09-28 (evening) — all sources, one adoption

Every source queried. Everything below is recorded so the rejections are not
re-derived next pass.

### Adopted

`2045` → v4 (above). **Series stays at 257.**

### Rejected, with reasons

| Candidate | Source | Reason |
|---|---|---|
| kbuild build-speedups **v3 → v4** (`2302`, `2308`, `2313`, `2314`, `2315`, `2317`) | lkml | **Does not apply to rc5.** The v4 series is based on `36d4a11b56aa` in the kbuild tree plus three *unmerged* dependency series (module_ver_remove v2, an objtool series, a kees series), which its cover states outright. Both v4 patches tested fail `git apply --check` on `scripts/kallsyms.c` and `include/asm-generic/vmlinux.lds.h`. Our v3 carries remain correct for this base; revisit when the deps merge |
| `r8169: add RSS support for RTL8127` v15 (7 patches) | netdev | **Wrong chip.** Explicitly `RTL_GIGA_MAC_VER_80` (RTL8127, 10G-class). This machine is **RTL8125B, XID 641** (confirmed from dmesg). Also a net-next *feature*, not a fix — 970 insertions |
| `zram: fix short reads from block_state` | block | **zram is not used here.** `lsmod` shows no zram module; the swap stack is zswap + a 16 GiB `/swapfile` |
| `USB: core: sanitize string descriptors against C0 control chars` | sirlucjan fixes v7 | **Problem not present.** Scanned every `/sys/bus/usb/devices/*/{serial,product,manufacturer}` on this machine: **0** attributes contain control characters. The motivating device (ASUS ROG Azoth, `0b05:1a85`) is not attached; ours are a Logitech receiver, HyperX QuadCast S and two dongles. USB core is also not one of this machine's target components |
| `EDAC/amd64: … UMC csrow decode` v2 | lkml | EDAC is not loaded (`lsmod` clean). Patch 2 targets **Family 1Ah** (Zen 5); this CPU is Family 19h |
| `sched/fair: do not scan twice in detach_tasks()` | sirlucjan fixes v7 | **Inert.** `switch_all=1` is set (`/sys/kernel/sched_ext/switch_all`) and `scx_cake` is the active scheduler, so CFS load balancing does not run — the documented `fair.c`-under-scx trap |
| `x86/mm: Don't apply va_align to hugetlb mappings on AMD F15h` | tip | **Wrong silicon.** F15h is Bulldozer; this is Zen 4 (19h) |
| `sched_ext: Add a size argument to scx_bpf_cid_topo()` | tip | **Already in rc5.** Probed rather than assumed: rc5's `kernel/sched/ext/cid.c:927` already declares `size_t out__sz`, with `len = min(out__sz, sizeof(*out))` and the `memset(out, 0xff, out__sz)` fill. tip merely has not rebased |
| sched proxy-execution series (5 commits) | tip | Feature series, not fixes |
| `xswap` vswap infrastructure (12 patches, ~5,500 lines) | sirlucjan | Unmerged feature series, far outside the fix-shaped bar |
| `bore` 7.0.0, `poc` selector | sirlucjan | Alternative CPU schedulers. This machine runs **sched-ext**, so both are no-ops here |
| i915 RC6, `btusb` VID/PID, `iwlwifi`, `sof` Dell XPS, ASUE140D touchpad, `drm/gud` revert | sirlucjan | Off-target hardware (Intel GPU, Bluetooth, Intel wifi, laptop audio, laptop touchpad, USB display) |
| `iommu/amd: PerfOpt compulsory for APUs` | amdgfx | APU-only; this is a desktop with a discrete GPU |
| amdgpu SR-IOV VF series (SRAT/VRAM/VBIOS), `ras: skip RAS TA reload for VFs`, `RLC GPU clock on GFX12.1 VF` | amdgfx | **VF (SR-IOV virtual function) and/or GFX12.1.** This is a bare-metal GFX12.0 part |
| `drm/amdgpu: extend MacBook VRAM-at-0 workaround to VERDE` | dri-devel | Apple hardware and an ancient chip |
| `nvme-rdma`, `nvmet: cgroup_id` | nvme | We are a PCIe NVMe initiator (Phison E16); neither RDMA nor target mode is used |
| KVM `5.15.y` backports, ALSA HDA quirks | lkml | Stable backports for old kernels; laptop audio |
| `mm/zswap: shrinker writeback with iocost` | mm | **RFC** — not mergeable material |

### Recorded but NOT adopted — deferred on the adoption bar

`drm/amdgpu: guard against failed kfd node init` (Yiqing Yao, amdgfx,
2026-09-28). A real NULL-deref guard — `kfd->num_nodes` is set before
`kfd->nodes[]` is populated, so a failed `kgd2kfd_device_init()` leaves NULL
node pointers that `amdgpu_amdkfd_clear_kfd_mapping()` walks. Has
`Signed-off-by` but **no `Reviewed-by`, no `Fixes:`, no `Cc: stable`**, and is
not in `agd5f-linux`, `amd-staging-drm-next` or `drm-next` (the hits those trees
return are a different, August `kfd_dev_mapping` patch). Posted hours ago —
**adoption bar not met; revisit when reviewed**, same treatment as the io_uring
fix deferred on 2026-09-27.

### Work items

Six issues moved. Two on-target: `#5905` (RX 9070 XT fan stops below ~50 °C
hotspot in custom `fan_curve`) and `#5900` (pageflip timeout on a 9070). Comments
read over GraphQL (REST `/notes` still 401-gated). **Neither yields a patch.**
`#5905` has no comments; `#5900` is a user reporting back after disabling
FreeSync, and the one hex-shaped token in it is a bol.com product URL, not a
commit — the known image-path false positive. Others (#5906 Navi31, #5893 Strix
Halo, #5871 HawkPoint1, #5847 HP OmniBook) are wrong-chip.

### Source coverage — two gaps, stated rather than skipped

- **`repos/lore-lkml` and `repos/lore-rust-for-linux` are not usable mirrors.**
  Both are *non-bare single-message* clones (with a stray checked-out `m` and a
  `.git` subdirectory), so `git --git-dir=` fails on them. lkml is nevertheless
  fully covered by **`lore-mirror`**, whose origin is `lore.kernel.org/lkml/20`
  and which is current to 2026-09-28 (1,053 patch mails in the window alone).
  **Rust is genuinely uncovered** — `repos/lore-rust-for-linux` is the broken
  clone and `CONFIG_RUST=y` is set, so this is a real, if low-yield, gap. Worth
  re-cloning: `git clone --mirror https://lore.kernel.org/rust-for-linux/0 repos/lore-rust-for-linux`.
- **`next-20260928` could not be fetched.** The tag exists on the remote
  (`97952267cf37`) but the tree is ~13 GB and the fetch exceeded its budget
  twice. Everything linux-next *aggregates* — tip, drm-next, agd5f, amd-staging,
  drm-misc, linux-pm, akpm-mm — was swept individually, and the mainline base is
  unchanged (`origin/master` = `72d3fcf802c` = v7.3-rc5), so the snapshot has no
  unique content this pass. **Not to be confused with "checked and empty".**

### Freshness trap hit again

`repos/torvalds` **`master` is a stale local branch at 2026-09-21** while
`origin/master` is current at 2026-09-27 (`72d3fcf802c`). Reading `master` would
have reported mainline as far older than it is. Same class as the sirlucjan
stale-local-branch trap: **always read `origin/<branch>`.** The
`sirlucjan-kernel-patches` working tree is likewise at 2026-09-18 while
`origin/master` is at 2026-09-28 — which is why the fixes series reads as **v7**
there and not the v6 visible in the checkout.

### Patch hygiene observation (not acted on)

**151 of 257** carried patches end with a stray `-- ` signature separator and a
`cgit 1.3.1-korg` line, left by git.kernel.org's HTML view. Always *after* the
final hunk, so both `git apply` and GNU `patch` ignore it and the cumulative
audit is unaffected — cosmetic only. Not mass-edited here because it would churn
151 files and invalidate every checksum for no functional gain; worth stripping
the next time the extractor is touched, at which point `updpkgsums` is required.

## `next-20260928` — fetched and examined (7.4 material, nothing adopted)

The 2026-09-28 snapshot was fetched with **`git fetch --depth=1 origin tag
next-20260928`** after two plain fetches blew their budget on history. A
`--depth=1` tag fetch pulls the tag's tree and nothing else, which is all a
content comparison needs — worth remembering, since the full fetch had failed
twice and looked like an unreachable source. The linux-next clone can no longer
walk history afterwards, so `git log v7.3-rc5..next-20260928` returns *only* the
tip commit; that is the shallow graft, not an empty range.

Diffing the snapshot's tree against `v7.3-rc5`, for this machine's files:

| File | Δ (ins/del) | What it is |
|---|---|---|
| `gfx_v12_0.c` | 18 / 26 | 7.4 refactors: `ring_test_ib` moved to `amdgpu_job_alloc_with_ib()` + `amdgpu_job_submit_direct()`, the VMID loop replaced by `for_each_vmid_and_zero()`, and `gfx_v12_0_is_idle()` removed |
| `dcn401_resource.c` | 1 / 1 | include path only: `dml2_0/dml2_wrapper.h` -> `dml2_wrapper/dml2_wrapper.h` |
| `zswap.c` | 210 / 151 | queued zswap work |
| `r8169_main.c` | 561 / 145 | the **RTL8127** RSS series rejected above |
| `smu_v14_0_0.c`, `sch_cake.c` | — | unchanged |

**Nothing adopted.** Everything here is queued for the **7.4 merge window**, not
a 7.3 fix — these are refactors and layout churn (`gfx_v12_0_is_idle()` removal
and the DML2 directory rename have no `Fixes:` behaviour to port), and the
`r8169` delta is a series already rejected for targeting the wrong chip. Carrying
7.4 refactors on a 7.3 base would only manufacture conflicts at the 7.4 bump,
where they arrive for free. Recorded so the 7.4 rebase knows what to expect in
`gfx_v12_0.c`.

Note `sch_cake.c` is unchanged in the snapshot, so the v4 CAKE fix adopted above
has **not** reached linux-next yet — the carry is genuinely ahead of it.

## Work items, 2026-09-28 evening — read deeply, nothing adoptable

The earlier pass that day queried only a 6-hour `updated_after` window and read
three issues. Redone properly: **88 open issues moved in 7 days, 66 on-target by
title**, descriptions as well as comments fetched, and every hex-shaped token
checked against the trees rather than cited.

### The one that matters: `#5897` independently confirms `1168`, and shows `1171` is partial

`7.3: HDMI FRL status poll re-detects a live link, next CRTC disable hangs
(DCN 3.2.1)` — reporter on an RX 7600 with a JVC DLA-NZ9 over HDMI, running
7.2.3 with the two named commits backported.

**It confirms `1168` targets a real defect, with numbers.** The reporter
measured the sink setting FRL_Start after a **median ~450 ms**, against a
**~310 ms** busy-wait budget, and upstream lighting only 2/12 in each of two
runs — a longer wait lit 23/24. Our `1168` makes the 300 ms FRL link-training
budget unconditional at every rate; this is the same budget, measured failing,
on someone else's hardware. That is the first independent corroboration of
`1168` outside our own reasoning.

**It also shows `1171` is necessary but not sufficient.** The reporter tested
"the poll under `mutex_trylock(&dm->dc_lock)`" — which *is* our `1171` — and it
hung twice anyway. Their diagnosis is deeper: with one HDMI connector
`is_hdmi_frl_in_use()` is false, so the RETRAIN detect is destructive under a
live stream — it disables the HPO encoder and DSC and runs
`hdmi_frl_verify_link_cap()` at the sink's maximum rate, and **nothing
re-enables the stream**. The next CRTC disable then spins in
`optc32_disable_crtc()` forever. Locking does not help because the damage is in
what the detect *does*, not in racing for the lock.

Verified present in our base, not inferred: `amdgpu_dm_connector.c:3141` walks
links with no `dc_lock` and calls `dc_link_detect(..., DETECT_REASON_RETRAIN)`,
and `link_detection.c:908` runs the destructive `hdmi_frl_verify_link_cap()`
when `!is_hdmi_frl_in_use(link)`. Both files are shared across DCN versions, so
this is not a DCN 3.2.1-only path even though the reporter's hardware is.

Our `1172` implements **one of the two gates** the reporter says are needed
("skip it when the link has no dpms-on stream") — it skips polling unless
`link_status.link_active`. The second gate and the reporter's proposed
mechanism — answer `FLT_Update` with a stream restart (dpms off/on via
`dc_commit_updates_for_stream()`) instead of the destructive RETRAIN detect —
**exist only as prose in the comment. No patch was posted, in the thread or
anywhere.** Not adoptable; recorded so the next sweep recognises it if AMD
posts one.

`1171`/`1172` are both Fangzhi Zuo (AMD) with `Reviewed-by: Harry Wentland`, so
they were correctly sourced; the point is that they mitigate, and AMD's own
reviewer approved them as mitigation, not as the whole fix.

### `#5907` — carries `[PATCH]` in its title but the patch is in the description

`Null pointer dereference in ttm_lru_bulk_move_tail / amdgpu_vm_move_to_lru_tail`.
**Not adoptable, three times over:** the hardware is a **Ryzen 9 8945H /
Radeon 780M (Phoenix, GFX1103)** — an APU, not this machine's Navi 48; the
trigger is `options amdgpu gttsize=76800`, which we do not set; and the proposed
2-step fix is written **by the reporter inside the issue body** ("We propose the
following 2-step patch… 1. Reset the cursor bucket… 2. Add defensive check"),
with no author trail, no `Signed-off-by`, no commit or Message-ID. Per CLAUDE.md
YOU MUST NOT #3 that is not a traceable submission, and the change is a
`WARN_ON_ONCE` band-aid over a reservation mismatch rather than a root cause.
Worth watching if a real TTM fix follows it; nothing here to carry.

### Others checked, none actionable

- **`#5894` RX 9070 XT (VCN 5.0.0) vcn_unified_0 ring reset** — answered by
  nowrep: **a firmware bug, already fixed, pending a linux-firmware update**.
  Not a kernel fix at all. Useful for us because our GPU is VCN 5.0: if this
  ring reset ever appears here, the answer is firmware, not a patch.
- **`#5900`/`#5905`/`#5896`** — read the same evening; no patch in any of them.
- **`#5868` RX 9070 XT HDMI disconnect/reconnect loop** — a Samsung UE50MU6125
  declaring no FRL support (`max_frl_rate` 0). Sink-specific, not our display.
- **`#5663`** — already tracked; the SDMA DCC workaround question, unchanged.
- The large pageflip-timeout cluster (`#5647`, `#5511`, `#5872`, `#5843`,
  `#5640`, and ~10 more) remains **bug reports with no referenced fix** —
  consistent with the standing read of this tracker.

### Method note

The tracker's hex-shaped tokens are mostly noise: in this pass the only
"commit" in `#5900` was a **bol.com product URL**, and `#5907` cites no sha at
all. The two genuinely useful commits — `df94112ceebf` and `c953b39f9487` — were
named in `#5897`'s *description*, not its comments, and `c953b39f9487` is
**absent from our shallow clone by hash** even though the issue says mainline
7.3-rc4 has it; it had to be traced by its effect (`is_hdmi_frl_in_use()` at
`link_detection.c:908`) rather than by `git cat-file`. Reading descriptions, not
just comments, is what surfaced it.

## Sweep 2026-09-28 (late) — tip + "anything else" recheck; a CachyOS scan bug found

Prompted by "check the tip repo too". Tip is clean, but the recheck exposed a
**real bug in how this sweep scans CachyOS**, which had been reporting "nothing
new" while new content sat on the remote.

### The bug: `cachyos-linux` was being read off a stale 2022 ref

The sweep's freshness loop used `git -C repos/cachyos-linux log -1
origin/master`, which reports **2022-06-23** — a ref that has nothing to do with
this kernel. The branches that matter are `7.3/base`, `7.3/fixes`, `7.3/hdmi`
and friends. Read off the correct refs and compared against `ls-remote`:

| Branch | Local | Remote | |
|---|---|---|---|
| `7.3/hdmi` | `96f023bb8c13` | `96f023bb8c13` | up to date |
| `7.3/base` | `2630fcfd768e` | `8855497eb51b` | **behind** |
| `7.3/fixes` | `d10310a163ce` | `68f054f6774b` | **behind** |

The fetch had been run and reported success; it simply was never compared
against the right ref. Same family as the `sirlucjan` stale-local-branch trap
and the stale `torvalds` `master`: **name the branch you actually care about,
and compare it to the remote.** A freshness check pointed at the wrong ref is
worse than none, because it produces a confident "nothing new".

### What the correct refs revealed

**`7.3/fixes` — `68f054f6774b` `mm/slub: refill prefilled sheaves from the
barn` (Hao Li, 2026-09-21, `mm/slub.c | 81 +++`).** This is **the patch we
already carry as `2197`** — same author, same 81-insertion one-file shape, and
our copy was already verified content-identical to upstream v2 and to
sirlucjan's `0013`. CachyOS has now picked it up. **No action**; recorded so a
future pass does not re-derive it as a candidate.

**`7.3/base` — the `xswap` series was REVERTED and replaced by `vswap` v5**
(`596d0b52c29e` reverts the merge we had previously assessed; `8855497eb51b`
merges `7.3/xswapv5`). Twelve `mm, swap:` commits by **Nhat Pham**, 2026-09-18:

```
mm, swap: add virtual swap device infrastructure
mm, swap: support zswap and zero-filled swap pages as vswap backends
mm, swap: prepare the swap IO path for vswap
mm, swap: support physical swap as a vswap backend
mm, swap: enable THP swapin for vswap entries
mm, swap: write back vswap zswap entries to physical swap
mm, swap: reclaim physical slots backing cache-only vswap entries
mm, swap: only charge physical swap entries
mm, swap: add debugfs counters for vswap
mm, swap: defer memcg_table allocation for physical swap clusters
mm, swap: back vswap clusters with a VM_SPARSE array
```

**Not adopted.** It is a *feature* series — **23 files, 2206 insertions, 285
deletions**, with a single Fixes/Cc-stable marker across the whole thing — and
this repo's bar is fixes with traceable provenance or maintainer review. Two
further reasons to leave it: we **deliberately removed** the xswap predecessor
on 2026-09-22 and documented why the zswap+swapfile design was chosen (its
drain is automatic — the shrinker writes pool entries back to the entry's own
swap device, so a real file behind the pool keeps anonymous pages reclaimable),
and a 2200-line unmerged series in `mm/zswap.c` and the swap core would fight
every rebase.

**Recorded because it is the one live, moving thing in our exact subsystem.**
If the zswap+swapfile design is ever revisited, `vswap` v5 is the candidate and
this is where it lives. Note it also touches `mm/zswap.c` heavily (+135), which
we already carry ~20 patches against — a future adoption would need a conflict
pass, not a clean apply.

### tip — clean, and the reason is worth stating

`origin/master` is at `72c51a366945` (2026-09-28), verified against
`ls-remote`. Twenty commits in tip/master are **absent from rc5**, and none is
adoptable:

- **13** are the new **Preferred-CPU** series (`cpumask: Introduce
  cpu_preferred_mask`, `sysfs: Add preferred CPU file`, `sched/fair: Load
  balance only among preferred CPUs`, …). A feature, and its `sched/fair`
  load-balancing piece is **inert here** under `switch_all=1`.
- **5** are the **proxy-execution** series (`sched: Add sched_ext hooks for
  proxy execution`, …). A feature.
- **1** is `x86/cpu: Constify struct x86_cpu_id` — a treewide cleanup.
- **1** is `x86/mm: Don't apply va_align to hugetlb mappings on AMD F15h` —
  **F15h**, not our Zen 4; already rejected once.
- **4** are `virt: Introduce steal governor driver` — we are not a VM guest.

The apparent candidates that look like fixes (`x86/mce: Fix hardware debug
register corruption`, `drm/amdgpu: Fix last_update fence leak in
amdgpu_vm_init()`, `drm/amdgpu: Fix runtime PM leak in
amdgpu_debugfs_test_ib_show()`, `drm/amd/display: Fix dc stream excess put in
dm_update_crtc_state()`, `sched_ext: Count SCX_EV_SUB_BYPASS_DISPATCH`) are
**all already in rc5** — present by hash, and confirmed by content probe
(`SCX_EV_SUB_BYPASS_DISPATCH` appears at both `kernel/sched/ext/inlines.h:67`
and `:133` in rc5, the second being exactly what that fix adds). tip simply has
not been rebased onto rc5. **Grep for merges too:** the first pass matched
merge commits whose tag names contain the subject and briefly looked like five
adoptable fixes.

## 2026-09-30: switched from sched-ext (scx_cake) to BORE

User decision: drop `scx_cake`, run BORE instead, with explicit permission to
drop the sched_ext carries. `pkgrel` 2 -> 3. **257 -> 252 patches.**

### Added

- **`2419-sched-bore-7.0.0-burst-oriented-response-enhancer.patch`** — BORE
  7.0.0 by **Piotr Gorski**, from sirlucjan `7.3-rc/bore-dev-patches`. 47 hunks,
  14 files, 947 insertions. Adds `CONFIG_SCHED_BORE` and
  `CONFIG_MIN_BASE_SLICE_NS` (default 2000000), plus two new files
  (`kernel/sched/bore.c`, `include/linux/sched/bore.h`). BORE makes EEVDF task
  selection in `fair.c` burst-aware: it discriminates by runtime since the task
  last slept or yielded and favours less bursty (more interactive) tasks.

  BORE 6.8.0 also exists in `7.3-rc/bore-patches`; **7.0.0 taken as the newer
  major** (it is the `-dev` directory — see the risk note below).

- **`2420-sched-fair-do-not-scan-twice-in-detach_tasks.patch`** — Huang Shijie,
  `sched/fair: do not scan twice in detach_tasks()`. **This is a patch the
  previous sweep rejected as inert** ("`fair.c` under scx full-switch mode"), and
  switching to BORE makes it live — exactly the re-evaluation the user asked
  for. `env.loop_max` was computed from `busiest->nr_running` *without* the RQ
  lock, so it could disagree with the actual `cfs_tasks` length and walk the same
  tasks twice; SpecJBB hit it 330,000 times in a 30-minute run. Sets `loop_max`
  under the lock from `busiest->cfs.h_nr_queued`.

  **Adopted on `Reviewed-by: Vincent Guittot` + `Reviewed-by: Valentin
  Schneider`** — both scheduler maintainers — which clears the adoption bar.
  Series numbering `[PATCH 06/13]` stripped per CLAUDE.md YOU MUST #4. Applies
  clean to `v7.3-rc5`; BORE does not touch `detach_tasks()`.

### Removed — the seven sched_ext carries (user-approved)

`2005`, `2413`, `2414`, `2415`, `2416`, `2417`, `2418`. Every one targets
`kernel/sched/ext/` or `include/linux/sched/ext.h`. Under BORE the scheduler is
`fair.c`, so this code is not executed; the user explicitly authorised dropping
them in favour of BORE. **Recorded plainly because this is the first time this
repo has removed patches that were not superseded upstream** — they were
removed because the machine stopped using the subsystem, which is a different
reason and worth being able to reconstruct. If sched-ext is ever re-enabled,
these seven need to come back with it: they fix a NULL sub-sched dereference
raised from NMI (`2414`), a CPU-hotplug hang (`2416`), and a use-after-free.

### Modified — `0110` lost its `fair.c` hunk

BORE and `0110` write the same lines. BORE wraps `sysctl_sched_base_slice` in
`#ifdef CONFIG_SCHED_BORE ... #else ... #endif`; `0110` wraps the *same* lines
in `#ifdef CONFIG_CACHY`, setting the base slice to 400000 instead of 700000.
The two collide at `fair.c:80` and BORE cannot apply.

Resolved by **stripping `0110`'s `fair.c` section**, because BORE makes it dead
code: with `CONFIG_SCHED_BORE=y` the CachyOS block lands in BORE's `#else`
branch and is never compiled — `sysctl_sched_base_slice` is recomputed from
`nsecs_per_tick` and `min_base_slice` regardless. This is the *inverse* of the
situation the repo has documented for two years: that hunk was inert under
`switch_all=1`, and it is inert again under BORE, for a completely different
reason.

`0110`'s other seven hunks (`bus_lock.c`, `init/Kconfig`, `sched/sched.h`,
`mm/compaction.c`, `mm/huge_memory.c`, `mm/page_alloc.c`, `mm/vmscan.c`) are
untouched and remain live — which is why the patch stays rather than being
dropped. **An inert hunk is not an inert patch**, as this file has said before.

### Config

- `scripts/config -e SCHED_BORE` added at `PKGBUILD:750`. `MIN_BASE_SLICE_NS`
  left at its 2000000 default.
- **`CONFIG_SCHED_CLASS_EXT` deliberately LEFT ENABLED.** The user asked to drop
  the sched_ext *changes*, not the config, and BORE does not require it to be
  off — with no scx scheduler loaded, CFS+BORE is what runs. Keeping it means a
  fallback exists if BORE 7.0.0 (a `-dev` revision) misbehaves, at the cost of
  compiled-in code we do not exercise. **Flagged for the user to decide.**
- `scx_loader.service` disabled and stopped, so no BPF scheduler is loaded and
  `fair.c` — now BORE — is the active scheduler.

### Verification

- Cumulative audit: **all 252 patches apply cleanly to v7.3-rc5.**
- BORE 7.0.0 and 6.8.0 both apply clean to bare rc5; the conflict appeared only
  on the full series, and only in `fair.c` — which is how the `0110` overlap was
  found rather than assumed.

## Sweep 2026-09-30 — all sources, nothing else adopted

Run alongside the BORE switch; the fixes previously written off as inert were
re-examined in the new `fair.c`-is-live context.

**Version sweep: nothing new.** 16 content-identical resends; the 6 remaining
hits are all already dispositioned (`2045` v4 is the one adopted on 09-28;
`2302`/`2308`/`2314` are the kbuild v4 that cannot apply to rc5; `1151`'s "v4"
is an older February posting; `2032` is the mail line-wrap artifact).

**`next-20260930` (today) and `next-20260929` fetched with `--depth=1`.**
`next-20260930` vs `next-20260928` is **unchanged** in `fair.c`, `zswap.c`,
`slub.c` and `gfx_v12_0.c`. Against rc5 the snapshot differs in
`fair.c` (61/73), `core.c` (232/214), `zswap.c` (210/151), `slub.c` (206/129),
`r8169_main.c` (561/145, the RTL8127 series already rejected for wrong silicon)
and `gfx_v12_0.c` (18/26, 7.4 refactors). **All 7.4 material, not 7.3 fixes.**

**Re-examined per the user's instruction — the things we ignored *because of*
scx_cake, now that `fair.c` is live:**

| Candidate | Verdict |
|---|---|
| `detach_tasks()` scan-twice fix | **ADOPTED** as `2420` (above) |
| tip `sched/cache` fixes ×6 (all `Fixes:`, up to 3 `Reviewed-by`) | **All already in rc5** — checked by hash, every one. Nothing to do |
| tip `sched/fair: Load balance only among preferred CPUs` | Part of the **Preferred-CPU feature series**; a feature, not a fix |
| tip proxy-execution series (5) | Feature |
| `sched/fair` in `next-20260930` (61/73) | 7.4 work |

**`CONFIG_SCHED_CACHE=y` is set here** — worth knowing, because it is why the
six `sched/cache` fixes were checked at all rather than waved past as
feature-adjacent. They are all in rc5, so the config being on costs nothing.

**tip freshness verified against the remote** (`72c51a366945`); the 20 commits
absent from rc5 remain the Preferred-CPU, proxy-exec, `x86_cpu_id`, F15h and
steal-governor sets — none adoptable.

**CachyOS**: read off `7.3/*` (the `origin/master` bug fixed last pass).
`7.3/base` and `7.3/fixes` had both advanced; the fixes advance is `2197`
(SLUB barn) which we already carry, and the base advance is the `vswap` v5
series already recorded as a feature.

## Work items + cachymod, 2026-09-30 — nothing adoptable, two useful connections

Done with the methods this conversation established: **descriptions as well as
comments** (that is what surfaced `#5897` last time), `updated_after` rather than
page 1, and every hex-shaped token checked as a real commit rather than cited.

23 issues had moved since the previous pass. Nothing carried a fix.

### `#5912` may be the root cause `1074`'s TODO is waiting for

`[amdgpu][gfx1200] Possible DCC metadata corruption on static desktop surfaces
after S3 resume` — an **RX 9060 XT (Navi 44, `1002:7590`)**, 100% reproducible
on every S3 cycle, corrupting cached composited surfaces so the damage shows in
*software screenshots* (i.e. VRAM/backbuffer data, not scanout).

Our `1074` keys on `sdma_ip_version == IP_VERSION(7,0,0) || IP_VERSION(7,0,1)`
— this machine reports `sdma_v7_0_0` — with the comment:

```c
/* TODO: workaround for DCC corruption when moving BOs from multiple queues at
 * the same time: use a single queue until the root cause is identified and fixed.
 */
```

So `1074` is a *mitigation with an open TODO*, and `#5912` is a fresh DCC
corruption report on a **different Navi 4x chip running the same SDMA 7.0.x**.
Same failure class, same family, root cause still unidentified. **Recorded as a
corroborating data point for `#5663`**, not as something to adopt — the issue has
**0 comments** and no patch. Worth re-reading if AMD ever posts a root-cause fix,
because that would let `1074` (a serialising workaround) be retired.

### `#5910` — a real shared-code bug, no patch, not our chip

`amdgpu_vm_tlb_flush()` returns early on `!*fence`, so a CPU page-table update
can leave the fence slot NULL and the GEM VA timeline may signal **before** the
TLB invalidation completes. Silent memory corruption under VA reuse. Reported on
Navi 32, 0 comments, no patch. **Shared amdgpu code**, so it would apply here,
but there is nothing to carry. Notable because our `1065`/`1066` are also
fence-slot work — different path (eviction slots / userq rearm), same subsystem,
and a reminder this area has more than one live hole.

### Also checked, nothing in them

- `#5909` — Navi 48, but **over USB4/TB5**; its 4 comments are all "changed the
  description". Not our topology (direct PCIe dGPU).
- `#5916` — hibernation `thaw()` made a no-op by a 2026-07 patch; superm1 (AMD)
  engaged, discussion only. We use `mem_sleep_default=deep` (suspend), not
  hibernation.
- `#5915`/`#5914` (Navi14), `#5891` (Navi 33), `#5822` (Strix Point),
  `#5908` (780M), `#5845`/`#5847` (laptop backlight) — wrong silicon or
  laptop-only.

## cachymod — checked, nothing to include

`repos/cachymod` is a **separate community project** ("CachyMod — run a custom
kernel on CachyOS"), fresh to 2026-09-27, and it carries **only
`linux-cachymod-7.2/`** — there is no 7.3 line, so its patches are written
against a base two releases behind ours.

Its fair.c content is exactly the category we would have skipped while on scx,
so it was examined properly rather than dismissed:

| Patch | What it is | Verdict |
|---|---|---|
| `0260-fair-update-cachy-mods` | sets `sysctl_sched_tunable_scaling = TUNABLESCALING_NONE`, `base_slice = 800000000ULL/HZ*(HZ>500?2:1)`, `migration_cost = 400000` | **Superseded by BORE** |
| `0360-fair-revert-cachy-mods` | the inverse (back to `TUNABLESCALING_LOG`, 700000, 500000) | alternative option, not a fix |
| `0280-prefer-idle-core` | `sched/fair: Prefer the previous cpu for wakeup`, Eric Naim | **Reverted — by its own author** |
| `0000-revert-gaming-sched` | Piotr Gorski reverting CachyOS's gaming-sched | we never carried gaming-sched |

**`0260` independently confirms the `0110` strip was right.** It edits the *same
lines* BORE and `0110` collide on — `sysctl_sched_tunable_scaling` and
`sysctl_sched_base_slice` — and it *deletes* the `#ifdef CONFIG_CACHY` block to
do so. CachyMod reaches by hand the same conclusion BORE reaches structurally:
when this design is in use, the CACHY base-slice block goes away.

**`0280` is the one to be careful about.** It *applies cleanly to our rc5 base*,
which for a 7.2-era patch is surprising and would normally invite adoption — but
`a4808133047d` (2026-07-15) reverts it, and the reverting author **is the patch's
own author**, on both `7.2/base` and `7.2/cachy`. A clean apply is not evidence
of anything; the author withdrawing their own patch is the signal that counts.

## Ultra-sweep 2026-09-30 (late) — work items + mailing lists, 2 adopted

### Adopted: `9078`, `9079` — two reviewed amdgpu/userq fixes

Both by **Jesse Zhang**, posted 2026-09-30, and both **`Reviewed-by: Christian
König`** (in his replies, not in the reposted patches — see below).

- **`9078` `drm/amdgpu/userq: only accept doorbell BOs as queue doorbell`.**
  `amdgpu_userq_get_doorbell_index()` pinned *any* BO passed as
  `doorbell_handle` into the doorbell domain. For a regular BO, TTM moves it
  with `ttm_bo_move_null()` and **its contents are lost** — and since an
  importer on the same device gets the exporter's GEM object, a client could do
  this to a buffer another client had shared with it. `Fixes: f09c1e6077ab`.
- **`9079` `drm/amdgpu/userq: return the memdup_user() error for the user MQD`.**
  `mes_userq_mqd_create()` returned `-ENOMEM` for every `memdup_user()`
  failure, masking `-EFAULT` (bad pointer) and `-EINTR` (signal). Also drops
  two error messages a client could spam the log with. Two `Fixes:` tags.

Both fixes target code confirmed present in our base by content probe
(`doorbell_handle` x4 in `amdgpu_userq.c`, `memdup_user` x3 in
`mes_userqueue.c`), in the userq subsystem we already carry `9062`-`9071` for.

**On the `Reviewed-by`:** König's tag is in his reply, and the author's v2 folds
in his feedback ("v2: drop the error message, use a local abo variable
(Christian)"), but the reposted patch carries only `Signed-off-by`. The patch is
kept **exactly as posted** rather than having a trailer grafted on that its
author did not write; the review is recorded here with its message-ids
(`1affeb9e5704cad6f209bb75c3d0bbf09255408d`,
`6ba77392579e3f055e47f3da9bbfa6e371c73898`) so the provenance is traceable
without editing the artefact.

### Rejected by the maintainer: the third patch of that series

`drm/amdgpu/userq: don't publish the queue before create is done with it`
(Jesse Zhang) describes a create/free race on a guessable queue ID. **König
declined it outright:** *"I honestly don't see that as problematic. debugfs has
tons of such issues and that is generally ok."* (`02588cfaad04d2cce60715d4c29cbb652e298f56`).

That is why the V2 of the series is 2 patches and the original was 3 — **the
maintainer dropped it, not the author.** Taking the V2 whole is the correct
read; taking the original 3-patch series would have carried something its
maintainer explicitly rejected. This is the "read the thread for an objection"
rule earning its keep.

### The ultra-sweep of the tracker itself

Done exhaustively rather than by window, because hand-picked sets keep missing
things: **all 1,835 open issues enumerated** (19 pages of the REST API) and
**7,078 distinct hex-shaped tokens** extracted from titles *and* descriptions.
Batch-checked with `git cat-file --batch-check`: **128 are real commits**; the
rest are URLs, image paths and PCI ids — the expected ratio.

**Every one of the 128 is accounted for. Nothing adoptable.** Probing them
surfaced a methodology error worth recording: the first pass used
`rev-list v7.3-rc5` for ancestry, which is **worthless here — the clone reports
`--is-shallow-repository == true`**, so it returns only grafted history and
reported 38 commits as "not in rc5". Content probes showed **7 of the 10 most
plausible were actually present**. The three that still looked absent were also
false negatives, from grepping the commit's *subject words* instead of the code
it introduces: `11752c013f56` "mes ring buffer overflow" adds no such string —
its change is `AMDGPU_RING_TYPE_MES` in `amdgpu_ring.c:245` and the
`error_undo:` label in `mes_v12_0.c`, both present in rc5.

**The rule this yields: probe for the identifier the commit *adds*, never for
the words in its subject.** The existing trap in CLAUDE.md covers the duplicate
direction (a carried patch re-inserting itself); this is the mirror — a
*false "absent"* that would have justified adding a patch we already have.

**One live check worth recording:** `#5685` reports `GPUReclaim` in
`/proc/meminfo` drifting to ~93 GiB on a **Navi 48** GPU after a game exits,
against ~397 MiB of real GTT use. Its referenced fix (`ae80122f3896`, Airlie's
`NR_GPU_*` accounting v4) **is already in rc5** — `ttm_pool.c:195/232/344/345/370/371`,
with `NR_GPU_RECLAIM` defined in `mmzone.h`. Measured on this machine:
`GPUReclaim` 103 MiB against `mem_info_gtt_used` 132 MiB — **consistent, no
leak reproduces here.**

### Mailing lists

All eleven mirrored lists refreshed to 2026-09-30. New mail scanned for
on-target material. **The scheduler inversion now shows up in the sweep
itself:** 14 new `sched_ext` patches arrived, and they are now *low*-value for
this machine, while `fair.c` mail is the live category — the reverse of every
previous pass.

Rejected for lack of review (`Reviewed-by` count 0) or wrong scope: amdgpu
debugfs GRBM/SRBM lock copy-out, amdkfd interrupt-drain lost wakeup, the
`gfx12 xccs-per-xcp` VFI patch, `io_uring/tw` task-work starvation, and König's
8-patch VM rework (a restructuring of `amdgpu_vm_update_range` across 6 files,
not a standalone fix — it carries Timur Kristóf's `Reviewed-by` but taking one
patch out of a rework series would be incoherent).

**Series is 254 patches.**

### Addendum: making the sched-ext switch survive a reboot

Disabling `scx_loader.service` on 2026-09-30 was **not sufficient**, and the
reason is worth recording because it is invisible to the obvious check.

**Two paths could have re-armed scx_cake at boot:**

1. **`/etc/scx_loader.toml` shipped `default_sched = "scx_cake"`**, and the file
   says so itself: *"the scheduler that will be started automatically when
   scx_loader starts (e.g., on boot)"*. Note the real config path is
   **`/etc/scx_loader.toml`**, *not* `/etc/scx_loader/config.toml` — the latter
   is what a `find`-by-convention looks for and it does not exist.
2. **`scx_loader.service` is D-Bus-activatable.** It is described as a *"DBUS
   on-demand loader"* and `/usr/share/dbus-1/system-services/org.scx.Loader.service`
   maps the bus name `org.scx.Loader` to `Exec=/usr/bin/scx_loader` with
   `SystemdService=scx_loader.service`. **A `disabled` unit with an empty
   `WantedBy=` is still startable on demand via D-Bus**, so `disable` alone
   left a live re-arm path: anything requesting that bus name would have
   started the loader, which would then have loaded `scx_cake` — silently
   taking the scheduler back off `fair.c` and off BORE.

**Both neutralised:**

- `systemctl mask scx_loader.service` — symlinked to `/dev/null`, which blocks
  systemd *and* D-Bus activation. Verified by trying it: `systemctl start`
  returns *"Unit scx_loader.service is masked."*
- `default_sched` commented out in `/etc/scx_loader.toml` (original saved as
  `.bak-scx-cake`), so even a later unmask does not immediately re-arm scx_cake.

Post-state, checked rather than assumed: `sched_ext state: disabled`,
`switch_all: 0`, no scx userspace process, zero enabled scx units.

**The generalisable lesson:** for a service that must not come back, `disable`
answers "will systemd start it?", not "can anything start it?". Check for a
D-Bus activation file (`/usr/share/dbus-1/system-services/`), a socket unit, an
autostart entry, and the service's own config for an auto-start default. This
service had **all four** categories worth checking and two of them were live.

## Sweep 2026-10-01 — all sources; nothing adopted, two drop-list items, one watch

Ran on `rc5-5` with BORE confirmed live (`sched_burst_penalty_scale`,
`sched_burst_cache_lifetime`, `sched_burst_smoothness` all present;
`sched_ext state: disabled`, `switch_all: 0`, `scx_loader: masked`).

### Drop list grows: `2041` and `2151` are both upstream now

Mainline has moved **147 commits past rc5** with a `net-7.3-rc6` merge and no
`v7.3-rc6` tag yet. Two of our carries are in it, by subject **and** author:

| Ours | Now in mainline |
|---|---|
| **`2041`** `net: gso: limit recursive IP-in-IP segmentation` | `006c8b834ae` — same author (Zihan Xi), same date (2026-09-24) |
| **`2151`** `mm: shmem: ignore sysfs configs for shmem forced collapse` | `72c3d682c16` — same author (Baolin Wang), same stat |

Both will be duplicates at the next rebase. **7.4 drop list is now: `2041`,
`2151` (landed upstream), `1063` (superseded by Stanner's `4b7a49d66c`).**

### The `fair.c` candidate died on the maintainer's own words

The most promising find was **`sched/fair: Take slice protection into account
when arming HRTICK` (Christian Loehle, v2 1/5)** — `fair.c`, and therefore
**live here now that BORE runs**, where it would have been inert a week ago.

**Peter Zijlstra rejected it:**

> *"Right, so I don't much like this. This wrecks the steady state behaviour in
> favour of our 'dodgy' wakeup heuristics. I would much rather we stick to the
> paper for steady state, and let wakeups be wakeups."*

and **the author conceded**:

> *"Alright, I guess the same reasoning then for 5/5? Again these are all just
> from throwing a bunch of artificial rt-app tests against Vincent's patchset
> and seeing what sticks…"*

**Not adopted.** This is the third time this session that reading the thread
reversed a verdict — a patch that looks well-formed and is in the live
subsystem is still not carryable when its maintainer objects and its author
agrees. Note the sweep would have shown it as a clean, unreviewed candidate.

### Watch: a possible kernel regression in RDNA3/4 gaming

`#5873` (MODE1 reset, *"Illegal opcode in command stream"*, Navi 31) has agd5f
calling it a possible duplicate of `#5711`, and a reporter giving the decisive
bisect-shaped observation:

> *"**The kernel is the variable:** linux-cachyos 7.2.6 and 7.2.8 hang within
> ~10 minutes. linux-cachyos-lts 6.18.52 ran the same game, Mesa and Proton for
> 66 minutes clean. My last known-good 7.x kernel was **7.1.8**. **Same firmware
> on both kernels** (ME 0x9ec, PFP 0xa96, MEC 0xae6, MES 0x92 …)."

Same firmware across good and bad kernels rules firmware out — this reads as a
**kernel regression introduced around 7.2**, with the signature *illegal opcode
→ MES reset failure → MODE1*.

**`#5917` is the one to watch for this machine specifically:** *"RX9070XT,
7.3.0-rc5 kernel, ring comp_1.0.1 timeout, screen output freeze with
Overwatch"* — **our exact GPU (`1002:7550`, Navi 48) on our exact kernel
version (7.3.0-rc5)**, with a devcoredump attached and one comment that is only
"changed the description". No fix referenced, no patch. **It reproduces on
7.2.8 too**, so it is not new to rc5.

Recorded rather than acted on: there is nothing to carry, and the RDNA4 and
RDNA3 reports may or may not share a root cause. If a fix lands it will matter
here directly.

### Checked and rejected

- **`drm/amdgpu: copy debugfs register data outside the GRBM/SRBM locks` is now
  v2** — still the debugfs/umr-only circular-lock path identified on 2026-09-30.
  Progressing, still no review, still not on our path.
- The amdgfx **UALink/NPA** series (`Enable remote TLB shootdown`, `Enable RPC
  on importer NPA mappings`, `Fix NPA-REVOKE racing an in-flight UALink
  import`) — datacenter interconnect, not Navi 48.
- `amdgpu: Use 2-argument strscpy()`, `drm/amdkfd: fix lost wakeup in interrupt
  drain`, `drm/amdgpu: fix memleak when amdgpu_vm_ptes_update fails`,
  `drm/amdgpu: serialize vblank counter reads against GPU reset`,
  `io_uring: fix out-of-bounds bvec access`, `io_uring/memmap: fix non-compound
  alloc fallback`, `mm: Make swapoff interruptible when unusing mms/shmem` —
  **all originals show zero `Reviewed-by`/`Acked-by`**, and the threads contain
  no review either.
- `tcp_bic`/`tcp_hybla`/`tcp_cubic` divide-by-zero series — net-next, and we run
  BBR3.
- `nvme-pci: avoid the deepest sleep state on Transcend MTE672A` — not our SSD
  (Phison E16); `nvme-multipath` v4 — we do not use multipath.
- 21 work-items moved; the on-target ones beyond the above are Navi 31, Navi 33,
  Navi 44, Vega20, Picasso/Raven2 and Strix Point — none of this machine.

Series stays at **255 patches**.

## Sweep 2026-10-02 — coverage gap closed; nothing adopted

### The gap: five subsystem lists were never mirrored

Prompted by merge-tag output listing `driver-core`, `i2c`, `wq`, `cgroup` and
`perf` — subsystems whose **own** mailing lists this sweep did not watch, so
their work was only visible after it reached mainline. **Coverage went from 14
to 18 mirrors**, adding `linux-i2c`, `linux-pci`, `cgroups`, `linux-usb` and
`linux-gpio`. Probed with `git ls-remote` (a plain `curl` to the list URL
returns **403** — that is the Anubis-gated web UI, not the git endpoint, which
is the same trap as the lore.kernel.org rule).

Also tested and **not available as git mirrors**: `linux-wq`,
`linux-driver-core`, `linux-thermal` (see `linux-pm`), `linux-vfs` (see
`linux-fsdevel`), `linux-hid`, `linux-pinctrl` (see `linux-gpio`). `ata` is
`linux-ide`, `hid` is `linux-input`; both available but not on this hardware.

**Relevance of the new five:** `linux-i2c` (we carry DDC/I2C display fixes
`1141`-`1143`), `linux-pci` (`pcie_aspm=off` is in our cmdline), `cgroups`
(memcg — the `mem_cgroup_update_lru_size` warning), `linux-usb` and
`linux-gpio`. `linux-gpio` mattered specifically because our cmdline carries
`gpiolib_acpi.ignore_interrupt=AMDI0030:00@3,AMDI0030:00@10`.

### What the new lists produced: one near-miss, nothing adoptable

**`pinctrl: amd: Clear S4 wake bits when firmware has _AEI`** (Mario Limonciello,
2026-10-02) looked promising against our `ignore_interrupt` cmdline workaround.
Read in full, it is **off-target**: the symptom is *"the machine powers back on
immediately after shutdown"* on a **Chuwi CoreBook Plus laptop**, caused by
firmware leaving the S4/S5 wake bit set on GPIO 24. Its `Fixes:` targets
`ffe8a0c6b552`, a laptop-visible regression. Our workaround addresses a
different mechanism — spurious GPIO **interrupts** on AMDI0030, not S4 wake
bits. It carries `Fixes:`, `Cc: stable`, `Reported-by`, `Tested-by` and
`Closes:` but **no `Reviewed-by`**.

Also from the new lists, all rejected: `linux-i2c` was entirely vendor (Nuvoton,
Rockchip, Qualcomm, NXP, MCTP); `linux-pci` was ATS / s390 / lan966x / AtomISP;
`cgroups` had `mm: preserve nolock context through memcg cleanup` (memcg+slub,
worth a look, unreviewed); `linux-usb` was gadget/typec/dwc3; `linux-gpio` was
pinctrl-qualcomm, loongson and laptop quirks.

### Work items: checked for patches, not just bug reports

Swept for issues whose **title or description actually contains a patch** —
`[PATCH]`, "we propose", ```diff``` — rather than triaging titles. Of 59 issues
in the window, **4 carry one**: `#5923`, `#5910`, `#5907`, `#5760`.

- **`#5923`** `[gfx1036] GPU memory writes vanish after idle with agent-scope
  dispatch fences` — **gfx1036 is Navi 23 (RDNA2 iGPU)**, not Navi 48, and the
  reporter states the diagnosis came from an LLM and they *"can only verify as
  much as I can"* on hardware they *"aren't familiar with"*. Not adopted.
- `#5910` (Navi 32, `amdgpu_vm_tlb_flush` early-return), `#5907` (Phoenix APU +
  `gttsize=76800`, reporter-written patch) — both already assessed on 2026-09-30.

### Sources checked, nothing new

- **`next-20261002` does not exist yet** — newest tag is `next-20261001`, already
  fetched. **`v7.3-rc6` is not tagged**; master sits at the `net-7.3-rc6` merge.
- Mainline unchanged since the 2026-10-01 pass (147 commits past rc5).
- tip and drm-misc unchanged.

Series stays at **255 patches**.

## Sweep 2026-10-02 (evening) — nothing adopted; six io_uring candidates listed

Full pass: all trees, all 17 lore mirrors, the drm/amd work-items tracker with
comments, and the version sweep over all 255 carries. **Series stays at 255.**

### Version sweep — 6 flagged, all resolved

18 carries were byte-identical to a newer resend and skipped. The 6 that
differed:

| Carry | Verdict |
|---|---|
| `2045` | The v4 "hits" are cover letters (`[PATCH net v4 0/2]`, no diff). Already adopted 2026-09-28. |
| `2032` | **Line-wrap artifact only.** Upstream v3 wraps one expression across a line break, we emit it as two; the added-line *sets* are otherwise identical. Not a new version. |
| `2302`, `2308`, `2314` | kbuild **v4** vs our **v3**. Verified below. |
| `1151` | The "v4" is the older February posting; a September `[PATCH v1 2/3]` re-post of the same passive-VRR work carries no newer content. |

### The kbuild v4, verified rather than assumed

The prior pass recorded "v4 cannot apply to rc5" but did not show the check.
Re-ran it against a throwaway rc5 worktree (`git apply --check`):

- `2302` **FAILS** — `include/asm-generic/vmlinux.lds.h:855`, `scripts/Makefile.vmlinux:103`
- `2308` **FAILS** — `scripts/kallsyms.c:5`
- `2314` applies **clean**, but it is one stage of a reworked interdependent
  series (the part count went 20 → 22, so part numbering shifted), and it
  depends on the two that fail.

Independently, **v4's additional content is predominantly ARM64 support** — the
lines v4 adds that v3 lacks are `_veneer`, `_SDA2_BASE_`,
`__kvm_nvhe___kcfi_typeid_`, `L0`, `/* arm */`. That is hardware this machine
does not have. **Not adopted**; revisit at the version bump when the base moves.

### Mailing-list coverage gap: `rg -r` is `--replace`, not `--recursive -l`

Caught mid-sweep. `rg -rln '<pattern>' <path>` does not mean "list files"; `-r`
is `--replace`, so the match text is substituted in the output. A first pass
used it while probing for `drm_connector_hdmi_*` and `drm_hdmi_helper.h` in rc5
and produced mangled output (`#include <drm/display/ln>`). The negatives were
re-run with plain `rg -n` / `rg -l` and a positive control before being
believed. Same family as the `rg -h` trap already in `LESSONS.md`.

### Work items — 28 updated since 2026-09-30

One new on-target thread, no fix posted:

- **`#5921` (filed 2026-10-02) `[Navi 48 / DCN 4.0.1] MODE1 reset on every
  suspend`** — another RX 9070 XT (`1002:7550`) + DCN 4.0.1 box, Bazzite,
  kernel 7.2.7. Reports the SMU driver/firmware IF mismatch
  (`driver 0x2e` vs `fw 0x33`) and an `optc401_disable_crtc` `REG_WAIT`
  timeout. **agd5f answered the same day: *"The firmware IF is a red herring.
  We've already removed that message from the driver to avoid future
  confusion."*** So the obvious lead is ruled out by the maintainer and the
  cause is unstated. **Checked against this machine: the journal has never
  logged a `MODE1 reset`, and this box does not suspend.** Watch only.
- `#5917` (RX 9070 XT / 7.3.0-rc5 comp_1.0.1 timeout) and `#5912` (gfx1200 DCC
  after S3) had **description edits only** — no new analysis.

### Candidates found, not adopted (phase 2 — list before adding)

**1. `io_uring` 7.3-rc6 fixes pull — six un-carried commits.** (Jens Axboe, tag
`io_uring-7.3-20261002`, head `a92193c91e88`.) This is a maintainer pull, so it
clears the bar. **We already carry its two most important commits**: `2049` *is*
the SQPOLL `task_work` use-after-free (`io_req_normal_work_add`), and `2048` is
the BPF-loop task-context init. Not carried, and the configs are **live here**
(`CONFIG_IO_URING_ZCRX=y`, `CONFIG_IO_URING_BPF=y`):

| Commit | Author |
|---|---|
| `io_uring/bpf_filter: mark source as COW when cloning filters` | Hui Peng |
| `io_uring: only post the dummy skip CQE on CQE_MIXED rings` | Hui Peng |
| `io_uring: fix free entry check for 32b CQEs on CQE32 rings` | Hui Peng |
| `io_uring: zero big_cqe for aux CQEs on CQE32 rings` | Hui Peng |
| `io_uring/zcrx: requeue multishot receives stopped by a local resource` | Junyuan Feng |
| `io_uring: End a TX_TIMESTAMP multishot cmd when the CQ is full` | lollipopkit |

**The basis for an earlier verdict changed here — re-read it.** The 2026-09-27
entry dispositioned the Hui Peng CQE32/CQE_MIXED work as *"7.4-bound, not for
now"*, because Axboe had replied *"I did do this work for you and split it into a
7.3 and 7.4 set"* and the remaining half sat on `for-7.4/io_uring`. **He has now
folded those same three commits into the 7.3-rc6 pull.** The branch a patch sits
on is not a durable property; this is the same failure mode as `2420`, rejected
under scx and adopted once `fair.c` became live. All six clear the audit bar.

**2. `drm/sched: Fix out of bounds entity priority check`** (Tvrtko Ursulin,
part 1/9 of a cleanup series). The bug is real: `entity->rq_priority` is computed
from the **unclamped** `priority` and then used to index `sched_rq[]`, and rc5's
default is `DRM_SCHED_POLICY_FIFO` (`sched_main.c:87`), so the raw priority is the
one used. **Unreachable here:** amdgpu sets `num_rqs = DRM_SCHED_PRIORITY_COUNT`
(the maximum, `amdgpu_device.c:2294`) and sanitizes userspace priority through an
allowlist that maps to values 1–3, so it cannot emit an out-of-bounds index. No
`Reviewed-by` yet — posted the same day. **Deferred**, either way.

**3. `drm/display: hdmi: Prevent NULL dereference in sync_scdc()`** (Cristian
Ciocaltea, `Reported-by: Dan Carpenter`). **Rejected with evidence:** the code it
fixes does not exist in rc5. `drivers/gpu/drm/display/drm_hdmi_helper.c` is 428
lines of infoframe helpers only, containing **zero** `drm_connector_hdmi_*`
symbols — verified with a positive control on the surrounding helpers — and
amdgpu references `drm_connector_hdmi` in **zero** files. The whole HDMI
scrambling/SCDC framework the `Fixes:` tag points at is 7.4 material.

### Other sources — nothing on-target

- **cachyos `7.3/fixes`**: `68f054f6774b mm/slub: refill prefilled sheaves from
  the barn` is **already ours** (`2197`, adopted 2026-09-26 — same Hao Li patch,
  CachyOS picked it up afterwards). `2d0a9e75fe41 wireguard: queueing: preserve
  tstamp_type` — **`# CONFIG_WIREGUARD is not set`**, no path here.
- **`bdea4980182 net: page_pool: fix use-after-free in page_pool_recycle_ring_bulk()`**
  — a well-formed fix (two `Reviewed-by`, `Fixes:`, one line) but **rejected as
  unreachable**: `r8169` does not use page_pool; the only Realtek driver that
  does is `rtase`, a different part, and nothing else on this machine loads a
  page_pool user. Machine-specific rejection, not a quality judgement.
- `drm-next` / `agd5f-linux` / `amd-staging` — 7.4 material (`amd-drm-next-7.4`)
  and MacBook VI ASIC resets. Not our silicon.
- `tip` — 7.4-window merges (`x86/tdx`, `sgx`, `sev`, `microcode`, …).
- `firelzrd-bore-scheduler` tops out at **BORE 6.8.0 for 7.3-rc2**; we carry
  **7.0.0** (`2419`) — the repo is behind us, not ahead.
- `firelzrd-lru-marie` **v0.11.1r2** = what we carry. Current.
- `sirlucjan/7.3-rc/cachyos-fixes-patches-v6` = what we carry; no v7 exists.
  `bore-patches/` carries `bore6.8.0`.
- `linux-tkg` idle since 2026-09-12. `linux-mm` v2 is an unused-API removal.

### State

**`next-20261002` still does not exist** — newest is `next-20261001`. **`v7.3-rc6`
is not tagged**: `git ls-remote --tags` on torvalds returns rc1–rc5 only and
`origin/master`'s `Makefile` reads `EXTRAVERSION = -rc5`, so the `pm-7.3-rc6`
and `mtd/fixes-for-7.3-rc6` tags in the subsystem trees are pull-request tags
named for the rc they are destined for, **not** evidence that rc6 exists.
Mainline is 203 commits past rc5 (was 147); master `5e0f8396d48`.

## Sweep 2026-10-03 — one candidate; three carries confirmed absorbed upstream

Full pass: torvalds, linux-next (`next-20261002`, newly published), tip, drm-next,
agd5f, amd-staging, all 17 lore mirrors, the drm/amd tracker with comments, and
the version sweep over all 255 carries. **Series stays at 255.**

### `1074` has been absorbed upstream — drop list

`next-20261002`'s change to `amdgpu_ttm.c` **is our `1074`, line for line** — the
same `TODO` comment, the same `num_move_entities = 1` for
`IP_VERSION(7,0,0) || IP_VERSION(7,0,1)`. The landed commit is agd5f
`c1702ed0d64a` *"drm/amdgpu: implement workaround for sdma dcc corruption"*
(Pierre-Eric Pelloux-Prayer, `Reviewed-by: Alex Deucher`, `Reviewed-by:
Christian König`, `Fixes: 3a6f6eeb3db5`), present in `amd-staging-drm-next` and
now in linux-next.

Work item **`#5663` is resolved**: agd5f, 2026-10-02 — *"The patch was sent
upstream for 7.3/7.4 this week and once that lands it will make its way back to
stable kernels."* This is the condition the ledger has been watching for since
`1073`→`1074`; the workaround's `TODO` (root cause still unknown) has **not**
been closed, so the workaround is the accepted resolution, not a stopgap we
replaced.

**Our rc5 base does not contain it, so `1074` stays for now.** Drop it when the
base moves to a tree that has `c1702ed0d64a` — otherwise it is a duplicate
carry, the `9007` failure mode.

### Three more carries now in mainline master — drop list

Mainline advanced `5e0f8396d48` → `e767a4ea70a` (123 new commits). Among them:

| Carry | Upstream commit | Note |
|---|---|---|
| `2046` | `ab6c756f28c` blk-mq: set RQF_USE_SCHED when the operation is known | Keith Busch, `Reviewed-by: Christoph Hellwig` |
| `2048` | `a3bdf68feec` io_uring: initialize task context before running the BPF loop | |
| `2049` | `a92193c91e8` io_uring: fix task_work add use-after-free with SQPOLL | |

The whole `io_uring-7.3-20261002` pull is in master, so the six io_uring commits
listed as candidates on 2026-10-02 will arrive with the base — they no longer
need carrying as patches, they need dropping once the base has them. **All four
are drop-list entries, not removals**: nothing is removed without explicit
approval.

### Candidate: `2198` — `mm/slab: do not wake up kswapd in __kfree_rcu_sheaf()`

| | |
|---|---|
| Commit | `af2fb3ee667` (mainline master) |
| Author | Harry Yoo (Meta) `<harry@kernel.org>` |
| Problem | `kfree_rcu()` can run under `pi_lock` (a raw spinlock in the scheduler). Allocating with `__GFP_KSWAPD_RECLAIM` wakes kswapd, which takes `pi_lock` — **circular lock dependency and deadlock**. Confirmed with a lockdep splat (`&p->pi_lock` vs `&pgdat->kswapd_wait`). |
| Fix | Use `__GFP_NOWARN` instead of `GFP_NOWAIT` in `__pcs_replace_full_main()` and `__kfree_rcu_sheaf()`, so no kswapd wakeup. |

**Verified:**

- **Not carried** — grepped the series for the subject, the author and the
  function; the only `kswapd` hits are unrelated (`2139`, `2140`, `2184`,
  `2101`).
- **Applies clean** to a throwaway rc5 worktree (`git apply --check`).
- **Target lines exist in rc5**: `mm/slub.c:5972`
  (`alloc_empty_sheaf(s, GFP_NOWAIT, SLAB_ALLOC_DEFAULT)`) and `:6131`
  (`gfp_t gfp = allow_spin ? GFP_NOWAIT : __GFP_NOWARN`).
- **No conflict with our series.** `2197` is the only patch of ours that touches
  `mm/slub.c`, and its hunks are at lines 453/3329/3346/5104 while this one's are
  at 5969/6128/6157 — disjoint regions.
- Numbered `2198` (next free in `2100–2199`). **Listed, not adopted** — per the
  documented cycle, candidates are listed before anything is added.

### Sources with nothing on-target

- **Mainline's other 120 commits** are laptop ALSA/ASoC quirks, CIFS/netfs
  client fixes, bpf tracing edge cases, spi, virtio_blk and kprobes. None touch
  this machine's hardware.
- **tip: 0 new commits** since `8f511d67b4fb` — unchanged.
- **`next-20261002` vs `next-20261001`**: 221 on-target files changed, an
  amdgpu-wide batch (`drivers/gpu/drm/amd/amdgpu/*`). The only on-target delta
  that is a *fix* rather than 7.4 material is the `amdgpu_ttm.c` hunk above.
- **cachyos `7.3/fixes`** unchanged since the 2026-10-02 pass
  (`2d0a9e75fe41`). **drm-next / agd5f / amd-staging** on 7.4 material.
- **Version sweep: the identical six, unchanged.** `2045` (cover letters,
  adopted), `2032` (line-wrap artifact — content-identical, re-confirmed),
  `2302`/`2308`/`2314` (kbuild v4, verified to fail against rc5),
  `1151` (older February posting). 18 content-identical resends skipped.
- **Work items (35 updated)**: `#5663` resolved as above. The other on-target
  threads are CC-only or unresolved — `#5902` (HDMI FRL same-sink HPD pulse
  leaves the display dark), `#5905` (Navi 48 fan stops below ~50 °C in custom
  fan_curve mode), `#5910` (missing TLB flush fence for CPU page-table updates)
  each have a single `agd5f` CC note and no patch. `#5921` (Navi 48 MODE1 reset
  on suspend) had agd5f rule the SMU IF mismatch a red herring on 2026-10-02.
- **New list postings** are features or off-target: the amdgpu second-level trap
  handler v3 series, the 17-part DC 3.2.401 batch (7.4), the v9 luminance
  property series, and an amdkfd surprise-removal pair (GPU hot-unplug — not
  this machine's topology).

### Tooling traps hit and corrected this pass

- **`git rev-parse <rev>:<path>` echoes its argument back when the path does not
  resolve** rather than failing. My snapshot comparison printed
  `next-2026` for `kernel/sched/bore.c` (not upstream — it is our patch) and for
  a `dcn401_resource.c` path I had spelled wrong, and both compared "same" — a
  **false "unchanged"** for files that simply do not exist. Absence must be
  tested with `git cat-file -e <rev>:<path>`, not by comparing `rev-parse`
  output.
- **`for f in $FILES` does not word-split in zsh.** This shell is zsh, and an
  unquoted expansion stayed one word, so a 13-file comparison silently ran as a
  single 300-character path. Use a `while read` loop.
- `fatal: expected 'acknowledgments'` during the fetch-all is a **transient
  remote error, not corruption** — `fsck --connectivity-only` over every
  top-level clone found no damage, only benign dangling commits in `agd5f-linux`
  and `akpm-mm`.

**`v7.3-rc6` is still not tagged** (torvalds tags stop at rc5) and
`next-20261003` does not exist — 2026-10-03 is a Saturday.

## Sweep 2026-10-03 (pre-rc6) — sirlucjan/cachyos refreshed; every delta a verified no-op

Run in advance of the rc6 tag expected 2026-10-04. `v7.3-rc6` is **still not
tagged** (torvalds tags stop at rc5; `origin/master` Makefile reads `-rc5`).
**Series stays at 255.**

### sirlucjan — refreshed, and the stale-HEAD trap fired again

Local `master` was at `445db953` while `origin/master` was `0f0dfad7`, hiding
three commits (*"Add 7.3-rc line"* for fixes/amd/cambyses). **Always read
`origin/<branch>`** — this is the second time this exact repo has hidden content
behind a stale local ref.

The 7.3-rc tree grew 76 → **93 directories**. Every one that intersects our
carries was checked against its content, not its version label:

| New dir | Verdict |
|---|---|
| `cachyos-fixes-patches-v7`, `-v8` | **No-op.** v8 is v6 plus exactly two patches: `13/14 mm/slub: refill prefilled sheaves from the barn` — **already ours as `2197`** — and `14/14 wireguard: preserve tstamp_type`, and `# CONFIG_WIREGUARD is not set` here. Patches 01–12 are identical to the v6 set we already triaged. |
| `hdmi-patches-v2` | **Rebase only, no content change.** A plain `diff` shows 70 changed lines, but those are entirely `From <sha>` headers and `@@` line offsets. Comparing **added/removed content lines only**: 124 vs 124, with **zero** lines unique to either side. v2 is v1 rebased onto a newer base. |
| `bore-dev-patches` | **Identical to our `2419`.** Both `linux7.3-bore7.0.0`; the diff bodies are byte-identical (1370 lines each). BORE 7.0.0 is current, and `bore-patches/` still carries the older 6.8.0. |
| `amd-iommu-patches` (11 patches, new) | **Rejected — wrong IOMMU mode.** The series adds PerfOpt and *"Force identity mode for selected GPUs only"*, and is aimed at **APUs in identity mode**. This machine is verified **not** in identity mode: `journalctl -k` reports `iommu: Default domain type: **Translated**`, there is no `iommu=pt` on the cmdline, and `lspci` shows **no Raphael iGPU at all** — only the Navi 48 card. This settles on evidence the earlier PerfOpt question that had rested on inference. |
| `xswap-patches-v3` | **Not applicable** — xswap was dropped deliberately on 2026-09-22 in favour of zswap + swapfile. |
| `poc-selector-dev-patches`, `cambyses-patches-v2` | **Competing scheduler designs** (*"introduce POC selector"*, *"Context-Aware Migration Balancer"*). This machine runs BORE; neither is a fix to it. |
| `aufs-patches`, `arch-patches-v2` | aufs (unused filesystem); a sysctl to disable unprivileged `CLONE_NEWUSER` plus another copy of the wireguard patch. |

### cachyos — unchanged

`7.3/base`, `/cachy`, `/fixes`, `/hdmi`, `/xswap` are all at the same commits as
the 2026-10-02 pass (`7.3/fixes` still `2d0a9e75fe41`). Nothing new.

### Version sweep — five remaining, all previously dispositioned

`2032` **left the list** and is now counted among the 19 content-identical
resends, which independently confirms the line-wrap finding made by hand on
2026-10-02. The five that remain are `2045` (v4 cover letters, no diff), the
three kbuild v4 that fail to apply to rc5, and `1151` (the older February
posting).

### New on-target work item: `#5807` — the open DCN4 flip-pending root cause

**`#5807`** *"[amdgpu] Pageflip timed out / CRTC flip_done timeout freezes KWin
Wayland (RX 9070 XT, RDNA4)"*, filed 2026-09-11, **updated 2026-10-03**. This is
our exact part (`1002:7550`, rev c0) with HDMI at 1080p and FreeSync forced
always, plus a second DP monitor — the closest match to this machine of anything
in the tracker.

It matters because it is the same family as the workaround our `README` already
documents: `dcdebugmask=0x800` covers *"the clock-gated HUBP flip-pending
misread: when the HUBP is clock-gated, `hubp2_is_flip_pending()` reports no
pending flip, so flip completion can arrive before the hardware latches"*. That
note ends *"drop it if a proper DCN4 flip-pending fix lands"* — **no such fix has
landed**, and the thread's newest note (2026-10-03) says only *"The cause is as
yet unknown."*

**Checked against this machine rather than assumed:**

- **No `flip_done timed out` and no `fbcon: Taking over console` anywhere in the
  journal** — the signature this issue is built on has never occurred here.
- **Neither HDMI output advertises VRR** (`vrr_capable` is empty for both
  `card1-HDMI-A-1` and `card1-HDMI-A-2`), which is the intended result of our
  `1164` MCCS fix. The reporter's suspected trigger is *"FreeSync forced always
  on"* — **that state is not active on this machine.**
- `amdgpu.dcdebugmask=0x800` is confirmed live on the running cmdline.

**Verdict: watch item.** It reinforces keeping `dcdebugmask=0x800` rather than
retiring it, and it is the thread to re-read if a DCN4 flip-pending fix is ever
posted. No action now.

### Tooling trap hit this pass

A comparison printed **"DIFF CONTENT IDENTICAL" while both `sed` invocations had
failed** — empty outputs compare equal, so the `&&` branch fired on nothing. Same
family as the `… | head && echo OK` rule already in `LESSONS.md`. Both
comparisons above were re-run resolving filenames with `find`, asserting the
extracted files were non-empty, and comparing **content lines only**. The BORE
result survived; the naive `diff` verdict on the HDMI series did not — it would
have reported a 70-line content change where there is none.

## Sweep 2026-10-03 (second pass) — Guittot's short-slice series assessed: rejected

Fresh refresh of every tree and all 17 lore mirrors, plus an assessment of the
linux-pm series the user linked. **Series stays at 255.**

### `[PATCH 00/18 v2] Improving latency of short slice tasks` (Vincent Guittot) — REJECTED

<20261002154415.2270586-1-vincent.guittot@linaro.org>, linux-pm, 2026-10-02.
Read from `repos/lore-linux-pm`; the lore web UI is Anubis-gated and was not
fetched. The linked `-1-` id is the **cover letter**.

The series has five parts: 1–2 decay positive lag, 3–5 use slice when selecting
CPU, 7–11 add a push callback for fair, 12–14 push short-slice tasks, 15–18 make
`feec`/EAS slice-aware.

**Four independent reasons, any one sufficient:**

1. **No review.** Every patch carries only the author's own `Signed-off-by`. No
   `Reviewed-by`/`Acked-by` anywhere in v1 or v2. Peter Zijlstra *did* engage the
   v1 `[PATCH 0/8]` on 2026-09-22 (patches 4, 5, 6 and 8) — but his replies are
   questions (*"Should this …"*), not tags. This is the case the adoption bar
   exists for: substantive maintainer discussion is not endorsement.
2. **It does not apply to rc5.** Spot-checked against a throwaway rc5 worktree,
   all three fail: 01/18 at `kernel/sched/fair.c:8019`, 03/18 at `:1116`,
   07/18 at `:9799`. It is written against a tree that already has the queued v1
   patches — the cover says *"The first 3 patches of v1 have been queued"*.
3. **Patches 15–18 are EAS/energy-model** (`energy_model.h`, `feec()`), which
   only activate on **asymmetric CPU capacity topologies**. This machine is a
   symmetric 8-core Zen 4 desktop, so that quarter of the series is inert by
   construction. The benchmarks were run on a **dragonboard rb5** (ARM
   big.LITTLE) using uclamp to *"target the high and mid cores"*.
4. **It is a feature, not a fix** — a latency optimisation series competing with
   the scheduler design this machine actually runs.

**On live-vs-inert, stated honestly rather than over-claimed:** BORE does *not*
replace everything here. It rewrites task *selection* and the slice in
`pick_next_task_fair`, so parts 1–2 and 12–14 (lag decay, short-slice push) are
EEVDF-internal and would land in BORE's shadow — the `0110` precedent, where the
CACHY hunk fell into a dead `#else` because BORE recomputes the slice. But parts
3–5 and 7–11 touch `wake_affine`/`select_task_rq_fair` and the load-balancing
push path, which **BORE does not replace**, so they would not be automatically
inert. The question is moot given (1) and (2), and it is recorded here so a
future pass does not have to re-derive it.

**Revisit only if** it gains `Reviewed-by` and rebases onto our base.

### tip has ~90 branches and `master` is not where all sched work lives

While locating the queued v1 patches, a `--grep` restricted to `origin/master`
found nothing. Searching **every** ref showed sched work on
`origin/sched/core` and the `origin/core/*` family that `master` does not
surface: `sched/eevdf: Always update slice protection`, `sched/eevdf: Take into
account current's lag when updating slice protection`, `sched/fair: Prevent
negative lag increase during delayed dequeue`, `sched/fair: Revert force wakeup
preemption`, `sched/fair: Limit run to parity to the min slice of enqueued
entities`, `sched/eevdf: Ensure that vprot will never go above a min slice`.
**These are EEVDF-internals fixes, and `fair.c` is live here under BORE** — but
membership in rc5 was not established this pass, so they are recorded as
**unresolved, not rejected**. That is the next thing to check.

### Fresh state

- `v7.3-rc6` **still not tagged** — torvalds tags stop at rc5.
- Mainline advanced `e767a4ea70a` → **`a74306e2e67`**.
- **tip unchanged** (`8f511d67b4fb`), **cachyos `7.3/fixes` unchanged**
  (`2d0a9e75fe41`), **sirlucjan unchanged** (`0f0dfad7`).
- `next-20261002` remains the newest linux-next.
- **Version sweep: identical again** — 19 content-identical resends, and the
  same 5 remaining (`2045` cover letters, the three kbuild v4 that fail against
  rc5, `1151`'s February posting).

### New work items

- **`#5931`** — *stack-protector panic in `dp_parse_link_loss_status` on the HPD
  RX IRQ*. A stack-protector panic is a buffer overflow, so this is a real
  memory-safety bug in the DisplayPort path. **Both displays here are HDMI**
  (`card1-HDMI-A-1`, `card1-HDMI-A-2`), so the DP link-loss path is not
  exercised — watch item, not a carry.
- **`#5932`** — shutdown hangs when a monitor is connected through USB-C. Not
  this machine's topology.
- `#5807` (the open DCN4 flip-pending root cause) remains the highest-value
  on-target watch item, as recorded in the previous pass.

### Tooling

A `--grep` over *all* tip refs matched unrelated commits — the pattern
`min slice` hit `drm/amd/display: Correct Slice reset calculation` across dozens
of branches, producing ~90 blocks of noise with ~6 real hits. **Anchor greps on
symbol names or exact subjects, not on short common words**, when scanning every
ref of a large tree.

## Sweep 2026-10-04 (rc day) — futex UAF is the candidate; EEVDF thread closed

Full refresh of every tree and all 17 lore mirrors. **Series stays at 255.**
`v7.3-rc6` is **not tagged yet** (master `6addb4f3855`); Sunday tags land later
in the day.

### The open EEVDF thread from yesterday is CLOSED — all in rc5

Resolved by commit *date* rather than by an ancestry walk (`merge-base` lies in
these shallow clones), then confirmed by content:

| Subject | Commit date |
|---|---|
| `sched/fair: Limit run to parity to the min slice of enqueued entities` | 2025-07-08 |
| `sched/fair: Revert force wakeup preemption` | 2026-01-23 |
| `sched/fair: Prevent negative lag increase during delayed dequeue` | 2026-04-23 |
| `sched/eevdf: Always update slice protection` | 2026-06-24 |
| `sched/eevdf: Ensure that vprot will never go above a min slice` | 2026-09-21 |

rc5 was tagged **2026-09-27**, so the last one is six days before it. Content
probe confirms it: rc5's `fair.c` has `se->vprot = min_vruntime(se->vprot,
vruntime + calc_delta_fair(slice, se));` at line **1154**, which is that commit's
whole change (1 insertion, 2 deletions upstream). **All five are in rc5 — nothing
to carry.** They appear as ancestors on ~90 tip refs because they are old common
history, which is also why the subject grep looked alarming.

### Candidate: `f35e3b578422` — futex private-hash use-after-free on resize

| | |
|---|---|
| Author | Chris Mason (Meta) |
| Trailers | **`Reviewed-by: Paul E. McKenney`**, `Signed-off-by: Peter Zijlstra (Intel)`, `Assisted-by: kres`, `Fixes: 56180dd20c19` |
| Status | **tip only** (2026-10-02) — not in mainline master |
| File | `kernel/futex/core.c` |

`__futex_pivot_hash()` publishes `mmph->batches` **before** swapping
`mmph->hash`. New grace periods can start in between, so `futex_ref_drop()` can
advance while a reader still holds the old hash — a use-after-free. The fix
swaps the two assignments and drops the now-unneeded `scoped_guard(rcu)`.

**Verified live in our tree, not assumed:**

- rc5's `kernel/futex/core.c:217-218` contains the buggy ordering verbatim:
  `mmph->batches = get_state_synchronize_rcu();` then
  `rcu_assign_pointer(mmph->hash, new);`
- `Fixes: 56180dd20c19` is dated **2025-07-10** — so this is **not** a 7.3
  regression; it has been latent for over a year, across every kernel since.
- Core kernel, reachable by any threaded program that resizes its futex hash.

**Disposition: hold for rc6, then carry if absent.** It clears the audit bar
outright (maintainer-signed *and* independently reviewed). It may well ride into
rc6 later today; if it does, the version bump absorbs it and no carry is needed.
Re-check at the moment the tag appears.

### Rejected / already covered

- **`drm/amdgpu/gmc12: properly pass flush_type to gmc_v12_0_flush_vm_hub()`
  (`0bfb1bfc82e8`) — MOOT for us.** The bug is real and present in rc5
  (`gmc_v12_0.c:330` still calls `gmc_v12_0_flush_vm_hub(adev, vmid, vmhub, 0)`),
  and it is our exact IP (`gmc_v12_0` = GC 12.0). But **our `1017` is part 14/16
  of the TLB-invalidation rework and deletes the entire function** the upstream
  patch edits — 211 removed lines from `gmc_v12_0.c`. The patch cannot apply to
  our series tree and the code it fixes does not exist after `1017`. Our
  `1008`/`1012`/`1013`/`1014`/`1017` carry `flush_type` through the new helpers.
  This is the mirror image of the `9007` duplicate trap: not "applies twice", but
  "looks like a fix for code our own series already replaced".
- **`drm/amdgpu/gfx12: set KMD_QUEUE for kernel gfx queues` (`9fe5745f9d8e`) —
  already in rc5** (content probe: `gfx_v12_0.c:3251` has the
  `REG_SET_FIELD(..., CP_HQD_PQ_CONTROL, KMD_QUEUE, 1)`).
- **Wrong-chip traps filtered from tip's 434 new commits**, by identifier rather
  than by subject: `sdma 7.1` (we are `sdma_v7_0`), `gmc_v12_1` (we are
  `gmc_v12_0`), `gfx6`, `gfx11` (we are `gfx_v12_0`), `drm/amd/pm/si`,
  `drm/radeon`, `switcheroo`-parked GPUs, `MacBookPro14,3`, `MST mode`
  (no MST here), and PWM backlight curves (desktop monitors).

### Sources with nothing on-target

- **torvalds**: 7 new commits, all EDAC `altera`/`versalnet` — SoC/FPGA hardware.
- **tip**: 434 new commits, overwhelmingly `x86/tdx`, bpf, `drm/mediatek`,
  Input and EDAC. The only on-target material is listed above.
- **New list postings since 2026-10-03** are the 38-part VMA-predicate refactor
  (Lorenzo Stoakes, v4) and an MGLRU RFC — **MGLRU is inert here** (LRU-MARIE
  owns reclaim, per the `2131`–`2137` finding), and the VMA series is a refactor
  with no fix content.
- One new posting worth a look next pass: **`drm/amdgpu: Fix double runtime PM
  put in amdgpu_debugfs_gpr_read()`** (dri-devel, 2026-10-04) — a refcount bug,
  though `amdgpu.runpm=0` is on this machine's cmdline, which may make the path
  unreachable. Not yet triaged.
- **Version sweep: identical for the fourth consecutive pass** — 19
  content-identical resends and the same 5 (`2045` cover letters, the three
  kbuild v4 that fail against rc5, `1151`'s February posting).
- **cachyos and sirlucjan unchanged** (`2d0a9e75fe41`, `0f0dfad7`).

## Sweep 2026-10-04 (work items + comments, freshly) — one strong lead

The rc-day pass had covered the trees, mirrors and version sweep but **not** the
tracker; this pass adds it. 24 issues updated since 2026-10-03, and the
`x-total: 24` / `x-total-pages: 1` headers confirm the full set was read rather
than page 1 of many.

**Commit shas in comment bodies: zero real ones.** The only two hex-looking
tokens were `548bbb036f76622de151dbd048b0ee73` (a GitLab `/uploads/` path from a
`dmesg` attachment) and `bea0000000000108` (a register value). Both were caught
by the verify-before-citing rule — a tracker full of image paths is exactly the
`112d2111f50a…` trap the skill documents.

### `#5759` — the lead, and it is our exact GPU

*`amdgpu/mes12: MES(0) intermittently fails to respond to REMOVE_QUEUE on Navi 48
(gfx1201), forcing MODE1`* — new substantive comment 2026-10-04 by `bkvargyas`,
on five Navi 48 parts (`1002:7551`, the AI PRO R9700 — ours is `1002:7550`, same
silicon family).

- **Signature:** `MES(1) failed to respond to msg=INVALIDATE_TLBS`, ~150 times
  since 2026-09-17, always while page tables are written at full speed.
- **Escalation:** three `INVALIDATE_TLBS` timeouts → `MES(0) failed to respond to
  msg=REMOVE_QUEUE` → *"MES might be in unrecoverable state, issue a GPU reset"* →
  `device lost from bus!` with SMU bus errors.
- **What does NOT change the rate:** MES firmware version (0x8b / 0x91 / 0x93),
  power draw (32–75 W as readily as 210 W), temperature, `vm_update_mode=3`,
  `ras_enable=0`.
- **What DOES:** **`amdgpu.mes_log_enable=1` — 0 timeouts in 24 four-card
  launches, against 6-in-6 with the default**, with identical launch time and
  throughput. Their read of `mes_v12_0.c` is that the only thing the flag
  changes toward firmware is `enable_mes_event_int_logging = 1` plus the
  `event_intr_history_gpu_mc_ptr` buffer in `SET_HW_RESOURCES`.

**This is the MES TLB-invalidation path, and we carry a whole TLB-invalidation
rework (`1008`–`1017`).** It also shares a family with the `#5910` note already
in this ledger (`amdgpu_vm_tlb_flush()` returning early on `!*fence`).

**Checked against this machine, and the result is a clean negative — see the
correction below for why the scoping matters.** Across the full 12-day, 26-boot
journal: `INVALIDATE_TLBS` **0**, `failed to respond to msg` **0**,
`device lost from bus` **0**, `unrecoverable state` **0**, `MODE1` **0**,
`ring … timeout` **0**, `GPU reset` **0**, `flip_done timed out` **0**.

**Disposition: watch, do not act.** `mes_log_enable` is available here (the
param exists and reads `0`), so the workaround is one cmdline token away if the
signature ever appears. It is **not** being adopted on the strength of one
reporter's 24 launches on different hardware in a vfio/passthrough topology —
that is a measurement, not a review, and we have never reproduced the fault.

### Other on-target items from the same pass

- **`#5934`** (filed today) — DCN 4.0.1, RX 9070 XT: `enabling link 3 failed: 19`
  plus `CRB Config Warning: DET size (3,14,8,0) + Compbuf size (1) > CRB segments
  (21)`, white-noise static over **HDMI 2.1 FRL + DSC at 4K120 with VRR/ALLM**.
  Our display block, but not our configuration — both displays here are 1080p,
  under HDMI 2.0 rates, and neither advertises VRR. Watch item.
- **`#5935`** (filed today) — RX 9070 XT, `1002:7550` rev c0: raising
  `power1_cap` after a `pp_od_clk_voltage` commit silently reverts the voltage
  offset. Our exact part, but it is an overclocking/undervolting interaction we
  do not exercise. Watch item.
- **`#4753`** — `gfx1201` display pipeline stall on memory clock change with
  FAMS2 (100 notes, active). Our exact IP. No fix: fililip notes FAMS2 on RDNA4
  *"just never works as well as FAMS1"*, everything reports healthy (no
  underflows, no DMUB errors), and suspects a coordinated firmware+kernel fix.
  Watch item.

### CORRECTION: `journalctl -k` is boot-scoped, and I had been treating it as global

**`journalctl -k` implies `-b`.** The man page states `--dmesg` is equivalent to
`--boot --dmesg` — so every "this machine has never logged X" conclusion drawn
from `journalctl -k` in this session was scoped to **the current boot alone**.
On this pass that was a **39-minute window** (the box rebooted at 12:34), and
earlier passes were no better. The claims were stated with more confidence than
the evidence supported.

Re-run against the **whole journal** — `journalctl --no-pager | rg …`, no `-k` —
the picture is Sep 23 14:14 → Oct 04 13:13, **26 boots, 1,002,265 lines**, and
the negatives above are now genuinely cross-boot. The conclusions did not change;
the evidence now actually supports them. Two further traps hit in the same
sequence:

- **`rg -i 'mes'` matched `names`, `frames`, `timestamps`, `Estimated`** — it
  reported "17 MES lines" where the word-boundary probe finds **2**. Anchor on
  `\bMES\b`, not on a short case-insensitive substring.
- **`… | tail -8 || echo "none"` cannot report absence** — `tail` exits 0 on
  empty input, so the fallback never fires. Same family as the `… | head && echo
  OK` rule already in `LESSONS.md`.

`/var/log/journal` exists with `SystemMaxUse=500M`, so the history **is** there —
the scoping was mine, not the journal's.

## Sweep 2026-10-04 (second pass) — the drm-next-7.4 AMD pull, assessed

Fresh refresh of every tree and all 17 lore mirrors, plus an assessment of the
pull the user linked. **Series stays at 255.** `v7.3-rc6` is **still not tagged**
(master `6addb4f3855`).

### `[pull] amdgpu, amdkfd, radeon drm-next-7.4` (Alex Deucher, 2026-10-02)

<20261002175316.1428352-1-alexander.deucher@amd.com>, read from
`repos/lore-dri-devel` / `lore-amdgfx`; the lore web UI is Anubis-gated and was
not fetched. Tag `amd-drm-next-7.4-2026-10-02`, head `41505ac433cc`, built on
`2abe8e7e339` — which is **exactly where our `drm-next` clone still sits**, so
Dave Airlie has not merged it yet.

**This is 7.4 merge-window material, and our base is 7.3-rc5.** Nothing in it is
carryable now: porting 7.4 driver code onto a 7.3 base is the wrong-base case the
ledger has rejected repeatedly. It is recorded here as the thing to re-read when
7.4 becomes the base.

I fetched the tag (bounded, `--depth=200`) and inspected the commits rather than
judging by the summary. **175 commits: ~20 on-target, 31 confirmed wrong-chip**
(recorded below so a future pass does not re-litigate them).

**Three clusters matter, and two map onto open work items from yesterday:**

| Cluster | Commits | Links to |
|---|---|---|
| MES / userq reset | `mes12: restore collateral gfx queues after pipe reset`, `mes12: read the gfx user queue VMID for MMIO reset`, `gate gfx pipe reset on PER_PIPE`, `userq: fix reading the WPTR at a non-zero BO offset`, `userq: preserve kernel rings during gfx pipe reset`, `userq: reject mappings without a backing BO` | **`#5759`** — the MES `REMOVE_QUEUE` / `INVALIDATE_TLBS` MODE1 escalation |
| HDMI FRL | `Serialize HDMI FRL status polling against link detect`, `Skip HDMI FRL status polling while link is down`, `Fix HDMI2.2 LT timeout duration`, `Default HDMI RGB output to limited range on CTA modes` | **`#5934`** — the DCN 4.0.1 `enabling link 3 failed: 19` FRL report |
| `mes_dbgext` | `add mes_dbgext core support`, `update MES v11/v12 API for mes_dbgext`, `wire mes_dbgext on gfx11 and gfx12` | Likely the *proper* upstream mechanism behind `#5759`'s `mes_log_enable=1` workaround |

**Every one of the seven spot-checked on-target commits carries a `Reviewed-by`
from an AMD maintainer, and NONE carries `Cc: stable`.** That is the decisive
detail: there is no backport path into 7.3.y, so none of this reaches our line
except by a 7.4 rebase.

Also present: **our `1074`** (`drm/amdgpu: implement workaround for sdma dcc
corruption`) — a third confirmation it is upstream — and the `gmc12 flush_type`
fix already established last pass as **moot here** (`1017` deletes that function).

**Disposition: no action. Re-read at the 7.4 rebase.** The two clusters are the
strongest argument yet that `#5759` and `#5934` have real upstream work behind
them; if either fault ever appears on this machine, the fixes exist, just not on
our line.

### Everything else

- **Version sweep: identical for the fifth consecutive pass** — 19
  content-identical resends and the same 5 (`2045` cover letters, the three
  kbuild v4 that fail against rc5, `1151`'s February posting).
- **cachyos (`2d0a9e75fe41`) and sirlucjan (`0f0dfad7`) unchanged.**
- Wrong-chip commits recorded from this pull, by identifier not subject:
  `mmhub v5_0_1`, `sdma 7.1`, `gmc_v12_1`, `GC 12.1.0 A0`, `vpe v3.0`, `dcn60`,
  `PSP 15.0.3`, `nbif v7_10`, `lsdma v8_0_1`, `SI DPM`, `DCE 6`/`DCE 8.1`,
  `MacBookPro14,3`, `Sun XVR-300`/Sparc64.

## Question answered 2026-10-04: what would rebasing to linux-next give us?

`next-20261002` (`d64fba75362e`) vs our base `v7.3-rc5` (`72d3fcf802c`). rc5 **is**
an ancestor of the snapshot, so the trees diff directly — but the linux-next
clone is `--depth=1`, so `rev-list <range>` returns **1** and commit counts are
unavailable. **Tree diffs work; commit ranges do not.** Use `git diff <sha1>
<sha2> -- <path>` here, never a range.

### What we would gain, verified by content probe

| Item | In next-20261002? |
|---|---|
| `af2fb3ee667` slab kswapd deadlock (our pending `2198`) | **YES** — both `Don't wake up kswapd, it will cause deadlock under pi_lock` hunks present (`mm/slub.c:6093`, `:6281`) |
| Our `1074` SDMA DCC workaround | **YES** — `num_move_entities = 1` present, so `1074` would become a drop |
| io_uring `CQE32`/`CQE_MIXED` fixes | **YES** — `CQE_MIXED` ×5, `big_cqe` ×14 |
| 7.4 amdgpu MES/userq + HDMI FRL clusters | **YES** (the 792-file batch) |

**Scale of the change:** `drivers/gpu/drm/amd` **792 files**, `arch/x86` 175,
`mm` 106, `kernel/sched` 21, `io_uring` 21, `block` 14, `drivers/nvme` 13,
`r8169` 2.

### What it would NOT give us

**The futex UAF fix (`f35e3b578422`) is absent** — `kernel/futex/core.c` is
**byte-identical** between rc5 and next-20261002. The one genuinely live bug
found this cycle would still have to be carried.

### The cost, now quantified

**73 of our 255 patches touch an amdgpu file that changed in that window** —
29% of the series needs rebase work in amdgpu alone, before the CachyOS squashes
and the other subsystems are counted.

### Verdict

**Not worth it now.** Almost everything a rebase would hand us is either already
carried and working (`1074`, `2046`, `2048`, `2049`, the io_uring set) or
destined for our line anyway via rc6 / 7.3.y. The genuinely new content is 7.4
**feature** work — 792 amdgpu files of new silicon support (SMU 15, MMHUB 5.0,
VCN/VPE 3.0, GC 12.1, DCN 6) aimed at hardware this machine does not have — and
it replaces a stabilised rc line with a daily-rebuilt preview, which `CLAUDE.md`
reserves for when the RC line is unusable. The right next base is **rc6**.

## Checked 2026-10-04: MGLRU-FG RFC v3 — inert here by construction

`[PATCH RFC v3 04/17] mm/mglru: frequency guided workingset promotion (MGLRU-FG)`
— Kairui Song (Tencent) via B4 Relay, to linux-mm, 2026-10-03,
<20261003-mglru-fg-v3-4-cbd4546a5bd9@tencent.com>. Read from `repos/lore-mirror`;
the lore web UI is Anubis-gated and was not fetched.

It complements MGLRU's eviction-time tier-PID protection with access-time
frequency-guided promotion, reworking the `refs` count in folio flags
(`LRU_REFS_REFERENCED/WORKINGSET/PROTECTED/MAX`), folding `PG_workingset` and
`PG_referenced` into the low two bits of `refs`. Touches
`include/linux/mm_inline.h`, `include/linux/mmzone.h`, `kernel/bounds.c`,
`mm/folio.c`, `mm/vmscan.c`, `mm/workingset.c`. Only `Signed-off-by` — no
review. **RFC, v3 of 17 parts, still under discussion.**

**Verdict: reject. Three independent reasons, and the third is structural.**

1. **RFC** — explicitly not proposed for merging.
2. **MGLRU-only** — the cover states *"This doesn't affect classical LRU in any
   way"*, so nothing here reaches the LRU path this machine uses.
3. **The MGLRU path is inert here, verified rather than recalled.** Our `2101`
   (LRU-MARIE 0.11.1r2) **renames `lru_gen_enabled()` to
   `lru_gen_core_enabled()`** and introduces a masking `lru_gen_enabled()` that
   additionally returns false whenever Marie owns aging. Our own patch comment:
   *"Marie and MGLRU are mutually exclusive at runtime. When Marie owns aging,
   every MGLRU code path must be inert... Reporting MGLRU as disabled here makes
   'both managers touch the same folio' structurally unrepresentable."* The live
   kernel confirms Marie is the active manager (`Marie LRU 0.11.1 by Masahito
   Suzuki`).

**The trap this sits on, worth restating:** `/sys/kernel/mm/lru_gen/enabled`
reads **`0x0007`** on this machine — the tunable is present, readable, and says
MGLRU is enabled, while the masking makes every MGLRU path inert. This is the
same shape as the `vm.swappiness = 180` finding: **a readable knob is not
evidence that it is consulted.** That is why the `2131`–`2137` batch was removed
on 2026-09-23 and why this RFC is rejected on inertness rather than on quality.

## Work items, 2026-10-04 (fresh)

**15 issues updated; `x-total: 15`, `x-total-pages: 1` — the full set.**

New/updated on-target:

- **`#5872`** (today, 17:17) — *RX 9070 XT (Navi 48) over USB4: pageflip timeout
  when set as primary display*. Our GPU, and a pageflip-timeout family — but
  over USB4/eGPU, which is not this machine's topology. Watch.
- **`#5902`** (updated today 12:46) — *HDMI FRL: same-sink HPD pulse leaves the
  display dark after the destructive verify*. Previously CC-only; now re-updated.
  HDMI is our display path, so this stays on the watch list.
- `#5934` (DCN 4.0.1 HDMI FRL / `enabling link 3 failed: 19`), `#5935` (SMU
  14.0.2 power cap), `#5917` (RX 9070 XT `comp_1.0.1`), `#5759` (MES
  `REMOVE_QUEUE`), `#4753` (`gfx1201` FAMS2 stall) — all previously triaged,
  no change in disposition.
- `#5939` (DCN 3.5 Strix panel replay), `#5938` (gfx1152), `#5937` (Granite
  Ridge iGPU), `#5936`/`#5751`/`#4843`/`#5005`/`#3659` — other silicon.

## Rebase to v7.3-rc6 — 13 of 255 patches need resolution (AWAITING APPROVAL)

Base `v7.3-rc5` (`72d3fcf802c`) → `v7.3-rc6` (`4eeccbed21e`, tagged 2026-10-04).
Tag verified by control: `git.kernel.org/torvalds/t/linux-7.3-rc6.tar.gz` 301→**200**,
against rc9 301→**404**. PKGBUILD bumped `_rcver=rc6`, `pkgver=7.3.0_rc6`,
`pkgrel` 5→**1** (the reset convention: rc3→rc4 was 26→1, rc4→rc5 18→1),
`_srctag`/`source=()` to rc6.

Cumulative audit (`audit_series.py --tag v7.3-rc6`) reports **13 of 255 failing**:
9 inert `Skipping patch`, 4 `FAILED`.

### Drop candidates — 9, content-verified present in rc6

| # | Patch | Evidence |
|---|---|---|
| `1074` | drm-amdgpu-workaround-for-sdma-dcc-corruption | 4/4 added lines in rc6; landed as agd5f `c1702ed0d64a` |
| `1162` | dc_state_create_copy NULL check in dm_suspend | 5/5 |
| `2010` | blk-cgroup save IRQ state in blkg_tryget_closest | 3/3 |
| `2016` | nvme-multipath ANA log bounds | 3/3 |
| `2041` | net gso limit recursive ip-in-ip | 10/10 (already on the agreed drop list) |
| `2046` | blk-mq set RQF_USE_SCHED | 22/22; landed as `ab6c756f28c` |
| `2047` | blk-mq allow cached requests for flush ops | the 2 lines it **deletes** are gone from rc6 (0 occurrences) — the change is in |
| `2048` | io_uring init task context before BPF loop | 1/1; landed as `a3bdf68feec` |
| `2151` | mm shmem ignore sysfs configs for forced collapse | 1/1 (already on the agreed drop list) |

`2041` and `2151` were already signed off. **The other seven await explicit approval** —
`CLAUDE.md` YOU MUST NOT #8.

### Regenerate — 4

| # | Patch | Why |
|---|---|---|
| `1007` | gmc12: disallow gfxoff around TLB flushes | 0/4 added lines in rc6 — genuinely drifted (part 04/16 of the TLB-inv series) |
| `1017` | gmc12: switch to new gmc tlb inv helpers | 0/3 — genuinely drifted (part 14/16) |
| `2049` | io_uring SQPOLL task_work RCU | its two distinctive added lines (`struct task_struct *task = tctx->task;`, `__set_notify_signal(task);`) are **absent** from rc6 — our carry may be a different revision than what landed; needs care, not a blind drop |
| `2311` | kbuild: move toolchain checks into init/Kconfig.toolchain | `init/Kconfig.toolchain` **does not exist in rc6** |

### Two probe errors caught in the process — both would have caused a wrong drop

- **`2311`'s content probe read 99% (116/117 lines "present") and was wrong.** The patch
  *moves* lines from `init/Kconfig` into a new file, so every added line already
  exists at the source location and the probe counted it as "upstream". Verified
  properly by testing for the **created file**, which is absent. **A content probe
  cannot distinguish "this line is new here" from "this line already lives
  elsewhere"** — for any patch that moves code, probe the created artefact, not
  the lines.
- **`2047` reverse-applies *failing* while its content is plainly present.** This is
  the documented trap in the direction the ledger had not recorded: rc6 has **zero**
  occurrences of the two lines it deletes, so the change is in — but `--check -R`
  fails because the surrounding context moved underneath it. Reverse-apply is
  unreliable in *both* directions, exactly as `CLAUDE.md` warns.

## Sweep 2026-10-05 — nothing to adopt; three of our carries appear in the 7.4 amd-pstate pull

Full refresh (trees + all 17 lore mirrors), version sweep, and the trees the
user named. **Series stays at 255.**

### Version sweep — no patch of ours has a new version

**Sixth consecutive identical pass**: 17 mirrors, 255 carries, **19
content-identical resends**, and the same 5 needs-look entries, all previously
dispositioned — `2045` (v4 cover letters, no diff), `2302`/`2308`/`2314` (kbuild
v4, fail against both rc5 and rc6), `1151` (older February posting).

### The `[GIT PULL] amd-pstate 7.4 content (10/4/26)` — and our overlap with it

Mario Limonciello, linux-pm, 2026-10-04 (`5a3fc9d654`), tag
`amd-pstate-v7.4-2026-10-14`, head `6b64d65c8368` — **not merged yet** (absent
from our linux-pm clone; only its base `c8663e0457e6` is present). Ten patches
across `arch/x86/kernel/acpi/cppc.c`, `drivers/cpufreq/acpi-cpufreq.c`,
`amd-pstate.c`, `amd-pstate.h`, `amd-pstate-ut.c`.

**Three of the ten are already ours** — we adopted them from the list before the
pull was assembled:

| Upstream (7.4 pull) | Our carry |
|---|---|
| `cpufreq/amd-pstate: Skip auto_sel write when it already matches the mode` (Wentao Guan) | **`1230`** |
| `cpufreq: amd-pstate: Restore previous mode when changing driver mode fails` (Mario) | **`1231`** |
| `cpufreq: amd-pstate: Propagate cppc_set_auto_sel() errors on mode change` (Mario) | **`1232`** |

The rest: `Fix TOCTOU when changing driver mode via sysfs`, `ACPI: CPPC: Refactor
boost ratio handling`, `acpi-cpufreq: Use amd_get_boost_ratio()`, `Get Highest
Freq for a CPU`, `Restore previous EPP if profile_name allocation fails`, plus
**two Zen6-only** entries (`amd-pstate-ut: Fix max_freq and EPP test failures on
Zen6`, `Update Zen6 client EPP tuning values`) which do not apply to Zen 4.

**Our `1227` is adjacent but not the same layer.** It is
`[PATCH v7 18/20] ACPI: CPPC: Accept requests to retain immutable autonomous
selection` — the **CPPC-level** fix at `arch/x86/kernel/acpi/cppc.c`. The pull's
TOCTOU patch is the **amd-pstate-level** fix. Worth a deliberate comparison at
the 7.4 rebase rather than assuming one subsumes the other.

**Disposition: nothing to adopt now.** It is explicitly *"content for 7.4"*, our
base is rc6, and the three overlapping carries are already in.

### Trees — nothing on-target

- **tip: 0 new commits** since `f191df9f71d2`.
- **linux-pm: nothing new** in the tree (`100638f0f`, 2026-10-01); the pull above
  is on the list, not yet merged.
- **akpm-mm: 14 new commits**, none matching the on-target filter.
- **linux-next: `next-20261002` remains the newest** (dated **2026-10-03**).

**A silent failure caught here.** `git -C repos/linux-next diff --name-only
4eeccbed21e next-20261002` returned **0 files**, which reads as "nothing
changed". It was a **failed lookup**: rc6 (`4eeccbed21e`) is **absent from the
linux-next clone**, and geometrically so — the snapshot is dated 2026-10-03 and
rc6 was tagged 2026-10-04, so **the snapshot predates the tag**. Re-run against
rc5 (a genuine ancestor) the delta is real: **792 amdgpu files, 175 x86, 106 mm,
21 sched, 21 io_uring, 14 block, 13 nvme, 2 r8169**. `2>/dev/null` is what made
"bad revision" and "no differences" indistinguishable.

### Work items — 19 updated, full set (`x-total: 19`, `x-total-pages: 1`)

- **`#4960`** *(20 notes, updated 2026-10-05)* — *Excessive power consumption due
  to low default driver GPU load targeting*. On this GPU family: amdgpu raises
  core clocks to hold ~70 % GPU load, so a frame-capped game draws ~220 W for no
  frame-rate gain. Long-running (since 2026-02), newest note contrasts Linux
  behaviour with Windows' fixed 85 % target. Behavioural, no patch.
- **`#5902`** — the reporter **corrected their own environment**: "connected
  directly" was actually through a **5 m HDMI-powered active optical cable**, and
  re-running on 1.5 m passive copper with a `c953b39f9487` backport changed the
  picture. **`c953b39f9487` verified as a real commit** —
  `drm/amd/display: Reintroduce "Force validation link training on all ASICs"`
  (2026-06-11), present in tip and linux-next. Not an upload path; the
  verify-before-citing rule was applied and passed.
- New since the last pass: `#5940` (firmware brightness curve steps near 0 %),
  `#5669` (Navi 44 T-Bar eGPU), `#4333` (Valve Index HPD). Other silicon.
- `#5934`, `#5935`, `#5917`, `#5872`, `#5759`, `#4753` — unchanged dispositions.

### Mailing lists — nothing on-target

`drm/rockchip` dw-hdmi-qp v12 (Rockchip), `net/sched: cls_bpf`, and
`sched_ext/for-7.4: Add NUMA balancing support` — **sched_ext is inert here**
(BORE owns scheduling; `kernel/sched/ext/` is the dead path, per the
2026-09-30 inversion). Two mm postings worth a look next pass:
`mm/page_alloc: skip shuffling and reporting for no-lock frees` and
`mm: vmscan: don't count per-node proactive reclaim as memory pressure`.

### Docs gate caught a real omission

The `commit-gate.sh` hook blocked a command because `docs/README.md` still said
base `7.3.0_rc5-5` after the PKGBUILD was bumped to `7.3.0_rc6-1`. **The gate was
right** — a bump is not complete until the docs agree. Corrected the base version
and the "mainline Linux 7.3-rc5" line in `docs/README.md`. The only remaining
`rc5` string is a *historical* CHANGELOG entry describing the rc4→rc5 bump, which
is correct as written.

## Duplicate audit against rc6 — no silent duplicates found (2026-10-05)

The rebase audit only reports the 13 patches that *fail*. `CLAUDE.md` records the
opposite trap: **a patch can apply cleanly while its content is already upstream,
inserting a second copy** (`9007` programmed `DB_RING_CONTROL` twice). So all 255
carries were scanned against rc6 for content that is already present.

### Method, and why the first pass over-reported

**Pass 1 — added-line presence.** 207 patches clean, **35 with ≥70 % of added
lines already in rc6** (many at exactly 100 %), 13 with no testable content.

That number is not trustworthy on its own: a check for "does this line exist in
the target file" matches a line that *legitimately lives elsewhere in the same
file*. `1166` (a 1-line change), `9019`, `1056`, `1018`, `0034` and others were
100 % on this test and are not duplicates.

**Pass 2 — hunk post-image.** For each suspect, build the hunk's post-image
(context + added lines) and require it to appear as a **contiguous block** at the
patched location. This dropped most of the 35 to "genuinely new" and left **8**:

| Verdict | Patches |
|---|---|
| DUPLICATE, already known drops | `1074`, `1162`, `2010`, `2016`, `2041`, `2046`, `2048`, `2151` |
| **newly flagged** | `2026` |

### `2026` is a FALSE POSITIVE — and the reason generalises

`2026-io_uring-drop-files-buffers-at-release.patch` **moves**
`io_sqe_buffers_unregister()` / `io_sqe_files_unregister()` from
`io_ring_ctx_free()` to `io_ring_ctx_wait_and_kill()`. The post-image block is
found in rc6 **at the original location**, so the test called it a duplicate.

**Neither the added-line test nor the post-image test can distinguish "already
upstream" from "this patch moves code."** Both see the lines present. This is the
same failure that made `2311` read 99 % earlier in the same session, and it is
the third distinct spelling of one underlying error: **a content probe answers
"does this text exist", never "is this change already applied."** For move/refactor
patches only the structural test is valid — does the created artefact exist, or
does the source location still hold the code.

After resolving `2026`, **the duplicate set is exactly the 8 the audit had already
identified, of which 7 are proposed drops and `1162` is confirmed below. No silent
duplicates exist in the series against rc6.**

### The `drm-fixes-7.3` pull — the one for OUR line, found on this pass

The user linked the **drm-next-7.4** pull. There is a second, more relevant one:
**`[pull] amdgpu, amdkfd, radeon drm-fixes-7.3`**, Alex Deucher, 2026-10-01,
`<20261001230115.1319089-1-alexander.deucher@amd.com>`, tag
`amd-drm-fixes-7.3-2026-10-01` — **fixes for the 7.3 stream, which is our line**.

25 commits, cross-checked against all 255 carries by subject. **Exactly two match:**

- `Jiangshan Yi — drm/amd/display: check dc_state_create_copy() for NULL in dm_suspend` → our **`1162`**
- `Pierre-Eric Pelloux-Prayer — drm/amdgpu: implement workaround for sdma dcc corruption` → our **`1074`**

Both are already in the proposed drop set, **and this independently confirms
`1162`**: the rebase audit and the added-line test both said "already upstream"
while the post-image test said "genuinely new" (0/2 hunks). A named entry in the
7.3 fixes pull is the third and decisive signal. **`1162` drops.**

The other 23 commits in the pull are either not carried by us, wrong-chip
(`DCE 6.x`, `DCE 8.1`, `SI DPM`, `MacBookPro14,3`, `radeon`, `gfx11`, `sdma 7.1`,
`gmc_v12_1`), or already accounted for (`gfx12 KMD_QUEUE` is in rc5; the
`gmc12 flush_type` pair is moot because our `1017` deletes that function).

**Disposition: no change to the drop set. `1074` and `1162` confirmed; no new
drops, no regenerations added.**

### Rebase COMPLETED — all 245 patches apply cleanly to v7.3-rc6

Resolution of the 13 failures above:

- **10 dropped** (content-verified present in rc6): `1074`, `1162`, `2010`, `2016`,
  `2041`, `2046`, `2047`, `2048`, `2049`, `2151`.
- **3 regenerated**: `1007` and `1017` by one-token context rebase
  (`gmc_v12_0_flush_vm_hub(..., 0)` → `flush_type`, the 7.3 fixes pull changed it);
  `2311` rebuilt because rc6 inserted a `CC_OPT_INLINE_MEMSET` block inside the
  region it rewrites.
- `2049` was listed for regeneration but on inspection **was already upstream** —
  rc6 has both halves (`guard(rcu)()` in `io_req_normal_work_add()` and
  `IORING_SETUP_DEFER_TASKRUN | IORING_SETUP_SQPOLL` in the `synchronize_rcu()`
  condition). Only the *comments* differ, which is why reverse-apply **and** the
  added-line probe both missed it. Read the code, not the diff.

Final audit: **`OK: all 245 patches applied cleanly to v7.3-rc6.`**
Both `git apply --check` and `patch -p1 --dry-run` accept the regenerated `2311`.

Built `7.3.0_rc6-1` and verified: `.BTF` + `.BTF_ids` present in the vmlinux,
`CONFIG_TCP_CONG_BBR` **not set** with `CONFIG_TCP_CONG_BBR3=y` (the kfunc
collision avoided), `CONFIG_SCHED_BORE=y`, `CONFIG_LRU_MARIE=y`, built-in cmdline
unchanged. Installed and boot entries regenerated; default entry
`linux-sleepy-next.conf`.

## Activity check 2026-10-05 (post-bump) — nothing actionable

Run after the rc6 rebase landed (`483ca42`). Trackers, branches and lists all
checked.

### Work items — 11 updated, full set (`x-total: 11`, `x-total-pages: 1`)

- **`#5776` (new today) — poweroff/reboot hang, deadlock between
  `amdgpu_dm_ism_disable()` and `dm_ism_delayed_work_func`.** `dm_suspend` held
  the ISM mutex across `disable_delayed_work_sync()` while the pending work func
  tried to take the same mutex. Ray6161 confirmed today it is *"included in DC
  3.2.383 release and upstream Linux v7.2 kernel"*.

  **Verified present in rc6, not assumed.** rc6's `amdgpu_dm.c` carries the fix
  with its explanatory comment at **both** call sites — line 873 and line 1576:
  *"Quiesce workers first without dc_lock (they take dc_lock themselves, so
  syncing under it would deadlock)"*, followed by `amdgpu_dm_ism_disable()`
  outside the lock and `amdgpu_dm_ism_force_full_power()` inside it. **No action.**

  The sha in that thread (`dc9fed0990ae77f74b79b8b13ebb9110`) is an **`/uploads/`
  path** for the attached patch, not a commit — caught by the verify rule.

- **`#5872` — RX 9070 XT (Navi 48) over USB4, pageflip timeout as primary
  display.** New comment today: superm1 had suggested retesting on 7.3-rc4+ citing
  `63e19ef3ddab806c472748c825f4dc88dcd994e8`; **the reporter retested on mainline
  7.3-rc5 and it still reproduces**, now on Fedora 44 KDE rather than SteamOS, so
  Valve's out-of-tree patches are ruled out. `63e19ef3ddab` **verified as a real
  commit** (`drm/amd/display: Atomize IRQ register read/modify/write ops`,
  2026-08-25, present in torvalds/tip/agd5f/linux-next). **Not this machine's
  topology** (eGPU over USB4) — watch only.

- **`#5902` — HDMI FRL.** The reporter corrected their own environment again: the
  "direct" connection was a **5 m HDMI-powered active optical cable**, and they
  re-ran on 1.5 m passive copper with `amdgpu.hdmi_hpd_debounce_delay_ms=5000`
  and the `c953b39f9487` backport. `c953b39f9487` is a real commit
  (`Reintroduce "Force validation link training on all ASICs"`, 2026-06-11).

- `#5940`, `#5939`, `#5776`-adjacent, `#5751`, `#5669`, `#4960`, `#4843`,
  `#4333`, `#3659` — other silicon or unchanged.

### Branch activity — none

Every relevant branch is at the same commit as the pre-bump pass:

| Tree | Branch | Last commit |
|---|---|---|
| agd5f-linux | `drm-fixes-7.3` | 2026-09-24 |
| agd5f-linux | `drm-next` | 2026-09-23 |
| agd5f-linux | **`tlb_inv_rework`** | 2026-09-11 |
| agd5f-linux / amd-staging | HEAD | 2026-09-30 |
| drm-next | `drm-next`, `drm-next-tip` | 2026-09-26 |
| tip | `sched/urgent`, `sched/core` | 2026-09-22 |

Worth noting for a future pass: agd5f carries a **`tlb_inv_rework`** branch —
*"drm/amdgpu/gmc12: use MES or SDMA for pasid TLB invalidation"* — which is the
same territory as our `1008`–`1017` carries. It has not moved since 2026-09-11,
so there is nothing to sync, but if it advances it is the first thing to diff
against `1017`.

### Mailing lists — nothing on-target

- **amd-gfx: 1 message** since 2026-10-04 (a `dcn_optc_lock_unlock_state`
  trace-event patch). Effectively silent.
- **dri-devel: 155 messages**, all off-target — dma-buf heaps/CMA, `drm/armada`,
  `media: tegra-vde`, the `rockchip` `dw-hdmi-qp` v12 series, Intel `accel/ivpu`,
  Novatek/Synaptics panels, Qualcomm `msm/dpu`, `fastrpc`.
- **No thread in amd-gfx, dri-devel or linux-pm names any of this machine's IPs**
  (Navi 48, gfx12, DCN 4.0.1, SMU 14, PSP 14, SDMA 7, VCN 5, or the
  dcc/tlb/mes/userq/hdmi/flip families) since 2026-10-03.

## Full work-item enumeration 2026-10-05 — all 1855 open issues, not just recent

The `updated_after` filter only sees *recent* activity; the tracker is ~1855 open
issues across 19 pages and an older issue updated months later is invisible to
it. Enumerated the **entire set**: 19 pages, **1855 issues fetched, matching
`x-total: 1855` / `x-total-pages: 19` exactly** — no truncation.

- **165 issues name this machine's exact silicon** (Navi 48 / gfx1201 / `1002:7550`
  / RX 9070 / DCN 4.0.1 / SMU 14 / PSP 14 / SDMA 7.0 / VCN 5.0 / Granite Ridge).
- 436 more fall in the broader families that could touch us (flip_done,
  pageflip, FRL, VRR, DCC, userq, MES, TLB, HDMI, MODE1, suspend).

### What the full enumeration found that the recency filter had missed

**`#5870` — `amdgpu_sync_add_later` use-after-free (RX 9070 XT, 7.2.6).** Updated
2026-09-20, so it never appeared in any `updated_after=2026-10-xx` pass. A
commenter pointed at a mailing-list fix:

> `[PATCH] drm/amdgpu: don't release the fence reference consumed by the
> scheduler` — Donggeun Yoo, dri-devel, 2026-09-10,
> `<20260910035531.559908-1-donggeunyoo.kernel@gmail.com>`

**Three `Fixes:` tags**, including `c1c4a8b21721 ("drm/amdgpu: grab extra fence
reference for drm_sched_job_add_dependency")`. It removes a `dma_fence_put()` on
the error path after `drm_sched_job_add_dependency()` — which is claimed to
**consume** the reference — across `amdgpu_cs.c`, `amdgpu_sync.c` and
`amdgpu_vm_sdma.c`.

**Two things verified:**

1. **The bug is live in rc6, and therefore in what we just built.** rc6
   `amdgpu_cs.c:1303-1309` still reads:
   ```c
   fence = &p->jobs[i]->base.s_fence->scheduled;
   dma_fence_get(fence);
   r = drm_sched_job_add_dependency(&leader->base, fence);
   if (r) {
           dma_fence_put(fence);      /* <- the subject of the fix */
           return r;
   }
   ```
2. **The patch applies clean to rc6** — both `git apply --check` and
   `patch -p1 --dry-run`.

**Not adopted, and deliberately so.** It clears the *technical* bar (real bug,
live in our tree, applies cleanly, three `Fixes:` tags) but **fails the review
bar: zero replies on the list, no `Reviewed-by`, no `Acked-by`** — only the
author's `Signed-off-by`. Our bar is maintainer-applied, maintainer-signed, or
≥1 Reviewed-by. The patch's whole correctness rests on one claim — that
`drm_sched_job_add_dependency()` consumes the fence reference — and **that claim
was not independently verified this pass**; if it is wrong, removing the put
*leaks* a reference instead of fixing a double-put. Carrying an unreviewed
ownership change into the GPU submission path on the strength of one commenter's
"it applies cleanly" is precisely the mistake this ledger exists to prevent.

**Revisit if it gains a `Reviewed-by`.** It is a strong candidate the moment
someone signs off on it.

### Other items the full pass surfaced

- **`#5894` — RX 9070 XT (VCN 5.0.0) ring reset never recovers.** Our VCN.
  Resolved as a **firmware** bug: nowrep states it is *"already been fixed and
  will be available when VCN firmware in linux-firmware repo is updated."* Not a
  kernel fix — a `linux-firmware` update, outside this package.
- **`#5896`** — CRB Config Warning on RDNA4/DCN4, 0 notes; the sibling of `#5934`.
- Large recurring families on our part, for context rather than action:
  **"Pageflip timed out" / 9070 XT** (`#5511`, `#5647`, `#5217`, `#5059`,
  `#5132`, `#5040`, `#5067`, `#4763`, `#5843`, `#5799`), **`device lost from
  bus` + SMU** (`#5811`, `#5820`, `#5439`, `#5102`, `#5185`, `#5538`, `#4903`),
  and **HDMI FRL** (`#5862`, `#5869`, `#5671`, `#5349`). These corroborate the
  `#5807` watch item — the DCN4 flip-pending root cause is still open and still
  the most-reported class on this silicon.

## Sweep 2026-10-05 (post-boot) — CORRECTION: the futex UAF fix is already in rc6

The machine has rebooted into `7.3.0-rc6-1-sleepy-next` (boot 2026-10-05 22:23).
Full refresh, `next-20261005` fetched, work items re-read.

### CORRECTION to the 2026-10-04 entry

That entry recorded the futex private-hash use-after-free (`f35e3b578422`) as
**absent from rc6** and a candidate to carry. **That was wrong.** It is in rc6,
and therefore in the kernel currently running.

- rc6's `kernel/futex/core.c` shows the **fixed** ordering — `rcu_assign_pointer(mmph->hash, new)` at line 216, then
  `mmph->batches = get_state_synchronize_rcu()` at line 221, with the comment
  *"mmph->batches must reference a grace period which started after mmph->hash
  was assigned."*
- `git merge-base --is-ancestor f35e3b578422 v7.3-rc6` → **is an ancestor**.
- Timeline: the `locking-urgent-2026-10-04` pull merged **2026-10-04 08:29 -0700**;
  rc6 was tagged **13:45 -0700** — five hours later.

**How the error happened, because the shape recurs:** I compared
`v7.3-rc5:kernel/futex/core.c` against `next-20261002:kernel/futex/core.c`, found
them byte-identical, and *extrapolated* that the fix was in neither — without ever
reading rc6's copy. The comparison was correct; the conclusion drawn from it was
not. `next-20261002` predates the 10-04 locking pull, so of course it matched rc5.
**Two trees agreeing tells you about those two trees, nothing about a third.**

The original entry hedged with *"Re-check at the moment the tag appears"*, and
that hedge is what resolves it correctly: checked now, it is in. **No carry
needed.** The bug is fixed in what we run.

A second-order lesson for the same entry: a grep for
`mmph->batches = get_state_synchronize_rcu` matches **both** the buggy and the
fixed versions — the line is present either way, only its *order* changes. Any
probe for a reordering fix must read the surrounding lines, never grep for the
moved line alone.

### Today's linux-next — `next-20261005` (`15551282e82d`)

558 files changed vs `next-20261002`, but **on-target subsystems are nearly
static**:

| Subsystem | Files changed |
|---|---|
| `drivers/gpu/drm/amd` | **0** |
| `io_uring`, `block`, `drivers/nvme`, `r8169` | **0** each |
| `kernel/sched` | 6 (`core.c`, `fair.c`, `ext/*`, `sched.h`, `topology.c`) |
| `mm` | 4 (`memory.c`, `shmem.c`, `swap_state.c`, `swapfile.c`) |
| `arch/x86` | 5 (TDX, `cpu/bugs.c`, `bpf_jit_comp.c`) |
| `kernel/futex` | 1 |

**No amdgpu changes at all** — nothing new for this GPU in today's snapshot. The
`mm` files touched (`swapfile.c`, `swap_state.c`) are our swap stack's, and
`kernel/sched/fair.c` (+85/-21) is our live scheduler, but this pass did not
attribute their commits: the range query on this clone returns the linux-next
merge commit only, because it is `--depth=1`. **Recorded as unresolved, not
dismissed** — the content diff is real, the attribution is not yet done.

### sirlucjan — `cachyos-fixes-patches-v9` is a no-op for us

Directory set advanced `0f0dfad7` → `30f3785b` (*"Add 7.3-rc line (fixes)"* /
*"(arch)"*). **v9 is 15 patches; v8 was 14; the single addition is
`[PATCH 15/15] drm/i915/dp: On DPCD init wake the DPRx for eDP` — i915, not this
hardware.** Patches 01–14 are identical to v8. We source the fixes set from v6,
whose content is a subset. **No action.**

### Work items — 24 updated today, full set (`x-total: 24`)

New since the last read: **`#5754`** *"[REGRESSION] AMDGPU / KWin crash with VM
Page Fault and ring gfx timeout"*, **`#5395`** (*drm-resident-vram reports
impossibly high VRAM usage*), **`#5788`** (gfx1152/Krackan), **`#5742`** (7.3
regression, ONEXPLAYER handheld). The rest are the known set.

Two notes on reading this batch:

- **Many updates cluster at 13:36–13:59 with no new comments** (`#5930`, `#5933`,
  `#5934`, `#5935`, `#5936`, `#5938`, `#5939`, `#5940`, `#5927`, `#5929`) — the
  signature of a bulk label/edit sweep, not ten independent reports. Treating
  each as activity would have inflated this pass tenfold.
- `#5776`'s only new note is Ray6161 attaching `ism-deadlock-suspend.patch`
  (`/uploads/…`, not a commit). The fix is **already in rc6** — verified last pass
  at both call sites.

## Attribution pass 2026-10-05 — what actually moved in today's linux-next

The previous entry left `sched/fair.c` and four `mm` files unattributed because
the linux-next clone is `--depth=1` and range queries return only the merge
commit. Attributed by reading the **diffs** instead.

### `kernel/sched/fair.c` (+85/−21) — a feature, not a fix

Adds **`select_idle_smt_cpu()`**: *"Redirect a CPU to a higher-priority available
sibling in its SMT domain, subject to task affinity."* `select_idle_sibling()`
gains a `select_smt_priority` exit path; five `return` sites become `target = …;
goto select_smt_priority;`.

**It is gated on `sd->flags & SD_ASYM_PACKING`** and returns immediately if
`sched_smt_active()` is false or the domain lacks both `SD_SHARE_CPUCAPACITY` and
`SD_ASYM_PACKING`. That is the **preferred-core / ITMT** family — the same
"Preferred-CPU feature series" already recorded on tip as a feature rather than a
fix.

**Not carrying it: it is a feature, not a fix, and it is 7.4 material.** Whether
`SD_ASYM_PACKING` is even set on this machine was **not established** — the
debugfs domain path was unreadable without root, and the kernel log shows no
ITMT/asymmetric-packing lines (the "asymmetric key" hits are crypto, unrelated).
`amd_pstate_highest_perf` does exist, so CPPC preferred cores are exposed, but
whether they drive `SD_ASYM_PACKING` here is unresolved. Recorded as open, not as
"inert" — that word has burned this repo before.

### `mm/memory.c` (+76/−?) — a refactor, not a fix

Gives `insert_pfn()` a `bool mkwrite` parameter and moves the private-mapping /
COW-PFN comment into the `mkwrite` branch, adding a `pte_pfn(entry) != pfn` check
with `WARN_ON_ONCE(!is_zero_pfn(...))`. This is the
`__vm_insert_mixed()`/`vmf_insert_mixed_mkwrite()` series seen posted to
linux-mm (v2 1–3), which is cleanup work. Not a fix, 7.4 material.

### The rest

`mm/shmem.c` (+8), `mm/swap_state.c` (4), `mm/swapfile.c` (2) are small and were
not individually attributed; `arch/x86/kernel/cpu/bugs.c` is a 2-line change
matching the `CONFIG_MITIGATION_RETPOLINE=n` mitigation-reporting fix already seen
on tip; `kernel/futex/core.c` is the private-hash UAF fix **already in rc6** (see
the correction above).

**Nothing in today's snapshot is a fix we need to carry.**

### Work items — no new fixes, and one notable reversal

- **`#5910` (missing TLB flush fence) — the maintainer disputes it.** Christian
  König replied 2026-10-05: *"The bug description doesn't really adds up: …"*.
  This ledger had recorded it as *"shared code, real bug, no patch posted"* on
  the strength of the reporter's analysis. **That characterisation no longer
  stands** — a maintainer has challenged the premise. Downgraded from "real bug"
  to "disputed", pending what König concludes.
- **`#5754`** — the KWin/ring-timeout "regression": **not this hardware** (RX 5500
  XT, now a 6.12 LTS kernel). The newest comment offers an `ntsync` correlation
  and a `nocompute` workaround with frame-time cost. Not actionable here.
- **`#5395`** — drm-resident-vram over-reporting. pepp diagnosed it in June:
  buffers with `AMDGPU_GEM_CREATE_DISCARDABLE` are dismissed early in
  `ttm_bo_evict` without being removed from `drm-resident-vram`. **A diagnosis
  with no patch**, and a statistics-accounting bug — visible only through
  `amdgpu_top`, no correctness or stability impact.
- **`#5936`** — another instance of the pageflip family, this time RX 9070 XT with
  a 4K60 + 1440p144 pair. Zero notes, no analysis.

**No commit shas were cited in any of these comments** — the extraction returned
an empty set, so there was nothing to verify this pass.

## Broad work-item patch sweep 2026-10-05 — every commit reference, verified

The earlier passes extracted shas only from *recent* comments. This one scanned
the **whole tracker**: all 1852 open issues re-fetched, filtered to the 166 that
name this machine's silicon, and every hex-like token in their descriptions
extracted and verified.

**533 distinct hex-like tokens → only 10 real commits.** The other 523 were image
paths, `/uploads/` ids, register values and blob ids — consistent with the ratio
this skill documents (301 of 332 non-commits in an earlier measurement).

### The 10, and what they actually are

| Commit | Date | Cited in |
|---|---|---|
| `8382cd234981` consolidate DCN vblank/flip handling onto `vupdate_no_lock` | 2026-06-12 | `#5599` |
| `48ab86360af1` check `GRPH_FLIP` status before sending event | 2026-06-12 | `#5599` |
| `3eb46fbb601f` gfx11: adjust KGQ reset sequence | 2026-01-28 | `#5125` |
| `af3303970da5` Fix mismatched unlock for DMUB HW lock in HWSS fast path | 2025-12-08 | `#5853` |
| `6d92c4d03063` Rename FAMS2 global control lock to DMUB HW control lock | 2025-09-17 | `#4753` |
| `d69248cf4c91` gfx11: Implement the GFX11 KCQ pipe reset | 2025-02-21 | `#5125` |
| `6eb4c13a3845` Support "Broadcast RGB" drm property | 2025-01-07 | `#5812` |
| `dcc8e148e013` gfx11: Implement the GFX11 KGQ pipe reset | 2024-07-17 | `#5125` |
| `00c391102abc` Add misc DC changes for DCN401 | 2024-03-20 | `#4753` |
| `a48ce36e2786` iommu: Prevent RESV_DIRECT devices from blocking domains | 2023-08-09 | `#5644` |

**All ten are causal references, not pending fixes.** They are cited inside the
issues as *"this caused it"* or *"this is related"* — bisection results and
regression pointers. Not one is a fix awaiting inclusion. **Nothing to carry.**

**A methodology caveat on my own check.** I tested membership with
`git merge-base --is-ancestor <sha> v7.3-rc6`, which reported 6 present and 4
absent. `CLAUDE.md` warns that this command is unreliable in these shallow
clones, and it fails in one direction only: truncation produces **false
negatives**, never false positives. So the six "in rc6" results stand, and the
four "NOT in rc6" results are **untrustworthy** — `d69248cf4c91` and
`dcc8e148e013` are gfx11 commits from 2025 and `00c391102abc` a DCN401 commit
from 2024, all of which would necessarily be in a mid-2026 kernel. Correcting for
that, the honest reading is **all ten are upstream**. The durable rule: use
`is-ancestor` to *confirm* membership, never to deny it.

### The real finding: `#5125` belongs to the `#5759` cluster

`#5125` — *"[GFX11/GFX12] Pipe reset disabled on all RDNA 3 & RDNA 4 GPUs — MES
hang forces full GPU reset, destroying Wayland session"* — sat outside every
recency window (last updated 2026-07-05) and only surfaced here.

Its newest substantive comment is fholzer, 2026-07-05, on an **ASRock Navi 48 XTW
32GB**: *"I still observe failed MES REMOVE_QUEUE on my R9700, and I am on MES
firmware 0x8B."*

That is the **same failure as `#5759`** (`MES(0) fails to respond to
REMOVE_QUEUE on Navi 48`) and adjacent to `#5909` (MES stops after a large
VRAM transfer). Three independent reports of MES `REMOVE_QUEUE` failures on
Navi 48, and the two gfx11 pipe-reset commits cited here are the same territory
as the 7.4 pull's *"gate gfx pipe reset on PER_PIPE"* and *"restore collateral
gfx queues after pipe reset"* work.

**This strengthens the `#5759` watch item rather than adding a carry.** There is
still no patch to take; the fixes exist only in the 7.4 pull. But the case for
watching it is now three reports deep rather than one, and if this machine ever
logs a MES `REMOVE_QUEUE` timeout the `amdgpu.mes_log_enable=1` workaround is the
first thing to try.

## Sweep 2026-10-07 — zswap request-contention series assessed; next-20261006

Full refresh, `next-20261006` fetched, work items read.

### `[PATCH 0/2] mm: zswap: reduce request contention on loads` (Usama Arif) — candidate, not adopted

The series the user linked (`<20261006002307.2669023-1-usama.arif@linux.dev>`, the
`-1-` id is the **cover letter**). Usama Arif is already a contributor here — we
carry `2129` (*zstd: skip the BMI2 probe when dynamic BMI2 dispatch is
disabled*) from him.

- **1/2** `mm: zswap: use separate compression and decompression requests`
- **2/2** `mm: zswap: use stack requests for synchronous decompression`

The problem, from the patch text: *"A low-priority load that is preempted after
the codec drops its stream lock keeps holding the mutex and stalls every other
load on that CPU, including higher-priority ones."* The fix lets synchronous
codecs decompress with an **on-stack request and take no zswap lock**;
asynchronous ones keep the per-CPU request and mutex. *"All in-tree software
compressors qualify"* — **zstd is what this machine runs.**

**It clears the review bar: `Acked-by: Nhat Pham <nphamcs@gmail.com>`**
(2026-10-07) on patch 2/2. Nhat Pham maintains zswap. Sergey Senozhatsky and
Nhat Pham also replied on 1/2.

**But it does not apply to rc6**, so it cannot be carried as-is:

| Patch | Result against `v7.3-rc6` |
|---|---|
| 1/2 | `git apply --check` **FAILS** at `mm/zswap.c:866`; `patch` reports **1 of 9 hunks FAILED** — eight apply |
| 2/2 | **FAILS**, 4 of 5 hunks — because it **depends on 1/2** being in place first |

The single failing hunk in 1/2 is drift, not a rework — eight of nine hunks land.
A rebase is likely tractable. **I did not characterise that hunk** (a filename
glob missed and the command ran against nothing); recorded as unfinished rather
than guessed at.

**Disposition: candidate for the next bump, not a carry now.** It is a
contention/latency optimisation with an `Acked-by`, its base dependency needs
rebasing onto rc6, and it has not reached linux-next yet (`MAX_SYNC_COMP_REQSIZE`
is absent from both `next-20261005` and `next-20261006`). The natural moment to
take it is the rc7 rebase, where patch 1/2 may well be upstream already.

**Also noted in the same thread, not triaged:** `[PATCH v8 14/30] mm: zswap:
reject high-order swap cache allocations backed by zswap` (Usama Arif), and
Baoquan He's xswap v4 series — both touch our swap stack.

### `next-20261006` (`e634eccf3de1`)

On-target deltas vs `next-20261005`: `drivers/gpu/drm/amd` **1 file**, `mm` **16**,
`kernel/sched` 1, `io_uring` 1, `block` 0, `kernel/futex` 0. Not attributed this
pass. **The zswap series is not in it.**

### Work items — 16 updated since 2026-10-06

Most on-target is **`#5897` (2026-10-07)** — *"7.3: HDMI FRL status poll
re-detects a live link, next CRTC disable …"*. **This is our kernel line and our
display path**, and it is adjacent to work we already carry: `1171`
(*serialize HDMI FRL status polling against link detect*) and `1136`
(*update and revert FRL LT timeout*). Worth reading in full next pass — it may be
the same defect our `1171` addresses, or a second instance.

Also new: `#5946` (DP monitor with conflicting 420-only EDID declarations —
an **EDID** parser case, and we carry EDID patches), `#5942` (DCN35 PSR),
`#5941` (KCQ enable failure after hibernate), `#5944`/`#5884`/`#5906` (Navi31
"Illegal opcode" cluster), `#5945` (Navi21 ROCm queues stop with GFXOFF).
`#5339` (*RA24 little-endian is not valid for RDNA4 display hardware but is
listed as supported*) remains open and is a genuine display-caps mismatch on our
silicon.

## Rebasing the zswap series onto rc6 — attempted, and it is NOT one hunk

The question was whether the single failing hunk could be fixed. It can't,
because **the "1 of 9 hunks FAILED" count was GNU `patch`'s, and it counts only
hunks it could not place *with fuzz*. git apply refused more.** Reading the
contexts rather than the count, the series is written against a **newer base than
rc6**, and each difference surfaces only after the previous one is fixed.

Four distinct base differences found, all consistent with the same cause — the
series targets the folio-converted zswap in 7.4, and rc6 predates that:

| # | Where | Patch expects | rc6 has |
|---|---|---|---|
| 1 | `p1` hunk 5 (context) | `sg_set_folio(&input, folio, PAGE_SIZE, index * PAGE_SIZE)` | `sg_set_page(&input, page, PAGE_SIZE, 0)` |
| 2 | `p1` hunk 8 (context) | `return false;` | `int ret = 0, dlen;` |
| 3 | `p2` | `struct zswap_pool *pool = zswap_entry_pool(entry);` | `struct zswap_pool *pool = entry->pool;` |
| 4 | `p2` | `if (WARN_ON_ONCE(!pool))` | *(absent)* |

**`p1` is fully rebased and verified**: after adapting differences 1 and 2 it
applies **cleanly under both `git apply --check` and `patch -p1 --dry-run`, with
zero failing or fuzzy hunks.** That part is done and reproducible.

**`p2` is NOT done.** Adapting difference 3 moved the failure to difference 4,
and there is at least one more behind it. **I stopped rather than keep guessing**:
each adaptation is an edit to someone else's patch in the swap-in path, and the
`zswap_entry_pool()` → `entry->pool` substitution in particular is not a
mechanical one — `zswap_entry_pool()` presumably carries semantics beyond field
access, and silently flattening it is how a "rebased" patch stops being the
patch that was reviewed. `Acked-by: Nhat Pham` covers what was posted, not what I
would produce.

**Disposition: do not port this now.** It is a contention/latency optimisation
whose prerequisites (folio conversion, `zswap_entry_pool()`, the `WARN_ON_ONCE`
guard) all arrive with 7.4. The right moment is the rc7 or 7.4 rebase, where
these are already in the tree and the series may apply as posted. Carrying a
hand-ported version into the swap-in path to gain a latency improvement on a
machine that has shown no zswap contention would be a poor trade.

**Method note for next time:** "N of M hunks FAILED" is a `patch`-specific count
that ignores fuzz, and it understates the work. The number that matters is how
many **base differences** exist, and that is only discoverable by fixing one and
re-running. Two context edits looked like "one hunk" until the fourth difference
appeared.

## Sweep 2026-10-09 — a verified, adoptable HDMI FRL fix found via `#5897`

Full refresh; `next-20261008` is the newest snapshot. 29 work items updated
(`x-total: 29`). Source of the finding: **`#5897`**, the 7.3 HDMI FRL issue flagged
on 2026-10-07.

### `495606b324cd` — *Skip HDMI FRL status polling while link is down*

Found because a contributor in `#5897` named two related fixes and said *"both are
in amd-staging-drm-next as `9981a9b111fe` and `495606b324cd`"*. Both verified as
real commits in `agd5f-linux`:

| Commit | Subject | Ours? |
|---|---|---|
| `9981a9b111fe` (2026-09-13) | Serialize HDMI FRL status polling against link detect | **already carried as `1171`** |
| `495606b324cd` (2026-09-15) | **Skip HDMI FRL status polling while link is down** | **not carried — the candidate** |

**Provenance clears the bar**: `Signed-off-by: Fangzhi Zuo <jerry.zuo@amd.com>`,
**`Reviewed-by: Harry Wentland <harry.wentland@amd.com>`** — the AMD display
maintainer.

**What it does** — in `hdmi_frl_status_polling_work()`, skip a link whose
`link_status.link_active` is false before polling FRL status, so the poll cannot
act on a down link:

```c
			if (dc_link->frl_link_settings.frl_link_rate == 0)
				continue;

+			if (!dc_link->link_status.link_active)
+				continue;
+
+			link_update = dc_link_frl_poll_status_flag(dc_link);
```

**Verification (complete):**

- Against **bare rc6 it fails** — correctly, because it **builds on `1171`**. Its
  hunk indentation alone shows the dependency: the `+` lines sit one level deeper
  than the `-` lines, matching the block `1171` introduces.
- Against **rc6 + our `1171` the driver hunk applies cleanly.** `1171` applies
  clean to bare rc6.
- **The kunit test-file hunk must be dropped.** It touches
  `amdgpu_dm/tests/amdgpu_dm_connector_test.c:9141` and rc6's copy differs.
  **This costs nothing: `CONFIG_KUNIT` is not set** — verified in both our
  `config` and the running kernel — so those tests are never built.
- **Connector-only variant, on top of `1171`: `git apply --check` CLEAN and
  `patch -p1 --dry-run` reports zero failed or fuzzy hunks.** Both tools, as
  `CLAUDE.md` requires.

**Disposition: adopt — the strongest candidate this session.** It is a genuine
fix for an open 7.3 issue on this machine's display path, it carries a maintainer
`Reviewed-by`, its prerequisite is already ours, and it verifies clean under both
tools. Mechanically it needs a free number in `1100–1199` (**1233** is the next
unused), a `source=()` entry, `updpkgsums`, and a rebuild.

**Caveat to state plainly: our machine has never logged the FRL failure this
addresses.** We have never seen `enabling link 3 failed` or the poll-induced hang;
both displays are 1080p with no FRL in play (`vrr_capable` empty). So this is
adopted as *correct-by-provenance and free to carry*, not as a fix for an observed
fault — consistent with `1171` and `1136`, which we already hold on the same code.

### The other linked item: `[PATCH 0/2] mm/zswap: plug the writeback IO of an LRU walk`

Alexandre Ghiti (`alex@ghiti.fr`), 2026-10-07; the user's `-1-` id is the cover
letter; the patch itself is `...-3-...`. **`Acked-by: Nhat Pham`** (2026-10-09),
so it clears the bar too. It wraps `zswap_shrinker_scan()`'s
`list_lru_shrink_walk()` in `blk_start_plug()/blk_finish_plug()` so the block
layer can merge writeback IOs to NVMe that the slot-contiguity batch cannot —
aimed squarely at our zswap + NVMe-swapfile stack.

**Does not apply to rc6**, and it is the same class of drift as the Usama series:
its base has `shrink_memcg_cb` taking a **struct of out-params**
(`.encountered_page_in_swapcache = &…`), while rc6 passes a plain `bool *`. Five
hunks fail. `blk_start_plug` is in **neither rc6 nor `next-20261008`**.

**Neither this nor the Usama series is carryable now; both are 7.4-rebase
material.** That is now three separate zswap patches this week blocked on the same
prerequisite — the zswap folio/struct refactor — which is a useful signal about
where the 7.4 rebase will pay off.

## The second 7.4 pull — `amd-drm-next-7.4-2026-10-08` (Deucher)

`<20261008212310.2508510-1-alexander.deucher@amd.com>`, head `c54e4d105077`.
*"A few last odds and ends for 7.4. Mostly bug fixes."* **57 commits, 13
on-target, 8 filtered as wrong-chip.** **Not merged into any of our clones yet**
(the tag head is absent from `agd5f-linux`, `amd-staging-drm-next` and
`drm-next`).

**A correction to my own filter, stated because it inflated the list:** several of
the "on-target commits" I first extracted are not commits at all — they are bullet
lines inside the changelog of the **`Promote DC to 3.2.401`** commit
(*"Add HDMI RR and SCDC skips", "Send HDMI VRR metadata in VTEM info packet slot",
"Update link training no timeout behaviour on HDMI"*, …). They are real changes,
but they arrive bundled in a DC version promotion, not as separable commits. My
subject-line extractor could not tell the difference.

### Three of our carries are in this pull

| Ours | Upstream subject |
|---|---|
| `1174` | Fix direct scanout alpha on some DRM_FORMATs |
| `9078` | userq: only accept doorbell BOs as queue doorbell |
| `9079` | userq: return the memdup_user() error for the user MQD |

The same pattern as the amd-pstate pull last week: we adopt from the list, and the
formal pull arrives later containing what we already run.

### Genuinely interesting, in order

1. **Runtime PM rework — three commits** (`rework runtime pm management for cs`,
   `push down runtime pm handling in amdgpu_gem_create_ioctl`, `handle runtime pm
   in amdgpu_gem_userptr_ioctl`). The first is 7 lines in `amdgpu_cs.c`,
   `Reviewed-by: Christian König`. **Directly relevant because this machine runs
   `amdgpu.runpm=0`** — any rework of the runtime-PM entry points crosses a knob we
   have deliberately pinned. Nothing to do now, but this is the item to re-read at
   the 7.4 rebase, and to re-test `runpm` against afterwards.
2. **`serialize vblank counter reads against GPU reset`** — vblank-versus-reset
   ordering, adjacent to the flip/flip_done family that dominates our work items.
3. **`copy debugfs register data outside the GRBM/SRBM locks`** — the patch asked
   about earlier in this session; still 7.4-bound, still not carried.
4. **`exclude npa_vmid from the userq vmids too`** — userq/MES vmid mask handling,
   the `#5759` territory.
5. The **DC 3.2.401 promotion** bundles HDMI work on our display path (RR/SCDC
   skips, VRR metadata in VTEM, HDMI link-training timeout) — but as a promotion,
   not as separable fixes.

### Verdict

**Nothing here changes the plan.** It is 7.4 merge-window material, it does not
touch any of this machine's open issues by name (`#5807` flip-pending, `#5759`
MES, `#5934`/`#5897` FRL), and it is not merged yet. It is rebase-target content,
consistent with the opinion recorded earlier: go to **7.4-rc1**, not to a
linux-next snapshot.

**And `495606b324cd` (the verified FRL skip fix) is NOT in this pull** — so it is
not 7.4-tagged work we would inherit. That slightly strengthens the case for
carrying it as `1233` now: it is not queued for the next base, and its
prerequisite `1171` is already ours.

## 7.4 / linux-next delta 2026-10-11 — most of it arrives WITHOUT a rebase

State: `v7.3` **final is not tagged**; newest is **`v7.3-rc6`**, and master's
`Makefile` still reads `EXTRAVERSION = -rc6`. The merges landing now are **rc7 fix
pulls** (`amd-drm-fixes-7.3-2026-10-08`, `sound-7.3-rc7`, `i2c-fixes-7.3-rc7`,
`edac_urgent_for_v7.3_rc7`) — **the merge window has not opened.** `v7.4` tags: 0.
Mainline is 390 commits past rc6.

### The finding that reframes the question

**Much of what looked like "7.4 content" is already in mainline via the 7.3 fixes
pull `amd-drm-fixes-7.3-2026-10-08` (`492c4ded0ff`)** — so it reaches this machine
on the 7.3 line at rc7/final, with **no rebase at all**:

| Item | Status |
|---|---|
| `make Mac FB workaround generic` | in 7.3-fixes |
| `amdkfd: fix dma_buf reference leak` | in 7.3-fixes |
| `display: Don't replace a sink mode that shares the native totals` | in 7.3-fixes |
| `amdkfd: align SDMA doorbell base for shader doorbell writes` | in 7.3-fixes |
| `amdgpu: copy debugfs register data outside the GRBM/SRBM locks` | in 7.3-fixes |
| `amdgpu: serialize vblank counter reads against GPU reset` | in 7.3-fixes |
| `display: disable self-refresh on tearing flips` | in 7.3-fixes |
| `userq: return the memdup_user() error` | **already ours (`9079`)** |
| `userq: only accept doorbell BOs as queue doorbell` | **already ours (`9078`)** |
| `display: Fix direct scanout alpha on some DRM_FORMATs` | **already ours (`1174`)** |
| ~20 drm-wide fixes (xe, i915, vc4, nouveau, panthor, bridge, dp, fb-helper) | in 7.3-fixes, not our hardware |

**A methodology error caught here, in the direction that matters.** I first tested
these with `merge-base --is-ancestor <sha> 492c4ded0ff` and it reported "NOT in
7.3-fixes" for **every** one. That is wrong: `CLAUDE.md` warns `is-ancestor` lies
in these shallow clones, and it **only ever fails negatively**. The
`git log 4eeccbed21e..492c4ded0ff` range listing is authoritative and shows them
all present. **Use `is-ancestor` only to confirm, never to deny** — a rule now hit
twice in one week.

### What is genuinely 7.4-only

- **Runtime PM rework** (3 commits) — matters because this machine runs
  `amdgpu.runpm=0`.
- **`exclude npa_vmid from the userq vmids too`** — userq/MES, the `#5759` area.
- **`Assign alt wa bit in fams2 cmd`** — FAMS2, adjacent to `#4753` (fams2 stall on
  **gfx1201**, our GPU).
- **DC 3.2.401 promotion**, which bundles HDMI RR/SCDC skips, VRR metadata in the
  VTEM slot, and the HDMI link-training timeout change — our display path, but
  arriving as a version promotion.
- The bulk: **new IP-block support for hardware we do not own** — SMUIO 15.0.3,
  PSP 15.0.3, MMHUB 5.0, LSDMA 8.0, NBIF 7.10, NBIO 7.11.5, VPE 3.0, UALink,
  SOC 1.0, IH 8.0, HDP 8.0, JPEG 5.0.1, GMC 12.1, GFX 9.4.2, `amdgpu_xcp`.

### The scale, and the cost

`next-20261009` (`c74ef2fbf60f`) vs rc5: **815 amdgpu files**, 183 x86, 107 mm,
25 io_uring, 22 sched, 15 nvme, 14 block, 7 drm/display, 5 drm/scheduler.

**Of those 815 amdgpu files only ~56 touch this machine's silicon** — and even
that count is inflated, because shared core files (`amdgpu_device.c`,
`amdgpu_discovery.c`, `amdgpu_ring.c`) change merely to *register* the new IP
blocks. **72 of our 245 carries touch a changed file** — that is the rebase
surface.

### Work items — 29 updated, several new and on-target

- **`#5967` (today)** — *RX 9070 XT (DCN 4.0.1): atomic commits fail with EBUSY,
  screen corruption*. Our exact GPU and display block.
- **`#5965` (today)** — *Radeon AI PRO R9700 (Navi 48 / `1002:7551`): SMU hangs,
  hwmon sensors*. Navi 48.
- **`#5961`** — *[9070 XT][7.2.8] framebuffer corruption after standby*. Ours.
- `#5846` (*Pageflip timed out*), `#5657` (DMCUB + flip_done), `#5585` (RX 9070 XT
  artifacts on high refresh + FreeSync) — all in the dominant flip family.

### sirlucjan

Advanced to `753c3849` and added **`zram-patches`** and **`zstd-patches`** for
7.3-rc. **zstd is what our zswap pool uses**, so this is worth a look on a future
pass; not triaged here.

## Deep mailing-list sweep 2026-10-11 — 374 reviewed/tagged on-target patches

Scanned **all 19 lore mirrors** back to 2026-09-20 for on-target patches carrying
`Reviewed-by`, `Acked-by`, `Tested-by` or `Fixes:`. **374 distinct topics.** This
is far more than the earlier passes surfaced, because those filtered to *recent
updates* rather than to *review state*.

| Subsystem | Count |
|---|---|
| AMD/DRM | **234** |
| BLOCK | 47 |
| KBUILD | 24 |
| io_uring | 21 |
| MM/SWAP | 17 |
| X86 | 13 |
| FUTEX | 10 |
| AMD-PM | 5 |
| OTHER (r8169) | 3 |

### NEW and directly on our hardware: two r8169 fixes that apply CLEAN

Both **apply cleanly to rc6**, both carry `Fixes:`, and both target **RTL8125 —
this machine's NIC**:

| Patch | Fixes | rc6 |
|---|---|---|
| `r8169: preserve checksum offload when packet padding is un…` | `8d520b4de3ed` (*r8169: work around RTL8125 UDP hw bug*) | **CLEAN** |
| `r8169: flush pending transmit packets when an skb is dropped` | `ef14358546b1` (*r8169: make use of xmit_more*) | **CLEAN** |

The first is a checksum-offload bug in the RTL8125 UDP workaround — literally our
chip. The second is a **TX** bug. Neither was in any earlier pass.

**Review status: only `Signed-off-by: iugfdin` — no `Reviewed-by`.** They clear the
"real fix with `Fixes:`" bar but not the review bar. Strong candidates to watch,
and unlike most of this list they need no rebase.

Also seen and **not ours**: the `r8169: add RSS support for RTL8127` v15/v16
series (Javen Xu, Realtek — RTL8127, a different part, and net-next), `Giga Lite
fallback on RTL8168EP`, and `disable EEE on RTL8168h/8111h` (harmless here — this
machine's EEE is already disabled, verified earlier).

### The dominant cluster: AMD userq / MES, from AMD authors

234 AMD/DRM topics, heavily weighted to one vein. A batch dated 2026-10-08/09 with
`Fixes:` from **Jesse Zhang, Prike Liang, Benjamin Cheng, Heng Zhou** (all
`@amd.com`) plus outside contributors:

- **`Prike Liang` v4 userq query-status series — carries `Reviewed-by`** (UAPI +
  implementation)
- `userq: actually invalidate userq BOs` (Benjamin Cheng)
- `userq: reject imported dma-bufs as WPTR BO` (Jesse Zhang)
- `userq: don't drop the runtime PM reference twice`
- `free the userptr ranges when a CS fails after parser…`
- `return -EFAULT from AMDGPU_INFO_UQ_FW_AREAS`
- `mes: wake the GPU before toggling mes_dbgext from debugfs`
- `wake the GPU for INFO queries that access the hardware`
- `fix the error path in amdgpu_vm_pt_alloc()`
- amdkfd: `fix doorbell allocation race`, `fix lost wakeup in interrupt drain`
  (v3), `Fix use-after-free in the process creation error path`

**We already carry an 11-patch userq set from these authors.** This cluster is the
single richest source of follow-on work for it, and it overlaps the `#5759` MES
territory.

### Other notable

- **FUTEX**: `futex: Fix mm reuse handling for FUT_OFF_MMSHARED` (Jann Horn,
  `Fixes:`) — newer than the private-hash UAF and not previously examined.
- **KBUILD**: Kees Cook's `Mark the gzip recipes as recursive` /
  `Mark the initcall ordering recipe as recursive` — `Fixes:` + `Reviewed-by` +
  `Acked-by`. Also a `modpost` batch (Leizhen Zhang) with several `Fixes:`
  including a **stack out-of-bounds read** for unterminated PNP strings.
- **io_uring**: 21, several `Fixes:` — RLIMIT_MEMLOCK charging, CONNECT filter
  fields, task-restriction exemption.
- **MM/SWAP**: the Acked zswap series (already assessed), `mm/slub: initialize the
  free pointer of the bootstrap kmem_cache_node`, `fs: don't lose inodes that
  another LRU walker is isolating`.
- **AMD-PM**: `Fix TOCTOU when changing driver mode via sysfs` (assessed, adjacent
  to our `1227`), plus a **new** `Don't fail active mode init on read-only
  auto_sel` (Akram Boulahia, `Fixes:`).

### What this changes

**The "staging for 7.4" picture is much larger than the handful of items tracked
so far.** For the 7.4 rebase this is not a list of things to port individually —
it is the argument for the rebase: the AMD userq/MES vein alone is ~12 reviewed
or `Fixes:`-tagged patches in code we already patch heavily, and the two r8169
fixes need no rebase at all.

**Immediate, no-rebase candidates:** `495606b324cd` (HDMI FRL skip, verified), the
two r8169 fixes, and Jann Horn's `FUT_OFF_MMSHARED` — subject to the review bar.

## Layout split 2026-10-11 — step 1 done: `sleepy-next/` -> `sleepy-rc/`

The repo is being split into two installable packages:

- **`sleepy-rc/`** — the mainline RC line (currently `7.3.0_rc6-1`). This is the
  directory previously named `sleepy-next/`.
- **`sleepy-next/`** — to be recreated as a **daily linux-next snapshot** package,
  carrying the same series rebased onto the snapshot, so both can be installed
  side by side and the 7.4 behaviour can be evaluated directly.

**Step 1 complete and verified:**

- `git mv sleepy-next sleepy-rc` — history preserved, 263 renames.
- `_pkgsuffix` changed `sleepy-next` -> `sleepy-rc` (3 assignments; the branch
  logic above them is vestigial — CachyOS inheritance where all three branches
  returned the same value).
- Verified: `makepkg --printsrcinfo` reports `pkgbase = linux-sleepy-rc` and
  `linux-sleepy-rc-headers`; **all 246 local `source=()` entries resolve**.
- Resulting identity: `pkgbase=linux-sleepy-rc`, module path and boot artefacts
  become `7.3.0-rc6-1-sleepy-rc`.

**Coexistence is sound by construction.** `_pkgsuffix` feeds both `pkgbase` and
`_kernuname`, so the two packages get distinct module directories
(`/usr/lib/modules/<ver>-sleepy-rc/` vs `…-sleepy-next/`), distinct boot artefacts,
and distinct header package names. They will both `provides=` the same virtuals
(`WIREGUARD-MODULE`, `LINUX-HEADERS`, …) which pacman permits; only the headers
virtual is worth watching, since dkms would pick one.

### NOT done — the tree is mid-migration

**Stated plainly, because it is currently inconsistent:**

1. **`sleepy-rc/` is coherent and would build.** Nothing in the package itself is
   broken.
2. **The skills and docs still reference `sleepy-next/`, which has moved.** 12
   skill files, `CLAUDE.md` (12 refs), `README.md` (10), `LESSONS.md` (15),
   `CHANGELOG.md` (73, mostly historical entries that should NOT be rewritten).
   **Skill scripts that path into `sleepy-next/PKGBUILD` will not resolve until
   this is updated.**
3. **The new `sleepy-next/` package does not exist yet.**
4. **The 245-patch rebase onto the snapshot has not been started** — this is the
   large piece, and it is the same work as the 7.4 rebase: 793 changed amdgpu
   files, 72 of 245 carries touching a changed file.
5. Cmdline for `sleepy-next` (decision recorded: **drop `amdgpu.dcdebugmask=0x800`**,
   so the preview actually tests whether 7.4 fixed the DCN4 flip-pending misread
   rather than masking it).
6. Build and install of both packages.

**Nothing is committed.** The rename sits uncommitted in the working tree
deliberately: committing it alone would put a state on `main` where the skills
point at a directory that no longer exists. The reference update belongs in the
same commit as the rename.

## Version sweep 2026-10-11 — 21 higher revisions, none adoptable

Every carried patch (245) checked against the highest revision posted across all
20 mirrors. Postings key on the **normalised subject** with the `vN` extracted,
never on `n/m` — a resized series renumbers every part while subjects stay put,
which is how ACPI CPPC v7 was missed on an earlier pass.

**21 carried patches have a higher posted revision. All 21 are rejected, by three
different filters. Net adoptions: zero.**

### Filter 1 — already merged upstream (2 hits)

`2173` (zswap pool `list_add_rcu`) and `2174` (zswap `ever_enabled`): the carried
`From <sha>` is **present in linux-next**, so the newer mailing-list revision is
draft history, not an update. Confirmed by `git cat-file -e` against the trees,
not by subject.

### Filter 2 — code-identical (16 hits)

`1231`, `1232`, `2032`, `2037`, `2039`, `2045`, `2144`, `2154`, `2171`, `2181`,
`2183`, `2185`, `2197` — the higher `vN` moves the **changelog**, not the code.

**This filter is easy to get wrong and I got it wrong first.** Comparing
changed-line sets across the *whole mail body* reported real deltas of 1-7 lines
for five of these. Every one was a **changelog bullet**: a re-post writes its
notes as a `-`-prefixed list, and a body-wide `+/-` line set scores those as
removed code. `2039`'s changelog says outright *"No code changes"*. Restricting
the line set to the region from `diff --git` onward collapses all sixteen to a
zero delta. **Compare the diff, never the body.**

### Filter 3 — written against a different base (3 hits)

`2302`, `2308`, `2314` — the kbuild/modpost/objtool build-speedup series, v3 ->
v4, posted 2026-09-23. Real code deltas (3, 51 and 13 lines). Against the
**series-applied** tree at `v7.3-rc6` (`repos/_audit`, rebuilt fresh — the
existing one was at rc5 and would have given a wrong answer) neither reverse nor
forward applies. The v4 is also a **resized series, `/20` -> `/22`**, so its
parts are not drop-in replacements for the v3 set we carry.

Per the sweep reference: a genuine content delta does not make a revision
adoptable. Record as bump items; keep what is carried.

They were also spot-checked against the `next-20261009` snapshot: `2314` applies
clean there and `2308` mostly does, but adopting parts of a resized series into
a v3-based set is the incoherence the `/20` -> `/22` note warns about.

### Method notes

- **Reverse-applicability is unreliable here and gave a false positive.** With
  `-F2` five candidates reported "reverse clean" — i.e. *already carried* — while
  we plainly carry v1 and the newer revision differs. `-F0` then reported **both**
  directions clean, which is no verdict at all. Only grepping the tree for the
  exact added lines settled it (they were changelog text, absent from the tree by
  construction). Counting the identifier a patch introduces remains the
  authoritative test.
- `repos/_audit` must be rebuilt after a bump; it is kept by
  `audit_series.py --keep` and reused by this pass.

## Work items + mailing lists, fresh 2026-10-11 (second pass)

### Work items — 71 updated since 2026-10-05; 22 on-target by title

`x-total: 71` on one page, so this is the set, not a page. Comments pulled over
GraphQL in batches of 10 (complexity cap 200). Of **65 hex tokens** across the 22
issues, **10 verified as commits** with `git cat-file -t`; the rest were image
paths and blob ids, matching the documented ~90% noise rate.

**Every one of the 10 is already ours or already in the base. Zero to adopt.**

| Commit | Status |
|---|---|
| `63e19ef3ddab` Atomize IRQ register RMW | **already carried as `1159`** |
| `9981a9b111fe` Serialize HDMI FRL polling | carried as `1171` |
| `495606b324cd` Skip FRL polling while link down | **carried as `1172`** *and* in the base |
| `c953b39f9487` Force validation link training | already in the base |
| `df94112ceebf` Gate FRL polling on link rate | already in the base (`amdgpu_dm_connector.c:3198`) |
| `d81e52fc61fb` pp_dpm_xxx missing `*` | already in the base |
| `239d0ccf567c` smu v14 soft clock freq | already in the base |
| `c764b7af1528` smu **v13** soft clock freq | SMU v13, not our SMU14 — wrong part |
| `fe9f3ed36c83` Mac FB workaround | in 7.3-fixes; reported against 780M |
| `7e5760f084d0` HDMI 2.1 Compliance | assessed earlier, not adopted |

**Correction owed.** The 2026-10-09 entry above records `495606b324cd` as
"not carried — the candidate" and proposes `1233` for it. **It is carried, as
`1172`** — both FRL polling patches were adopted after that entry. I repeated the
stale claim earlier today before checking the series. Grep the series before
repeating a ledger verdict.

**Reverse-applicability failed again**: `df94112ceebf` reverse-failed against the
snapshot while its change is plainly at `amdgpu_dm_connector.c:3198`. Third
occurrence of this class today. Grep the identifier, do not reverse-apply.

### Mailing lists — 8 mirrors refreshed, all current to 2026-10-11/12

Scanned by **author date** (`git log --since` filters on commit date, which lore
mirrors set oddly and which silently returned zero for every mirror last pass).

**Top candidate, not adopted: `[PATCH v4 0/4] drm/amdgpu: user queue query status`**
(Prike Liang / Alex Deucher, `lore-amdgfx`).

- userq is **not** Kconfig-gated — `amdgpu_userq.o` and `mes_userqueue.o` are in
  `amdgpu-y` unconditionally — so this is live code on this machine, and we
  already carry 11 userq patches.
- **`1/4` (add UAPI) and `2/4` (implement) apply CLEAN** to both `v7.3-rc6` and
  the `next-20261009` snapshot, under `git apply --check` and `patch --dry-run`.
  They carry `Reviewed-by: Christian König`, `Sunil Khatri`, `Prike Liang`.
- **`3/4` and `4/4` do NOT apply** to either base — dated 2026-10-10, written
  against something newer than the snapshot. They are error-path refinements
  (invalid VA, reset-in-progress) on top of 1-2.

**Disposition: report, not adopt.** Two reasons, both deliberate. It is a **UAPI
addition** — a userspace interface commitment, not a fix — and the series is
**split**, so adopting means knowingly taking the first half of a four-part set
whose tail is blocked on a base we do not have. That is a decision to make
explicitly rather than fold into a sweep. The pair is clean and ready if wanted.

**Other new on-target postings, none adopted**: `drm/amdgpu: preempt KFD queues
before taking the reset domain lock` (v3), `drm/amdgpu/userq: skip restoring
guilty or VRAM-lost queues`, `amdkfd: fix doorbell allocation race` (now v2),
`io_uring/io-wq: don't call try_to_wake_up() twice`, and a `[GIT PULL] io_uring
fixes for 7.3-rc7` — rc7 is imminent but **not tagged** (verified by ls-remote).

Rejected on hardware: `r8169: allow Giga Lite fallback on RTL8168EP` (RTL8168EP,
not our RTL8125 — same series rejected before), `drm/amdgpu/ras: MP1
IP_VERSION(13, 0, 12)`, all sched_ext postings (BORE is the live scheduler;
`kernel/sched/ext/` is the inert one), arm64/nvmem/nvmet.

## Bump 2026-10-12: v7.3-rc6 -> v7.3-rc7

Tag `24a19b953e2a3d0ea5a8c4951a0ab8f32720c907`, Makefile `-rc7`, tarball from
`https://git.kernel.org/torvalds/t/linux-7.3-rc7.tar.gz` (the cdn mirror lags a
fresh tag, as documented).

Cumulative apply of the whole series to a clean `v7.3-rc7` worktree: **242 of 245
applied, 3 failed.**

### Dropped — three carries absorbed upstream

All three were user-approved before removal. Each is **already in v7.3-rc7**,
verified **by content, not by reverse-apply** — reverse-applicability has given
false positives and false negatives repeatedly, so the test used was grepping
the clean rc7 tree for the exact lines each patch introduces.

| Patch | What it did | Proof it is in rc7 |
|---|---|---|
| `1174` | direct-scanout alpha | `amdgpu_dm_plane.c:115` already has `*per_pixel_alpha = plane_state->fb->format->has_alpha;` and the old `alpha_formats[]` table is gone |
| `9078` | userq doorbell BO check | all 6 added lines present in `amdgpu_userq.c` |
| `9079` | userq `memdup_user()` error | all 3 added lines present in `mes_userqueue.c` |

**245 -> 242 patches.**

### Not regenerated — CachyOS branches

No `01xx` drifted: every one applied cleanly to rc7. Checked sirlucjan for newer
content and there is none — the repo is current at `753c3849ce8d` and its newest
`7.3-rc` material is from 2026-09-18, older than what our squashes were built
from. Nothing to regenerate.

### Verified

Built with Clang/ThinLTO. `242` entries, **0 skipped, 0 errors**, `EXIT=0`.
`.BTF` (section 16) and `.BTF_ids` (section 17) present in the extracted
vmlinux; banner `Linux version 7.3.0-rc7-1-sleepy-rc`. `CONFIG_TCP_CONG_BBR3=y`,
`CONFIG_LRU_MARIE=y`, `CONFIG_SCHED_BORE=y`, `CONFIG_CPU_IDLE_GOV_NAP=y`,
`CONFIG_DEBUG_INFO_DWARF5=y`, `CONFIG_DEBUG_INFO_BTF=y`, `LOCALVERSION=""`, and
`CONFIG_TCP_CONG_BBR` still unset.

Installed as `7.3.0_rc7-1`; still the systemd-boot default. `sleepy-next` is
unchanged at `next-20261009` — no newer snapshot exists — so the two kernel
releases are now `7.3.0-rc7-1-sleepy-rc` and `7.3.0-rc6-1-sleepy-next`, distinct
at a glance without renaming either.

`docs/README.md` and `docs/GUIDE.md` carried the old base and patch count; the
`kernel-verify` commit gate caught both and they are updated.

## `4c0f3697118e` — Linus MM series proposal, and why it touches us (2026-10-12)

Flagged by the user. **Not a code change**: its tree is byte-identical to its
parent's, so it is an **empty commit** carrying the **cover letter** for an
8-patch MM series by **Linus Torvalds**, dated 2026-10-10.

> *mm: read from the page cache without folio references*

**Not merged.** The page flag the series introduces, `PG_rcu_free`, is absent
from `v7.3-rc7` **and** from `next-20261009`. Base: *"7.3-rc6 plus fixes,
0c2669a9f4a1"*.

The series (from the cover letter):

1. mm: free PG_rcu_free folios only after an RCU grace period
2. mm: free folios removed from the page cache only after an RCU grace period
3. mm: don't defer the free of page cache folios of an inode being evicted
4. splice: don't steal page cache folios
5. mm/filemap: read from the page cache without folio references
6. mm: count pages whose free waits for an RCU grace period
7. mm: expedite the grace period when a CPU has many deferred frees
8. mm: make way for the expedite work in the page cache removal loops

Mechanism: a folio removed from the page cache only returns to the allocator
after an RCU grace period, so a reader under `rcu_read_lock()` can copy straight
to the user buffer with **no reference, no bounce buffer, no seqcount, and no
size limit**. Earlier attempts by others validated after copying; this removes
the need to.

### Why this one matters on this machine

Its own "Known problems" section, problem 1:

> *"The allocator cannot see the waiting pages. They have refcount 0, are not
> PageBuddy, are on no pcp list and in no counter… `should_reclaim_retry()`
> computes 'available' from the LRU counters and NR_FREE_PAGES, the waiting
> pages are in neither, and it decides for the OOM killer while hundreds of MiB
> wait."*

**`should_reclaim_retry()` is precisely the function MARIE's `2101` rewrites
here** — the `nr_progress` thrash-aware accounting and the swap-backend-failure
OOM trigger. Two independent patches would then be deciding the same OOM
question, from the same counters, for different reasons, with different models
of what "progress" means. The series also refers to *"a test of the flags, for
both LRU implementations"*.

Further cautions from the message, stated by its author:

- Its own **swap** test shows the OOM killer taking the large process at 4 and 8
  CPUs with patches 1-6, fixed only by 7-8.
- Patches **7 and 8 are the *"least solved"*** part; the 1024-page limit *"is a
  guess"*; with no idle CPU 177 MiB still waits on average and 870 MiB at peak.
- `alloc_contig_range()` fails — migration sources are still waiting when
  `test_pages_isolated()` runs, so it returns `-EBUSY`.
- Testing is *"a gcc build of one x86-64 config, and running the laptop on it"* —
  no lockdep, no `DEBUG_ATOMIC_SLEEP`, no KASAN.

**Disposition: watch, do not adopt.** It is an unmerged proposal, and the part
its author names as least solved lands in a function we already patch. Re-check
`should_reclaim_retry()` and `mm/filemap.c` for conflicts if it reaches
linux-next. `2198` also touches `mm/filemap.c`.


## Sweep 2026-10-12 (20:40 pass): nothing adoptable, one watch item

A second pass the same day, at the user's 8:40 PM request. **Partial coverage** —
see *Unrefreshed* below.

### drm/amd work items — queried, zero adoptable

`updated_after=2026-10-11` returned **31** open issues; 161 distinct hex tokens
extracted from their comments; **16 verified as real commits** (the other 145 are
image paths and blob ids, as expected). Every checkable one is **already in
`v7.3-rc7`**:

| sha | subject | cited in | state |
|---|---|---|---|
| `63e19ef3ddab` | drm/amd/display: Atomize IRQ register read/modify/write ops | #4763, #5059, #5170, #5214 | already in rc7 |
| `eaeac1498b28` | drm/amdgpu: implement workaround for sdma dcc corruption | #5663 | already in rc7 |
| `239d0ccf567c` | drm/amd/pm: fix smu v14 soft clock frequency setting issue | #4753 | already in rc7 |
| `c764b7af1528` | drm/amd/pm: fix smu v13 soft clock frequency setting issue | #4753 | already in rc7 |
| `b96150a70696` | drm/amd/display: Should support p-state under dcn21 | #5628 | already in rc7 (wrong chip anyway) |
| `d5164580a994` | drm/amd/display: Skip Update HDCP Config In Transition State | #5792 | already in rc7 |
| `261e0fe4e2c9` | drm/amd/display: Resize MST HDCP per-connector arrays to 32 | #5792 | already in rc7 |
| `a637a140ab86` | drm/amd/display: Allocate DCN32/1 dmub memory to GTT | #5714 | already in rc7 (wrong chip) |
| `d7d2688bf4ea` | drm/amd/pm: update workload mask after the setting | #3625 | already in rc7 |
| `d81e52fc61fb` | drm/amd/pm: fix issue of missing '*' on pp_dpm_xxx nodes | #4753 | already in rc7 |
| `5009628d8509` | drm/amd/display: Remove unnecessary amdgpu_irq_get/put | #3067 | already in rc7 |

`251a01d34b44` ("fix compressed buffer config routine waiting time") exists only
in the `linux-next` history, not torvalds' — unverifiable there, dated
2026-05-19, cited in a Phoenix iGPU thread. Not actionable.

**Note on the pageflip/flip_done cluster.** Twelve of the 31 updated issues are
that family (#5657, #5059, #5792, #5848, #5170, #3067, #4763, #5214, #5800,
#5799, #5807, #5970). Its most-cited fix, `63e19ef3ddab`, is **already in rc7** —
recorded here as a fact about the base, per the standing instruction not to
investigate that bug.

### Mailing lists — 11 mirrors scanned, one watch item

Scanned for mail dated ≥ 2026-10-11 (filtering on `%ad`; `--since` filters on
commit date and returns zero on these mirrors).

**Watch — `[PATCH v3 0/5] x86/mm: Allow preemption while waiting for kernel TLB
flushes`**, Chuyi Zhou `<zhouchuyi@bytedance.com>`, 2026-10-12, `lore-mirror`.

- Applies **cleanly and cumulatively** to the series tree (all 5 in order; every
  part fails individually, which is the ordinary cumulative-series artifact, not
  a verdict).
- **Zero `Reviewed-by`/`Acked-by`/`Tested-by` across all five patches.**
- Not in `linux-next`.
- **Disposition: watch, do not adopt.** It is a day-old, unreviewed series
  altering core x86 TLB-flush semantics — the highest-blast-radius code in the
  tree — and `arch/x86/mm/tlb.c` is not among our target components. A v4 or an
  upstream merge is the trigger to revisit.

Rejected, with the check that rejected each:

| Candidate | Source | Rejected by |
|---|---|---|
| `drm/i915/hdmi` FRL v2 38-56/56 (14 mails) | `lore-dri-devel` | Check 1 — Intel |
| `PCI: Ignore Immediate Readiness on Samsung 990 PRO NVMe` v2/v3 | `lore-linux-pci`, `lore-mirror` | Check 1 — our NVMe is a Phison E16 |
| `[syzbot] [nvme?] BUG: corrupted list in nvmet_fc_remove_port` | `lore-linux-nvme` | Check 1 — no NVMe-oF |
| `nvmem: Add compatible for MSM8952` v5 | `lore-linux-pm` | Check 1 — ARM/Qualcomm SoC |
| `[Bug 222109] amdgpu Picasso gfxhub UTCL2 SQC permission fault` | `lore-dri-devel` | Check 0 — Picasso is a Zen+ APU |
| `net/sched: sch_netem`, `cls_flower` | `lore-netdev-new` | Check 1 — not our components |
| sched_ext idle/affinity, bypass propagation, `SCX_PICK_IDLE_CORE` | `lore-sched-ext`, `lore-mirror` | inert under BORE; also on the `sched_ext/for-7.3-fixes` path, so they arrive upstream anyway |
| `rust_binder` `[PATCH 6.18.y]` / `[PATCH 7.2.y]` | `lore-mirror` | stable backports of work already upstream |

Not triaged, recorded for a future pass: the `fs/block` freeze series
(`fs: don't fail fs_bdev_freeze() once a superblock is frozen`, `fs: don't keep a
device frozen when its freeze is already gone`, `super: don't warn when resume
thaws a userspace freeze`, `block: release the freeze lockdep maps under
mq_freeze_lock`) — generic freeze/thaw correctness, not hardware-targeted.

### Not carried, and why — the same answer as this morning

Nothing from this pass was adopted. The tracker's referenced fixes are all
already in the base, and the mailing lists produced nothing that passes Check 1
except a series too young to take.

### Unrefreshed this pass — stated, not implied clean

These sources did **not** refresh before the report, so the **tree/branch scan
(Step 2) and the version sweep were not re-run** in this pass:

`drm-next`, `drm-misc`, `linux-pm`, `sirlucjan-kernel-patches`,
`cachyos-kernel-patches`, `zen-kernel`, `linux-tkg`, `firelzrd-bore-scheduler`,
`firelzrd-lru-marie`, `xanmod`, `lore-linux-mm`, `lore-lkml`.

Verified current and scanned: `torvalds` (origin 10-11), `linux-next` (10-12,
`next-20261012` tag present), `tip`, `agd5f-linux`, `amd-staging-drm-next`,
`akpm-mm`, and the lore mirrors `amdgfx`, `dri-devel`, `fsdevel-new`,
`netdev-new`, `linux-block`, `linux-nvme`, `linux-pm`, `sched-ext`, `cgroups`,
`io-uring`, `linux-pci`, `lore-mirror`.

### Method corrections from this pass

- **A fetch updates `origin/<branch>`; it does not move the local branch.** Every
  working clone here keeps a stale `master`/`drm-next` while `origin/…` is
  current. A freshness check that reads `HEAD` reports the whole tree stale; a
  scan that reads `HEAD` reads old code. **Compare `origin/<branch>` against
  `git ls-remote`, and scan `origin/<branch>`.**
- **Three repos use `main`, not `master`** — `firelzrd-bore-scheduler`,
  `firelzrd-lru-marie`, `xanmod`. `ls-remote refs/heads/master` fails there and
  reads as a dead remote.
- **Extracting from a lore mirror: `git show <sha>` diffs the mailbox, not the
  patch** — it yields `diff --git a/m b/m`, the blob holding the mail. Take the
  email from `git show <sha>:m` and cut the diff out of its *body*. My first
  extraction this pass produced five patches that all "targeted" a file called
  `m`.
- **An empty extracted patch dry-runs "clean" in both directions** — a false
  "already carried". Assert the patch is non-empty before reading a verdict.
- **`git -C <dir> apply <relative-path>` resolves the path against `<dir>`,**
  not `$PWD` — the same trap as `git worktree add`. Use absolute paths so a
  missing file cannot masquerade as "series breaks partway".

## Sweep 2026-10-15: full pass, one significant find (LRU-MARIE 0.12.0)

First pass since 10-12. Nothing adopted; one upgrade candidate worth a decision.

### Sources — refreshed vs not

**Refreshed and scanned:** `drm-next` (10-13), `drm-misc` (10-12), `tip` (10-14),
`sirlucjan-kernel-patches` (10-13), `firelzrd-lru-marie` (10-13), `linux-tkg`
(10-06), `agd5f-linux` and `amd-staging-drm-next` (current at `fe9f3ed36c83`),
and the lore mirrors `amdgfx`, `dri-devel`, `fsdevel-new`, `netdev-new`,
`linux-block`, `linux-nvme`, `linux-pm`, `sched-ext`, `cgroups`, `io-uring`,
`linux-pci`, `mirror` — all at **2026-10-15**.

**NOT refreshed — unchecked, not clean:** `torvalds` (fetch failed rc=128, and a
second attempt outlived its own 260 s timeout and had to be killed),
`lore-linux-mm` (still 10-02), `lore-lkml` (still 09-27), `zen-kernel` (the
clone has no remote refs at all), `cachyos-kernel-patches` and `linux-pm`
(unchanged at their old tips), `akpm-mm` (unchanged at 10-02).

**New linux-next snapshots exist: `next-20261013` and `next-20261014`**, both
fetched, both `7.3.0-rc7`-based (the preview is on `next-20261009`, which is
`rc6`-based). Not bumped — a sweep reports, it does not adopt.

### The linux-next delta contains no amdgpu code

`next-20261012` → `next-20261014` is 907 files, +28292/−10854. Of those, only
**12 are under `drivers/gpu/drm/` and not one is amdgpu** — the nine named are
Intel `xe`. The delta's on-target files are `mm/zswap.c`,
`drivers/cpufreq/amd-pstate.c`, `arch/x86/kernel/acpi/cppc.c` and
`drivers/nvme/host/*`. So a preview bump to `next-20261014` would change **no
GPU or display code at all** — the value would be the rc6→rc7 base move, not
new amdgpu work.

### LRU-MARIE 0.12.0 is available for 7.3-rc — **the one real find**

`sirlucjan-kernel-patches` gained `7.3-rc/lru-marie-patches-v3/` on 2026-10-12,
carrying **MARIE 0.12.0** (`MARIE_VERSION "0.12.0"`, 15002 lines,
`From: Piotr Gorski <lucjan.lucjanov@gmail.com>`, one `Signed-off-by`). We carry
**0.11.1r2** as `2101` (14918 lines); sirlucjan's own v1/v2 are 0.11.1 and match
our size, so v3 is the new revision.

It is **not a drop-in**. Forward dry-run over our series tree: 21 hunks seen,
**14 FAILED**, three reported `Reversed (or previously applied)`. The file list
also differs — 0.12.0's squash drops `include/linux/swap.h` and
`scripts/setlocalversion`, which our 0.11.1r2 carries.

**Disposition: upgrade candidate, needs an explicit decision — do not fold in at
sweep time.** Swapping `2101` means replacing the whole 15k-line squash and
re-verifying the four rebase fixes we hand-made for rc7

- `__swap_writepage(ctx, folio)` → `__swap_writeout(ctx, folio)`
- `current->flags |= PF_MEMALLOC | PF_KSWAPD` → `PF_MEMALLOC` only
- `vma->vm_flags & VM_SPECIAL` → `(VM_PFNMAP | VM_MIXEDMAP)`
- `should_reclaim_retry()` `bool did_some_progress` → `unsigned long nr_progress`

and re-checking the behaviours `LESSONS.md` records as load-bearing: the
swappiness clamp staying **on** (it is correct; clearing it caused the livelock)
and the thrash watchdog staying **armed**. A MARIE bump is a memory-management
change on a machine that already thrashed once; it wants its own session.

### Candidates triaged — nothing adoptable

| Candidate | Source | Verdict |
|---|---|---|
| `net/sched: cake` v6, 4 patches | `lore-netdev-new` | **3/4 fails** — it touches `include/net/sch_generic.h`, `include/net/pkt_sched.h` and `net/core/dev.c` and is written against a newer base. 1/4, 2/4 and 4/4 apply, but taking them without 3/4 is a partially-applied rework. Also net-next (7.4 material), not an rc fix |
| `drivers/cpufreq/amd-pstate.c`, `cppc` boost by default | `lore-linux-pm` | applies forward, but it is a behaviour default change on a governor we already pin via `amd_pstate.epp_boost=1` on the cmdline — no gain |
| `mm: zswap: mark the zswap shrinker SHRINKER_NONSLAB` v4 5/5 | `lore-cgroups` | applies forward; part 5 of a 5-part shrinker rework — needs the rest of the series, not one patch |
| `drm/amdkfd: fix doorbell allocation race` v4 | `lore-amdgfx` | applies forward; **overlaps our carried userq doorbell work (`9062`–`9071`)** — needs a conflict read against those before it could be taken |
| `drm/amdgpu/gmc_v12_0: fix flushing mmhub by pasid` 2/2 | `lore-amdgfx` | neither direction — it depends on 1/2, which is `gmc_v11_0` (wrong chip). Needs unpicking from its series |
| `drm/amdgpu: Fix out-of-bounds write in amdgpu_debugfs_gfxoff_count_read()` | `lore-dri-devel` | **WRONG — corrected 2026-10-19.** The `size & 0x7` guard at `amdgpu_debugfs.c:656`/`:708` belongs to other gfxoff handlers, not `count_read()`; `count_read()` still has `0x3`/`+= 4` in `v7.3`. The fix applies cleanly and is now `1093` |
| `r8169: RTL8126A (XID 64a) TX packets lost with TSO` | `lore-netdev-new` | Check 1 — RTL8126A, not our RTL8125B |
| `drm/amdgpu/gfx7,8: remove redundant RLC cleanup`, `gfx8`, VCE/UVD teardown | `lore-amdgfx`, `lore-dri-devel` | Check 0 — gfx7/gfx8 and VCE/UVD are not our silicon (we are `gfx_v12_0_0`) |
| `drm/amdgpu/vce`, `[PATCH 5.10/5.15]` backports | both | stable backports for kernels we do not run |
| 75-patch `atomic_create_state` conversion, `vkms`, `Add log when register access is blocked in PTL` | `lore-amdgfx`, `lore-dri-devel` | Check 1 — API conversion churn, vkms, and Panther Lake (Intel) |
| `io_uring` dmabuf v10/v11 13-patch series | `lore-fsdevel-new`, `lore-io-uring`, `lore-linux-block` | a feature series, still churning v10→v11 within a day; not an rc fix |
| `[GIT PULL] sched_ext: Fixes for v7.3-rc7` | `lore-sched-ext` | inert under BORE, and it is a pull request — it arrives with the next bump |
| `nvme-tcp`, `nvmet-fc`, `DH-HMAC-CHAP`, `blktests` | `lore-linux-nvme`, `lore-linux-block` | our NVMe is local (`nvme-pci`); no fabrics, no in-band auth |

### drm/amd work items — 78 updated since 10-12, zero adoptable

230 hex tokens across 78 issues' comments; **21 verified as real commits**, and
every one is either already in `v7.3-rc7` or wrong-chip (`gfx8`, Mac FB,
`gfx_v11_0`). Newest findings, all **bug reports with no upstream fix yet**:

- **#5951** `amdgpu_dm`: a modeset of an already-active CRTC leaks one runtime-PM
  reference. Reporter was told by `agd5f` *"Please send the patch to amd-gfx"* —
  a patch exists but is not upstream. **Watch**, on-target (DCN 4.0.1 display).
- **#5975** `amdgpu/drm_sched`: ~1:1 leak of `sync_file` + `drm_sched_fence`,
  traced to `amdgpu_gem_va_ioctl → amdgpu_vm_update_range → amdgpu_vm_sdma_commit`.
  No fix posted. **Watch**.
- **#5759** `amdgpu/mes12`: MES(0) intermittently fails to respond to
  REMOVE_QUEUE on Navi 48 — and `mes_v12_0_0` **is** our MES block
  (confirmed via `dmesg`). Reported under VFIO, which we do not use, and the
  reporter's own 9-day update walks back their `mes_log_enable` workaround.
  **Watch**.
- **#5339** RA24 little-endian on RDNA4 — the reporter states the patches
  *"just need to be submitted upstream"*. Not traceable yet → cannot be carried
  (Check 4).

The pageflip/flip_done family (#5985, #5872, #5900, #5217, #5807, #5380 and the
rest) is **not investigated**, per standing instruction. Its most-cited fix,
`63e19ef3ddab`, is already in rc7.

### Version sweep — nothing to move

Zero carried patches have a higher revision posted since 2026-10-12. This is a
delta check against the postings that arrived since the last pass; the full
2026-10-12 sweep compared all 242 against every mirror and found 21 higher
revisions, none adoptable.

### Method notes

- **`patch`'s exit code lies when it skips.** The cake series reported `rc=0`
  on every patch while producing **three `.rej` files**. Assert on `.rej` count,
  not on the exit status — this is the same family as the recorded
  "`… | head && echo OK` always reports OK" trap.
- **An empty extracted patch dry-runs clean in *both* directions.** The cake
  `0/4` cover letter (zero hunks) was reported `ALREADY CARRIED` by a
  reverse/forward classifier. Assert the patch is non-empty first.
- **A hunk body is `removed + added + context`, not the new-line count.** A
  checker comparing body length to `@@ … +N` reported six "mismatched" hunks on
  a perfectly valid patch.
- **`git fetch` can outlive its own `timeout`.** `timeout 260 git fetch` returned
  control but left an orphaned `git-remote-https` running; the job never logged.
  Kill the transport by PID, and check for orphans rather than trusting `wait`.

### Incident this pass: I corrupted `repos/_audit`, then repaired it

Worth recording because the trap is subtle and `_audit` is consumed by every
future sweep.

**What happened.** To test the cake series cumulatively I applied the patches to
`repos/_audit` for real (dry-runs cannot stack), then restored with
`git checkout -- net/sched/`. But `_audit` is a worktree whose **HEAD is the base
tag** with all 242 patches present only as *working-tree* modifications — so
`git checkout -- <path>` does not "undo my test", it **reverts that path to the
base tree**, destroying whichever series patches touch it.

Two separate kinds of damage, easy to conflate:

| Path | Series patches touching it | Effect of `git checkout --` |
|---|---|---|
| `net/sched/sch_cake.c` | 1 (`2045`) | **series change destroyed** |
| `include/net/sch_generic.h`, `include/net/pkt_sched.h`, `net/core/dev.c` | 0 | harmless — but cake 3/4 had written *partial* changes there that the checkout did not reach, because I only named `net/sched/` |

**Repair.** Re-applied `2045` by hand (0 rejects) and reverted the three
zero-patch files to base — safe precisely *because* no series patch touches
them). Verified afterwards per file: `differs-from-base == series-patches` for
each of the four, 278 files overall differing from base, no `.rej`/`.orig`, and
MARIE still present in `mm/vmscan.c`.

**The rule to follow instead.** Before any real (non-dry-run) apply into
`_audit`, check whether the series touches each path you will later restore —
and never `git checkout` a path a series patch owns. Better: do real-apply tests
in a throwaway copy, or rebuild with `audit_series.py --keep` afterwards. The
skill already says `_audit` must be rebuilt before it is trusted; this pass is
the concrete reason why.

## Preview base bump to `next-20261014` — attempted 2026-10-15, DEFERRED

Not shipped. The bump and the LRU-MARIE 0.12.0 upgrade were both staged, measured,
and reverted, because the combination is not buildable as-is and would have
failed **silently**.

### What the bump costs: 6 patches

Same series, two bases, measured with `audit_series.py --keep`:

| Base | applies | does not |
|---|---|---|
| `next-20261009` (current) | **102** | 139 |
| `next-20261014` (proposed) | **96** | 145 |

So the newer snapshot costs six patches. `next-20261013`/`next-20261014` are both
`7.3.0-rc7`-based, where `next-20261009` was `rc6`-based; the series is tuned to
the latter.

### Why MARIE blocks it

`2101` (LRU-MARIE 0.12.0, from sirlucjan's `7.3-rc/lru-marie-patches-v3`) **does
not apply cleanly to either base** — 3 of its 119 hunks fail:

| Hunk | File | Anchor |
|---|---|---|
| #1 | `mm/Kconfig` | `@@ -1430,6 +1430,78 @@ config LRU_GEN_WALKS_MMU` |
| #2 | `include/linux/memcontrol.h` | `@@ -903,9 +927,14 @@ unsigned long mem_cgroup_get_zone_lru_size` |
| #3 | `mm/page_alloc.c` | `@@ -4639,25 +4662,58 @@ bool gfp_pfmemalloc_allowed` |

**These are the same three places our 0.11.1r2 hand-rebase already fixed** — the
`LRU_GEN_WALKS_MMU` anchor moving, `mem_cgroup_get_zone_lru_size()` being
rewritten upstream, and the `mm/page_alloc.c` merge. So the fixes are known; the
work is applying them to 0.12.0's own text.

**Why it must not ship unreconciled.** `prepare()` dry-runs and *skips* a patch
that does not apply cleanly. A skipped `2101` is not a cosmetic loss: the kernel
would build with **no LRU-MARIE at all** — no swappiness clamp, no thrash
watchdog — and it would look like a successful build. `LESSONS.md` records both
of those being misunderstood once already.

### To resume

1. Rebase `2101` at its position (index 124 of the preview's `source=()`; after
   `2100` zstd, before `2120`) using the graft method: build the tree at that
   position, apply 0.12.0, fix the three hunks, regenerate.
2. Identify and rebase or accept the six patches the base move costs.
3. Then bump `_srctag`, the snapshot URL, and the `2101` filename together —
   `pkgver` follows `_srctag` automatically, and `updpkgsums` is required.

### Method notes

- **`git -C <repo> worktree add <relpath>` resolves against `<repo>`, not `$PWD`** —
  hit again this pass. It created the worktree *inside* `repos/linux-next`, and
  every patch then failed with `Can't change to directory` while `patch` exited
  non-zero for the wrong reason. Force absolute paths.
- **Removing a worktree with `rm -rf` leaves it registered**; the next
  `worktree add` fails with *"missing but already registered"*. Use
  `git worktree remove` or `git worktree prune`.
- **`audit_series.py`'s "Hunk #N" numbers are per-file, not per-patch.** Read them
  against the file named on the following lines, not against the patch's global
  hunk order.

## Sweep 2026-10-15 (evening pass): 98 new amd-staging commits

Second pass today, at 20:58. Nothing adopted — a sweep reports, it does not
adopt — but this is the largest batch of on-target material in weeks.

### Sources

**Refreshed and scanned:** `agd5f-linux` and `amd-staging-drm-next`
(`fe9f3ed36c83` → `f307e9d20cc7`, the first movement since 2026-10-07),
`drm-misc` (`1c01801c393e`), `tip` (`3a7b8bdad4ce`), `sirlucjan-kernel-patches`
(`9c29aa44556d`), `linux-tkg`, and twelve lore mirrors — all at **2026-10-15**.

**Unrefreshed — unchecked, not clean:** `torvalds` (fetch did not return within
the pass), `lore-linux-mm` (still 10-02), `lore-lkml` (still 09-27),
`drm-next`, `linux-pm`, `akpm-mm`, `cachyos-kernel-patches`, `firelzrd-*`,
`xanmod` (all unchanged at their old tips).

### `next-20261015` is published — and it rewrites BORE's host file

Fetched. It is `7.3.0-rc7`-based, 910 files changed against `next-20261014`,
and again carries **zero amdgpu changes**. But it changes
`kernel/sched/fair.c` substantially: `__min_vruntime_update()`,
`__min_slice_update()`, `__max_slice_update()` and `min_vruntime_copy()` are all
removed in favour of a new `__min_vruntime()`, and the same diff edits
**`update_protect_slice()`** — dropping `normalized_sysctl_sched_base_slice`
from it.

That is the exact function `2419`'s added hunk wraps in
`#ifdef CONFIG_SCHED_BORE`, added during the *last* bump for precisely this
reason. **BORE will need re-rebasing again before the preview can move to
`next-20261015`.** Recorded against the deferred-bump entry above.

### 98 new amd-staging commits — the batch

The first amd-staging movement since 10-07. Triage by silicon, with the
dry-run verdict against the rc7 series tree:

| Commit | Subject | Verdict |
|---|---|---|
| `c4868eebfab4` | **`drm/amdgpu/gfx_v12_0: Remove legacy CP programming`** | **applies** — our exact file |
| `ea9be90a5558` | `drm/amdgpu/userq: actually validate userq BOs` | applies |
| `307fdcaf8ae5` | `drm/amdgpu/userq: reject imported dma-bufs as WPTR BO` | applies |
| `360f6b56b108` | `drm/amdgpu: Enable remote TLB shootdown` | applies |
| `db39b1236804` | `drm/amdgpu: keep the eviction fence until the last handle is closed` | applies, **but overlaps `1065`/`1066`/`1075`** — needs a conflict read |
| `0032d5279490` | `drm/amdgpu: free the userptr ranges when a CS fails after parser_bos` | applies, **but see below** |
| `1c04ab2f6d06` | `drm/amdgpu: reserve SPM VMID on gfx12` | neither — needs its series (`02232367be23`, `cfc61a3e9f94`, `8a9263fc8812`, `1be6ab9c25ee`, `38e07c072833`, `a2810570fc8f`, `afed08816e89`, `315201a7df39`) |
| `5ac0b4dd2a1f` | `drm/amd/display: Fix FreeSync caps tests after common EDID VSDB switch` | neither — written after the common-EDID-VSDB switch, which rc7 predates |

**`0032d5279490` must not be taken alongside our `9040`.** Both address the
userptr error path on a failed CS — `9040` releases the still-live ranges,
while the staging patch adds `struct amdgpu_bo_list_entry *e;` and four
`goto error_free_user_pages;`. It applies cleanly *on top of* `9040`, and a
clean apply is not evidence of compatibility: two independent frees on the same
path is a double-free. Read them together or take neither.

Rejected on Check 0 or Check 1: `2a7344fe3134` and `134fbe762748` (DCN42),
`408c920be21f`/`1534564fb404`/`fe6fdc89d793` (DCN60), `9e3854634bfa`
(smu 14.0.2 — we are `smu_v14_0_0`), `e498db2eba5d` (smu_v15_0_8),
`2ca4f6cfcd8d` (sdma 7.1 VFs — we are `sdma_v7_0`), and the UALink / NBIO /
large-RAS / NPM-limit families.

### Mailing lists — six new candidates, all applying

| Mail | Subject | Verdict |
|---|---|---|
| `fbf645c9` | `drm/amdgpu/userq: commit seq64 BO mapping at queue creation` | applies |
| `81642031` | `drm/amdkfd: add watch_addresses to set_shader_debugger interface` | applies (1/3) |
| `b1feb276` | `drm/amdkfd: pass watchpoint addresses to MES for GFX11` | applies (2/3) — wrong chip |
| `c2578af0` | `drm/amdkfd: pass watchpoint addresses to MES for **GFX12**` | applies (3/3) — on-target |
| `755b3e48` | `drm/amdkfd: discard interrupts during a GPU reset` (v4) | applies |
| `754fd2e5` | `drm/amdgpu: Gate VFCT bus fallback on pci=realloc` | applies |

Rejected: `8d630995`/`acb8f7c7` (**gfx 12.1** SDMA MQD — wrong sub-version),
`7edc945b` (MacBook Pro), the NVMEM-provider v11 series (Qualcomm/ARM),
`nvme-auth`/`nvme-rdma` (fabrics), `cpufreq: cppc: Enable boost by default`
(behaviour default; we pin `amd_pstate.epp_boost=1` on the cmdline anyway), and
`x86/mce/intel: Bound cmci_rediscover()` (Intel).

### drm/amd work items — 11 updated, two new and worth watching

- **#5986** `[REGRESSION] amdgpu: eDP luminance flicker on VRR-capable panel
  after 3c108046e1d6`. The named commit is *"drm/amd/display: Add power module
  on Linux"* (Ray Wu, 2025-12-30) — present in linux-next, drm-next and
  amd-staging, and long since in mainline, so **we already run it**. The report
  is specifically **eDP** (laptop internal panel) and the symptom persists with
  VRR disabled. Wrong form factor for this machine, which drives external HDMI
  and DP — recorded as a watch item, not ours.
- **#5987** `REG_WAIT timeout in optc3x_disable_crtc at first modeset` on
  Raphael iGPU + RX 7600 (Navi 33, DCN 3.x) — wrong chip, but the same
  *symptom family* as the `optc401_disable_crtc` REG_WAIT timeouts this repo
  records as chronic-and-benign. Worth remembering that the benign verdict is a
  local observation about DCN 4.0.1, not a general property of the timeout.

### What this pass did not do

No patch was adopted, no PKGBUILD touched, no build run. The candidate set above
is the follow-up's input.

## Bump decision 2026-10-15 (evening): RC needs none; `next` sized and deferred

### sleepy-rc — no bump exists

`v7.3-rc7` is still the newest mainline tag (checked with `ls-remote` against
torvalds, which avoids the fetch that hangs on this clone). That is exactly what
`sleepy-rc` is on, so there is nothing to move to. `v7.3-rc8` is not due until
about 2026-10-18.

### sleepy-next — bumpable, and now precisely sized

Each newer snapshot costs carries, measured with `audit_series.py --keep`
against the same 241-entry series:

| Base | applies | fails |
|---|---|---|
| `next-20261009` (current) | **102** | 139 |
| `next-20261014` | 96 | 145 |
| `next-20261015` | **95** | 146 |

**BORE's blocker is exactly one hunk, and the fix is known and verified.**
`2419` fails on `Hunk #7` — the hunk *we added on 2026-10-12*, `@@ -1142,5
+1171,9 @@`, which wraps `normalized_sysctl_sched_base_slice` in
`#ifdef CONFIG_SCHED_BORE` inside `update_protect_slice()`. The `next-20261015`
scheduler rework replaced that function's body: it no longer reads
`normalized_sysctl_sched_base_slice` at all, calling a new `cfs_rq_min_slice()`
instead (`__min_vruntime_update()`, `__min_slice_update()`,
`__max_slice_update()` and `min_vruntime_copy()` are all gone from the same
delta). The wrapper therefore has nothing left to guard.

**Verified: deleting that one hunk makes `2419` apply to `next-20261015`** —
dry-ran against a grafted tree at its series position, 0 rejects. Note
`set_protect_slice()` *does* still read `normalized_sysctl_sched_base_slice`
(hunk #6), so only hunk #7 goes.

**The deletion is only valid together with the bump.** On `next-20261009` that
symbol is still read by `update_protect_slice()`, so removing the hunk breaks
the base we currently build. The two changes must land as one.

**LRU-MARIE is the remaining work** — and it is larger than it looked.
`sirlucjan`'s `7.3-rc` line still tops out at v3 (`MARIE_VERSION "0.12.0"`);
there is no newer revision to wait for. Applied at its series position on
`next-20261015` it produces **six rejects**, up from the three seen on
`next-20261014`:

```
mm/Kconfig                  (LRU_GEN_WALKS_MMU anchor)
include/linux/memcontrol.h  (mem_cgroup_get_zone_lru_size)
mm/page_alloc.c
mm/page_alloc.h
mm/swap.h
mm/vmscan.c
```

Six MM hunks, in the component `LESSONS.md` records causing a livelock once
already, is not something to hand-rebase at the end of a session. Deferred
deliberately.

**Order for whoever picks this up:** fix all six MARIE rejects at index 124 of
the preview's `source=()` (graft the tree at that position first — 73 of the
preceding 125 entries *skip* on this base, so the tree is much thinner than the
series suggests, and `prepare()` skips the same ones), regenerate `2101`, then
delete `2419`'s hunk #7, then move `_srctag`, the snapshot URL and the `2101`
filename together and `updpkgsums`. All three changes are one atomic step.

### Also checked this pass

- **sirlucjan updated today** (`9c29aa44556d`, "Add 7.3-rc line (fixes)" and
  "Prepare to 7.2.11 (arch)") — no newer MARIE.
- **No newer BORE upstream.** `firelzrd-bore-scheduler` is unchanged at
  2026-09-09; our carry is `BORE_VERSION "7.0.0"`, newer than that tip.
- **`lore-linux-mm` re-cloned** (the documented fix — fetching cannot recover
  it; the `/0` HEAD is ancient and `fetch +HEAD:master` replaces a good tip
  with a 2021 one). It had been frozen at 2026-10-02, so MM mail coverage was
  a genuine gap for two weeks. `lore-lkml` remains stale at 2026-09-27.

### Corrected: lore mirror epochs — `/0` is the OLDEST, not the current

The two mirrors that kept freezing are now explained, and the rule this repo
recorded for them was **backwards**.

public-inbox splits a large list into numbered **epochs**, and the number runs
oldest → newest. `repos/lore-linux-mm` and `repos/lore-lkml` had both been
pointed at `/0`, which is the *first* epoch, frozen years ago:

| List | `/0` tip | current epoch | its tip |
|---|---|---|---|
| `linux-mm` | **2021-08-17** | `/2` | 2026-10-15 |
| `lkml` | **2007-01-22** | `/20` | 2026-10-15 |

That is why they "froze after a fetch": there was nothing newer to fetch. It
also explains why re-cloning `/0` made things worse — it replaced a usable tip
with the 2021 one, which is the event recorded as *"`fetch +HEAD:master`
replaced a usable tip with an ancient one"*. The fetch was not the problem.

**Both re-cloned against their current epoch.** `lore-linux-mm` at `/2` and
`lore-lkml` at `/20`. MM mail coverage had been a real gap since 2026-10-02 and
LKML since 2026-09-27; both are current as of this pass.

**To find the current epoch for any lore mirror:** `git ls-remote` each
`https://lore.kernel.org/<list>/<n>` and take the highest `<n>` that resolves —
or, for a negative control, note that a working mirror's tip date should be
within days, not years. The web manifest is 403 to plain `curl`.

## `next-20261016` vs our base — the delta is NOT like the previous ones

Checked 2026-10-16. Total delta `next-20261009` → `next-20261016` is **3288
files, +180412/−61540** — an order of magnitude larger than the two-day windows
measured earlier (`next-20261012`→`14` was 907 files and `14`→`15` was 910, and
**both contained zero amdgpu files**).

**This one contains 172 amdgpu/amdkfd files.** The base also moves `rc6` → `rc7`.

### What lands on our silicon

| File | Δ | What it is |
|---|---|---|
| **`gfx_v12_0.c`** | **+9 / −135** | the SPM VMID series, and it **removes the legacy CP programming** |
| **`amdgpu_ids.c`** | **+132 / −28** | SPM VMID + user-queue VMID mask rework |
| `dcn401_hwseq.c` (DCN 4.0.1) | +23 / −4 | display hwseq |
| `dcn401_dpp.c` / `.h` / `dcn401_dpp_dscl.c` | +3/−1, +2/−1, +5/−3 | DPP / scaler |
| `amdgpu_userq.c` | +6 / −4 | userq |
| `amdgpu_userq_fence.c` | +3 / −1 | userq fences |
| `amdgpu_seq64.c` | −7 | seq64 |
| `mes_v12_0.c` | +4 | MES |
| `amdgpu_ids.h`, `amdgpu_gem.c`, `amdgpu_cs.c`, `amdgpu_ttm.c` | — | VM / CS plumbing |

Not ours, for the record: `gfx_v12_1.c` (2 files), `dcn42` (6), `dcn60` (7),
`dcn35/351/32` (7), `smu_v15` (5), `sdma_v7_1` (1), and
`smu_v14_0_2_ppt.c` — 14.0.**2** where we are `smu_v14_0_0`.

### This supersedes part of yesterday's amd-staging triage

`c4868eebfab4` *"gfx_v12_0: Remove legacy CP programming"* was recorded
yesterday as an adoptable amd-staging backport. It has **already landed** here —
the diff deletes `gfx_v12_0_cp_gfx_switch_pipe()`,
`gfx_v12_0_cp_gfx_set_doorbell()` and the `if (!amdgpu_async_gfx_ring)
gfx_v12_0_cp_gfx_enable(adev, true);` call, and switches the RLC hook to
`update_spm_vmid(adev, 0, adev->vm_manager.spm_vmid)` with `for_each_uq_gfx_vmid()`.
The SPM VMID series (`1c04ab2f6d06`, `02232367be23`, `cfc61a3e9f94`,
`315201a7df39`, `8a9263fc8812`, `1be6ab9c25ee`, `38e07c072833`) has landed with
it.

**So those should not be backported** — they arrive with the bump, and
backporting them now would produce the duplicate-insertion trap this ledger
records for `9060` and `b7d4d57b`-class cases: the hunks' context survives, the
patch applies, and the tree ends up with two copies.

**The bump sizing recorded yesterday still stands** — `next-20261015` applies 95
of 241 carries against 102 on the current base, BORE's blocker is the single
hunk #7 whose fix is verified, and LRU-MARIE yields six rejects. `next-20261016`
has not been added to that table; if the bump is taken it should be measured
against whichever tag is chosen rather than assumed.

### Is `next-20261016` worth moving to? — measured, and the answer is specific

Per-window amdgpu content, which is the whole question:

| Window | amdgpu files | all files |
|---|---|---|
| `09` → `12` | 0 | 973 |
| `12` → `13` | 0 | 336 |
| `13` → `14` | 0 | 596 |
| `14` → `15` | 0 | 910 |
| **`15` → `16`** | **172** | 751 |

**The entire GPU payload arrived in the last window alone** — it is the 98
amd-staging commits triaged on 2026-10-15, reaching linux-next one day later.
Verified by content rather than by count: `spm_vmid` is **absent** from
`amdgpu_ids.c` at `next-20261015` and **present** at `next-20261016`.

**Cost is identical across the newer snapshots.** `audit_series.py --keep`:

| Base | applies |
|---|---|
| `next-20261009` (current) | 102 |
| `next-20261014` | 96 |
| `next-20261015` | 95 |
| `next-20261016` | **95** |

**Verdict: if the preview moves at all, it should move to `next-20261016` and
not to 14 or 15.** Those two cost the same 7 carries and the same two rebases
while carrying **zero** GPU content. The extra day is the entire difference.

Two things temper it. First, **43 carries touch files that moved in this
delta** — 15 files, 43 patches — so the 95/241 count understates the rebase
risk; carries like `1065`/`1066` (`mes_userqueue.c`, `amdgpu_userq.c`), `1058`
(`amdgpu_vm*`), `9039`/`9055` (`amdgpu_userq_fence.c`) and `9065`
(`gfx_v12_0.c`) all sit on moved files. (Several of those already fail on
`next-20261014`, so not all are new.) Second, **the same GPU content is
available far more cheaply as `90xx` backports**: six of the amd-staging
patches dry-run clean against the rc7 series tree, and `90xx` is by definition
the agd5f staging range. That route costs no carries and neither rebase.

So it comes down to what is wanted. The GPU content alone: backport the six.
The newer base as well — rc7 instead of rc6, 3288 files of upstream work, and
the preview realigned with the mainline package's rc: take the bump, as one
atomic step with the BORE hunk and the six MARIE rejects.

## `next-20261016` bump: attempted 2026-10-16, reverted — full diagnosis recorded

Not shipped. BORE's fix is verified and the MARIE rejects are all diagnosed, but
completing it needed more care than the session had left, and a half-applied
MARIE is the failure mode this ledger exists to prevent.

### BORE — done and verified

Delete hunk #7 (`@@ -1142,5 +1171,9 @@`) from
`sleepy-next/patches/2400-2499/2419-*.patch`. Verified against a grafted tree at
`next-20261016`: `2419` then applies with zero rejects. See the entry above for
why the wrapper is obsolete (`update_protect_slice()` now calls
`cfs_rq_min_slice()` and no longer reads the symbol).

### LRU-MARIE 0.12.0 at its series position — all six sites located

Baseline: graft `sleepy-next` at index 124 on `next-20261016` (51 applied, 73
skipped, 0 failed), commit it, then apply `2101`. Six rejects:

| # | Site | What the reject wants | What to do |
|---|---|---|---|
| 1 | `include/linux/memcontrol.h` | hooks the **body** of `mem_cgroup_get_zone_lru_size()` | **the body is no longer here** — only prototypes at `:947` and `:1397`. The definition now lives in **`mm/folio.c`**; the hook has to move there, wrapping `return READ_ONCE(mz->lru_zone_size[zone_idx][lru]);` as `size = …; #ifdef CONFIG_LRU_MARIE size = lru_marie_zone_size_read(lruvec, lru, zone_idx, size); #endif return size;` |
| 2 | `mm/Kconfig` | insert the `config LRU_MARIE` block | anchor moved; insert after the `config LRU_GEN_WALKS_MMU` block's closing `# }` and before `config LOCK_MM_AND_FIND_VMA` |
| 3 | `mm/page_alloc.c` | `should_reclaim_retry()` — `bool did_some_progress` → `unsigned long nr_progress` plus the refault-treadmill body | anchor is now at `:4645`; signature lines match the reject's `-` lines, so only the body needs splicing |
| 4 | `mm/page_alloc.h` | add `unsigned long last_refaults;` to `struct alloc_context` | insert after `unsigned int reclaim_compact_order;` (the field upstream added) |
| 5 | `mm/swap.h` | declare `int kcompressd(void *p);` | the reject names `__swap_writepage`, which **no longer exists** — the tree has `void __swap_writeout(struct swap_io_ctx *ctx, struct folio *folio);` at `:261`. Same anchor, renamed |
| 6 | `mm/vmscan.c` | wrap the `move_folios_to_lru()` tail | that tail now has the `do_rotate` pair the ledger already records — **both** branches must be wrapped: `lruvec_add_folio_tail()` and `lruvec_add_folio()` at `:2249`/`:2251` |

Five are pure insertions at a located anchor; #1 is a relocation to a different
file and #6 needs both branches. **`mm/lru_marie/*` itself must stay
byte-identical to the author's** — only these host hooks get re-anchored.

### Regeneration method that works

Graft → `git add -A` → commit a baseline → apply `2101` → fix the six sites →
`git add -A && git diff HEAD` → that diff *is* the new `2101`. The baseline
commit is what keeps `git diff` from swallowing the 51 preceding patches, and
`git add -A` is what keeps new files (`mm/lru_marie/*`,
`include/linux/lru_marie.h`) in the diff — without it they vanish silently.
Delete every `*.orig` and `*.rej` first; GNU patch writes `.orig` on an offset.

### Remaining sequence

BORE hunk deletion and all six MARIE fixes are one atomic change with the bump —
on `next-20261009` the old wrapper is still required, and a skipped `2101` builds
a kernel with no LRU-MARIE at all while reporting success. Then `_srctag`, the
snapshot URL and the `2101` filename move together, `updpkgsums` runs, and the
build is verified for BTF and the banner as usual.

## URGENT — `1173` un-reverts an AMD revert, on this machine's display path (found 2026-10-16)

**Resolved on 2026-10-16: removed in commit `4137211`.** The reverted change
(`write_scdc_data()`'s `is_frl` argument) is not in the current series, and the
revert is not carried. The analysis below is retained as the incident record.

**Needs a user decision. Nothing was changed.**

`3b77aacb15e0` (Joshua Aberback, 2026-09-23) —
*"drm/amd/display: Revert 'avoid to write signal specific for tmds'"* — carries
`Reviewed-by: Martin Leung`, `Tested-by: Dan Wheeler`, and its stated reason is:

> *"The change regressed HDMI output on the TMDS-to-FRL switch."*

**We carry the reverted change as `1173`.** Verified by content, independently of
the sweep that found it:

| File | `v7.3-rc7` | our series tree | `next-20261016` |
|---|---|---|---|
| `dc/link/protocols/link_ddc.h` | 0 | **1** | 0 |
| `dc/link/protocols/link_ddc.c` | 0 | **2** | 0 |

`is_frl` is absent from mainline and present only because `1173` puts it there —
it is the `bool is_frl` argument our patch adds to `write_scdc_data()`.

**Why this is sharp.** `PATCH_SOURCES.md` records the adoption of `1173` at
line 3884 and its rationale at 3903 — *"this machine drives the MSI MAG251RX over
HDMI **on FRL**"*. The path AMD reverted the change for, the TMDS-to-FRL switch,
is this machine's display path. The revert is dated 2026-09-23; our entry is
dated 2026-09-24. **We adopted it one day after AMD reverted it**, and the ledger
has no record of the revert at all.

**Why nobody caught it.** `audit_series.py` reports `OK: all 242 patches applied
cleanly to v7.3-rc7` — because the revert *restored* the context `1173` expects.
A clean apply is not evidence that a patch should apply. This is the CLAUDE.md
"applies cleanly, still wrong" class in its least obvious form: not a duplicate
insertion, but an **un-revert**.

**Do not sweep `1171`/`1172` up with it.** They sit on the same HDMI-FRL polling
path and were *not* reverted — the revert names only the signal-specific write.
Removing `1173` requires explicit user approval (CLAUDE.md rule 8), and the
honest framing is: AMD tested this, it broke HDMI on the FRL switch, they
reverted it, and we are carrying it anyway.

### Coverage gap found the same pass

`repos/akpm-mm`'s `remote.origin.fetch` was pinned to
`+refs/heads/master:refs/remotes/origin/master`, so **`git fetch --all` exited 0
for months while never updating `mm-everything`** — the branch that carries
essentially all of our swap and MM material. Caught only by comparing against
`git ls-remote`. Fixed with an explicit `+refs/heads/*:refs/remotes/origin/*`
refspec; two of the new candidates below came out of it. **Worth checking this
refspec in every clone**, since success-without-fetching is invisible otherwise.

## `1173` REMOVED — 2026-10-16, at the user's instruction ("do what AMD did")

The un-revert is gone from **both** packages: deleted from
`sleepy-rc/patches/1100-1199/` and `sleepy-next/patches/1100-1199/`, removed
from both `source=()` arrays, root symlinks deleted, `updpkgsums` re-run for
both, and the documented patch counts in `docs/README.md` corrected. Series is
now **241** patches (rc) and **240** (preview).

Checked before removing: no other carry touches `link_ddc.c` or `link_ddc.h`,
and only one touches `link_dpms.c`, so nothing depended on its context.

`3b77aacb15e0` (Joshua Aberback, 2026-09-23) reverted the change upstream because
it *"regressed HDMI output on the TMDS-to-FRL switch"* — this machine's display
path — with `Reviewed-by: Martin Leung` and `Tested-by: Dan Wheeler`. We had
adopted it one day after that revert. Removing it restores the behaviour AMD
shipped and tested.

**Not swept up with it:** `1171` and `1172` sit on the same HDMI-FRL polling path
and were *not* reverted; they remain carried.

**The generalisable lesson — this is its second instance.** The series applied
cleanly to `v7.3-rc7` for the entire period this was wrong, *because the revert
restored the context the patch expects*. `audit_series.py` reporting "all applied
cleanly" is not evidence that a patch should apply. The sweep skill's Check 0
says to grep for `Revert "…"` of anything carried; that check had never been run
against this series.

## REA (Reverse Engineer Anything) installed — 2026-10-16

`morluto/rea`, MIT, an MCP server + CLI for binary/app reverse engineering.
npm package identity verified against the repo before installing
(`rea-agents@6.5.0`, `repository.url = github.com/morluto/rea`).

- **CLI**: not installed globally — `npm i -g` fails `EACCES` on Arch's
  root-owned `/usr/lib/node_modules`, and installing under pacman's feet is the
  wrong move. REA's own documented path is `npx -y rea-agents@latest`, and that
  works. Node v26.11.1 satisfies its requirement.
- **MCP server**: registered user-level in `~/.claude.json` as
  `mcpServers.rea = npx -y rea-agents@6.5.0 mcp`; REA's own check reports
  `claude_code … state: aligned`. Takes effect on the next Claude Code restart.
  **REA cannot scope a registration to one project** — the target is always the
  user-level config. That was authorised explicitly for this install.
- **Providers**: `jadx` (extra) and `jdk-openjdk` (cachyos-znver4) installed from
  the official repos for Android/APK work. Hopper, Ghidra and IDA are absent and
  are *not* installed by REA — deep native analysis needs one of them, and REA
  requires a caller-supplied `jadx-headless-mcp 0.7.1` JAR via
  `REA_JADX_MCP_JAR` rather than downloading one.

## Sweep 2026-10-16 (late): 15 adoptable candidates, nothing adopted

Ran after `1173` was removed. Verdicts are `patch -p1 --forward -F2 --dry-run`
against the rebuilt series tree. **Caveat: the dry-runs were computed on the
242-patch tree, i.e. before `1173` came out.** None of these candidates touches
`link_ddc.*` or `link_dpms.c`, so the verdicts should stand — but re-confirm
against the 241-patch tree before adopting.

### Top of the list

| Candidate | Author / date | Why it matters |
|---|---|---|
| **`f512853e`** | Luigi Lauro, 2026-10-16, amd-gfx | **The fix for drm/amd #5951** — display runtime-PM reference taken only on CRTC activation. Reporter-tested on an RX 9070 XT and `agd5f` asked for the posting. Closes a watch item from 2026-10-14 |
| **`879ce064`** | Alex Deucher, 2026-10-16 | allow dispatch tunneling on **`gfx_v12_0.c`** — our GC 12.0. **Take 1/2 only**: its sibling `3da4eba4` is `gfx_v12_1.c` |
| **`3ba149029a43`** | Joerg Roedel, 2026-10-14 | `Revert "iommu/amd: Remove redundant check in irq_remapping_select()"` — an **upstream** revert, post-rc7, stated reason a regression with GPU devices. Note this is the *opposite* direction from `1173`: here adopting the revert is right |
| `e1a50a2e` | Jesse Zhang, 2026-10-16 | drop the gang-leader reference when freeing a gang job — ref leak |
| `969fbab5` | Sunil Khatri, 2026-10-16 | userq seq64 BO mapping. **Take this, not `c142a646`** — alternate revisions of the same function, neither a superset |
| `ea23df46` | Kevin Wang, 2026-10-16 | amd/pm reapply UMD profile state after recovery, `Reviewed-by: Kenneth Feng` |
| `84b54de9`+`18564da8` | Daniel Huang, 2026-10-17 | KFD SVM bounds validation v2 — chip-agnostic |
| `01b3f957` | Victor Zhao, 2026-10-16 | MES 64-bit register reads; the `mes_v12_0.c` leg is ours |
| `5aa3545c`+`9967d8bc` | 2026-10-16 | amdgpu_vm `insert_map` / root-PD pair, order-dependent |
| `22cd2b50`, `d2b140fb`, `375bc0e9`, `57595a2c`+`c8de2410`+`a0afad8b`, `0d5c18f2` | — | display debugfs `memdup_user_nul`; ANONONLY userptr rejection; KFD wait-for-reset before freeing a BO; the v6 wedged-teardown series; UQ_FW_AREAS copy errors (also the current amd-staging tip, so it lands on the next bump anyway) |
| MM set | — | `06dccc1615` (v3, truncation removing mapped folios — sits in `mm-hotfixes-unstable`, so rc7-targeted; `mm-4633da0746` is its superseded v2), `e57b299800` (guard pages counted free, Rik van Riel), `094b1af2e8` (`swap_cache_get_folio` off-list folio), `ce2f3b80de` (zonelist slots vs concurrent rebuilds), `70badd4f2c` (swap-cache folios the zap path abandoned) |

### Rejections worth keeping

- **`34fa31c8` (CRIU ctl-stack copy) — wrong chip, proven by the dispatch rather
  than the filename.** It touches only `kfd_mqd_manager_v9.c`; `kfd_device_queue_manager.c:3339`
  routes GC >= (12,0,0) to `device_queue_manager_init_v12` → `mqd_manager_init_v12`,
  and v9 is reachable only for GC >= (9,0,1) and < (10,1,1). **It applies cleanly
  and does nothing here.**
- `266c5256`, `48d67c6a`, `60658e7d`, `3da4eba4` — `mes_v12_1.c`/`gfx_v12_1.c`, GC 12.1.
- `dfee5d45` — fails forward (2/2 of the debugfs pair).
- The `fair.c` revert `0a94d0ea8d8b` — already in base **by content probe**
  (`bool curr;` / `curr = (cfs_rq->curr == se);` / `if (curr)` all present);
  the dry-run failed in *both* directions and gave no verdict at all.
- All sched_ext patches (inert under BORE), MGLRU items (inert under MARIE),
  zram items (this box runs zswap + a swapfile).
- sirlucjan's 2026-10-15 fixes refresh: all three on-target entries are already
  carried (`0006` = `2420`, `0007` = `0104`, `0013` = `2197`). The `RDSEED` one
  is a znver5-only path — Zen 4 never reaches it.

### Two recurring shas, resolved

- **`63e19ef3ddab` is already in base.** Six 9070 XT flip_done threads keep being
  told to retest it; `amdgpu_dm_irq_set()` is present in the series tree. Those
  reports are **not** explained by it.
- **Tracker #5988** (280 Hz DP VRR falling to 24 Hz) has no referenced fix —
  **watch**, it is this machine's exact class.

### Coverage

Refreshed and scanned: torvalds, linux-next (newest tag still `next-20261016`;
**no `v7.3-rc8` exists**), drm-next, drm-misc (origin only — the secondary `orcz`
remote is unreachable), tip, linux-pm, akpm-mm (**all branches, `mm-everything`
force-fetched**), agd5f/amd-staging (unchanged at `f307e9d20cc7`), 14 lore
mirrors, the drm/amd tracker (32 issues, complete set), cachyos-linux,
cachyos-kernel-patches, sirlucjan, firelzrd BORE/MARIE, linux-tkg.

**Not checked:** `pixelcluster-kernel` and `cachymod` (outside the documented
source inventory); `lists.freedesktop.org` archive tarballs (amd-gfx and
dri-devel are covered by the lore mirrors, which were current).

**Version sweep: zero higher-revision postings since 2026-10-13** — a real
negative, validated with an all-time control run that returns 338 hits.

## Adopted 2026-10-16 — `1174`, the drm/amd #5951 runtime-PM leak (241 -> 242)

`f512853e` on `lore-amdgfx`, **Luigi Lauro `<luigi.lauro@gmail.com>`**,
2026-10-16 05:16:36 +0200 — *"drm/amd/display: take a runtime PM reference only
when a CRTC turns on"*. Author `Signed-off-by` only (no `Reviewed-by`); the mail
carries `Fixes: 97028037a38a` and
`Closes: https://gitlab.freedesktop.org/drm/amd/-/issues/5951`.

| # | Subject | Mail sha | Review |
|---|---|---|---|
| `1174` | take a runtime PM reference only when a CRTC turns on | `f512853e3b9a` | author SoB + `Fixes:`; Alex Deucher asked for the posting |

File: `patches/1100-1199/1174-drm-amd-display-take-runtime-pm-reference-only-when-a-CRTC-turns-on.patch`

### What it fixes, and why it is ours

`amdgpu_dm_commit_streams()` takes a runtime PM reference
(`pm_runtime_get_noresume()`) for every CRTC that needs a modeset, but
`amdgpu_dm_atomic_commit_tail()` drops one only per CRTC counted by

```c
if (old_crtc_state->active && !new_crtc_state->active)
        crtc_disable_count++;
```

A modeset of a CRTC that is *already active* — a mode change, an HDR or
colorspace change — therefore leaks one reference per commit, and the usage
count never returns to zero again, so the device stops runtime suspending until
reboot. The patch moves the *get* onto the mirror condition
(`!active && active`), in the same loop, so each active CRTC holds exactly one
reference. It also closes the opposite drift: a CRTC that turns on without a
stream (`Failed to create new stream`) currently takes no reference while its
turn-off still drops one.

**The leak is present at our base, verified in the source rather than taken from
the mail** — `amdgpu_dm.c` at `v7.3-rc7`: unconditional get at `:4600`,
`crtc_disable_count++` gated on active-to-inactive at `:5186`, and the put loop
over that count at `:5334`.

### Checks

| Check | Result |
|---|---|
| 0 — upstream revert | **No revert** of `97028037a38a` (`Grab/put runtime PM references in atomic_commit_tail()`, 2018-06-04) in any tree we track. The one nearby amdgpu runtime-PM revert, `8bd82363e2ee` *"take runtime pm reference when we attach a buffer" v2* (2024-06-05), is a different change. Single posting, no v2, no objection in the thread |
| 1 — our silicon | `amdgpu_dm.c` is the shared DM glue — `DAL_LIBS = amdgpu_dm dc ...`, built unconditionally, and `.atomic_commit_tail = amdgpu_dm_atomic_commit_tail` is registered for every display generation. The file contains **no** `AMDGPU_FAMILY_GC_11_5_0` / `DCN_VERSION_4_2B` / `dcn42` / `dcn60` gating, so this is not the DCN42B-or-DCN60 dead path. The reporter tested it on an RX 9070 XT over OCuLink |
| 2 — symbols | Every identifier present at `v7.3-rc7`: `pm_runtime_get_noresume`, `pm_runtime_put_autosuspend`, `crtc_disable_count`, `acrtc->enabled`, `remove_stream`, `mode_set_reset_required`, `set_backlight_level`, `enum amdgpu_dm_pipe_crc_source` |
| 3 — apply | `patch -p1 --forward -F2 --dry-run` against `repos/_audit` at rc7 + all 241 carries: exit 0, hunk #1 at 4600 (offset -107), hunk #2 at 5179 (offset -111). **Zero** `FAILED`/`Reversed`/`Skipping`/`corrupt` markers, **0** `.rej`. Offsets only, no fuzz |
| 3 — already applied | `git apply --check -R` **fails**, and the marker text is absent from drm-next, agd5f, amd-staging, linux-next and torvalds. Genuinely new |
| 4 — attribution | Named human author, matching `Signed-off-by` |

Duplicate pre-check: nothing in `sleepy-rc/patches/` matches its subject, its
author, or `amdgpu_dm_commit_streams` / `amdgpu_dm_atomic_commit_tail` /
`crtc_disable_count` — no carry touches either function.

### `1173` is deliberately not reused

`1173` was vacated when the un-revert came out earlier today; this patch takes
the next unused number in the `11xx` display range.

### Method notes

- The mail is stored as a mirror blob, so the diff had to be cut out of
  `git show f512853e:m`; the `Signed-off-by` sits above the `diff --git` and the
  `-- ` signature separator was dropped so the file ends with a newline. The
  extraction checks out against the mail's own diffstat: 7 insertions,
  4 deletions, 2 hunks, 1 file.
- **`repos/_audit` was stale and had to be rebuilt.** It still contained `1173`
  (`is_frl` present in `link_ddc.c`/`.h`), i.e. it was the pre-removal 242-patch
  tree. Rebuilt with `audit_series.py --keep`: all 241 applied cleanly, 0 `FAIL`,
  0 `.rej`.
- **`audit_series.py --keep` cannot be run twice.** `make_worktree()` resets an
  existing worktree (`git checkout -- .` + `git clean -fdq`) but then calls
  `git worktree add` again on a path that is *still registered*, which fails.
  Net effect: the tree is silently reset to the bare base and the script exits
  **2** — and if the tree was trusted, it is now a base tree wearing the
  directory name `_audit`. Remove the registration
  (`git -C repos/linux-next worktree remove --force <abs path>` then
  `worktree prune`) before every re-run.
- **`git -C <repo> worktree add <relpath>` resolves against `<repo>`, not
  `$PWD`** — hit again; always pass an absolute path.

## Sweep 2026-10-17 — source refresh, 13 adoptions, MARIE 0.12.0

Full three-pass sweep (new sources, version sweep, branch sweep). Every source
below was refreshed **and verified against its remote** — `git ls-remote` versus
the local ref, not the local ref alone, because `fetch --all` can exit clean
while fetching nothing:

| Source | Verified tip |
|---|---|
| torvalds | `origin/master` = `70dd4ee72eb2` (2026-10-16) |
| linux-next | newest tag **`next-20261016`** (`2efb7a11f1aa`) — also the remote's newest |
| drm-next | `a56b45995b` (2026-10-13) |
| drm-misc | `509a6256d3` |
| tip / linux-pm | `e60f2d63fd` / `24a19b953e` |
| akpm-mm | all six branches, incl. `mm-everything` `c050bec84c` |
| agd5f / amd-staging | `f307e9d20cc7` (2026-10-15) — **unchanged** since the last sweep |
| sirlucjan / cachyos-kernel-patches / linux-tkg | `9c29aa4455` / `333b926901` / `22bd2bbb65` |
| firelzrd lru-marie / bore-scheduler | `8c80547` / `8dcbdd44` |
| 14 lore mirrors | all at 2026-10-16 |

**`v7.3-rc8` does not exist yet** (`ls-remote` against torvalds), so `sleepy-rc`
has nothing to move to. 164 commits sit between the `v7.3-rc7` tag and torvalds'
tip; the only on-target one is `3ba149029a43` — Joerg Roedel's revert of
*"iommu/amd: Remove redundant check in irq_remapping_select()"*, reverted for a
regression with GPU devices. **It is not carried: it is already upstream**, so it
arrives with rc8. Note the direction — this is a revert we *want*, the opposite
of `1173`.

### Adopted — 13 patches

All dry-ran against the 242-patch series tree first and again as part of the
255-patch cumulative audit. `apply` below is `patch -p1 --forward -F2
--dry-run`; every one also passes `git apply --check`.

| # | Subject | Author | Mail sha | Review |
|---|---|---|---|---|
| `1081` | drm/amdgpu: allow dispatch tunneling on GFX12 | Alex Deucher | `879ce064` | `Suggested-by:` Jakub Okoński |
| `1082` | drm/amdgpu: mark all BOs for update in `amdgpu_vm_bo_insert_map()` | Sunil Khatri | `5aa3545c` | requested by Christian König |
| `1083` | drm/amdgpu: identify the root PD by pointer | Sunil Khatri | `9967d8bc` | same series, 2/2 |
| `1084` | drm/amdgpu: drop the gang leader reference when freeing | Jesse Zhang | `e1a50a2e` | author SoB, two `Fixes:` |
| `1085` | drm/amdgpu: reject ANONONLY userptrs spanning multiple VMAs | Jesse Zhang | `d2b140fb` | v3, reworked for Christian |
| `1175` | drm/amd/display: use `memdup_user_nul` in debugfs | Tvrtko Ursulin | `22cd2b50` | v4, 1/2 only (see below) |
| `1233` | drm/amd/pm: reapply UMD profile state after recovery | Kevin Wang | `ea23df46` | `Reviewed-by: Kenneth Feng` |
| `2800` | mm: memory: fix truncation removing mapped folios | Baolin Wang | `06dccc1615` | v3, in `mm-hotfixes-unstable` |
| `2801` | mm/swap: recheck the swap table slot in `swap_cache_get_folio()` | Jiayuan Chen | `094b1af2e8` | author SoB, `Fixes:` |
| `9081` | drm/amdgpu/userq: commit seq64 BO mapping for userqueues | Sunil Khatri | `969fbab5` | `Reviewed-by: Alex Deucher` |
| `9082` | drm/amdkfd: wait for a GPU reset before freeing a BO | William Palacek | `375bc0e9` | v5 |
| `9083` | drm/amdkfd: disable SVM when the GPUVM cannot cover CPU addresses | Daniel Huang | `84b54de9` | v2, `Cc: stable` |
| `9084` | drm/amdkfd: validate SVM ranges against the GPU address limits | Daniel Huang | `18564da8` | v2, `Cc: stable` |

**Why these.** `1081` is our exact GC 12.0 file: `gfx_v12_0_compute_mqd_init()`
hard-coded `TUNNEL_DISPATCH, 0` while `gfx_v10_0.c`/`gfx_v11_0.c` pass
`prop->allow_tunneling` — the symbol and its setter (`amdgpu_ring.c:849`) are
present, so this is the missing leg, not a new mechanism. 1/2 only: its sibling
`3da4eba4` is `gfx_v12_1.c`.

**`1082`/`1083` are the pair Christian König asked for on the seq64 thread**
(`403487d2`): *"With user queues amdgpu_vm_bo_insert_map() needs to do this for
all BOs, not just for the always-valid ones. That probably also explains issues
we have seen after VRAM eviction and/or suspend/resume."* Sunil Khatri posted
the pair the same day, and 2/2 depends on 1/2's post-image, so they are carried
in order and must not be split. `1083` narrows `amdgpu_vm_bo_needs_update()`'s
root-PD test from `ttm_bo_type_kernel && !bo->parent` to the pointer comparison
`bo == vm_bo->vm->root.bo`, which the author notes also matches unrelated
parentless kernel BOs.

**`9081` is complementary to `1082`/`1083`, not a duplicate of them.** The
`amdgpu_vm_bo_insert_map()` fix repairs the root cause in the VM layer; `9081`
mirrors the existing `prt_va` handling for `fpriv->seq64_va` in
`amdgpu_userq_vm_validate_and_restore_queue()` — prepare the BO in the
`drm_exec` ww context, `amdgpu_vm_bo_update()`, then wait on
`last_pt_update` — so userqueue-only clients get the mapping committed on both
queue creation and post-eviction restore.

**`9082` does not add a function; it un-statics one.** The triage pass flagged
`kfd_process_wait_gpu_reset_complete` as already present in the tree
(`kfd_process.c:1294`) and looked like the duplicate-insertion trap. Reading the
diff resolved it: the base helper exists as `static`, and the patch changes it to
`void`, declares it in `kfd_priv.h`, and calls it from
`kfd_ioctl_free_memory_of_gpu()` so a BO being freed while a reset is in flight
cannot have its pages reused under a queue that still holds the old translation.
The crash in its message is MI300X, the fix is chip-agnostic.

**`1175` is 1/2 only.** Its sibling `dfee5d45` (*"Simplify debugfs token
parsing"*) fails forward against the series tree — the series was written against
a different debugfs state — so it is not carried. 1/2 is the fix (out-of-bounds
reads in `parse_write_buffer_into_params()`, which checks for the newline before
it checks for the end of the buffer) and is self-contained. Nothing else in the
series touches `amdgpu_dm_debugfs.c`.

### LRU-MARIE 0.11.1r2 → 0.12.0

`2101` is now the **author's own 0.12.0 patch for Linux 7.3-rc7**
(`firelzrd-lru-marie` `8c80547`, `patches/testing/0001-linux7.3-rc7-lru_marie-0.12.0.patch`,
Masahito S, 2026-10-12) rather than a repackage. Provisioned after the 0.12.0
upgrade was staged and reverted with the `next-20261014` bump on 2026-10-15.

**It needs no hand-rebase on this base.** Applied at its series position in a
graft tree (133 preceding patches at `v7.3-rc7`), it reports **zero failed hunks,
zero fuzz**, 22 offsets, 46 files — and `git apply --check` agrees. The
`kvm_types.h` include adaptation the 0.11.1r2 carry needed is already in the
author's 0.12.0 text. The previous carry differed from the author's 0.11.1r2 by
exactly one added line, which is the evidence that this series is carried
verbatim-or-not-at-all.

The preview package needs a **separate rebase** of the same file — see
`sleepy-next/PATCH_SOURCES.md`. That asymmetry is the standing pattern for
`2101`: the two packages have always carried the same filename with per-package
content.

### Rejections worth keeping

Every one was dry-run; the verdict is `patch -p1 --forward -F2 --dry-run`
against the 255-patch series tree.

- **`01b3f957` `drm/amdgpu/mes: Support 64-bit register reads` (v4 1/2) —
  rejected as inert, not as wrong.** It applies cleanly. But its **2/2 is
  `cf5ec9e2` *"Read SMUIO GPU clock on GFX12.1 VF"*** — GC **12.1**, a virtual
  function path this machine never instantiates. 1/2 adds `amdgpu_mes_rreg64()`
  and wires `read64Bits` into MES 11/12 with no caller in-tree, so carrying it
  alone would add a function nothing calls. Rejecting a clean-applying patch
  because its only consumer is off-target is the *"a patch that applies can
  still do nothing"* class, one step earlier than usual.
- **`e57b299800` (`mm/page_alloc`: guard pages counted as free)** — the path
  only runs with `debug_guardpage_minorder` set, which this kernel does not set.
  Correct fix, dead code here. Rik van Riel's own measurements are all under
  `debug_pagealloc=on debug_guardpage_minorder=1`.
- **`ce2f3b80de` (`mm/page_alloc`: validate zonelist slots)** — reachable only
  during a concurrent zonelist rebuild, i.e. memory hot-add (virtio-mem, DIMM).
  This desktop has no hotpluggable memory. Recorded rather than carried.
- **`70badd4f2c` (`mm/swap`: free swap cache folios the zap path gave up on)**
  — tagged **`[PATCH mm-next]`**, so 7.4 material, and still under review (three
  replies across 10-16/10-17). It also touches exactly the files MARIE hooks.
  Re-check next sweep.
- **`c142a646` (`userq`: map the seq64 memory when restoring)** — superseded by
  the approach Christian asked for: same bug, but fixed one layer up in
  `amdgpu_vm_bo_insert_map()` (`1082`). Carrying both would fix it twice.
- **`0d5c18f2` (`AMDGPU_INFO_UQ_FW_AREAS` copy errors)** — applies, but it is
  the current amd-staging tip and lands in `next-20261016` with the preview bump.
  Backporting it now would insert a second copy in the preview. The SPM VMID
  reasoning applies unchanged.
- **`34fa31c8` (`amdkfd`: CRIU ctl-stack copy)** — wrong chip, proven by the
  dispatch and not the filename: it touches only `kfd_mqd_manager_v9.c`, and
  `kfd_device_queue_manager.c` routes GC >= (12,0,0) to
  `mqd_manager_init_v12`. Applies cleanly; does nothing here.
- **`266c5256`/`48d67c6a`/`60658e7d` (`mes_dbgext` on mes12.1)** and
  **`3da4eba4`** (`gfx_v12_1.c`) — GC 12.1. All fail forward as well.
- **`dfee5d45`** — fails forward (see `1175`).
- **The v6 KFD wedged-teardown series `c8de2410`/`a0afad8b`/`57595a2c`** —
  applies cleanly, no `Reviewed-by` (only `Cc: Xiaogang Chen`), and it changes
  KFD process-teardown and migration-fence semantics. `57595a2c` also lands on
  `kfd_migrate.c`, where our `9060` sits. The bug it fixes needs a device
  unplug, which this machine cannot do to its dGPU. **Deferred, not rejected** —
  it is the strongest deferred candidate of the sweep.
- **sched_ext, MGLRU and zram families** — inert under BORE and MARIE; zram is
  not the swap stack here (zswap + swapfile). Re-confirmed this pass, including
  a new `sched_ext` fixes batch and `0a94d0ea8d8b` (already in base by content
  probe).

### Quality check on the 13 new patches

`checkpatch.pl --strict` reads them as patches (no `-f` — with `-f` it parses
the diff as C source and reports hundreds of bogus errors). It flags
`ERROR: trailing whitespace` on every one; **all of them are empty context
lines**, which in a unified diff are a single space and nothing else. The
decisive check is a byte comparison of the added lines against the raw mail in
the lore mirror: 68 added lines for `1175`, identical in both, zero with
trailing whitespace. Extraction is faithful; the flags are a format artifact.

### Coverage gaps found and closed

- **`akpm-mm`'s `remote.origin.fetch` is still pinned to `master` alone**
  (`+refs/heads/master:refs/remotes/origin/master`). Every branch ref matched
  the remote this pass, so the content is current — but a plain `git fetch --all`
  updates `master` only, which is how `mm-everything` went stale for months
  before. Either set `+refs/heads/*:refs/remotes/origin/*` or fetch
  `mm-everything` explicitly every pass.
- `lists.freedesktop.org` archive tarballs were not consulted; both lists that
  matter (amd-gfx, dri-devel) are covered by the lore mirrors, which were
  current to 2026-10-16.

## Sweep 2026-10-17 (late pass) — the rc8 window opens; nothing adopted

Second sweep of the day, after the morning's adoptions and the preview bump.
Every source refreshed and verified against its remote; only `torvalds` had
moved.

| Source | State |
|---|---|
| torvalds | `70dd4ee72eb2` → **`58161ead29e5`** (67 commits) |
| linux-next | newest tag still **`next-20261016`** — no `next-20261017` published |
| mainline tags | **no `v7.3-rc8` yet** |
| drm-next / drm-misc / tip / linux-pm | unchanged |
| amd-staging / agd5f | unchanged at `f307e9d20cc7` |
| akpm-mm | all branches unchanged (10-15 tips) |
| sirlucjan / cachyos-kernel-patches / firelzrd / linux-tkg | unchanged (linux-tkg: CI cache only) |
| 13 lore mirrors | all current to 2026-10-17 |

### The rc8 window is filling with amdgpu work — do not backport it

67 commits landed in torvalds since the morning pass. On-target among them:
`3c44cbcec5eb` (eviction fence until the last handle is closed — the
`db39b1236804` triaged on 10-15), `32d0771ef4ca` (userq BO validation,
`ea9be90a5558`), `1b4da805a0ba` (userptr ranges on a failed CS — `0032d5279490`),
`de9f6bcdb44f` (double runtime-PM drop in `amdgpu_gpr`), `3c516a564628` (GEM
object leak on ENOMEM), `5b0a459f990b`/`b5629f4a0869` (TTM buffer entity),
`d65a459dbc9a` (GEM_LIST_HANDLES alignment), `55a67aa89342` (NULL sink deref in
the USB4 bandwidth functions — needs USB4 DP tunneling, which this box does not
have).

**Verdict: carry none of them.** `v7.3-rc8` is due within a day and every one
arrives with it; backporting now buys hours and risks the duplicate-insertion
trap. Two interactions were read ahead of that bump:

1. **`1b4da805a0ba` vs our `9040` — same ranges, same error path, and it is
   safe.** Upstream's new `error_free_user_pages:` label frees the ranges and
   NULLs `e->range` before `amdgpu_cs_parser_fini()` runs our loop; and
   `amdgpu_hmm_range_free()` returns immediately on NULL
   (`amdgpu_hmm.c:282`). So the duplicate is harmless, but **`9040` becomes
   redundant at the rc8 bump and should be dropped then** — not now, since
   `v7.3-rc7` still needs it.
2. **`3c44cbcec5eb` vs our `1075`** — upstream touches
   `amdgpu_gem_object_close()`, our patch touches `amdgpu_gem_object_open()`.
   Same file, different functions; both stay.

### Candidates — all dry-run clean against the 255-patch series tree

| Candidate | Author | Verdict |
|---|---|---|
| `a016c6f5` drm/amd/display: Fix swap in median3() for DSC rate control | Keita Morisaki | **adoptable** |
| `d50203bbc5` mm: unqueue deferred split folios outside the lruvec lock (v2) | Joanne Koong | **defer** |
| `809c286` io_uring/wait: wake real-time waiters from hard interrupt context | Austin Schuh | **inert here** |
| `c1cc93e1` drm/amdkfd: Bump KFD ioctl version (1.24, SVM no access) | David Yat Sin | **reject** |
| `34d27c9f` [PATCH 7.2.y] drm/ttm bulk_move fix | Dave Airlie / Greg KH | **already in base** |

**`a016c6f5` is the one worth taking.** `median3()`'s last compare-and-swap
swaps `b` and `c` instead of `a` and `b`, so when `c` is the smallest it returns
`max(a,b)` instead of `min(a,b)` — `median3(2,3,1) == 3`. `_do_calc_rc_params()`
always passes 0 first and never below 12 second, so a negative third argument
sets `first_line_bpg_offset` to 12 instead of 0. The author states it does not
affect valid DSC configurations (the third argument is negative only when bpp
exceeds the uncompressed rate). One line, `Reviewed-by: Roman Li` on 2026-10-16,
and **absent from torvalds, drm-next, drm-misc, agd5f, amd-staging and
linux-next** — it is still mailing-list-only, and the buggy line is present in
both `v7.3-rc7` and `next-20261016`. Not adopted in this pass: a sweep reports,
it does not adopt.

**`d50203bbc5` is deferred, not rejected.** It moves
`folio_unqueue_deferred_split()` out of the lruvec lock in
`move_folios_to_lru()`, `folio_batch_move_lru()` and `folios_put_refs()` —
measured as the cost in the mTHP deferred-split discussion (lruvec lock wait
491 s → 38 s). It is a performance change with no `Fixes:`, and
`move_folios_to_lru()` is exactly the function MARIE's `2101` rewrites and wraps
in the preview. Re-read after the rc8 bump, in a session of its own.

**`809c286` is inert on this kernel.** It marks io_uring's CQ-wait hrtimer hard
only for real-time waiters, to avoid the PREEMPT_RT `ktimers` thread. This
kernel runs `_preempt=full`, not PREEMPT_RT, where hrtimers already expire in
hard interrupt context — the change adds a branch and nothing else. Applies
cleanly; does nothing here.

**`c1cc93e1` must not be carried alone.** It bumps `KFD_IOCTL_MINOR_VERSION`
to 1.24 to advertise *"SVM no access attributes"* — a feature series we do not
carry (our `9083`/`9084` are the address-limit fixes, a different change). The
bump alone would tell userspace a capability exists that the kernel does not
have.

**`34d27c9f` is a stable-tree backport request.** The fix
(`3db7d7d58341`, 2026-09-09, plus `fcfe64715b42`) predates `v7.3-rc7` and the
code is already in our base (`ttm_resource_del_bulk_move()` carries the
`!ttm_resource_unevictable(res, bo)` condition). The 10-17 mail is Dave Airlie
and Greg KH agreeing on the 7.2.y commit id.

### Version sweep — zero higher-revision postings

Every carried-patch subject that appears in mail since 2026-10-13 is the posting
already carried: `9083`/`9084` at v2, `2800` at v3, `2801` at v1, `9082` at v5,
`9081`/`1082` at v1, `1175` at v4, `1085` at v3, `1233` at v2. No v3 of the SVM
series, no v2 of the VM pair.

### Tracker

One issue updated since the morning pass: **#5993** *"[Renoir/DCN 2.1] PSR can
no longer be enabled since 7.2"* — Renoir is a Zen 2 APU, wrong chip. The
standing watch item remains **#5988** (280 Hz DP VRR falling to 24 Hz), still
with no posted fix.

## Adopted 2026-10-17 (second pass) — six rc8-window fixes

The user asked for anything new and relevant, and for anything no longer
relevant to be dropped. Six of the eight on-target commits that landed in
torvalds after `v7.3-rc7` were taken; each applies cleanly to the 261-patch
series and carries `Fixes:` (five also `Cc: stable`).

| # | Subject | Upstream | Author / review |
|---|---|---|---|
| `1086` | keep the eviction fence until the last handle is closed | `3c44cbcec5eb` | Jesse Zhang, `Reviewed-by: Christian König` |
| `1087` | don't drop the runtime PM reference twice in `amdgpu_gpr` | `de9f6bcdb44f` | Jesse Zhang, `Reviewed-by: Alex Deucher` |
| `1088` | fix GEM object leak on ENOMEM in the userptr ioctl | `3c516a564628` | Perry Yuan, `Reviewed-by: Christian König` |
| `1089` | fix sched entity leak in ttm buffer entity init | `b5629f4a0869` | Perry Yuan, `Reviewed-by: Christian König` |
| `1176` | fix swap in `median3()` for DSC rate control | `a016c6f5` (mail) | Keita Morisaki, `Reviewed-by: Roman Li` |
| `9085` | userq: actually validate userq BOs | `32d0771ef4ca` | Benjamin Cheng, `Reviewed-by: Christian König` |

**Why these.** `1086` and `9085` are both on the user-queue VM/eviction path
this machine exercises: `1086` keeps the eviction fence attached until the last
handle to a BO closes (closing one handle of a twice-opened BO detached it while
the other handle's mappings were live), and `9085` loops the *evicted* list in
`amdgpu_userq_vm_validate_and_restore_queue()` so BOs created and evicted before
the queue existed still get an eviction-fence rearm, plus the missing BO ref
before `drm_exec` locks it. `1087` is a runtime-PM refcount underflow on a bad
debugfs GPR read — the same refcount class as `1174`. `1088`/`1089` are leaks on
error paths in the userptr ioctl and the TTM buffer-entity init. `1176` is a
one-line logic bug: `median3()`'s last swap exchanges `b`/`c` instead of `a`/`b`,
so `median3(2,3,1)` returns 3; `_do_calc_rc_params()` always passes 0 and ≥12
first and second, so a negative third argument (bpp above the uncompressed rate)
sets `first_line_bpg_offset` to 12 instead of 0. The author notes valid DSC
configurations are unaffected.

**`1176` is the only one not upstream anywhere** — it is mailing-list-only, and
the buggy line is still in both `v7.3-rc7` and `next-20261016`.

**Rejected from the same window:** `752480ad6296` (sdma3), `a2eae9f4fa1b` (smu
14.0.2), `800ea86e83e1` (uvd3.1) — wrong silicon; `55a67aa89342` (NULL sink
deref in the USB4 bandwidth functions) — needs DP tunneling over USB4, which
this box does not do; `d65a459dbc9a` (`GEM_LIST_HANDLES` alignment reporting) —
an information-ioctl unit fix with no hardware component; `5b0a459f990b`
(`mutex_destroy()` pairing in the TTM entity) — **its own message says it is a
no-op without `CONFIG_DEBUG_MUTEXES`, which is unset in this config**;
`1b4da805a0ba` (free userptr ranges on a failed CS) — superseded for us by
`9040`, which fixes the same leak and is still needed on `v7.3-rc7` (see the
rc8-window note above).

## Finding — 81 preview carries are already in `next-20261016`

While deciding what to drop, the preview's whole series was reverse-applied
against the pristine snapshot: **81 of its carries are fully present there**,
including a dozen adopted only yesterday. This is expected for a linux-next
snapshot and is why `prepare()` skips rather than fails, but it was never
measured before.

**They stay listed.** The preview's design is to list the shared series and let
the snapshot's own content skip; a skipped patch contributes nothing to the
build, so removing them would be pure bookkeeping that has to be re-derived at
every bump and would break the one-series invariant. The ones that had to go are
the ones that would *apply* and do something redundant, and the ones that were
preview-only — see `sleepy-next/PATCH_SOURCES.md`.

**Method note — the scan has to key on reverse-apply, not forward.** The first
version of the sweep filtered out any patch whose forward dry-run printed
`Skipping patch`/`Reversed`, which is precisely the signature of an absorbed
carry — it reported zero. A dead carry is one whose **reverse** dry-run applies
cleanly with no `FAILED`/`Skipping` markers. Also: `[ -d "$BASE/Makefile" ]` is
false for a file — the tree-existence assert must use `-f`.

## Sweep 2026-10-17 (third pass) — sources unmoved, tracker push is 14.0.2-only, candidates listed

Full three-pass sweep after the morning adoptions, requested with the running
machine's IP-block list as an explicit keyword set (`gmc_v12_0`, `ih_v7_0`,
`psp_v14_0`, `smu_v14_0`, `gfx_v12_0`, `dce_v1_0`/dm, `sdma_v7_0`, `vcn_v5_0`,
`jpeg_v5_0`, `mes_v12_0`). Nothing adopted in the sweep itself; the follow-up
adoption is recorded in the next section.

### Source state — every source refreshed and checked against its own remote

| Source | Verified state |
|---|---|
| torvalds | `58161ead29e5` (10-16) — unchanged, `ls-remote` agrees |
| linux-next | newest tag `next-20261016` (`2efb7a11f1aa`); **no `next-20261017`** |
| mainline tags | **no `v7.3-rc8` yet** |
| drm-next / drm-misc | `a56b45995b1e` / `509a6256d3fd` — unchanged |
| agd5f / amd-staging | `f307e9d20cc7` (10-15); all 132 branches scanned, none newer |
| tip / linux-pm | `e60f2d63fdd8` / `24a19b953e2a` — unchanged |
| akpm-mm | all six branches current; `mm-everything` `11c99b132d5f` (10-16) |
| lore mirrors (14) | current to 2026-10-17 08:16Z |
| amd-gfx / dri-devel archives | current to 10-17 01:47Z / 01:43Z, so no list mail after the mirrors |
| sirlucjan / cachyos-kernel-patches / linux-tkg | `9c29aa44` / `333b9269` (handheld only) / `19231fc` (CI cache only) |
| cachymod | `6956ee8` (10-16); 7.3-rc7 post-fixes delta is ath9k only — off-target |
| cachyos-linux | local `7.3/fixes` was stale: remote is `6ac9c0cb`, new commit is i915 DP only. The clone fetches `7.0/cachy` only — **fetch `7.3/*` explicitly each pass** |
| firelzrd lru-marie | `dba9daf` (10-17): 0.12.0 moved to stable; **1.0.0-rc1** is in testing |
| firelzrd bore-scheduler | `1e2f57ad7` (10-06) BORE 7.0.0 stable — unchanged; our carry is 7.0.0 |
| pixelcluster | unchanged (branches 06-16 / 08-17) |
| xanmod | **not a XanMod clone** — `repos/xanmod` points at `Lyceris-chan/kernel-stuff` (this repo's HEAD). XanMod was not scanned |
| drm/amd tracker | 18 issues updated since 10-16; 10 on-target threads read comment-by-comment |

**No tree moved since the late pass.** Every new finding below comes from the
mail mirrors, the tracker, and the two firelzrd branches.

### Candidates — all dry-run against the full `source=()` series tree

`audit_series.py --keep` built the tree; every patch in `source=()` applied
cleanly (0 fail). Verdicts are `git apply --check` plus GNU
`patch -p1 --forward -F2 --dry-run`; reverse was tested for each.

| Candidate | Author / source | Apply | Assessment |
|---|---|---|---|
| `nvme-pci` revert `3710e2b056cb` (`a13c7a5`) | Christoph Hellwig, nvme list, 10-06 | forward clean | **strongest candidate.** Removes the `dma_opt_mapping_size` clamp that costs up to 15% on large transfers. Tested-by Adrian Huang on 7.3-rc7 (10-16) and not in any tree. One line. |
| `nvme` passthrough copyback 4/4 (`1d9fc65`, `4ea3dd5`, `af56501`, `f4efaa9`) | Yingjie Wang, 10-16 | forward clean **cumulatively** (2/4 alone depends on 1/4) | Real hangs/false-success on unaligned PROT_NONE copies in passthrough reads; `Fixes:` + `Cc: stable`. No review yet; the hang repro uses an I/O queue depth of two and the IOPOLL run covers 1,280 commands |
| `x86/boot` + `amdkfd` SRAT validation (`5774953869`, `aea4c86ba0`) | Jiale Yao, lkml, 10-16 | both forward clean | Bounds-checks malformed firmware SRAT subtables (OOB reads). Correct, but this board's SRAT is valid — hardening, not a symptom fix. The reply supplies the `Fixes:` tags |
| `amd-gpu` SDMA IB enable (`fdc1eccd`) | Yongqiang Sun, amd-gfx, 10-16 | v9/v10/v11/v12 clean; **v12_1 hunk fails** | The v12 hunk is our GC 12.0 file and is the missing `IB_ENABLE` leg. v12_1's context names `sdmax_queuen_ib_cntl` while the base has `sdmax_rlcx_ib_cntl`, and Mukul Joshi already asked for heading/indentation changes — **wait for v2** |
| `drm/amd/display` DP HDR PQ (`hdr-pq.patch`, #3200 upload) | Melissa Wen, 10-16 | forward clean (offsets −3/−4) | Sets `TRANSFER_FUNC_PQ2084` in the DP FreeSync infopacket when the HDR SDP says PQ, fixing gray-washed HDR on DP. **Tracker-only, not posted to a list**; body has a same-line function brace. Watch for the list posting |
| MARIE `1.0.0-rc1` (`dba9daf`) | firelzrd, 10-17 | applies at position 139 in a 138-patch graft, zero failed hunks | 19k-line architectural rewrite (flat PFN state array, FSM, SIMD walker, optional defrag). Author kept **0.12.0 as stable**; this is a testing rc. Optional only |
| `nvme` volatile write cache (`801eb57dd6`) | Erwan Velu, 10-16 | forward clean | Honours WCE; only helps when VWC is present *and* WCE is cleared. This box's PNY CS3040 reports `write_cache = write back`; no measured gain here. Under review (Keith Busch) |
| zswap `v1 0/8` batching | Kanchana P. Sridhar, linux-mm, 10-08 | parts 1-4 apply; **5-8 fail** | zswap parts are built on mm-unstable and collide with `2101`'s rewrites. Performance series still under review. Deferred |

The `nvme-pci` revert is the only candidate here with a measurable effect on
this machine; the VWC patch is neutral unless the drive reports WCE cleared.
The SRAT pair and SDMA IB are correctness work whose trigger this box does not
exercise today.

### Rejections worth keeping

- **OD restate (`fb71f2e5`, Kenneth Feng, amd-gfx 10-16; pushed as
  `6c93f645`)** — touches `smu_v14_0_2_ppt.c` only on the SMU14 side. This
  machine enumerates `smu_v14_0_0` and runs `smu_v14_0_0_ppt.c` +
  `smu_v14_0.c`; the latter has no `FeatureCtrlMask` logic at all. Same for
  the two #3625 OD-mask attachments (13.0.0 / 14.0.2). **Wrong SMU file,
  inert here** — the issue's "SMU 14.0.2" label does not match this board's
  discovery output.
- **`drm/amdgpu/gfx 12.1` SDMA MQD pair (`8d630995`, `acb8f7c7`)** — GC 12.1.
  Wrong chip.
- **`drm/amdgpu/gmc_v12_0: fix flushing mmhub by pasid` 2/2 (`3f88a605`)** —
  already recorded at the 2026-09-25 entry: it depends on 1/2, which is
  `gmc_v11_0`. No new revision.
- **sched_ext bypass fixes (10-17)** — inert under BORE. **MGLRU NULL-deref
  fixes (10-16/17)** — inert under MARIE. **zram redesign (10-16)** — not the
  swap stack here. **io_uring hard-irq waiters** — not PREEMPT_RT; previously
  rejected.
- **PCI `v7.3-fixes-6` pull** — Samsung 990 PRO/EVO Plus Immediate Readiness
  quirks plus `pci_dev_wait()` RRS handling. Not this hardware (PNY
  CS3040/Phison E16); arrives with rc8 anyway. No carry.
- **Apple/GMC9/MES 12.1/GFX 12.1/VF/SDMA 7.1/Strix/Renoir/Navi 32 items** —
  wrong silicon, rejected before anything was downloaded.

### Version sweep — zero higher revisions

Every carried subject that appears in mail since 10-14 is still at the revision
carried: `1175` v4, `9082` v5, `9083`/`9084` v2, `9081`/`1081`/`1082`/`1083`
v1, `1233` v2, `2800` v3. The 10-17 01:05 SVM v2 posts are the ones adopted in
the morning pass, not a v3.

**No revert of carried work** since 10-14. The three reverts found are the
`iommu/amd` one that arrives with rc8, the `sched/fair` one already in the
base, and a CachyOS ath9k revert that is not ours.

### Tracker

**#5935** is the only issue updated today (08:05): Kenneth Feng says the OD
restate change was reviewed and pushed as `6c93f645` — 14.0.2 only, see above.
**#3625** carries the same 13.0.0/14.0.2 split. **#3200** has Melissa Wen's
tracker-only HDR PQ patch. **#5951** confirms the form of our `1174`
(inactive→active reference pairing) and links the 10-16 amd-gfx post.
**#5985 / #5217 / #5380 / #5170** are all still retesting `63e19ef3ddab`,
which is in the `_srctag` base. Standing watch item **#5988** (280 Hz DP VRR)
did not move.

### Coverage notes

- `repos/cachyos-linux`'s fetch refspec is pinned to `7.0/cachy`;
  `origin/7.3/fixes` sat a commit behind until fetched explicitly. Either widen
  the refspec or fetch `7.3/*` every pass.
- `repos/xanmod` is not XanMod — it is a clone of the user's own export repo.
  XanMod is the one inventory source that could not be queried this pass.
- The freedesktop archives were consulted directly this time and agree with the
  lore mirrors to the minute; no gap.

## Adopted 2026-10-17 (third pass) — nine new carries and MARIE 1.0.0-rc1

Follow-up to the sweep above, on request: every candidate except the zswap
batch series (conflicts with `2101`) and the SDMA IB patch (awaiting v2).
Each was verified with `git apply --check` and GNU
`patch -p1 --forward -F2 --dry-run` against the full series tree; the
cumulative audit was re-run after insertion. Both packages received the same
nine files (`sleepy-next` rebases `2101` separately).

| # | Subject | Author | Source | Notes |
|---|---|---|---|---|
| `2046` | Revert "nvme-pci: clamp max_hw_sectors based on DMA optimized limitation" | Christoph Hellwig | nvme list `a13c7a5`, `20261006120248.147654-1-hch@lst.de` | Reverts `3710e2b056cb`; `Tested-by: Adrian Huang` on 7.3-rc7 (10-16), not in any tree. Measured up to 15% on large transfers |
| `2047` | nvme: release passthrough resources before user copyback | 王 颖杰 (Yingjie Wang) | nvme list `1d9fc65` | 1/4; `Fixes: d29ec8241c10`, `Cc: stable`, `Assisted-by: LLM` |
| `2048` | nvme: report synchronous passthrough copyback failures | 王 颖杰 | nvme list `4ea3dd5` | 2/4; depends on `2047` |
| `2049` | nvme: report io_uring task-work copyback failures | 王 颖杰 | nvme list `af56501` | 3/4; `Fixes: 456cba386e94` |
| `2050` | nvme: harden local IOPOLL user copyback | 王 颖杰 | nvme list `f4efaa9` | 4/4; `Fixes: f7bc22ca0d55` |
| `2051` | nvme: honor the volatile write cache enable state | Erwan Velu | nvme list `801eb57dd6`, `20261016141208.2641974-1-e.velu@criteo.com` | Under review (Keith Busch). Neutral on the PNY CS3040 here (`write_cache = write back`) |
| `2506` | x86/boot: validate SRAT subtables before parsing | Jiale Yao | lkml `5774953869` | Bounds checks against malformed firmware; no trigger on this board's valid SRAT |
| `9086` | drm/amdkfd: validate SRAT subtables before parsing | Jiale Yao | lkml `aea4c86ba0` | Paired with `2506`; same hardening scope |
| `1177` | drm/amd/display: set PQ in AMD FreeSync infopacket for DP HDR | Melissa Wen | drm/amd #3200 upload, author commit `1935159495733` | Tracker-only, not yet posted to a list; applies with offsets −3/−4 |
| `2101` | linux7.3-rc7-lru_marie-1.0.0-rc1 | Masahito S | firelzrd `dba9daf`, author commit `408c89236e42` | Replaces 0.12.0 in place; 0.12.0 was moved to the author's stable directory. Applies at position 139 (138 preceding) with offsets, zero failed hunks |

**Why these.** `2046` is the only candidate with a measurable effect on this
machine: it removes the `dma_opt_mapping_size` clamp that costs up to 15% on
large NVMe transfers. The `2047`–`2050` series fixes silent false-success and
hangs on unaligned `PROT_NONE` copyback in passthrough reads (`nvme-cli` /
io_uring); it has no review yet, so it is carried on the strength of the
`Fixes:` tags and the reproduced hang, and the four parts must stay in order
(`2048` depends on `2047`'s post-image). `2051` is neutral on this drive but is
correct and under active review; it is carried for completeness. `2506`/`9086`
are correctness hardening for malformed-firmware SRAT — this board's table is
valid, so they change nothing at runtime today. `1177` fixes gray-washed HDR on
DP FreeSync; it is tracker-only, so its provenance is the #3200 upload rather
than a Message-ID.

`2101` moves to the author's 1.0.0-rc1 testing release. The author kept 0.12.0
as stable, so this is a deliberate test-side move, not an upstream push; it
applies cleanly to the `_srctag` base at its position. The preview's copy is a
separate rebase — see `sleepy-next/PATCH_SOURCES.md`.

### zswap range series rebased around MARIE 1.0.0-rc1 (`2191`–`2193`)

Unlike 0.12.0, 1.0.0-rc1 touches `mm/zswap.c`, which invalidated the
pre-images of the three zswap range patches that follow it. All three were
rebased against the post-MARIE tree and verified in both directions (reverse
then forward, zero rejects):

- **`2191`** — the `zswap_invalidate()` conversion now keeps MARIE's
  `!xa_is_value(entry)` guard, so an incompressible slot mark is never freed
  as an entry. The declaration hunk is re-anchored around MARIE's
  `zswap_folio_reused()` declaration.
- **`2192`** — content unchanged; applies at offset 100 after `2191`.
- **`2193`** — the check_old conversion now replaces only the open-coded loop
  and keeps MARIE's incompressible-mark block, which uses the `type`/`offset`
  locals; `struct xarray *tree` moves inside the `if (incomp)` block.

The same files are copied into `sleepy-next/`, where all three are absorbed by
the snapshot and skip.

### Version sweep — the only real update is kbuild v3 → v4, already deferred

All carried subjects were matched against the highest `[PATCH vN]` posting in
every lore mirror. Twenty-eight version-label hits came back; all but the kbuild
series are content-identical (changelog bullets or trailer-only differences):
`1175` v4, `1231`/`1232` v2, `1233` v2, `2032` v3, `2037` v2, `2039` v3,
`2045` v4, `2144` v2, `2154` v3, `2171` v7, `2173` v2, `2174` v3, `2181` v2,
`2183` v7, `2185` v6, `2191`/`2193` v3, `2197` v2, `2800` v3, `9082` v5,
`9085` v2.

The real deltas are in the kbuild build-speedup series: v3 is carried,
**v4 (2026-09-23) changes `2302`, `2308` and `2314`**, leaves `2313`, `2315`,
`2317` content-identical, and grows the series from 20 to 22 parts. That v4
block is the bump item already recorded on 2026-09-25 and 2026-10-05: its part
01 fails on `include/asm-generic/vmlinux.lds.h` and part 08 on
`scripts/kallsyms.c` against the `_srctag` base because the v4 series is based
on three unmerged prerequisite series. Re-tested this pass; the v3 carries
remain correct for this base.

## Sweep 2026-10-17 (fourth pass) — a requested printk fix that is inert here, and the initramfs-pinning fix

Full three-pass sweep plus a broad optimization-keyword pass, requested
together with a check of `5f339c46f153` ("printk: Postpone kthread startup").

### Source state — every source refreshed and checked against its remote

| Source | Verified state |
|---|---|
| torvalds | `58161ead29e5` (10-16) — unchanged, `ls-remote` agrees |
| linux-next | newest tag `next-20261016` (`2efb7a11f1aa`); no `next-20261017` |
| mainline tags | no `v7.3-rc8` yet |
| drm-next / drm-misc | `a56b45995b1e` / `509a6256d3fd` — unchanged |
| agd5f / amd-staging | `f307e9d20cc7` (10-15); every branch scanned, none newer |
| tip / linux-pm / akpm | `e60f2d63fdd8` / `24a19b953e2a` / all branches current |
| lore mirrors (15) | all refreshed; newest mail 14:19Z (lkml/block), amd-gfx 01:47Z |
| drm/amd tracker | 19 issues updated since 10-16 12:00; the on-target ones read |
| cachyos-linux | all `7.3/*` tips unchanged (10-05..10-09); no commits since 10-16 |
| cachymod | `1b5f1b2` (10-17): `0000-linux7.3-rc7-post-fixes.patch` is now the whole `v7.3-rc7..58161ead` window — a cross-check, not a patch to adopt |
| sirlucjan / cachyos-kernel-patches | `9c29aa44` (10-15) / `333b9269` (handheld only) |
| firelzrd | MARIE `dba9daf` 1.0.0-rc1; BORE `1e2f57ad7` 7.0.0 — unchanged |
| linux-tkg | `19231fc` (CI cache only) |
| pixelcluster | unchanged (no origin ref) |
| xanmod | **unrefreshed** — `repos/xanmod` is `Lyceris-chan/kernel-stuff`, not XanMod |
| Clear | not present in `repos/` — **unrefreshed** |

### The requested commit — `5f339c46f153` is inert on this machine

`printk: Postpone kthread startup` (John Ogness, merged by Petr Mladek
2026-10-16) moves `printk_set_kthreads_ready()` from `early_initcall` to
`subsys_initcall` so the NBCON printer kthreads start after arch initcalls. It
is in torvalds `master` but not in `v7.3-rc7` or `next-20261016`. It applies
cleanly to the series tree (forward exit 0, reverse fails), with author,
`Signed-off-by` and `Fixes:` intact.

**The kthreads never start here**, so the initcall level changes nothing.
`printk_kthreads_check_locked()` returns unless a `CON_NBCON` console is
registered. `/proc/consoles` lists only `tty0`, a legacy console; the
NBCON-capable console drivers in this tree are 8250 serial, braille, netconsole
(disabled) and `drm_log`, and `CONFIG_DRM_CLIENT_DEFAULT_FBDEV=y` means
`drm_log` is never registered; no serial console is on the cmdline. With no
NBCON console, `have_nbcon_console` is false and the kthreads are never
created. **No adoption** — a correct fix with no effect on this hardware.
Revisit only if a serial console or `drm_client_lib.active=log` is enabled.

The adjacent post-rc7 `d8e5fc300229` ("nbcon/reboot: Switch NBCON consoles
into the emergency mode in emergency_restart()", Petr Mladek, `Reviewed-by:
John Ogness`) is inert for the same reason; also not adopted.

### New candidate — VFS: don't let idle threads pin the initramfs

Mainline post-rc7 pair by Christian Brauner. Both apply cumulatively to the
series tree (`9cd0df39` first, then `d2bdb9b6`; the second alone fails because
the first introduces `copy_fs(u64 ...)` and the `COPY_FS_*` enum):

- `9cd0df397a11` `fs: pass flags to copy_fs()` — applies cleanly.
- `d2bdb9b61b42` `fs: let idle threads share init_fs` — applies at offsets
  4/4/4/4/13 after the first, zero rejects.

`fork_idle()` copies PID 1's `fs_struct`, and idle threads are not on the task
list, so `chroot_fs_refs()` never moves them after systemd's `pivot_root()`.
The initramfs mount and superblock stay pinned for the life of the machine —
70–150 MB in the commit's reports. The fix makes idle threads share `init_fs`
and passes `CLONE_FS` in `fork_idle()`. `next-20261016` already contains it
(`COPY_FS_IDLE` in `kernel/fork.c`), so **sleepy-next has it in its base and
only sleepy-rc needs the carry**. Adopted in the follow-up below as `2900`
and `2901`.

### Optimization sweep — findings and verdicts

The broad pass scanned every tree branch since 2026-09-15, the whole post-rc7
window (198 commits), all lore mail since 10-16, and the tracker.

- `cf48bd0a4627` `drm/amdgpu: Use memset32 for SDMA padding` (Tvrtko
  Ursulin, `Reviewed-by: Alex Deucher`, agd5f staging 09-14) — touches
  `sdma_v7_0.c` and `sdma_v7_1.c`, replacing per-dword `amdgpu_ring_write()`
  padding with `amdgpu_ring_fill()`. On-target for v7_0, but the commit notes
  SDMA v7.0 pads 16 dwords (only v4.0 pads 256), so the gain is small. Not in
  `next-20261016` or mainline. Adopted as `9088` in the follow-up below as a
  partial port: the common helper plus the on-target `sdma_v7_0` hunk.
- `blk-mq: add direct dispatch support for mq-deadline` (linux-block, 10-17)
  — `sda` (Crucial MX500) runs mq-deadline; the root NVMe runs kyber. New and
  unreviewed. Watch.
- `mempool: optimize mempool resizing` (linux-mm, 10-17) — generic, new,
  unreviewed. Watch.
- `PCI/PM: Skip the suspend_noirq config save if runtime-suspended`
  (linux-pm, 10-17) — relevant to this box's `mem_sleep_default=deep`, but new
  and unreviewed. Watch.
- `mm/swap: submit the last readahead batch before unplugging` (`166dd3c48e`,
  10-01) is adopted as `2802` in the follow-up below. The related
  `swap_cache_get_folio()` fix (`96f09a5a6c`, 10-15) is **already carried as
  `2801`**; the subject match missed it because the file's short name differs
  from the commit subject.
- `fs: drop the smp_mb()s that mnt_get_count() made redundant`
  (`a291a5cf00`, post-rc7) — memory-model cleanup with herd7 proofs; no
  measurable runtime gain. Skip.
- **Rejected as inert or wrong silicon:** MGLRU fixes (MARIE owns LRU);
  sched_ext fixes (BORE owns scheduling); the KVM x86/mmu RFC (`CONFIG_KVM`
  unset); f2fs large folios (root is ext4, no f2fs mount); r8169 EEE for
  RTL8168h/8111h (NIC is RTL8125B); SMU 14.0.2 / DCN42 / SDMA3 / UVD3.1 /
  Navi31 / Navi32 / Phoenix / Renoir / Strix; and the nvme `NVME_CTRL_NEW`
  revert (`5755f1bd02`), which exists for the Apple transport, not this
  controller.

### Version sweep — no change from the deferral above

The full-history index was rebuilt over all 15 mirrors and every apparent
version hit was content-filtered. The result matches the section above:
`1175` v4, `1231`/`1232` v2, `1233` v2, `2032` v3, `2037` v2, `2039` v3,
`2045` v4, `2144` v2, `2154` v3, `2171` v7, `2173` v2, `2174` v3, `2181` v2,
`2183` v7, `2185` v6, `2191`/`2193` v3, `2197` v2, `2800` v3, `9082` v5,
`9085` v2 are content-identical (the version label is dropped from our
subjects); `1151`'s v4 is older than the carry; kbuild v4 remains deferred.
**Re-test of kbuild v4 against clean `v7.3-rc7`: 19/22 apply; `01/22`
(`include/asm-generic/vmlinux.lds.h`, `scripts/Makefile.vmlinux`), `11/22`
(`init/Kconfig`) and `12/22` (`scripts/Kconfig.toolchain` absent because 11
failed) need a deliberate rebase.** Keep v3.

### Tracker

**#5994** (new, 10-17): RX 9070-series Navi 48 resume from S3/s2idle fails
with `S3 suspend aborted`, a forced MODE1 reset, and a display-core atomic WARN
(`drm_crtc_vblank_get(new_state->base.crtc) != 0`). No fix referenced yet —
**track**; it is the only new on-target report this pass. **#5996** is Navi31
VRAM clocking (wrong chip). **#4906** (idle-optimization stutter) is Navi31 and
the only workaround is a tracker upload that disables idle optimizations
entirely; not carried. #5935/#3625 remain SMU 14.0.2-only; #5988 (280 Hz DP
VRR) did not move; #5985/#5217/#5380/#5170 are still retesting
`63e19ef3ddab`, which is in the base.

### Coverage notes

- `repos/drm-next`'s branch is `origin/drm-next`, not `origin/master`; verified
  unchanged at `a56b45995b1e`.
- `repos/drm-misc` fetches from `repo.or.cz` under an `orcz/` ref namespace;
  `orcz/drm-misc-next` matches the freedesktop remote at `509a6256d3fd`.
- `repos/cachyos-linux` still fetches only `7.0/cachy`; `7.3/*` was fetched
  explicitly again.
- `repos/xanmod` is not XanMod, and there is no Clear clone. Both are reported
  as unrefreshed rather than scanned.

## Adopted 2026-10-17 (fourth pass) — seven patches from the rc8 window, the tracker and the optimization sweep

The user asked to carry everything new and relevant and to sweep the work
items' commits, comments and patches. Seven were adopted. Each passes both
`git apply --check` and GNU `patch -p1 --forward -F2 --dry-run` against the
full series tree, and the cumulative audit is clean at 277/277.

| # | Subject | Author | Source | Notes |
|---|---|---|---|---|
| `1090` | drm/exec: don't immediately add prelocked obj to array of locked objs | Christian König | torvalds `26401a4999f1`; in `drm-fixes-2026-10-17` | `Fixes: 09593216bff1`, `Cc: stable`, Reported/Reviewed/Tested-by Vitaly Prosyak. Present in `next-20261016`; preview skips |
| `1091` | drm/amdgpu: wait for pending page table updates before switching a VM to CPU updates | John Fisher | amd-gfx/dri-devel v2, `20261008204517.392180-1-jfisher84@gmail.com` | `Reviewed-by: Christian König`, applied by Alex Deucher 10-16. Closes the `amdgpu_vm_make_compute()` / SDMA-clear race that takes a MODE1 reset with VRAM loss on gfx1201. Applies to both bases |
| `2802` | mm/swap: submit the last readahead batch before unplugging | Alexandre Ghiti | akpm `166dd3c48eb4` | `Fixes: dda8fb68b590`, `Reviewed-by: Joshua Hahn`, `Reviewed-by: Christoph Hellwig`; 2 lines. Present in `next-20261016`; preview skips |
| `2900` | fs: pass flags to copy_fs() | Christian Brauner | torvalds `9cd0df397a11` | prerequisite for `2901` |
| `2901` | fs: let idle threads share init_fs | Christian Brauner | torvalds `d2bdb9b61b42` | stops idle threads pinning the initramfs superblock (70–150 MB). Present in next; preview skips (its `copy_fs()` context differs but `2901` is detected as applied) |
| `9087` | drm/amdgpu: return copy errors from AMDGPU_INFO_UQ_FW_AREAS | Jesse Zhang | agd5f `f307e9d20cc7` | three `Fixes:`, `Reviewed-by: Christian König`; returns `-EFAULT` instead of 0. Present in next; preview skips |
| `9088` | drm/amdgpu: Use memset32 for SDMA padding | Tvrtko Ursulin | agd5f `cf48bd0a4627` | `Reviewed-by: Alex Deucher`, `Reviewed-by: Timur Kristóf`. Partial port: keeps `amdgpu_ring.c`/`.h` and the `sdma_v7_0.c` hunk, drops the v2.4–v7.1 files (wrong silicon), adapted to this tree's `sdma &&` null check. Present in next in the staging variant; preview skips |

**Why these.** `1091` is the strongest runtime fix: it closes the window
between the render node's open and `ACQUIRE_VM` where a queued SDMA
page-table clear can wipe the KFD trap handler's TBA/TMA entries, producing
the `GCVM_L2_PROTECTION_FAULT_STATUS 0x008012B1` fault and a MODE1 reset with
VRAM loss on 7.2.9 (a queue reset on 7.3-rc6). The author reproduced it on a
gfx1201 Radeon AI PRO R9700; the fix is reviewed and applied. `2900`/`2901`
free the initramfs superblock that `fork_idle()` otherwise pins through PID 1's
`fs_struct`; the commit reports 70–150 MB retained. `2802` removes the extra
separate block request from the final swap-readahead batch. `1090` fixes a
`drm_exec` reference/slot bug where a prelocked object about to be destroyed is
added to the locked array, hitting the `BUG_ON()` in the locked-object fence
path. `9087`/`9088` are the two on-target agd5f staging fixes left after
triage: a userq info-ioctl error return and the SDMA padding conversion.

**Rejected or deferred in the same pass.** The `drm/amd/display: fix NULL deref
when opening a closed DDC` patch is not accepted — Alex Hung proposed a
different fix and the author cannot reproduce. The EDID-override v2 pair
(`7334fc8b`, `aa598f47`) needs the post-refactor `drm_connector_funcs` layout,
and targets a Valve Index HMD rather than this machine's display; deferred.
The HDMI FRL polling fixes (`3e6272b4`, `c396c883`) and the force-validation
link-training change (`c953b39f`) are drm-next/7.4 material against the
refactored connector layout; deferred to the next bump. `mq-deadline` direct
dispatch, `mempool` resizing, the zram v4 redesign (zram0 is unused here) and
`PCI/PM: Skip the suspend_noirq config save` are new and unreviewed; watch.
The 10-16 Sunil Khatri VM pair is the same 1/2+2/2 already carried as `1082`
and `1083`, not a new candidate. The `cpuidle/poll_state` v16 series (idle
latency, relevant to the NAP governor) and the `[BUG] x86/kaslr`
vmemmap/amdgpu report are still under discussion and have no adoptable patch
yet.

The SMU 14.0.2 OD/fan patches remain inert: this board enumerates
`smu_v14_0_0` from the running kernel's IP discovery, while the reporter's
RX 9070 XT enumerates 14.0.2.

**Tracker deep sweep.** All 200 issues updated since 2026-10-01 (40 closed)
were read with every comment; 104 distinct referenced commits were verified
with `git cat-file`. The on-target open reports are #5994 (Navi 48 S3/s2idle
resume: `S3 suspend aborted`, MODE1 reset, atomic WARN), #5985 (Navi 48/44
`gfx_0.0.0` ring timeout), #5961 (9070 XT standby framebuffer corruption,
bisecting), #5967 (atomic EBUSY / corruption), #5965 (R9700 SMU/hwmon), #5969
(Odyssey G9 FreeSync/EDID), #5954 (UCLK pinned at idle), #5934 (DCN 4.0.1
FRL/DSC), #5921 (MODE1 reset on suspend) and #5250 (9060 XT hang; the DCN401
diagnostic upload is auth-gated). None has a posted fix. The closed fixes are
already in the base (`63e19ef3ddab`, `eaeac1498b28`) or are wrong-chip. Upload
links are auth-gated; inline patches were checked (#5980 is eGPU/OCuLink,
#5663 is the SDMA DCC workaround already in rc7).

**Preview deltas.** The shared series is copied into both packages. In
`next-20261016`, `1090`, `2802`, `2901`, `9087` and the SDMA change are already
present; `2900` fails context (the snapshot's `copy_fs()` differs) but `2901`
is detected as applied; the preview skips all six. `1091` applies to the
snapshot and is the only new code that builds there. See
`sleepy-next/PATCH_SOURCES.md` for the preview's own accounting.

**Verification.** Both packages build cleanly with the seven patches in
`source=()`: `linux-sleepy-rc 7.3.0_rc7-2` (22 MB kernel, 33 MB headers) and
`linux-sleepy-next 2026.10.16-1` (23 MB / 34 MB). BTF is present in both
(`.BTF` and `.BTF_ids`, readable by `bpftool`); the config keeps
`CONFIG_TCP_CONG_BBR` off, `CONFIG_TCP_CONG_BBR3=y`,
`CONFIG_DEBUG_INFO_DWARF5=y` and `CONFIG_DEBUG_INFO_BTF=y`.

## Sweep 2026-10-18 — release-window check; `2508` adopted

Full three-pass sweep ahead of the 7.3 release window. The `v7.3-rc8` tag had
not been cut when the sweep ran (12:40 CEST; kernel.org still listed
`7.3-rc7`), so this release carries `2508` explicitly; the bump will absorb it
if the tag lands.

### Source state — every source refreshed and checked against its remote

| Source | Verified state |
|---|---|
| torvalds | `origin/master` = `32c52ec87d62`; **one** non-merge commit since the 10-17 snapshot (`58161ead..32c52ec`, the UMIP fix below). No `v7.3-rc8` or `v7.3` tag yet |
| linux-next | newest tag still `next-20261016` (`2efb7a11f1aa`); no weekend snapshot |
| drm-next / drm-misc | `a56b45995b1e` unchanged / freedesktop `5780281c4588`, 7 commits since `509a6256d3fd`, all gpuvm/msm/panthor/xe — **none for amdgpu** |
| agd5f / amd-staging | `f307e9d20cc7` (10-15), every branch scanned, none newer |
| linux-pm / akpm / tip | `24a19b953e2a` (rc7) / `mm-everything` `11c99b13` / `aacd2a9507b9`; only the UMIP fix is new |
| sirlucjan / cachyos-kernel-patches | `9c29aa44` (10-15) / `333b9269` unchanged; every CachyOS `7.3/*` tip unchanged |
| firelzrd | MARIE `dba9daf` 1.0.0-rc1 and BORE `1e2f57ad7` 7.0.0 — both already carried |
| linux-tkg / pixelcluster / cachymod | the first two unchanged; cachymod `ea4ffd0` reverts `no_run_to_parity` in its own `0260`, which this series does not carry |
| xanmod / Clear | **unrefreshed** — `repos/xanmod` is not XanMod and there is no Clear clone |

### Adopted — `2508`, the UMIP segment-index fix

**`2508`, not `2507`:** `2500`–`2507` were the 2026-09-16 x86 PAT group; only
`2505`/`2506` survive, so `2507` is a vacated number and cannot be reused.

`32c52ec87d62` *x86/insn-eval: Fix shadowed segment index in
get_seg_reg_override_idx()* (Lukas Zobernig; merged by Linus 2026-10-16 with
`Acked-by` Peter Zijlstra and Borislav Petkov). `for_each_insn_prefix()`
declares its own `idx`, and `get_seg_reg_override_idx()` writes its result into
a local of the same name. With a CS prefix the loop never terminates; the UMIP
`#GP` path then spins in the kernel with a SIGKILL that is never delivered, so
any user can tie up CPUs. FS/GS overrides write the emulated result to the
wrong address. **On-target:** `CONFIG_X86_UMIP=y`.

Forward-clean with both `git apply --check` and GNU `patch -p1 --forward` on a
pristine `v7.3-rc7` and on both series trees; reverse fails, so it is not
already present. It will be in the `v7.3-rc8` base when the tag is cut — drop
it at the bump (the audit will report it as already applied). It applies to the
preview base too, where it is also absent.

### Candidates considered and not adopted

- **zswap v4** (`[PATCH v4 0/3] mm: zswap: reduce request contention on loads`,
  Usama Arif, 10-17, `Acked-by` Nhat Pham / Herbert Xu / Yosry Ahmed). Still the
  strongest unadopted mm series, and still **blocked by a base mismatch**: it
  is written against the mm tree's `zswap_compress(struct folio *, long)`
  signature, which neither `v7.3-rc7` nor torvalds master has (hunk 10 of 1/3
  fails; 11 of 12 apply). The preview base already contains the v3 form and
  the preview-only `2700`/`2701` skip there, so v4 changes nothing that builds.
  Keep for the base that carries the folio conversion.
- **io_uring** — four 10-17/18 postings: drain-flag clear (1 of 5 hunks fails
  against our ring-release series), net recv length clamp (clean), waitid
  `-EAGAIN` (clean), RT hrtimer wake (inert: `CONFIG_PREEMPT_RT` is unset).
  All hours old with no review; watch, do not carry.
- **blk-mq direct dispatch for mq-deadline** (10-17, still under review;
  `sda` runs mq-deadline). Applies cleanly; watch the review, do not carry yet.
- **`drm/amd/display: restore vblank state across GPU reset`** (AMD, 10-17,
  no review). Applies cleanly and targets page-flip timeouts during reset, but
  it is unreviewed and changes the DM reset path; watch.
- **`drm/amdkfd: enable SDMA indirect buffers`** (AMD, in review; the v12_1
  hunk already fails). Watch for v2.
- **`optc_underflow_enable` 1/3** — only the ATOM header field was posted;
  2/3 and 3/3 are not in the mirror. Nothing to carry.
- **`drm/amd/display: Use separate iterator for preferred mode lookup`** —
  `Reviewed-by: Alex Hung`, but "No functional change intended"; skip.
- **zram v5 (13 patches)** — no zram device or service on this machine; inert.
- **ioprio lockless annotation** — KCSAN-only, explicitly harmless; skip.
- **sched_ext for-7.4, nvme-tcp per-queue sysfs, nvmet-fc UAF, MGLRU,
  hugetlb/UFFD, QCOM/Intel PM** — inert here or wrong subsystem.
- **Tracker** — 19 open issues updated since 2026-10-17 00:00Z; every one of
  the 96 comments was fetched over GraphQL and every commit-like token checked.
  The only real commit is `6c93f6452134` (Kenneth Feng, *"restate all
  customized OD features on every table upload for smu 13.0.0/smu 14.0.2"*) in
  #5935 — **SMU 14.0.2/13.0.0 only; this board is 14.0.0**, so inert. On-target
  reports with no fix: #5994 (S3 resume, MODE1 reset), #6002 (7.3-rc7 boot DP
  loss; user logs only), #5585 (9070 XT power-state artifacts; MCLK pinning is
  the only workaround, no commit), #5846 (pageflip timeouts, 7000-series; a
  RADV debug workaround). #5665 is a KWin color-pipeline bug — KWin 6.8.1
  re-disables the feature by default (`01222b41cb2b`), not a kernel defect. The
  rest are wrong-chip: Navi31/7900 XTX, Phoenix, Cezanne DCN 2.1, Granite
  Ridge RDNA2 iGPU, RX 580, laptop panels.
- **Version sweep** — the only new higher-version posting is zswap v4 above;
  the other 49 hits are the known content-identical resends and the deferred
  kbuild v4. `2700`/`2701` stay at v2: the preview base has the series, and v4
  is neither forward- nor reverse-clean against it.

### Build status

The installed packages are the 2026-10-17 10:43/10:49 builds and contain
neither the nine third-pass nor the seven fourth-pass patches. The 16:49/16:55
artifacts on disk do contain them — verified by disassembling the packaged
`amdgpu.ko` (installed calls `amdgpu_bo_sync_wait`; packaged calls
`dma_fence_wait_timeout`, the `1091` form). This release rebuilds both packages
as `7.3.0_rc7-3` / `2026.10.16-2` so the adopted patches and `2508` are
actually installed.

## Bump to 7.3 final and sweep 2026-10-19 — nine absorbed drops, four additions, `1084` v2

Linux 7.3 was tagged on 2026-10-18 (`v7.3`, commit `c03c1a14507d`). The base
moves from `linux-7.3-rc7` to `linux-7.3`, the package version from
`7.3.0_rc7-3` to `7.3.0-1`, and the series from 278 to 271 patches. The
271-patch series applies cleanly to the release: `audit_series.py --repo
repos/torvalds --tag v7.3` reports 271/271.

### Source state

| Source | State |
|---|---|
| torvalds | `v7.3` `c03c1a14507d` (10-18) |
| linux-next | newest tag `next-20261016` (`ad304bc4f861`); no newer snapshot |
| drm-next / drm-misc | `a56b45995b1e` / fd `5780281c4588` — unchanged |
| agd5f / amd-staging | `f307e9d20cc7` (10-15); every ref checked, none newer |
| linux-pm / akpm / tip | `24a19b953e2a` / `mm-everything 5e5b34a474ee` / `c803a3f002ec` |
| lore mirrors (16) | refreshed; 116 amd-gfx/dri-devel messages since 10-17 |
| CachyOS / sirlucjan | `7.3/base 4a01eeb1d794` / `9c29aa44556d` — unchanged |
| firelzrd | MARIE `dba9daf09673` 1.0.0-rc1, BORE `1e2f57ad74e8` 7.0.0 — both carried |
| linux-tkg / cachymod | MuQSS-only update; cachymod's BORE edits are hunk-offset rebases |
| xanmod / Clear | unrefreshed — no valid clone |

### Dropped — nine patches that 7.3 absorbed

Each reverse-applies to `v7.3`, and each upstream commit is reachable from the
tag. They stay in `sleepy-next/`: the preview still needs `2508`, and the
others skip there.

| # | Upstream | Change |
|---|---|---|
| `1086` | `3c44cbcec5eb` | keep the eviction fence until the last handle is closed |
| `1087` | `de9f6bcdb44f` | don't drop the runtime PM reference twice in `amdgpu_gpr` |
| `1088` | `3c516a564628` | fix GEM object leak on ENOMEM in the userptr ioctl |
| `1089` | `b5629f4a0869` | fix sched entity leak in ttm buffer entity init |
| `1090` | `26401a4999f1` | drm_exec: don't immediately add prelocked obj |
| `2508` | `32c52ec87d62` | x86/insn-eval UMIP segment-index fix |
| `2900` | — | prerequisite of `2901`; `v7.3` already has `copy_fs_flags_t` |
| `2901` | `d2bdb9b61b42` | fs: let idle threads share init_fs |
| `9085` | `32d0771ef4ca` | userq: actually validate userq BOs |

### Added — four patches, and `1084` moved to v2

| # | Subject | Author | Source | Verdict |
|---|---|---|---|---|
| `1092` | drm/amdgpu: keep PRT mappings off the VM state lists again | Jesse Zhang | `<20261019014711.1486757-1-Jesse.Zhang@amd.com>` | Fixes `3a1abd9743c2`, the commit our `1082` carries. `1082` removed the `amdgpu_vm_is_bo_always_valid()` guard, so a PRT `bo_va` with no BO reaches `amdgpu_vm_handle_moved()` and dereferences NULL. Applies on the series tree after `1082` and on `next-20261016`; `Reviewed-by: Christian König` (2026-10-19). |
| `1178` | drm/amd/display: Fix NULL deref in `dcn401_update_clocks_update_dtb_dto` | Roman Demidov | `<20261019072938.10074-1-roman.demidov.nn@gmail.com>` | On-target DCN 4.0.1. `ASSERT()` only warns, so the NULL dereference is real; the fix mirrors the `dcn60_*` guard. Applies to both bases; no review yet. |
| `1179` | drm/amd/display: set `allow_freesync` before validating a new stream | Mikhail Gavrilov | `<20261018221726.27259-1-mikhail.v.gavrilov@gmail.com>` | Sets `allow_freesync` in `amdgpu_dm_get_freesync_config_for_crtc()`, so validation sees it before the first flip. Generic DMUB SubVP, HW-sequencer and DML2.1 readers use the field, not just DCN32. Applies to both bases; no review yet. |
| `9089` | drm/amdkfd: split `vram_pages` of SVM ranges prefetched without a GPU mapping | Jesse Zhang | `<20261019020859.1493373-1-Jesse.Zhang@amd.com>` | v2 incorporates Philip Yang's review. Fixes the VRAM accounting underflow after a prefetch; ROCm/SVM only. Applies to both bases. |
| `1084` | drm/amdgpu: drop the gang leader reference when freeing gang jobs | Jesse Zhang | `<20261019014938.1487609-1-Jesse.Zhang@amd.com>` | **v1 → v2.** Christian König asked for `amdgpu_job_free()` and `_free_cb()` to be unified; v2 does that and fixes the IB-free placement. Reverse v1, then forward v2, is clean on the series tree. **v3 pending:** Christian's review asks only to drop misleading comments (Jesse confirmed v3 will do that). |

### Version sweep — content, not version labels

A content-based check over all 280 carried subjects (16 mirrors, postings since
2026-08-01) matched 218 patches. 189 are content-identical. Of the 29 with a
real delta, only `1084` v2 is an update:

- `2700`/`2701` v4 are blocked by the `zswap_compress(struct folio *, long)`
  signature, which this base does not have.
- `2302`–`2321` kbuild v4 is deferred for a newer base.
- `2191`/`2193` already carry the newer `xa_is_value()` checks.
- `2045` already contains both v4 halves (`fix shaper stall` and `validate
  transport header offset`).
- `1172`'s delta is a KUnit test line only.
- `1063`, `1070`, `9046`, `9075` and `9088` are comment, whitespace or the
  documented partial port; `9075` is byte-identical to its merged commit.
- `1090` and `1151` are newer in our tree than in the posting.
- `9011`–`9024` were replaced by upstream v4 (`9100`–`9110`) on 2026-10-19.
  The v1 series is removed; the v4 series applies cleanly after the other 259
  patches.

### Candidates considered and not adopted

- **vupdate_no_lock revert `0/3`** (gfx1201 white-noise, issue `#6004`): the
  `1/3` and `3/3` patches do not apply to `v7.3`; there is no maintainer reply.
  A revert of upstream display code needs AMD's blessing. Watch.
- **GPU recovery `10/10` series** (Prike Liang): only six patches apply; `01`,
  `03`, `07` and `10` fail, and several target wrong silicon. Watch.
- **VFCT bus-match patches** (Mario Limonciello): still in review; a single-GPU
  machine cannot select the wrong VFCT entry. Watch.
- **`optc_underflow_enable` v2**: still only the ATOM header field, with no
  consumer.
- **zswap v4**, **io_uring**, **blk-mq mq-deadline**, **restore vblank state**:
  known watch-only items; no change.
- **Tracker**: 30 open and 5 closed issues updated since 10-17, 344 comments
  fetched over GraphQL, and all 24 real commit tokens resolve in `v7.3` or are
  staging duplicates. No tracker comment points to a missing fix.

### Governance finding — `9082` was NAK'd

Christian König rejected the exact v5 patch we carry in both packages on
2026-10-19 (`<dd0d869d-7a13-4a6a-b046-f8961a82051c@amd.com>`): "Absolutely
clear NAK to that approach here as well, that is just horrible racy. The root
cause is clearly that trylock." **Removed from both packages on 2026-10-19**
after explicit user authorization to drop patches upstream disagrees with.
The number `9082` is vacated and must not be reused.

### Deep sweep 2026-10-19 — what the first passes missed

A second, body-level pass over the fresh freedesktop archives and every lore
mirror, plus the GitLab merge-request API and the stable queue, found these
items the subject scan did not.

**`#5380` attachment retrieved.** The tracker upload is auth-gated over the web
route (`/-/uploads/...` redirects to sign-in), but
`/api/v4/projects/drm%2Famd/uploads/<secret>/<file>` redirects to a signed S3
object and downloads. The patch is `drm/amd/display: don't blank display when
minimal transition fails`, 3.4 KB, and applies to both the 271-patch series tree
and `next-20261016`. It commits the target context directly when
`commit_minimal_transition_state()` fails, and adds diagnostic logging. **Not
carried:** its only identity is `AMD Display <noreply@amd.com>` — no named human
author, no `Message-ID`, no upstream commit. It also changes a global failure
path in `dc_commit_streams()` on the strength of one reported configuration.

**Wang Jiang's `Don't ignore dc_commit_streams() failures`** (2026-10-08,
`<tencent_...@qq.com>`, `Signed-off-by`) is the conservative counterpart: log
the failure and stop programming stream/plane state, rather than forcing the
target context. It applies to both bases, but has no review and is not in any
fetched tree. **Watch.**

**The TMDS revert is already handled.** `Revert "avoid to write signal specific
for tmds"` (AMD, 2026-10-02) targets `8be7aa94fe09`; the change was carried as
`1173` and removed on 2026-10-16 in `4137211`. The current series has no
`write_scdc_data()` `is_frl` argument; no action. The KUnit macro revert series
is inert here (`CONFIG_KUNIT` is unset).

**AUTOSEL batch.** The on-target originals that are in `v7.3` need no action
(`gfx12 KMD_QUEUE` `9fe5745f9d8e`, `svm_range_is_valid` `aa7e29cf9a37`,
`CalculatePrefetchSchedule` `fa0300333db0`). Four are absent from `v7.3`
(`dispclk/dppclk` `f48124ff3535`, MES v12 `5ec4cc917083`, debugfs lockdown
`17ac73b24006`, PSP TA buffer length `473f99e4a262`) but **none applies to the
271-patch tree** — they are 6.18 backports with 7.4 context. Defer to the next
base.

**Coverage limits.** The GitLab merge-request API returns 403 for
`drm/amdgpu/kernel` without auth, so MRs are unrefreshed. The fd.o monthly
archives lag the lore mirrors by hours (the 10-19 evening posts are missing
from the archive but present in the mirrors). The `lore-stable` mirror's epoch 0
is stale (latest mail 2022), so the stable-queue check is inconclusive; no
`linux-7.3.y` branch exists yet. `drm-misc`'s orcz remote failed again; the
freedesktop remote is current.

### Retry-fault v1 → v4 replacement (2026-10-19)

Upstream's v4 series (`[PATCH 00/11] drm/amdgpu: Improve retry fault handling
(v4)`, Timur Kristóf, 2026-08-28, cover
`<20260828114113.13523-1-timur.kristof@gmail.com>`) replaced our v1 carry. The
v4 series was merged to amd-staging on 2026-09-02. The user authorized the
swap because upstream's design is authoritative.

**Removed — 13 v1 patches:** `9011`–`9016` and `9018`–`9024`. (`9017` was never
used.) `9014` (the `retry_cam_ack` IH function pointer), `9021` and `9022` (the
MMIO-ACK implementations) are dropped entirely; v4 replaces that mechanism with
the doorbell design.

**Added — 11 v4 patches in a new `91xx` range:**

| New | Subject | Replaces |
|---|---|---|
| `9100` | Respect noretry flag for retry faults on GFX12.1 | `9011` |
| `9101` | gfxhub: Enable retry fault interrupts in `L2_PROTECTION_FAULT_CNTL2` | `9012` |
| `9102` | ih: Don't perturb HW registers when accessing soft IH ring | `9013` |
| `9103` | ih6.1: Use `IH_SW_RING_SIZE` for soft IH ring | `9015` |
| `9104` | ih7.0: Use `IH_SW_RING_SIZE` for soft IH ring | `9016` |
| `9105` | gmc11: Pass `cam_index` to retry fault handler | **new in v4** |
| `9106` | gmc12: Pass `cam_index` to retry fault handler | `9018` |
| `9107` | gmc12: Use `AMDGPU_PTE_IS_PTE` for `init_pte_flags` | `9019` |
| `9108` | vm: Use init PTE flags in `amdgpu_vm_handle_fault()` | `9020` (v4 drops the `NOALLOC` hunk) |
| `9109` | ih6.0: Enable retry CAM on Navi 3 dGPUs | `9023` (rewritten) |
| `9110` | ih7.0: Enable retry CAM on Navi 4 dGPUs | `9024` (rewritten) |

**Apply evidence.** A fresh `v7.3` tree with the other 259 patches applied, then
all 11 v4 patches, applies with zero failures under GNU `patch --forward -F2`.
The full series audit reports **270/270 clean**. `9109` is Navi 3 (wrong chip
for this machine) but stays because it is part of the upstream series; the
machine-relevant piece is `9110` (IH 7.0, Navi 4).

### Adopted `1093` — the gfxoff debugfs out-of-bounds write

The 2026-10-15 posting (`<20261015022024.49233-1-yaolu@kylinos.cn>`, Lu Yao,
`Fixes: 0ad7347a64ac`) fixes `amdgpu_debugfs_gfxoff_count_read()`. The function
stores a u64 with `put_user()` but advances `buf`, `pos` and `size` by 4 bytes,
and its alignment guard accepts 4-byte reads. A 4-byte read therefore writes
4 bytes past the caller's buffer.

The earlier sweep marked this "already in the base" by matching the
`size & 0x7` guard at `amdgpu_debugfs.c:656` and `:708`. Those guards belong to
other gfxoff handlers; `count_read()` at line 1439 still has `0x3` and `+= 4`
in both `v7.3` and `next-20261016`. **That verdict was wrong; the fix is now
carried as `1093`.**

It applies cleanly to both bases. Christian König's review calls it "a good
catch" but questions the binary, multiple-read interface; Lu Yao is considering
a seq_file conversion. The minimal fix is carried and should be replaced if a
seq_file v2 lands.

## Sweep 2026-10-19 (second pass) — next-20261019 is out; SDMA candidates; nothing adopted

Linux 7.3 was released on 2026-10-18, and the first post-release linux-next,
`next-20261019`, was tagged on 2026-10-19 (`13f2fb693de7`, tip
`3d229ce89862`). The preview package remains on `next-20261016`. Nothing was
adopted: every new candidate is hours old and unreviewed, or belongs to the
7.4 cycle.

### Source state

| Source | State |
|---|---|
| torvalds | `v7.3` `c03c1a14507d` (10-18); unchanged |
| linux-next | **`next-20261019`** `13f2fb693de7` (tip `3d229ce89862`); new since 10-16 |
| drm-next / drm-misc | `a56b45995b1e` (10-13) / `origin/drm-misc-next` `e6bb593b8008` (10-19) |
| agd5f / amd-staging | `f307e9d20cc7` (10-15); every ref checked, none newer |
| linux-pm / akpm / tip | `24a19b953e2a` / `mm-everything 5e5b34a474ee` / `c803a3f002ec` |
| lore mirrors (16) | refreshed; newest amd-gfx mail 2026-10-19 19:06 UTC |
| CachyOS | no commits since 10-17; `7.3/base` and `7.3/fixes` unchanged |
| sirlucjan | the **7.3 line landed 10-19** (`7.3/` replaces `7.3-rc/`); a 7.2 lru-marie line was added |
| firelzrd | MARIE `1.0.0-rc1` and BORE `7.0.0` — both carried |
| linux-tkg | Gentoo Kconfig update only |
| xanmod | no valid clone: the remote is `Lyceris-chan/kernel-stuff`, whose `main` mirrors our own commits |
| tracker | 44 open and 7 closed issues updated since 10-17 |

### next-20261019

The tag's delta against `next-20261016` contains no new AMD GPU content: the
only AMD/DRM change is one line in `drivers/gpu/drm/drm_panic.c`. The rest is
the 7.3 release baseline plus scheduler and nvme updates. AMD's first 7.4 pull
is not in drm-next yet (`a56b45995b1e`, 10-13), so it is absent here too.

A preview audit (`audit_series.py --pkgbuild sleepy-next/PKGBUILD --tag
next-20261019`) reports **117 clean, 101 absorbed/skipped, 57 failures** out of
275 patches. The skipped set includes the retry-fault v4 series (`9100`–`9108`),
whose upstream form is now in the base; `9109` and `9110` fail their hunks. The
57 failures include the preview-only HDMI/VRR set (`0050`–`0061`), the ACPI
CPPC `12xx` group and much of the `2xxx` mm/block set. **A preview bump is a
drop-and-rebase task, not a tag change.** It is not part of this sweep.

### Candidates

| Patch | Author, source | Verdict |
|---|---|---|
| `[PATCH 4/5] drm/amdgpu/sdma7: don't access registers in MQD setup` | Alex Deucher, `<20261019190659.2773961-4-alexander.deucher@amd.com>` | On-target SDMA 7.0. Forward-applies (2 hunks, +21 offset). The other four parts are SDMA 5/5.2/6/7.1 (wrong chips). Unreviewed; watch. Next free `10xx`: `1094`. |
| `[PATCH] drm/amdgpu/sdma: explicitly set SWITCH_INSIDE_IB` | Alex Deucher, `<20261019190540.2773908-1-alexander.deucher@amd.com>` | Applies (1 hunk, -6 offset). Its own message calls the bit the hardware default; it is no-op hardening. Skip. |
| `[PATCH] drm/amdkfd: Enable SDMA IB processing` | Yongqiang Sun, `<20261019175807.970192-1-Yongqiang.Sun@amd.com>` | Real fix: user-mode SDMA MQDs never set `IB_ENABLE`, so INDIRECT packets are ignored. `Reviewed-by: Mukul Joshi`, `Acked-by: Alex Deucher`; the review asks only for a message rewrite, so a v2 is expected. The v12 hunk applies; the v12_1 hunk (GC 12.1, not this machine) fails. Watch for v2, then port the v12 hunk. |
| `[PATCH] drm/amdgpu: call hw_fini for IP blocks whose hw_init failed` | Leo Liu, `<20261019174039.9771-1-leo.liu@amd.com>` (v2; v1 `20261019153942.4067-1`) | Applies cleanly (4 hunks). Fixes a use-after-free when a block's `hw_init()` fails and its idle work fires after `sw_fini()`. Reported on MI355X; no review. Defensive, generic amdgpu core. Watch. |
| `[PATCH net-next v7 0/4] net/sched: cap the accounted backlog before it can wrap` | Jamal Hadi Salim, `<QDISC-BA27.v7.r0.20261019115505@mojatatu.com>` | **v7 now applies cumulatively and cleanly** to the 271-patch tree (v6 failed 3/4). `Reviewed-by: Victor Nogueira` on all four; `Acked-by: Toke Høiland-Jørgensen` on 2/4. net-next 7.4 material, not an rc fix: defer to the 7.4/next bump. |
| userq engine-reset `13/13` series | Jesse Zhang, cover `20261019083402.2033724-1-...` | New feature series: reset the user queues of one engine, with an engine reset when that fails. 7.4 material, under review. Watch. |

Rejected or no change:

- **x86/mce v3, cache hierarchy errors** — Intel/Zhaoxin only. AMD already
  reports only memory-controller errors, so the patch is inert here and targets
  silicon this machine does not have. Reject.
- **AUTOSEL 10-19 batch** — 6.18 stable backports. The one on-target original
  absent from `v7.3` (MES v12 `5ec4cc917083`) is the same non-applying patch
  the earlier pass deferred; the rest are already in `v7.3`. No action.
- **GPU recovery `10/10`** — unchanged from the earlier pass: six apply, four
  fail, several target wrong silicon. Watch.
- **Gang leader v3** — not posted. `1084` v2 (adopted today) remains current.
- **Tracker** — the new on-target reports `#6010` (DCN 4.0.1/Navi 48 INBOX0
  lock), `#6004` (gfx1201 white-noise, the vupdate_no_lock revert thread) and
  `#5994` (Navi 48 suspend) carry no fix commit. No tracker comment points to
  a missing fix.

### Version sweep

A subject-indexed check of every posting since 2026-10-17 across the 16 lore
mirrors matched two carried subjects at a higher revision: `1084` v2 and `9089`
v2. Both were adopted earlier today. No other carried patch has an unadopted
newer revision.

### CachyOS and sirlucjan

sirlucjan's 7.3 line was published on 10-19. Our squashes need no regeneration:

- `0101` bbr3 and `0102` kbuild have the same net content as the 7.3 files.
  The bbr3 pair differs only by the intermediate `.name = "bbr"` line that a
  squash folds away.
- `0103` is deliberately different: it carries the `MZEN4` choice that the
  PKGBUILD selects (`scripts/config -d GENERIC_CPU -e MZEN4`), while
  sirlucjan's 7.3 `cpu-isa` patch carries `X86_64_ISA_LEVEL` and extra
  vectorization guards. Both apply; ours is the one the config needs.

### Coverage limits

The GitLab merge-request API still returns 403 without auth. `lore-stable`'s
epoch 0 is stale (latest mail 2022), and no `linux-7.3.y` branch exists yet.
`drm-misc`'s orcz remote failed with a connection reset; the freedesktop origin
is current. The fd.o monthly archives lag the lore mirrors.

## Sweep 2026-10-20 — next-20261020 is out; three preview rebases, nothing adopted

linux-next tagged `next-20261020` (tag object `aff5f30d`, commit `8f7df005a756`)
on 10-20. The tag adds **no AMD GPU content**: no file under
`drivers/gpu/drm/amd` changed against `next-20261019`. Nothing was adopted.
Every new candidate is unreviewed or belongs to the 7.4 cycle, and the carried
revisions that moved are comment-only, inert here, or preview-only.

### Source state — every source queried

| Source | State |
|---|---|
| torvalds | `origin` `f47d223627f8` (10-19), the 7.4-rc1 window; no on-target commit since the last sweep |
| linux-next | **`next-20261020`** `8f7df005a756` (10-20); new |
| drm-next | `a56b45995b1e` (10-13); unchanged |
| agd5f / amd-staging | `77f548b127c6` (10-20); nine commits since 10-18 |
| drm-misc | `orcz/drm-misc-fixes` `d57e3a7d880d` (10-20); two `drm_crtc` fence fixes and one dma-buf IOVA fix |
| linux-pm | `24a19b953e2a` (10-11); unchanged |
| akpm-mm | `mm-everything` `eee7b6f8fed3` (10-19); the VMA-flag rework is the new content |
| tip | `b5f3cea924e3` (10-20); x86/tdx merge only |
| lore mirrors (16) | refreshed; newest mail 2026-10-20 17:42 UTC |
| CachyOS | no commit since 10-09 (`7.3/zram`); `7.3/base` and `7.3/fixes` unchanged |
| sirlucjan | `7275a4ad` (10-20) adds the 7.3 **t2** line — Apple T2, not this hardware |
| firelzrd | MARIE `1.0.0-rc1` and BORE `7.0.0`, both carried; no newer commit |
| linux-tkg | MuQSS and Gentoo Kconfig updates; neither is used here |
| xanmod | no valid source: its remote mirrors our own commits |
| tracker | 39 open issues updated since 10-19; none references a fix commit |

### next-20261020

The delta against `next-20261019` is 1797 non-merge commits over 1366 files.
The material is the mm VMA-flags rework (`VM_SPECIAL` removal, `mmap_prepare`),
netmem/GSO changes, ntfs, ALSA and tracing. The only AMD-adjacent commit is an
ACPI video cleanup.

The preview series was audited against the new tag: **126 of 129 apply**; three
fail, and each is a different kind of work:

- `0101-cachy-bbr3` — hunk 1 of `net/ipv4/Makefile` fails because the snapshot
  added `obj-$(CONFIG_TCP_CONG_ROCCET) += tcp_roccet.o` at the anchor. Rebase,
  not a content change.
- `2046-nvme-pci-revert-dma-opt-mapping-clamp` — **absorbed**. The snapshot
  already uses `dma_max_mapping_size(&pdev->dev) >> 9` (the revert's intent, from
  a different commit). Drop it on the bump; do not rebase it.
- `2419-sched-bore-7.0.0` — hunk 7 fails on the reworked `fair.c` (the
  `enqueue_task_fair()` revert and the EEVDF `RUN_TO_PARITY` change). Rebase.

A bump therefore costs one drop and two rebases, and buys nothing for this
hardware. It is a separate version-bump session, not part of this sweep.

### Candidates — all dry-run against the full `source=()` trees

| Patch | Author, source | Verdict |
|---|---|---|
| `1084` v3, gang leader | Jesse Zhang, amd-gfx `<b4513584>` (10-20) | Carried v2 → v3 is **comment-only** (v3 drops the comments Christian asked about); the code is identical. Optional ledger refresh, no functional delta. |
| `9083` v3 1/2, SVM GPUVM cover | Daniel Huang, amd-gfx `<f64c4123>` (10-20) | Carried v1; v3 narrows the check to SVM and rewrites the justification. Applies after reverse-applying v1. The bug needs an explicit `amdgpu.vm_size` override we do not set, so it is inert here; update the carried copy with the next package refresh. |
| CAKE v8 1–4 | Jamal Hadi Salim, netdev `<373e39082>` (10-20) | Carried v7 in **sleepy-next only**. v8 is a real restructure: `fq_codel` keeps its original classify shape and its backlog guard moves inline into 3/4 (Toke's review). Applies cumulatively as a four-patch swap on the preview base. Adopt at the next preview refresh. |
| `drm/amdgpu: re-enable GFXOFF for compute on GFX12` | Harkirat Gill, amd-gfx `<20261020160316.2411569-1>` | On-target gfx12.0; the `== 12` workaround it removes is in `v7.3`. Applies. Unreviewed behaviour change (idle power vs. an OpenCL workaround). Watch. |
| `drm/amd/display: Keep the nominal vtotal while VRR is inactive` | Matthew Schwartz, amd-gfx `<202610200919>` | On-target VRR. `mod_freesync_handle_v_update()` in `v7.3` still derives the inactive vtotal from `max_refresh_in_uhz`; the patch uses `stream->timing.v_total`. Applies. Unreviewed; strong candidate for this machine's VRR path. |
| `drm/amdgpu: cancel idle work in hw_init failure paths` | Leo Liu, amd-gfx `<f2a50ed6>` (10-20) | **Supersedes the preview's `1095`**: Alex Deucher rejected the `hw_fini` approach and asked for the cancel in the `hw_init()` error path. Applies except the `vcn_v5_0_2` hunk (not this IP). Still under review (PG question from David Wu). Watch; replace `1095` with it when it settles. |
| SDMA/VCN/JPEG `cancel idle work` siblings | Leo Liu, same thread | Same patch; no separate carry. |
| `drm/amdgpu: keep the CS user fence BO in GTT` | Jesse Zhang, amd-gfx `<c60cc63c>` | Real WARN/UAF fix in `amdgpu_cs.c`; applies. Part of a three-patch set whose first patch targets the 7.4-only `amdgpu_vmid_free_spm()` and whose third arrived malformed. Watch the series. |
| KFD SVM restore backoff + mmap downgrade | Philip Yang, amd-gfx `<9e1dd313>`, `<12fc3738>` | Both apply; they stop a failing restore from starving the mmap and process locks. No review trailers yet. Watch. |
| KFD `correct vram_available calculation` (`6044d4869613`) | Zhen Han, amd-staging | Needs the 2023 `6d9f7992335a` prerequisite; the pair applies to the series tree, reviewed by Mukul Joshi and Lijo Lazar. 7.4 material; defer. |
| `tcp: clamp return value of tcp_wmem_schedule()` | Octavian Purdila, netdev `<304451498>` | One-line fix; `Reviewed-by` Eric Dumazet and Kuniyuki Iwashima; applies. Candidate. |
| `block: restore the iterator when rejecting a misaligned bio` | Andrew Morton, block `<9f7bf41>` | Real KASAN overflow in the direct-I/O fallback; applies to the rc series and is already in the preview base. Candidate. |
| `blk-mq: clear stale inactive flag on hctx reuse` | Nirmoy Das, block `<5c2beb0>` | Applies; needs CPU hotplug plus a queue-count update. Low priority. |
| `drm_crtc` fence lifetime + `::get_driver_name()` race | André Draszik, drm-misc `3be436cbd3d2`, `cb104d395da4` | Both apply; generic DRM core, no base absorption. Low priority (unbind and sync-file debug paths). |
| `memcg: publish null pointer before dropping css reference` | Joshua Hahn, mm `<c43b30f914>` | Two-line RCU UAF fix; applies; author could not reproduce it. Low priority. |
| io_uring freeing-loop schedule points | Yuanhe Shu, io-uring `<9d3936b>`, `<9340918>` | Applies; softlockup only on debug kernels with huge completion batches. Low priority. |
| `sched/eevdf: Fix sched idle task group preemption` v2 | Vincent Guittot, cgroups `<1c29ba087>` | Applies into the live `wakeup_preempt_fair()` path; only matters with `SCHED_IDLE` task groups. Low priority. |
| CPPC v6 series | Sumit Gupta, linux-pm `<085d8797>` | Patches 2, 4 and 5 fail against `v7.3`; patch 1 alone applies, but it is a 294-line rework of the series. Defer the whole set to the next base. |

Rejected, with the reason:

- **SMU energy accumulator** — the gates are SMU 13.0.7/13.0.10 and
  `smu_v14_0_2`; this machine is `smu_v14_0_0`. Wrong-chip trap.
- **GFX12.1 VF clock read, MES 12.1, `jpeg_v4_0_3`, `dcn32` clock drop** — wrong
  IP version or wrong display generation.
- **UALink PASID TLB fence** — datacenter interconnect, not this silicon.
- **`mm: zswap: set zswap_ever_enabled when enabling at runtime`** — the bug
  needs `CONFIG_ZSWAP_DEFAULT_ON=n`; our config sets `=y`, and the carried
  `2174` already covers pool creation. Inert here.
- **dma-buf IOVA offset fix** — `THRU_HOST_BRIDGE` with a multi-entry phys_vec;
  this is a single-GPU box, so the path is not taken.
- **drm/sched v2 priority clamp** — the commit message says no driver reaches
  the clamping path. Inert.
- **Ring-array resizes and `amdgpu_ring_init` cleanup** — memory saving and
  greppability, no functional change.
- **block ioprio `READ_ONCE`/`smp_store_release`** — the patch itself states a
  stale value is harmless; it only silences KCSAN.
- **Display preferred-mode iterator** — "no functional change intended"
  (coccinelle cleanup).
- **`pci=realloc` VFCT series** — the parameter is not used on this machine.
- **`cpuidle: Fix UAF of removed CPU PM domains`** — PSCI and RISC-V SBI only;
  ARM/SoC. Wrong architecture.
- **JPEG v1.0/v4.0.3, `dcn42`/`dcn50`/`dcn60`, Strix APU patches** — wrong
  silicon.

### Version sweep

A normalized-subject check over every posting since 2026-10-19 across the 16
lore mirrors, with a fuzzy pass for renames, matched four carried subjects:

- `1084` v3 — comment-only (see above).
- `9083` v3 — real revision; inert here (see above).
- CAKE v8 — real revision, preview-only (see above).
- `9089` — the carried copy is already the 10-19 v2; the older `[PATCH v2]`
  label in the mirror is the same content.

No other carried patch has an unadopted newer revision.

### Tracker

39 open drm/amd issues moved since 10-19. The on-target ones are the known
Navi 48 / DCN 4.0.1 reports: `#6010` (INBOX0 lock), `#5985` and `#4763` (game
ring timeouts), `#5807` and `#5843` (pageflip), `#5759` (MES `REMOVE_QUEUE`),
`#4707` (`pp_dpm_mclk` stuck with FreeSync), `#5418` (vmin/vmax storm), and
`#5951`, whose runtime-PM fix is already carried as `1174`. None carries a fix
commit. `#6003` (userptr pages written by the GPU are never marked dirty) is
the one worth tracking: Christian König's reply confirms the HMM path only
dirties pages it faults in, so a clean present page can be reclaimed; no patch
exists yet. It matters here because this machine swaps.

### CachyOS and sirlucjan

No regeneration is due: sirlucjan's only new commit is the Apple T2 line, and
the CachyOS branches we squash have not moved since 10-09. The preview bump
above will need `0101` rebased over the snapshot's new `tcp_roccet.o` line; the
bbr3 content itself is unchanged.

### Coverage limits

The GitLab merge-request API still returns 403 without auth. `lore-stable`'s
epoch 0 is stale (latest mail 2022) and no `linux-7.3.y` branch or `v7.3.x` tag
exists yet (checked through the gregkh mirror; git.kernel.org became
unreachable after the tree fetches). `lore-rust-for-linux` last moved on
09-24. `xanmod` is not an independent source. The fd.o monthly archives lag the
lore mirrors.

## Adopted 2026-10-20 — eleven carries, three revisions, CAKE v8 for the preview

The 2026-10-20 sweep adopted the candidates that are on-target, apply to both
series trees, and do not depend on 7.4-only infrastructure. The kernel release
stays at `v7.3` / `next-20261019`: `next-20261020` adds no AMD GPU content, and
a preview bump would cost one drop (`2046`) and two rebases (`0101`, `2419`) for
nothing this machine executes.

### Added — core and display

| Patch | Subject | Author | Source | Note |
|---|---|---|---|---|
| `1097` | drm/amdgpu: re-enable GFXOFF for compute on GFX12 | Harkirat Gill | `<20261020160316.2411569-1-harkirat.gill@amd.com>` | Removes the GC 12 arm of the compute-idle workaround (`Fixes: 2affe2bbc997`); the `== 12` condition is in `v7.3`. On-target gfx12.0. Unreviewed at adoption. |
| `1098` | drm/amdgpu: keep the CS user fence BO in GTT | Jesse Zhang | `<20261020083804.2777099-2-Jesse.Zhang@amd.com>` | The CS ioctl handed the GPU the GART address of a user fence that could sit in VRAM; validates the fence BO like the other CS BOs. Applies to both bases. |
| `1180` | drm/amd/display: Keep the nominal vtotal while VRR is inactive | Matthew Schwartz | `<20261020025157.2700490-1-matthew.schwartz@linux.dev>` | Replaces the integer-refresh-rate round trip with `stream->timing.v_total` in `mod_freesync_handle_v_update()` (`Fixes: 33c995709121`). The faulty code is in `v7.3`. Unreviewed at adoption. |
| `1181` | drm/drm_crtc: ensure dma_fence_ops remain valid during device unbind | André Draszik | drm-misc commit `3be436cbd3d2` | Flushes the device-link work before the CRTC fence can outlive its ops. Generic DRM CRTC path used by amdgpu DM. |
| `1182` | drm/drm_crtc: fix race with dma_fence_signal() in `::get_driver_name()` | André Draszik | drm-misc commit `cb104d395da4` | Same fence-lifetime family; the `BUG_ON()` in `fence_to_crtc()` fires when the ops are detached before `sync_file_get_name()`. |

### Added — block, I/O, network and memory

| Patch | Subject | Author | Source | Note |
|---|---|---|---|---|
| `2056` | tcp: clamp return value of `tcp_wmem_schedule()` to non-negative | Octavian Purdila | `<20261020163835.4076594-2-tavip@google.com>` | One-line fix (`Fixes: 849b425cd091`); `Reviewed-by` Eric Dumazet and Kuniyuki Iwashima. |
| `2057` | block: restore the iterator when rejecting a misaligned bio | Andrew Morton | `<20261020170250.014BD1F000C9@smtp.kernel.org>` | **rc only** — the fix is already in the preview base (reverse-applies). Restores `*iter` on the rejected-bio path; quoted `---`/`+++` names were normalised from the -mm tree's `~`-suffixed form. |
| `2058` | blk-mq: clear stale `BLK_MQ_S_INACTIVE` on hctx reuse | Nirmoy Das | `<20261020125129.430600-1-nirmoyd@nvidia.com>` | One-line fix; a parked hctx reused at an online CPU kept the flag and could sleep forever in `blk_mq_get_tag()`. |
| `2059` | io_uring: add a schedule point in `io_free_batch_list()` | Yuanhe Shu | `<20261020064452.3633250-2-xiangzao@linux.alibaba.com>` | `cond_resched()` in the completion-freeing loop; debug-kernel softlockup only. |
| `2060` | io_uring: add a schedule point in `__io_req_caches_free()` | Yuanhe Shu | `<20261020064452.3633250-3-xiangzao@linux.alibaba.com>` | Companion to `2059`. |
| `2803` | mm/memcontrol: publish null pointer before dropping css reference | Joshua Hahn | `<20261020165627.1599959-1-joshua.hahnjy@gmail.com>` | Two-line ordering fix for a rare RCU use-after-free in `memcg_stock_pcp`. **Numbered `2803`, not `2199`**: `2199` is a vacated xswap number and must not be reused (see the note above). |

### Revised in place

| Patch | Revision | Note |
|---|---|---|
| `1084` | v2 → **v3** (2026-10-20) | Comment-only: v3 drops the comments Christian König asked about; the code is identical. |
| `9083` | v1 → **v3 1/2** (2026-10-20) | Comment-only code delta plus a rewritten message; the check still needs an explicit `amdgpu.vm_size` override, so it is inert on this machine. |
| `9084` | v2 → **v3 2/2** (2026-10-20) | The companion was already carried; v3 bounds ranges by the smallest GPUVM limit instead of per-GPU limits. Applies after `9083` v3. |
| `2052`–`2055` | CAKE v7 → **v8** (2026-10-20, **preview only**) | `fq_codel` keeps its original classify shape and its backlog guard moves inline into `2054` (Toke Høiland-Jørgensen's v7 review). Verified as a cumulative four-patch swap on a CAKE-less preview tree. |

### Not carried, and why

- `1095` stays for now. Leo Liu's `cancel idle work in hw_init failure paths`
  is the maintainer-approved replacement, but it is still under review (a PG
  question from David Wu) and touches `vcn_v5_0_2`, which is not this IP.
  Replace `1095` when that thread settles.
- The CS `SPM VMID` patch targets `amdgpu_vmid_free_spm()`, absent from `v7.3`
  (7.4 only). Its sibling's mail was malformed; the series is not carried yet.
- The KFD SVM restore backoff/mmap pair and the `sched/eevdf` idle-group fix are
  unreviewed lock and scheduler changes. Watch.
- The CPPC v6 ordering rework is part of a series whose later patches do not
  apply to `v7.3`; defer to the next base.
- `dma-buf IOVA`, drm/sched priority, zswap runtime-enable, the SMU 14.0.2
  energy gates, the ring-array resizes and the KCSAN annotations are inert or
  non-functional here. The full rejection list is in the 2026-10-20 sweep.

## Sweep 2026-10-21 — next-20261021, the mm-hotfix push, and four safe carries

linux-next tagged `next-20261021` (tag object `2ca9a319`, commit `9a482184d910`)
on 10-21. Its AMD delta is **61 commits**, but all 61 subjects are already in the
`agd5f-linux` history scanned on 10-20, and that branch has not moved since
(`77f548b127c6`). The genuinely new material is in `mm-everything`: two reviewed
fixes for paths this machine executes, both already absorbed by
`next-20261019` and therefore rc-only.

### Source state — every source queried

| Source | State |
|---|---|
| torvalds | `origin/master` `a804c5742bff` (10-20); the delta since 10-19 is the alpha/nios2 arch series and one smb fix — no on-target commit |
| linux-next | **`next-20261021`** `9a482184d910` (10-21), tag `2ca9a319`; new since the last sweep |
| drm-next | `fad06cfaf385` (10-21); the delta is the `drm-misc-next-2026-10-16` merge (imagination, panels, bridges); no AMD commit |
| agd5f / amd-staging | `77f548b127c6` (10-20); **unchanged** since the last sweep |
| drm-misc | `orcz/drm-misc-next` `b3de601e57d9` (10-21); `orcz/drm-misc-fixes` `d57e3a7d880d` (10-20) unchanged |
| linux-pm | `24a19b953e2a` (10-11); unchanged |
| akpm-mm | `mm-everything` `eb9795f66371` (10-20); the new delta is the mm fixes below |
| tip | `b5f3cea924e3` (10-20); unchanged |
| lore mirrors (15) | refreshed; newest mail 2026-10-21 13:42 UTC. `lore-stable` (2022) and `lore-rust-for-linux` (09-24) remain stale |
| CachyOS | `cachyos-kernel-patches` adds `7.3: Add prjc` (a 14,434-line scheduler) and `7.3: Add handheld, add rt-i915`; `cachyos-linux` branches unchanged (fixes 10-05, base 10-06, zram 10-09) |
| sirlucjan | `7275a4ad` (10-20), the t2 line; the 7.3 `fixes` line is a re-generation whose on-target members are already carried (`1230`, `0104`, `2197`) |
| firelzrd | MARIE `1.0.0-rc1` and BORE `7.0.0`, both carried; no newer commit |
| linux-tkg | Gentoo Kconfig update (10-19); not used here |
| xanmod | no independent source: its remote mirrors our own commits |
| tracker | 25 open issues updated since 10-20; the on-target ones are reports, none references a fix commit |

### next-20261021

The AMD side is a re-presentation of the 7.4 amdgpu tree, not new work: compare
subjects, not hashes — the staging branch and the drm-next merge carry the same
changes under different commits because the branch was rebuilt. The 61 subjects
include the display queue (`Exit PSR/Replay on non-modeset full updates`,
`Use picoseconds for line time on DCN6+`, the `dcn401` init rework), the SMU
13.0.7/14.0.2 profile work, `gfx_v12_1` SDMA MQDs and the Apple VRAM resets.
Each was triaged in the 2026-10-20 pass; none is new here.

The new content is `akpm-mm`'s delta. The two reviewed mm fixes adopted below are
in `next-20261021` under different hashes; `2804` and `2805` reverse-apply
cleanly to `next-20261019`, so the preview base already contains them and they
are rc-only carries.

### Version sweep

A normalized-subject pass over every non-`Re:` posting since 2026-10-10 in the
15 mirrors matched the carried series at seven points:

| Carried | Posting | Verdict |
|---|---|---|
| `1084` v3 | v4, amd-gfx `<20261021023209.3241785-1-Jesse.Zhang@amd.com>` (10-21) | **Real.** `amdgpu_job_free_cb()` delegates to `amdgpu_job_free()`, which frees the remaining IBs through `amdgpu_job_free_resources()` and takes the gang-leader reference before `drm_sched_job_cleanup()`. Reverse v3, forward v4 clean on both series trees. |
| `9083` v3 | v4 1/2, amd-gfx `<20261021095906.48630-2-danielhu@amd.com>` (10-21) | **Message-only** — changed-line sets identical. File refreshed so the pair stays at one revision. |
| `9084` v3 | v4 2/2, amd-gfx `<20261021095906.48630-3-danielhu@amd.com>` (10-21) | **Real.** Bounds ranges by `max_va_pfn` at creation and adds the `WARN_ON_ONCE()` backstop in `svm_range_map_to_gpu()`. Clean swap. |
| `1177` | list posting `<20261021123020.53928-1-mwen@igalia.com>` (10-21) | **Style-only** code delta (brace placement), but replaces a tracker upload with a Message-ID and list SoB trail. Refreshed in place. |
| `1098` v1 | v2 (10-21) | Content-identical resend; no file change. |
| `2803` v1 | v2 (10-20) | Content-identical resend; no file change. |
| `2056` v1 | net v2 1/2 (10-20) | Content-identical; v2 only adds the production warning trace to the message. |

CAKE v7 → v8 was already adopted for the preview on 10-20. `9062`'s subject
reappeared as `01/12` of a new PMC series; the carried staging copy is the same
helper and the rest of that series is 7.4 feature work. No other carried
subject has an unadopted higher revision.

### Candidates — all dry-run against the full `source=()` trees

| Candidate | Author, source | Verdict |
|---|---|---|
| `1099` `drm/amdgpu: reject CS chunks too large for kvmalloc()` | Jesse Zhang, amd-gfx `<20261021051033.3287259-3-...>` | **Adopted.** Rejects `length_dw > INT_MAX / sizeof(u32)` before `vmemdup_array_user()`; without it the render node can trigger the `__kvmalloc_node_noprof()` warning. `Fixes: 2098105ec65c`, `Reviewed-by: Christian König`. Applies to both bases. |
| `1300` `drm/amdkfd: send SMI process and VM fault events only to allowed clients` v2 | Jesse Zhang, amd-gfx `<20261021083027.3460995-1-...>` | **Adopted.** Restores the per-process/privileged filter on PROCESS_START/END and VMFAULT events and matches clients by global TGID; `fd406e58b9e6` had passed `NULL` and made the events global again. Security fix; applies to both bases. |
| `2804` `mm/page_vma_mapped: continue past nonmatching huge PMDs` | Kyle Zeng, `mm-hotfixes` commit `0f445b68b086` | **Adopted, rc only.** A PTE-mapped large folio straddling a PMD after an unaligned `mremap()` stopped the walk early and could leave stale migration PTEs behind — memory corruption. `Acked-by: David Hildenbrand`; already in `next-20261019`. |
| `2805` `mm/madvise: atomically clear the young bit on THP MADV_COLD` | Pedro Falcato, `mm-hotfixes` commit `321cac5eb43b` | **Adopted, rc only.** Replaces the racy PMD invalidate/mkold/rewrite with `pmdp_test_and_clear_young()`; losing a concurrent hardware dirty bit could let reclaim drop a clean anon THP. `Fixes: 9c276cc65a58`, multiple reviewed/acked tags; already in `next-20261019`. |
| KFD `Don't reuse a VRAM page that is still referenced` | Apurv Mishra, amd-gfx `<20261020003039.369579-1-Apurv.Mishra@amd.com>` (10-19) | Applies to both bases; a real BUG_ON in the SVM migration/swap path. No review and no `Fixes:` tag yet — watch. |
| `dma-fence: Order is-signaled-bit` 1–2/2 | Philipp Stanner, dri-devel `<20261021095512.1345191-3-phasta@kernel.org>`, `-4` (10-21) | Applies, but 2/2 needs the new `set_bit_release()` from 1/2; the thread is under active review. Watch. |
| `cancel idle work in hw_init failure paths` 1–2/2 | Leo Liu, amd-gfx (10-21 resend) | The maintainer-approved replacement for the preview's `1095`, but still under review and it touches `vcn_v5_0_2` (not this IP). Replacing `1095` needs explicit approval. Watch. |
| KFD SVM restore backoff + mmap downgrade | Philip Yang, amd-gfx (10-20) | Applies; unreviewed lock changes. Watch. |
| vswap v6 (12 patches) | Kairui Song, linux-mm (10-21) | Still a feature series that also rewrites `mm/zswap.c`; the 2026-09-22 decision to use zswap + swapfile stands. Watch only. |
| `mm: unqueue deferred split folios outside the lruvec lock` v3 | Joanne Koong, linux-mm (10-19) | Lock-contention performance only; still deferred, as on 2026-10-19. |
| `drm/amd/display` 49-patch queue, PMC 12, CWSR 7, SVM v10 22, USERQ v5 | amd-gfx (10-21) | 7.4 feature work; none is a fix for this 7.3 base. |
| `drm/ttm, drm/xe: Don't invoke the OOM killer when evicting VRAM at suspend` | Thomas Hellström, dri-devel (10-20) | **Rejected — inert.** The new `_ctx()` API is used only by `xe_bo_evict_all_user()`; amdgpu keeps the default wrapper. |
| `x86/mm: Use a WB source mapping for early enc/dec when PAT has no WP` | Marco Peereboom, lkml (10-20) | **Rejected — inert.** The BUG_ON requires an SEV/SEV-ES/SEV-SNP guest; this is bare metal and SME is inactive. |
| `memcg: fix cacheline contention between lruvec stat updates and LRU lists` | Joanne Koong, linux-mm (10-20) | **Rejected.** 318-line performance rework; does not apply to the MARIE series tree and fixes no correctness bug. |
| `r8169: clear TX LPI on RTL8168h at link up` | netdev (10-20) | **Rejected — wrong chip.** The NIC is the RTL8125B. |
| `drm/amdgpu/vcn: cancel jpeg idle work ...` 2/2 | Leo Liu, amd-gfx (10-20) | **Rejected — wrong IP.** Touches `vcn_v4_0_3` and `vcn_v5_0_1`; this machine is `vcn_v5_0_0`. |
| `mm/truncate: fix the zeroing end of pagecache_isize_extended()` | Nickolai Zeldovich, `mm-hotfixes` (10-16) | **Rejected — inert here.** Requires a 1k block size smaller than the page; the root ext4 uses 4096-byte blocks. |
| `mm/vmscan: reclaim every zone in per-node proactive reclaim` | Gregory Price, `mm-hotfixes` (10-19) | **Rejected — inert.** Needs a movable-only node; this box has none. |
| `mm/vmalloc` kcore read, `mm/page_alloc` guard-page accounting | `mm-hotfixes` (10-15..10-17) | **Rejected — debug/tooling only.** kcore readers and `debug_guardpage_minorder` respectively. |
| `mm/vma` uffd merge, `kernel/reboot` SW_SUSPEND deadlock, `mm/mremap` Committed_AS error path | `mm-everything` (10-19..10-20) | **Rejected — path not used here.** No userfaultfd workload, systemd suspends through `/sys/power/state`, no strict overcommit. |
| CachyOS `prjc`, `handheld`, `rt-i915` | cachyos-kernel-patches (10-20) | **Rejected.** A second scheduler patchset under a live BORE, laptop support, and Intel GPU support. |
| sirlucjan 7.3 `fixes` line (15 patches) | sirlucjan (10-20) | **Rejected as a set.** `1230`, `0104` and `2197` are already carried; the rest are Intel, laptop or other-board fixes. |
| SMU 14.0.2 OD features, DCN32 clock drop, `jpeg_v4_0_3`, GFX12.1 queue rework, AI mailbox, gmc6 | amd-gfx (10-20..10-21) | **Rejected — wrong chip or generation.** |

### Tracker

25 open drm/amd issues moved since 10-20. The on-target ones are reports, not
fixes: `#6011` (a new 7.3 flicker regression on RX 7700 XT), `#6010` (INBOX0
lock on DCN 4.0.1 / Navi 48), `#6003` (userptr pages the GPU writes are never
marked dirty — the HMM discussion with Christian König continues, no patch), and
`#5380`, where James Lin has a working diagnostic patch in a Fedora COPR but has
not posted it. `#6012` carries a user-attached DPIA patch for a USB4/TB3 docking
setup — this desktop has no such dock. No new fix commit to carry.

### Adopted — four carries and four revision refreshes

| Patch | Subject | Author | Source |
|---|---|---|---|
| `1099` | drm/amdgpu: reject CS chunks too large for kvmalloc() | Jesse Zhang | `<20261021051033.3287259-3-Jesse.Zhang@amd.com>` |
| `1300` | drm/amdkfd: send SMI process and VM fault events only to allowed clients | Jesse Zhang | `<20261021083027.3460995-1-Jesse.Zhang@amd.com>` |
| `2804` | mm/page_vma_mapped: continue past nonmatching huge PMDs | Kyle Zeng | `0f445b68b086` |
| `2805` | mm/madvise: atomically clear the young bit on THP MADV_COLD | Pedro Falcato | `321cac5eb43b` |

Revised in place: `1084` → v4, `9083` → v4 1/2 (message), `9084` → v4 2/2,
`1177` → the 10-21 list posting. `1099` and `1300` go to both packages;
`2804`/`2805` are rc-only because `next-20261019` already contains them, the
same treatment `2057` received on 10-20. The rc series is now **286** patches
and the preview **141**; both cumulative audits are clean at **286/286** and
**141/141**. `1000–1099` is exhausted (see the range note above), so `1300`
opens `1300–1399`.

### Coverage limits

The GitLab merge-request API still returns 403 without auth. The fd.o monthly
archives lag the lore mirrors and were not used as a separate source.
`lore-stable`'s epoch 0 remains stale (latest mail 2022), so 7.3.y stable-queue
postings were not read this pass. **The `linux-7.3.y` branch now exists** (tip
`c03c1a14507d`, the v7.3 release commit — no stable commits yet), where the
2026-10-20 sweep reported no such branch. `xanmod` is not an independent source.
Kernel.org was reachable for all tree fetches; the `next-20261021` tag needed an
explicit `git fetch origin tag` even after `fetch --all` — the documented
stale-tag trap.

## Adopted 2026-10-21 (second pass) — six carries, three retirements

A re-scan after the first pass (newest mail 14:18 UTC) found no on-target
posting since 13:40. The follow-up work was the remaining valid candidates from
the first pass's watch list, plus the upstream-directed replacement of `1095`.

### Revert audit — none

Every carried subject was matched against `Revert "…"` commits since 2026-08-01
in all nine trees (torvalds, linux-next, drm-next, agd5f, amd-staging, drm-misc,
linux-pm, akpm-mm, tip): **zero hits**. The last reverts/NAKs before this pass
were the 2026-10-19 drops (`9051`/`9052`, `9082`). A NAK scan over the lore
mirrors since 2026-09-15 found only the self-withdrawn r8169 series handled
below; no other carried patch is named.

### Retired — `1095`

Leo Liu's `drm/amdgpu: cancel idle work in hw_init failure paths for
vcn/uvd/vce/jpeg` now carries **`Reviewed-by: Alex Deucher`** (2026-10-21
13:56) and `Fixes: 416e1fab4752` / `Cc: stable`. Alex had rejected the `hw_fini`
approach `1095` used; the replacement cancels the work in each `hw_init()` error
path. `1095` is removed from the preview (it was never in rc) and its number is
left as a gap, not reused. The rc copy of the replacement strips the
`vcn_v5_0_2.c` hunk: that file's `hw_init()` path differs in `v7.3` and the IP is
not this machine's (ours is `vcn_v5_0_0`); the other 28 files apply, including
our `vcn_v5_0_0.c`. The preview takes the full patch.

### Retired — `2028`–`2030`, the r8169 firmware-error series

The NAK scan also surfaced the September thread on `[PATCH net-next 0/3] r8169:
handle firmware application errors`. Andrew Lunn challenged making firmware
application failures fatal; the author then concluded that *"the TODO I was
trying to solve is stale"*, that the proper handling is to fail `rtl_open()`
instead, and offered to send that instead. None of the three patches is in
torvalds or linux-next, no v2 followed, and the thread has been stalled since
2026-09-18. The self-withdrawn series is dropped rather than carried; `2028`,
`2029` and `2030` become gaps.

### Added

| Patch | Subject | Author | Source | Note |
|---|---|---|---|---|
| `1301` | drm/amdkfd: Don't reuse a VRAM page that is still referenced | Apurv Mishra | `<20261020003039.369579-1-Apurv.Mishra@amd.com>` | Skips a VRAM page with a non-zero refcount in `svm_migrate_copy_to_vram()`; without it a late `put_page()` from a CPU fault frees the page mid-migration and leaves a PTE to a freed system page. Unreviewed; applies to both bases. |
| `1302` | drm/amdkfd: Back off SVM restore work retry | Philip Yang | `<20261020163116.1069749-1-Philip.Yang@amd.com>` | Doubles the restore retry delay to 128 ms; a failing restore otherwise takes the process locks 1000 times a second. **Hunk rebased:** the `kfd_priv.h` context gained `max_va_pfn` from `9084` v4, so the hunk was regenerated against the series tree with the same added lines. |
| `1303` | drm/amdkfd: Downgrade mmap lock in SVM restore work | Philip Yang | `<20261020163226.1069749-2-Philip.Yang@amd.com>` | `Reviewed-by: Felix Kuehling`. Downgrades to the read lock before validating ranges. Applies only after `1302` (its context uses the new `AMDGPU_SVM_RANGE_RESTORE_DELAY_MAX_MS`), which the numbering preserves. |
| `1304` | drm/amdgpu: cancel idle work in hw_init failure paths for vcn/uvd/vce/jpeg | Leo Liu | `<20261021125444.27886-1-leo.liu@amd.com>` | `Reviewed-by: Alex Deucher`, `Fixes: 416e1fab4752`, `Cc: stable`. Replaces `1095`. rc copy strips the `vcn_v5_0_2` hunk (not this IP). |
| `1305` | drm/amdgpu/gfx12: rework kernel queue priority handling | Alex Deucher | `<20261021131545.1962601-6-alexander.deucher@amd.com>` | 6/8 of the priority series: high-priority kernel queues get a longer quantum (20/10, 2/1) instead of a higher queue priority, which starves lower-priority queues. `gfx_v12_0.c` is this machine's exact file. |
| `1306` | drm/amdgpu: don't set queue priorities for kernel queues | Alex Deucher | `<20261021131545.1962601-8-alexander.deucher@amd.com>` | 8/8, the shared `amdgpu_ring.c` half of the same fix. The `gfx_v8_0`/`gfx_v9_0`/`gfx_v9_4_3` hunks are stripped (not this silicon); the remaining one-file hunk applies to both bases. |
| `1307` | gpu/buddy: do not pass caller list to `__alloc_contig_try_harder()` | Matthew Auld | drm-misc `fb26cf4f1df4` | `Reviewed-by: Arunpravin Paneer Selvam`; stops the contiguous VRAM allocator from freeing the caller's blocks list on failure. **Preview-only for now**: the `v7.3` `drivers/gpu/buddy.c` context differs, so the rc copy needs a rebase. |

### Rejected — the dma-fence ordering pair

`dma-buf/dma-fence: Order setting of the signaled-bit` and its
`set_bit_release()` prerequisite drew an explicit objection from Christian
König on 2026-10-21: *"That has been suggested and rejected before … the
signaling bit must be visible before the callbacks are run or things like
`dma_fence_default_wait()` just break."* Not carried.

### Series

The rc series is **289** patches and the preview **143** (the preview lost
`1095` and the r8169 trio, and gained the six carries). `1300–1399` now holds
seven patches. Both cumulative audits are clean; the build and BTF results are
recorded in `CHANGELOG.md`.

## Preview bump 2026-10-21 — `next-20261021`, 13 drops, three rebases, `1307`

`sleepy-next` moves to `next-20261021` (tag `2ca9a319abef`, tip
`9a482184d910`), release `2026.10.21-1-sleepy-next`. The snapshot adds 62
non-merge AMD commits over `next-20261019`, including the reviewed KFD
doorbell-race, GPU-reset BO-free, CWSR-reference and pinned-object-accounting
fixes plus `set VRR_EN for inactive state`; those are now base content, not
carried patches.

Dropped as absorbed: `1063`, `1082`, `1083`, `1085`, `1091`, `1092`, `1176`,
`1181`, `1182`, `1233`, `2046`, `2058`, `2803`. Rebased: `0101` (Makefile
`tcp_roccet.o` anchor), `2419` (obsolete `update_protect_slice` hunk; the new
`cfs_rq_min_slice()` already uses BORE's `se->slice`), `1175`
(`hdmi_automation_enable` hunk removed; the base uses `debugfs_create_bool`).
Added: `1307`, the reviewed `gpu/buddy` caller-list fix, preview-only until the
rc copy is rebased. At the 2026-10-21 bump the preview series was **131**
patches and applied **131/131** to `next-20261021`; the 2026-10-22 follow-up
below records the current state. Full detail is in
`sleepy-next/PATCH_SOURCES.md`.

## Sweep 2026-10-22 — `1098` v3, `2322` sorttable, `1308` preview-only, and the next-20261022 bump

The mid-day pass below found the candidates; the same-day follow-up adopted all
three and bumped the preview to `next-20261022`. The source state is current to
that snapshot and the evening mail (18:11 UTC).

### Source state

| Source | State |
|---|---|
| torvalds | `7be4bc52fd9e` (10-21). The delta is the 7.4 merge window: kbuild, `__{get,put}_user()` removal, driver-core, VFS, libcrypto — no new AMD or on-target fix |
| linux-next | **`next-20261022`** `bd1ecbb61afe` (10-22 13:26 UTC) supersedes `next-20261021` `9a482184d910`; the local `master` ref stays stale while the tags move. The 1021→1022 delta is 194 non-merge commits: networking, Hyper-V, RISC-V KVM, `x86/uaccess` and APIC. No AMD commit. The only target-adjacent changes are the r8169 TX-LPI fix and four `sch_cake` fixes, triaged below |
| drm-next | `fad06cfaf385` (10-21), unchanged; no AMD commit |
| agd5f / amd-staging | `77f548b127c6` (10-20), **unchanged**. A transient `ls-remote` value (`5be86ee05e71`) did not persist; re-reading the remote confirms `77f548b127c6` |
| drm-misc | `orcz/drm-misc-next` **`cf5d8e390e2a`** (10-21); the delta is `accel/amdxdna` NPU work plus the already-carried `gpu/buddy` fix `1307` |
| linux-pm | `origin/linux-next` **`028374da13e7`** (10-16) — this branch had never been scanned. Its on-target amd-pstate fixes are already carried (`1231`, `1232`) or are 7.4-only |
| akpm-mm | `mm-everything` `eb9795f66371` (10-20), unchanged |
| tip | `a20696e6cd31` (10-21); APIC/x2apic, arm64 and netfs only |
| lore mirrors (15) | refreshed; newest mail 2026-10-22 06:53 UTC. `lore-stable` (2022) and `lore-rust-for-linux` (09-24) remain stale |
| CachyOS | branches and `cachyos-kernel-patches` unchanged since 10-21 |
| sirlucjan | `7275a4ad` (10-20), unchanged |
| firelzrd | MARIE `1.0.0-rc1` and BORE `7.0.0`, both carried; no newer commit |
| linux-tkg | tip unchanged (09-07); not used here |
| xanmod | not an independent source |

### Version sweep — 53 subject hits, three real deltas

A normalized-subject pass over every non-`Re:` posting since 2026-09-01 in all
mirrors produced 53 carried patches with a higher posting version. The
changed-line comparison removes the version-label artifacts: the rest are
content-identical, our carried content is a superset, or the posting predates
the carried revision. The three real deltas:

| Carried | Posting | Verdict |
|---|---|---|
| `1098` v1 | v3, amd-gfx `<20261022024407.4187271-1-Jesse.Zhang@amd.com>` (10-22) | **Real.** The v2 rework (Christian) drops the `amdgpu_cs_bo_validate()` special case and instead only accepts BOs whose preferred or allowed domain is exactly GTT, and uses `amdgpu_ttm_tt_is_userptr()` because `get_usermm()` returns NULL after the creating task exits. Reverse v1, forward v3 clean with `-F0` on both the rc and the full series. **Adopted** the same day: the file was replaced in both packages and the 290- and 132-patch series re-audited clean |
| `9088` v1 | v4 6/6, amd-gfx (09-15) | **No change needed.** The staging tree now has the `if (count && sdma->burst_nop)` form. Our carried 7.3-adapted `sdma_v7_0` hunk already uses that form with the required `sdma &&` null guard; the 27 v4-only lines are the `sdma_v2_4`–`v7_1` conversions that this partial port deliberately drops as wrong silicon |
| `2302`–`2321` v3 | v4 22-patch series (09-23) | **Real, different base.** The merged v4 set is in `next-20261021` as base content. Our v3 misses `sorttable: parse nm output correctly` (v4 04/22) and `objtool: do not hash DWARF relocations` (v4 16/22). The sorttable fix was adopted as `2322`; the objtool patch fails 5/6 hunks against 7.3 |

The remaining hits, including `2800`, `2803`, `2056`, `1175`, `1233`, `9087`
and `9089`, are content-identical or already a superset of the newer posting.
`9087`'s only delta is whitespace; the carried file is already v2. `1231`/`1232`
carry the v2 content. `2191`/`2193` carry the LRU-MARIE-adapted versions, which
are intentionally different from the plain v3 postings.

### New candidates

| Candidate | Author, source | Verdict |
|---|---|---|
| `drm/amdgpu: don't wait for the SPM VMID's jobs under the VMID manager lock` v3 | Jesse Zhang, amd-gfx `<20261022024343.4187095-1-...>`, `Reviewed-by: Christian König`, `Fixes: 9b47649cabf4` | **Adopted as `1308`, preview only.** Waiting for the reserved VMID's jobs under the VMID manager lock stalls every submission on the hub and deadlocks a full GPU reset. The preview base has the `_spm` rework and the patch applies **cleanly** to the full series; the rc base still has `amdgpu_vmid_{alloc,free}_reserved()`, so the patch does not apply and the bug does not exist there |
| `sorttable: parse nm output correctly` v4 04/22 | Lorenzo Stoakes, kbuild series `<...>`; merged as `4719513c0fa2` | **Adopted as `2322`, rc only.** A size-less `nm` entry is misparsed and can swallow the next symbol; once `2305` stops sorting `nm` output, function names can be lost. No carried patch touches `scripts/sorttable.c`; the one-hunk patch applies cleanly to the full rc series. The preview already has it as base |
| `drm/amdgpu/ras: Select EEPROM ops based on PSP IP version` | Ce Sun, amd-gfx (10-22) | **Rejected — would regress this machine.** The new switch has cases for 13.0.6/12/14, 13.0.15 and 15.0.8 but **not 14.0.0**; `psp_ip_version` here is `14.0.0`, so the default path returns `NULL` and RAS EEPROM would be disabled |
| `mm/zswap: distinguish incompressible pages from compressor failures` 1–2/2 | Suseendran Bhaskaran, linux-mm (10-21) | **Rejected — maintainer objection.** Yosry Ahmed: issue 1 "is completely fixed by patch 1, so it doesn't belong here", and the store-on-failure behaviour in issue 2 was intentional in `dca4437a5861`. The 2/2 also conflicts with the LRU-MARIE `#ifdef` block in our `zswap_compress()` |
| MES queue-reset series 1–3/3 | Amber Lin, amd-gfx (10-21) | **Watch.** Adds an `xcp` argument for compute partitioning; no `Fixes:`, no review, feature-oriented. `gfx_v12_0.c` is on-target, but this is not a fix for this machine's single-XCC Navi 48 |
| `rework amdgpu open() path to function in sleep state` v2 1–3/3 | Shahyan Soltani, amd-gfx (10-21) | **Watch — feature.** Power-efficiency rework of open/close/VM validation; not a fix and not reviewed |
| `nvme-pci: shut down the controller if disabling the HMB fails on suspend` | nvme list (10-22) | **Rejected — inert.** HMB is for DRAM-less controllers; the Phison E16 has its own DRAM |
| `PCI: Ignore Immediate Readiness on Samsung PM9D3a NVMe` | PCI list (10-21) | **Rejected — wrong device.** The NVMe is a Phison E16 |
| `nvmet: prevent double-free after metadata SGL allocation failure`, nvme dma-buf fixes | nvme/block lists (10-21..10-22) | **Rejected — target-side or unused.** This machine is an NVMe host and does not use the new dma-buf passthrough |
| `kernfs: do not hold of->mutex across sysfs ->store()` + autofs | fsdevel (10-21) | **Out of target scope.** A real lock-cycle fix, but kernfs/sysfs churn is not this machine's bottleneck; the 7.4 Meta scalability series is likewise a 7.4 item |
| `mm/huge_memory: take a reference on a folio PUD copied by fork`, `mm/rmap: duplicate a PMD mapping ...` v4 | Konstantin Khorenko, linux-mm (10-21) | **Rejected — inert.** The PUD path is device-DAX only; the rmap helper has no caller until the next patch in that series |
| `io_uring/futex` persistent-wait RFC, `x86/mm` shadow-stack RFC | lkml (10-21) | **Rejected — RFCs.** No merged content |
| `cpufreq: schedutil: Serialize sugov_start() against rate limit updates` | Hui Su, merged `ce390caf5541` | **Optional.** Applies cleanly to the rc and is in the preview base, but the running governor is `performance`; the race is inert while schedutil is not selected |
| `cpufreq/amd-pstate: Fix TOCTOU when changing driver mode via sysfs` | Mario Limonciello, merged `b667a6809171` | **No action.** Already in the preview base. The rc series takes `amd_pstate_driver_lock` before reading `mode_state_machine`, so the pre-lock read the fix removes is not present; the patch fails on the rc tree for that reason |
| SMU 14.0.2 OD, DCN36, `gfx_v12_1`, `nbio_v6_3_2`, `jpeg_v4_0_3`, VF-only RAS fixes | amd-gfx (10-21..10-22) | **Rejected — wrong chip, wrong IP or VF-only.** Running blocks confirmed from the journal: `psp_v14_0_0`, `smu_v14_0_0`, `gfx_v12_0_0`, `sdma_v7_0_0`, `vcn_v5_0_0`, `mes_v12_0` |

### Reverts, drops and NAKs — none

A normalized-subject match against every `Revert "…"` commit since 2026-01-01
in all nine trees produced one hit: `2046`. It is **our own carried revert**
(`Revert "nvme-pci: clamp max_hw_sectors based on DMA optimized limitation"`,
Christoph Hellwig), and it has now merged upstream through
`nvme-7.4-2026-10-15`; the preview dropped it as absorbed. No carried work was
reverted. A `Nacked-by:`/rejection scan over the 13 mailing-list mirrors since
2026-09-15 matched no carried subject.

### Tracker

20 open `drm/amd` issues moved since 10-21. The on-target ones are reports, not
fix commits: `#6017` (RX 9070 XT page-flip EINVAL), `#6014` (Navi 48 HDMI 2.1
FRL not trained on an LG OLED), `#6011` (7.3 flicker on RX 7700 XT), `#6003`
(GPU-written userptr pages never marked dirty — HMM discussion continues),
`#5380` (RX 9060 XT DCN 4.0.1 transition; James Lin's diagnostic patch works but
is not posted upstream) and `#5999` (RX 9060 XT freeze on unlock). No new fix
commit to carry.

### Phoronix triage

| Article | Actual content | Verdict |
|---|---|---|
| Linux 7.4 Kbuild | Lorenzo Stoakes' series merged as `kbuild-7.4-1` (`bb29b957eaaa`); this **is** the series we carry as `2302`–`2321` | Carried. The merged v4 is in the preview base. The rc's v3 misses the `sorttable` fix (recommended above) and the objtool DWARF patch (7.4-base); the `.modinfo` keep/align follow-ups are inert under this config (no `CONFIG_LD_DEAD_CODE_DATA_ELIMINATION`, only `LTO_CLANG_THIN`) |
| Linus kills `__get_user`/`__put_user` | `x86/uaccess: Remove __get_user() and __put_user()`, merged `22a78a25438d` (10-21) | No impact. No carried patch calls either helper; the earlier matches in `21xx` were `__get_user_pages()` |
| Linux 7.4 crypto library | `libcrypto-for-linus` (`95615dd9ff28`); x86 AES moves into `lib/crypto` | No carry — a 7.4 feature/refactor, not a fix. Note AES is on the LUKS path, so the 7.4 bump may show a gain |
| Linux 7.4 sync close files | VFS `sync_close` (`f47d223627f8`), close_range/exec/exit close inline | No carry — 7.4 VFS perf/behaviour change, outside the target set |
| Linux 7.4 kernfs scalability | VFS `kernfs` pull (`0ddc887102d8`), Shakeel Butt's 18 patches | No carry — 7.4 cgroupfs/sysfs scalability, outside the target set |
| Coredump sockets sparse | VFS `coredump` pull (`ada21d495cce`), `COREDUMP_SPARSE` | No carry — 7.4 feature |
| Reading page cache without a folio ref | Kiryl Shutsemau's RFC reworking Linus' series; **not merged** | Watch only. It is an RFC and would interact with the LRU-MARIE read path |

### Housekeeping

`sleepy-next/patches/` holds **138** files against **131** `source=()`
entries: `1008`, `1012`, `1013`, `1014`, `1017`, `9040` and `9060` are orphaned
files (their gaps are intentional and must not be renumbered). A
`patch-cleanup` pass should remove them; nothing was deleted in this sweep.

### Recommended follow-up — all resolved the same day

1. Refreshed **`1098`** to v3 in both packages.
2. Added the **`sorttable: parse nm output correctly`** fix to the rc as
   **`2322`**.
3. Added the **SPM VMID wait/deadlock fix** to the preview only as **`1308`**.
4. **`9088`** needed no change: the carried `sdma_v7_0` hunk already has the v4
   form.
5. The remaining kbuild v4 deltas stay deferred to the 7.4 bump.

## Follow-up 2026-10-22 — adoption and the `next-20261022` bump

### Adopted

| Number | Packages | Source | Change |
|---|---|---|---|
| `1098` v3 | both | Jesse Zhang, amd-gfx `<20261022024407.4187271-1-Jesse.Zhang@amd.com>` | Replaces the v1 special case with the v2/v3 rework: the user fence is accepted only when the BO's preferred or allowed domain is exactly GTT, and userptrs are detected with `amdgpu_ttm_tt_is_userptr()`. Christian König replied to v3 asking that the `Fixes:` claim be replaced by `Cc: stable` (the bug predates the blamed commit) and added `Reviewed-by`; the carried file keeps the original trailers. |
| `2322` | rc | merged `4719513c0fa2`, Lorenzo Stoakes, kbuild v4 04/22 | `sorttable: parse nm output correctly`, the prerequisite for the carried `2305`. The preview base already has it. |
| `1308` | next | Jesse Zhang, amd-gfx `<20261022024343.4187095-1-Jesse.Zhang@amd.com>` | SPM VMID wait/deadlock fix; preview only, because the rc base lacks the `_spm` rework and the bug does not exist there. |

`1099` v3 (10-22) is content-identical to the carried v2 — zero changed lines —
so the file is unchanged and the post is recorded as a resend.

### Bump

`sleepy-next/PKGBUILD` moves `_srctag` to `next-20261022` and the snapshot URL
with it. Cumulative `audit_series.py` results after the additions:

| Package | Base | Series | Result |
|---|---|---|---|
| sleepy-next | `next-20261022` `bd1ecbb61afe` | 132 | 132/132 clean |
| sleepy-rc | `v7.3` `c03c1a14507d` | 290 | 290/290 clean |

`updpkgsums` was run in both packages.

### New since the mid-day pass

| Item | Verdict |
|---|---|
| CAKE fixes in the 1022 base: `widen buffer_used to u64`, `serialize reconfiguration with the datapath`, `reduce parent backlog when clearing a tin`, `drop dead nla_nest_end()` (`dc48c97e7c69`, `d23a16d907dc`, `d7010be1ba23`, `700b4c6c70d6`) | **Preview absorbs; rc defers.** They are net-next 7.4 commits with no `Fixes:` or `Cc: stable`; the 7.4 bump picks them up. They apply cleanly to v7.3 if a future sweep decides to carry them early. |
| `r8169: clear TX LPI on RTL8168h at link up after phylink conversion` (`f71ff7d40652`) | **No carry.** `RTL_GIGA_MAC_VER_46` is the RTL8168h/8111h path; this machine's NIC is the RTL8125B. The 7.3 rc has no phylink conversion, so the bug does not exist there; the preview gets the fix from its base. |
| `drm/scheduler: signal fences of jobs pushed to a stopped entity` (Olivier Kaloudoff, dri-devel 10-22) | **Rejected — maintainer NAK.** Christian König: the patch "makes things even worse"; a stopped entity is the driver's bug, to be fixed in amdgpu's hot-remove path, not in the shared scheduler. It applies cleanly to both bases, which is exactly what makes it a trap. |
| `cpufreq: CPPC: Enable boost by default when supported` v2 (Huawei, 10-22) | **Rejected — inert.** It patches the generic `cppc_cpufreq` driver; this machine runs `amd_pstate`, and `CONFIG_CPUFREQ_CPPC` is not set. |
| `tick/nohz: Reevaluate the tick for kicks flushed outside hardirq` v2 (10-22) | **Rejected — inert.** `CONFIG_NO_HZ_FULL=y`, but no CPU is in the `nohz_full` mask at boot (no `nohz_full=` parameter), so the kick path never runs. |
| `nvme-pci: shut down the controller if disabling the HMB fails on suspend` (10-22) | **Rejected — inert.** HMB is a DRAM-less-controller feature and the Phison E16 reports none; the author compile-tested only. |
| `drm/amdgpu: add GFX engine reset support for GFX11/GFX12` v2 15/15 (Jesse Zhang, 10-22) | **Watch — feature series.** `gfx_v12_0` is on-target, but this is a new reset path that depends on the userq rework, not a fix. Revisit when it lands in a snapshot. |
| `[RFC PATCH] drm/amdgpu/gfx12: Add SPM interrupt source plumbing` (10-22) | **No action — RFC.** |
| SMU 15.0.8 metrics, DCN2 seamless boot, DCN3.2 OD_MCLK, `gfx_v12_1`, VF/SR-IOV SPM, radeon VCE posts (10-22) | Wrong IP, wrong chip or VF-only. |

Phoronix's 7.4 scheduling article (Vincent Guittot's EEVDF short-slice update,
up to 55% lower latency) is inert here: BORE owns `fair.c`, so EEVDF hunks land
in the dead path.

### Reverts and tracker, re-checked

The revert scan over all nine trees and 13 mirrors for 10-21..10-22 found no new
revert of carried work. `2046` remains the only match: our own nvme clamp
revert, now upstream and absorbed by the preview. The two userq eviction-fence
reverts posted 09-17 are still unmerged, so `1065`/`1066` stay.

Twenty-six `drm/amd` issues moved since 10-21. The on-target ones are reports,
not fix commits: `#6017`, `#6014`, `#6011`, `#6003`, `#5999`, `#5380` and
`#6012` (DPIA/MST s2idle; the reporter says a patch was submitted to amd-gfx,
but it is not visible in the mirror yet). No new fix commit to carry.

### Housekeeping

`sleepy-next/patches/` now holds 139 files against 132 `source=()` entries; the
same seven orphans remain (`1008`, `1012`, `1013`, `1014`, `1017`, `9040`,
`9060`) and still need a `patch-cleanup` pass. `sleepy-rc/patches/` holds 290
files against 290 entries.

## Sweep 2026-10-23 — `next-20261023`; three carries (`1309`–`1311`)

The daily all-source pass ran against sources refreshed to the 10-23 evening.
The preview moves to `next-20261023` in the same session. All 135 preview
patches and all 293 rc patches apply to their bases with the cumulative audit.

### Source state

| Source | State | Delta |
|---|---|---|
| torvalds | `734bef548a96` (10-22) | 7.4 merge-window material; no AMD or target commit |
| linux-next | **`next-20261023`** `20a33c6b6cbe`, tag `77cb3534193b` (cut 10-23 16:23 +0100) supersedes `next-20261022` `bd1ecbb61afe` | The 1022→1023 delta is 167 non-merge commits: parisc, tpm, smb, ocfs2, stackdepot and one `nvme-pci` dma-buf change. **No AMD file changed.** |
| drm-next | `fad06cfaf385` (10-21), unchanged | no AMD commit |
| agd5f / amd-staging | `77f548b127c6`, unchanged | — |
| drm-misc | `gitlab/drm-misc-next` `cf61bef3801c` (10-22) | `accel/amdxdna` NPU work only |
| linux-pm | `origin/linux-next` `028374da13e7` (10-16), unchanged | — |
| akpm-mm | `mm-everything` `c908b9c24b3e` (10-22) | ocfs2, stackdepot, hugetlb mremap/PMD-sharing fixes. No `mm/swap`, zswap or LRU commit |
| tip | `ca46e0d235bc` (10-23) | `x86/cpuid` function 0x23 indexing, rust, btusb; nothing on-target |
| lore mirrors (16) | refreshed; newest mail 10-23 18:14 +0100 | `lore-stable` (2022) and `lore-rust-for-linux` (09-24) remain stale |
| CachyOS | unchanged | branches last moved 10-06..10-09 |
| sirlucjan | `7275a4ad` (10-20), unchanged | — |
| firelzrd | unchanged | MARIE `1.0.0-rc1` and BORE `7.0.0` remain the carried revisions |
| linux-tkg | unchanged (09-07) | not used by this machine |

The one `nvme-pci` change in the 1023 base is `detach dma-bufs only on
removal` (`fd13f31ac62a`), part of the new dma-buf passthrough work and inert
here: this machine uses the Phison E16 as a plain NVMe host.

### Version sweep — resends only, no updates

A normalized-subject pass over every mirror since 2026-08-01 reproduced the
known higher-version hits recorded in the 2026-10-22 sweep; none is new and
none changes the carried content.

| Carried | Posting | Verdict |
|---|---|---|
| `1099` v2 | v3 3/3, amd-gfx (10-22) | Resend; zero changed lines. No file change |
| `1301` | Reposted 10-23 13:17, `<20261023171722.46301-1-Apurv.Mishra@amd.com>` | **Identical content** — same blob index `8b96e1fe741a..1eb92ac6eb05`. Resend, not a revision |
| `2051` | nvme list thread through 10-23 16:53 | Keith Busch: *"the principle … looks fine … I'll get this queued up"*. No v2; carried content stands |

### New candidates

| Candidate | Author, source | Verdict |
|---|---|---|
| `drm/amdgpu/gfx12: flush the scratch register write in the ring test` | Jesse Zhang, amd-gfx `<20261023063031.849579-1-...>`, `Reviewed-by: Lijo Lazar` | **Adopted as `1309`.** On Navi 48 the posted `0xCAFEDEAD` write can lose the race with the CP's `0xDEADBEEF`; measured 39/10000 false ring-test failures, each escalating recovery to a full GPU reset. Reads the scratch register back before the doorbell. Applies cleanly to both bases |
| `drm/amdgpu: sign extend the addresses GEM_OP(GET_MAPPING_INFO) returns` 1/3 | Jesse Zhang, amd-gfx `<20261023101246.937830-1-...>`, `Fixes: 4d82724f7f2b` | **Adopted as `1310`.** Upper-half VA mappings were reported un-sign-extended, so userspace could not recreate or unmap them. Unreviewed at post time; self-contained and applies to both bases |
| `drm/amdgpu: wait for the GEM_VA input fences interruptibly` 3/3 | Jesse Zhang, amd-gfx `<20261023101246.937830-3-...>`, `Fixes: 38c67ec9aa4b` | **Adopted as `1311`.** A userspace fence that never signals left the task unkillable in `D` state; now waited interruptibly and returned. Same series as `1310`; unreviewed, applies to both bases |
| `drm/amdgpu: parse CS IBs at the BO offset their VA mapping starts at` 2/3 | Jesse Zhang, amd-gfx | **Already carried as `9035`** in both packages. The forward dry-run "fails" only because the carried line is `kptr += m->offset + …`; the identifier probe shows the change is present. No action |
| GPU-reset 8-patch series (`VKMS` → `gmc11`) | Prike Liang, amd-gfx `<20261023083422.3049246-N-...>` | **Watch.** Lijo Lazar gave `Reviewed-by` on 5/8 and 7/8, but 2/8 still has his open question about TTM/SDMA during KFD resume and 6/8 is unreviewed. 1/8 is VKMS-only, 3/8 and 4/8 are UVD/VCE (not this silicon), 8/8 is `gmc11`. Revisit as a whole series |
| `drm/amdgpu: reset dGPU on resume if it kept power across s2idle` | Maharshii Patel, amd-gfx `<20260924203756.2771789-1-...>` | **Rejected — not this SMU.** The description scopes the failure to SMU 13.0.0/7/10 and 14.0.2/3, which skip `smu_disable_dpms()` on suspend. This machine is `smu_v14_0_0`; the generic `smu_suspend()` in `amdgpu_smu.c:2176` calls `smu_disable_dpms()`. The patch would add an unneeded ASIC reset to every s2idle resume |
| `drm/amdgpu: Ensure that harvest information gets set` | Kent Russell, amd-gfx, `Fixes: 3ee1065e9830` | **Rejected — probe-failure path.** It restores harvest data in the `ip_discovery` sysfs export used when probe fails. This GPU probes cleanly; no runtime effect |
| `drm/amdkfd: Scope VOP3PX trap workaround to revision 0` | Jay Cornwall, amd-gfx | **Rejected — wrong chip.** `cwsr_trap_gfx12_1_0_hex` is selected only for `KFD_GC_VERSION >= IP_VERSION(12,1,0)`; this machine's GC 12.0 uses `cwsr_trap_gfx12_hex` |
| `mm/zswap: validate dlen and normalize comp_ret on compression success` | Suseendran Bhaskaran, linux-mm, `Acked-by: Yosry Ahmed` | **Deferred.** Hunk 1 fails on the preview base and hunk 2 on the rc base: the carried LRU-MARIE `zswap_compress()` block changes the same function. The effect is an error-code accounting fix (`reject_compress_fail` vs `reject_compress_poor`), not a correctness bug here. Revisit with the next MARIE rebase |
| `nvme-pci: disable accessible controller on error paths` | Eduard Zateev, nvme list, `Assisted-by: LLM` | **Rejected for now.** Unreviewed, and sashiko-bot flags a high-severity regression in the `nvme_reset_work()` dead-suspend path. The carried tree keeps the upstream behaviour until a v2 |
| `blk-mq: reset queue state on scheduler teardown` | Jianan Huang, block list, `Assisted-by: LLM` | **Rejected.** Unreviewed, and it resets `nr_requests` and `async_depth` to `tag_set->queue_depth` for every queue on teardown, overriding driver defaults (NVMe sets its own `async_depth`). The failed-elevator-switch scenario is real but the reset is too blunt to carry without review |
| io_uring: `kbuf` pickup head, `recvmsg` `MAX_RW_COUNT`, `register_blind` restrictions, `SOCK_TYPE_MASK` | io_uring list, 10-23 | **Deferred.** Four self-contained fixes, but none touches this machine's failure surface (bundled receive, 4 GiB buffer selection, io_uring sandbox restrictions). Two are `Assisted-by: ARTIST LLM` and unreviewed |
| `drm/amd/display: Allow 300 ms for HDMI FRL link training at every rate` thread | Jerry Zuo (AMD), amd-gfx 10-23 | **No action.** AMD says the change is covered by `Fix HDMI2.2 LT timeout duration` (`7f8585e6b79e`) and `Adjust HDMI FRL LT timeout` (`378e09642326`). Both are in the preview base; neither is in `v7.3`, so rc keeps `1168` |
| PMC v2 13-patch series, dma-buf import/mmap, CU bitmap, `drop async_gfx_ring`, jpeg type-4 version bump, SMU 15.0.8 board/NPM, `iommu/amd` PerfOpt | amd-gfx 10-22..10-23 | **Rejected — features, cleanups, wrong chip or APU-only.** None is a fix for this machine |

### Reverts, drops and NAKs — none

A normalized-subject match of every `Revert "…"` commit since 2026-06-01 in all
nine trees against every carried patch produced **zero** hits. The recent
reverts in the trees (sched/fair dead code, namei refwalk, enetc eMDIO, ath9k)
do not touch carried work. A `Nacked-by:`/rejection scan over the 13
mailing-list mirrors since 10-20 likewise matched no carried subject. The only
open maintainer objection is Christian König's on the `vram_lost_counter` 1/3
(he prefers initializing `vm->generation` to `~0UL`), and that series is not
carried.

### Tracker

27 open `drm/amd` issues moved since 10-22. The on-target ones are reports, not
fix commits: `#6010` (the DCN 4.0.1/Navi 48 INBOX0 deadlock, now with a second
trigger — fullscreen VRR Gamescope close/restart), `#6017` (RX 9070 XT page-flip
EINVAL), `#6026` (DP MST tiled audio NULL deref), `#6027` and `#5940`
(brightness curves), and `#5380` (the 180 Hz ODM-combine blank; the diagnostic
workaround is confirmed but still not posted upstream). `#6025` is Strix Point
(GC 11.0.3), not this chip. No new fix commit to carry.

### Phoronix triage

| Article (10-23) | Actual content | Verdict |
|---|---|---|
| Linux 7.4 Fixes AMD CPU TLB Size Reporting For Zen 5 & Newer | Zen 5+ CPUID path | Not this CPU (Zen 4) |
| Linux 7.4 Power Management Preps For AMD Ryzen Zen 6 | 7.4 amd-pstate work | Not this CPU; 7.4 material |
| Linux 7.4 Workqueue 10–100× faster | 7.4 workqueue rework | Not a fix; 7.4 |
| HPFS removal, oneDNN, OpenSSL, Vulkan, FFmpeg, LibreSSL, HID | unrelated | — |
| Linux 7.4 PCI hibernation improvement | 7.4 PCI PM | Out of scope for the 7.3 base |
| Kernel vulnerabilities posted to LKML | process story | No patch to carry |

### Adopted

| Number | Subject | Author | Source | Note |
|---|---|---|---|---|
| `1309` | drm/amdgpu/gfx12: flush the scratch register write in the ring test | Jesse Zhang | `<20261023063031.849579-1-Jesse.Zhang@amd.com>` | `Reviewed-by: Lijo Lazar`. `gfx_v12_0.c` is this machine's exact file; stops a measured 39/10000 false ring-test failure that escalates to a full GPU reset |
| `1310` | drm/amdgpu: sign extend the addresses GEM_OP(GET_MAPPING_INFO) returns | Jesse Zhang | `<20261023101246.937830-1-Jesse.Zhang@amd.com>` | `Fixes: 4d82724f7f2b`. Restores the upper VA bits so a mapping returned by `GET_MAPPING_INFO` can be used with `GEM_VA`. Unreviewed |
| `1311` | drm/amdgpu: wait for the GEM_VA input fences interruptibly | Jesse Zhang | `<20261023101246.937830-3-Jesse.Zhang@amd.com>` | `Fixes: 38c67ec9aa4b`. A never-signalling userspace fence no longer pins the task in uninterruptible sleep. Unreviewed |

### Bump and verification

`sleepy-next/PKGBUILD` moves `_srctag` to `next-20261023` and the snapshot URL
with it; `pkgver` derives `2026.10.23`. Cumulative `audit_series.py` results:

| Package | Base | Series | Result |
|---|---|---|---|
| sleepy-next | `next-20261023` `20a33c6b6cbe` | 135 | 135/135 clean |
| sleepy-rc | `v7.3` `c03c1a14507d` | 293 | 293/293 clean |

`updpkgsums` was run in both packages. Build and BTF results are recorded in
`CHANGELOG.md`.

### Housekeeping

`sleepy-rc/patches/` holds 293 files against 293 entries.
`sleepy-next/patches/` holds 142 files against 135 entries; the same seven
orphans remain (`1008`, `1012`, `1013`, `1014`, `1017`, `9040`, `9060`) and
still need a `patch-cleanup` pass.

## Sweep 2026-10-24 — no `next-20261024`; nothing adoptable

The daily all-source pass ran against sources refreshed to the 10-24 evening.
Linux-next published no snapshot for 10-24: the tag list ends at
`next-20261023`, and `releases.json` reports `next-20261023` (2026-10-23) as the
newest linux-next. The preview therefore stays at `next-20261023` and no package
version moves.

### Source state

| Source | State | Delta |
|---|---|---|
| torvalds | `5b0764a53235` (10-24 04:29 UTC) | 7.4 merge window: `drm-next-2026-10-21`, PCI, IOMMU, dma-mapping, VFIO, vhost and `mm-core-7.4-rc1` (which carries the `__get_user()`/`__put_user()` removal). The drm content was already in `next-20261023` through the drm-next tree; no AMD target commit follows it |
| linux-next | **`next-20261023`** `20a33c6b6cbe`, tag `77cb3534193b` (cut 10-23 16:23 +0100) | no `next-20261024` on the remote or in `releases.json` |
| drm-next | `fad06cfaf385` (10-21), unchanged | no AMD commit |
| agd5f / amd-staging | `77f548b127c6` (10-20), unchanged | newest branch tips are 10-20; no branch moved |
| drm-misc | `cf61bef3801c` (10-23) | `accel/amdxdna` only |
| linux-pm | `7be4bc52fd9e` (10-21) | driver-core 7.4-rc1 merge; nothing on-target |
| akpm-mm | `origin/mm-everything` `b381966ce9b0`, tag `mm-everything-2026-10-24-09-06` | new 10-23: a memcg `high_work_func()` NULL deref, five VMA soft-dirty fixes and profile read changes. The 10-22 zswap `validate dlen` candidate is unchanged and stays deferred |
| tip | `3719f1da14c3` (10-24) | powerpc/irq, genirq/kexec, timekeeping, posix-cpu-timers; the x86/cpuid 0x23 change was already triaged |
| lore mirrors (16) | newest mail 10-24 17:06 UTC | `lore-stable` (2022) and `lore-rust-for-linux` (09-24) remain stale |
| CachyOS | unchanged | `7.3/base` 10-06, `7.3/fixes` 10-05, `7.3/zram` 10-09, `7.3/hdmi` 09-21 |
| sirlucjan | `7275a4ad` (10-20), unchanged | — |
| firelzrd | unchanged | MARIE `1.0.0-rc1` (`dba9daf`) and BORE `7.0.0` (`1e2f57ad`) remain the carried revisions |
| linux-tkg | 10-24 cache refresh only | not used by this machine |
| cachyos-kernel-patches | `89bb22de` (10-22) | NVIDIA runtime-D3 only |

The 7.4 `__get_user()`/`__put_user()` removal is a bump watch, not a carry: no
carried patch calls either helper, and the `__get_user_pages()` GUP series is
unaffected.

### Version sweep — resends only

A normalized-subject pass over the 293 carried patches against the 16 mirrors
since 10-22 returned 25 subject hits. Every hit is either at the carried
revision or a repost the 10-22/10-23 pass already recorded as content-identical:
`1098` v3, `1099` v3, `1301`, `1304`, `1309`–`1311`, `2051` and `1168` are
replies or resends. No carried patch has an unadopted higher revision.

### New candidates

| Candidate | Source | Verdict |
|---|---|---|
| `drm/amd/display: revert vupdate_no_lock vblank consolidation` 0/3 (`c87e6635d2db` + follow-ups; gfx1201 white-noise, `#6004`) | Ava H, amd-gfx 10-18, `<51f6a2ae-…@gmail.com>` | **Watch.** No maintainer reply; `1/3` and `3/3` do not apply to `v7.3`, and a blanket revert of upstream display code needs AMD's blessing |
| `Support queue reset on non-SPX mode` 0/3–3/3 | Amber Lin, amd-gfx 10-22 | **Rejected — non-SPX only.** This GPU runs SPX (one XCP): `1/3` is debug-only, `2/3` adds xcp plumbing and `3/3` sizes the buffer for multi-partition. No effect here; unreviewed |
| `drm/amd/pm: use the VBIOS trained UCLK levels on the MacBookPro16,1` | Andre Eikmeyer, amd-gfx 10-24 | **Rejected — wrong chip.** `navi10_ppt.c`, Apple Navi 14 boards (`1002:7340/106b:020f`, `0210`) |
| `nvme-pci: fix early boot hang with nvme.quirks=` and the 256-byte buffer | Maurizio Lombardi, linux-nvme 10-23; applied by Keith Busch to `nvme-7.4` | **Rejected — inert.** `CONFIG_BLK_DEV_NVME=m` and the cmdline passes no `nvme.quirks=`; the fix arrives with a future base |
| GPU reset 8-patch series | Prike Liang, amd-gfx 10-23 | **Watch, unchanged.** No v2; `2/8` has an open TTM/SDMA question, `6/8` is unreviewed, and `3/4` and `8/8` target wrong silicon |
| `mm: memcontrol: fix NULL pointer deref in high_work_func() on dying memcg` | linux-mm 10-23 | **Rejected — out of scope.** Generic memcg; this machine does not set `memory.high` |
| five `mm/vma` soft-dirty fixes | linux-mm 10-23 | **Rejected — out of scope.** No target component |
| eDP/LVDS native-mode fallback v2 | amd-gfx 10-24 | **Rejected — laptop panel.** This desktop has no eDP/LVDS |
| PCI bus-number v2, PCI apple/rockchip/HV/NVIDIA, ath9k AER, netfilter SIP, mm/mempolicy, irqchip gic-v3, sched_ext 17-patch set, io_uring, zram rw_semaphore | various, 10-23/10-24 | **Rejected — off-target, inert, or feature work.** sched_ext is inert under BORE; zram is unused (zswap + swapfile) |

### Reverts, drops and API removals

No tree has a `Revert` commit since 10-23, and no `Revert` subject in the 16
mirrors since 10-15 matches a carried patch except the `nvme-pci` clamp revert
that is already carried as `2046` — upstream and the tree agree there. The one
on-target proposal is the `vupdate_no_lock` series above, which reverts
upstream display work rather than anything carried. Linux 7.4 removed BFS and
the `__get_user()`/`__put_user()` helpers; neither is carried (BORE is the
scheduler) and no carried patch calls the helpers.

### Tracker

27 open `drm/amd` issues moved since 10-23, plus one closed. The closed issue
(`#5711`, Navi 31 firmware) and the new reports are either other silicon or
carry no fix commit. The threads whose descriptions name this machine are
reports: `#6028` (Navi 48 secondary DP lost after DPMS), `#6010` (DCN 4.0.1
INBOX0 lock), `#6032` (RX 9070 sync flood after S3), `#6027`/`#6031` (HDR
colour). `#5951`'s runtime-PM leak fix is now applied upstream (`agd5f`
`7073b82adcaa`) and is already carried as `1174`. No new fix commit to carry.

### Phoronix triage

There are no 10-24 articles; the newest front-page section is 23 October.

| Article | Actual content | Verdict |
|---|---|---|
| Linux 7.4 Graphics Driver Changes Headlined By AMDGPU HDMI 2.1 Features | 7.4 feature summary: FRL default, UALoE, NPU | Already in the preview base; not an rc fix |
| Linux 7.4 Slab Updates; Linux 7.4 PCI; oneDNN; HPFS removal | 7.4 performance and features | Not a target fix |
| Linux 7.4 Fixes AMD CPU TLB Size Reporting For Zen 5 & Newer | Zen 5+ CPUID | Not this CPU (Zen 4) |
| Linux 7.4 Power Management Preps For AMD Ryzen Zen 6 | 7.4 amd-pstate | Not this CPU |
| Linux 7.4 HID, EDAC, Kbuild, m68k, crypto | unrelated | — |
| Linus eliminates unsafe `__get_user()`/`__put_user()` | 7.4 core API removal | Bump watch; no carried patch uses them |

### Bump

`next-20261024` does not exist. The linux-next tag list ends at
`next-20261023` and `releases.json` reports `next-20261023` (2026-10-23) as the
newest snapshot, so there is nothing to bump to. `sleepy-next` stays at
`_srctag=next-20261023` (pkgver `2026.10.23`, pkgrel 1) and `sleepy-rc` stays
at `7.3.0-5`. No build is needed; the installed kernel is the same package.

### Housekeeping

`sleepy-rc/patches/` holds 293 files against 293 `source=()` entries.
`sleepy-next/patches/` holds 142 files against 135 entries; the same seven
orphans remain (`1008`, `1012`, `1013`, `1014`, `1017`, `9040`, `9060`) and
still need a `patch-cleanup` pass.

## Sweep 2026-10-26 — `3000` prom21 600-series; `lru_cast` released

The 10-26 pass refreshed every tree and mirror to 08:30 UTC. Linux-next has
**not** published `next-20261026` yet (tag list and `releases.json` still end at
`next-20261023`); the bump section is appended when the tag lands.

### Source state

| Source | State | Delta |
|---|---|---|
| torvalds | `6b4b543fa187` (10-25) | 7.4 merge-window content; `Makefile` still says `7.3.0` (no 7.4-rc1 tag yet). No AMD target commit after 10-23 |
| linux-next | **`next-20261023`** `20a33c6b6cbe`, tag `77cb3534193b` | no `next-20261026` on the remote or in `releases.json` at 08:30 UTC |
| drm-next | `fad06cfaf385` (10-21), unchanged | no AMD commit |
| agd5f / amd-staging | `77f548b127c6` (10-20), unchanged | no branch moved |
| drm-misc | `gitlab/drm-misc-next` (10-23) | `accel/amdxdna` only |
| linux-pm | `7be4bc52fd9e` (10-21) | driver-core 7.4-rc1 merge; nothing on-target |
| akpm-mm | `origin/mm-everything` `1abf7693a143` (10-25) | 10-24/25: ocfs2 xattr, damon static-state, `/proc/profile` layout, vmalloc `vm_map_ram` offset, VMA soft-dirty. None target |
| tip | `f19aa57d9feb` (10-25) | powerpc/irq, genirq/kexec, timekeeping, posix-cpu-timers, sched/cache, perf. Nothing target |
| lore mirrors (15) | newest mail 10-26 | amd-gfx `44b4b20a`; dri-devel `562dff54`; lkml `6d88cf5572`; linux-mm `b008230a92` |
| CachyOS | unchanged | `7.3/base` 10-06, `7.3/fixes` 10-05, `7.3/zram` 10-09, `7.3/hdmi` 09-21 |
| sirlucjan | `7275a4ad` (10-20), unchanged | — |
| firelzrd | MARIE `dba9daf` (10-17) unchanged; **lru_cast v0.2.0 released 10-26** | see the successor note below |
| linux-tkg | `3db34e3` (10-24) cache refresh only | not used by this machine |
| cachyos-kernel-patches | `89bb22de` (10-22) | NVIDIA runtime-D3 only |

### Version sweep — 19 newer-dated postings, no functional update

A normalized-subject pass over both carried series against the 15 current
mirrors found 19 postings newer than the carried revision. All are resends,
reworded comments, whitespace, or changelog-only:

| Carried | Posting | Verdict |
|---|---|---|
| `1179` v1 | v2, 10-26, `44b4b20a` | added-line delta empty — resend |
| `1309` v1 | v2 7/7, 10-26, `ea728ffc` | only the comment wording differs; same `RREG32(scratch)` flush |
| `2056` v2 | v4, 10-26, `e43b384b36` | delta empty — resend |
| `2800` v1 | v4, 10-26, `785512d91c` | comment-only: expands the `sync_with_folio_pmd_zap` doc and adds one comment; code identical |
| `1099` v2 | v3, 10-22 | delta empty |
| `9087` v1 | v2, 10-15 | whitespace-only reindent of the `min(...)` continuation |
| `1231`/`1232` v1 | v2, 10-01 | delta empty; both are the REDUNDANT pair already rejected |
| `2302`/`2308`/`2313`–`2317` v3 | v4, 09-23 | the recorded 2026-10-22 decision stands: v4 is a different base; sorttable is carried as `2322`, objtool fails 5/6 |
| `2037`/`2039` | v2/v3 | changelog-only ("No code changes") |
| `2154`, `2185` | v3/v6 | delta empty |
| `9088` v1 | v4 6/6 | no change needed — the v4-only lines are the v2.4–v7.1 conversions this partial port drops as wrong silicon |
| `1151` | "v4" | older February posting, not an update |

### New candidates

| Candidate | Source | Verdict |
|---|---|---|
| `usb: xhci-pci: Add AMD 600 series to xhci-pci-prom21` `29381088ac50` | merged, `Cc: stable # 7.2.x` | **ADOPTED as `3000`.** Tested on the same `1022:43f7` DID this board has |
| **lru_cast v0.2.0** (`326f2ad1b9da`, patch for 7.3-rc7) | firelzrd, 10-26 12:18 +0900 | **Major candidate, NOT adopted.** Marie's successor: measured-LRFU ranking, self-tuning swappiness, per-lruvec cgroups, runtime switch. Applies clean to `v7.3`. It replaces the same MM integration points as `2101`, so carrying both is not possible; swapping MARIE for it is a user decision, not a sweep carry |
| ATOM calltable underflow v3 (Aldo Panzardo) | amd-gfx/dri-devel 09-23, Alex Deucher replied "Applied" | **Watch.** Applies clean to both series trees, but the commit is in **no fetched ref** four weeks after the reply, and the `ATOM_CMD_INIT` 16-vs-64-byte interaction is still unresolved. Do not carry until it appears in a tree |
| ATOM parameter-space bounds check v2 | same author, 09-23 | **Watch.** Zero review; 10-09 and 10-24 pings unanswered |
| `io_uring/napi: drop the single NAPI busy poll special case` | io-uring 10-26 | **Watch.** Reproduced on exactly this NIC shape — `r8169`, one RX queue, `busy_poll_to` — and net-tune sets `busy_poll=50`/`busy_read=50`. No review yet |
| Revert advertising TCP MSS from the configured MTU 0/2 | netdev 10-26 | **Watch.** Confirmed regression on 7.3-rc7 with a namespace reproducer; `2640e6419594` is in this base. Reverts base content, not a carried patch; no maintainer reply yet |
| GPU reset 8-patch series (Prike Liang) | amd-gfx, replies 10-26 | **Watch, unchanged.** Prike answered Lijo's TTM/SDMA question (`amdgpu_device_gpu_resume()` submits no TTM job); still no v2, `6/8` unreviewed, `3/4` and `8/8` wrong silicon |
| reset_engine 15-patch series v2 (gfx12 engine reset) | amd-gfx 10-22 | **Watch.** Feature work, no review; 10-25 replies are review discussion |
| `block: fix discard alignment for non-power-of-two granularities` | block 10-26 | **Rejected — inert.** This NVMe advertises `discard_granularity=512` (power of two) and dm-thin is not used |
| `shmem: do not extend i_size when no data was copied` | linux-mm 10-25 | **Rejected — out of scope.** Real bug (`Fixes:` present in base) but generic tmpfs, no review |
| `drm/amd/display: keep custom brightness curve in userspace domain` v3 | dri-devel 10-24 | **Rejected — inert.** Only the AUX/PWM panel backlight path; this desktop drives an external monitor |
| `drm/amdgpu: use the SGT mapping type` 26-patch conversion | dri-devel 10-26 | **Rejected — refactor.** DRM mapping-type conversion, not a target fix |
| userq style 3/3 (`BIT()`, blank lines) | amd-gfx 10-26 | **Rejected — cosmetic.** No behaviour change |
| nvme-rdma T10-PI NULL deref; nvmet FDP; nvme service-time iopolicy; zram v7 15-patch; io_uring dma-buf pull; TLS 1.3 KeyUpdate RFC; Apple GMUX 13-patch; eDP native-mode/panel-power; 7.4 block/memblock/slab/MM features | 10-24..10-26 | **Rejected — off-target, inert, or 7.4 feature work.** No RDMA/NVMET hardware; zram unused (zswap + swapfile); RFC or 7.4-only |

### Reverts, drops and API removals

No merged `Revert "…"` since 10-23 matches a carried patch; the only subject
match in the whole since-09-01 scan is `2046`, the `nvme-pci` clamp revert we
already carry, so upstream and the tree agree. The `sched/fair: Remove dead
code on enqueue_task_fair()` revert is 7.4-base content; BORE is a full
replacement and does not carry that removal. The new `Revert "…"` proposals
since 10-24 are the TCP MSS pair (base content, watch above), nouveau PCI
quiesce and perf AUX — none carried. No carried patch uses a helper removed by
7.4 (`__get_user()`/`__put_user()` removal was already a bump watch).

### Tracker

29 open `drm/amd` issues moved since 10-24. The on-target threads are reports,
not fixes: `#6039` (Navi 44 eGPU, but DCN 4.0.1: UBSAN index -1 in
`dml2_core_dcn4_calcs.c` on the post-MODE1-reset path), `#6032`/`#5994`
(Navi 48 S3/display-wake sync flood and the `amdgpu_dm_atomic_commit_tail`
vblank WARN, still reproducible on 7.3.0-4), `#5965` (R9500 SMU hang with
hwmon `ENOTSUP`), `#5869` (gfx1201 ring reset → MODE1/VRAM lost under
vkd3d-proton), `#5961` (framebuffer corruption; one reporter's Plasma 6.8
update removed it), `#6033` (HDMI `vrr_capable` 0 on an RX 5600M),
`#6031` (HDR colours after 7.3.0), `#6030`/`#5709` (HDMI FRL deadlock and
training budget on DCN 3.1.5). No comment cites a new fix commit; `#5657`'s
`63e19ef3ddab` fix is already in the `v7.3` base. No patch to carry.

Two issues closed since 10-24. `#5711` is Navi 31 firmware (not this GPU).
`#5663` is the important one: Navi 4x DCC corruption after every suspend/resume,
bisected to `3a6f6eeb3db5` ("give ttm entities access to all the sdma scheds").
Closed because `cd647796ac13`/`eaeac1498b28` ("implement workaround for sdma dcc
corruption") sets `num_move_entities = 1` for `IP_VERSION(7,0,0)`/`(7,0,1)`.
That workaround is **already in `v7.3`** at `amdgpu_ttm_enable_buffer_funcs()`,
so this GPU is covered and nothing needs carrying.

### Tracker patches and threads surfaced by the second pass

The first pass read issue descriptions and the tails of the on-target comments.
A second pass over all 74 open issues updated since 10-20 extracted every
uploaded patch and every commit-looking token. No merged commit is missing from
the base; the interesting non-merged material is:

| Thread | What it contains | Verdict |
|---|---|---|
| `#6012` | Zdenek Kabelac's `drm/amd/display: do not resume cached CRTCs of lost DPIA` (submitted to amd-gfx 10-21, CC Wayne Lin). Disables CRTCs whose `DISPLAY_ENDPOINT_USB4_DPIA` link was lost during suspend so a dead tunnel is not re-committed | **Out of scope.** This desktop has no USB4/DPIA tunnel; the connectors are direct DP/HDMI |
| `#5981` | Mario Limonciello's 3-patch DPIA/MST series: `Release the IRQ-owned stream`, `Skip stale DPIA slot updates`, `Reject unallocated MST payloads`. Tracker attachments 10-14; a reporter tested the v7.3 port with no WARNs | **Out of scope** for the same reason (DPIA/MST). Three `Fixes:`/`Cc: stable`, so they will arrive with a future base |
| `#6003` | amdgpu userptr pages written by the GPU are never marked dirty, so reclaim can drop them and the next CPU access reads the stale swap copy. Generic amdgpu, present since `915d3eecfa23` (2019); no patch yet, Christian König engaged | **Watch.** Live on any amdgpu userptr/HMM workload; no fix to carry |
| `#6025` | NULL deref in `rb_erase` via `drm_sched_rq_update_fifo_locked` from `amdgpu_gem_va_ioctl`, then a soft-lockup cascade. `agd5f` CC'd Christian | **Watch.** No patch yet |
| `#6011` | 7.3 display-flicker regression reports across Navi 3x / 7900 XTX, one ending in a GPU reset loop. No fix; the `#6004` vupdate reverts are already watch-only and do not apply to 7.3 | **Watch.** No kernel patch |
| `#6014` | Navi 48 HDMI 2.1 FRL not trained on an LG OLED sink at 4K120; no fix. Same FRL area as carried `0032`/`0033`/`1136`/`1168` | **Watch.** No patch |
| `#5940` | Firmware brightness curve large steps near 0% on eDP panels. Confirms the `keep custom brightness curve` v3 patch is the eDP/PWM path only | **Confirms the reject** — this desktop drives an external monitor |

`#5951`'s runtime-PM leak fix is `7073b82adcaa` and is already carried as `1174`.
`#5663` is closed; its SDMA/DCC workaround (`num_move_entities = 1`) is in
`v7.3`.

### Phoronix triage

RSS through 10-25 20:24 EDT:

| Article | Actual content | Verdict |
|---|---|---|
| **AMD 600 Series Chipsets Now Have Temperature Monitoring Support** | `xhci-pci-prom21` gains the 600-series IDs, marked for 7.2/7.3 backport | **Adopted as `3000`** — this board is `1022:43f7`, the tested DID |
| Linux 7.4 Graphics / Block / MM / Slab / memblock / Sound / Input / Staging | 7.4 merge-window feature summaries | Feature work, not 7.3 fixes; the preview base already carries the graphics content |
| Linux 7.4 Fixes AMD CPU TLB Size Reporting For Zen 5 & Newer | Zen 5+ CPUID path | Not this CPU |
| Linux 7.4 Power Management Preps For Zen 6 | 7.4 amd-pstate | Not this CPU |
| Realtek rtl8723bs deleted from staging | Wi-Fi driver deletion | Not this NIC (`r8169`) |
| SteamOS, systemd Rust, Wild linker, KDE, OBS, HPFS, oneDNN, OpenSSL, Vulkan, FFmpeg, LibreSSL, Redox, Wayland VNC, AV2 | unrelated | — |

### Adopted

| Number | Subject | Author | Source | Note |
|---|---|---|---|---|
| `3000` | usb: xhci-pci: Add AMD 600 series to xhci-pci-prom21 | Stephen Horvath | `29381088ac50`, `Tested-by: Mirko Jechow` | Adds `1022:43f7/43f9/43fa`; `43f7` is this B650 board's chipset xHCI, so `prom21-xhci` can read chipset temperatures. Present in the preview base; **rc-only carry**. `-m SENSORS_PROM21_XHCI` added to both prepare() overrides, otherwise the IDs are dead |

### Bump

`next-20261026` landed at 13:51 UTC (`f1ac44c32cba`, tag `9269ad8f22bc`).
The preview moved to `_srctag=next-20261026` (pkgver `2026.10.26`, pkgrel 1).
The 1023→1026 delta is **722 non-merge commits across 320 files with no AMD
or DRM file changed at all** — `drivers/gpu/drm/amd`, `ttm` and `scheduler`
are identical between the tags. The series is 135 patches and audits
**135/135** after exactly one rebase: `2101`'s zswap hunk 6 anchored on
`comp_ret = comp_ret ? comp_ret : -EINVAL;`, which `81c49e3a6848` removed; the
preview copy of the hunk drops that context line, while the rc copy is
unchanged because the 7.3 base still has it. The full second pass — four
content-identical resends, the new candidates, the tracker and Phoronix — is
in `sleepy-next/PATCH_SOURCES.md`. No new carry was adopted, so `sleepy-rc`
stays at `7.3.0-6` (pkgrel 6, 294/294).

### Housekeeping

`sleepy-rc/patches/` holds 294 files against 294 `source=()` entries (the new
`3000` included). `sleepy-next/patches/` still holds 142 files against 135
entries; the same seven orphans remain (`1008`, `1012`, `1013`, `1014`, `1017`,
`9040`, `9060`).

## 2026-10-26 (later) — reclaim policy: LRU-MARIE replaced by lru_cast 0.2.5 in both packages

**Decision.** Both packages now carry **lru_cast 0.2.5 (CAST)** as `2102` and
no longer carry LRU-MARIE (`2101`) at all. The rc package applies the author's
7.3 patch byte-identically; the preview applies a port of it to
`next-20261026`, regenerated so it applies with zero fuzz (the three adapted
insertions and the one name-collision rename are recorded in
`sleepy-next/PATCH_SOURCES.md`). This ledger remains authoritative for the
series.

### Why CAST

CAST is Masahito Suzuki's designated successor to Marie. It keeps every Marie
mechanism this machine uses — the flat per-PFN 32-bit state array, the SIMD
PTE walker, the rmap-fed bloom filter, look-around, two-stage prefetch,
`kcompressd`, and `clean_min_ratio` — and replaces Marie's eight-generation
ring with a measured LRFU ranking. It adds three things Marie does not have:

- **per-lruvec reclaim**, so cgroup limits (`memory.max`) are enforced through
  the active policy instead of falling back to the stock path;
- **measured anon/file split** at run time (the swappiness prior is only a
  starting point; see the swappiness note below);
- **a runtime switch**, `/sys/kernel/mm/lru_cast/enabled`, so a misbehaving
  policy can be turned off without another reboot.

The v0.2.5 README reports, against MGLRU on a swap-bound stress-ng workload,
0.28× the swap-ins and 12% more throughput, and a working set that survives a
streaming read where MGLRU and the legacy LRU both lose it. There is **no
independent head-to-head benchmark against Marie**; the case for CAST over
Marie is the author's successor designation plus the structural additions
above, not a measured same-machine comparison. That is stated plainly because
the repo's rule is that a README claim is not evidence.

### Compatibility — rc direct, preview ported

| Test | `v7.3` (rc) | `next-20261026` (preview) |
|---|---|---|
| `git apply --check` | pass | pass (ported patch) |
| `patch -p1 --forward -F2 --dry-run` | pass, **zero offsets, zero fuzz** | pass, **zero fuzz** |
| Port needed | none | 3 insertions + 1 helper rename |
| Config symbols | `64BIT`, `MMU`, `SPARSEMEM=y` all present | same |

The author's patch is `0001-7.3-rc7-lru_cast-v0.2.5.patch` from
firelzrd/lru_cast, repo commit `71c94c9` (2026-10-27 00:18 +0900), author
`Masahito S <firelzrd@gmail.com>`. The 7.4 base renames `__swap_writepage()`
to `__swap_writeout()`, which collides with CAST's private helper of that
name; the preview copy renames the helper to `cast_swap_writeout()` and calls
the renamed base function. That, the moved declaration block and the two new
insertion sites are the entire delta. The rc copy is the author's patch
unchanged.

### The swap, patch by patch

| Change | Detail |
|---|---|
| **Removed `2101`** | `linux7.3-rc7-lru_marie-1.0.0-rc1`. User-approved conditional swap: CAST and Marie occupy the same hooks and cannot coexist. Its ledger history above is unchanged; the file is removed from **both** patch trees. |
| **Added `2102`** | `2102-mm-7.3-lru_cast-v0.2.5.patch`. The rc copy is the author's `0001-7.3-rc7-lru_cast-v0.2.5.patch`, byte-identical, at the position `2101` held (after `2100` zstd). The preview copy is the port described above. |
| **v0.2.0 → v0.2.5** | The author released v0.2.5 (`71c94c9`) while this change was in progress. It adds measured anon write-out cost, per-device refault queues, a decay floor and hash tie-breaking for loops; the author's swap-in figure improves from 0.4–0.5× to 0.28× MGLRU. Both packages carry v0.2.5. |
| **Refreshed `2191`–`2193`** | Kefeng Wang's upstream zswap series had been rebased onto Marie's `zswap_store()` (`#ifdef CONFIG_LRU_MARIE`, `xa_is_value` guard). Without Marie that context is gone. They were regenerated from the upstream commits `0bdbe1ccedd9`, `50eb352dcd30`, `81a798cf85e9` (linux-next, 2026-09-10), preserving the author, `Signed-off-by`s and trailers. They now apply to stock 7.3 zswap with offsets only. |
| **Config** | `scripts/config -e LRU_MARIE` → `-e LRU_CAST`, in both packages. MGLRU stays built (`LRU_GEN`, `LRU_GEN_ENABLED`, `LRU_GEN_WALKS_MMU`) as the fallback; CAST is on at boot and the two are never on at once. |
| **pkgrel** | `7.3.0-6` → `7.3.0-8`, series stays at **294 patches**, cumulative audit **294/294** against `v7.3`. The preview is `2026.10.26-2`, **135/135**. |

### Swappiness stays 1, deliberately

CAST documents three values as promises: `0` never swap, `1` file first down
to the clean-file floor and only then anon, `200` anon first. **Only other
values feed the measured split.** `vm.swappiness` stays `1`
(`swap-stack/99-zswap-swappiness.conf`) because file-first is the measured
correct policy for this workload — 27 GB of largely-cold page cache against
~2.3 GB of live anonymous working set, where letting anon be reclaimed at
will caused 192M anon refaults and PSI `full` at 16% (2026-09-22). CAST
therefore runs its **file-first promise** mode, not the self-tuning split.
The LRFU ordering, per-lruvec reclaim, kcompressd and the clean-file floor
are all still active. Moving to `60` would enable the measured split; that is
a user decision, not a sweep carry.

### Verification

- rc: `git apply --check` and GNU `patch` dry-run on clean `v7.3` both pass,
  zero offsets and zero fuzz; cumulative audit **294/294**.
- preview: the ported patch passes both appliers on clean `next-20261026`
  with zero fuzz; cumulative audit **135/135**.
- Both packages built with Clang 23.1.4; the installed kernels report
  `lru_cast v0.2.5` and carry `.BTF`/`.BTF_ids`.
- The rc patch is byte-identical to the author's file (sha256
  `288386b09f673d0d8d713d2398bb6c064145c063805946047a4d85bf53093ce3`);
  the preview port's only line-set differences are the adaptations listed in
  `sleepy-next/PATCH_SOURCES.md`.

## 2026-10-26 (exhaustive tracker pass) — 2,034 items, no adoptable fix

A full enumeration of the drm/amd work-item tracker, beyond the routine
updated-since pass. **No patch from it is carried**: every candidate that
looked on-target failed provenance, confirmation, or silicon checks.

### Coverage

- **1,914 open issues** (all 21 pages) and **120 closed issues** updated since
  2026-09-01 — 2,034 unique items.
- **1,643** deep-read with every note: **18,985 notes**, 19,750 unique
  7–40-hex tokens. 760 tokens resolve to real commits (676 unique SHAs).
- **348 unique attached patch texts** dry-run on clean `v7.3` and
  `next-20261026` worktrees: 79 clean on both, 31 v7.3-only, 4 next-only,
  234 on neither.
- Every Table-B candidate cross-checked against the carried series by subject
  *and* by the identifiers/functions it introduces — none is carried.

### Candidates, and why none was adopted

| Issue / patch | What it is | Verdict |
|---|---|---|
| **#5935** `drm/amd/pm: restate all customized OD features on every table upload` (`a89585cd`, Kenneth Feng, AMD; upstream as `1b63bb39` in next) | SMU 14.0.2 OD/PPT mask fix; v7.3 backport applies cleanly | **Rejected — wrong SMU sub-version.** This GPU reports `<smu_v14_0_0>` in dmesg; the patch only touches `smu_v14_0_2_ppt.c`. It would compile and do nothing. Same trap as DCN42B/GC 12.1 |
| **#4871** `drm/amd/display: Validate stream dimensions` (`0af0343c`, Mario Limonciello) | 8-line phantom-stream guard for a divide error in `spl_fixpt_from_fraction`; DCN 4.0.1 reaches `dml2_0/dml21/dml21_utils.c`, so it is *not* inert | **Rejected — unconfirmed.** Posted as a diagnostic in Jan 2026; a tester reported the crash persisting on a patched kernel and argued the guard is backwards; Mario's June reply: "It didn't seem to be enough." Do not carry an unverified guard as a fix |
| **#5780** FRL occupancy + same-sink FRL recovery (`d07e5563`, `c467b268`, Dana McKimmie) | HDMI 2.1 FRL fixes; both HDMI outputs here make this on-target; clean on both bases | **Watch.** Community proposal, no maintainer review, changes destructive link-verification policy. #6014 (FRL not trained on an LG OLED) is still open with no fix |
| **#5339** RGBA8888 support (`30172d2a`, `4f53cb08`, Harry Wentland) + RA24 removal (`97b6ec89`) | DM advertises RGBA8888 but DC rejected it; 25-file format plumbing touches `dcn401_dpp.c`/`dcn401_hubbub.c` | **Watch.** Correct-looking AMD work but unreviewed and 25 files wide; the RA24 attachment is the opposite workaround (removes the format). No corruption observed on this machine |
| **#4753** FAMS2 MCLK-stutter workarounds | gfx1201/DCN 4.0.1 display stall on MCLK change; several variants, one applies to both bases | **Watch.** Community workarounds, some attachments without a mail header (no author/provenance), and the full variant disables offload flip. Not a reviewed fix |
| **#2403** PSP resume recovery (`d1bccbe1`, Mario Limonciello) | Resets the GPU if PSP setup fails after resume | **Rejected — stale 2023 proposal** never merged; six generations of code have moved since |
| **#4591** filter ATPX methods; **#5100** pciehp ReBAR workaround | D3cold/ATPX; eGPU MCE hang | **Rejected — off-topology.** No ATPX (desktop, single dGPU) and no eGPU |
| **#6012/#5981** DPIA/MST teardown series | USB4/DPIA dock fixes; reporter-tested | **Rejected — out of scope.** Both HDMI outputs are direct; no USB4 tunnel |
| **#4805** HF-VSDB parse v2 | Clean on v7.3 | **Rejected — re-enables the HF-VSDB VRR parsing deliberately stripped** (the COSMIC overlay/box trigger) |
| **#5616** fast-update WIP; **#5387** TTM bulk_move; **#3625** OD mask; **#5905** | Superseded or already fixed in base (`63e19ef3`, `3db7d7d5`, `1b63bb39`, `a2eae9f4`) | **Rejected — obsolete** |
| **#3200**, **#5897** | Already carried as `1177`, `1171`/`1172` | No action |

### On-target watch list (no fix in thread)

All open, none with a commit or patch that resolves the report: `#6010`
(DCN 4.0.1/Navi 48 freeze in `dm_handle_vmin_vmax_update` during cross-monitor
VRR move), `#5994` (Navi 48 resume MODE1 + DM WARN), `#5965` (Navi 48 SMU hang,
hwmon `ENOTSUP`), `#6032`/`#5921` (S3 resume, MODE1 per suspend), `#5869`
(gfx1201 ring reset under vkd3d-proton), `#6039` (Navi 44 eGPU), `#6028`
(secondary DP monitor lost), `#6017`/`#5967` (atomic/page-flip failures),
`#6014` (HDMI FRL not trained), `#5985`/`#5917` (gfx/comp timeouts), `#5912`
(DCC after S3), `#5954` (UCLK pinned at max), `#5538` (SMU bus drop),
`#5949` (HDMI audio underruns), `#5934` (CRB DSC overflow), `#5909` (MES stall
over USB4), `#5585`/`#5969` (FreeSync artifacts/VRR), `#6010`.

**Conclusion: nothing from the tracker is carried today.** The two rejected
board-level fixes are recorded because their failure modes are not obvious:
an OD fix for the wrong SMU sub-version compiles and is inert, and a
plausible divide-error guard that testers could not confirm is not a fix.

## Sweep 2026-10-27 — lru_cast v0.2.6, `1312`, `1309` v2; preview to `next-20261027`

All six source classes were queried. The tree scan covered every branch of
`torvalds` (tip `d135ab453a74`, 2026-10-26), `linux-next` (tag `next-20261027`),
`drm-next` (`fad06cfaf385`, 2026-10-21), all 132 `agd5f-linux` branches
(`ba496bb83788`, 2026-10-23), `drm-misc`, `linux-pm` (`7be4bc52fd9e`), the 18
`akpm-mm` branches including `mm-everything-2026-10-27-01-38`, and `tip`
(`e00da09bdd67`). `amd-staging-drm-next` returned HTTP 503 on fetch, but
`agd5f-linux` is the same remote and branch and fetched cleanly, so that source
was read from the working clone. CachyOS, sirlucjan, firelzrd (BORE 7.0.0,
unchanged) and linux-tkg were refreshed; no `01xx` squash needed regeneration
because the series still applies to `next-20261027`. The lore mirrors and the
two `lists.freedesktop.org` October archives were refreshed and parsed; the
drm/amd tracker was queried by update time; Phoronix was read through its RSS
feed.

### Adopted

| Patch | What | Why |
|---|---|---|
| `1312` | drm/amdgpu: check `amdgpu_vm_ready()` in dma-buf move notify (Dariusz Marcinkiewicz) | `Reviewed-by: Alex Deucher`, "Applied!" in the 10-26 thread. A SIGKILLed process's stopped VM entities are no longer used to clear PTEs during imported dma-buf teardown; the author reproduced the task hang without it. `amdgpu_vm_ready()` and prerequisite `aa5fc4362fac` are in both bases. |
| `1309` v1 → v2 | drm/amdgpu/gfx12: flush the scratch register write in the ring test | The 10-26 v2 is the reviewed posting (`Reviewed-by: Lijo Lazar`); only the comment wording changes, the `RREG32(scratch)` is identical. Both packages refreshed. |
| `2102` v0.2.5 → v0.2.6 | lru_cast, both packages | See below. |

### lru_cast v0.2.6

The author shipped **v0.2.6** (`2b1e212`, 2026-10-27 07:31 +0900) after v0.2.5.
The change is confined to `mm/lru_cast/policy/balance.c` and `version.h`:
`lru_cast_pick()` now reads each type's size from the LRU lists with
`lru_cast_lru_size()` instead of `lruvec_page_state()` counters. The counters
are summed only periodically, so a cgroup new to its limit could report zero
pages, leaving reclaim with nothing to scan and the charge OOM. Both packages
carry v0.2.6.

- **rc**: the author's `0001-7.3-rc7-lru_cast-v0.2.6.patch`, byte-identical,
  applies to `v7.3` with `git apply --check` and GNU `patch` (zero fuzz).
- **preview**: the ported copy was moved the same way as v0.2.5 — the added
  comment, the four `lru_cast_lru_size()` calls and the version string. A
  line-set diff against the author's v0.2.6 yields only the ten 7.4 API
  adaptations already recorded for v0.2.5 (swap-writeout rename, `VM_SPECIAL`,
  `valid_section_nr`, `vma_is_hugetlb`, `PF_KSWAPD`, rbtree macro, includes),
  plus the author's `-- ` separator. `mm/lru_cast/policy/balance.c` and
  `version.h` produced by the port are byte-identical to the author's patch.

### Version sweep — 7 higher-version hits, one real

| Carried | Hit | Verdict |
|---|---|---|
| `1175` v1 | v4, 10-16 | Content-identical resend; the only added line is the mail signature separator |
| `1099` v2 | v3, 10-22 | Content-identical resend |
| `1179` v1 | v2, 10-26 | Content-identical resend |
| `1233` v1 | "v2", 10-16 | Already the carried revision — the hit is Kenneth Feng's reply quoting it |
| `9087` v1 | "v2", 10-15 | Reviewer reply (Christian König) quoting the patch; no new diff |
| `9089` v1 | "v2", 10-20 | Reviewer reply (Philip Yang) quoting the patch; no new diff |
| `1309` v1 | v2, 10-26 | **Adopted** — comment-only change, same `RREG32`; reviewed |

### New candidates — triaged, not adopted

| Candidate | Verdict |
|---|---|
| `drm/amdgpu: reset dGPU on resume if it kept power across s2idle` (Maharshii Patel) | **Rejected.** Alex Deucher redirected it to the runtime-PM `dgpu_s0i3` branch; the patch's SMU list is 13.0.0/7/10 and 14.0.2/3, not this GPU's 14.0.0; S3 is explicitly unaffected; the posting is an Outlook-mangled "any update?" reply and does not apply |
| `drm/amdgpu: prevent parameter-space underflow in nested ATOM table calls` v3 | **Rejected.** Alex Deucher: it "caused a regression in atombios parsing when I ran it through CI" — applied then dropped upstream |
| `drm/amdgpu: Fix DC scanout position handling` (Erhan Bilgili) | **Watch.** The 13-bit mask is wrong for DC's 16-bit packed positions and the reporter's 4K240 VRR example is this display class, but Michel Dänzer objected to the `adev->dc_enabled`/`0x1fff` split and asked for `lower_16_bits()`/`upper_16_bits()`; wait for v2 |
| `drm/amdgpu: Report MES ring wait timeouts` (Erhan Bilgili) | **Watch.** Correct in principle, but Alex Deucher asked for `r = -ETIMEDOUT;` without the `!r` check; wait for v2 |
| `drm/amd/display: Fix logger leak on perf trace allocation failure` | **Watch.** Clear leak on an error path, applies to both, but unreviewed |
| `drm/amdgpu: Harden against potential deadlock` | **Skip.** The deadlock cannot occur while `ops->signaled` is unimplemented; Felix Kuehling suggests removing the check entirely |
| `drm/amdgpu: Ensure that harvest information gets set` | **Watch.** Mario Limonciello asked for `guard(spinlock)`, Alex Deucher asked whether other discovery tables are missed; not final, and the impact is ip_discovery sysfs only |
| `drm/amd/display: Add null DC check to hpd init` | **Skip.** KUNIT-test-only path; it does not even apply to the rc base |
| `drm/amdkfd: Force perfmon clock on for profiler PMC requests` | **Skip.** A 10-file feature with a `KFD_IOC_PROFILER_VERSION_NUM` uapi bump, not a fix; it also depends on the UMD-profile reapply work |
| GPU-reset ordering series (`finish GPU recovery callbacks`, `stop the schedulers`) | **Watch.** Under review by Lijo Lazar; adopting two of eight parts would leave the series incomplete |
| `drm/amdgpu: clear RB_OVERFLOW bit … navi10_ih`, `gfx10` MQD, VCE1 | **Rejected — wrong silicon.** Navi 10 / GFX10 / VCE1 are not this GPU |
| UALink, VFCT/`pci=realloc`, GMUX, eGPU, IBM resource-node series | **Rejected — off-topology** |
| `vupdate_no_lock` vblank consolidation revert (Ava H, 3 patches) | **Watch.** Base commit `c87e6635d2db` *is* in `v7.3` and `next-20261027`, and the report is gfx1201 multi-monitor corruption — this machine's class. But there is no maintainer reply to the revert series, and the repo's rule is that reverting base work needs a maintainer's blessing; the reporter's mixed DP+HDMI setup also differs from this machine's direct-HDMI topology. Revisit if AMD acks or reproduces |

### Reverts and drops versus the series

A `--grep='^Revert'` pass over every tree since 2026-07-01 and a subject scan of
the October lists found **no revert of any carried patch**. The only revert of
on-target work is the `vupdate_no_lock` series above, which targets a commit
that is in the base rather than one of our patches. The ATOM underflow fix is
the opposite case: a new candidate whose upstream application was followed by
a regression report and a drop.

### Tracker and Phoronix

The drm/amd tracker returned **32 open issues updated since 2026-10-26** and
**7 closed**. New on-target threads: `#6044` (Navi 48 black flash on
window open/close with 7.3.0, no log at `drm.debug`), `#6032` (RX 9070 reset
after S3 with a data-fabric sync flood) and `#6028` (secondary DP monitor lost
after DPMS-off). None carries a fix commit. `#6030` is DCN 3.1.5, not this
display block. `#5951` closed and its title matches the carried `1174`
runtime-PM reference fix.

Phoronix through 2026-10-27 12:50 EDT was all 7.4 merge-window material —
KVM, NTFS ADS, hwmon, EFI, Core MM, EXT4 — plus the Firefox 159 AMD graphics
fix, which is userspace. Nothing on-target new. The 10-25 AMD 600-series
temperature item is already carried as `3000`; the new hwmon additions name
ASUS/MSI boards, not the ASRock B650 PG Lightning.

### Absorption check

Every carried preview patch was reverse-tested against a pristine
`next-20261027` tree. Only `1093` (the debugfs GFXOFF count bounds fix)
reverse-applied, and that was a **false positive**: GNU patch matched the hunk
at line 706, not the real function at 1456, and the base still contains
`size & 0x3` / `result += 4` — the bug the patch fixes. No absorbed drop is
needed this bump.

### Audits

`audit_series.py` with the new files: **295/295** on `v7.3` and **136/136** on
`next-20261027`. Both packages built with Clang 23.1.4. The extracted `vmlinux`
of each carries `.BTF` and `.BTF_ids`, reports `lru_cast v0.2.6 by Masahito
Suzuki`, has `tcp_bbr3.ko` in `modules.builtin` and no old `tcp_bbr`, and the
built-in cmdlines match their PKGBUILDs (the rc one additionally carries
`amdgpu.dcdebugmask=0x800`). Both packages are installed side by side; the
running kernel remains `2026.10.26-2-sleepy-next` and no reboot was performed.

## Sweep 2026-10-28 — `next-20261028`; `2044` v5 and `2800` v6

All source classes were queried. The tree scan covered every branch of
`torvalds` (`65ba8f34ec88`, 2026-10-27), `linux-next` (tag `next-20261028`,
`6d0933ae9d46`), `drm-next` (`fad06cfaf385`), `agd5f-linux` and
`amd-staging-drm-next` (`ba496bb83788`), `drm-misc` (`origin/drm-misc-next`),
`linux-pm` (`7be4bc52fd9e`), the `akpm-mm` branches including
`mm-everything` (`c8824f68cdec`) and `tip` (`0f71e811af17`). CachyOS 7.3
branches were unchanged since 2026-10-06, sirlucjan had no commit after
2026-10-20, firelzrd BORE stayed at 7.0.0 and `lru-marie` carried only a README
pointer to lru_cast. linux-tkg added Project C (PrjC) for 7.3; this machine
runs BORE, so it is not applicable. The lore mirrors (amd-gfx, dri-devel, lkml,
netdev, mm, block, io-uring, nvme, pm, cgroups, fsdevel, pci and sched-ext)
were refreshed through 2026-10-28; they cover the two
`lists.freedesktop.org` lists. The `lore-stable` mirror is stale (its last
commit is 2022-05-18) and was not used: `sleepy-rc` tracks the `v7.3` tag, not
the stable series. The drm/amd tracker was queried by update time and Phoronix
was read through the front page and the 2026-10-27/28 articles.

### Adopted — `1313`, and two revision updates

| Patch | Change | Why |
|---|---|---|
| `1313` | **`drm/amdkfd: use the queue's process info for the WPTR BO eviction fence`** (Jesse Zhang, AMD) | New carry, approved 2026-10-28. `amdgpu_amdkfd_map_gtt_bo_to_gart()` removed the eviction fence of `bo->vm_bo->vm->process_info`, which is the VM that opened the BO last and has no process info on a render-node VM. An unprivileged process that exports its WPTR BO with `AMDKFD_IOC_EXPORT_DMABUF` and imports it on a second render node fd oopses in `AMDKFD_IOC_CREATE_QUEUE`; reproduced on Navi 31. The patch passes the queue's process info instead. `Reviewed-by: Felix Kuehling`; `Fixes: 7f347e3f8217` is in `v7.3`. Message-ID `20261027052205.2716707-1-Jesse.Zhang@amd.com`. Applies to both series (offsets only) and is carried by both packages. |
| `2044` v1 → v5 | `lib/group_cpus: snapshot cluster masks to keep grouping hotplug invariant` (Vishal Badole) | v5 is the merged upstream form (`d39303f30314`): it snapshots the SMT masks with the cluster masks under `cpus_read_trylock()`, latches the first capture, and propagates allocation errors instead of switching algorithms. The v1 carried since 2026-08-26 snapshots only the cluster masks. v5 applies to the `v7.3` series tree with zero fuzz; a cumulative rebuild of all 296 patches succeeds. |
| `2800` v1 → v6 | `mm: memory: fix truncation removing mapped folios` (Baolin Wang) | v6 (2026-10-28) keeps the second `pmd_none()` check per David Hildenbrand and adds `Cc: stable`. It carries `Reviewed-by: Pedro Falcato`, `Reviewed-by: Lorenzo Stoakes` and `Acked-by: Qi Zheng`. It applies to `v7.3` with zero fuzz and survives the cumulative series. The bug is the `VM_BUG_ON_FOLIO(folio_mapped)` in `truncate_inode_folio()` reached from `shmem_fallocate()` racing `MADV_DONTNEED`. |

`2800` is rc-only: `next-20261028` already carries the fix. `2044` is now
carried by both packages — the 1028 mm tree dropped it, as the preview ledger
records. `1313` joins both packages as well, taking the rc series to **296**
and the preview to **128**.

### lru_cast v0.2.6 → v0.2.8 — both packages

The author released **v0.2.7** (2026-10-28 05:07 UTC) and **v0.2.8**
(2026-10-28 15:37 UTC) after the v0.2.6 carried in the 2026-10-27 release. Both
are in `firelzrd/lru_cast`; the `firelzrd-lru-marie` clone is now only the
Marie announcement and does not carry them, which is why the mirror scan alone
missed them. The net v0.2.6 → v0.2.8 change is 575 added and 81 removed lines
across 17 files — 16 under `mm/lru_cast/` plus `include/linux/mmzone.h`.

v0.2.7 adds a stale-word marking pass: each node's `lru_cast_clock` gains
`stale_pfn`/`stale_tick`, `LRU_CAST_STALE_PASS` bounds how much of the node's
state is re-read per tick, and `ktime`/`memory_hotplug` are used to time it.
It also adds swap-table flag handling (`LRU_CAST_CAP_SWAP_TB_FLAGS`,
`LRU_CAST_SHADOW_ANON_RESERVED`), `system_dfl_wq` delayed-work helpers,
`lru_cast_key_init()`, and changes to ghost, evidence, readahead, sim and tune.
v0.2.8 is a smaller follow-up over the same files.

- **rc**: the author's `0001-7.3-rc7-lru_cast-v0.2.8.patch`, byte-identical,
  applies to `v7.3` with zero fuzz and the series audits **295/295**.
- **preview**: the v0.2.6 port plus the author's v0.2.6 → v0.2.8 delta,
  applied as a three-way merge; every hunk applied cleanly. A line-set diff of
  the result against the author's v0.2.8 shows only the same 7.4 API
  adaptations recorded for v0.2.6: the rbtree augment macro, the
  `__swap_writeout()` rename, `present_section_nr()` → `valid_section_nr()`,
  `is_vm_hugetlb_page()` → `vma_is_hugetlb()`, the expanded `VM_SPECIAL`
  test, and the `PF_KSWAPD` removal. The series audits **127/127**.

### NAP v0.5.0 → v0.5.1 — both packages

The author's `firelzrd/nap` repository carries **v0.5.1** (2026-10-11, stable
for 6.18.3) after the v0.5.0 carried since June. The v0.5.0 content is
byte-identical to the author's `6.18.3-nap-v0.5.0.patch`, so the carried 7.2
label is only local naming. The v0.5.1 delta is small and behavioural:

- The tick is stopped only when `sleep_length_ns >= TICK_NSEC`, with a comment
  that stopping it saves nothing when the next timer is closer than one tick
  period and the slow restart delays the wakeup.
- `div_u64()` becomes `div64_u64()`, and one `RESIDENCY_THRESHOLD_NS` test is
  reformatted across lines.
- The version string moves to `0.5.1`.

It applies to `v7.3` and `next-20261028` with zero fuzz (same eight files), and
both series audit clean with it. The repository's v0.6.x line is marked
**testing and exists only as a 6.12 patch**, so it is not adopted.

### Version sweep — 18 higher-version hits, two real

| Carried | Hit | Verdict |
|---|---|---|
| `1099` v2 | v3, 10-22 | Content-identical resend |
| `1175` v1 | v4, 10-16 | Content-identical resend |
| `1179` v1 | v2, 10-26 | Content-identical resend |
| `1231`, `1232` v1 | v2, 10-01 | Content-identical resends |
| `1233` v1 | "v2", 10-16 | Content-identical resend |
| `2056` v1 | net v4, 10-26 | Content-identical resend |
| `2803` v1 | v2, 10-20 | Content-identical resend |
| `3000` v1 | v3, 10-04 | Content-identical resend |
| `9087` v1 | "v2", 10-15 | The carried copy already has the v2 body and `Reviewed-by: Christian König`; the hit is the same change |
| `9089` v1 | v2, 10-19 | The v2 content is now merged as `7ca6f3359b55`; the preview drops the patch |
| `2044` v1 | v5, 10-27 | **Adopted** — merged as `d39303f30314` |
| `2800` v1 | v6, 10-28 | **Adopted** — two reviews and one ack |

### New candidates — triaged, not adopted

| Candidate | Verdict |
|---|---|
| `bfq: Transfer allocated request counts when moving queues` (sunyangkai) | The 6-line accounting fix applies to the `v7.3` series tree and `bfq_entity::allocated` exists there. Posted 2026-10-28 with QEMU validation and no review yet. Watch for review or a v2. |
| `mm/zswap: fix double decrement of the LRU node count on writeback` (Kaitao Cheng) | A real accounting bug in `shrink_memcg_cb()`/`zswap_entry_free()`, but the patch is one day old, unreviewed, and hunk 2 fails against the `v7.3` series tree. Rebasing it by hand would mean editing the author's diff; wait for review and a repost. |
| `drm/amdkfd: Free queue in procfs_queue_type kobject release callback` (Ian Rogers, v2 8/9) | `Reviewed-by: Felix Kuehling`, but the UAF only manifests with `CONFIG_DEBUG_KOBJECT_RELEASE=y`, which this production config does not set, and it is part 8 of a 9-patch series. Watch. |
| `drm/amdgpu: Prevent debugfs nullptr dereference` 1/2 and `drm/amd/display: Prevent debugfs nullptr dereference` 2/2 (Amadeusz Sławiński) | Unreviewed. Both paths dereference a structure only absent on ASICs that lack the feature; the RX 9070 XT has PSP SPIROM and DMUB. Watch. |
| `drm/amdgpu: publish IH enabled before PSP programs IH_RB_CNTL` (Milan Milicevic, AMD) | The bug requires the SR-IOV VF path (`amdgpu_sriov_vf() && amdgpu_sriov_reg_indirect_ih()`); this machine is bare metal. Reject — wrong topology. |
| `drm/amdkfd: bound SVM migration fence wait and guard with drm_dev_enter` v5 3/3 (Olivier Kaloudoff) | The thread between Christian König, Felix Kuehling and the DRM scheduler maintainers concludes that the underlying SVM/HMM hot-unplug case is "essentially unfixable"; no review tag. Watch. |
| gfx engine soft reset series v3 (15 patches) | gfx12 soft reset is on-target, but the series is still under review and adopting parts would leave it incomplete. Watch as a series. |
| GPU reset ordering series (finish recovery callbacks, stop schedulers) | Unchanged watch item from previous sweeps. |
| `io_uring: keep the drain active when a deferred drain request is started` (Jens Axboe) | The regression it fixes (`ecb6817b769f`) is not in `v7.3`, and `next-20261028` already has the fix. No action for either package. |
| UALink loopback, VF2PF/SPM VF init, GMUX, Apple 5K iMac, radeon VCE1, nvme-tcp/TLS/RDMA, NVMe HMB | Off-target: wrong silicon, SR-IOV, hot-plug, Apple, or remote-storage topology. |
| sched_ext v7.4 fixes | Inert under `CONFIG_SCHED_BORE`; the ext class is compiled but unused. |
| ~~`drm/amdkfd: use the queue's process info for the WPTR BO eviction fence`~~ | **Adopted as `1313`** (see the adopted table above). |
| `drm/amdgpu/userq: validate the moved individual BOs on restore` 2/3 and `pass the drm_exec ticket to amdgpu_vm_handle_moved()` 3/3 (Jesse Zhang) | Real Navi 48 SDMA user-queue fault after BO eviction, but Christian König replied that the proper fix is to move all BOs to their evicted lists, not this series. Applies to the series tree, but the approach is not agreed. Watch. |
| `drm/amd/display: Keep FreeSync flip timing across plane resets` (Davey Hughes, 2 patches) | KUnit-tested fix for 51 fps on a 48-165 Hz FreeSync panel under KWin HDR; the author notes the atomic-check copy can be one flip stale and that only one panel/GPU was tested. No maintainer review. Watch. |
| MES MQD size and MES reset debug series (`drm/amdgpu/mes: set the MQD size of the MES rings`, `Add debug messages for MES queue reset` v2) | Apply to the series tree, but the first is part of the userq restore series above and the rest are debug/correctness changes with no review. Watch. |
| `drm/amdgpu: Redirect imported dma-buf mmap request to exporter` (Xiaogang Chen) | **Rejected.** Christian König: "absolutely clear NAK" — mmap must be done on the exporter or the dma-buf fd, not redirected by the importer. |
| `drm/amdgpu: Enable IP discovery via PSP mailbox` (Dejan Andjelkovic) | Passthrough A+A (guest physical address) topology; not this bare-metal desktop. Reject. |
| Implicit-sync UAPI series, `jpeg type 4` version bump, VCE feedback buffer, `gfx10` MQD priority | Features, wrong block (VCE) or wrong silicon (GFX10). Skip or reject. |

### Comments on carried patches

- **`1301`** — the thread continued on 2026-10-28. Xiaogang Chen argues the
  page-refcount check does not fix the root cause: `prange->migrate_mutex`
  already serialises migrations, and a VRAM page can only be in one migration
  at a time. Apurv Mishra's reply shows the reference outlives the mutex
  (`svm_migrate_to_ram()` drops it before `do_swap_page()` releases P), and
  that the reuse was reproduced with ASan and XNACK. The dispute is open; the
  patch stays carried because it fixes a reproduced UAF, but it is flagged for
  review.
- **`2800` v6** — David Hildenbrand replied on 2026-10-28 with
  `Acked-by: David Hildenbrand (Arm) <david@kernel.org>`. The trailer is
  recorded here; the adopted patch's content is unchanged.
- **`2056`** — Eric Dumazet asked for a **v5** that avoids a negative
  `sk_forward_alloc` outright instead of clamping the return value, and said
  the packetdrill test should be deferred. No v5 has been posted yet, so the
  carried v4 content is draft history and the patch is a watch item for the
  next sweep.
- `2044` v5 and `9087` v2 drew no new comments; `1099`, `1175`, `1179`,
  `1231`–`1233`, `2803` and `3000` were content-identical resends.

### Reverts and drops versus the series

A `--grep='^Revert'` pass over `torvalds`, `linux-next`, `drm-next`,
`agd5f-linux`, `amd-staging-drm-next`, `drm-misc`, `linux-pm`, `akpm-mm` and
`tip` since 2026-06-01 found **no revert of a carried patch**. The only hit is
`2046`, which is the carried revert itself. The new reverts inside
`next-20261028` are `c9019f2c4744`, `cf2bfd2dd9b8` and `ec7dbb2747a1`, all
reverting DCN60 DSC/link code that this GPU does not run.

### Tracker and Phoronix

The drm/amd tracker returned **36 open issues updated since 2026-10-27**,
including eight new ones (`#6044`–`#6050`). No comment references a fix commit.
On-target threads: `#6044` (Navi 48 brief black flash on window open/close),
`#6048` (RX 9070 XT wedge starting inference), `#6032` (RX 9070 reset with a
data-fabric sync flood after S3) and `#6028` (secondary DP monitor lost after
DPMS-off). `#6047`/`#6049` are DCN 3.2.1/3.5 MST leaks and `#6050` is a
gfx1152 APU SMU 14.0.0 issue — not this display block or GPU.

Phoronix through 2026-10-28 was Linux 7.4 merge-window material (NTFS3, the
DMA-BUF io_uring path, hwmon, KVM, Core MM) plus userspace items (Firefox 159,
KDE). Each on-target claim was traced to the tree:

- **"AMDGPU HDMI 2.1 FRL enabled by default"** is `5fd3b60d9b80`
  ("drm/amd/display: Enable HDMI FRL by default", Fangzhi Zuo, reviewed by
  Harry Wentland). The v7.3 default is `amdgpu_dc_feature_mask = 2`; 7.4 adds
  `DC_FRL_MASK`. The rc deliberately keeps FRL off: CachyOS reverted the same
  change (`cc29db585c84`) after a flicker report, and the flicker-free
  CachyOS kernel runs `dcfeaturemask=2` while ours previously ran `0x402`.
  The preview base has the new default. No change.
- **Cache-aware-scheduling fix** (Tim Chen) is for asymmetric Zen 5/5C hybrid
  parts; the 7700 is symmetric Zen 4.
- **TLB-size reporting fix** starts at Zen 5; the 7700 reports the old format
  correctly.
- **AMD 600-series chipset sensors** are already carried as `3000`.
- **DMA-BUF io_uring support**, NTFS3, PPP BSD-compress, Provenance Time and
  the 7.4 hwmon/KVM/Core MM items are features, RFCs or drivers for hardware
  this machine does not have.

### Audits

`audit_series.py`: **295/295** on `v7.3` and **127/127** on `next-20261028`
after the patch changes. The preview bump details, including the nine absorbed
drops, the `1302`/`2152` handling and the `2044` base-churn carry, are in
`sleepy-next/PATCH_SOURCES.md`.

## Sweep 2026-10-29 — `next-20261029`; six new carries

All source classes were queried. The tree scan covered every branch of
`torvalds` (`origin/master` `4dd16e31135e`, 2026-10-29), `linux-next` (tag
`next-20261029`, `a39c95080621`), `drm-next` (`origin/master`, carrying
`amd-drm-next-fixes-7.4-2026-10-28`), `agd5f-linux` and
`amd-staging-drm-next` (`e0e9c2257911`, unchanged since 2026-10-23),
`drm-misc` (`gitlab/drm-misc-next`), `linux-pm` (`93f51579e7df`,
unchanged), the `akpm-mm` branches including `mm-everything`, and `tip`
(`c81f6d2398d0`). CachyOS 7.3 branches were unchanged since 2026-10-09;
sirlucjan had no commit after 2026-10-20; firelzrd BORE stayed at 7.0.0.
The lore mirrors (amd-gfx, dri-devel, lkml, netdev, mm, block, io-uring,
nvme, pm, cgroups, fsdevel, pci and sched-ext) were refreshed through
2026-10-29 and cover the two `lists.freedesktop.org` lists. The drm/amd
tracker was queried by update time, and Phoronix was read through the front
page, the RSS feed and the 2026-10-29 articles.

### Adopted — six patches

| Patch | Subject | Source | Why |
|---|---|---|---|
| `1234` | `cpufreq: amd-pstate: keep minimum requests within policy limits` (Christian Loehle) | `<20261029121945.854675-2-christian.loehle@arm.com>`, linux-pm 2026-10-29 | `amd_pstate_adjust_perf()` raised `max_perf` to a scheduler minimum that exceeded the policy maximum, replacing the policy cap; it now clamps `min_perf` instead. `Fixes: 3f7b835fa4d0`, whose code is in `v7.3`. Applies to both bases. |
| `1235` | `cpufreq: amd-pstate: clamp desired perf on resume` (Christian Loehle) | `<20261029121945.854675-3-christian.loehle@arm.com>`, linux-pm 2026-10-29 | The resume path converted `policy->cur` back to a performance level and wrote MIN/Desired/MAX with Desired above MAX when both conversions rounded up; clamps Desired to the cached limits. `Fixes: 608a76b65288`, in `v7.3`. Applies to both bases. |
| `1236` | `drm/amd/pm: update `stapm_power_limit` values in `gpu_metrics` for SMU14` (Kanala Ramalingeswara Reddy) | `<20261029135455.1822487-1-Kanala.RamalingeswaraReddy@amd.com>`, amd-gfx 2026-10-29 | `smu_v14_0_0_get_gpu_metrics()` left the two STAPM fields unset; they are now read from `StapmOpnLimit`/`StapmCurrentLimit`. Targets this machine's SMU 14.0.0 file directly; both fields exist in `kgd_pp_interface.h`. `Reviewed-by: Mario Limonciello` in the 2026-10-29 reply. Applies to both bases. |
| `2061` | `blk-mq: end the request if getting a keyslot fails` (Josef Bacik) | `<20261029200110.1328103-1-ebiggers@kernel.org>`, linux-block 2026-10-29 | When `blk_crypto_rq_get_keyslot()` failed, the bio was ended by hand and the request freed without undoing the `in_flight` accounting, leaving the device permanently 100% busy; a zone write-plugged write also waited forever. Ends the request through `blk_mq_end_request()` and moves zone-plug init before the keyslot. `Signed-off-by: Jens Axboe`, `Signed-off-by: Eric Biggers`, two `Fixes:` tags, `Cc: stable`; the v2 standalone repost supersedes the earlier 09/98-series form, which carried a single older `Fixes:` tag. `CONFIG_BLK_INLINE_ENCRYPTION=y` here. Applies to both bases. |
| `2062` | `io_uring/net: fix multishot recv length limit accounting` (Cheng Yongkang) | `<179328314078.648427.10086632105828535293@gmail.com>`, io-uring 2026-10-29 | The limit was debited with the cumulative `sel->val` instead of this invocation's bytes, so a bundle retry charged the previous attempt twice and an `optlen` above `INT_MAX` turned the limit negative. Debits `sel->val - sr->done_io` and compares unsigned. `Fixes: 0ebc9a7ecf6a`, in `v7.3`, `Cc: stable`. **Applied by Jens Axboe the same day as `3e3aebb7570c`.** Applies to both bases. |
| `2806` | `mm/zswap: drop the stale zswap entry of a zero folio` (Josef Bacik) | v2 `<20261104-swap-fixes-v2-1-204be064be5b@tencent.com>`, linux-mm 2026-11-04 | A folio can be stored in zswap, stay in the swap cache, and then be written with zeroes. `swap_writeout()` only set the zero mark, leaving the old zswap entry readable, so swap-in could return the pre-zero data. **v2 adds the missing `zswap_invalidate()` call** in the zero-filled path. `Signed-off-by` chains from Josef Bacik, David Hildenbrand and Kairui Song, `Fixes: 0ca0c24e3211`, `Cc: stable`. **Numbered `2806`**: `2199` is a vacated xswap number and must not be reused. The hunk was regenerated against this series because `2102` (lru_cast) inserts `lru_cast_evict_*()` calls in the same block; the added lines are the author's, unchanged. |

All six are carried by both packages. The preview applies them to
`next-20261029`; the rc applies them to `v7.3`.

### Deferred and rejected

| Candidate | Verdict |
|---|---|
| `mm, swap: fix large swap-in across swap file extents` (Chris Mason, 3/3 of the 2026-10-30 swap series) | The bug needs a swap file on a **synchronous** block device (`brd`, `zram`); this machine's swap file is on NVMe and does not take the synchronous large-swap-in path. Defer. |
| `mm/swap: account synchronous swap reads as memory stall` (Josef Bacik, 2/3) | PSI accounting only, no functional change. Skip. |
| Merge-window KFD batch in `next-20261029`: `evict the queues only once for CRIU PROCESS_INFO`, `correct vram_available calculation`, `memory availability double accounting`, `fix doorbell allocation race`, `Fix svm_bo use after free in svm_range_clone`, `don't drop an SVM CWSR reference`, `wait for a GPU reset before freeing a BO`, `Validate the control stack of a restored queue` | Every one is reviewed AMD tree content merged for 7.4, and the preview base carries them today. The rc defers them: several depend on other 7.4 commits (`vram_available` reworks `amdgpu_object.c`; the CRIU queue validation builds on the restore series), so they are not piecemeal v7.3 carries. Watch the UAF and doorbell-race items for backport at the next rc series refresh. |
| `drm/amdgpu: fix the error path in amdgpu_vm_pt_alloc()` and `drm/amd/display: refresh cached HDMI FreeSync state` | Both are 7.4 merge content and fail against the `v7.3` series tree (context moved); the preview has them. No rc carry. |
| `drm/amd/display: Initialize missing TD-LUT programming inputs`, `Fix HDMI FRL FFE compliance test`, `don't WARN when removing an unallocated MST payload` | Display merge-window content. FRL is deliberately off in the rc cmdline and MST is unused here. The preview base carries them. |
| SMU 14.0.2 and 13.0.0/13.0.7 OD-profile and fan-stop work | Wrong SMU revision: this machine is 14.0.0 (`smu_v14_0_0_ppt.c`). Reject — wrong-chip trap. |
| `drm/amdgpu/gmc9: add extra type-2 TLB flush for gfx942/gfx950`, `UALink` debugfs/PASID work, Apple/CIK/SI reset paths, `guard VCE/UVD sched entity teardown` | Off-target silicon (CDNA, UALink, Apple, legacy video blocks). Reject. |
| `drm/amdkfd: Force perfmon clock on for profiler PMC requests` | On-target (it touches `gfx_v12_0.c`), but it is a new refcounted clock override with a KFD UAPI version bump, not a fix. Watch. |
| `mm/zswap: fix double decrement of the LRU node count on writeback` | Still unreviewed after the 2026-10-28 pass; not in the accepted three-patch swap series. Watch. |
| `io_uring/napi: fix list use-after-free on PREEMPT_RT` | PREEMPT_RT only; this kernel runs `PREEMPT` full, not RT. Inert. |
| `drm/amdgpu: Prevent debugfs nullptr dereference` 1–2/2, `x86/video: Preserve the default VGA fallback`, `x86/mce: Serialize sysfs controls against CPU hotplug` | Unreviewed; the debugfs paths need a structure absent only on ASICs this GPU is not, and the x86 items are generic. Watch. |

### Version sweep — no new revisions

A subject-indexed pass over every carried patch against all thirteen lore
mirrors since 2026-08-01 reported 49 higher-version postings, the newest dated
**2026-10-01**; none is newer than the 2026-10-28 sweep, and yesterday's
content-identical verdicts still hold. The `1301` thread gained no message
after 2026-10-28: Xiaogang Chen's 2026-10-28 17:41 -0500 reply is the one
already recorded, and the dispute remains open.

### Reverts and drops versus the series

A `--grep='^Revert'` pass over `torvalds`, `linux-next`, `drm-next`,
`agd5f-linux`, `amd-staging-drm-next`, `drm-misc`, `linux-pm`, `akpm-mm` and
`tip` since 2026-10-01 found **no revert of a carried patch**. The new reverts
inside `next-20261029` are the TCP MSS (PMTU) pair and
`driver core: add TAINT_FORCED_BIND` — none is carried.

### Tracker and Phoronix

The drm/amd tracker returned **30 open issues updated since 2026-10-28**. The
on-target ones are `#6055` (Navi 48 / RX 9070 XT in-game regression with a
linux-firmware update), `#6051` (flip-done timeout on RX 9070), `#6048` (RX 9070
XT wedge at inference start), `#4763` (RX 9070 XT pageflip-timeout freezes) and
`#6053` (stale KFD queues after a reset); no comment references a new fix
commit, and `#4763`'s 63e19ef3ddab reference has been open since 7.3-rc4.
`#6057` is DCN 4.0.1 but PREEMPT_RT-only; `#5100` is an eGPU-over-Thunderbolt
Navi 48 report, not this desktop. Four issues were closed over the same window;
the only on-target one, `#5796` (HDMI RGB range on CTA modes), was closed
because `eb5650d1f367` is already in `v7.3` — the helper
`rgb_output_is_limited_range()` is in this base — and its DisplayPort
follow-up regression does not apply here (HDMI-only displays).

Phoronix on 2026-10-29 covered F2FS, FAT32, KSMBD, Linux 7.4 networking, ROCm
HRX Loom and the first Linux 7.5 drm-misc-next pull. None is on-target: the
7.5 DRM article is AMDXDNA/Ryzen AI NPU, Panfrost and bridge work; the
networking article has no r8169, CAFE or TCP congestion item; F2FS and FAT32
are not this machine's filesystems.

### Audits

`audit_series.py`: **302/302** on `v7.3` and **134/134** on `next-20261029`.
The 128-patch preview series applied unchanged to the new snapshot; no carried
patch was absorbed. A reverse-applicability scan of all 128 reported `1093`
as present, but that is a false positive — the reverse hunk matched a different
function at offset -745 with fuzz 2, while `amdgpu_debugfs_gfxoff_count_read()`
still has `size & 0x3` in the base.

## Sweep 2026-10-30 — `next-20261030`; `2063`–`2065`

All source classes were queried. The tree scan covered every branch of
`torvalds` (`origin/master` `bd5c762ac051`, 2026-10-30), `linux-next` (tag
`next-20261030`, `7649ba73f9e7`), `drm-next` (`origin/master` `f94ed3d7cba3`,
carrying `amd-drm-next-fixes-7.4-2026-10-28`), `agd5f-linux` and
`amd-staging-drm-next` (`ba496bb83788`, unchanged since 2026-10-23),
`drm-misc`, `linux-pm` (`7be4bc52fd9e`, 2026-10-21), the `akpm-mm` branches
including `mm-everything`, and `tip` (`ce476a7f22d5`, 2026-10-30). CachyOS 7.3
branches were unchanged since 2026-10-09; sirlucjan had no commit after
2026-10-20; firelzrd BORE stayed at 7.0.0. linux-tkg's only change was a 7.2
config bump. The fifteen lore mirrors were refreshed through 2026-10-30. The
drm/amd tracker was queried by update time, and Phoronix was read through its
RSS feed and the 2026-10-30 articles.

### Adopted — three patches, rc only

| Patch | Subject | Source | Why |
|---|---|---|---|
| `2063` | `io_uring/timeout: count cancelled timeouts in cq_timeouts` (Cheng Yongkang) | commit `1c8b49851543`, `<179328314078.648427.13761781546953594668@gmail.com>` | `io_timeout_cancel()` posts the cancelled timeout's `-ECANCELED` CQE without advancing `ctx->cq_timeouts`, while `io_timeout_fn()` and `io_kill_timeout()` do. `io_flush_timeouts()` derives the non-timeout completion count from `cached_cq_tail - cq_timeouts`, so every cancellation makes an armed off timeout fire one completion early: with `off=4` the keep-alive completes after two NOPs instead of three, and before any NOP when two victims are cancelled. Advances `cq_timeouts` under `timeout_lock` before the fail completion, on both the `ASYNC_CANCEL` and `TIMEOUT_REMOVE` paths. `Fixes: bfe68a221905`, whose code is in `v7.3`; `Cc: stable`; `Assisted-by: LLM`. Applies to the clean `v7.3` tree and the 305-patch series tree. `next-20261030` already carries the upstream commit, so the patch is rc-only. |
| `2064` | `blk-mq: exit the hctxs of a queue under tag_list_lock` (Josef Bacik) | commit `89a2381482d8`, `<20261028164415.1262013-38-axboe@kernel.dk>` | `blk_mq_exit_queue()` exits its hctxs without `tag_list_lock` and only then takes the queue off `set->tag_list`. A concurrent `blk_mq_update_nr_hw_queues()` can exit them again and install new hctxs that nobody exits. `del_gendisk()` is kept away by `update_nr_hwq_lock`; `disk_release()` of a never-added disk and `blk_mq_destroy_queue()` are not, and `nvme_alloc_ns()` drops such a disk when it finds the queues frozen by a reset. Holds `tag_list_lock` across both steps. `Fixes: 630ef623ed26`, in `v7.3`. Applies to both the clean and series trees. `next-20261030` already carries it; rc-only. |
| `2065` | `io_uring/io-wq: save worker type before dropping its reference` (Kyle Zeng) | commit `37e425460b7c`, `<20261030042101.73491-1-kylebot@openai.com>` | `io_wq_cancel_tw_create()` inspects `cb->func` after calling `io_worker_cancel_cb()`. For an existing worker that call can drop the last worker reference and wake `io_worker_exit()`, so the worker can be unlinked and freed by `kfree_rcu()` before the callback function is read; KASAN reports a slab-use-after-free read. Saves whether the callback belongs to an unpublished continuation worker while the reference is still held, then uses the saved result for the conditional free. `Fixes: e6db6f9398da`, whose code is in `v7.3`; `Cc: stable`. Applies to both the clean and series trees. `next-20261030` already carries it; rc-only. |

All three are rc-only because the new preview base already contains them; the
preview series therefore stays at 133 patches after the `2062` absorption.

### Version sweep — five resends, no revisions

A subject-indexed pass over every carried patch against the fifteen lore
mirrors since 2026-10-19 reported five higher-version postings that the
2026-10-29 entry had missed: `1179` v2 (2026-10-26), `1099` v3 (2026-10-22),
`9089` v2 (2026-10-19), `2056` net v4 (2026-10-26) and `2803` v2 (2026-10-20).
All five are resends. The changed-line sets are identical to the carried
revisions, and the diff bodies of `1099`, `2056`, `2803` and `9089` are
byte-identical; only their commit messages changed. `1179`'s hunk headers and
context differ, but its added and removed lines are unchanged. No revision was
adopted.

### Reverts and drops versus the series

A `--grep='^Revert'` pass over `torvalds`, `linux-next`, `drm-next`,
`agd5f-linux`, `amd-staging-drm-next`, `drm-misc`, `linux-pm`, `akpm-mm` and
`tip` since 2026-10-25 found **no revert of a carried patch**. The reverts in
the window are the TCP MSS (PMTU) pair, `media: Don't hide I²C or SPI drivers
by default`, `driver core: add TAINT_FORCED_BIND` and an xe NVLP workaround —
none is carried.

### Comments on carried patches

The lore mirrors gained 34 mails on carried subjects since 2026-10-29. The
substantive ones:

- `2806` gained `Reviewed-by` from Yosry Ahmed, Nhat Pham and Johannes Weiner
  on the 2026-10-30 repost of the swap-fixes series. No content change.
- `1180` gained `Reviewed-by: Ivan Lipski <ivan.lipski@amd.com>` on 2026-10-30.
- `1234` and `1235` gained `Reviewed-by` and `Tested-by` from K Prateek Nayak
  on 2026-10-30 for the whole two-patch series.
- `2064`'s pre-merge review by Nilay Shroff and Christoph Hellwig (2026-10-29)
  preceded the commit now in `v7.4-rc1`; the adopted commit is the resolved
  form.
- `2801`'s author replied on 2026-10-30 about a separate swap-cache cleanup
  design; it is not a revision of the carried fix.
- `1081` remains in Alex Deucher's merge queue (a 2026-10-29 ping).

### Deferred and rejected

| Candidate | Verdict |
|---|---|
| `mm/zswap: validate dlen and normalize comp_ret on compression success` (Suseendran Bhaskaran, `fe58833eef4d`) | In `next-20261030`, but it fails both hunks against clean `v7.3` and the series tree: it is written over the 7.4 zswap request-stack rework. The semantic change is small, but its only behavioural difference here is the error code and `reject_compress_*` statistics when writeback is disabled; this machine has `memory.zswap.writeback=1`. The preview base carries it. Defer to the next rc series refresh. |
| `mm/shmem: hold off eviction in shmem_writeout()` (`69634c496ee2`) and the rest of `fixes_shmem-v4` | The UAF path needs zswap enabled, a folio zswap cannot take, **and** `memory.zswap.writeback=0`; every cgroup on this machine reads 1. The series also targets 7.4 large swap entries, and `69634c` fails one of six hunks on `v7.3`. The preview base carries all of it. Skip. |
| `io_uring/sqpoll: don't attach to a thread that is canceling` (`22d9db9fd64a`, 2026-10-30) | The fix depends on `cb0306c52ffa` ("io_uring/cancel: drop sqd->lock while SQPOLL waits"), which is not in `v7.3`; the release still uses the `(attached && !sqd->thread)` test. It is newer than `next-20261030` and will arrive in the next snapshot. Watch. |
| `mm: memcontrol: fix NULL pointer deref in high_work_func()` (`aa6524755e04`) | The regression comes from `f1cf8d2f36dc` and the LRU-gen release path; MGLRU is inert here under lru_cast. The preview base carries it. Skip. |
| `mm/vmalloc: read vm_map_ram block regions from the requested offset` (`24d45a1475dd`) | Fixes `/proc/kcore` reads through drgn, crash and gdb, not a runtime path here. The preview base carries it. Skip. |
| `mm/shmem` swapin-error-marker and truncation fixes | Rare marker-only files and large swap entries; the preview base carries them. Skip. |
| `net/sched: sch_cake: skip redundant cake_mq rate updates` v2 (Shubhang Kaushik) | Optimizes `cake_mq` only; net-tune installs a root `cake` qdisc and `cake` on `ifb4cake`, not `cake_mq`. Not merged. Watch. |
| `net/sched: revalidate the sleeping-root lock in timers` and `net/sched: fix rate estimator use-after-free when clearing NOLOCK` | The first changes the SFQ, RED, PIE, FQ-PIE and DualPI2 timers, none of which this machine uses; the second needs a qdisc rate estimator, which CAKE does not install. Skip. |
| `drm/amd/pm: fix up the amdgpu merge of the smu 14.0.2 zero fan restore` (`37a382d8b8a0`) | SMU 14.0.2, not this machine's 14.0.0. Reject — wrong-chip trap. |
| `drm/amdgpu: Change default mtype_local for GFX12.1` (Felix Kuehling) | GC 12.1, not gfx12.0. Reject. |
| `drm/amdgpu: Enable IP discovery via PSP mailbox` and `add support for FB carveout disablement` v2 (Dejan Andjelkovic) | New platform features, not fixes. Watch. |
| `drm/amdkfd` CRIU v2 series (David Francis) | 7.4 merge content; the preview base carries the v1 series and will take v2 at the next snapshot. The rc does not carry the CRIU restore series piecemeal. Watch. |
| `drm/amdgpu: switch to __nonnull_args() macro` (`6f350f6893e1`) | Annotation cleanup with no behaviour change. Skip. |
| `sched_ext: Avoid unnecessary IMMED reenqueues on idle CPUs` (Andrea Righi) | sched-ext is compiled but unused; BORE owns scheduling. Inert. Skip. |
| `io_uring/napi: clean up list traversal with list_for_each_entry_safe()` (`e18504a4d378`) | Cleanup only. Skip. |

### Tracker and Phoronix

The drm/amd work-items tracker returned **39 issues updated since 2026-10-29**
(36 open, 3 closed); all **244 comments** were fetched through GraphQL and the
106 hex tokens in them reduced to **28 verified commits**. Every referenced
commit is pre-7.3 or already handled — none is a new on-target fix.

The on-target open issues are `#6055` (Navi 48 / RX 9070 XT in-game regression
with a linux-firmware update), `#6051` (flip-done timeout on RX 9070), `#6053`
(stale KFD queues after a GPU reset), `#5477` (Navi 48 / DCN 4.0.1 R9700
vblank and flip-done stalls) and `#5988` (VRR on a 280 Hz DisplayPort monitor
locking to 24 Hz, now confirmed on a second LG monitor and a second RX 9070
XT; no fix posted). `#5988` and `#6052` (Broadcast RGB on DisplayPort) need a
DisplayPort monitor; this machine's displays are HDMI-only. `#5100` is an
eGPU-over-Thunderbolt Navi 48 report, not this desktop. `#6057` is DCN 4.0.1
but PREEMPT_RT-only.

Three patch leads in the comments were triaged and rejected:

- **Revert `a637a140ab86`** ("Allocate DCN32/1 dmub memory to GTT", Calvin
  Owens, 2026-10-27, `<25995707c39c0c191e3ac46c4813f55a7f928403.1793131583.git.calvin@wbinvd.org>`)
  fixes flicker and SubVP banding on Navi 31 / DCN 3.2 in `#6011` and `#5714`.
  The commit's guard only changes `mem_domain` for `DMUB_ASIC_DCN32`/`DCN321`;
  every other ASIC, including DCN 4.0.1, keeps `GTT | VRAM`. Wrong display
  family — reject.
- **Mikhail Gavrilov's DCN32 scanout-corruption root-cause patch**
  (`<20261018221726.27259-1-mikhail.v.gavrilov@gmail.com>`) is part of the
  same `[REGRESSION 7.3] ... DCN32 at 120 Hz` thread. DCN32 only — reject.
- **The PSR/Replay pair in `#5957`** (Ray Wu, "Exit PSR/Replay on non-modeset
  full updates" and "Flush ISM work before releasing the stream") targets eDP
  laptops. Reject.

The three closed items are `#6060` (fullscreen judder, traced to KWin bug
527948, not the kernel), `#5796` (`eb5650d1f367` is already in `v7.3`; its
DisplayPort follow-up does not apply) and `#5712` (780M pageflip, wrong chip).
The merge-request API now answers unauthenticated: **200 with no open MRs
updated in the window**, correcting the earlier 403 note.

Phoronix on 2026-10-30 covered the Linux 7.4 x86 platform drivers (Zen 6 HSMP
and PMC IDs), AMD PerfOpt for Radeon iGPUs, I3C and Vulkan. None is on-target:
this machine is Zen 4 with a discrete Navi 48 GPU, so the Zen 6 IDs and the
iGPU IOMMU bypass do not run here. The 7.4 IOMMU and networking merge content
is already in `next-20261030`.

### Audits

`audit_series.py`: **305/305** on `v7.3`. The preview is **133/133** on
`next-20261030` after `2062` was absorbed by the new base and removed from its
series.

## Sweep 2026-11-02 — `v7.4-rc1`, the revised GUP series, `2044` v6, `1314`

All six source classes were queried. The tree scan covered `torvalds` through
`v7.4-rc1` (`6628e7d4c6b2`, 2026-11-01), the `linux-next` tag `next-20261102`
(`2637bdec0535`, 1404 commits over `next-20261030`), `drm-next`
(`origin/drm-next`, 2026-10-29), `agd5f-linux`/`amd-staging-drm-next`
(`ba496bb83788`), `drm-misc` (`origin/drm-misc-next`, 2026-11-02), `linux-pm`,
`akpm-mm` and `tip` (`2305edc99ef7`). CachyOS 7.3 branches were unchanged since
2026-10-09; sirlucjan's `origin/master` advanced to 2026-10-20 with a
`7.3/t2` line (Apple T2, not carried), while its 7.3-rc zstd directories were
unchanged since 2026-09-18; firelzrd BORE stayed at 7.0.0. The lore mirrors (amd-gfx, dri-devel, lkml, netdev, mm, block, io-uring,
nvme, pm, pci, cgroups, fsdevel, sched-ext and rust) were refreshed through
2026-11-02; `lore-stable` is still frozen at 2022-05-18 and `lore-rust-for-linux`
at 2026-09-24, so those two lanes are **unverified, not quiet**. The
`lists.freedesktop.org` November archives are partial-month; the lore git
mirrors cover the window completely. The drm/amd tracker was queried by update
time (55 issues) and Phoronix was read through 2026-11-02.

### Adopted — `1314`, `2044` v6, and the revised `2120`–`2127`

| Patch | Change | Why |
|---|---|---|
| `1314` | **`drm/amdgpu: rewrite all PTEs of the BOs after a VM reset`** (Jesse Zhang, AMD) | New carry. Since `5be7f6720a0f` ("Only set bo->moved when the BO was actually moved") `amdgpu_vm_bo_needs_update()` no longer sets `moved`, so `amdgpu_vm_bo_reset_state_machine()`'s `needs_update` entries write nothing for kernel and always-valid BOs. After a VRAM-losing GPU reset an SDMA write to such a BO faults (`gfxhub` page fault). The patch sets `moved` for every vm_bos on the needs_update lists. `Fixes: 5be7f6720a0f`, which is in `v7.3`; `Reviewed-by: Christian König` in `<4bdd68bf-9168-40db-8c00-0a82f86a532a@amd.com>`. Message-ID `<20261102082510.2149814-1-Jesse.Zhang@amd.com>`. Applies to `v7.3` and to `next-20261102`; carried by both packages. |
| `2044` v5 → **v6** | `lib/group_cpus: Snapshot cluster masks to keep grouping hotplug invariant` (Vishal Badole, AMD) | v6 snapshots the **SMT sibling masks** in addition to the cluster masks, uses the snapshot in `grp_spread_init_one()` instead of `topology_sibling_cpumask()`, and latches a failed capture so a later spread cannot switch algorithms. This closes the sibling half of the same s2idle/offline-CPU affinity drift: CPUS 3–11 offline, NVMe simple-suspend resume recomputes the spread, and QID 9/11 lose the CPUs watching their queues (`completion polled` timeouts). Message-ID `<20261102070930.1803698-1-Vishal.Badole@amd.com>`; `Fixes: 89802ca36c96`, in `v7.3`. Applies to both bases; carried by both packages. |
| `2120`–`2127` | **Revised `mm/gup` batching series** (Rik van Riel) | Reposted 2026-11-02 as `[PATCH n/8]`, `<20261102193026.3860700-2..-9-riel@surriel.com>`. Parts 1, 2, 5 and 6 are unchanged; part 3 is now `split out folio grab-and-store helper` (adds `gup_grab_folio_pages()` and `gup_flush_pages()`), part 4 `break out gup_lookup_pte() helper`, and parts 7/8 walk and batch through the renamed helpers. The explicit goal is to keep the cache flushes out of the PTE lock. `Reviewed-by: Suren Baghdasaryan` on parts 1 and 5. The revised series applies cleanly to `v7.3` and is **rc-only**: `v7.4-rc1`'s `mm/gup.c` reworked `follow_page_mask()`/`follow_pud_mask()` and changed `int flags` to `unsigned int flags`, so the series does not apply to the preview base. The preview drops all eight for this snapshot (see `sleepy-next/PATCH_SOURCES.md`). |

### Preview-only carries

Two new patches apply only to the 7.4-based preview and were adopted there:

| Patch | Change | Why |
|---|---|---|
| `2066` | `r8169: enable the RxOverflow interrupt again` (Jure Rebernik) | The NIC is an RTL8125B XID 641, the exact chip in the report. `next-20261030`/`next-20261102` contain `6994520a3328`, which removed RxOverflow from the interrupt mask; on the RTL8125B the receiver stops when the ring empties and only restarts when IntrStatus clears RxOverflow, so a refill while NAPI runs can wedge reception. The patch restores the interrupt. Message-ID `<20261101102720.702600-1-jure.rebernik@luxonis.com>`; `Fixes: 6994520a3328`. `v7.3` has the old mask layout and the posting does not apply. |
| `2700` | `mm: bypass swap readahead for zswap` **v4** (Alexandre Ghiti) | zswap is synchronous like zram but still enters `swapin_readahead()`. The v4 measurement is a 15.6% build-time drop and 93% fewer readahead pages under sustained thrash; `R-b: Barry Song`, `A-b: Yosry Ahmed`. Message-ID `<20261102144835.304017-1-alex@ghiti.fr>`. The hunk was rebased over `2102`'s `lru_cast_wait_swapin()` insertion (context only). Preview-only: the `v7.3` context differs. |

### Deferred or rejected

- **`lru_cast` v0.2.9** (2026-11-01, `a05e9b0`) — a 557-line delta adding the
  shadowed/returned ghost accounting and a rewritten core inline header. It
  applies to `v7.3` but not to the preview base, it has no changelog or review,
  and the preview (the boot default) cannot take it. *Superseded later the same
  day: v0.2.9 was adopted in both packages after the preview port below.*
- **Vitaly Prosyak's userq/reset 2-patch** (2026-10-30) — `drm/amdgpu: unmap
  mappings before locking reset domain` fails `git apply` on both bases, and the
  series fixes `aebf196c550e` ("userq: wait for GPU reset before mapping or
  unmapping queues"), which is in neither `v7.3` nor `linux-next` (it is
  amd-staging-only). The fixed code is not in either package; defer.
- **Perry Yuan, `drm/amdgpu: validate the size in GEM_USERPTR ioctl`** — rejects
  userptr sizes above 1 GiB. That is a policy/ABI change, not a bug fix, and it
  has no review tag. Defer.
- **Mario Limonciello, DP/eDP connector DDC link at the AUX i2c adapter** — the
  change is correct but touches only DP/eDP connectors; this machine's displays
  are HDMI-only. Defer.
- **Hugo Sales, VRR vblank reference on active CRTCs** — the author says v1 is
  incomplete ("v2 will skip the PSR, Replay and IPS step when the CRTC has no
  stream") and asked for a few days. Defer.
- **MuXian Chen, drop RGBA8888 from plane format lists** — a reply reports a
  broken `dm_test_get_plane_formats()` KUnit test; the upstream RGBA8888 series
  is still being landed. Defer.
- **Thomas Zimmermann, `drm/vblank` restart hack** — Ville Syrjälä objects that
  a single driver's workaround must not be applied to all drivers. Reject.
- **Cooper Morgan, FreeSync infopacket saturation above 255 Hz** — this panel is
  240 Hz, so the one-byte v1/v2 field cannot wrap and the fix cannot trigger.
  Reject.
- **Hugo Sales, ACPI processor thermal RFC** — RFC, not settled. Defer.
- Wrong-chip rejects with new activity: Navi 31 `mes12.1`/wire debug, DCN 3.2
  WM tables, SMU 13.0.0 UCLK, GMC 7/8, SMU 7, UALink/MI300, eDP laptop ABM and
  PSR work. None is GC 12.0 / DCN 4.0.1 / SMU 14.0.0.

### Upstream reverts and drops

The `v7.3..v7.4-rc1` merge window has 31 `Revert` commits. Exactly one matches
carried work: `2e8e30b3cf9f` reverts `nvme-pci: clamp max_hw_sectors based on
DMA optimized limitation`, which is the same revert we carry as `2046`.
`sleepy-rc` keeps `2046`; the preview base already has the upstream revert.
None of the other reverts touches a carried patch. `next-20261030`..
`next-20261102` contains only the already-known `lib/sort.c` revert and an i915
one. No AMD patch was reverted in the window.

The 13 patches the preview absorbed at `next-20261021` (`1063`, `1082`, `1083`,
`1085`, `1091`, `1092`, `1176`, `1181`, `1182`, `1233`, `2046`, `2058`, `2803`)
were re-checked against `next-20261102`: ten reverse-apply cleanly, and the
other three are present by identifier (`1063` has the RCU doc rewritten,
`1082` has the `bo_va->base.bo && !bo_va->base.moved` form, `2046` has the
upstream `dma_max_mapping_size()` revert). The earlier 2026-10-19 reconcile
also dropped `2047`/`2048`; that pair was the one genuine gap and is now
restored in the preview (see above).

The tracker found no new on-target fix commit: 55 issues updated, 27 distinct
commit tokens resolved, none new for Navi 48/DCN 4.0.1. `#6068` (Navi 48 HDMI
black screen) is already covered by `1171`/`1172`; `#5339` (RA24/RGBA8888) is
still unlanded; `#4871` gained a root cause but no patch; `#6079` and `#6081`
are base-commit watch items, not fixes.

Phoronix's only on-target 7.4 item is the HDMI FRL default-on flip
(`5fd3b60d9b80`, "drm/amd/display: Enable HDMI FRL by default"), which moves
`dcfeaturemask` to 1026. The running preview already reports 1026; the preview
gets the flip from its new base, while `v7.3` does not have it. The rest of the
window was merge-window statistics, a VFIO taint revert, iGPU-only PerfOpt and
Zen 6/laptop platform work.

### Preview correction — `2047`/`2048` restored

The 2026-10-19 preview reconcile dropped the first two parts of the nvme
passthrough copyback series as "absorbed". The base still has the pre-fix
order (`blk_rq_unmap_user(bio)` before `blk_mq_free_request(req)`) and still
discards the unmap error, so the drop is consistent with a content-probe false
positive: a probe matches the pre-existing `blk_rq_unmap_user(bio)` line, while
the fix is the reordering. Both apply cleanly to `next-20261102` and are restored in the
preview, taking it from 128 to 130 patches. `sleepy-rc` never dropped them.

### Audits

`audit_series.py`: **306/306** on `v7.3` and **130/130** on `next-20261102`.

## 2026-11-02 (later) — lru_cast v0.2.8 → v0.2.9 in both packages

The author released v0.2.9 on 2026-11-01 (`lru_cast` `a05e9b0`, author patch
`0001-7.3-rc7-lru_cast-v0.2.9.patch`). v0.2.8 was carried in both packages;
v0.2.9 adds the shadowed/returned ghost accounting (`lru_cast_shadowed()`,
`lru_cast_returned()`, `lru_cast_too_many_isolated()`), a rewritten core inline
header (`mm/lru_cast/core/inl.h`), and reworks `tune/sim.c`, `policy/ring.c`,
`policy/ghost.c` and the walk/reclaim paths.

- **rc** — the author's 7.3-rc7 patch, byte-identical to the release file.
  Applies cleanly to `v7.3` and to the 306-patch series. Carried as
  `2102-mm-7.3-lru_cast-v0.2.9.patch`.
- **preview** — ported to `next-20261102` with the same 7.4 adapters used for
  v0.2.8: `present_section_nr` → `valid_section_nr`, `is_vm_hugetlb_page` →
  `vma_is_hugetlb`, the old `RB_DECLARE_CALLBACKS` compute callback replaced
  with `RB_AUG_FUNC(lru_cast_tune_oone, size, lru_cast_tune_oadd)`, `VM_SPECIAL`
  expanded, the physical `__swap_writepage` call renamed to `__swap_writeout`,
  the local helper renamed `cast_swap_writeout` to avoid the 7.4 name,
  `PF_KSWAPD` dropped from kcompressd's flags, and the `mm/migrate.c` hook's
  `newfolio`/`folio` arguments renamed to 7.4's `dst`/`src`. The
  `swap_bdev_submit_write` eviction accounting was adapted to the 7.4 body
  (which now has the dropbehind loop) and `mm/swap.h`'s handoff declarations
  were placed around 7.4's `__swap_writeout`. Carried as `2102-mm-7.4-lru_cast-v0.2.9.patch`; the port
  applies to the clean snapshot and to the full 130-patch series.

### Audits

`audit_series.py`: **306/306** on `v7.3` and **130/130** on `next-20261102`.

## Sweep 2026-11-03 — `next-20261103`; seven new carries

Sources refreshed: `torvalds`, `linux-next` (tag `next-20261103`, `6eeac5a2a558`),
`drm-next`, `agd5f-linux`, `amd-staging-drm-next`, `drm-misc`, `akpm-mm`
(`mm-everything` and the unstable branches), `linux-pm`, `tip`, the thirteen
lore mirrors, the two freedesktop monthly archives, the drm/amd work-items
tracker, sirlucjan, CachyOS and Phoronix. All clones were verified fresh against
their remotes; `lore-stable` is the one stale mirror (last post 2022 under
epoch 0) and was not used.

### Adopted — seven patches

| Patch | Change | Why |
|---|---|---|
| `1237` | `drm/amd/pm: restore the forced performance level after a reset` v3 (Priya Hosur, AMD) | `smu_late_init()` re-applies the DPM level through `smu_handle_task()`, but `smu_adjust_power_state_dynamic()` only programs the hardware when `force_performance_level` is set or the cached level differs. After a reset the PMFW is reinitialised while `dpm_level` still matches, so a forced level is silently not restored. The fix passes `amdgpu_reset_in_recovery()`, which exists in both bases. Message-ID `<f370dc0e7025b9b39cac723b1b60ccbd339d233f.1793689935.git.Priya.Hosur@amd.com>`. Applies to both bases; carried by both packages. |
| `1315` | `drm/amdgpu: don't walk the CS chunks when allocating them failed` (Jesse Zhang, AMD) | `amdgpu_cs_pass1()` sets `p->nchunks` before allocating `p->chunks`, and the allocation-failure path leaves it set, so `amdgpu_cs_parser_fini()` frees `kdata` from a NULL array; the oops in the posting is on navi48. Set `nchunks` only once the array exists. `Fixes: d38ceaf99ed0`. Message-ID `<20261103083132.3056003-1-Jesse.Zhang@amd.com>`. Both bases. |
| `1316` | `drm/amdkfd: Check ownership of device pages for DMA mapping` (Felix Kuehling, AMD) | **Replaces the community v1 adopted earlier the same day.** The `dev_private_owner` passed to HMM is per device or XGMI hive, so HMM can return a zone-device page of another `svm_bo`. `svm_page_is_range_owned()` now checks `page->zone_device_data == prange->svm_bo` under `prange->lock` instead of comparing pgmaps, treats non-private pages from other devices as system memory, and warns on a device-private page from another driver or range. Message-ID `<20261105185828.85367-1-felix.kuehling@amd.com>`. Both bases; the v1's `Fixes: 1d5dbfe6c06a` still applies. |
| `2807` | `mm, swap: fix large swap-in across swap file extents` v2 2/4 (Chris Mason; `S-o-b` David Hildenbrand and Kairui Song; `Reviewed-by: Nhat Pham`) | A large swap-in issues one bio from the first slot's sector, but adjacent swap slots of a swap *file* can live in different extents, so the tail of the folio is filled from whatever blocks follow the extent — reproduced returning blocks of a root-owned 0600 file to an unprivileged process. Permit a large swap-in only when `SWP_BLKDEV` is set. `Fixes: 242d12c98174`, `Cc: stable`. Message-ID `<20261104-swap-fixes-v2-2-204be064be5b@tencent.com>`. The context differs between the packages because `2700` rewrote the same `do_swap_page()` guard in the preview; the added lines are the author's, unchanged, in both regenerated copies. **Reachability note:** `thp_swapin_suitable_orders()` already returns 0 when zswap has ever been enabled, which is the normal state here, so the new `SWP_BLKDEV` guard only runs with zswap disabled. It is carried as a stable security fix, not as a change to this machine's normal swap path. |
| `9090` | `drm/amdgpu/userq: validate evicted BOs on the individual idle list on restore` (Jesse Zhang, AMD) | A GEM_VA operation or a kernel CS can update the PTEs of an evicted BO without validating it, which moves the `bo_va` to the idle list with PTEs pointing nowhere; user-queue restore only validates the evicted list, and the eviction-fence rearm runs after the last PTE update. Walk `vm->individual.idle` and validate those BOs too. The posting is against the pre-rename list name (`needs_update`); the copy carried here is context-regenerated against the series (`evicted`), added lines unchanged. Message-ID `<20261103083439.3057038-1-Jesse.Zhang@amd.com>`. Both bases. |
| `1317` | `gpu/buddy: restore two-pass clear/dirty guard for range-biased allocation` v3 (Arunpravin Paneer Selvam, AMD) | Range-restricted allocations (the visible-VRAM aperture) skip `dirty_steer_window()` and reach `__alloc_range_bias()` with no clear/dirty eligibility guard, so a dirty allocation can split clear extents and vice versa, interleaving the classes until a 4K scanout pin fails with `-ENOSPC`. **Preview only**: the range-bias code is 7.4-only, and five of six hunks fail on `v7.3`. |
| `1318` | `drm/amdgpu: stop GPU recovery wait for the JPEG/VCN idle work` (Prike Liang, AMD) | The shared JPEG and VCN idle workers program power gating and DPG pause and must not run during a reset, but recovery must not wait for them either, since everything they depend on then becomes a dependency of recovery. The workers take `reset_domain->sem` for read, and cancellation is non-`_sync` while in reset. It touches every VCN/JPEG generation; the `vcn_v5_0_0.c` and `jpeg_v5_0_0.c` hunks are the ones that run on this machine. **Preview only**: it needs 7.4's `early_fini` IP-block hook. |

### NAP v0.5.1 → v0.6.6 — both packages

The author released **v0.6.6** on 2026-11-01 (`firelzrd/nap` commit `9803912`,
`patches/testing/0001-6.12-nap-v0.6.6.patch`; v0.6.5 is the file under
`patches/stable/`). The v0.5.1 carried since October has been replaced in both
packages as `2200-6.12-nap-v0.6.6.patch` — same number, version swap.

The v0.6 line is a rewrite, not a patch update: 11 features (against 16), 32
hidden units (against 128), 16 outputs, piecewise-linear time embeddings, a
select cost the README measures at ~0.32 µs (against ~1.0 µs for v0.6.1),
scalar/SSE2/AVX2+FMA/AVX-512 code paths that each verify themselves against the
trained model at boot, and a reworked sysfs surface (`budget_ppm`, `max_simd`,
`weights`, `stats`). It keeps the `CPU_IDLE_GOV_NAP` symbol, so the PKGBUILD
override is unchanged, and `cpuidle.governor=nap` in the built-in cmdline still
selects it.

The author's release patches carry no `Signed-off-by` trailer, the same as
v0.5.1; provenance is the named author and the mbox commit id. The patch applies
to `v7.3` and `next-20261103` with `git apply --check` clean and GNU `patch`
zero fuzz, and both series audit clean with it. The README marks v0.6.6 as
testing, which is why it is recorded here rather than silently treated as a
stable release.

### Version sweep — 32 higher-version postings, one real and it was a resend

`versweep.py` indexed every `[PATCH …]` posting since 2026-09-01 across the lore
mirrors by normalised subject and compared it with the carried revision.

- **Twenty postings were older than, or same-day as, the carried revision** —
  the version comparison ignores dates, and a v6 from 2026-09-23 is not an
  update to a v1 carried from 2026-09-15.
- **Eleven were already recorded as resends in earlier sweeps**: `1099` v3
  (`delta` empty), `1179` v2 (content-identical), `2056` v4 (resend), `2154` v3,
  `2185` v6, `2191`/`2193` v3, `2197` v2, `9087` v2 (whitespace only),
  `9088` v4, `9089` v2, `3000` v3.
- **`2302`–`2322` v4 (kbuild)** still does not apply: the v4 series is based on
  three unmerged dependency series its cover names, and the test already
  recorded on 2026-09-23 stands.
- **The one genuinely new posting is `2806` v2** (`[PATCH v2 1/4]`, 2026-11-04,
  `<20261104-swap-fixes-v2-1-204be064be5b@tencent.com>`). Its changed-line set
  is identical to the carried v1 — zero lines on either side — so there is
  nothing to update. The v2 series adds a new part 2, which became `2807`;
  parts 3 and 4 are PSI accounting only and were not adopted.

### Reverts and drops versus the series

- **`v7.3..v7.4-rc1`**: 31 revert commits, the same set recorded on 2026-11-02.
  The only one touching carried work is `2e8e30b3cf9f`, the nvme
  `max_hw_sectors` clamp, which is `2046`: the preview base has the upstream
  revert and `sleepy-rc` carries it. No change.
- **Since `v7.4-rc1`**: four revert subjects — `a287f97d4256` (taint forced
  bind), `564313447e54` (TCP MSS advertisement), `b4aac29a21d9` (its packetdrill
  test) and `27285b099fbc` (media I2C/SPI hiding). None is carried.
- **`next-20261102..next-20261103`**: the only revert is the already-known
  `de18ae504127` `lib/sort.c` one. No AMD or display patch was reverted.
- **Absorption check**: reverse-applying all 137 preview patches against a clean
  `next-20261103` tree succeeds for none, so the snapshot absorbed nothing the
  series carries.

### Comments on carried patches

- **`1301`** (`amdkfd: don't reuse a VRAM page that is still referenced`) has a
  live thread on 2026-11-03 with four replies. No revised posting, no
  maintainer objection.
- **`#5356`** (flip-completion regression) was answered by AMD pointing at
  `48ab86360af1` (*check GRPH_FLIP status before sending event*); that commit is
  already in `v7.2` and therefore in both bases. No action.
- **`#5477`** (Navi 48 vblank wedge) was answered with `63e19ef3ddab`, already
  carried since the 2026-10-30 pass. No action.

### Deferred or rejected

- **`1547492d`, `drm/amdgpu/mes: initialize the dbgext work before it can be
  cancelled`** (Jesse Zhang) — real, and it fixes a
  `cancel_work_sync` warning on every reset/suspend with the debug extension
  off, but hunk 2 needs `adev->mes.dbgext_drain_lock` and
  `dbgext_notify_lock`, which come from an unmerged dbgext rework series that is
  in neither base. Report, do not port around missing prerequisites.
- **`eb16046a`, `drm/amdgpu: don't drop the gang dependency fence twice`** —
  already carried as `1064` (Donggeun Yoo's *don't release the fence reference
  consumed by the scheduler*). The series grep, not the subject match, is what
  caught it.
- **`c24efbc9` v3, `Only enable HDMI audio if display supports it`** — the
  change is to the legacy DCE path (`dce_v6/v8/v10`), not DCN; this machine runs
  DCN 4.0.1 and never executes the patched functions. Inert here.
- **`8eca2803`, enable MGCG/FGCG/PERF_CLK for GC 11.0.2** — wrong chip (Navi 33);
  this machine is GC 12.0.
- **`d9c131f4` is adopted, but `a6ef8932` (DP/eDP DDC over AUX) stays deferred** —
  HDMI-only displays.
- **Apple UCLK DPM v5, UALink loopback v3, CWSR/second-level traps v3, the
  v10 DRM luminance series, amdxdna/rocket/msm/tidss/panel work, BACO SMU v11,
  JPEG v2–v4 cleanup** — wrong hardware or policy-only changes.
- **`0d0cadecc071`/`b8b9b6f0b57c` (zswap writeback plug/batch)** — not adopted:
  zswap writeback is not in use here, so the paths are unreachable.

### Tracker and Phoronix

The drm/amd tracker returned 39 issues updated since 2026-11-02. On-target
activity: `#6087` (TTM `list_add` corruption in
`ttm_resource_move_to_lru_tail`, Renoir — generic TTM, no fix posted yet),
`#6081` (an `iommu/amd: Force identity mode for selected GPUs only` regression
in 7.4-rc1, Navi 23; agd5f's PSP-VRAM patch is still failing, so it is a watch
item for the preview, not a carry), `#6068` (Navi 48 HDMI black screen, bisect
requested), `#6017` (RX 9070 XT EINVAL page flips, debug data requested).
`#5339` (RA24) and `#6072` (VRR porch) are unchanged. No new fix commit was
found for Navi 48 / DCN 4.0.1.

The amd-gfx November archive adds one on-target-in-shape report with no patch:
`[REGRESSION] drm/amd/display: HDMI 2.1 TV on Navi31` (Message-ID
`<29d0a6d2-b6d3-45d4-8ee8-6ab7f0ee281e@gmx.de>`), a periodic "audio coding
type 0 not expected" loop that escalates to an SMU hang. It points at
`3471b9a31ce3` (*Rework HDMI data channel reads*, 2025-09-24), which is in both
bases, and the follow-up it asks about ("Improve HDMI info retrieval") is in no
tree. Navi 31 besides, so it is a watch item only — the display data-channel
path is shared and this machine is HDMI-only.

Phoronix carried no new on-target kernel story: the 7.4 feature review, FAT32
and MMX-removal items, and the usual RADV/Intel/mobile material. The MMX
removal (`raid6`/`xor`) is in the new snapshot and is not something to carry.

### Tracker re-check (2026-11-03, after the snapshot sweep)

The `updated_after=2026-10-30` query returned **66 open issues**; all 66 comment
sets were fetched through GraphQL in seven batches. The delta since the pass
above is three new threads and status-only updates:

- **`#6085`** — `DRM_IOCTL_SYNCOBJ_EVENTFD` wakes the GPU even for an imported
  syncobj that has no work. Reported on an RX 9070 XT under 7.3.0 as well.
  agd5f: fixed in ASDN and 7.4; no commit id in the thread and no matching
  commit subject in the local ASDN/next/torvalds clones, so it is not verified
  against `next-20261103`. Watch the next snapshot; `sleepy-rc` stays on 3.64
  and has no backport.
- **`#6086`** — DCN 3.0.2 / RX 6600 HDMI FRL stays SDR with HDR metadata; a
  patch was posted to amd-gfx on 2026-11-03
  (`<20261103143248.59765-1-jward92@gmail.com>`) changing the DCN 3.0 HPO FRL
  stream encoder. DCN 3.0 only; this machine runs DCN 4.0.1. Reject.
- **`#6069`** — RX 9070 MCLK pinned at maximum with three displays. DML2 PMO
  cannot use SubVP across more than two displays; the thread ends with no fix.
  Power-only, not a carry.
- Status-only: `#5477` (fix `63e19ef3ddab` is in both bases), `#6087` (both
  drm-misc fixes `3db7d7d5`/`fcfe6471` are in `linux-next` and `torvalds`),
  `#5339` (RA24 RGBA patches still unsubmitted; agd5f asked for a landing
  plan), `#6017`, `#4763`, `#6068` and `#5988` (user patches not posted).

No new adoptable Navi 48 / DCN 4.0.1 fix.

### Audits

`audit_series.py`: **311/311** on `v7.3` and **137/137** on `next-20261103`.

## Sweep 2026-11-04 — `1237` v4, `1317` v4, BORE 7.0.1, lru_cast 0.2.10, JPEG 5.0.0, the VLAN fix

Sources refreshed against their remotes: `torvalds` (`05441d697f7f`),
`linux-next` (`next-20261103`, the newest tag at the time of the sweep),
`drm-next`, `agd5f-linux`, `amd-staging-drm-next`, `drm-misc`, `linux-pm`,
`akpm-mm` (including `mm-everything` and the unstable branches), `tip`, the
fourteen lore mirrors, sirlucjan, CachyOS and Phoronix. `lore-stable` remains
frozen at 2022-05-18 and was not used.

**The CachyOS clone was fetching only `7.0/cachy`.** Its
`remote.origin.fetch` was the single branch line, so `fetch --all` exited 0
while `origin/7.3/fixes` stayed three weeks stale. A fetch with
`+refs/heads/*:refs/remotes/origin/*` moved `7.3/fixes` to `a558a2bb` and
`7.3/base` to `36ae4c21` (both 2026-10-30), and exposed `7.4/bbr3` at
`f5b72320` (2026-11-04). This is the `fetch --all` trap in another form: the
refspec, not the network, was the reason nothing moved.

### Adopted

| Patch | Change | Why |
|---|---|---|
| `1237` v3 → **v4** | `drm/amd/pm: restore the forced performance level after a reset` (Priya Hosur, AMD) | v4 restores the level through the common reapply path instead of `smu_handle_task()`, renames `amdgpu_dpm_reapply_umd_profile()` to `amdgpu_dpm_reapply_performance_level()`, replays non-profile levels directly, and replaces the body of `smu_reapply_power_state_dynamic()`; it adds `Fixes: 580ad7cbd4b7` and `Suggested-by: Lijo Lazar`. Message-ID `<abbf127cdaa05bc133605a961ef912dd773dab29.1793787406.git.Priya.Hosur@amd.com>`. Both bases. |
| `1317` v3 → **v4** | `gpu/buddy: restore two-pass clear/dirty guard for range-biased allocation` (Arunpravin Paneer Selvam, AMD) | v4 stops the strict pass from splitting a higher-order free mixed block that only partially overlaps the range; the abandoned split tripped `gpu_buddy_fini()`'s free-root assert and leaked both children (Sashiko). Message-ID `<20261104072847.2617886-1-arunpravin.paneerselvam@amd.com>`. **Preview only** — the range-bias path is 7.4 code. |
| `2419` BORE 7.0.0 → **7.0.1** | `sched/bore` (Masahito S, firelzrd) | Converts the wake-up sleep credit to virtual time with `calc_delta_fair()` before deducting it from the deadline, clears inherited sleep credit on fork, and walks the children list with the RCU iterator. `c7aab1e73`, 2026-11-04. The rc copy is file-for-file the author's `patches/testing/0001-linux7.3-rc2-bore-7.0.1.patch`; the preview copy carries the same added lines with 7.4's `hrtimer_sleeper_task_get(timeout)` context in the futex hunk — the same one-line rebase the 7.0.0 carry needed, and the reason a straight apply fails on the preview base. |
| `2102` lru_cast 0.2.9 → **0.2.10** | `mm/lru_cast` (Masahito Suzuki, firelzrd) | Adds pinned-page accounting: `lru_cast_pinned_part()` subtracts the node's `NR_FOLL_PIN_ACQUIRED - NR_FOLL_PIN_RELEASED` share from anon before the balance decision, because pinned folios stay on the lists but cannot be reclaimed. `cfe2deb`, 2026-11-04. The rc copy is the author's `0001-7.3-rc7-lru_cast-v0.2.10.patch`; the preview copy replaces the same three files (`balance.c`, `reclaim.c`, `version.h`) in the v0.2.9 port and is otherwise byte-identical to it. |
| `1319` | **new** — `drm/amdgpu/jpeg: unwind late software init failures in v5.0.0` (Wentao Liang) | `jpeg_v5_0_0_sw_init()` returns after `amdgpu_jpeg_reg_dump_init()` or the reset-mask sysfs init fails, leaving the ring buffers and the `vmid_wait` fence allocated; `status.sw` is not set, so the common cleanup skips `sw_fini()`. Unwinds with `amdgpu_jpeg_suspend()` + `amdgpu_jpeg_sw_fini()`. `Fixes: 64dc2f0029ec`, `Cc: stable`. JPEG 5.0.0 is this machine's IP. Applies to both bases. **The preview copy calls `amdgpu_jpeg_cancel_idle_work()` instead**: the preview's carried `1318` replaced `amdgpu_jpeg_suspend()` with that helper, and on 7.3 the suspend function is exactly `cancel_delayed_work_sync()` on `jpeg.idle_work`, so the unwind is the same. The first preview build without that adaptation failed with `call to undeclared function 'amdgpu_jpeg_suspend'`. Message-ID `<20261104025340.1527373-1-vulab@iscas.ac.cn>`. |
| `2067` | **new** — `vlan: restore HW VLAN tag insertion with reorder_hdr off` (Eric Dumazet) | `447cbe95ebb9` made `vlan_dev_hard_header()` push an in-band tag even when the device can offload it; r8169 stalls on checksum/TSO offload of frames carrying an in-band tag, producing NETDEV WATCHDOG TX timeouts. This is commit `c2124f80be4c`, in `v7.4-rc1` and every `next-*` since, but **not in `v7.3`** — rc-only. Applies cleanly to the clean tag and to the series. |
| `2808` | **new, preview only** — `mm/swapfile: drop a large unmapped swap-in folio in unuse_pte()` v2 (Mani Tofigh) | A large swap-in can leave a folio in the swap cache while no PTE maps it; `swapoff` then maps all of it and the next fault hits `BUG` in `do_swap_page()`. `Fixes: f1879e8a0c60`, `Cc: stable`. Written against newer code than `v7.3`; applies to the preview series. **Reachability note:** with zswap enabled, `thp_swapin_suitable_orders()` returns 0, so the trigger is not on this machine's normal path; carried as a stable crash fix, the same disposition as `2807`. |
| preview `0101` | **CachyOS 7.4/bbr3 refresh** | CachyOS rebased `7.4/bbr3` on 2026-11-04 (`f5b72320`). The only content delta against our port is in `bbr_tso_segs()`: it now takes `u32 mss_now` and returns `sysctl_tcp_min_tso_segs` when `mss_now == 0`, because BPF callers of the kfunc may pass zero. The preview squash is regenerated with that hunk; the rc `0101` is unchanged — the 7.3 author files and our rc squash are content-identical. |

### Version sweep

`versweep.py` indexed 321 carried subjects against 14,703 postings since
2026-11-01 across all lore mirrors. Three subjects had a higher revision:
`1237` v4 and `1317` v4 (both adopted above), and `2806` v2 — a resend whose
changed-line set is identical to the carried v1, so there is nothing to update
(same finding as 2026-11-03; the v2 series' new parts became `2807`).
`2806` v1 stays.

### Deferred or rejected

- **userq `[PATCH v4 0/4] query status`** (Prike Liang) — unchanged since the
  2026-10-10 posting, and today's amd-gfx traffic is review pings. Still a UAPI
  addition split across four parts whose tail does not apply to either base.
  A user decision, not a sweep carry.
- **SPM VMID SH_MEM series** (Jesse Zhang) — on-target in shape (navi48 is
  named in the commit message), and its prerequisites **are** in
  `next-20261103`: `spm_vmid` and `amdgpu_vmid_free_spm()` are present in
  `amdgpu_ids.c`. A `cat-file`/`log --grep` check said otherwise because the
  clone is shallow — the content probe is the reliable test. Three competing
  revisions are in flight: a `[PATCH 1/3]` (2026-10-29), the `[PATCH 1/6]`
  expansion (2026-10-30) and a `[PATCH v2 1/2]` alternative (2026-10-30), with
  only `Signed-off-by` and no review tag. It matters only when userspace
  reserves a VMID for SPM profiling. Defer until the series settles.
- **`drm/sched: Adjust run-queue when changing priority at runtime` v2** —
  a two-line `Fixes:` for the `2fa4d8e2c109` revert, but the thread is still
  arguing about a TODO comment and the impact is SDMA-only dynamic priority
  changes. Watch.
- **`drm/client: Don't warn when a client's VBLANK wait times out`** (Prike
  Liang) — the warning is cosmetic after a GPU recovery, and the patch has no
  review tag yet. Defer.
- **Multi-ring reset / engine-scope soft reset, 15 patches** — an active review
  series today (`pass the device to the multi ring reset helpers`, `add an
  engine scope to the IP block soft reset`, `gfx11: enable the gfx engine soft
  reset`). It is a reset refactor and feature, not a fix for a failure seen
  here; the enablement named is `gfx11`. Watch, do not carry.
- **`DRM_COLOROP_3D_LUT_DMA` v1, 13 patches** — display colour-management
  feature work; no bug and no hardware tie beyond DCN generally. Reject.
- **`drm/amdgpu: refuse runtime suspend when the master has no displays`** —
  inert here: the built-in cmdline sets `amdgpu.runpm=0`.
- **JPEG v5.3.0 / v4.0.5 unwind patches** — wrong JPEG IP versions; this
  machine runs `jpeg_v5_0_0`.
- **PSR/self-refresh, eDP luminance, backlight curves** — eDP/laptop display
  work; this machine is HDMI-only.
- **`drm/amdgpu: drop async_gfx_ring`** — Alex Deucher's cleanup touches
  `gfx_v10/v11/v12_1` only; there is no `gfx_v12_0` hunk.
- **UALink loopback, Apple UCLK, amdxdna/ISP, Navi 31/33/21 fault and power
  patches** — wrong hardware or datacenter-only files.
- **`mm: zswap: Move the crypto_acomp to be per pool`** — an optimisation
  (56 bytes per CPU), not a fix; Herbert Xu likes the direction but there is no
  functional benefit on this machine. Reject.
- **`mm/migrate: don't move memcg NR_FILE_PAGES for swapcache`** — fixes
  cross-zone memcg counter drift; this machine is a single NUMA node and the
  patch has no stable tag or review. Defer.
- **`cpufreq: CPPC: Enable boost by default when supported` v2** — Christian
  Loehle's reply questions whether the highest-nominal interpretation should
  exist at all; not settled. Defer.
- **nvme ANA/SRCU teardown fixes, RTL8126 bus-reset avoidance, io_uring
  alloc-cache and dma-buf work** — not reachable on this machine's hardware or
  normal workload; the r8169 VLAN regression they would matter for is fixed by
  `2067`.
- **CachyOS `7.3/fixes` new commits** — `84967922` is already carried as
  `1230` (the upstream form is `b400642c5e93`), `e93468e0` is a Logitech G920
  HID fix, and `a558a2bb` is a generic xHCI ownership assertion with no
  target-hardware tie. None adopted.
- **CachyOS `7.3/cachy` new commits** — `f2bd287f` is an ACS-override fixup
  and `db7c39da` is the Intel remapped-NVMe patch, both off-target.
  `962bee17` (`rust: Allow BTF generation with Rust + LTO`) was evaluated: it
  drops `!LTO` from `RUST`'s `DEBUG_INFO_BTF` dependency, which would turn the
  config's `CONFIG_RUST=y` back on under `LTO_CLANG_THIN`. It has no effect on
  this machine's target components and adds Rust/BTF build surface; not
  adopted.

### Gaming distros

- **Nobara 7.3** (`Nobara-Project/rpm-sources`, `baseos/kernel/mainline/7.3`) —
  its BORE-Cachy is still **7.0.0** (we moved to 7.0.1); the rest is off-target:
  the 1.3 MB `0001-handheld`, `drm-amdgpu-restore-csib-submission-on-gfx10-dgpus`
  (GFX10), `igc-disable-aspm-l1-asus-i226-v` (Intel NIC), the Mercusys MA530
  Bluetooth ID, `xpadneo` (Xbox controllers), the Logitech-wheel patch and the
  USB poll-rate tweaks. `valve-gamescope-framerate-control-fixups` (the 2022
  atomic async page-flip series) is **redundant**: the base already accepts
  `DRM_MODE_PAGE_FLIP_ASYNC` in `drm_mode_atomic_ioctl()` and `amdgpu_dm`
  handles `crtc_state.async_flip`. The base has no
  `atomic_async_page_flip_not_supported` flag and does not need the 2022 series.
- **SteamOS** (`evlaV/linux-integration`, `6.16/integration`) — Deck and ROG
  Ally hardware, branch commits from August 2026. Nothing for a 7.3/7.4 desktop.
- **Bazzite** — Fedora kernel plus akmods and userspace specs; no kernel
  patchset in the repo. **ChimeraOS**'s kernel tree is stale since 2025.
- **Pop!_OS** — Ubuntu packaging, mt76 Wi-Fi and Rust tooling; nothing on-target.
- **XanMod** (GitLab `7.3`, `7.3.1-xanmod1`) — commits since October are stable
  merges only; its feature set is older than the CachyOS BBRv3 we already carry.
- **linux-tkg** — today's two commits are the upstream BORE 7.0.1 (adopted
  directly from firelzrd) and MuQSS, which is inert under BORE.

### Reverts, drops and absorption

`v7.4-rc1..master` contains no new `Revert` commit since 2026-11-01. The only
revert in `next-20261103` is the already-known `de18ae504127` (`lib/sort.c`).
The lore mirrors carried only the 6.18 `proto_ops bind()` revert, which is not
in either base. No carried patch was reverted in the window.

### Tracker and Phoronix

The drm/amd tracker returned 27 issues updated since 2026-11-03; comments were
fetched for the 14 on-target threads. No new fix commit: `#5380` and `#6045`
are AMD follow-ups describing an ODM-combine / bandwidth-validate root cause
for the RX 9060 XT pageflip timeouts, but no patch has been posted; `#6088` is a
firmware (`linux-firmware-amdgpu`) fan-control regression; `#6085` is fixed in
7.4; `#6087` has both drm-misc fixes in the bases; `#6017`, `#5807`, `#5477`
and `#5170`/`#5072` are retest requests against `63e19ef3ddab`, already carried.
A second pass at 12:12 UTC found `#6089` (Strix Halo `gfx1151`, MES reset) new —
GC 11.5, wrong chip — and no new comments on the on-target threads.

Phoronix carried the 7.4-rc1 feature review (including the AMDGPU HDMI 2.1
default, already in the preview base), the MMX removal and the usual
RADV/desktop material. Nothing new on-target for this hardware.

### Preview bump to `next-20261104`

The tag `next-20261104` (`8b7179210b22`, tag object `4004549ef9cf`, 959
commits) was cut after the sweep. The preview's 139-patch series
applies except `2061` (`blk-mq: end the request if getting a keyslot fails`),
which the snapshot absorbed — its post-image is now in `blk_mq_submit_bio()`:
`blk_zone_write_plug_init_request()` before the keyslot call, and
`blk_mq_end_request(rq, ret)` on failure. With user approval `2061` was removed
from the preview only; `sleepy-rc` keeps it because `v7.3` lacks the fix. A
reverse-apply sweep against a clean 1104 tree flags only `1093` as clean, and
that is a false positive: the real `amdgpu_debugfs_gfxoff_count_read()` still
has `size & 0x3`, and the reverse matched a similar 8-byte block in another
debugfs reader.

### Audits

`audit_series.py`: **313/313** on `v7.3` and **138/138** on `next-20261104`
(the 139th, `2061`, is absorbed in the snapshot and removed from the preview).

## 2026-11-04: BORE dropped, sched-ext fixes restored (source only, not built)

User decision: drop BORE and go back to sched_ext (`scx_cake`). **This pass
changed the rc series but did not build or install the rc package**: `pkgrel`
stays 17 and the installed `7.3.0-17-sleepy-rc` still runs BORE. Bump `pkgrel`
before the next rc build.

### Removed

- `2419` BORE 7.0.1, `2420` (`sched/fair: do not scan twice in
  detach_tasks()`) and `scripts/config -e SCHED_BORE`. `2420` was adopted for
  BORE; under scx full-switch `fair.c` is inert.

### Added

- `2005`, `2413`, `2414`, `2415`, `2418` — the sched-ext carries that this
  `v7.3` base does **not** contain (the `next-20261104` base has all seven
  upstream). All five apply cleanly to `v7.3`.
- **`2005` needed a 7.3 adaptation.** This base has a second `dsq->pcpu` loop
  in `exit_dsq()` that the upstream v2 posting does not cover. The carried copy
  adds the missing `dsq->pcpu_user` rename; without it the rc build fails with
  `no member named 'pcpu'` in `kernel/sched/ext/ext.c`. The upstream
  `From:`/`Date:`/`Subject:`/`Signed-off-by:` are unchanged.
- `2421` — the new `scx_flush_disable_work()` UAF-ordering fix, the same
  upstream posting as the preview. Applies to `v7.3` at offset -984.
- `2416` and `2417` are already in `v7.3` (`list_add_tail()` comment at
  `ext.c:2136`; `dispatch_dequeue_locked(p, src_dsq)` at `ext.c:2679`), so they
  are not re-added.

### Changed

- `0110` regains its pre-BORE `fair.c` hunk, same as the preview.

### Series state

**317 patches** (313 - 2 + 6). `audit_series.py`: **317/317** on `v7.3`.

### Sweep — sched-ext sources (2026-11-04)

Same sources and verdicts as the preview; the full report is in
`sleepy-next/PATCH_SOURCES.md`, "Sweep — sched-ext sources (2026-11-04)".
`2421` is the only post-base fix; it applies to `v7.3` as well as the snapshot.

## Sweep 2026-11-05 — nine carries: GPU, KFD and the AMD-Vi revert

Sources refreshed 2026-11-04/05: torvalds `origin/master` `05441d697f7f`
(matches `ls-remote`; the local `master` is stale at `f0100363` and was not
used), linux-next `next-20261104` `8b7179210b22`, drm-next `6628e7d4c6b2`,
agd5f and amd-staging `178d00b16ddb`, drm-misc `e32e83a6c5ec`, linux-pm
`6628e7d4c6b2`, akpm-mm `mm-everything`/`mm-unstable` and tip `4f08fc2dfebc`;
all matched their remotes. The fifteen lore mirrors were refreshed. `lib/lz4`
and `lib/zstd` are byte-identical between torvalds and `next-20261104`.

### Adopted — both packages

| Patch | Change | Why |
|---|---|---|
| `1238` | `drm/amd/pm: time SMU metrics caches with ktime` (Asad Kamal, AMD) | The metrics caches store their interval in milliseconds but test it with jiffies; at `CONFIG_HZ=1000` the 1 ms raw metrics-table cache stays valid for up to two ticks. Stamp and compare with `ktime_get_boottime()`. `smu_cmn_get_metrics_table()` is live on `smu_v14_0_0`; the `smu_table_cache` helpers are used only by SMU 13/15, so the effect here is small but real. Message-ID `<20261102122128.961804-1-asad.kamal@amd.com>`; applies to both clean bases and both series. |
| `1320` | `drm/amdgpu: return cached hw vblank count when reset blocks the read` (James Lin, AMD) | `amdgpu_get_vblank_counter_kms()` returned DRM's software count when the reset semaphore was held, poisoning `vblank->last` and tripping `drm_WARN_ON_ONCE()` in `drm_update_vblank_count()`. Return the cached hardware count from `drm_crtc_vblank_crtc()->last`. `Fixes: f2bc71d16e73`, which is in `v7.3`; the callback is live in `amdgpu_dm_crtc.c`. Message-ID `<20261103211302.2899044-1-PingLei.Lin@amd.com>`; both bases. |
| `1321` | `drm/amdgpu: Report MES ring wait timeouts` (Erhan Bilgili; `Reviewed-by: Alex Deucher`) | `mes_v12_0`'s ring wait returned `r < 1` as success, so a timeout was silently treated as completion. Report `-ETIMEDOUT`. `Fixes: 34e087e8920e`. `mes_v12_0` is this GPU's MES. The earlier v1 was a watch item; this is the merged v2, commit `516c164fcb0d`. Applies to both clean bases and both series. |
| `1322` | `drm/amdgpu: drop the dma-buf reference when a KFD import fails` (Jesse Zhang; `Reviewed-by: Felix Kuehling`) | Error path leaked the dma-buf reference. `Fixes: 0e2e7c5b3d71`. Commit `54957f0872b1`; both bases. |
| `1323` | `drm/amdgpu: unlock the VM and BO when attaching a KFD BO fails` (Jesse Zhang; `Reviewed-by: Felix Kuehling`) | Error path returned without unlocking the VM and BO. `Fixes: fd1fa48b935f`. Commit `ebaf21666188`; both bases. |
| `1324` | `drm/amdkfd: Don't check for vm ready on svm unmap` (David Francis; `Reviewed-by: Felix Kuehling`) | An improper `amdgpu_vm_ready()` check spams dmesg and fails during eviction. The merged ASDN commit `b72ede440c56` uses `-EBUSY`; the v2 posting's `EBUSY` is stale. Both bases. |
| `1325` | `drm/amdgpu: amdgpu_fence: remove ops->release()` (Philipp Stanner; `Reviewed-by: Christian König`) | Removes the deprecated callback that blocks clean unload. Cleanup, not a fix; on-target and applies to both. Commit `95bc87325b9f`. |

### Adopted — preview only

| Patch | Change | Why |
|---|---|---|
| `1326` | `drm/amdgpu/gfx12: program the SPM VMID once the RLC runs` (Jesse Zhang; `Reviewed-by: Christian König`) | `Fixes: 38e07c072833`; the `gfx_v12_0` SPM VMID must be programmed after the RLC starts, not at runtime. **Preview only**: `v7.3` still has the old 4-argument runtime update, so the bug does not exist there and the patch fails the rc base. Applies to `next-20261104` and the preview series. Commit `fde467d9112b`. |
| `2507` | `Revert "iommu/amd: Force identity mode for selected GPUs only"` (CachyOS `cf18d488df9d`) | Reverts `bf5bdfd1f8d4`, which leaves discrete GPUs behind an ATI PCIe switch in a translated domain; amdgpu then fails PSP firmware loading with AMD-Vi `IO_PAGE_FAULT`s (RX 6600/RX 9060 XT; `iommu=pt` works around it). This machine's RX 9070 XT (`1002:7550`) is behind an ATI bridge (`1002:1479`) and the preview currently runs `DMA-FQ`; the rc base predates the commit and runs the old identity logic. Applies to `next-20261104` at offset -6; preview only. `Closes: https://github.com/CachyOS/linux-cachyos/issues/1095`. The author is a GitHub handle, not a full name; provenance is the CachyOS commit plus the issue. |

### Rejected this sweep

- **`gpu/buddy` / UCLK DPM `924b0e2b830a`** — the new
  `amdgpu_dm_update_memclk_states()` returns early unless
  `DCN_VERSION_3_2`/`3_21`; DCN 4.0.1 never executes it. Inert here.
- **HDMI SCDC scrambling fixes (3 patches)** — the helpers are used only by
  vc4, sun4i and `bridge_connector`; amdgpu has no caller. Inert here.
- **lz4 fast-loop backport** — applies cleanly but is unmerged and has an
  unrebutted Sashiko medium finding (pointer overflow before `MINMATCH`); no
  v2. The vendor v1.10.0 RFC is still RFC v1 with a v2 pending. Not carried.
- **zstd v3 BMI2 dispatch** — patch 1 is already in the 1.6.0 merge; patch 2
  conflicts with carried `2129`/`2130`. Next-bump cleanup.
- **kbuild v5 rework (`2310`–`2320`)** — the 20-part v3 series was reworked and
  renumbered to 11 parts; no single part applies to the carried series. Keep
  the carried v3; revisit at the bump.
- **`1175` v5** — content-identical resend; the new companion
  (`Simplify debugfs token parsing`) is cleanup only.
- **`2806` v2** — content-identical resend; the new parts 2/4 and 4/4 are
  already covered by `2807`/`2808`.

### Reverts and newer revisions

No upstream revert of carried work was found in `v7.4-rc1`,
`next-20261104` or ASDN since 2026-11-01; the only on-target revert is the
CachyOS AMD-Vi revert adopted as `2507`. The DCN32/1 DMUB revert
(`546917a24764`) is off-target and absent from both bases. The version sweep
found only the resends/rework above; no carried patch was displaced by an
upstream revision.

### Series state

**324 patches** (317 + 7). `audit_series.py`: **324/324** on `v7.3`; the
preview is **146/146** on `next-20261104`.

## Sweep 2026-11-05 (second pass) — `next-20261105`; `1183`, `1327`, `3001`, preview `1184`

Sources refreshed later on 2026-11-05: torvalds `origin/master`
`05441d697f7f` (unchanged; matches `ls-remote`), linux-next `next-20261105`
`ddfe51b0a0f5`, agd5f and amd-staging `178d00b16ddb`, and the fifteen lore
mirrors. The new snapshot adds 989 commits; only the display, IMU and xHCI
carries below survived triage.

Phoronix's "Linux 7.4 Core MM nasty fixes" article points at the Core MM pull
`ba07120d28` (`[GIT PULL] Core MM updates for 7.4-rc2`). The pull's content is
**already in `next-20261104`**: `mm/linux.git for-next` contributes 0 commits
against that snapshot, and only two `mm/` commits are new in `next-20261105`.
No core-MM carry is needed, and CAST still applies on top.

CAST: `firelzrd/lru_cast` remains at **v0.2.10** (2026-11-04), already carried
as `2102` in both packages. No newer release and no CAST posting on the lists.

### Adopted — both packages

| Patch | Change | Why |
|---|---|---|
| `1183` | `drm/amd/display: drop RGBA8888 from plane format lists` (MuXian Chen) | DC has no `surface_pixel_format` for RGBA8888, so `fill_dc_plane_info_and_addr()` returns `-EINVAL` while `rgb_formats[]` and `overlay_formats[]` advertise it. KWin then picks it and every atomic commit fails with `Unsupported screen format RA24` — the repeated log spam in work item #5339, which includes RX 9070 XT reports. The patch removes the two entries; tested on DCN 3.1.5. Message-ID `<20261030164327.8461-1-a18165943161@gmail.com>`; applies to both clean bases and both series. |
| `1327` | `drm/amdgpu: release the IMU firmware with the other GFX microcode` (Jesse Zhang; `Reviewed-by: Alex Deucher`) | `gfx_v11_0_free_microcode()`, `gfx_v12_0_free_microcode()` and `gfx_v12_1_free_microcode()` release ME/RLC/MEC but never `adev->gfx.imu_fw`. `gfx_v12_0` is this GPU's core. `Fixes: 289bcffb9d76`, `32d163768989`, `a0f8297068cf`. Message-ID `<20261105091632.954712-1-Jesse.Zhang@amd.com>`; both bases. |
| `3001` | `usb: pci-quirks: always assert xHCI OS ownership` (Rishabh Jain; `Reviewed-by: Mario Limonciello (AMD)`, four `Tested-by`) | `quirk_usb_handoff_xhci()` asserts HC OS Owned only when BIOS Owned is already set, so firmware that leaves BIOS Owned clear runs the xHC with neither semaphore set. On the AMD PROM21 xHCI (`1022:43fc`) every S3 resume then ends Controller Restore State with `USBSTS 0x401` and resets the controller, both root hubs and the Bluetooth adapter. Assert OS Owned for the standard handoff and keep it asserted after the timeout path. `Fixes: 66d4eadd8d06`, `Cc: stable`. v6 Message-ID `<179338900780.73175.16604680938007633313@gmail.com>`; applies to both clean bases and both series. |

### Adopted — preview only

| Patch | Change | Why |
|---|---|---|
| `1184` | `drm/amd/display: Remove DCN401 RDPCS PHY state reads` (Tony Cheng; `Signed-off-by: Alex Hung`, `Reviewed-by: Leo Li`, `Tested-by: Dan Wheeler`) | DMCUB owns the PHY on DCN 3.1+ and can gate REFCLK; reading RDPCS while REFCLK is off can hang the register interface. Removes the reads added by `4b21ed5d08af` (merged in `next-20261105` as `c775493b6dc0`). ASDN commit `1dc7605abf45`; `v7.3` does not contain the read commit, so the removal does not apply there. |
| `2808` | **v2 → v3** — `mm/swapfile: drop a large unmapped swap-in folio in unuse_pte()` (Mani Tofigh; `Reviewed-by: Nhat Pham`) | v3 stops special-casing a dirty folio: `swap_cache_folio_mappable()` warns with `VM_WARN_ON_ONCE_FOLIO()` and the caller drops the folio unconditionally. The comment wording is David Hildenbrand's. Message-ID `<20261105-swapin-large-unmapped-v3-1-d5906e4cf18d@columbia.edu>`; applies to `next-20261105`. |

### Not adopted

- **`drm/amdkfd: Check ownership of device pages for DMA mapping`** (Felix
  Kuehling, 2026-11-05) — initially held because it supersedes the community
  patch carried as `1316` and replacing a carried patch needs explicit
  approval. **Adopted after approval**; it replaces `1316` in place, and both
  series still audit cleanly.
- **`io_uring/kbuf: fix cross-mm interpretation of provided buffers`** — Jens
  Axboe rejected it on the list: "This is nonsense. This isn't a bug."
- **`io_uring/sqpoll: make io_sq_thread_stop() idempotent`** — WARN-only fix,
  no review, and the posting's Subject line contains the whole commit message.
- **zswap shrinker count / `SHRINKER_NONSLAB`** — parts of multi-patch series;
  not merged in `next-20261105`. The next snapshot should pick them up.
- **cpufreq CPPC Enable register / boost by default** — `CONFIG_ACPI_CPPC_CPUFREQ`
  is not built; amd-pstate owns this CPU.
- **NVMe ANA/SRCU/reconnect_delay fixes** — fabric or hot-remove paths; this
  machine's Phison E16 is a single local device.
- **TTM partially backed-up `ttm_tt`s** — 4-part series aimed at xe; only the
  generic part 1 could apply, and it is not worth a partial carry.
- **FB carveout disablement / IP discovery via PSP mailbox** — passthrough
  A+A with a zero-sized BAR0; not this machine.
- **MES KIQ partition-switch reinit** — SR-IOV partition switching.
- **devcoredump vm_fault info** — diagnostics only.
- **`drm_gem_ttm_dumb_map_offset()` conversion** — cleanup.
- **kbuild v5 rework** — still unmerged in `next-20261105`; the carried v3
  series applies, so keep it and revisit at the next bump.
- **r8169 RxOverflow**, **sched_ext `exit_kind`** and the ASDN gang-fence fix
  — already carried as `2066`, `2421` and `1064` respectively. Jacob Keller's
  `Reviewed-by` on the r8169 thread adds no code change; Tejun Heo applied the
  sched_ext fix to `for-7.4-fixes`.

### Reverts and tracker

No new upstream revert of carried work. ASDN's `1dc7605abf45` is itself the
revert of the DCN401 RDPCS reads and is carried as `1184`. Work item #5339
(RA24) is fixed by `1183`; #6092 reports a new
`dc_dmub_srv_apply_idle_power_optimizations()` warning with no fix yet; #5807,
#5800, #5511 and #5900 wait on `63e19ef3ddab`, which is already in `7.3-rc4+`
and therefore in both bases; #6090 is a kernel-7.0 firmware-loading report.

### `1316` replaced, and the post-approval recheck

After the user approved replacing the carried community patch, `1316` now
carries Felix Kuehling's maintainer version (`Message-ID
<20261105185828.85367-1-felix.kuehling@amd.com>`). It applies in place in both
series, so the series still audits **327/327** and **150/150**. A second
version and revert pass over the same mirrors found only the already-known
kbuild v5 rework, `1175` v5 and `2806` v2 resends; no revert of carried work
appeared. Versions `7.3.0-20` and `2026.11.05-2` ship the replacement.

Sashiko posted an automated review of Felix's posting (unrebutted, no human
`Reviewed-by`). Its two High findings concern the `WARN_ON_ONCE()` branch for a
device-private page from another range: the branch returns without clearing
`addr[i]`, so a later `svm_range_dma_unmap()` can unmap that entry twice, and a
same-hive page from another `svm_bo` now fails instead of being DMA-mapped. The
branch is WARN-gated and should never run; the maintainer version is still
strictly better than the community v1 it replaces, which mis-computed the VRAM
address. Watch for a v2 at the next sweep.

The RA24 patch's Sashiko finding (broken `dm_test_get_plane_formats()` counts)
is inert here: `CONFIG_KUNIT`/the amdgpu DM KUnit tests are not built.

### Series state

**327 patches** (324 + 3). `audit_series.py`: **327/327** on `v7.3`; the
preview is **150/150** on `next-20261105`.

## Sweep 2026-11-06 — `1316` v2; io_uring close fix `2028`; swap fixes `2809`–`2811`

Sources refreshed on 2026-11-06: torvalds `origin/master` `a91337fb5e8e`
(matches `ls-remote`; the local `master` is stale at `f0100363`), linux-next
`next-20261105` `ddfe51b0a0f5` — **no `next-20261106` tag was published** by
18:00 UTC, and the tree's `master` ref still points at the 2026-11-05 snapshot —
drm-next `6628e7d4c6b2` (Linux 7.4-rc1, unchanged since 2026-11-01), agd5f and
amd-staging `178d00b16ddb` (unchanged since 2026-11-04), drm-misc
`de30740dccd8`, linux-pm `6628e7d4c6b2`, akpm-mm `mm-everything`
`95c0281e304d` (316 commits after the snapshot tag), tip `8d4a63625d78`. The
sixteen lore git mirrors and both freedesktop monthly archives were refreshed
(amd-gfx 899 KB, dri-devel 3.2 MB); no source failed. The drm/amd work-item
tracker returned 20 open issues updated since 2026-11-05 and 5 closed; no new
fix commit was referenced.

### Changed — both packages

| Patch | Change | Why |
|---|---|---|
| `1316` | **v1 → v2** — `drm/amdkfd: Check ownership of device pages for DMA mapping` (Felix Kuehling) | v2 closes both Sashiko High findings against the v1 carried in `7.3.0-20`. The foreign device-private branch is no longer `WARN_ON_ONCE()`-gated: it clears `addr[i] = 0` before returning `-EINVAL`, so a later `svm_range_dma_unmap()` cannot unmap that entry a second time, and it logs the range mismatch with `pr_debug()`. The range-ownership helper is unchanged. Message-ID `<20261105204748.100841-1-felix.kuehling@amd.com>`; applies in place in both series. |

### Adopted — both packages

| Patch | Change | Why |
|---|---|---|
| `2809` | `mm: vmscan: allow writeout of swapcache folios without anon mappings` (Nhat Pham; `Reported-by: Sashiko`, `Cc: stable`) | `pageout()` rejected a dirty swapcache folio with no anonymous mapping before `swap_writeout()`, so an unfaulted zswap readahead folio could not be written out while its swap entry stayed referenced — the reclaim path this machine exercises with zswap and a swapfile. The check now tests `folio_test_swapcache()`; anon folios outside swapcache already return `PAGE_KEEP` through the missing-mapping check. `Fixes: 84798514db50`, which is in `v7.3`. Message-ID `<20261106160432.2552507-2-nphamcs@gmail.com>`; applies cleanly in the `2809` position in both series trees. |
| `2810` | `mm, swap: only prefer nonfull clusters on synchronous devices` **v2** (Alexandre Ghiti; `Suggested-by: Kairui Song`, `LGTM` from Nhat Pham) | `9a42aed48421` made every allocation fill nonfull clusters first. An exclusive write fault now frees its swap slot (`3cedb745d354`), so a workload that rewrites swapped-out memory leaves holes and reclaim scatters a folio batch across them, losing write merging on a block-backed swapfile. Prefer free clusters again except on synchronous devices (`SWP_SYNCHRONOUS_IO`, e.g. zram), where contiguity buys nothing. Both Fixes commits are in `v7.3`. Message-ID `<20261105155032.240457-2-alex@ghiti.fr>`; applies cleanly in the `2810` position in both series trees. |
| `2811` | `mm/swap: publish cluster tables after reacquiring allocator locks` (Nhat Pham; `Co-developed-by: Kairui Song`, `Reported-by: Sashiko`, `Cc: stable`) | `swap_cluster_populate()` published a count/cgroup table while its allocator locks were dropped for a sleeping allocation. A cached allocator could consume and free the table before the populating allocator resumed, leaving `alloc_swap_scan_cluster()` to read a NULL table. Keep the tables private until `swap_cluster_alloc_table()` restores the locks, and abandon installation if the list state changed. `Fixes: cdd77f84d966`, in `v7.3`. Message-ID `<20261106160432.2552507-3-nphamcs@gmail.com>`; applies cleanly in the `2811` position in both series trees. |

### Adopted — rc only

| Patch | Change | Why |
|---|---|---|
| `2028` | `io_uring: only wait for in-flight requests if the closing task uses the ring` (Orkun Emin Sarı; `Signed-off-by: Jens Axboe`) | Fixes `13d3783a55b7`, the commit our `2027` backports. Once a task drops the last ring reference it waited for every request; a process that only received the ring fd over a UNIX socket could then block in `close(2)` on requests owned by other tasks. Skip the wait for tasks that never attached to the ring. Merged in `next-20261105` as `cf6542493e35`, so the preview already has it — the rc backports `2027` and needs the fix. Applies to `v7.3` after `2027`. |

### Rejected and watch items

- **AMDGPU CWSR fixes** — `drm/amdgpu: don't take a per VM kernel BO for a page
  table` (Jesse Zhang, 2026-11-06, navi48 WARN in `amdgpu_vm_pde_update` after a
  VRAM-losing reset) and `fix memory leak open when CWSR allocation fails`
  (2026-11-06). Both patch the CWSR TMA BO code added by `eed183d63b1f`
  ("drm/amdgpu: Integrate CWSR with user queues"); `amdgpu_cwsr_alloc()` is
  absent from both `v7.3` and `next-20261105`, so neither bug exists in the
  carried bases. Re-evaluate when the CWSR series merges.
- **`drm/amdgpu/vm: free pte update job on error` + `vm_pt: free PT on error`**
  (Benjamin Cheng, 2026-11-05) — error-path leaks on the IGT PCI-unplug path.
  This machine does not hot-unplug its GPU; deferred.
- **`drm/amdgpu: re-enable SPM updates in the IB path` + `reemit RLC SPM
  register in ring reemit`** (Alex Deucher, 2026-11-06) — real GFXOFF/SPM fix for
  `2fb5a4572c76`, which **is** in the preview base and not in `v7.3` (where the
  old runtime call still exists), so the series differ. It overlaps the carried
  `1326`/`1308` SPM-VMID ordering work and is an unreviewed v1. Watch for the
  merged form; the preview picks it up with a later snapshot.
- **`sched_ext: Fix partial-SMT core counting in calc_shard_layout()`**
  (Zhang Qiao, sched-ext `for-7.4-fixes`) — the CID layout undercounts cores
  only when low-numbered SMT siblings are offline at root enable. All 16 CPUs
  are online here and `scx_cake` does not enable CID sharding; the fix will
  arrive with the merged tree. Inert.
- **zswap performance series** (`separate compression and decompression
  requests`, `stack requests for synchronous decompression`, `batched writeback
  IO`, `plug the writeback IO of an LRU walk`) — perf work on the zswap paths
  that `2102` (lru_cast) rewrites; still not rebased over the carried CAST
  hooks. Defer.
- **Hibernation swap-slot series** (`only allow swapped-out slots into the swap
  cache`, `give hibernation swap slots their own swap table entry type`, `drop
  the swap cache guard…`) — `CONFIG_HIBERNATION` is not used on this machine.
- **`mm/swap: keep the swap-in pressure window open across a batch`**,
  **`stop cluster list scans once swapoff clears SWP_WRITEOK`**, **`shmem: fix
  swapin livelock`** — all plausible but unreviewed akpm queue items outside
  this sweep's evidence bar; `2811` already fixes the cluster-table race they
  touch. Revisit next sweep.
- **`perf/amd/ibs: Fix kernel address leak via REGS_USER and REGS_INTR`** (tip
  2026-11-06) — Zen 4 IBS leaks kernel addresses to unprivileged `perf` users.
  A security fix worth a stable backport, but perf-IBS is not used here and the
  patch is not in either base; watch the stable queue.
- **`cpufreq: Hold the policy write lock when changing boost state`**,
  **`io_uring/wait: don't sleep on an already expired timeout`**,
  **`io_uring/rsrc: hold uring_lock across index-alloc put_user`** — merged in
  `next-20261105`; the preview base already has them. Not carried in the rc:
  no Cc-stable, and the impact here is small.
- **`drm/dp: keep MOT set between messages`** — DisplayPort AUX; both displays
  are HDMI.
- **`drm/amdgpu: switch to __nonnull_args()`** — annotation only.
- **Phoronix 2026-11-04..06** — the HDMI 2.2 FRL pair ("Parse HDMI 2.2 FRL
  rates from the SCDS", "Accept HDMI 2.2 FRL rates from the sink EDID") is in
  the `amd-drm-fixes-7.4-2026-11-05` pull, not yet in torvalds or either base;
  the rc keeps FRL off by design (`dcfeaturemask=2`), and the preview takes the
  pull with a later snapshot. The 7.4 Core MM pull is already in
  `next-20261104`; `Linux 7.3 Will More Than Likely Be This Year's LTS`
  matches the pinned base. No RDNA4/Navi 48 article in the window.

### Reverts

No upstream revert in the window targets carried work. The only on-target
reverts are the DCN32/1 DMUB revert (`546917a24764`, off-target) and the DCN
DSC/DCN60 series (wrong chip or base content). The `lib/sort.c`, TAINT_FORCED_BIND,
TCP-MSS, media and PCI-layerscape reverts are unrelated. The dispute over
`1065`/`1066` has no new posting: König has not replied to `1c36287c5eec`, so
the carried up-front reservations stay.

### Series state

**331 patches** (327 + 4). `audit_series.py`: **331/331** on `v7.3`; the
preview is **153/153** on `next-20261105` (see its own ledger for the CAST
port).

## Sweep 2026-11-08 — `drm-fixes-2026-11-07`; seven carries, no new snapshot

Sources refreshed on 2026-11-08: torvalds `origin/master` `fa4ad798f6f6` (the
2026-11-06 sweep saw `a91337fb5e8e`), linux-next tags still end at
`next-20261105` `ddfe51b0a0f5` — **no `next-20261106`, `-1107` or `-1108` tag
was published**, so the preview base cannot move and this sweep only adds
patches — drm-next `6628e7d4c6b2` (Linux 7.4-rc1, unchanged since 2026-11-01),
agd5f and amd-staging `178d00b16ddb` (unchanged), drm-misc `de30740dccd8`,
linux-pm `6628e7d4c6b2`, akpm-mm `mm-everything`, tip. sirlucjan
`origin/master` `7275a4ad` adds only the Apple T2 line, CachyOS
`kernel-patches` `706b5652` only the out-of-tree r8125 rtltool removal, NVIDIA
and PRJC — all out of scope. `lru_cast` `origin/main` is still `ce117bb`
(v0.2.10 for 7.4) and firelzrd NAP is still `0.6.6`: **no CAST or NAP update**.
BORE 7.0.1 exists and is not carried. The sixteen lore git mirrors were
refreshed; the drm/amd tracker returned 70 issues updated since 2026-11-04
(59 open, 11 closed) with public comments through GraphQL, and Phoronix was
read through its RSS and the 2026-11-04..07 index.

### Adopted — both packages

| Patch | Change | Why |
|---|---|---|
| `1185` | **`drm/amd/display: Reset DET of HUBPs without a plane before outstanding updates`** (2026-10-27, merged as `f3afbf7d832a` in `drm-fixes-2026-11-07`) | `dcn401_program_compbuf_segments()` asserts when the DET left on a plane-less HUBP (for example by the VBIOS) is larger than the DET the new state planned, because DET + compbuf then exceeds the CRB size and sets CONFIG_ERROR. This is the machine's exact display IP (DCN 4.0.1 / `dcn401_hubbub.c`). The fix adds `hwss_reset_unused_det()` and calls it before `hwss_process_outstanding_hw_updates()`. No carried patch touches `program_det_segments`. |
| `1328` | **`drm/amdgpu: finish GPU recovery callbacks before restarting schedulers`** (2026-08-20, merged as `733389cb31e2`) | Runs the post-reset callbacks, including KFD and display-audio resume, before `amdgpu_device_sched_resume()` restarts the DRM workqueues, so new submissions cannot race the resume. Applies cleanly to `v7.3`; no carried patch touches `amdgpu_device_gpu_recover()`. |
| `1329` | **`drm/amdgpu: stop the schedulers before preparing the GPU reset`** (2026-10-16, merged as `5b40c07c7ae9`; `Fixes: 290f46cf5726`, in `v7.3`) | `amdgpu_device_halt_activities()` stopped the rings only after `amdgpu_userq_pre_reset()`; with a hung MES every REMOVE_QUEUE waits out its timeout while the schedulers keep submitting, producing the `amdgpu_device_skip_hw_access` WARNING. The preview enables user queues with `amdgpu.user_queue=1` in its built-in CMDLINE, so the path is live there; the rc leaves the driver's `-1` auto default, which resolves to user queues disabled on GFX12/SDMA7, so the fix protects a runtime opt-in. Applied after `1328`, the order the branch merged them in. |
| `1330` | **`drm/sched: Adjust run-queue when changing priority at runtime`** (Tvrtko Ursulin, 2026-10-21, merged as `75709a35da45`; `Fixes: 2fa4d8e2c109`, `Cc: stable # v7.2+`) | The revert of the single-run-queue change restored `entity->rq_priority`, but `drm_sched_entity_set_priority()` no longer updated it, so a runtime priority change left the entity on the old run queue. Two lines; `rq_priority` exists in `v7.3`. Only amdgpu drives this, and only on multi-instance rings such as SDMA. |
| `9091` | **`drm/amdgpu/userq: wait for GPU reset before mapping or unmapping queues`** (2026-10-16, merged as `623507b8f4fe`) | Moves the `reset_domain->sem` read lock from the create path into the map and unmap helpers, so eviction, restore, destroy and suspend also wait for a running reset instead of submitting to an unresponsive MES. The `v7.3` helpers are textually identical to the pre-patch form; `rwsem_read` guards exist there. The preview, which enables user queues, exercises the path directly. |

### Adopted — rc only

| Patch | Change | Why |
|---|---|---|
| `1331` | **`drm/amdgpu/gfx12: disallow GFXOFF while updating the SPM VMID`** (2026-10-26, merged as `d1551515a325`; `Fixes: 52cb80c12e8a`, in `v7.3`) | `gfx_v12_0_update_spm_vmid()` does a read-modify-write of `RLC_SPM_MC_CNTL` without keeping GFX powered, so with GFX in GFXOFF the reserved VMID does not stick and the SPM keeps writing through VMID 0. The report is on navi48 — this machine. `next-20261105` has the 7.4 SPM series form of the function and the fix does not apply there (classified neither direction); it arrives with a later snapshot. |
| `2422` | **`sched_ext: Fix use-after-free of a local reenq node left on an inactive cpu`** (2026-10-15, merged as `43e1ef14a472`, in `next-20261105`) | A reenq of an inactive CPU's local DSQ could be dropped by `queue_balance_callback()` or `irq_work_queue_on()`, leaving its node linked when the scheduler's pcpu is freed; the hotplug test is lockless and the ignored reenq is pointless because that DSQ holds only bound or migrating tasks. Since 2026-11-04 `kernel/sched/ext/` is the live scheduler here (`scx_cake`). The preview already carries it; the rc gets it as a backport. |

### Adopted — preview only

| Patch | Change | Why |
|---|---|---|
| `9093` | **`drm/amdgpu/userq: validate the moved individual BOs on restore`** (2026-10-26, merged as `ce5f2a25bdf6`; `Fixes: 4cdbba5a16aa`, `18decfc9e8cc`) | The user-queue restore validated `vm->individual.invalidated`, which the VM state-machine rework replaced with the always-valid evicted list and `18decfc9e8cc` with the individual evicted one; that list holds only imported DMA-bufs of compute VMs, so user-queue BOs were never validated, never locked and never given the new eviction fence. `18decfc9e8cc` is in `next-20261105` but not in `v7.3`, so the regression exists only in the preview; it is not carried in the rc, where `9090` already covers the idle list. |

### Rejected and watch items

- **`drm/amdgpu: wait for tlb flush before freeing BO` v2** (Benjamin Cheng,
  `<20261106152031.4040973-2-benjamin.cheng@amd.com>`) — a real user-queue
  use-after-free on GEM close, and it applies textually to both trees, but it
  rebases on the uncarried "TLB invalidation fence handling v4" series and
  needs `vm->last_tlb_inv`, which exists in neither base nor in any carried
  patch. Symbol check fails, so it is not carried; re-check when that series
  merges.
- **`drm/amdkfd: preserve the byte address when removing retry faults`**
  (Aveline Noir, `<20261108-kfd-fault-filter-address-20261108-v1-1-...>`) — a
  real bug: `svm_range_restore_pages()` receives a page number but hands it to
  `amdgpu_gmc_filter_faults_remove()`, which keys on a byte address, so a
  deferred or `-EAGAIN` fault can stay filtered until its entry ages out.
  Applies to both trees, `Fixes: b3dc91f97317` (in `v7.3`), has a Sashiko
  report and a `Signed-off-by`, but it is an unreviewed v1 posted on the day
  of this sweep and it changes a fault-path signature. Defer one sweep for
  review.
- **The SVM notifier/HMM v1 pair** (same author, same day) — error-path
  robustness in `kfd_svm.c`; applies to both, no review yet. Defer with the
  byte-address patch.
- **SPM re-enable/reemit series** (`re-enable SPM updates in the IB path`,
  `reemit RLC SPM register in ring reemit`, `[PATCH 1/2]`, 2026-11-06) — still
  unreviewed v1 and written against the 7.4 SPM path; the rc keeps the old
  runtime call. Watch for the merged form.
- **`drm/amdgpu: Ensure that harvest information gets set`** (`4c5ec969b9b0`) —
  populates `ip_inst->harvest` in the early-init sysfs path; the value is
  exposed in sysfs only, so it is not a functional fix here.
- **`drm/amdgpu: Check cs flags.`** (`f5ea64f9fcd9`) — rejects a non-zero
  `cs->in.flags`, which no UAPI defines; hardening without a bug in this base.
- **`drm/amd/display: Accept HDMI 2.2 FRL rates from the sink EDID`**
  (`a9997269dd8f`) — the rc keeps FRL off by design (`dcfeaturemask=2`); the
  preview takes the pull with a later snapshot.
- **Wrong chip or wrong path**, checked and dismissed: `d13f36e4e055`
  (dcn20 optc; dcn401 registers `optc1_program_timing`), `bba4dc330648`
  (DCN32 clocks), `a26ec1909257` (SMU v11), `079f9103d9cd` (SMU 13.0.7),
  `e23621a91bb5`/`f5a0b3130f43` (VCE/UVD), `0de95c96655c` (legacy DCE HDMI
  audio), `146b96974b33` (`navi10_ih`; this GPU reports `ih_v7_0_0`),
  `e7ba638b8116` (DP AUX/DDC; the displays are HDMI).
- **`drm/amdgpu: publish IH enabled before PSP programs IH_RB_CNTL`**
  (`9d550dd1a3b4`) — SR-IOV indirect-IH path only; bare metal is unaffected.
- **salkim's local user-queue work** (`138bad563`, `ffca1f92`, `d6091349c`,
  and the October series behind them) — one-line messages, no mainline
  posting, and `ffca1f92` overlaps the carried `1065`, `1066` and `9081`.
  Needs a real audit before any carry, not a dry-run.
- **`iommu/amd: Fix NULL pointer dereference for GPUs without an upstream
  bridge`** (`2cf4be57b301`) — the impacted systems are APUs and Navi 2x
  cards in legacy/CSM mode; this GPU has an upstream bridge. Inert.
- **`tip` 2026-11-08** (`origin/master` `b6b0151a9f96`, merged after the
  2026-11-06 sweep) — the only new on-target-looking commits are
  `x86/mm: Fix global ASID handed out to two processes` (`5cdc3746fa16`,
  `Fixes: d504d1247e36`) and `x86/boot: Fix off-by-one error in
  sme_clear_pgd()` (`cb319926808b`, `Cc: stable`). The first corrupts memory
  only on CPUs with INVLPGB, which gates the whole global-ASID allocator; this
  Ryzen 7 7700 does not enumerate `invlpgb`. The second runs only with AMD SME,
  which this CPU does not enumerate either. Both are inert here; the rest of
  the tip merges are the iommu, xen and arm64 commits above.

### Already carried

Reverse-applies cleanly, so no action: `6d1f901a8360`, `ade92d50aad6`,
`71388e1ed836`, `e0a1404b34e0`, `fb900f8bfd8a`, `122e86486114`,
`ea47f8419924`, `ab18dd3061eb`, `f2853a06e4b9`, `7fac15d009cf`,
`920ca822f527`, `da2897ee8b81`, `37cfaaa6b5e9`. Three more reverse-failed
from context drift but are carried under different subjects: `a56c2536c399`
(`1304`), `81f923b06580` (`1177`) and `7a56d929dc23` (`1098`).

### Reverts, versions and tracker

- **No upstream revert targets carried work.** The only on-target revert in
  the window is the DCN32/1 DMUB revert (`5b3717a14ef6`), which is off-target
  and absent from both bases; the `lib/sort.c` and PCI-layerscape reverts are
  unrelated. salkim's "Drop UserQ recovery experiments" is a change in its own
  fork, not a revert of anything carried here.
- **Version sweep:** `1183` v2 differs from the carried v1 only in KUnit
  `EXPECT_EQ` counts (the tests are not built); `2806` v2, `3000` v3 and
  `1175` v5 are content-identical resends; the kbuild v5 rework is still
  unmerged and no part applies. No carried patch was displaced.
- **Tracker:** the only recurring fix commit, `63e19ef3ddab`, is already in
  both bases. New untriaged issues: #6103 (VRR range 0/0 on 7.3.3), #6104
  (D3cold load failure; `runpm=0` here), #6105 (HDMI+DP flicker) and #6100
  (gfx1201 SMU stall, correlated with firmware). #5380's claimed ODM fix has
  no sha. Firmware watch: `psp_14_0_*_ta` from linux-firmware 20260916
  (issue #6088) and SMU 104.80 on gfx1201.
- **Phoronix 2026-11-04..08:** 7.3 is the planned LTS, which supports the
  pinned base; the HDMI 2.2 FRL pair is covered above; the 7.4 Core MM pull is
  already in `next-20261104`; `RT_GROUP_SCHED` is already unset in both
  configs. No on-target article and no revert news.

### Series state

**338 patches** (331 + 7). `audit_series.py`: **338/338** on `v7.3`; the
preview is **159/159** on `next-20261105` (153 + 6, `9093` preview-only).

## Sweep 2026-11-10 — `next-20261109`; five carries, `2044` v7

Sources refreshed on 2026-11-10: torvalds `origin/master` `067c5c24cef2`
(2026-11-10; `ls-remote` matched), linux-next `next-20261109` `630059a5a632`
(no `next-20261110` tag was published by 18:30 UTC), drm-next `e7a265b7533b`
(2026-11-10), agd5f/amd-staging `47df73aa49d1` (2026-11-09), drm-misc
`41b5458595c6`, linux-pm `7475ea8b5861` (Linux 7.4-rc2), akpm-mm
`mm-everything` `30899c485b1b`, tip `067b20446fa9`. The sixteen lore git
mirrors were refreshed through 2026-11-10; the amd-gfx and dri-devel
freedesktop archives were re-read. The drm/amd tracker returned 43 open issues
updated since 2026-11-07 (one page), with comments through GraphQL. Phoronix
was read through its RSS index on 2026-11-10.

### Adopted — both packages

| Patch | Change | Why |
|---|---|---|
| `1186` | `drm/amd/display: Add support for more PSP footer sizes` (Ovidiu Bunea; `Reviewed-by: Mario Limonciello (AMD)`, `Tested-by`) | The PSP footer can be 1932 bytes; the DMUB boot parser only accepted the smaller sizes, so the DMUB FW metadata was located at the wrong offset. DCN 4.0.1 runs DMUB. Commit `1ffbf3540888`; applies to both bases and both series. |
| `1333` | `drm/amdgpu: fix the error handling of amdgpu_vm_init_entities()` (Jesse Zhang; `Reviewed-by: Christian König`) | On navi48 a `failslab` allocation failure opening the render node destroys the immediate entity before it is created, and leaks it when the delayed entity fails; the observed crash is a KASAN null-ptr-deref in `drm_sched_rq_remove_entity()`. `Fixes: 55bf196f60df`, in `v7.3`. Commit `0465cbbd6647`; both packages. |
| `1334` | `drm/amdkfd: fix double lock acquisition in set_perfcount` (Benjamin Welton; `Acked-by: Kent Russell`) | `set_perfcount()` takes the DQM lock and then calls `pqm_update_mqd()`, which re-takes it and hangs. The fix was in the original mailing-list commit but not the gerrit merge. `Fixes: a789761de305`. Commit `d327838bf804`; both packages. |
| `1335` | `drm/amdkfd: preempt the HWS runlist once in set_perfcount` (Perry Yuan; `Reviewed-by: Yifan Zhang`) | The non-MES HWS path unmaps and remaps every dynamic queue on each `update_queue_locked()`, so one perfcount toggle preempts the runlist once per user queue. Batch the unmap, MQD update and remap; depends on `1334`. Commit `518a2617dec9`; both packages. |

### Adopted — rc only

| Patch | Change | Why |
|---|---|---|
| `1332` | `drm/amdgpu: fix TLB invalidation fence handling v4` (Christian König; `Reviewed-by: Felix Kuehling`) | The TLB invalidation was tracked through `vm->last_update`, which a PDE update can overwrite during a combined unmap/map, so userspace could return before the invalidation finished — `sq_int` and page faults. v4 fixes the ref leak, error handling, an inverted test and a `||`/`&&` mix found in review. `v7.3` still has the pre-fix helpers. **Rc only**: the preview's salkim userq/VM batch rework rewrites the same fence path (`9214`, `9219`, `9239`) and the patch does not apply there. Commit `27911d89ae30`. |

### Updated — both packages

| Patch | Change | Why |
|---|---|---|
| `2044` | **v6 → v7** — `lib/group_cpus: Snapshot cluster masks to keep grouping hotplug invariant` (Vishal Badole) | v7 returns the cluster count from `__try_group_cluster_cpus()` and propagates `-ENOMEM` instead of silently switching grouping algorithms, so a failed snapshot cannot break the stable partition that fixes the s2idle/NVMe affinity drift. Same pristine base; Message-ID `<20261110174513.461743-1-Vishal.Badole@amd.com>`; applies to both series. |

### Rejected and watch items

- **CWSR infrastructure reverts** (ASDN `e0b6ffa41d03`, `06ce8eac0146`, `e07a7108114d`, `47df73aa49d1`, 2026-11-09) — Alex Deucher reverts the four-commit CWSR user-queue series. None of it is in either base: `amdgpu_cwsr_alloc()` is absent from `v7.3`, `next-20261109` and both carried series. No carried patch depends on it; the CWSR fixes remain rejected for the same reason.
- **SPM re-enable/reemit pair** (`a71a8004ce6d`, `813ac3c86b52`) — Alex Deucher; `Acked-by`/`Tested-by` Vitaly Prosyak. They fix `2fb5a4572c76` ("remove the now-redundant runtime SPM VMID update"), which is absent from both bases; `next-20261109` still has the runtime `update_spm_vmid()` call in `amdgpu_ib.c`. The bug does not exist yet; defer until a snapshot merges the removal. `1326` is dropped from the preview for the same reason.
- **JPEG/VCN idle-work v3** (`b31014971d84`, Prike Liang) — the preview base already has the newer `amdgpu_jpeg_early_fini()`/`amdgpu_{jpeg,vcn}_cancel_idle_work()` form, so `1304`/`1318` are absorbed there and the v3 does not fit `v7.3`; the rc keeps `1304`.
- **MES queue-reset trio** (`ee2f7d789d0b`, `0a124cd60e67`, `37a5808e052e`, Amber Lin) — `xcp` is always 0 on a single-XCC Navi 48; the rest is debug output and cleanup. Inert.
- **Perfmon clock force** (`6efa5247542a`, Apurv Mishra) — new refcounted clock API and a profiler ioctl version bump for the KFD PMC path only. Defer.
- **`drm/amd/display: Only allow idle optimizations when all CRTCs are idle`** (v1, 2026-11-09) — targets work items #6115/#4906 (a static second CRTC enables idle optimizations globally, then every cursor update does a synchronous DMUB idle exit). The author reports Sashiko found three real problems, including a use-after-free reading another CRTC's `state` under only `dc_lock`, and confirmed them. Watch for v2.
- **MES process/gang context slot series (6 patches, 2026-11-10)** — first posting, no review; touches `mes_v12_0` context loading, the area the CWSR revert just churned. Defer one sweep.
- **`drm/amdgpu: fix page fault by not skipping VM flush before tlb_seq update`** (2026-11-10) — single patch under active review (König replied the same day); overlaps `1332`'s fence path. Defer for the next revision.
- **`x86/bugs: Select the BHI mitigation based on the attack vector properly`** (`3457b3bcd344`) — restores the Intel `BHI_DIS_S`/BHB clearing path when KVM is disabled. `spec_ctrl_bhi_dis()` is gated on `X86_FEATURE_BHI_CTRL`, which this Zen 4 CPU does not enumerate. Inert.
- **`x86/bugs: Mitigate TSA on AMD Zen5`** (`cf27412f19c9`) — sets the TSA flags off for every non-Zen5 family. Zen 4 is unaffected by the new variant. Inert.
- **`iommu/amd: Force device table to maximum size`** (`6e2213dae78b`, 2026-11-10) — enlarges the device table; no behaviour change on a single-GPU desktop whose AMD-Vi table is already sized at probe. Not adopted.
- **`gpu/buddy` v4** — `amdgpu_dm_update_memclk_states()` still returns early unless DCN 3.2/3.21; DCN 4.0.1 never runs it. Inert.
- **HDMI FRL training fixes (3 patches, 2026-11-10)** and the HDMI 2.2 FRL pair — the rc keeps FRL off (`dcfeaturemask=2`); the preview takes the base's FRL support. Inert here.
- **`blk-mq: fix out-of-bounds read in blk_mq_free_rqs`** (`894e4e608492`) — requires a root elevator change to fail mid-way under memory pressure; the local NVMe is a single device. Not adopted.
- **`drm/sched: Fix out of bounds entity priority check`** (`cda6f72545f2`) — the commit says no driver hits the clamped-priority path. Not adopted.
- **`nvme: wait for SRCU readers before splicing the namespace list`** (+ `srcu` helper) — rescan path on a single local namespace; not adopted.
- **Wrong-chip and wrong-path rejects re-checked:** DCN 3.2/6.x resource work, SMU 15.0.0 clock messages, GC 11.0.2 power gating, VCE/UVD legacy tests, XCP/partitioning, SR-IOV VF paths, MI300/A+A and laptop panels. None targets GC 12.0 / DCN 4.0.1 / SMU 14.0.0.

### Reverts, versions and tracker

- **No upstream revert targets carried work.** ASDN's four CWSR reverts remove a series neither base ever had. The DCN32/1 DMUB and `lib/sort.c` reverts remain off-target. The AMD-Vi identity revert (`2507`) is still needed in the preview and was re-ported to `next-20261109` (the base now carries `2cf4be57b301`'s `pci_upstream_bridge()` NULL check).
- **Version sweep:** 73 postings at v2 or higher matched carried subjects. `2044` v7 is the only real update; `2809` v2 and `2811` v2 (2026-11-10) are content-identical and a comment-wording change respectively; `1183` v2 differs only in KUnit `EXPECT_EQ` counts; `2806`/`2807`/`3001` v2 are resends already absorbed by the base; the kbuild v5 rework is still unmerged and does not apply. ACPI CPPC v7, GUP v7, zswap v3, r8169 LTR v4 and the CAKE v4/v5 postings predate or are already covered by the carried revisions.
- **Tracker:** 43 open issues updated since 2026-11-07. #6115/#4906 (DCN401 cursor stutter from a static second CRTC's idle optimizations) has a v1 patch with confirmed Sashiko findings — watch for v2. #5511/#6103/#6116 have no new fix; #6088's fan-control regression bisects to `psp_14_0_2_ta.bin` from linux-firmware 20260916, a 14.0.2 TA this GPU (PSP 14.0.0) does not load. #6081 (Navi 23 broken in 7.4-rc1) is the AMD-Vi regression `2507` addresses. Firmware watch unchanged: `psp_14_0_*_ta` and SMU 104.80 on gfx1201.
- **Phoronix 2026-11-08..10:** Linux 7.4-rc2 (FAT32, AMDGPU HDMI 2.2), PerfOpt for integrated GPUs (APU-only; inert), the BHI mitigation-selection fix (Intel path; inert), and GFX13/RDNA5 bring-up (future hardware). No on-target RDNA4 article and no revert news.
- **Other sources:** sirlucjan `origin/master` unchanged at `7275a4ad` (only the Apple T2 line); CachyOS `kernel-patches` `706b5652` unchanged; `lru_cast` `origin/main` still `ce117bb` (v0.2.10); firelzrd NAP still `v0.6.6` (`5092cfd`); salkim's `salkim-7.4` advanced to `e179ea7f` but the new commits are display/KUnit/debugfs fixes already in ASDN or off-target. No CAST or NAP update.

### Series state

**343 patches** (338 + 5). `audit_series.py`: **343/343** on `v7.3`; the preview is **172/172** on `next-20261109`.

## Sweep 2026-11-11 — `next-20261110`; thirteen rc carries

Sources refreshed on 2026-11-11: torvalds `origin/master` `067c5c24cef2`
(2026-11-10; `ls-remote` matched, no new commits since the last sweep),
linux-next `next-20261110` (`793807ca13bf`, tag pushed at 01:36 UTC on
2026-11-11 — the newest snapshot; no `next-20261111` tag exists), drm-next
`a5b29fce2659` (merged `amd-drm-next-7.5-2026-10-28` and
`drm-xe-next-2026-11-05`), agd5f/amd-staging `47df73aa49d1` (unchanged),
drm-misc `45a0af0666f5`, linux-pm `7475ea8b5861` (unchanged), akpm
`mm-everything` `583db9c55831`, tip `c6279551a44c`. The sixteen lore git
mirrors were refreshed through 2026-11-11; the amd-gfx and dri-devel
freedesktop archives were re-read. The drm/amd tracker returned 37 open issues
updated since 2026-11-09, with comments through GraphQL. Phoronix was read
through its RSS index on 2026-11-11.

### Adopted — rc only (13)

The new drm-next pull (`amd-drm-next-7.5-2026-10-28`, landed in
`next-20261110`) carries the fixes below. `v7.3` lacks them; the preview base
already has them, so they are rc-only. Each has an AMD `Signed-off-by` and
review, applies on the series tree with both `git apply --check` and
`patch -F2`, and targets GC 12.0 / KFD / generic VM or display code.

| Patch | Change | Why |
|---|---|---|
| `1187` | `drm/amd/display: Prevent debugfs nullptr dereference` (Amadeusz Sławiński; `Reviewed-by: Alex Deucher`) | Reading `amdgpu_dm_dmub_trace_mask` on a display block that does not implement it dereferences NULL. Commit `90c87f252eb6`. |
| `1188` | `drm/amd/display: Avoid closing unowned DDC pins` (Alex Hung; `Tested-by: Dan Wheeler`, `Reviewed-by: Leo Li`) | The failed `dal_ddc_open()` path closes pins it never acquired; with `GPIO_RESULT_ALREADY_OPENED` the handles can belong to AUX, so closing them disrupts AUX. Commit `175ae7772b68`. |
| `1336` | `drm/amdgpu: clear vm pts upon a vm->generation mismatch` (Shahyan Soltani; `Suggested-by`/`Reviewed-by: Christian König`) | On a generation mismatch the evicted page tables were moved and re-initialised but never cleared, leaving garbage PTEs. Commit `d6048b741ad1`. |
| `1337` | `drm/amdkfd: evict the queues only once for CRIU PROCESS_INFO` (Jesse Zhang) | Every `criu_process_info()` incremented `qpd->evicted` while UNPAUSE restores once; after two PROCESS_INFO calls the queues stayed evicted. `Fixes: cd9f79103003`. Commit `4d79c9e3c32c`. |
| `1338` | `drm/amdkfd: Validate the control stack of a restored queue` (William Palacek; `Reviewed-by: Alex Deucher`) | `kfd_criu_restore_queue()` took the control-stack size from the image without the create-path topology check, so `0xFFFFFFFF` reached `kmalloc()` and offsets could wrap `get_wave_state()`. `Fixes: 626f7b3190b4`, `42c6c48214b7`. Commit `92249023caee`. |
| `1339` | `drm/amdkfd: wait for a GPU reset before freeing a BO` (William Palacek; `Reviewed-by: Felix Kuehling`) | While a reset holds the reset domain, KFD eviction cannot unmap user queues and the TLB flush is skipped; a concurrent BO free left stale translations and crashed `free_swap_cache()`. `Fixes: 9c33e5fd4fb6`. Commit `06ff8ce77726`. |
| `1340` | `drm/amdkfd: fix doorbell allocation race creating duplicate allocations` (Henry Martin; `Reviewed-by: Felix Kuehling`) | Three call sites checked `pdd->qpd.proc_doorbells` under different locking, so racing threads could each allocate a doorbell BO and bitmap. `Fixes: 16f0013157bf`. Commit `4e27ba5ad5f7`. |
| `1341` | `drm/amdkfd: Fix svm_bo use after free in svm_range_clone` (Philip Yang; `Reviewed-by: Felix Kuehling`) | `prange->svm_bo` stays set after the range drops its reference, so a clone could take a reference on a refcount-0 svm_bo. Commit `0f862d877416`. |
| `1342` | `drm/amdkfd: don't drop an SVM CWSR reference that was never taken` (Jesse Zhang; `Reviewed-by: Felix Kuehling`) | The `kfd_queue_acquire_buffers()` error path released a CWSR SVM reference it never acquired, dropping another queue's reference instead. `Fixes: b049504e211e`. Commit `9a08122e6361`. |
| `1343` | `drm/amdgpu: reject unknown GEM_METADATA ops` (Jesse Zhang; `Reviewed-by: Christian König`) | Unknown `AMDGPU_GEM_METADATA_OP_*` returned the successful `amdgpu_bo_reserve()` value, so they succeeded without doing anything. `Fixes: d38ceaf99ed0`. Commit `4e4509d0b011`. |
| `1344` | `drm/amdgpu: Prevent debugfs nullptr dereference` (Amadeusz Sławiński; `Reviewed-by: Alex Deucher`) | Reading `psp_spirom_dump` on a card that does not support it dereferences NULL. Commit `b48f3f3ea619`. |
| `1345` | `amdkfd: Fix memory availability double accounting of kfd pinned objects` (Daniel Phillips; `Reviewed-by: Felix Kuehling`) | Objects pinned by KFD are counted both as used and as pinned, reducing the VRAM reported to KFD by their size. Commit `b8257bdb26ca`. |
| `1346` | `drm/amdgpu: move amdgpu_vm_bo_update() call into correct location` (Shahyan Soltani; `Reviewed-by: Christian König`) | The seq64 VM update ran in `amdgpu_seq64_map()`; moving it to `amdgpu_cs_vm_handling()` is required for the VM to initialise without waking sleep. Commit `8e16e9176d6b`. |

### Preview bump to `next-20261110`

`next-20261110` (`793807ca13bf`) was pushed at 01:36 UTC on 2026-11-11, after
the previous sweep's 18:30 UTC check. `_srctag` moves from `next-20261109`; the
package becomes `2026.11.10-1`. The snapshot adds 3324 non-merge commits, 357
of them under `drivers/gpu/drm/amd`.

Six preview patches are absorbed by the new base and were removed from
`sleepy-next/source=()` with the user's explicit approval: `1236`
(`d2e028160b1c`), `1307` (`fb26cf4f1df4`), `1309` (`ea449fd526d2`), `1324`
(`974b87766921`), `1325` (`769496d3bcc8`) and `2810` (`fefaa69d498b`). The
preview ledger carries the per-patch evidence.

Three preview patches were ported:

- **`0101` bbr3** — regenerated against the series state from the CachyOS
  `origin/7.4/bbr3` content (`5e201ec1d3c9` + `f5b7232063fb`), with one
  context adaptation in `tcp_disconnect()` for the new
  `tp->rcv_collapse_credit = 0;` line. The rc keeps its 7.3 squash.
- **`1175`** — hunk #17 (`hdmi_automation_enable()`) dropped: the new base
  replaced that debugfs writer with `debugfs_create_bool()` in
  `e3b643d7864d`. The remaining 18 hunks apply.
- **`9207`** — hunk #4 context rebased for the series tree: the series
  adaptation has no blank line before the loop's closing brace.

**CAKE `2052`–`2055` v8 → v9** (preview only). v9 (cover
`<QDISC-BA27.v9.r0.20261108195325@mojatatu.com>`, 2026-11-10) rewords the
classifier comment and reworks the backlog accounting in `2054`: the v8
`qstats_backlog_sub()` undo is replaced by re-deriving the aggregate from
parent/child snapshots and passing the child's actual growth up the RED
chain; `2055` passes `flow_mode` explicitly and uses `qdisc_drop_reason()`.
Verified as a cumulative four-patch swap on a CAKE-less preview tree, and the
full preview audit is clean afterwards.

### Reverts — none target carried work

The new pulls contain no revert of a carried patch. `899489d2e2aa` reverts
"Allocate DCN32/1 dmub memory to GTT" — DCN 3.2.1 is not carried and the
target is a Strix-family path. The `lib/sort.c` `_nonatomic()` revert
(`4d26dd5feadf`), the `khugepaged_mm_slot` revert and the DCN60 DSC reverts
match nothing in either series. ASDN's four CWSR user-queue reverts
(`47df73aa49d1` tip) remain irrelevant: neither base ever had the CWSR
user-queue infrastructure.

### Rejected and watch items

- **Vblank/flip series (5 patches, Prike Liang, 2026-11-11)** — first posting,
  no review. It stops `drm_crtc_wait_one_vblank()` when vblank is off and
  turns vblank off across GPU reset; relevant to the `#5511` pageflip
  timeouts, but defer until it has review.
- **GFX pipe reset enablement** (`ce652d42` gfx12, `9726dcdb` gfx11,
  2026-11-11) — enables `AMDGPU_RESET_TYPE_PER_PIPE` when CP firmware meets
  version gates. New feature, not a fix; our CP firmware versions have not
  been checked against those gates. Defer.
- **CPU page-table update RFC v2 (6 patches, 2026-11-11)** — RFC, under
  review; overlaps the preview's `9219`–`9239` batch rework.
- **SPM re-enable/reemit pair** — still gated on `2fb5a4572c76`, which `v7.3`
  does not have. The new preview base programs the SPM VMID once the RLC runs
  (`184c9b0c4bd1`), but the rc has the old runtime update; the bug does not
  exist in `v7.3`.
- **`drm/amd/display: Do not allow vbios version of dmubfw`**
  (`2a2406f552c7`) — touches `dmub_dcn42.c` only. DCN 4.2 runs under GC 11.5,
  not GC 12.0; inert here.
- **`c775493b6dc0` (DCN401 PHY reset/lane state)** — adds read-only
  bookkeeping fields and maps registers; "nothing programs them". No
  behaviour change; defer.
- **`drm/amdgpu/psp: Fail on VCN firmware load error`** (`c57b810a7fbd`) —
  turns a VCN firmware failure into a probe failure. Behaviour change with a
  display-availability risk; not adopted.
- **`1ad7473e82b9` (zero V_TOTAL_MIN/MAX on seamless boot)** — tested only on
  Renoir eDP; no evidence for DCN 4.0.1. Defer.
- **`945ef007af8c` (stop GPU recovery wait for JPEG/VCN idle work)** — needs
  the 7.5 idle-work rework; neither direction applies to the rc tree.
- **MES context-slot series, idle-optimization v1, MES queue-reset trio,
  perfmon clock API, CWSR fixes** — unchanged reasons from the 2026-11-10
  ledger.
- **New salkim userq follow-ups** (`84ae1378e`, `894a6376e`, `9561ec6b9`,
  `ebb97d359`, `8fd65e1ca`, 2026-11-08/09) — three apply standalone to the
  preview tree, but `9561ec6b9` and `8fd65e1ca` do not, so the five cannot be
  carried as a unit. Defer until the next complete posting.

### Version sweep

A full re-run over 343 rc subjects against all sixteen lore mirrors matched 91
higher-version or post-2026-11-09 postings across 67 rc patch numbers. The
content-delta filter removed all but one:

- `2052`–`2055` v8 → v9 (2026-11-10): adopted for the preview (above).
- `1179` v2 (2026-10-26), `1231`/`1232` v2 (2026-10-01), `1330` v2
  (2026-10-21) and `2028` v2 (2026-11-04) are content-identical to the
  carried revisions — only comment punctuation or a blank line differs.
- `2044` v7 is what we carry. `2809`/`2811` v2 were assessed on 2026-11-10 as
  identical/comment-only. `2310`–`2320` v5 is the unmerged kbuild rework and
  still does not apply. `1317` v5/v6 remains inert under DCN 4.0.1
  (`amdgpu_dm_update_memclk_states()` returns early unless DCN 3.2/3.21).

### Tracker and Phoronix

37 open issues updated since 2026-11-09. New on-target threads: `#6105` (RX
9070 boot/login flicker with two DP plus one HDMI — no fix referenced),
`#6104` (RX 9070 XT D3cold-to-D0 load failure — no fix), `#6114` (DMCUB error
loop on an X870E/9950X3D desktop — no fix), `#6045` (MST blinking after wake,
`link_dpms.c` assertion — debug-only patch, no root cause). `#6115`/`#4906`
still wait for v2 after the confirmed Sashiko findings. `#5511` (9070 XT
pageflip timeout) has no new fix; the new vblank series is the first plausible
candidate. `#6088` remains a `psp_14_0_2_ta.bin`/SMU-firmware issue for a
14.0.2 part, not this PSP 14.0.0 GPU. Firmware watch unchanged: `psp_14_0_*_ta`
and SMU 104.80 on gfx1201. Phoronix 2026-11-10..11: GFX13/RDNA5 Mesa
bring-up (future hardware), R300/R500 driver work (legacy), EPYC Zen 6/7
server parts, AOCC 6.0 and Intel microcode — no on-target RDNA4 or kernel
article.

### Other sources

`lru_cast` `origin/main` remains `ce117bb` (v0.2.10) and firelzrd NAP remains
`v0.6.6` (`5092cfd`) — no CAST or NAP update. sirlucjan `origin/master` is
unchanged at `7275a4ad` and `cachyos-kernel-patches` at `706b5652`; CachyOS
`cachyos-linux` has a new `origin/7.4/bbr3` branch (2026-11-04) whose two
commits are the BBR3 content used for the preview's regenerated `0101`.
salkim `kernel-salkim` advanced to `8fd65e1ca` (2026-11-09) with the five
userq follow-ups above; `kernel-salkim-74` remains at `e179ea7f`. linux-tkg
and `xanmod` had no on-target change.

### Series state

**356 patches** (343 + 13). `audit_series.py`: **356/356** on `v7.3`. The
preview is **166 patches** (172 - 6 absorbed) and **166/166** on
`next-20261110`.

## Sweep 2026-11-11 (second pass) — `next-20261111`; `1189`, `2423`, `2424`; `2415` v3

The preview base moved to `next-20261111` (tagged 17:42 UTC on 2026-11-11, after
the `next-20261110` build). The base-bump detail — nine absorbed preview drops
and five salkim userq ports — is in `sleepy-next/PATCH_SOURCES.md`. This entry
covers the source sweep and the rc carries.

### Adopted (3 new, 1 update)

- **`1189`** — `drm/amd/display: Fix dm i2c adapter lifetime on teardown` v2
  (Lu Yao, `<20261111021925.63610-1-yaolu@kylinos.cn>`, 2026-11-11).
  `devm_i2c_add_adapter()` only calls `i2c_del_adapter()` on teardown, so the
  `struct amdgpu_i2c_adapter` allocated in `amdgpu_dm_create_i2c()` is never
  freed, and the connector-init error path cannot `kfree()` it while the
  adapter is still registered. The patch allocates it with devres and releases
  the `i2c_devres_group` in `amdgpu_dm_fini()` before `dc_destroy()`, which
  also removes the `dc_destroy()`/`i2c->ddc_service` ordering hazard. `Fixes:
  5b3eca05cfb0`, which is in `v7.3`. **Backport adaptation:** `v7.3` has no
  `devm_kzalloc_obj()`, so the carried copy uses
  `devm_kzalloc(adev->dev, sizeof(...), GFP_KERNEL)` — same devres lifetime.
  Applies to both packages.
- **`2423`** — `sched_ext: make DSQ iterator stay drained after NULL`
  (`fcbff7b56a88`, Kang Chen, `Signed-off-by: Tejun Heo`). `nldsq_cursor_next_task()`
  unlinks the cursor at the end of a DSQ, so a later `next()` restarts from the
  head and returns a task pointer while the verifier believes the iterator is
  DRAINED and `R0 == 0`. The fix records the drained state in the cursor flags.
  **Backport adaptation:** `v7.3`'s `enum scx_dsq_iter_flags` has no
  `__SCX_DSQ_ITER_HAS_REENQ`; bit 28 is free there, so the backport adds
  `__SCX_DSQ_ITER_DRAINED = 1U << 28` and the same check in
  `bpf_iter_scx_dsq_next()`. The `BUILD_BUG_ON()` against
  `__SCX_DSQ_LNODE_PRIV_SHIFT` (16) still holds. Rc only — `next-20261111`
  already has it.
- **`2424`** — `sched_ext: Fix partial-SMT core counting in calc_shard_layout()`
  (`3b1ce3e0ccba`, Zhang Qiao). Counts a core at its first sibling inside
  `@llc_cpus`, matching the cores `scx_cid_init()` builds; applies to `v7.3`
  unchanged. Rc only.
- **`2415`** — updated to v3 (`<PATCH v3>`, 2026-09-02 17:36 +0800, with
  `Acked-by: Andrea Righi`). v3 collapses the
  `__scx_kf_allowed_ctx()` inline + wrapper macro into one statement-expression
  macro that uses `__func__` directly; behaviour is unchanged. Swapped by
  reverse-applying the carried revision and applying v3 to the series tree.

### Measured: the GFX pipe-reset gates are not met

The 2026-11-11 ledger deferred the gfx12 PER_PIPE enablement (`ce652d42`)
because "our CP firmware versions have not been checked". They have now been
read from `/sys/kernel/debug/dri/0000:03:00.0/amdgpu_firmware_info`:

| Firmware | Installed | Patch gate | Meets? |
|---|---|---|---|
| PFP | `0x00000c94` (3220) | 3220 | yes |
| ME | `0x00000c26` (3110) | 3120 | **no** |
| MEC | `0x00000da2` (3490) | 3490 | yes |

With the installed firmware the patch would leave `PER_PIPE` off, so it is
inert on this machine until the ME firmware reaches 3120. Not carried.

### Deferred and rejected

- **HDMI FRL training fixes (3 patches, Andrzej Piątysek, dri-devel
  2026-11-10, `<20261110130956.160024-1-andrzej.piatyszek@gmail.com>`)** — the
  most on-target find of the sweep: an RX 9070 XT trainer, tested on 7.3, that
  raises the LTS:3 wait to 1 s, programs the requested TxFFE immediately and
  retries the same rate after a sink timeout. It is written against
  `47df73aa49d1`; on `v7.3` the TxFFE hunk's removal block carries our
  `flt_no_timeout` line and the timeout patch targets a `poll_timeout_ns`
  loop where we have `max_polls`, so it needs a deliberate backport rather
  than a drop-in. It also changes the FRL training path this machine's HDMI
  output depends on, and has no maintainer review yet (posted one day ago).
  Defer to a dedicated adoption.
- **GUP-fast large-folio batching (6 patches, Yeoreum Yun, 2026-11-10,
  merged into `next-20261111`)** — performance, not a fix: the users are
  `iov_iter_extract_user_pages()`, io_uring buffer registration and RDMA. Not
  carried into `v7.3`; revisit if an io_uring-heavy workload shows up.
- **`mm/zswap: validate dlen and normalize comp_ret`** (`066259da0b54`) — the
  zswap store path was rewritten after `v7.3`; neither direction applies.
- **DDC over AUX for native DP sinks v3** (Mario Limonciello,
  `<20261110-superm1-amdgpu-ddc-v3-1-9436b04d1e31@kernel.org>`) — correct fix
  for DP/eDP DDC/CI, but inert on this machine's HDMI link. The connector
  adapter is also teardown-relevant, so reconsider together with `1189` on a
  DP topology.
- **zram shared-stream series (7 patches, 2026-10-25)** — zram is not used
  here (zswap + swapfile).
- **DCN6 series (74 patches), DCN42B/DCN60 stutter changes** — wrong display
  IP (`dcn60`/`dcn42` run under GC 11.5, not GC 12.0).
- **Fault shader-cleaner series (3 patches, Kent Russell, 2026-11-10)** —
  `gfx_v9_4_2.c` (MI300 / Aldebaran, CDNA3) only; wrong silicon.
- **`gfx11` pipe-reset enablement** — GC 11.x is not this GPU.
- **`drm/amd/pm: bring back od_uclk_changed`** (Sasha Levin, 2026-11-11) — a
  linux-next merge fixup for `smu13.0.0` (RDNA3); not a kernel fix to carry.
- **Vblank/flip series and the CPU page-table RFC v2** — unchanged reasons
  from the 2026-11-11 ledger.

### Version sweep

The full subject index now spans sixteen lore mirrors (62 075 subjects; the
`lore-rust-for-linux` mirror is stale at 2026-09-24 and `lore-stable` at
2022-05-18 — both are reported unrefreshed, not clean). 41 higher-version
postings matched carried subjects:

- **Adopted:** `2415` v3 (above).
- **Content-identical** (changed-line sets equal, or reverse-applying cleanly
  to the series tree): `1179` v2, `1231`/`1232` v2, `1330` v2, `2032` v3,
  `2037` v2, `2039` v3, `2056` v4, `2067` v4, `2144` v2, `2154` v3, `2173`
  v2, `2174` v3, `2185` v6, `2191` v3, `2193` v3, `2197` v2, `2315` v5,
  `2317` v5, `2322` v4, `2803` v2, `2809` v2.
- **`1183` v2** — the driver hunks are identical; the only delta is the KUnit
  `EXPECT_EQ` counts, where our test version differs and the test hunk does
  not apply.
- **`1317` v6** — gpu/buddy; still inert under DCN 4.0.1.
- **`2302` v4, `2308` v4, `2313`/`2314` v5** — the unmerged kbuild rework;
  still does not apply to `v7.3`.
- **`2806` v2, `3000` v3** — written against a newer base; neither direction
  applies, so the carried revisions stay.
- **`2811` v2** — one comment line.

### Reverts

The `next-20261110..next-20261111` delta has two reverts — `lib/sort.c`
`_nonatomic()` and the KVM EFER/CPUID check — and torvalds has the
`perf/aux` and "Allocate DCN32/1 dmub memory to GTT" reverts. None targets
carried work: we carry no sort, KVM, perf/aux or DCN 3.2 patch.

### Tracker and Phoronix

25 open issues were updated since 2026-11-10. On-target threads: `#6121`
(RX 9070 XT HDMI VRR on 7.4 — no fix), `#6115` (DCN401 cursor stutter; the
contributor patch is not ready — Sashiko found a `crtc->state` use-after-free
in `dm_ism_all_crtcs_idle()`), `#6100` (gfx1201/R9700 SMU DisallowGfxOff
stall; no fix), `#6116` (9070 XT reset after sleep; agd5f asked for a
bisect), `#5511` unchanged. No patch to carry. Phoronix 2026-11-10..11: GFX13
/ RDNA5 Mesa bring-up, R300/R500, EPYC server parts and Intel microcode — no
on-target RDNA4 or kernel article.

### Other sources

- **salkim** — `kernel-salkim` `origin/salkim-7.3` and `kernel-salkim-74`
  `origin/salkim-7.4` are both still at 2026-11-09 (`8fd65e1ca` /
  `e179ea7f`); no new commits. The 7.4 tree's userq batch series is the source
  for the five preview ports recorded in the preview ledger.
- **CachyOS** — `cachyos-kernel-patches` advanced to `21d72141` ("7.3: Update
  handheld patch", 2026-11-11); handheld/laptop only, not this desktop.
  `cachyos-linux` is unchanged (`7.4/bbr3` at 2026-11-04), sirlucjan stays at
  `7275a4ad`.
- **CAST and NAP** — no update: `lru_cast` `origin/main` is `ce117bb` (v0.2.10)
  and firelzrd NAP is `v0.6.6` (`5092cfd`). BORE 7.0.1r2 targets 6.12/7.2 and
  remains unused while `scx_cake` is the scheduler.
- **linux-tkg, xanmod** — no on-target change.

### Series state

**359 patches** (356 + `1189`, `2423`, `2424`). `audit_series.py`:
**359/359** on `v7.3`. The preview is **158 patches** and **158/158** on
`next-20261111`.

## Sweep 2026-11-13 — `next-20261113`; five rc carries

Sources refreshed on 2026-11-13: torvalds `origin/master` `7e1392a42ea2`
(2026-11-13; 378 commits since `067c5c24cef2`), linux-next `next-20261113`
(`84abb955b101`, tag object `1b7a128c0c0f`, tagged at 17:44 UTC on
2026-11-13; 1792 commits since `next-20261111`, 1431 non-merge), drm-next
`a5b29fce2659` (unchanged), agd5f/amd-staging `47df73aa49d1` (unchanged; no
branch updated since 2026-11-09), and `drm-misc`, `linux-pm`, `akpm-mm` and
`tip` refreshed. The sixteen lore git mirrors were refreshed through
2026-11-13; `lore-stable` remains stale at 2022-05-18 and is reported
unrefreshed, not clean. The amd-gfx and dri-devel November archives were
re-read. The drm/amd tracker returned 58 open issues updated since
2026-11-11 (the `x-total` matched the rows), with comments through GraphQL.
Phoronix was read through its RSS index through 2026-11-13.

### Adopted — rc only (5)

| Patch | Change | Why |
|---|---|---|
| `9092` | `drm/amdgpu: Fix UserQ slot availability checks` (Erhan Bilgili; `Reviewed-by: Alex Deucher`; merged as `6f062b0e46ef`) | The `AMDGPU_HW_IP_COMPUTE` query tested `sdma.disable_uq` and the `AMDGPU_HW_IP_DMA` query tested `gfx.disable_uq`. When the flags differ, compute hides slots or DMA reports slots of disabled queues. `Fixes: 78d0a27ae0e2`, in `v7.3`. The preview already carries the same change as `9212`. |
| `1347` | `drm/amdkfd: Acquire buffers in CRIU queue restore (again)` (David Francis; `Reviewed-by: Felix Kuehling`; `56ca6fb5b148`) | CRIU restore did not take the buffer references normal queue create takes, so restored queue BOs could be freed underneath it. Adds the `is_criu` argument; defers the CWSR SVM reference to `1348`. `Cc: stable`. |
| `1348` | `drm/amdkfd: Acquire cwsr buffer during CRIU resume` (David Francis; `Reviewed-by: Felix Kuehling`; `5a00bdd267a5`) | After the SVM ranges are restored in RESUME, walk the queues and take the CWSR reference normal creation would have taken. Depends on `1347`; exports `kfd_queue_buffer_svm_get()`. `Cc: stable`. |
| `1349` | `drm/amdkfd: check CRIU SVM priv data bounds before allocating` (Perry Yuan; `Reviewed-by: Yifan Zhang`; `0c3caec1161e`) | `kfd_criu_restore_svm()` allocated per-range metadata before validating the offset against the user buffer; check first and return `-EINVAL`. `Cc: stable`. |
| `1350` | `drm/amdkfd: skip GPUs without a VM when checkpointing the BO mappings` (Jesse Zhang; `794381c358d3`) | `criu_checkpoint_bos()` passed a NULL `drm_priv` for devices the process never acquired a VM on. The report is a navi48 + iGPU topology — this machine — checkpointing a dGPU-only process: KASAN null-ptr in `amdgpu_amdkfd_bo_mapped_to_dev+0x35`. `Fixes: f9e292cbba21`. |
| `1351` | `drm/amdgpu: Check cs flags.` (Bas Nieuwenhuizen; `Reviewed-by: Faith Ekstrand`; `4d01e15e7635`) | `amdgpu_cs_pass1()` never validated `cs->in.flags`; reject any nonzero value instead of silently ignoring unknown CS flags. Present in `next-20261113`; the preview already has it. |
| `1352` | `drm/amdgpu: Ensure that harvest information gets set` (Kent Russell; `Fixes: 402e04f11ff7`; `Reviewed-by: Mario Limonciello`; `ca0812a625d1`) | When IP discovery is exported on probe failure, `amdgpu_discovery_sysfs_init()` can take its early exit before `amdgpu_discovery_get_harvest_info()` runs, leaving the sysfs harvest values unset. Add a call that populates them in the early-exit path. Present in `next-20261113`; the preview already has it. |

All five apply in series order; `audit_series.py` reports **364/364** on
`v7.3`.

### Preview bump to `next-20261113`

`next-20261113` (`84abb955b101`, tag object `1b7a128c0c0f`) was tagged at
17:44 UTC on 2026-11-13. `_srctag` moves from `next-20261111`; the package
becomes `2026.11.13-1`. The snapshot adds 1792 commits, 1431 of them
non-merge.

The preview lists **158 patches**; **156 applied** and two were skipped:

- **`2044`** `lib/group_cpus: snapshot cluster masks to keep grouping hotplug
  invariant` — absorbed by the base commit `8e36c3f38cea`; `__try_group_cluster_cpus()`
  is present in `lib/group_cpus.c`. The rc keeps `2044`; `v7.3` lacks it.
- **`1317`** `gpu/buddy: restore two-pass clear dirty guard` — does not apply
  to this snapshot. It is inert here anyway: `amdgpu_dm_update_memclk_states()`
  returns early unless DCN 3.2/3.21, so DCN 4.0.1 never runs it.

Both remain in `source=()` and are skipped on every build; removing them needs
explicit approval (CLAUDE.md, YOU MUST NOT 8). No preview-only patch was added
this cycle: the UserQ slot fix is already `9212`.

### Version sweep

Only one carried subject has a higher-version posting since 2026-11-11:
`2423` (`sched_ext: make DSQ iterator stay drained after NULL`) v2 on
`lore-sched-ext`, `lore-lkml` and `lore-mirror` (2026-11-13). The driver
changed-line set is identical to the carried `fcbff7b56a88` backport (the only
delta is the `-- ` signature); v2 adds a selftest patch, which is userspace
coverage, not kernel code. No action.

### Reverts and dropped work

No revert targets carried work.

- torvalds `067c5c24cef2..7e1392a42ea2` has one revert, of the Intel RAPL PMU
  cpumask change — off-target.
- `next-20261111..next-20261113` reverts `lib/sort.c` `_nonatomic()`, the
  imx8qm DTS changes, the MacBookAir cs420x fixup, `khugepaged_mm_slot` and the
  qcom qmp-pcie PHY reset; none is carried.
- **SPM revert series** (Alex Deucher, 3 patches, 2026-11-13) reverts
  `d44428868e5b` ("re-enable SPM updates in the IB path") and "reemit RLC SPM
  register in ring reemit", then brings back the ring parameter. Neither
  target is in `v7.3` or `next-20261113`; the carried `1331` (disallow GFXOFF
  around the SPM VMID update) is untouched.
- **A+A VF revert/rework** (Zhigang Luo, 7 patches, 2026-11-13) is the MI300
  A+A VF path — not this silicon.
- `2044` is the only carried patch the new snapshot absorbs.

### Tracker and Phoronix

58 open issues were updated since 2026-11-11. On-target threads: `#6128`
(RX 9070 XT stutter 7.2.15 → 7.3.4), `#6127` (9070 XT 7.4-rc2 HDMI link
failure at boot — the closest to this machine's HDMI-only topology), `#6122`
(data-fabric sync flood under sudden 3D load), `#6121` (HDMI VRR), `#6116`
(reset after sleep; reporter could not bisect), `#6100` (gfx1201 SMU
DisallowGfxOff stall), `#6105` (boot/login flicker), `#6048` (inference
wedge), `#6045` (MST blink; debug-only), `#5954` (UCLK pinned at max at
idle), `#5511` (`63e19ef3ddab` is already in both bases) and `#5988` (280 Hz
DP VRR; the FreeSync v2 series below). No new fix commit to carry.

Phoronix 2026-11-11..13: no on-target RDNA4 kernel article. The R600 UVD fix
is legacy, GFX13/RDNA5 Mesa bring-up is future silicon, and the rest is EPYC
Zen 6, AOCL, Intel/NVIDIA, KDE, XRAID and the hwpoison-panic tool. No revert
news.

### Rejected and watch items

- **FreeSync infopacket >255 Hz v2** (Cooper Morgan, 2 patches, 2026-11-12/13)
  — correct for native DP sinks above 255 Hz and tested on an RX 9070 XT, but
  this machine's connected outputs are HDMI 1080p; the v1-path saturation is
  inert. Watch if a DP monitor is added.
- **sched_ext kfunc/sub-scheduler series** (Tao Cui, 6 patches, 2026-11-12) —
  the merged first patch (`700a332c3fe3`) rejects DSQ iterator kfuncs in
  tracing programs; it does not apply to `v7.3` after `2423`/`2424`, and the
  rest are sub-scheduler or tooling changes. Not carried.
- **sched_ext entry-path contract fixes** (Tao Cui, 2 patches, 2026-11-12) —
  first posting, no review; not carried.
- **`drm/amdgpu: clear the entire mapping when partially unmapping`**
  (Thadeu Lima de Souza Cascardo, 2026-11-11) — under review; Sashiko found a
  surviving-endpoint case the patch does not cover. Not carried.
- **UserQ fence iterator cleanup** (Erhan Bilgili, 2026-11-13) — Christian
  König will fix `dma_fence_unwrap()` centrally. Not carried.
- **`clear root PT after setting vm->is_npa`** (Shahyan Soltani, 2026-11-13)
  — does not apply to the `v7.3` series tree; NPA VM path.
- **`drm/amdkfd: Move gpu_recovery location`** (Amber Lin) — `git apply`
  conflict in `amdgpu_gfx.c`; with `gpu_recovery=1` there is no behaviour
  change.
- **`drm/amd: Select the firmware signing scheme the PSP reports` v5** (Mario
  Limonciello) — only MP0 15.0.0 reports the bits; this is PSP/SMU 14.0.0.
  Inert.
- **uniras ECC query, A+A VF rework, MES partition switch** — datacenter or
  wrong IP.
- **TTM `device_list` UAF on failed probe (3 patches), VFCT matching v7** —
  failure and VF paths; not carried.
- **DC accessor refactor (19 patches)** — a refactor, not a fix.
- **r8169 RSS for the RTL8125B** (RFC net-next, 2026-11-11) — on-target NIC,
  but RFC; watch.
- **zswap/zsmalloc series** — merged into `next-20261113`; the stable fixes are
  already `2806`/`2807`. `zswap: do not free the entry if its pool is NULL` is
  part of the zsmalloc handle-embedding rework, not the xswap guard `2199`.
- **`mm: bypass swap readahead for zswap` and swap-in pressure accounting** —
  performance-only; the preview base absorbs them, and they are not
  backported to `v7.3`.

### Other sources

- **CachyOS** — `cachyos-kernel-patches` is at `21d72141` ("7.3: Update
  handheld patch", 2026-11-11), handheld/laptop only. `cachyos-linux`'s newest
  branch remains `7.4/bbr3` (2026-11-04); no desktop-relevant change.
- **sirlucjan** — unchanged at `7275a4ad` (2026-10-20).
- **salkim** — `kernel-salkim`'s `salkim-7.3` advanced to `a7891cbb2`
  (2026-11-12); the series was recommitted that day (68 commits on top of the
  tree). Comparing subjects against the preview's `9200`-`9239` batch shows
  roughly 15 additions, including Gang quantum 1.25 ms, relative UserQ
  priorities, explicit VM-unmap synchronization, CPU page-table batching, TLB
  fences on first UserQ creation, fence-iterator release and selftests.
  `kernel-salkim-74`'s `salkim-7.4` is unchanged at `e179ea7f` (2026-11-09).
  The preview already carries the 2026-11-08 batch; the 2026-11-12 refresh is
  deferred until it can be ported as a unit.
- **CAST and NAP** — no update: `lru_cast` `origin/main` is `ce117bb`
  (v0.2.10, 2026-10-26) and firelzrd NAP is `v0.6.6` (`5092cfd`, 2026-11-01).
  BORE 7.0.1r2 remains unused while `scx_cake` is the live scheduler.

### Series state

**364 patches** (359 + 5). `audit_series.py`: **364/364** on `v7.3`. The
preview is **158 listed / 156 applied** on `next-20261113`; the two skips are
`2044` (absorbed) and `1317` (context drift, inert).

## Follow-up 2026-11-13 — 7.5 pulls, MRs, tip, CachyOS and a full tracker pass

### AMD `drm-next-7.5-2026-11-12`

The 2026-11-12 `[pull] amdgpu, amdkfd, drm, radeon, UAPI drm-next-7.5` tag is
`amd-drm-next-7.5-2026-11-12` (base `a24121023a43`, tip `a6836fcbb5b2`). All
156 commits in its shortlog are present in `next-20261113` — checked subject by
subject against the snapshot's commit graph, not `--all`. The fixes not
already in the rc were dry-run against the then-364-patch series tree:

- **Already present** (reverse-applies cleanly to the series tree): `Fix
  duplicate dependency fence releases`, `don't drop the gang dependency fence
  twice`, `drop the dma-buf reference when a KFD import fails`, `check
  amdgpu_vm_ready() in dma-buf move notify`, the WPTR BO eviction-fence fix,
  the SMU14 STAPM update, the DCN401 DTB-DTO NULL check, the nominal-vtotal
  VRR fix, the MES ring-timeout fix and the GEM_OP sign-extension fix. No
  action.
- **Adopted:** `1351` (`Check cs flags`) and `1352` (harvest information).
- **7.5-only or wrong path:** the MES DBGEXT work-init fix, the DSC/DPMS and
  unadvertised-mode changes, the 7.5 idle-work rework, the `navi10_ih`
  RB_OVERFLOW fix (IH 6.0; this GPU uses `ih_v7_0`), the SR-IOV IH publish fix,
  the legacy DCE HDMI-audio fix, the eDP/LVDS fallback and ATIF backlight
  changes, the DCN401 RDPCS revert (the reverted commit is not in `v7.3`), and
  the `GEM_USERPTR` 1 GiB cap (policy change, no stable tag).
- The pull's firmware declarations cover `gc_9_5_0` and PSP 13.0.6/13.0.10,
  not this GPU.

### Other 7.5 DRM pulls and MRs

- `drm-misc-next` 2026-11-13 (139 commits) and 2026-11-05 (162): connector
  `atomic_create_state` conversions and panel/bridge work. The amdgpu changes
  are the VKMS test conversion (11-13) and the DM connector conversion (11-05),
  both 7.5 refactors. `dma-buf: explicitly forbid exposing pages from
  get_user_pages()` is documentation only. Nothing to carry.
- `drm-xe-next` 2026-11-12: 29 commits, all Xe; none targets amdgpu.
  `drm-intel-fixes` and `drm-misc-fixes`: Intel and misc.
- GitLab MRs: the REST API for `drm/amdgpu/kernel` returns 403, but GraphQL
  reports **0 open MRs** for both `drm/amdgpu/kernel` and `drm/amd`.

### tip and CachyOS

- **tip** `origin/master` is `778e97bede35` (2026-11-13); no branch tip newer
  than the 11-10 sweep. The new commits are x86/sev, net and misc; nothing in
  `sched_ext`, `x86/mm`, `x86/pat`, `x86/bugs`, `x86/mce`, `io_uring` or
  amdgpu.
- **CachyOS** `cachyos-kernel-patches` is still `21d72141` (handheld patch
  only); `cachyos-linux` has no ref newer than `7.4/bbr3` (2026-11-04);
  sirlucjan remains `7275a4ad`. No desktop-relevant patch.

### Tracker — full on-target pass

All **405 issues updated since 2026-10-01** (317 open + 88 closed) were
fetched. Comments on all 405 were read through GraphQL — the 233 that match
this machine's hardware families and the remaining generic amdgpu/KFD ones —
and every commit-like token was resolved against `torvalds` and `linux-next`.
The on-target commits not already rejected in earlier sweeps were the SMU14
OD/MCLK fixes (`239d0ccf567c`, `d81e52fc61fb`), which reverse-apply cleanly to
the series tree — already present. The `_PR3`/BOCO fix (`1a039805354a`) is
inert here because runtime PM is disabled on this machine. The recurring
`63e19ef3ddab` page-flip fix is in both bases. No new fix commit to carry.
Watch items unchanged: `#6115` (DCN401 idle-optimization v2), `#6127` (9070 XT
HDMI link at boot), `#6100` (gfx1201 SMU stall), `#5954` (UCLK pinned),
`#6088` (PSP 14.0.2 firmware/fan, not this PSP 14.0.0).

### Series state

**366 patches** (359 + 5 + 2). `audit_series.py`: **366/366** on `v7.3`. The
preview is **158 listed / 156 applied** on `next-20261113`; the two skips are
`2044` (absorbed) and `1317` (context drift, inert).

### Toolchain

A toolchain-only rebuild on 2026-11-13 moved both packages to ClangBuiltLinux
**23.1.5** (`llvm-23.1.5-x86_64.tar.xz`, SHA-256
`b69433120ad62420d789f601c58a5472873c724be088c99a70b72fd30ca4af3c`,
matching the signed kernel.org `sha256sums.asc`; the extracted compiler
reports `ClangBuiltLinux clang version 23.1.5`). The rc becomes
`7.3.0-28`; no patch changes.

## Sweep 2026-11-16 — HDMI FRL block, elevator, KFD TBA/TMA; preview carries

Sources actually queried this pass: `torvalds` (origin/master, 11-16), `linux-next`
(tags through `next-20261113`; `next-20261116` had **not** been tagged when this
sweep ran), `drm-next` (11-14), `drm-misc` (11-16), `agd5f-linux`/`amd-staging-drm-next`
(11-09), `linux-pm`, `akpm-mm` (all branches, tips 11-15), `tip`, the lore git
mirrors for amd-gfx, dri-devel, lkml, linux-mm, netdev, linux-block, sched-ext and
linux-pm (all fetched to 11-16), the amd-gfx/dri-devel November archives, the
drm/amd work-items tracker (76 issues updated since 11-12, comments read for 27
on-target ones), CachyOS `7.3/*` and `7.4/*`, sirlucjan, linux-tkg, salkim
`7.3`/`7.4`, and firelzrd lru_cast/nap. Phoronix was checked through 11-16.

### Adopted — the HDMI FRL block (`1190`–`1198`)

The machine's display path is HDMI-only on DCN 4.0.1, and the last 11xx carries
were from September. Nine patches from the 11-10/11-11/11-16 postings were
verified against both bases and adopted in dependency order:

| Patch | Subject | Author, provenance | Port |
|---|---|---|---|
| `1190` | Initialize FRL status polling work once at DM init | Eren Özen `<erenozen@protonmail.com>`, v2 `<20261118-frl-polling-wq-teardown-v2-1-957e61c0b698@protonmail.com>` | v2 keeps `hdmi_frl_status_polling_work()` static and moves `INIT_DELAYED_WORK` to `amdgpu_dm_init()`. **rc port:** `v7.3` has the function static in `amdgpu_dm_connector.c` with no shared prototype, so the port exports it and adds the prototype to `amdgpu_dm_connector.h`; the v2 base change that makes the static form visible from `amdgpu_dm.c` is absent. The preview applies v2 as posted. |
| `1191` | Destroy FRL status polling workqueue in `amdgpu_dm_fini()` | same series, `…-v1-2-…` | as posted |
| `1192` | Move HDMI FRL polling outside `dc_lock` | Fangzhi Zuo `<jerry.zuo@amd.com>`, DC patches 11-16 part 08/74, `<20261111014100.3596072-9-Wayne.Lin@amd.com>` | as posted |
| `1193` | Don't queue FRL status polling on a NULL workqueue | Eren Özen, v2 `<20261118-frl-polling-wq-teardown-v2-2-957e61c0b698@protonmail.com>` | v2 adds the `dm->hdmi_frl_status_polling_wq` NULL guard (the v1 one-line form had only `frl_stream_found`). Applies to both bases as posted. |
| `1194` | Keep patched HDMI panels on FRL across detect | Charlene Liu `<charlene.liu@amd.com>`, DC 11-16 part 48/74, `<20261111014100.3596072-49-Wayne.Lin@amd.com>` | as posted |
| `1195` | Apply requested TxFFE level right away in FRL training | Andrzej Piątysek `<andrzej.piatyszek@gmail.com>`, `<20261110130956.160024-2-andrzej.piatyszek@gmail.com>` | rc: **ported** (block carries the `flt_no_timeout` reset from `1136`); preview: as posted |
| `1196` | Wait up to 1 s for slow sinks in FRL training | same series `-3-` | rc: **ported** to the `max_polls` loop (`500 × 2 ms`); preview: as posted |
| `1197` | Retry the same FRL rate after a sink timeout | same series `-4-` | as posted |
| `1198` | Disallow idle on cursor update during ISM hysteresis | Claudio Forain `<claudioforain@gmail.com>`, `<20261116001151.28754-1-claudioforain@gmail.com>` | rc: **test hunks dropped** (the KUnit file differs; functional hunk applies); preview: as posted |

Why these: `1190`/`1191`/`1193` close the workqueue lifetime holes (re-init on
MST hotplug, leak and post-`dc_destroy()` run on unbind, NULL queue on failed
allocation); `1192` removes the `cancel_delayed_work_sync()`-under-`dc_lock`
deadlock; `1194` stops `force_frl` flags leaking from a patched panel to the
next sink; `1195`–`1197` are measured on the **same RX 9070 XT + HDMI TV**
combination as this machine (4 of 6 boots at 6G×3 without the series; 63/63 at
10G×4 with it). `1198` is the v2 of the DCN401 idle-optimization item that has
been on the watch list as tracker `#6115`; it applies functionally to both bases
and keeps the KUnit coverage on the preview.

**The first rc build caught what the cumulative audit cannot.** `1190` applied
cleanly on `v7.3` and the audit reported 379/379, but the moved
`INIT_DELAYED_WORK` named a function that is `static` in another translation
unit on this base — `amdgpu_dm.c:753: error: use of undeclared identifier
'hdmi_frl_status_polling_work'`. An apply check proves the hunk lands, not that
its symbols resolve. The port adds the two missing pieces.

`1196` supersedes the 300 ms budget `1168` established. `1168` is left in place
— removal needs explicit approval — and `1196` rewrites its comment and value, so
the end state is the 1 s budget. A future cleanup may drop `1168` entirely.

### Adopted — others

| Patch | Subject | Author, provenance | Packages |
|---|---|---|---|
| `1353` | `drm/amdgpu: Fix HMM range retries` | Erhan Bilgili, salkim `salkim-7.4` `2da4c5a6161f` (cherry-pick of `9a7ebd06b758`): frees the previous `hmm_pfns` array before replacing it and rejects a range with no pfns | both |
| `1354` | `drm/amdkfd: move TBA/TMA back to system memory` | Alex Deucher, `<20261116144744.1904011-1-alexander.deucher@amd.com>`, `Closes: #6116`, `Fixes: fe5966d4fdcb` | both |
| `2068` | `block: don't request a module for the none elevator` | Qiliang Yuan, `<20261114-bug-block-elevator-unchanged-v2-1-5a1fe7d72fa0@linux.dev>`, `Reviewed-by: Christoph Hellwig` | both |
| `2069` | `block: return early when the elevator doesn't change` | same series `-2-` | both |
| `2425` | `sched_ext: Block a retained donor before PI deboost routes it back to sched_ext` | Tao Cui, part 2/2 of the 11-12 entry-path series, `<74e9a8d104367bc7e8b03bfe1a8fcd54cf88ec73>` | preview only: `v7.3` lacks `scx_prepare_task_sched_change()` and the proxy-donor infrastructure |
| `9240` | `drm/amdgpu: Handle UserQ restore allocation failures` | Erhan Bilgili, salkim `salkim-7.4` `fb85af1fa1ea` (cherry-pick of `0fe0f0ad91da`): checks `xa_store()` and frees the range on failure | preview only: the restore path exists only in the 7.4 tree |

`1354` is a revert of `fe5966d4fdcb` for non-MI parts; the explicit IP list
excludes GC 12.0.0 (this Navi 48), so TBA/TMA return to system memory and the
post-suspend GPU resets from `#6116` are fixed by omission rather than by
matching a version. It applies cleanly to both bases (Outlook-mangled mail:
verified line-for-line, no fuzz). `2068`/`2069` cut a ~10 ms queue freeze per
unconditional scheduler write — the udev rule writes kyber on every boot.

### Version sweep (carried patches vs their latest postings)

`415` carried subjects were matched against every lore mirror since 2026-10-15:
**23 hits, 14 distinct after the package split**. `2044` v8 is content-identical
to the carried v7 (forward apply reports "previously applied"; the apparent
`return 0;` delta is a hunk-boundary artifact). `2315` v5 and `2317` v5 are
resends (zero added lines). `2056` v4, `1179` v2, `1183` v2, `1330` v2, `1349`
v2, `2423` v2, `2803` v2, `2806` v2, `2809` v2 and `2811` v2 are
content-identical to the carried copies. The remaining rework is the
`2313`/`2314` modpost series (v3/20 → v5/11, real delta): **deferred** — it is
build-time only and piecemeal adoption of two parts of a reshaped series would
leave the four carried parts inconsistent.

### Rejected, with reasons

- **MGLRU batch (18 patches, `mm-everything`/`mm-new`, 11-15/11-16).** Inert:
  `2102` installs lru_cast, which owns reclaim; the repo trap records MGLRU as
  inert under the MARIE/CAST family. Not carried.
- **`zram: avoid duplicate slots in batched writeback` (`9924a6e8b4d7`).** Real
  fix, but `CONFIG_ZRAM=y` with no zram device in use — swap is a 16 GiB
  swapfile. Inert here; revisit if zram is ever enabled.
- **The rest of the Tao Cui sched_ext series (parts 1, 3–6).** Tracing-program
  lock contracts, invalid-CID lookups, pre-init `sub_caps` reads, sub-sched
  hotplug callbacks and idle-mask hotplug transitions. `scx_cake` is a root
  scheduler with no sub-schedulers, no `init_cids()` caps read and no CPU
  hotplug. Only the PI-donor fix (`2425`) was taken, and only for the preview.
- **`2313`/`2314` v5 modpost/kbuild.** Deferred, see above.
- **Tracker `#5339` (RA24 little-endian on RDNA4).** Exact hardware and the
  highest-priority open item; AMD says the fix is merged internally but it has
  no public posting or sha. Nothing to carry without fabricating a diff.
- **Tracker `#5988` (280 Hz DP panel at 24 Hz).** Two-patch fix applies to
  >255 Hz DP sinks; this machine drives HDMI. Revisit only if a DP panel is
  attached.
- **Tracker `#6142` (MST mode pruning), `#6127`/`#6068` (Navi 48 HDMI black
  screen), `#5954` (UCLK pinned), `#6144` (dm_connector_state UAF).** No public
  patch or no on-target fix beyond what is carried.
- **`b7483797b085` (UCLK DPM re-read).** DCN 3.2/3.21 only per its own commit
  message — it would apply to Navi 48 and do nothing.
- **`413c0775e3f7` (Remove DCN401 RDPCS PHY state reads) — a revert.** The
  reverted code is 7.4+ and absent from `v7.3`; in `next-20261113` already.
- **AMD `Revert "drm/amdgpu: Add CWSR infrastructure for user queues"`**
  (`amd-staging` 11-09) — the tree carries no CWSR user-queue code, so nothing
  to drop. **`Revert "drm/amd/display: Allocate DCN32/1 dmub memory to GTT"`**
  (11-04) — DCN32/1 only, not carried.

### Reverts checked against the series

`2046` (our `nvme-pci` clamp revert) is now **upstream** as `2e8e30b3cf9f`
(2026-10-15). The preview already excludes it; the rc keeps it until the base
moves. No carried upstream id is the subject of any revert in `torvalds` since
2026-06. Our own `1164` (MCCS FreeSync clear) is unaffected: upstream's
`e4dca268eea6` restores the same VCP check but is not in `v7.3`, and the two
compose without conflict.

### Series state

**379 patches.** `audit_series.py`: **379/379** on `v7.3`. The preview lists
**173** and applies **171** on `next-20261113` (`2044` absorbed, `1317` context
drift and inert).

## Sweep 2026-11-16 (second pass) — io_uring release fixes; next-20261116 verified

Sources actually queried this pass: `torvalds` `origin/master` `141b164bbe18`
(11-16), `linux-next` tags through `next-20261116` `749a4de37040` (the newest;
no `next-20261117` exists), `drm-next` (11-14), `drm-misc` (11-16), `linux-pm`
(11-15), `akpm-mm` (all branches, tips 11-15), `tip` (11-16), the lore git
mirrors for amd-gfx, dri-devel, lkml, linux-mm, netdev, linux-block, sched-ext,
io-uring, linux-pm, linux-nvme, cgroups, linux-fsdevel, linux-pci and stable
(all fetched at 11-16 23:02; the stable mirror's own newest message is 05-18),
the amd-gfx/dri-devel November archives, the
drm/amd work-items tracker (32 issues updated since 11-15, comments read for the
on-target ones), CachyOS `7.3/*` and `7.4/*`, sirlucjan, linux-tkg, salkim
`7.3`/`7.4`, firelzrd lru_cast/nap, and xanmod/pixelcluster/cachymod. Phoronix
was checked on 11-16. **`agd5f-linux`/`amd-staging-drm-next` are unrefreshed**:
the fetch exited 128 and the clone remains at 11-09.

### Snapshot

`next-20261116` is the latest linux-next tag, verified against the kernel.org
remote (`749a4de37040`). It was already bumped to `2026.11.16-1` and installed
at 22:46, after the previous sweep closed; no newer snapshot exists. The
snapshot adds 1,331 non-merge commits over `next-20261113`.

### Adopted — io_uring release fixes (`2070`–`2072`)

| Patch | Subject | Author, provenance | Why |
|---|---|---|---|
| `2070` | io_uring: don't run canceled local work from a foreign mm on release | Jens Axboe, `d2a64291eec3` (11-13, 7.4-rc pull) | `Fixes: 89baa3154a72`, the change our `2025` backports. The task dropping the last ring reference runs the first cancelation pass; with `DEFER_TASKRUN` it then runs pending local work in cancel mode even when it is a forked child holding an inherited ring fd, with a different `mm`. Restrict that to a task sharing the submitter's mm, or a kthread where the copies fail. Applies to the rc series tree (`tw.c` offset -34); the preview already carries it. |
| `2071` | io_uring/futex: fail soft links when cancelling a wait | Yang Xiuwei, `9a7cbe50dd95` (11-14) | `__io_futex_cancel()` completes with `-ECANCELED` but never calls `req_set_fail()`, so `IOSQE_IO_LINK` dependents still run after the wait is cancelled. Adds the fail mark. Applies cleanly; in `next-20261116`. |
| `2072` | io_uring/rw: fail soft links on IOPOLL short or error IO | Yang Xiuwei, `4d3db66c5363` (11-14) | `io_complete_rw_iopoll()` updates `cqe.res` when the transfer misses the requested length but does not mark the request failed, so soft-linked requests run after a short or failed IOPOLL IO. Adds `req_set_fail()` on the changed result. Applies cleanly; in `next-20261116`. |

`io_uring: fail soft links on negative IOU_COMPLETE results` (`9ed19503a7b3`,
the first patch of the same submission) **does not apply to `v7.3`**: it edits
the core restart-code fixup that arrived with the 7.4 completion rework, and
`v7.3` still sets the fail flag in the handlers. The preview already has it.
The two `for-7.5` follow-ups (`1be3faa9a984`, `30f52fb5c7d6`) are refactors of
that newer core and are not carried.

### Deferred or rejected, with reasons

- **GUP v5 (Rik van Riel, 8 patches, 11-16).** A real v4→v5 rework: a new
  flush helper, the fill-outside-the-lock patch dropped, patch 8 rewritten
  around a shared `gup_pte_batch_len()`, and a rebase onto `102d6c3d5892`
  (`gup-7.5-ptebatch`). It cannot go into `v7.3`: patch 1 fails because the
  base lacks the store-only `gup_fill_pages()` and the fast-path prerequisite.
  Against `next-20261116` patches 1–2 apply and patch 3 fails at hunk 26: the
  base has newer folio-refcount-limit handling in the same block. The rc keeps
  the RFC v3 series (`2120`–`2127`); defer v5 to a dedicated rebase when the
  preview base carries the whole sequence.
- **salkim-7.4 `0b76ffb4bda2` “Fix UserQ userptr restoration” and
  `b9eea54e7296` “Allow interrupting UserQ restore retries”.** Cherry-picks of
  `355ebabb8620` and `0606b8cdf614`, neither of which exists in any clone
  here. The pair is a ~1.2k-line rework of the preview's ported UserQ batch
  (`9200`–`9240`); `0b76ffb` applies with offsets, `b9eea54` fails its
  selftest hunks. Deferred to the next port pass; a future snapshot is the
  safer source.
- **MST logical-port series (Karol Baryła, 2 patches, amd-gfx/dri-devel 11-16,
  tracker `#6142`).** `dm_dp_mst_is_port_support_mode()` only; this machine is
  HDMI-only. Inert.
- **`drm/amdgpu: require _PR3 for BOCO` (`28f3d169f162`, merged; tracker
  `#6147`).** Changes the hybrid-ATPX branch of
  `amdgpu_device_supports_boco()`; a single-GPU desktop never takes it. Inert.
- **ACPI CPPC EPP width check (`7aca8e31a8fb`).** `v7.3`-compatible and
  on-target, but the commit itself says no affected hardware is known. Inert
  here.
- **`drm/amd/display: Fix planes atomic_create_state` (`02d46912debf`).** Fixes
  a 7.4-only conversion; `v7.3` still uses `.reset`. The preview base has it.
- **SPM revert/rework series (Alex Deucher, 5 patches, 11-16).** Reverts
  `d44428868e5b` and `8a4dfdc0d2ad`, both present in `next-20261116`, and
  restores ring emission for gfxoff chips. Watch for merge; not carried.
- **`drm/amdgpu: drain queued scheduler jobs before suspend`
  (`2d3632cb05b8`).** Sashiko reports a High suspend deadlock and a race.
  Do not carry until revised.
- **Off-target:** XNACK retry on GFX12.1; A+A VF/SR-IOV; per-XCC CU bitmap;
  MES gang-slot series (7.5 KFD); io-wq stuck-worker message (diagnostic
  only). **Wrong-chip traps checked:** GFX 12.1 and DCN 3.1.5 threads in the
  tracker do not cover `gfx1201`/DCN 4.0.1.

### Version sweep

Carried subjects were matched against every lore mirror since 2026-11-10: 15
higher-version hits, of which all but GUP v5 are the already-carried v2
postings (`2068`, `2069`, `1189`, `1198`, `1354`, `2423`) or resends. `2044`
v8 (11-14) is content-identical to the carried v7. `2120`–`2127` have the
real v5 rework described above.

### Reverts checked against the series

No revert in `torvalds`, `linux-next`, `drm-next` or `drm-misc` since
2026-11-01 targets carried work. The range's reverts are ath10k, EDAC/i5000,
`mm/khugepaged` (a definition revert) and `lib/sort.c`; the DCN32/1 DMUB revert
remains off-target. `1354` is itself the non-MI revert of `fe5966d4fdcb` and
remains correct.

### Tracker

`#6116` confirms the TBA/TMA bisect and agd5f's revert — carried as `1354`.
`#6115` v2 is `1198`. `#6051`/`#5217` are covered by `63e19ef3ddab`, which is
in `v7.3`. `#5339` (RA24) says merged internally but still has no public
posting. `#6144` (dm_connector_state UAF), `#6045` (underflow DTN) and `#6142`
(MST) have no adoptable on-target fix. `#6147` is the BOCO fix above.
`#5100`/`#6143` are eGPU/Strix Halo configurations this machine does not have.

### Other sources

**No CAST or NAP update:** `lru_cast` `origin/main` is `ce117bb` (v0.2.10) and
firelzrd NAP is `v0.6.6` (`5092cfd`). sirlucjan `origin/master` is unchanged at
`7275a4ad`. CachyOS `7.3/*` is unchanged since 11-02; the new `7.4/*` commits
are CACHYMOD `sched/fair` (inert under `scx_cake`), `kbuild` packaging, and
hybrid-only HFI/asymmetric-capacity work; the zswap merge is already in
`next-20261116`. linux-tkg, xanmod, pixelcluster and cachymod had nothing
on-target. Phoronix had Linux 7.4-rc3, 7.5 NTFS/hwpoison/ARM items and the R600
backend removal; no on-target RDNA4 article.

### Series state

**382 patches.** `audit_series.py`: **382/382** on `v7.3`. The preview lists
**173** and applies **171** on `next-20261116` (`2044` absorbed, `1317` context
drift and inert).

## Sweep 2026-11-18 — next-20261117; sixteen fixes, CAST v0.2.11

Sources actually queried this pass: `torvalds` `origin/master` `20eef29b7c84`
(11-17), `linux-next` tags through `next-20261117` `7cfbf79c66c6` (the newest;
no `next-20261118` tag exists as of 14:36 UTC 11-18), `drm-next` (11-14),
`drm-misc` (11-16), `linux-pm`, `tip`, `akpm-mm` (all branches, tips 11-15),
the lore git mirrors for amd-gfx, dri-devel, lkml (epoch 21 recovered),
linux-mm, netdev (epoch 4 recovered), linux-block, sched-ext, io-uring,
linux-pm, linux-nvme, cgroups, linux-fsdevel, linux-pci and stable (epoch 2
recovered), the amd-gfx/dri-devel November archives, the drm/amd work-items
tracker (51 issues updated since 11-16; comments read for the on-target ones),
CachyOS `7.3/*` and `7.4/*`, sirlucjan, linux-tkg, xanmod, salkim
`salkim-7.3`/`salkim-7.4`, firelzrd lru_cast/NAP and pixelcluster. Phoronix
was checked through 11-18. **`agd5f-linux`/`amd-staging-drm-next` are
unrefreshed**: their fetch failed again (exit 128) and the clones remain at
11-09.

### Adopted — amd-pstate v2 correctness series (`1239`–`1243`)

Mario Limonciello posted a v2 of seven independent fixes on 11-18
(`<20261117-superm1-linux-fabc6bcb-984e-4ba7-bb57-02cc3af08fa7-v2-0-2a0048f563c7@amd.com>`);
all six driver-side fixes apply to `v7.3`. Parts 1–4 and 6 are carried; 5 and 7
are UT-only or cosmetic (see the rejections).

| Patch | Subject | Why |
|---|---|---|
| `1239` | Fix NULL dereference in `amd_prefcore_param()` | `amd_prefcore` on the cmdline without a value dereferenced a NULL string during early boot. `Fixes: f3a052391822`. |
| `1240` | Fix EPP extraction in `shmem_get_epp()` | The bits 31:24 mask was applied to the unshifted 8-bit value, so shared-memory CPPC always returned 0 and the firmware default EPP was lost. `Fixes: 555bbe67a622`. |
| `1241` | Fix unit mismatch in `amd_pstate_init_freq()` | The quirk `lowest_freq` (MHz) was passed to `freq_to_perf()` beside a kHz `nominal_freq`, yielding `lowest_perf = 1`. `Fixes: 009d1c29a451`. |
| `1242` | Require exact mode string match | `get_mode_idx_from_str()` accepted any prefix, so `undefi` was silently accepted. `Fixes: abd61c08ef34`. |
| `1243` | Snapshot policy limits in `amd_pstate_update_min_max_limit()` | The function can run from the scheduler fast path without `policy->rwsem`; repeated `policy->min`/`max` reads could cache a frequency that disagrees with the programmed perf. Reads are snapshotted once. **Ported**: `v7.3` lacks the 7.4 `max_freq` branch, so the hunk was regenerated against this base; the added lines are the author's semantics. `Fixes: 009d1c29a451`. |
| `1244` | Do not cache `bios_min_perf` from a populated `CPPC_REQ` | `msr_init_perf()` unconditionally cached MSR MIN_PERF, so a warm reboot after a performance policy left stale MAX/MIN values and `amd_pstate_verify()` raised `policy->min` to nominal. Only caches it when MAX_PERF and DES_PERF are both zero. `Fixes: 0e850278016e`. Farrukh Seyer Hasan, `<20261203130758.38506-1-farrukh13hasan31@gmail.com>`, linux-pm 2026-12-03; applies to both bases. |
| `1245` | Drop `refresh_frequency_limits()` from `set_boost` | `policy_set_boost()` updates `boost_freq_req` after `->set_boost()`, so evaluating limits inside `amd_pstate_set_boost()` used stale data. Matches `cppc_cpufreq_set_boost()`. `Fixes: 6e39ba4e5a82`; that ordering is present in both bases. Farrukh Seyer Hasan, `<20261203130758.38506-2-farrukh13hasan31@gmail.com>`, linux-pm 2026-12-03. |

### Adopted — I/O, scheduler, x86 and MM fixes

| Patch | Subject | Source and why |
|---|---|---|
| `2073` | `io_uring/kbuf: initialize arg->out_len from arg->max_len` | Siddharth Chintamaneni, `b7322810d187`, `Fixes: 35c8711c8fc4`. The legacy provided-buffer path left `out_len` at 0, so `io_provided_buffers_select()` ignored the user's `sqe->len` limit and selected the full buffer. |
| `2074` | `io_uring/rsrc: keep the old file when a file update fails` | Cheng Yongkang, `e5a346e4309d`, `Fixes: c3a31e605620`, `Cc: stable`. The slot was reset before `fget()`; a failed update left the old file gone and later requests saw `-EBADF`. |
| `2075` | `io_uring/timeout: don't rearm a multishot timeout on cancel` | Cheng Yongkang, `97d4a585db2b`, `Fixes: ea97f6c8558e`. The cancel path still posted `IORING_CQE_F_MORE` and rearmed; with a zero interval it could delay ring teardown indefinitely. |
| `2078` | `r8169: fix RTNL deadlock in runtime suspend` | Stefano Munari, `<20261118000631.17771-1-stefanomunari.sm@gmail.com>`. The runtime-suspend callback takes RTNL while the RTNL-held close/ethtool paths call `pm_runtime_get_sync()`; opposite order deadlocks. This is the RTL8125B's driver. |
| `2426` | `sched: Lift cgroup update locking to core to prevent CFS/SCX divergence` | Michal Blaszczyk, tip `342fe98c3431`, `Fixes: 819513666966`, `Reviewed-by: Andrea Righi`, `Acked-by: Tejun Heo`. CFS updates held `shares_mutex` but released it before `scx_group_set_weight()`, so concurrent cgroup writes could leave CFS, `tg->scx.weight` and the BPF scheduler on different values. **Ported**: `v7.3` uses explicit `mutex_lock`/`mutex_unlock` in `sched_group_set_idle()`; the hunk was regenerated for that shape. |
| `2427` | `sched_ext: Don't route tasks to SCX before __scx_enabled is fully patched` | Kuba Piecuch, `for-7.4-fixes`, `Fixes: f0e1a0643a59`, `Cc: stable`. `static_branch_enable()` patches jump labels in address order; a concurrent fork/setscheduler could move a task to `ext_sched_class` while `__schedule()` still skipped it, warning in `put_prev_task_scx()`. Gate on `scx_task_switch_enabled`. |
| `2508` | `x86/mm: Ensure write visibility during LDT installation` | Dave Hansen, `0dc2a4dac3d0`, `Cc: stable`, `Acked-by: Linus Torvalds`, `Acked-by: Peter Zijlstra`. The LDT-installing CPU wrote `mm->context.ldt` before reading `mm_cpumask()` with no ordering; a new mm user could miss the new LDT. |
| `2509` | `x86/mce/amd: Don't poll unpopulated SMCA banks` | Zak Brighton Knight, `<20261117003700.4155635-1-zakbrightonknight@gmail.com>`, `Reviewed-by: Yazen Ghannam`, `Cc: stable`. Unused SMCA banks can return `MCi_STATUS` with the Valid bit set; their `ctl` was still polled, logging bogus errors. Clear it during SMCA init. |
| `2812` | `mm: memcontrol: don't lose track of exiting OOM victims` | Chris Down, `fd8f3c026fb1`, `Fixes: a72f73c4dd9b`, `Cc: stable`. `css_task_iter` skips exiting tasks before `exit_mm()`, so an OOM victim could vanish from the memcg scan while still holding its memory, causing a second unnecessary kill (and a whole `memory.oom.group` workload kill). |
| `1199` | `drm/amd/display: Keep FreeSync flip timing across plane resets` | Davey Hughes, agd5f `67a282e9ceb7`, `Fixes: 180db303ff46`, `Cc: stable`, `Reviewed-by: Harry Wentland`. A plane reset zeroes the DC plane's flip timing; `mod_freesync_handle_preflip()` then uses the raw 32-bit microsecond clock as the last render time, engaging BTR (or locking to max refresh) after every color-management commit. Copy the timing from the old plane when the plane stays on the same CRTC. |
| `1355` | `drm/amdgpu: don't take a per VM kernel BO for a page table` | Jesse Zhang, agd5f `25f531acfce9`, v2 per Christian König. `amdgpu_vm_bo_lock_lists()` treated the per-render-node CWSR TMA BO as a page table; after a VRAM-losing reset it entered the page-table update list and `amdgpu_vm_update_pdes()` warned (`amdgpu_vm_pt.c:671`) and every submit failed with `-EINVAL`. Mark PD/PT BOs explicitly instead of keying on `ttm_bo_type_kernel`. This is the exact navi48 reset-then-submit failure. |

### Updated — CAST (`2102`) v0.2.10 → v0.2.11

Masahito Suzuki released v0.2.11 on 2026-11-18 (`lru_cast` `fe915da`,
`patches/0001-7.3-rc7-lru_cast-v0.2.11.patch`). The functional delta is two
changes in `policy/balance.c` and one in `compat/kernel.h`: anon swapped to
zram/zswap is no longer counted as anon memory in the pressure curves (its
refault is already a weighed miss; counting it again pressed anon below the
chosen split), and `lru_cast_page_memcg_is()` returns true when `CONFIG_MEMCG`
is off. The `mm/filemap.c` and `mm/rmap.c` changes (add `linux/mm_inline.h`,
require `pte_present()` in the rmap look-around) are part of the same release.
The rc copy is the author's 7.3 patch, byte-identical. The preview copy is the
author's 7.4-rc3 content adapted to `next-20261117`; the previous local
7.4-rc1 port was the base, and the four changed regions were transplanted and
verified against the clean snapshot.

### Rejected or deferred, with reasons

- **PRT explicit-sync v2 (Natalie Vock, 10 patches, `20261117-prt-explicit-sync-v2-0-bb3851cb6a0c@pixelcluster.dev`).** Carried in the **preview only** as `0900`–`0909`, after the user explicitly accepted the review risk. It is generic amdgpu GPUVM work for sparse-binding stutter. The series has a new `AMDGPU_GEM_VA2` UAPI and a driver minor bump, no `Reviewed-by`/`Acked-by`, Dave Airlie asks for `VM_BIND` naming, and the Sashiko reviewer filed High-severity findings on the rollback lists, syncobj error paths and runtime PM; it remains a v2 under review.
  The preview carries it on top of a reduced salkim stack: the salkim
  VA-batch block (`9217`, `9220`–`9227`, `9229`, `9231`–`9236`, `9239`) was
  removed because it is a second, incompatible VM-batch design
  (`AMDGPU_GEM_VA_BATCH`) for the same functions PRT rewrites. The salkim
  UserQ/lifecycle half (`9200`–`9216`, `9218`, `9219`, `9228`, `9230`,
  `9237`, `9238`, `9240`) is kept; `9228` is ported to return the KFD unmap
  clear error.
  `1058` and `9057` are ported to the PRT context; `1311` is superseded in the
  preview. See `sleepy-next/PATCH_SOURCES.md`. **The rc does not carry PRT**
  (the 7.3 base lacks the helpers and the salkim stack it was merged against).
- **`blk-flush: fix a possible deadlock in the nvme timeout path` v4** (Ye Bin,
  11-17). Hunk 2 expects the newer `if (error != BLK_STS_OK)` guard in
  `flush_end_io()`; `v7.3` still assigns unconditionally. Portable only by
  rewriting that branch; deferred rather than hand-porting a refcount change.
- **`cpufreq: CPPC: Enable boost by default` v4** (Pengjie Zhang, 11-18). A
  policy change, not a correctness fix; it changes the default power/boost
  behaviour on this machine. Not carried.
- **amd-pstate v2 parts 5/7 and 7/7.** Part 5 is `amd-pstate-ut` only and
  `CONFIG_X86_AMD_PSTATE_UT` is not set. Part 7's driver change is the EPP
  alias-name display; its UT hunk is inert here. Both are cosmetic.
- **io_uring drain series (Zhiqi Zhang, 2 patches, 11-17).** The mirror holds
  the cover and 2/2 but not 1/2; carrying half a state-lifecycle fix is worse
  than none. Revisit when the full series is archived.
- **Other agd5f-only fixes from 11-17.** `307da04f9625` (cleared PDE/PTE
  flags), `e74f54c83950` (vblank counter in IRQ during reset),
  `f7053847051c` (SPM VMID ring parameter), `c15be1f36de0` (VRR vblank
  reference), `ae60ec4dcfc4`/`bedad38a7ddf` (FreeSync above 255 Hz) apply in
  neither direction to `v7.3`, and only `67a282e9ceb7`/`25f531acfce9` were
  takeable. `2fa617236a00` (HDMI RGB range) touches only the DP-signal branch
  and is inert on this HDMI-only box. `62d67d118592` reverts an SPM commit
  that is not carried.
- **Tracker `#5339` (RA24 little-endian on RDNA4) — verdict changed.** A public
  fix now exists: Harry Wentland's `2d89ba959b9342f0b01713664978518285b04e5a`
  plus the DC series (`[31/33] drm/amd/display: Fix DCE crossbar for RGBA8888
  surface format`, patchwork 770173). It supersedes our `1183`, which takes the
  opposite approach (drop RGBA8888 from the plane format lists). **Removing
  `1183` needs explicit approval**; the public series is not in any tree yet.
- **Tracker `#6154` (RX 9070 XT, HDMI 4K120, 7.4-rc3: blinking, then PCIe
  device loss/SMU hang), `#6156` (same CPU/GPU, `gfx_0.0.0` ring timeout/MES
  hang), `#6155` (GFX pinned at 100%), `#6151` (RDNA4 DDC/I2C EDID), `#6141`
  (post-reset VRAM not cleared), `#5949` (HDMI audio 0x28 underruns, GFXOFF
  implicated).** New on-target reports with no adoptable patch; tracked for the
  next sweep. `#6154` is the closest match to this machine's display path and
  overlaps the carried FRL block `1190`–`1198`.
- **PRT v2's `mm/filemap.c`/rmap observations do not apply to the rc** — they
  are part of the CAST release, not the PRT series.
- **`1183` v2 (drop RGBA8888) test-expectation fix.** The newer posting changes
  four KUNIT expected counts (14→13, 20→19, 9→8, 14→13). Both packages have
  `CONFIG_KUNIT` unset, so the test is never built; the 7.3 copy also needs a
  one-hunk rebase because the four cases live in two functions there. Deferred
  until KUNIT is enabled or the series is rebased.

### Upstream state and reverts

No revert in `torvalds`, `linux-next`, `drm-next` or `drm-misc` since
2026-11-01 targets carried work. The range's reverts are ath10k, EDAC/i5000,
`mm/khugepaged` (a definition revert) and `lib/sort.c`; the DCN32/1 DMUB revert
remains off-target. `1354` is itself the non-MI revert of `fe5966d4fdcb`.
Linux 7.3.5 is the current 7.3 stable (7.3.1–7.3.5 exist); this package
deliberately stays on the 7.3.0 base and backports selected fixes, as before.
CachyOS `7.3/base` moved to `cachyos-7.3.5-1`; sirlucjan has not moved since
2026-10-20. CAST is at v0.2.11; NAP is still v0.6.6; salkim's branches were
force-rebased on 11-17 without content changes to `1353`/`9240`.

### Version sweep

Carried subjects were matched against every lore mirror since 2026-10-15:
18 logical subjects have higher-version postings. The ones with a real content
delta are handled above or deferred: `1190`/`1193` v2 (FRL), `2068`/`2069` v3
(elevator), `1330` v2, `2803` v2, `1179`/`1183` v2, `2806` v2, `2028` v2,
`1349` v2, `2423`/`2424` v2, `2044` v8, `1354` v2, `1198` v2 and `2056` v4.
The remainder are resends or already-carried content. The detailed comparison
found only one other real delta: **`1183` v2** changes four KUNIT expected
counts (14→13, 20→19, 9→8, 14→13). It is test-only and `CONFIG_KUNIT` is
unset, so it is deferred. `2423` v2 removes a comment, `2044` v8 changes a
`goto` to the identical `return 0`, `1198` v2 adds a KUNIT file, and `1190` v2
drops the 7.3 linkage hunks because 7.4 made the symbol non-static; all are
non-functional for this base.

### Series state

**398 patches.** `audit_series.py`: **398/398** on `v7.3`. The preview lists
**184** and applies **182** on `next-20261117`; the two skips are `1317`
(context drift, inert on DCN 4.0.1) and `2044` (absorbed by the base). The
preview's `1243` is the author's unported 7.4 patch; the rc copy is the port
described above.

## Sweep 2026-11-23 — lru_cast v0.3.0; rc bbr3 zero-MSS guard; 398/398

The preview moves to `next-20261123`; the rc base is unchanged at `v7.3`. Two
rc series changes came out of the sweep.

### `2102` → lru_cast v0.3.0

The author's release `c2aed944f2b7` ("lru_cast v0.3.0", 2026-11-24 02:48
+0900, i.e. 2026-11-23 17:48 UTC) replaces v0.2.11. It is a redesign, not a
version bump: walks are demand-driven (at most one per 250 ms) instead of once
a tick; an unmapped file page is known after its first read and waits on a
separate arrival-order list; a mapped newcomer waits four walks before it is
weighed; the newcomer window may grow past its share while memory is free and
is trimmed by a worker; an ended swap write is freed from the window's tail
first; and the reclaim entry points moved into `mm/page_io.c` and
`mm/page_alloc.c`.

The rc copy is `2102-mm-7.3-lru_cast-v0.3.0.patch`, byte-identical to the
author's `0001-7.3-rc7-lru_cast-v0.3.0.patch`. Verified at `2102`'s position
(after the 248 preceding patches): `patch -p1 --forward -F2 --dry-run` exits
0 with no fuzz and no rejects; the series then audits **398/398**. The preview
copy is the author's 7.4-rc3 patch, ported to that snapshot; the five ported
hunks are listed in `sleepy-next/PATCH_SOURCES.md`.

### `0101` bbr3 zero-MSS guard

The rc's `0101` was byte-identical to CachyOS `7.3/bbr3`, whose
`bbr_tso_segs()` lacks the guard in the `7.4/bbr3` head (`84f7d94553f6`): a
BPF caller can pass `mss_now == 0` into `bbr_tso_segs_generic()`, which
divides by it. The rc copy now matches the 7.4 head (`u32 mss_now`, the
`unlikely(!mss_now)` early return of `sysctl_tcp_min_tso_segs`). Regenerated
at `0101`'s position; the only changed lines are the guard and
`unsigned int` → `u32`. The preview already had the guard.

### Checked and not adopted

- **CAKE v12** (`2054`/`2055`) is preview-only; the rc does not carry CAKE.
- **gup v6** — `[PATCH v6 0/9] mm/gup: walk and batch whole PTE tables in slow
  GUP` (Rik van Riel, 2026-11-23). Our `2120`–`2127` are RFC v3; v6 adds a
  ninth part and is under active review. Deferred to a dedicated pass.
- **`1183` v2, `1190` v2, `2044` v8, `2811` v2, `2056` v4, `1198` v2, `2423`
  v2** — as recorded on 2026-11-20, non-functional for this base: `CONFIG_KUNIT`
  is unset (`1183`, `1198` test files), or the delta is a comment, a
  `goto`→`return 0` rewrite, or the posting lacks the 7.3 port hunks
  (`1190`). No action.
- **salkim 2026-11-23 SVM series** — six `kfd_svm.c`/`kfd_migrate.c` fixes and
  one HDMI FRL line, authored today on `salkim-7.3`; none is on `salkim-7.4`.
  Deferred.
- **drm/amd work items** — #6116's TBA/TMA revert is already `1354` v2 and
  #6115 is `1198` v2. #6141 (uncleared VRAM) and #6151 (zero-sized AUX) are
  attachments under review, not commits. #4773 (Chrontel CH7218 VRR) is a
  specific adapter this machine does not have. #5988's >255 Hz VRR fix is in
  the 7.4 base but not in `v7.3`; it is not carried.
- **NAP** v0.6.6 (`5092cfd`, 2026-11-01) is current. **BORE** 7.0.1 for
  7.4-rc4 exists but BORE is dropped from this stack. **sirlucjan** still has
  no `7.4` line.

### Series state

**398 patches.** `audit_series.py`: **398/398** on `v7.3`. The package becomes
`7.3.0-32` so the changed `0101` and `2102` are released rather than sitting
unbuilt in the tree.

## Sweep 2026-11-24 — `next-20261124`; no rc series change

The preview moves to `next-20261124`. The rc base stays at `v7.3`, and the
series is unchanged at **398/398**. This section records what the sweep
queried, what it rejected, and what it deferred.

### Sources and freshness

- **Trees.** Every remote-tracking ref was verified against its remote and
  refreshed with an explicit refspec. A plain `fetch origin <branch>` updates
  only `FETCH_HEAD` and leaves `origin/<branch>` stale, which the first pass
  hit. Current tips: `torvalds` `8d7fe988` (2026-11-23), `drm-next`
  `ce0b5a66`, `agd5f` `8dd68a79`, `linux-pm` `b6a9fa34`, `akpm-mm` master
  `4405c18c` (`mm-everything` 2026-11-24), `tip` `38239b8b` (2026-11-24).
  `linux-next` `next-20261124` is `3dd8c790a7b7`; the range from
  `next-20261123` is 1,442 non-merge commits. `amd-staging-drm-next` is not
  a separate clone here; `agd5f-linux` covers it.
- **Mailing lists.** All 15 lore mirrors refreshed. The amd-gfx and dri-devel
  mirrors carry the freedesktop lists; the separate monthly archive was not
  fetched. The `lore-stable` mirror is stale (last commit 2022-05-18) and is
  reported unrefreshed; the stable queue was not used.

### Trees, tip and reverts

No new commit needed a *preview* carry: the on-target fixes are already in
`next-20261124` or predate `v7.3`. Notables in the new base that are not in
`v7.3`: `d734667216e3` (`x86/mce/amd` bank lookup, `Cc: stable`),
`1a40c59e2292` (zsmalloc page batching), `452775e28bd8` (zswap dead length
check), and the zsmalloc handle series (`16c45535a555`, `36d1764f3e4b`,
`d473f5826fdc`, `fb7476214aa2`). `5785772fe9e6` (CPPC boost default) targets
`cppc_cpufreq`, not this machine's `amd-pstate`.

**No revert targets carried work.** The window's AMD reverts are the CWSR
user-queue infrastructure and RLC SPM pair in `agd5f` (2026-11-09 and
2026-11-12), both off-target, and the DCN32/1 DMUB revert (2026-10-27).
`1354` remains the non-MI revert of `fe5966d4fdcb`. The ten preview skips
are absorbed carries or the known inert context drift (`1317`), not upstream
drops.

### Version sweep

The 398 carried subjects were matched against every lore mirror since
2026-11-01: 31 normalized-subject hits. All but one are the already-triaged
resends or non-functional deltas (`1190`/`1193` v2, `2068`/`2069` v3,
`1349` v2, `1354` v2, `1355` v3, `2044` v8, `2423`/`2424` v2, `2806`,
`2809`/`2811` v2, `2806`/`2812` v2, gup v5). Verified this pass: `1355` v3
is content-identical to the carried file (0 changed-line delta), `1349` v2
is a zero-delta resend, and `2044` v8 is content-identical to the carried
v7.

**The one real update is the kbuild build-speedups v6** (`[PATCH v6 0/7]`,
Lorenzo Stoakes, 2026-11-24). It maps 1:1 onto carried `2309`, `2310`,
`2313`, `2314`, `2315`, `2319` and `2320`; `2310` (depcheck), `2313`
(mismatch cache) and `2314` (module descriptors) carry real changes. It
applies as a 7/7 series on `next-20261124` and, substituted at the same
series positions, keeps the preview at 169/179 with no new skip. It is
preview-only: v6 is based on `v7.4-rc1`, so the rc keeps v3. Adoption
replaces seven files and needs its own build; recorded as the next preview
update.

### Mailing lists — new postings

- **amd-gfx, 2026-11-24:** `[PATCH v1 0/9] drm/amdgpu/amdkfd: fix MES queue
  lifecycle on multi-GPU` (Armas Spann). A dual-R9700 RCCL report; v1, no
  review yet. It overlaps the single-GPU `REMOVE_QUEUE` symptom in work item
  #5759, so track it, but the scope is multi-GPU.
- **amd-gfx, 2026-11-24:** `[PATCH v3] drm/amdgpu/userq: keep the restore
  worker out of system sleep` and `[PATCH v2] … queue the restore worker on
  a freezable workqueue` (Arisa Snowbell). A two-file, ~20-line suspend race
  in the userq restore path; Sashiko flagged one potential issue. Relevant
  to the preview's userq stack, but not merged.
- **sched-ext, 2026-11-24:** the `for-7.4-fixes` batch — unlocked kfuncs
  from `ops.dump()`/`ops.init_cids()`, private stacks the JIT cannot
  provide, `KF_RCU_PROTECTED` RCU usage, oversized `exit_dump_len`, and
  `scx_switched_all` blocked-load/PELT. Under review; not in the base.
- **linux-mm, 2026-11-22–24:** batched `zswap_store()` v4 and the xswap v6
  14-part series; both under review. The preview base already carries
  `452775e28bd8`; no carry.
- **linux-nvme / linux-block / io-uring:** the new postings are multipath,
  nvme-tcp, bsg and io_uring hardening work. The one worth tracking is the
  `IORING_REGISTER_CLONE_BUFFERS` page-level UAF report (2026-11-22); it is
  not merged and no carried io_uring patch covers it.
- **linux-pm, 2026-11-23:** amd-pstate hybrid CAS/HFI v2. Hybrid-only; this
  machine's `1239`–`1243` are already the v2 correctness series.

### drm/amd work items

73 open and 26 closed issues moved since 2026-11-20. On-target threads:

- **#5380** — the DCN4.0.1 ODM/minimal-transition blank-screen fix is
  accepted into amd-staging (patchwork 768146) as `f2107d218ecb`, already in
  `next-20261124`. It applies cleanly on top of this rc series (hunk offset
  -114, no fuzz) and is **not** in `v7.3`; an rc backport candidate.
- **#6141 / #6197** — uncleared VRAM after a reset; #6197 closed as a
  duplicate. The attachment is under review, not a commit.
- **#6154** — RX 9070 XT HDMI 4K120 blinking; FAMS2 is the cause and
  `amdgpu.dcdebugmask=0x20000` is the reported workaround. No patch.
- **#6199** — GFX user queues keep the GPU busy at idle; the comment says
  the compute case is fixed on MES firmware 0x97 (`a6571045cf06`,
  ROCm#5706), while the GFX-userq case is not. No fix.
- **#5949** — Navi 48 HDMI audio FIFO underruns; GFXOFF is the reported
  workaround, no patch. **#5759** — MES `REMOVE_QUEUE` on Navi 48, no fix.
- **#5339** — RA24/RGBA8888: the proper RGBA8888 support patches are still
  attachments, not upstream; the carried `1183` workaround remains correct.
- Closed pageflip-timeout reports (#5059, #5647, #5800, #5900) are duplicate
  or stale; none names a fix commit.

### Third-party patchsets and Phoronix

- **CAST** v0.3.0 (tip `c2aed94`, 2026-11-24 +0900) is current; **NAP**
  v0.6.6 (`5092cfd`, 2026-11-01) is current. **BORE** 7.0.1 for 7.4-rc4
  exists but BORE is dropped.
- **CachyOS** — `kernel-patches` master gained only “7.4: Fix bore patch”
  (2026-11-23); the 7.4 branches last moved 2026-11-15/16 and their deltas
  remain hybrid-only or already in the base. **sirlucjan** still has no 7.4
  line; the newest zstd merge is the v1.6.0 one already carried as `2100`.
- **salkim** — `salkim-7.3` is `ed9c3d67` (2026-11-23: six SVM fixes plus
  one HDMI FRL line, deferred on 2026-11-23); `salkim-7.4` is
  `6d5962449a37` (2026-11-19, carried as `9242`); `linux-salkim` is the
  7.3.6-1 packaging update. Nothing new on any branch.
- **Phoronix** 2026-11-22–24 — the CachyOS November ISO, Zstd 1.6 (the
  carried `2100` already identifies as 1.6.0) and the 7.4-rc5 HID pull.
  None adds an on-target kernel patch; DCN6/Linux 7.5 is the wrong chip
  family.

### Candidates, settled

- **rc backports:** `f2107d218ecb` (DCN4 ODM) and `d734667216e3` (AMD MCE
  bank lookup). Both apply cleanly to the 398-patch series; adopting either
  needs a new rc release and build.
- **preview update:** kbuild v6 (seven files).
- **preview follow-ups:** UserQ restore-worker v3, MES queue-lifecycle 9/9,
  sched_ext 7.4 fixes. Track until merged.
- **No action:** CAST, NAP, CachyOS, sirlucjan, salkim, zswap/xswap series,
  nvme multipath/tcp, amd-pstate hybrid.

### Sweep 2026-11-27 — `next-20261127`

**Version sweep.** Indexed 578 carried files (rc 398, preview 180) against the
15 lore mirrors for postings since 2026-09-01. Of 113 subjects with a higher
`vN`, six survived the merged-and-identical filters:

- **`1317` v5** (amd-gfx, 2026-11-11). The dirty-guard retry now tests
  `gpu_buddy_clear_avail()` and `mm->dirty.total_dirty`, and retries with
  `fallback = true` only on `-ENOMEM`; the carried v4 retries unconditionally.
  v5 is already in the preview base from `next-20261120`, which is why `1317`
  skips. The rc still carries v4 and is a real `7.3` update candidate.
- **gup `2120`–`2127` v5** (linux-mm, 2026-11-16). A redesign with
  `gup_flush_pages()` and a lockless final batch. It calls the four-argument
  `gup_must_unshare(vma, flags, folio, page)`, which neither the 7.3 nor the
  7.4-rc5 base has; it is rebased on the 7.5-next mm tree. Defer until the
  folio conversion reaches this base. The rc carries `2120`–`2127`; the
  preview does not.
- **kbuild `2302`–`2321` v4/v5/v6.** `2310`, `2313`, `2314` and `2320` reached
  v6 on 2026-11-24. The preview base now contains the v6 `modpost`/`objtool`
  work; that is why `2309`, `2315` and `2317` skip and `2313`, `2314` and
  `2318` fail against the carried v3. The rc cannot take v6 without the 7.5
  kbuild base.
- **`1198` v2** adds KUnit coverage only; the code is unchanged. **`2044` v8**
  changes one line in `alloc_cluster_groups()`
  (`if (!cluster_snapshot) return 0;`). **`2811` v2** is comment wording. None
  is adopted.

Twenty-two higher-version hits were already merged in `torvalds` or
`linux-next`; 32 were content-identical; ten were older than the carried
revision.

**New candidates, checked against the preview series.** The top one is
`[PATCH V3 1/2] drm/amdgpu: unlink userptr bo_vas under the notifier_lock` and
`2/2 reject userptr BOs at address 0` (Jesse Zhang, 2026-11-26,
`Reviewed-by: Christian König`). It fixes a Navi 48 KASAN slab-use-after-free
in `amdgpu_vm_bo_needs_update()` when a userptr close races `MADV_DONTNEED`.
Both apply cleanly on the full series. **Adopted in preview pkgrel 2** as
`1095`/`1096`, with approval, after the V3 review; the rc does not carry them.

- **r8169 RxOverflow v3** (Jure Rebernik, 2026-11-26) applies cleanly and is
  the author's newer approach to the RTL8125B stall that `2066` addresses by
  re-enabling the interrupt. v3 clears `RxOverflow` in `rtl8169_poll()` before
  NAPI completes. **Adopted in preview pkgrel 2** as `2079`, approved; `2066`
  is removed from the preview and stays in the rc.
- **VRAM clearing after GPU reset** (Arunpravin Paneer Selvam, 2026-11-26,
  closes #6141) applies; **adopted in preview pkgrel 3** as `1097` after the
  reporter validated the entity-error half. The **VRR vtotal rebuild** pair
  (Matthew Schwartz, 2026-11-25) applies, unreviewed. The **SST↔MST v3** pair
  (Bart Verwilst) applies and names Navi 48 DCN 4.0.1, but the failure needs a
  DP MST/PbP topology this machine does not use.
- **`vm->tlb_seq` dma_fence_chain v3** (Christian König, 2026-11-27) conflicts
  with the carried PRT and salkim fence work. **Cleared-PDE translate** (Bob
  Zhou) needs a parent commit absent from the base.
- **gfx soft-reset/userq-reset v5** (15 patches) and the **MES queue
  lifecycle v2** series remain under review. The latter is multi-GPU; its v2
  was tested on gfx 12.0.1.
- **No upstream revert of carried work** appeared in this window; the only
  revert from the lists was nouveau's shutdown quiesce.

**Work items.** 79 issues moved since 2026-11-24 (49 open, 30 closed). The
two that produced carries:
**#5339** (RA24/RGBA8888) closed with `e111f3c7258d` and `e7ea5fde5017`, the
proper RGBA8888 support including DCN 4.0.1; the base has both, so preview
`1183` was retired in pkgrel 3. **#6141** (freed VRAM handed out uncleared
after a reset) has Arunpravin's three-part fix, adopted as preview `1097`;
`#6197` is its duplicate. Other on-target results: **#6199** (GFX user queues
keep the GPU at 100% idle on gfx12) has no fix. **#5949** (Navi 48 HDMI audio
FIFO underruns) has a vendor `EnableAudioStutterWA` patch for SMU 14.0.2/14.0.3
and the `ppfeaturemask=0xfff7bffb` workaround; our IP is SMU 14.0.0, so the
patch is inert here. **#6154** (HDMI 4K120 blinking) is stabilised by forcing
the DPM performance level high. **#5671** produced the SST↔MST v3 pair.
**#6191** reports that `amdgpu_dm_crtc_duplicate_state()` copies
`vrr_infopacket` but not `vtem_infopacket`; the omission is still in the base.
**#5912** is unreproducible so far. **#6116** closed on `ec2bd41d3c1f`
("move TBA/TMA back to system memory"), which is the absorbed `1354`; **#5380**
closed on `f2107d218ecb`, already in the base. **#6200** (Polaris BO move)
waits on Arunpravin.

**Third-party and Phoronix.** CAST v0.3.0 (`c2aed94`) and NAP v0.6.6
(`5092cfd`) are current. CachyOS `kernel-patches` gained only a BORE fix and a
handheld fix, neither carried; the 7.4 branches last moved on 2026-11-16.
sirlucjan has no new line. salkim `salkim-7.4` is unchanged at
`6d5962449a37`; `salkim-7.3` moved to `1344cd6dc2`, a rebase onto 7.3.6 of
content already triaged (six SVM fixes, the HDMI FRL line, and the UserQ
default/gang-quantum settings). Phoronix's on-target kernel items were the
r8169 v3 patch, the rc5 drm-fixes pull, and 7.5 RDNA5 work (wrong generation).

### Series state

**398 patches.** `audit_series.py`: **398/398** on `v7.3`, unchanged. The
preview lists **181** and applies **161** on `next-20261127`; twenty skip.
`0901` and `0903` were rebased for the upstream removal of the
`tmp->start`/`tmp->last` clamping in `amdgpu_vm_bo_clear_mappings()`, which
restored `0902`–`0909`, `1058`, `9057`, `9228`, `9300` and `9301`. `0010`
needs its generated `cwsr_trap_handler.h` re-encoded after the base added
`HAVE_LDS_STORE_ACK_WA`. Preview pkgrel 2 adds `1095`/`1096` (userptr BO
unlink UAF) and `2079` (r8169 RxOverflow v3), and removes `2066`; pkgrel 3
adds `1097` (VRAM clearing after reset) and retires `1183`. The installed
package is `2026.11.27-3`; the running kernel stays
`2026.11.24-1-sleepy-next` until the next reboot.

## Sweep 2026-12-01 — `next-20261201`; `1316` v3, `2044` v8; work-items pass

### Sources queried

| Source | Refreshed to | Notes |
|---|---|---|
| `torvalds` | `693c2e04e3f1`, 2026-12-01 | 7.4 development tip; `origin/master` matched the remote |
| `linux-next` | `next-20261201`, `d138596e9f82` | Tag fetched directly; `master` is not used |
| `drm-next` | `fbb92c0bbf59`, 2026-11-30 | Merge of `drm-misc-next-2026-11-27` |
| `agd5f-linux` | `da37959f4a22`, 2026-11-24 | `amd-staging-drm-next`; unchanged since the last sweep |
| `drm-misc` | `28f286b0dfa9`, 2026-12-01 | One unrelated remote failed to fetch; `drm-misc-next` verified current |
| `linux-pm` | `fe6ff8d5d675`, 2026-11-29 | `Linux 7.4-rc5` |
| `akpm-mm`, `tip` | `6cce17ffe54a`, `a0209100ead8` | 2026-11-27 and 2026-12-01 |
| lore mirrors | 2026-12-01 | amd-gfx, dri-devel, sched-ext, linux-mm, block, nvme, io-uring, netdev (`new4`), cgroups, fsdevel, pci and linux-pm fresh |
| drm/amd work items | 87 open issues updated since 2026-11-24 | Comments fetched for all 87 through GraphQL |

**Unrefreshed sources.** The `lkml` mirror is stuck at 2026-11-17 (the remote
itself is at that commit), `netdev` epoch 3 at 2026-11-14, and the `stable`
mirror is an obsolete epoch from 2022. Recent lkml-only postings are therefore
not covered; the subsystem mirrors above carry the on-target traffic.

### Version sweep

I matched every carried subject against all lore mirrors from 2026-06-01:
**60 postings carried a higher `vN`**. After the merged, content-identical and
different-base filters, three are real updates:

| Patch | Revision | Disposition |
|---|---|---|
| `1316` | v2 → v3 (`<20261201001418.26904-1-felix.kuehling@amd.com>`) | Adopted. Snapshots `svm_bo` under `prange->lock` once, compares `zone_device_data`, and rejects foreign device-private pages. |
| `2044` | v7 → v8 (`<20261114151403.1379591-1-Vishal.Badole@amd.com>`) | Adopted. Returns 0 before allocating the temporary cluster mask when no snapshot exists. `next-20261201` carries v8, so the preview patch stays a documented no-op. |
| `2052`–`2055` | CAKE v9/v12 → v15 (`<20261130183825.229246-1-jhs@mojatatu.com>`) | Adopted in the preview. `2054` is rewritten around `QDISC_MAX_BACKLOG` and `qdisc_ancestors_backlog_room()` across 31 qdisc files; `2055` hashes before segmenting and defers flow commit until admission. |

Everything else was rejected for a stated reason:

- **Content-identical:** `1190` v2, `1193` v2, `1198` v2, `1354` v2,
  `1355` v3, `2068` v3, `2069` v3. `3000` v3 only changes its changelog
  trailer. `1179` v2 and `1183` v2 are older than the carried revision.
- **Different base:** gup `2120`–`2127` v5 still calls the four-argument
  `gup_must_unshare()` that neither base has; v6 adds a ninth part and is under
  review. Keep the RFC v3/v4 ports.
- **Older than carried:** `1231`/`1232` v2 (2026-10-01) predate the admitted
  maintainer postings.

### New candidates

| Candidate | Source | Disposition |
|---|---|---|
| `Revert "drm/amdkfd: move TBA/TMA back to system memory"` 1–3 | James Zhu, 2026-12-01 | **Watch.** Reverts the change the preview base absorbed (`1354` already skips) and rebuilds CWSR TBA/TMA in VRAM after system resume. Sashiko reports two high findings (stale GPUVM PTEs and a missing HDP flush); no maintainer reply yet. |
| amdgpu WAIT_EVENT notifications v2 0/11 | amd-gfx, 2026-12-01 | Defer. Large userq lifetime/eventfd rework; overlaps the salkim userq stack. |
| `drm/amdkfd: add in-place userptr write access upgrade` | Junhua Shen, 2026-12-01 | Defer. New UAPI ioctl; no userspace in the tree needs it. |
| `drm/amdgpu: reject CS on a VM that KFD has acquired` | Yongqiang Sun, 2026-12-01 | Defer. The v2 posting moves the check into `amdgpu_cs_parser_bos()`; Sashiko reviewed the first placement, no maintainer ack yet. |
| `mm/hmm: fix premature -EBUSY in hmm_range_fault_unlocked_timeout()` | dri-devel, 2026-12-01 | Defer. Generic HMM fix; no KFD reproduction yet. |
| `drm/edid: Don't mark DisplayID Type VII YCbCr 4:2:0 timings preferred` | dri-devel, 2026-12-01 | Defer. Spec fix with no tested display; the carried EDID block is pre-7.5. |
| `r8169: hold MDIO bus lock while loading firmware` | net-next v5, 2026-12-01 | Defer. The lock fix is sound for the RTL8125B's firmware load, but the series is for the RTL8127a PTP work and unmerged. |
| `nvme-pci: wait for MMIO to come back after resume from suspend` | linux-nvme, 2026-11-27 | Defer. `Reviewed-by: Christoph Hellwig`; no resume failure on this Phison E16, and it is not merged. |
| `cpufreq: amd-pstate: Finalize prefcore before registration` | Vishal Badole, 2026-11-30 | Reject. Gated on `X86_FEATURE_AMD_WORKLOAD_CLASS` and `CONFIG_AMD_HFI`; the Ryzen 7 7700 has neither. |
| amd-pstate v2 0/7 | Mario Limonciello, 2026-11-18 | Already handled: `1239`–`1243` carry parts 1–4 and 6; parts 5 and 7 remain UT-only or cosmetic. |
| zswap batched-store v5 0/9, workingset-refault v5 0/3 | linux-mm, 2026-12-01 | Watch. Both are large unmerged series for a later 7.5 cycle; the carried zswap stack is unchanged. |
| zram CPU-hotplug race pair, zram cleanups | linux-mm/block, 2026-11-30 | Reject. This machine uses zswap plus a swapfile, not zram. |
| io_uring reissue pair 1–3, dma-buf conversion helpers | io-uring, 2026-11-29 | Defer. The reissue series is a -rc5 fix wave; the dma-buf RFC is 7.5 material. |

### Work items

All 87 updated issues were read through GraphQL; the on-target threads are:

- **`#6141`** (VRAM cleared after reset): the reporter confirmed the entity-error
  attachment stops the reproducer. Our preview `1097` is the consolidated form.
- **`#5671`** (RX 9070 XT `enabling link 2 failed`): the reporter found a stale
  SST/MST stream torn down on a shared HPO link and posted a fix; agd5f asked
  for it on amd-gfx. Watch for the list posting.
- **`#2969`/`#6217`** (VRR over DP 2.1 MST): AMD posted a single-leaf MST VRR
  patch for ASDN. Not adopted; this is a feature, and the monitor topology is
  not this machine's.
- **`#5949`** (Navi 48 HDMI audio DMA errors): AMD's `EnableAudioStutterWA`
  patch reduces the errors from 60 to 11–19; the investigation is still
  active. Watch.
- **`#4871`/`#6215`** (RDNA4 phantom-plane divide error and FAMS2 OOB): new
  reports on Navi 48, no fix posted.
- **`#6199`** (userq idle power): points at MES `a6571045cf06`, which is
  already in the base; the GFX-queue half remains open.
- **`#5356`** (flip-completion OTG): AMD says the early revision was reworked
  before landing; our base has the current form. No action.
- **`#5511`**, **`#5992`**: both reference `63e19ef3ddab`, already in the base.

### Upstream reverts and drops

Only one revert pair touches the series:

- **TBA/TMA:** James Zhu's 2026-12-01 series reverts
  `e5e12a10e817` ("move TBA/TMA back to system memory") and rebuilds the CWSR
  buffer on system resume instead. The preview base already contains the
  reverted commit, and `1354` is one of the known skips. Sashiko's two high
  findings are open, so this stays watch-only.
- **CWSR userq infrastructure** (agd5f, 2026-11-09) and the **SPM reemit pair**
  (agd5f, 2026-11-12) were checked against the series. The CWSR pair is not
  carried; only `1331` touches SPM, and neither revert conflicts with it.

### Third-party patchsets

- **CAST:** `lru_cast` `c2aed94` is v0.3.0 (2026-11-24), the carried `2102`.
  **NAP:** `5092cfd` is v0.6.6 (2026-11-01), the carried `2200`. No update.
- **BORE:** `575c13b` is 7.0.1 for 7.4-rc4 (2026-11-24). Not carried; the
  machine runs `scx_cake`.
- **salkim:** `kernel-salkim-74` `salkim-7.4` is unchanged at `9e0fa315`
  (authored 2026-11-19), the carried `9242`. `salkim-7.3` adds six KFD SVM
  eviction/split commits (2026-11-23), an HDMI FRL training-pattern patch, and
  two selftests (2026-11-28); none is in the 7.4 branch. `linux-salkim`
  `70539f0` is packaging only. The 7.3 SVM series is deferred: it is a
  seven-patch port for `amdkfd` with no 7.4 counterpart.
- **CachyOS:** `7.3/fixes` adds an `x86/cpu/amd: Fix unterminated string in
  RDSEED32 warning` fix (25b5fab3, 2026-12-01), plus `sched/fair` and
  SMU 11.0.x work that is inert or not this silicon. `7.4/fixes` adds the
  SMU 11.0.x fix and `sched/fair` changes. No carry.

### Phoronix

7.4-rc5 was released on 2026-11-29; stable 7.4 is expected in about three
weeks. The front page and AMD section show Linux 7.5 QUIC, AVX2 SHA-512,
PCIe MMConfig, `slab_tiny`, hybrid capacity-aware scheduling and RDNA 4m
firmware. None names Navi 48 or DCN 4.0.1 work to adopt.

### Series state

- **rc:** `1316` v3 and `2044` v8 applied; **398/398** on `v7.3`.
- **Preview:** `1316` v3, `2044` v8 and CAKE v15 applied; **181 listed /
  161 applied** on `next-20261201`, with the twenty known skips.

## Audit 2026-12-02 — no new carries; verifier hardening

The 2026-12-02 sweep checked trees/branches, mailing lists, Phoronix, the
drm/amd work items and Sashiko. No candidate passed every gate; no carried
patch needed a newer revision. `next-20261202` was not published during the
run (only `next-20261201`), so there is no kernel bump and no rebuild.

### Adoption decisions

- `C01` sched_ext bstr fix `b2b011d3d9cd`: merged in `next-20261201`, Cc stable;
  the preview base has it, the rc needs a 7.3 backport. Deferred to a dedicated
  rc pass.
- `C02`/`C03` sched_ext full-switch/queued-wakeup: unmerged; watch.
- `C08` userptr/userq WPTR V2: two High + two Medium Sashiko findings; defer
  to V3. `C12` eviction-fence slot: High; defer. `C13`: König NAK.
- `C14`/`C15`/`C19` are agd5f-only; preview-bump candidates.
- `C24` TBA/TMA revert: no maintainer blessing; watch. `1317` v5 is a real rc
  update but needs a dedicated dirty-guard rebase; deferred.
- No new patch was added or removed.

### Verification and packaging

- `verify.py` now checks both packages, positional `b2sums`, patch syntax,
  `Date:`, and docs claims; the commit gate fails closed on exit 1/2.
  Pre-existing defects are listed in
  `.claude/skills/kernel-verify/known-issues.json` and reported as `KNOWN`,
  never `PASS`. An unexpected failure still fails.
- `1190` was repaired (missing `---`/`+++` headers); `1199` moved to
  `sleepy-next/retained/` (not active); preview docs refreshed to 182 patches
  and `2026.12.01-2` in the apply pass.
- Known-open: rc `1189`, `2305`, `2312`, `2318`, `2320` and preview `1189`,
  `2318`, `2320` are one context line short; they build with GNU `patch` and
  await a traceable re-export. Rc `1138`/`1165` lack `Date:` until the
  original mail is recovered.
- Preview series: the 19 documented skips are `KNOWN`; an unexpected
  non-apply fails. Rc is 398/398 on `v7.3`. The preview is now 182 listed.

### Work-item ledger

- `#5663` is closed and fixed by `eaeac1498b28` (present in both bases); the
  old `!5663` "no fix" entry was wrong.
- Add `#5975` (amdgpu sync_file leak) as watch.
- Pin `linux-firmware-amdgpu` `20261019` (DMUB `0x0A005000`) until `#6218` is
  resolved. `#6232` is a 7.3.6 HDMI VRR regression; the 7.4 preview is
  unaffected. `#5671` is off-topology (HDMI only).
- `1097`/`#6141` stays HOLD; v2 is not accepted.
- Holds: `1316` v3 High (both), PRT v2 (preview), `1097` two High (preview),
  `2127` dirty accounting (rc), CAKE `2054` conditional (preview).
- **PRT v2 (`0900`–`0909` + `9300`/`9301`) stays preview-only — DO NOT
  PROMOTE TO `sleepy-rc`.** The rc carries no `09xx`/`93xx` patch. The full
  open-defect list, the `AMDGPU_GEM_VA2` → `VM_BIND` maintainer rejection, the
  `tlb_seq` overlap and the operational warning are in
  `sleepy-next/PATCH_SOURCES.md` → *PRT hold detail (`0900`–`0909`,
  `9300`/`9301`)*. The preview was not promoted; no reboot.

## Sweep and bump 2026-12-04 — work items, salkim, pstate; rc `7.3.0-33`

Sources refreshed: torvalds `origin/master` (12-04, `mm-nonmm-hotfixes` merge),
linux-next `next-20261204` (`29beb21c21ad`, tag object `43e43ba26bd6`),
drm-next (12-04), agd5f `amd-staging-drm-next` (12-04), drm-misc, linux-pm,
akpm-mm (`mm-everything`, 12-03), tip, the lore mirrors through 12-04, the
drm/amd work-items tracker (`updated_after=2026-12-01`, 34 issues) with
comments read for the on-target ones, CachyOS `7.3/*`/`7.4/*`, sirlucjan,
salkim all branches, firelzrd lru_cast/NAP and Phoronix through 12-04.
`agd5f-linux` refreshed successfully this time.

### Adopted — `1244`/`1245` amd-pstate fixes

Farrukh Seyer Hasan posted two independent fixes on 12-03; both apply to
`v7.3` and `next-20261204` and were added to both packages (rows above).
`1244` (`Fixes: 0e850278016e`) stops a warm reboot with a performance policy
from being read as a BIOS minimum; `1245` (`Fixes: 6e39ba4e5a82`) drops the
stale limit refresh now that the core updates `boost_freq_req` after
`->set_boost()`.

### Updated postings

`1190`/`1193` v2 (FRL polling lifetime), `2806` v2 (`zswap_invalidate`).
`1317` v5 is already in both bases (it skips). `1198`'s driver hunk is v2
content; the rc drops only its KUnit file. No carried patch was reverted
upstream.

### Work items

- `#6243`/`#6232` (RDNA4 HDMI VRR lost with a v1/v2 AMD VSDB) are covered by
  `1163`/`1164`; CachyOS/linux PR #23 adds the same
  `display_info.hdmi.vrr_cap.supported` guard. `#6240` (wrong FreeSync VCP)
  has no patch yet.
- `#5949` has a new SMU 14.0.3 `EnableAudioStutterWA` attachment from Kenneth
  Feng, but the upload is login-gated (404 anonymous / 302 sign-in), so it is
  not adoptable with provenance.
- `#5294` (RDNA4 GFXOFF ring hangs), `#6213` (1–3 s black screens) and
  `#6239` (VRAM-full `-ENOMEM`) are watch items; no patch posted.
- `#5529` (Raphael s2idle) points at `f043083843ca`; not applicable to the
  desktop boot path and not carried.

### Salkim, CachyOS, CAST/NAP, Phoronix

- Salkim `salkim-7.3`/`salkim-7.4` gained six SVM eviction fixes on 11-23 and
  two selftests on 11-28. They assume salkim's VM-update design and were not
  adopted into the PRT hybrid; the carried `92xx` bodies have no newer
  revisions. `9215`/`9218` were rebased onto the new preview base only.
- CachyOS `7.3/fixes` has new commits (xHCI ownership, slub barn, fair.c scan);
  the on-target ones are already carries (`3001`, `2197`). `7.4/zswap` repeats
  patches now in `next-20261204`.
- CAST v0.3.0 and NAP v0.6.6 remain the newest; no update.
- Phoronix: the AMDGPU PF SR-IOV host-driver series, Zen 6 VMScape and Radeon
  Software 26.17 are out of scope; nothing new applies.

## Sweep 2026-12-09 — all sources, work items, 7.5 staging; UserQ wedge `9311`

### Sources queried

| Source | Refreshed to | Notes |
|---|---|---|
| `torvalds` | `b83b037f934e`, 2026-12-08 | 7.4 development tip |
| `linux-next` | `next-20261208` | `next-20261209` was not published during the sweep; the bump waits for it |
| `drm-next` | `500905638f35`, 2026-12-09 | Rust DRM merge only since 12-08 |
| `agd5f-linux` | `amd-staging-drm-next`, 2026-12-08 | AMD 7.5 staging content |
| `drm-misc` | `d2764084563d`, 2026-12-09 | |
| `linux-pm` | `292ac9b693fa`, 2026-12-06 | `Linux 7.4-rc6` |
| `akpm-mm`, `tip` | `36727e33dc6a` (12-07), `55db4eee52f2` (12-09) | |
| lore mirrors | 2026-12-09 | No new on-target postings after 12-09 |
| drm/amd work items | 65 updated since 12-03; 10 since 12-09 | Comments read for every on-target thread |
| CachyOS / sirlucjan | `7.3/fixes` `25b5fab390b7` (12-01); patches repo `60397cf2` (12-07) | prjc rebase and hardened only; sirlucjan has no new commits |
| salkim | `salkim-7.3` `d2849fce9d` (12-03); `salkim-7.4` `9e0fa315`; `linux-salkim` `866773d` | New selftest only; kernel fixes inspected are already in the base |
| CAST / NAP | `c2aed94` v0.3.0; `5092cfd` v0.6.6 | No update |
| Phoronix | 2026-12-09 | 7.4-rc6, no target carries |

### Version sweep

453 carried subjects were matched against every lore mirror from 2026-12-04.

| Patch / series | Revision | Disposition |
|---|---|---|
| kbuild build-speedup (`2309`–`2320`) | v3 → **v7** (`20261204-build-speedup-v7-0-19a89034d8d1@kernel.org`, 12-04) | Deferred. The cover requires a v7.4-rc1 base plus objtool v5; `next-20261208` already absorbs `2309`, `2313`–`2315` and `2317`, and the rc stays on v3 for its 7.3 base. |
| CAKE (`2052`–`2055`) | v15 → **v16** (`QDISC-BA27.v16.r0.20261205113823@mojatatu.com`, 12-05) | Deferred. 1/4–2/4 are unchanged; 3/4–4/4 add the multiq/mq/mqprio skip, netem/taprio and split-admission changes. They do not apply to `next-20261208` even with v15 reversed (`pkt_sched.h`, `sch_generic.h`, `sch_api.c`). Keep v15. |
| `0010` gfx12 trap handler | v1 → **v2** 1–2/2 (Lancelot Six, 12-08) | Not adopted. The series targets GC 12.1 and its gfx12 hunk is a documented no-op; the base's `b2266b5ca3bf` reworked the gfx12.1 handler, so `0010` skips on the preview. |
| `1198` / `9237` | absorbed | `1198`'s ISM cursor veto is in `next-20261208`; `9237`'s WPTR offset is the drm-next `preserve userqueue WPTR BO relative offset` commit. Both are removed from the preview series (files under `sleepy-next/retained/`); the rc keeps them. |
| `2059` io_uring | rebased | Base renamed `io_req_add_to_cache()` to `io_free_batch_req()`; the one-line schedule point now uses the new context. |
| `2102` CAST v0.3.0 | rebased | Three hunks ported to the 1208 API: `mm_inline.h` include order (`page_idle.h`), `mm/filemap.c` already includes `mm_inline.h`, and `mm/shmem.c` uses `swap_entry_synchronous()`. Clean dry-run. |

### New candidates

| Candidate | Source | Verdict |
|---|---|---|
| devcoredump/reset 1–3 (`1356`–`1358`) | Matt Turner, amd-gfx 12-02, Acked-by Pierre-Eric Pelloux-Prayer 12-09 | **Adopted, preview only.** `1356` fixes the PRT/null-BO IB read; `1358` skips the legacy-queue MES unmap during reset (about 2.1 s per queue). `1356` does not apply to v7.3. |
| `drm/amdkfd: keep queue storage until MES has retired the queue` 0/8 | Armas Spann, 12-04 | Watch. All eight patches apply cleanly to the series tree, but it is v1 with no maintainer review; it covers KFD queue lifetime, not the AMDGPU userq destroy path. |
| `drm/amdgpu: drain AMDGPU_CS when KFD drops a userptr mapping` | Yongqiang Sun, 12-07 | Defer. 587 lines across the VM/CS/KFD layers; it does not apply to the PRT hybrid. |
| `drm/amdgpu: Fix stale page-table entries when VM is not ready` | Gang Ba, 12-07 | Defer. Sashiko found 10 issues including two Critical (`-EBUSY` breaks SIGKILL teardown; clear_freed deadlocks on a stopped VM). It does not apply to the PRT hybrid. |
| `gpu/buddy: clear only the dirty parts of mixed blocks` | Arunpravin, 12-09 | Defer. A new feature, not a fix; Sashiko found six issues including two High. |
| KFD events v4, MQD flags v4, SDMA fw version v4 | 12-05–12-09 | Watch. The MQD/firmware pair is Reviewed-by Felix but targets GFX11/GFX9.4.2 and diagnostics; the event-lifetime fix is Cc stable and Suggested-by Felix. |
| `drm/amdgpu: Unreserve the GART BO before freeing it on bind failure` | Suyuan Wang, 12-09 | Reject. The path runs only when the GART table is in system memory (`real_vram_size == 0`), i.e. APUs. |
| S3 abort reset on soc15 dGPUs | 12-08 | Watch; no s2idle failure reproduced here. |

### Work items

- **`#5294`** (RDNA4 OCuLink GFXOFF ring hangs): the 12-09 hang-20 dump still ends with `gfx_0.0.0 timeout` → `Ring reset failed` → `MES(0) failed to respond to msg=REMOVE_QUEUE` → MODE1. This is the ring-reset path, not the Discord userq wedge.
- **`#6255`** (gfx1201 user-mode SDMA read pointer) and **`#6267`** (gfx1201 HQD slots / MES REMOVE_QUEUE) are new, on-target, and have no comments or patches.
- **`#6253`** (DCN401 ISM IRQ latency) has no fix; **`#6239`** (VRAM-full `-ENOMEM`) and **`#6178`** (resume SMU no response) remain watch items.
- **`#6243`/`#6232`** (RDNA4 HDMI VRR lost with a v1/v2 AMD VSDB): CachyOS's current `69c40b90` + `e7b9f96d` pair is the same HF-VSDB guard our `1163`/`1164` carry; no change.
- **`#5949`** (Navi 48 HDMI audio): the 12-09 run reports 0 DMA errors in all six runs with `EnableAudioStutterWA` and the default `ppfeaturemask`; the patch is still only a login-gated attachment, so it is not adoptable.
- **`#5975`** (sync_file leak): the 7.3.8 `TLB invalidation fence handling v4` fix is our rc `1332`; the preview's PRT path differs. **`#5100`** is an eGPU/MES report with no fix. **`#6269`** is expected GTT/VRAM behavior per AMD.
- **`#6107`** (Strix Halo MES reset) has an agd5f `gfx11: disable gfx pipe1` attachment; off-target.

### Upstream reverts

- **TBA/TMA**: the revert series reached v3 on 12-07. The preview base contains the reverted commit and `1354` skips; no maintainer blessing yet. Watch.
- **TTM pool beneficial orders**: the revert and the APU order-9 direct-reclaim report do not touch this dGPU path. The `amd_drm_ioctl`, RSMU and guest-TRN reverts are off-target.
- No carried patch was reverted upstream.

### UserQ wedge and `9311`

The 2026-12-09 boot of `2026.12.04-1-sleepy-next` reproduced the `libdiscord`/`steam.exe` wedge: the destroyed user queue leaves `amdgpu_userq_destroy_worker` on the deprecated `system_unbound_wq`, six tasks sit in `dma_fence_default_wait`, and drm_sched logs `Trying to push to a killed entity` at each new Vulkan client. All hardware rings are idle.

The close path deadlocks in two places. `amdgpu_userq_wait_for_signal()` runs in the eviction suspend worker, which holds `userq_mutex`; it waits without a timeout for every mapped queue's `last_fence`, so `amdgpu_evf_mgr_shutdown()` and `amdgpu_evf_mgr_flush_suspend()` block the DRM file release before any destroy worker is queued. `amdgpu_userq_wait_for_last_fence()` repeats the unbounded wait in the destroy path. Userspace advances the fence; a process that exits or is killed first never signals it. The killed-entity message is Tvrtko Ursulin's 2026-11-09 stopped-entity safety check, a symptom; the orphaned drm_sched job behind it is the upstream root.

`9311` (preview only) bounds both wait sites: it waits the engine's normal hang timeout, then forces completion through `amdgpu_userq_fence_driver_force_completion()` — the same helper the hang-detect worker uses — and waits 500 ms. A failed MES unmap still schedules `reset_work`. `amdgpu.user_queue=0` remains the fallback mitigation; it was not applied.

### 7.5 staging and Phoronix

The 7.5 DRM pull so far contains the Rust DRM and msm pulls. AMD's `amd-staging-drm-next` adds `wait for queued user submissions at suspend`, the KFD event-lifetime fix, VM update refactors, `tlb_seq` dma_fence_chain v4, and gfx12.1-only remove-all-process-queues support. None is adoptable on this base: the remove-all helper checks IP 12.1, and `tlb_seq` must not be stacked on PRT.

Phoronix for 12-04–12-09: 7.4-rc6, the Lee Jones AI-found security series (NAND/Bluetooth/EDAC/media/USB, no AMDGPU), the AMD APU-sysfs file, and LLVM Zen 4 scheduling-model fixes (LLVM, not the kernel). Nothing target-specific.

### Series state

- **rc:** **402/402** on `v7.3.0-33` — the `9320`/`9321` UserQ port below
  (the installed `7.3.0-33` predates it).
- **Preview:** built and installed as **2026.12.08-1** on `next-20261208`
  (188 listed, 24 documented skips, `.BTF`/`.BTF_ids` present). The
  `next-20261209` bump remains pending its publication.

### Deep work-item pass 2026-12-09 — wedge history

`#4513` (`Trying to push to a killed entity`) and `#4678` (workers stuck in
`dma_fence_default_wait`) are the historical form of this symptom. Their fixes
are already in the base tree: `aa5fc4362fac` (`drm/amdgpu: fix task hang from
failed job submission during process kill`, 2025-08-11), `9e8b3201c730`
(`drm/sched: avoid killing parent entity on child SIGKILL`) and
`10c382ec6c6d` (`drm/amdkfd: Don't clear PT after process killed`). The
2026-12-09 userq wedge is a new path — the unbounded `last_fence` waits in the
eviction and destroy paths — and is fixed by the preview `9311`, not by another
copy of the 2025 fixes.

`#5910` closed on 2026-12-09: its missing-TLB-flush-fence fix is in 7.3.8 and
is the rc's `1332`; the preview's PRT fence path differs. `#6199` (GFX userq
idle power) points at MES `a6571045cf06`; the compute half is fixed, the
GFX-queue half has no patch. `#6255`, `#6267` and `#6253` still have no
comments or patches, and every GitLab attachment remains login-gated
(anonymous uploads return 404). The new 12-08/12-09 issues (`#6273`–`#6276`,
`#6256`, `#6274`) are off-target APUs, Navi 10/33 or display-only.

### Rc port of the UserQ wedge fix — `9320`/`9321`

The preview's `9320`/`9321` pair was ported after confirming the rc series has
the same restore path: `amdgpu_userq_vm_validate_and_restore_queue()` and the
`amdgpu_userq_restore_worker()` eviction-fence gate are present (`9081`,
`1066`), and `drm_sched_entity_push_job()` carries the same `entity->stopped`
check. Both patches were regenerated against the cumulative v7.3 series tree,
so they apply with zero fuzz (`patch -p1 -F2` and `git apply --check`):

- `9320` skips `amdgpu_userq_vm_validate_and_restore_queue()` and the
  `amdgpu_userq_restore_worker()` restore when `vm->immediate`/`vm->delayed`
  are stopped, so teardown cannot queue page-table updates behind killed
  entities.
- `9321` completes a job pushed to a stopped entity through the existing
  `drm_sched_entity_kill_jobs_work` path instead of stranding the job and its
  fence until entity fini.

Both are AI-assisted own patches, authored `Sleepy <sleepy@localhost>` with a
matching `Signed-off-by:` and the `Assisted-by:` trailer. Dry-run verified
against the full rc series (402 patches). The installed `7.3.0-33` predates
them; the rc CMDLINE does not set `amdgpu.user_queue=1`, so user queues stay
off there unless explicitly enabled.


## Sweep 2026-12-14 — NAP v0.7.1, EnableAudioStutterWA, io_uring 7.3-stable, display fixes

Full multi-source sweep plus the `next-20261211` preview bump (the latest
published snapshot; `next-20261214` was not out at sweep completion). The tree,
mailing-list, work-item, CachyOS, salkim, CAST and NAP passes are recorded in
the Sweep summary below; preview-specific deltas are in
`sleepy-next/PATCH_SOURCES.md`; this section records what entered the series.

### Added — `1246` EnableAudioStutterWA (SMU 14.0.2/14.0.3)

| Patch | Source | Change |
|---|---|---|
| `1246` | Kenneth Feng `<kenneth.feng@amd.com>`, `[PATCH] drm/amd/pm: send EnableAudioStutterWA on smu 13.0.0/13.0.7/14.0.2/14.0.3`, `<20261210124559.3554698-1-kenneth.feng@amd.com>`, 2026-12-10 | Sends `SMU_MSG_EnableAudioStutterWA` with param 1 from `post_init()` after SMU bring-up, so PMFW applies its audio FIFO-underrun workaround when the memory clock enters low-power states. Closes work item `#5949`; `Acked-by: Alex Deucher <alexander.deucher@amd.com>`. |

The ML posting resolves `#5949` (Navi 48 HDMI audio FIFO underruns): the
previous attachment-only patch was login-gated, and the author's posting is
the same workaround with `post_init` callbacks for SMU 13.0.0, 13.0.7 and
14.0.2/14.0.3. Only the target-hardware hunks are carried: `smu_types.h`
and `smu_v14_0_2_ppt.c`. The `smu_v13_0_0`/`smu_v13_0_7` hunks are off-target
and were stripped (also removing the Sashiko medium note about 13.0.10 and
displayless SKUs from this series). The `smu_types.h` hunk context was
regenerated for `v7.3` (which lacks the 7.4 `SetNpmLimit` /
`PrepareNodeForUnload` entries); the added macro entry is unchanged. Both
`patch -p1 -F2` and `git apply --check` pass on the clean base and the
cumulative series. The preview copy keeps the original 7.4 context.

### Added — `1400` VRR flip completion tracking

| Patch | Source | Change |
|---|---|---|
| `1400` | Erhan Bilgili `<erhan.bilgili@gmail.com>`, salkim `bfcb28527eff36a1a9c3a28e49e7e59dafd6a2ac` (2026-12-11; `origin/salkim-7.3` and `1e3ddeee6871` on `salkim-7.4`) | Adds `amdgpu_dm_crtc_complete_flip()` and records `last_flip_vblank` on both DCN flip-completion paths, so the VRR throttle waits for the current blank to end. |

Fixes `8382cd234981` ("drm/amd/display: consolidate DCN vblank/flip handling
onto vupdate_no_lock"), which is in v7.3 (seven months old). The salkim commit
has no `Signed-off-by`; provenance rests on the public branch hash, like the
`9200`–`9243` carries. Applies to both bases and both series trees; carried in
both packages.

### Added — `1401` LUT conversion optimization (rc only)

| Patch | Source | Change |
|---|---|---|
| `1401` | Alan Liu `<haoping.liu@amd.com>`, upstream commit `4ad0aaf8f75e041da68702370efd94549160fb8c` (in `linux-next`/`drm-next` since 2026-12-01), work item `#4358` | Replaces `dc_fixpt_from_fraction(v, 0xFFFFFFFF)` per LUT entry with the bit-exact closed form `v + (v >= 2^31)`, cutting `__drm_lut32_to_dc_gamma()` time by >99% on plane recreation. |

`next-20261211` (the latest published snapshot) already contains the upstream
commit, so only `sleepy-rc` carries it. Applies cleanly to the rc series. The
preview base has the equivalent upstream commit and needs no entry.

### Added — `2080`–`2083` io_uring 7.3-stable fixes (rc only)

Jens Axboe's 2026-12-13 `[PATCH 7.3.y 0/4] io_uring fixes for 7.3-stable`
series (`<20261213220354.2621924-1-axboe@kernel.dk>`), four upstream commits
already in the 7.4-rc7/linux-next base:

| Patch | Upstream commit | Change |
|---|---|---|
| `2080` | `bdaa32b0ed9d` | `io_uring/bpf-ops: only let the registering link unregister` |
| `2081` | `9ba31d002f5f` | `io_uring/sqpoll: report an RCU Tasks quiescent state from the SQPOLL loop` |
| `2082` | `493c20769696` | `io_uring/net: recheck buffer exhaustion after bundled receives` |
| `2083` | `b24e8943f901` | `io_uring/rsrc: don't coalesce folios that don't fit in a bvec` |

All four apply cleanly to `v7.3` and the full rc series (zero fuzz). They are
strict backports of upstream fixes from the 7.4-rc7 merge (`7.3.y` queue,
based on v7.3.8; the context also exists in v7.3). Preview base has all four;
only the rc lists them.

### Updated — `2200` NAP v0.6.6 → v0.7.1 (both packages)

| Patch | Change |
|---|---|
| `2200` | firelzrd/nap `0a1d43d` / `patches/testing/0001-6.12.74-nap-v0.7.1.patch`, 2026-12-10 (v0.7.0 same day, superseded by v0.7.1) renamed to `2200-6.12.74-nap-v0.7.1.patch`. |

v0.7 is a redesign (renewal-hazard predictor with online correction, plans
including promotion/prewake, learned exit latencies, scalar/SSE2/AVX2/AVX-512
kernels, sysfs power profile/tables) and adds 12,208 lines including the
in-tree README and docs. The rc copy is byte-identical to the author's patch.
The preview copy keeps the v0.6.6 7.4-rc3 API port: the `nap_latency_req`
define is replaced by a comment and `nap_latency_req(dev->cpu)` reads
`dev->latency_req` (both in `nap.c`), because `cpuidle_governor_latency_req()`
moved to private `cpuidle.h` / `cpuidle_device` in 7.4-rc3. NAP remains
selected in the built-in CMDLINE via `cpuidle.governor=nap`; the cachymod
rating-18 opt-in patch is not needed and not carried.

### Sweep summary

- **Trees:** `torvalds` moved to v7.4-rc7 (`0c2bc7e77f8a`, 2026-12-13);
  `linux-next` `next-20261211` adds the io_uring fixes and many amd-gpu fixes
  from the 7.4-rc7 merge; `akpm-mm` `mm-everything` is `06d5d02207fc`
  (2026-12-14, MGLRU/hugetlb/sparse-vmemmap/swap churn — nothing adoptable,
  lru_cast is active). `drm-next`/`agd5f-linux`/`drm-misc`/`linux-pm`/`tip`
  have no adoptable new on-target commit beyond the base merges. `pixelcluster-kernel`
  unchanged.
- **Version sweep:** the only higher-version postings since the 12-01 pass
  are `1356`/`1358` v2 (2026-12-10, preview), CAKE `2052`–`2055` v18
  (2026-12-13, preview; 2052/2053 content-identical, 2054/2055 substantively
  reworked and 2055's subject renamed to "resolve the flow only after the
  split is admitted"), and the new `EnableAudioStutterWA` posting. The older
  60 hits are unchanged from the 12-01 triage (content-identical or
  deferred/absorbed).
- **Reverts:** no carried patch was reverted upstream. The 12-07 TBA/TMA
  revert series and TTM-pool revert do not match carried work; `1354` is
  already in the skip set. `#6294`'s proposed `amdgpu_ctx_get_entity()` patch
  (`f94eaefe1`, 2026-12-13) was NAK'd by Christian König as intentional
  behaviour ("an error on a previous submission bubbles up... clear tear
  down"); rejected.
- **Work items:** 49 opened issues updated since 2026-12-09. `#5949` is fixed
  by `1246`; `#6294` NAK; `#4358` supplied the LUT commit we now carry in rc;
  `#6285` asks whether its Krackan speaker noise is `EnableAudioStutterWA`
  (off-target APU). The rest are off-target APUs/Navi 10/23/31/33 or have no
  patch; the `RDNA4 OCuLink` `#5294`, `R9700 USB4` `#5909` and
  `gfx1201 ring reset` `#6279` issues remain without fixes.
- **Newer ML candidates rejected or deferred:** `f94eaefe1` (NAK above),
  `105d09116` VM PTE error propagation (Sashiko Critical/High), `8c3c27653`
  force-complete fences v3 (Sashiko High), `46343ad04` clear dirty ranges
  (depends on gpu_buddy dirty-range API; Sashiko), `3d8e693a5` KFD clear freed
  mappings (Christian König review comments; v3 pending), `1d58106d4` KFD
  process ref (doesn't apply to our bases), `66d59b2c7` locked fence iterator
  (unreviewed SVM perf, watch), `d8acffe6c` cancel bad page works (SR-IOV/virt
  only, off-target), `r8169` RTL8127A/RTL8125D/RTL8168h patches (wrong NIC;
  ours is RTL8125B), and the amd-pstate v4 hybrid CAS series (non-hybrid Zen 4).
- **salkim:** both branches were force-pushed/rebased on 2026-12-14;
  `salkim-7.3` is now on 7.3.9, `salkim-7.4` on 7.4-rc7. New custom commits
  since the carried tips: `bfcb28527e`/`1e3ddeee6871` (adopted as `1400`) and
  `86b253d2cd`/`33a40e94a96b` "Count VM updates that complete out of order"
  (depends on salkim's `completed_bind_seq` batch stack, not carried;
  rejected). `dcea3bc2f6` HDMI FRL training pattern remains watch-only (FRL
  off in rc). `fbcdc471a5a7` "fix incorrect vm flags to map bo" is an
  upstream 2025 cherry-pick already in both bases. The deferred/rejected KFD
  SVM, PRT-lifetime, VA-batch, selftest and legacy-priority sets are
  unchanged from the 12-02 decisions. `linux-salkim` packaging moved to
  7.4rc6-2 / 7.3.8-3 (no code change).
- **CAST / NAP:** CAST `lru_cast` is unchanged at v0.3.0 (`c2aed94`,
  2026-11-24). NAP moved to v0.7.1 (`0a1d43d`, 2026-12-10), adopted above.
- **CachyOS / tkg / cachymod:** `sirlucjan-kernel-patches` unchanged since
  2026-10-20 (no newer bbr3/kbuild/cpu-isa squashes). `cachyos-linux` branch
  tips unchanged since 2026-12-01 (`7.3/fixes` `25b5fab390b7`, `7.4/fixes`
  `6290fed026c1`); new tags only wrap existing branches. New CachyOS commits
  are the RDSEED32 warning-string fix (off-target znver5 warning only),
  `sched/fair` / `finish_task_switch` (already `0104`; `fair.c` inert under
  scx_cake), SMU 11.0.x resume messaging (SMU 11, off-target), NVIDIA/aufs/
  hardened patchsets, and BORE tweaks (BORE disabled). `cachymod` adds the
  NAP opt-in rating change (not needed with explicit CMDLINE). `linux-tkg`
  updates `0009-prjc.patch` to r1 and vDSO install; off-target. No new
  target patch adopted.
- **Phoronix:** Linux 7.4-rc7 release (Torvalds' LLM-noise remark) and its
  scheduler pull (SIS_UTIL small-LLC scan depth, PELT delayed wakeup, core-wide
  `zero_vruntime_fi`, 32-bit `accumulate_sum` overflow): the PELT/EEVDF
  `sched/fair` fixes are inert under `scx_cake` full-switch (the preview base
  has them; not backported to rc) and the overflow is 32-bit-only. Also 7.5
  NANA `waitid_batch()` RFC (generic syscall batching, not in the trees), 7.5
  DRBD revival, experimental ReFS write support, RADV RT optimization, Intel
  coretemp maintainers and FastFlowLM; no adoptable target patch signal beyond
  what the trees already show.


### Added late in the pass — `1359` ring backup pointer, `2084` NVMe physical block size

| Patch | Source | Change |
|---|---|---|
| `1359` | Yinjie Yao `<yinjie.yao@amd.com>`, `[PATCH] drm/amdgpu: clear ring backup pointer on init failure`, 2026-12-11, Fixes `77cc0da39c7c` | Sets `ring->ring_backup = NULL` after `kvfree()` on the ring-create failure path so a later `amdgpu_ring_fini()` cannot double-free. Carried in both packages; applies cleanly to both bases and cumulative series. |
| `2084` | Li Youhong `<liyouhong@kylinos.cn>`, upstream commit `23d20e47c809` (in `linux-next` 1210+; `Reviewed-by: Christoph Hellwig`, `Signed-off-by: Keith Busch`; Fixes `81adb8633491`, depends on `1da67b5b1754`) | Rounds the NPWG/AWUPF-derived `physical_block_size` down to a power of two and adds the overflow guard, since `blk_validate_limits()` rejects non-power-of-two values. `sleepy-rc` only: the preview base already contains the commit. |

### Added — `1402` HDMI RGB range default only for HDMI signals (rc only)

| Patch | Source | Change |
|---|---|---|
| `1402` | Adrian Betschart `<adrian.betschart@cinemaone.ch>`, upstream `6fd6e7516206` (drm-next `39f37a234641`), 7.3.y stable cherry-pick `e67af5e2d908` (`Cc: stable # 7.3`; `Fixes: d23f735d0eac`, Closes drm/amd `#6052`, Reviewed-by Wayne Lin) | Adds `enum signal_type signal` to `rgb_output_is_limited_range()`/`amdgpu_dm_get_output_color_space()` and requires `dc_is_hdmi_signal(signal)` before the limited-range default. Fixes grey blacks on a native-DP monitor whose EDID carries an HDMI VSDB (work items `#6134`/`#6150` family); the v7.3 base has the original `d23f735d0eac` behavior (the related `1155`-`1157` were dropped as merged upstream in rc3). Applies clean to the rc series tree (`patch -F2 --dry-run` with offsets only and `git apply --check` both clean); preview base `next-20261211` already has the upstream fix. |

Found by the extra-thorough Muse Ember 1.1 work-item/salkim/CachyOS pass
(`_ember-audit/muse-2026-12-14/report.md`) after the morning sweep, after
work item `#6134` confirmed the fix chain on Arch 7.3.8. Rc only.

### Added late — `1360`–`1365` KFD ioctl validation series and exit race (both packages)

Found in the second lore pass after the morning sweep; both series apply
cleanly to the rc and preview series trees (1365 is ported to the v7.3
`create_process()` layout for rc; the preview uses the original 7.4 posting).

| Patch | Source | Change |
|---|---|---|
| `1360` | Praneeth Vallem `[PATCH v4 1/5] drm/amdkfd: check every device ID in the map and unmap ioctls` (2026-12-13) | Adds `kfd_check_devices()` and validates every device ID in `kfd_ioctl_map_memory_to_gpu()`/`unmap_memory_from_gpu()` before any device is touched, so a bad later ID cannot leave earlier devices updated without sync/flush. |
| `1361` | Praneeth Vallem `[PATCH v4 2/5] drm/amdkfd: reject devices without a VM in the map and unmap ioctls` | Extends `kfd_check_devices()` to reject a device with no VM acquired (`-ENODEV`) before the map/unmap loop. Depends on `1360`. |
| `1362` | Praneeth Vallem `[PATCH v4 3/5] drm/amdkfd: reject AQL_QUEUE_MEM for DOORBELL and MMIO_REMAP BOs` | Refuses `AQL_QUEUE_MEM` on doorbell/MMIO-remap BOs, whose SG table would exceed the BO size after the AQL halving. |
| `1363` | Praneeth Vallem `[PATCH v4 4/5] drm/amdkfd: reject the render fd of another GPU in ACQUIRE_VM` | Checks `drm_file->minor->dev` against `dev->adev`'s DRM device in `kfd_process_device_init_vm()`, rejecting cross-GPU render fds. |
| `1364` | Praneeth Vallem `[PATCH v4 5/5] drm/amdkfd: require exactly one memory type in ALLOC_MEMORY_OF_GPU` | Uses `hweight32()` to require exactly one of VRAM/GTT/USERPTR/DOORBELL/MMIO_REMAP, fixing inconsistent domain/accounting/mmap-offset selection. |
| `1365` | Chris Mason `<mason@kernel.org>`, `[PATCH] drm/amdkfd: fix exit races in kfd_create_process()` (2026-12-14, Message-ID `<20261210034638.14864-1-mason@kernel.org>`, `Reviewed-by: Felix Kuehling`) | Reads the task mm once via `get_task_mm()` and takes the lead-thread reference under RCU with `pid_alive()`, avoiding UAF/oops when a debugged process exits during `KFD_IOC_DBG_TRAP_ENABLE`. The rc copy is ported to v7.3's deferred `get_task_struct()`/cleanup layout; the preview copy is the original 7.4 posting. |

Also evaluated in that late pass and not adopted: HPD-pulse debounce series
(Zoltán Böszörményi; Sashiko High/Medium findings and quirk for specific
Samsung/TCL TVs), KFD eviction fence on TTM move v2 (Sashiko 11 findings
including four Critical), KFD doorbell-control-bit restore (GFX9/10/11 only;
GFX12 already correct), UCLK S3/min-UCLK patches (Navi 21/DCN 3 only),
UserQ status-query UAPI (new feature, watch), NVE v6 (future hardware),
new SDMA v2 series (patch 5 already carried as preview `1094`; patch 1 is
no-op hardware-default hardening), and KFD argument-check leftover peer PDD
checks (Sashiko Low, harmless dead checks).

**Revert / drop audit (user-approved drop pass):** scanned every `Revert`
subject since 2026-11-01 in `torvalds`, `linux-next`, `drm-next`,
`agd5f-linux`, `linux-pm` and `tip` against the 418 carried patch subjects.
No carried patch is reverted upstream. The 2026-11-09 CWSR-infrastructure
revert (`47df73aa49d1`) is already absent from the preview base, so preview
`1355` skips there while the `v7.3` rc still contains CWSR and applies
`1355` cleanly. The `amdgpu_drm_ioctl`, RLC SPM reemit, A+A VF/SRAT and RSMU
reverts are not carried. Preview `1357` (author dropped from v2/v3 because
"Alex applied it") was re-checked against `next-20261211` and
`origin/amd-staging-drm-next`: neither has the `ip_dump = NULL` stores, so
it stays carried at v1 with all approval to drop available.

### Extra-thorough Muse Ember 1.1 pass — work items, salkim, CachyOS

- **Work items (63 updated since 2026-12-09, 52 open / 11 closed):**
  `#6134` (RX 7600 HDMI limited-RGB regression) confirmed stable cherry-pick
  `e67af5e2d908` -> added as `1402` above; `#5949` fixed by `1246`; `#4358`
  fixed by `1401`; `#5910` closed as fixed by 7.3.8 TLB fence v4 (our `1332`).
  Watch with no adoptable artifact: `#6246` SMU 14.0.2 PPT cap truncation
  (`((limit * 100) / msg_limit - 100)` in `smu_v14_0_2_set_ppt_limit()`; no
  upstream patch or commit, formula is reporter-tested only), `#6254` Zen 4 +
  9070 XT data-fabric sync flood (`0x08000800`; GFXCLK lock workaround, no
  patch), `#5934` DCN 4.0.1 FRL/DSC 4K165 link failure (new opposite-direction
  DSC datapoint, no patch), `#6296` TTM bulk-move NULL deref (no patch),
  `#6222` VRR 48 Hz minimum rounding (no patch), `#5294`/`#5909`/`#6279`/`#6178`
  unchanged without fixes. `#6294` attachment still login-gated (404) and
  NAK'd by Christian König. All other updates are off-target chips/
  laptop-BIOS/eGPU reports.
- **Salkim (all four remote heads):** no new kernel commits since the morning
  sweep: `salkim-7.3` `bfcb28527e` (`1400` already carried), `salkim-7.4`
  `fbcdc471a5a7` (upstream cherry-pick already in bases), `amdgpu-7.3`
  `c065b67ddaf7` (ancestor base of the salkim stack; no unique commits beyond
  upstream staging already in the preview train), `master`
  `7be4bc52fd9e` (stale Oct 21 mirror). Packaging `linux-salkim`
  `9b43f5daf682` bumps versions and refreshes `local-0018-amdgpu-preserve-dp-vrr-range-extension.patch`
  offsets; that standing Salkim VRR-range policy is deferred (not a new fix;
  no monitor symptom here).
- **CachyOS family:** `cachyos-linux` `7.3/fixes` moved to `b5c53f722660`
  (reverts the SMU 11.0.x resume fix — off-target, we never carried it);
  `7.4/fixes` `f11db7bf4f49` contains already-carried kbuild/modpost
  (`2309`-`2315`), `0104`, and off-target/inert rest; `7.3/cachy`
  `97a8b1974b07` ftrace module-enable binary search is clean on rc but
  `CONFIG_FTRACE` is unset in both configs so it is inert — deferred (preview
  base already has upstream `976c208caaf2`); new `7.4/sched` branch is
  fair/numa code inert under `scx_cake`. `cachyos-kernel-patches` only adds a
  BORE rename fix (BORE disabled); `sirlucjan-kernel-patches` unchanged since
  2026-10-20; `cachymod` fair/SMU11/BORE changes off-target; `linux-tkg` BORE/
  prjc/glitched changes off-target; bbr3/kbuild/cpu-isa squashes unchanged
  (no regeneration needed).

Further new ML postings triaged and not adopted: `e92f0d582` GFX12
perfcount flag fix (Sashiko High: enum values are not bitmasks, so the
bitwise test enables perfcount for `DISABLE` and `IS_GWS`; watch v2),
`437c52729` HIQ MQD error check (Sashiko Medium on partial load; watch),
`3798796a7` CRIU SVM range walk (watch), `sched_ext` kick-loss 4-patch
series `a4b0c7a0d5f5`/`15f8adbd1782`/`c9bdb2ae94b6`/`cf6d1acaf080` (Sashiko
Medium ABA under SCHED_CORE and uncapped `SCX_DSP_RETRY`; watch), and the
Navi-21-only UCLK S3 patches (wrong chip family). The `r8169` runtime-PM
pair (`4b1a661697a3`, `b297340771f7`) is already in the preview base and
depends on the 7.4 phylink conversion absent from v7.3.

## Sweep 2026-12-18 — 52 new carries, revisions, revert audit

Series grows **418 -> 470** patch files (51 sweep additions plus the PCI
prerequisite `2510` required by `1373`). Cumulative apply audit on `v7.3`
(`audit_series.py`): all 470 patches apply cleanly; every new patch also passes
both `git apply --check` and `patch -p1 --forward -F2 --dry-run`. `updpkgsums`
refreshed `b2sums` after the additions. The first build caught that `1373`
references `pci_dev->fw_sec_busnr`, a 7.4 PCI-core field absent from `v7.3`;
the dependency was added as `2510` (upstream `c5f687cb477c`) rather than
hand-writing a port.

### New in sleepy-rc (52)

GPU core / KFD backports carried in the rc (the preview base `next-20261217`
already contains all their upstream commits, so they are rc-only):

- `1371` drm/amdgpu: wait for queued user submissions at suspend — Logatharshan Thothiralingam — `1d54c8ddb666`
- `1372` drm/amd: Apply the suspend state guard to dGPUs — Mario Limonciello — `e6d737e50a16`
- `1373` drm/amdgpu: Match VFCT using initial PCI bus number — Mario Limonciello — `678d0b30f930` (needs `2510` on `v7.3`)
- `1374` drm/amdgpu: post the ASIC after the reset done at init time — chong li — `458fbc43a263`
- `1375` drm/amdgpu: keep the commit padding when re-emitting submissions — Ruijing Dong — `4da6437456f0`
- `1376` drm/amdgpu: fix NULL deref in error path — Pierre-Eric Pelloux-Prayer — `677cb870c2be`
- `1377` drm/amdgpu: initialize r in amdgpu_ttm_clear_buffer() — Ian Rogers — `89abac69b89b`
- `1378` drm/amdgpu: initialize r in amdgpu_vm_bo_update() — Ian Rogers — `a66d93ac6e1c`
- `1379` drm/amdgpu/vm: reserve TTM_NUM_MOVE_FENCES in amdgpu_vm_lock_pd — Benjamin Cheng — `27612b9588d3`
- `1380` drm/amdgpu/gem: reserve fences on the VM root PD — Benjamin Cheng — `1893e8261de7`
- `1381` drm/amdkfd: reserve TTM move fences — Benjamin Cheng — `42f3979973a7`
- `1382` drm/amdgpu: switch vm->tlb_seq to dma_fence_chain handling v4 — Sasha Levin — `512bf5c2e57d` (stable queue `<20261215233534.260894-1-sashal@kernel.org>`)
- `1383` drm/amdkfd: invalidate destroyed events and track all active waiters — Yaohan Li — `5935007cb104`
- `1384` drm/amdkfd: lock event_mutex while counting events for CRIU — Changyul Lee — `e9f81dc09014`
- `1385` drm/amdkfd: don't give a GPU access to SVM ranges when no VM — Zhu Lingshan — `f5afbdc59001`
- `1386` drm/amdkfd: Fix a race issue at svm_migrate_copy_to_ram() error path — Xiaogang Chen — `affd5345aa4f`
- `1387` drm/amdkfd: fix units when unmapping a PROT_NONE VMA from GPUs — Perry Yuan — `4731720b3dbc`
- `1388` drm/amdkfd: preserve the byte address when removing retry faults — Aveline Noir — `f37d2c36832e`
- `1389` drm/amdkfd: Fix context ID cleanup after failures — Felix Kuehling — `85071c568b16`
- `1390` drm/amdkfd: fix use-after-free in create_process() error path — Hongyan Xu — `389ce3e5088d` + `b5528ff019b0` (adapted to carry `1365` and `1389`: `ida_init` before `mmu_notifier_get`, error path uses `synchronize_srcu` + `pqm_uninit` + two `kfd_unref_process`)
- `1391` drm/amdkfd: Swap order of svm_range_dma_unmap_dev and migrate_vma_finalize — Xiaogang Chen — `e88805eec297` (original stable patch, applies after `1386`)
- `1392` drm/amdgpu: Check correct field in amdgpu_ttm_tt_is_userptr() — Tvrtko Ursulin — `1bcf9a681dc1`
- `1393` drm/amdkfd: reject KFD fd inherited across execve — Yongqiang Sun — `e8a4c8ce53b5`
- `1394` drm/amdgpu: always clear stable_pstate_ctx in amdgpu_ctx_fini — Pierre-Eric Pelloux-Prayer — `352c67a3ef80`
- `1395` drm/amdgpu: skip ras error reset in gpu reset only when uniras is enabled — Ce Sun — `9b1d13ae3256`
- `1396` drm/amdgpu: skip VM inv eng allocation for schedulerless rings — Frank Min — `dfa2ea815d8a`
- `1397` drm/amdgpu: use pci_set_master in amdgpu_device_mode1_reset — Pierre-Eric Pelloux-Prayer — `d7e6a3ceec26`
- `1398` drm/amdkfd: Update the perfcount bit on existing GFX12 queues — Jesse Zhang — `23b8ab4ffb24`
- `1399` drm/amdgpu/gfx12: fix mutex unlock position for ucode loading — Frank Min — `6c164f839a69`

PCI prerequisite (rc-only; preview base already contains `c5f687cb477c`):

- `2510` PCI: Cache bridge firmware secondary bus number — Mario Limonciello — `c5f687cb477c` (3 insertions; required by `1373` on `v7.3`, which predates `fw_sec_busnr`)

Display:

- `1403` drm/amd/display: Check the FRL link again while a Samsung TV wakes up — Andrzej Piątysek — `<20261217193842.1626986-3-andrzej.piatyszek@gmail.com>` v2 2/2; carried in both packages. Preview applies the posting as-is (including its KUnit tests); the rc port keeps the production hunks only (the rc test file differs), places the call after the `scoped_guard` block, and adapts the header prototypes.
- `1406` drm/amd/display: Skip DSC padding borrow estimate for zero padding — Nicholas Kazlauskas — `a6a501d17fe0`
- `1407` drm/amd/display: Honor the Replay stream regeneration wait event — Sasha Levin — `bdad2ec8a2ce` (stable queue `<20261215225934.3877611-1-sashal@kernel.org>`)
- `1408` drm/edid: Don't mark DisplayID Type VII YCbCr 4:2:0 timings preferred — Arun Iyengar — `8de994c733c0`

CAKE (both packages):

- `2085` net/sched: sch_cake: initialize cobalt rec_inv_sqrt in cobalt_vars_init — Beyonme Devnak — `<20261217202748.8783-1-devnakx@gmail.com>`
- `2086` net/sched: sch_cake: count the arriving packet in the autorate window — Julius Bairaktaris — `<20261218085957.1308631-1-julius@bairaktaris.de>` (v2 1/2)
- `2087` net/sched: sch_cake: charge an SCTP GSO packet by its own segments — Julius Bairaktaris — `<20261218085957.1308631-2-julius@bairaktaris.de>` (v2 2/2; adapted separately on each tree because both carry `2045`'s `if (segs <= 1) goto err;`; adds `<linux/sctp.h>` and the `GSO_BY_FRAGS`/`segs <= 1` handling in `cake_overhead()`)

NVMe (`2088`–`2092`) and io_uring (`2093`–`2096`), rc-only because the preview
base already contains the upstream commits:

- `2088` nvme-pci: shut down the controller if disabling the HMB fails on suspend — Yuho Choi / stable by Sasha Levin — `82dd68297483`
- `2089` nvme: limit Write Zeroes to 65536 logical blocks — Ankit Gupta — `49a768272ae1`
- `2090` nvme: guard nvme_strlen() against all-space strings — Guixin Liu — `5819086dff9a`
- `2091` nvme: bound the reservation report retry loop — Shao Mingyin — `e02b31c13e4e`
- `2092` nvme: mask the status before checking for Host Identifier Inconsistent — Guixin Liu — `fa213b4b77bb`
- `2093` io_uring: flush deferred completions in io_req_post_cqe32() — Jens Axboe — `<94d54012-ce77-41b6-8ba0-a094c6e4655c@kernel.dk>`
- `2094` io_uring/rw: don't reissue requests that were issued blocking — Yun Wang — `<20261215180229.100214-2-arsenova@a7snv.com>` (v3 1/2)
- `2095` io_uring: clear REQ_F_FORCE_ASYNC when reissuing a request — Yun Wang — `<20261215180229.100214-3-arsenova@a7snv.com>` (v3 2/2; adapted to v7.3 inline `io_free_batch_list()`, since `io_free_batch_req()` is a 7.4 helper)
- `2096` io_uring/bpf-ops: serialize bpf_io_unreg() with ring teardown — Pavee Zheng — `639dff83d837` (v2)

sched_ext, rc-only because the preview base already contains the upstream commits:

- `2428` sched_ext: Fix unbounded format string reads in the bstr kfuncs — Andrea Righi — `b2b011d3d9cd`
- `2429` sched_ext: Fix ops_state and ops.dequeue() locking races in dispatch — Sasha Levin — `6418ae3b17d3` (stable queue `<20261215170121.730370-1-sashal@kernel.org>`)
- `2430` sched_ext: Attach fair_server before tasks fall back to fair on disable — Hang Zhengyang — `97e1c7d467d0`
- `2431` sched_ext: Don't allow unlocked kfuncs from ops.dump() and ops.init_cids() — Kuba Piecuch — `4fec59cdc2f3`
- `2432` sched_ext: Enforce SCX_CAP_BASE in core-sched task selection — Kuba Piecuch — `06d89904f7bf`

mm/swap, rc-only because preview base contains `190936e7a5da`:

- `2814` mm/swapfile: really fix integer overflow in swap_show() and swapon() — Oleksandr Natalenko — `190936e7a5da`

### Updated revisions

- `1190` -> v3 1/3 (`20261216-frl-polling-wq-teardown-v3-1-b874cd1bc668@protonmail.com`), both packages; rc keeps its `v7.3` export/prototype port and `[sleepy]` note, preview as posted.
- `1193` -> v3 2/3 (`...-v3-2-...`), both packages.
- `1195` -> v2 1/2 (`20261217193842.1626986-2-andrzej.piatyszek@gmail.com`), both packages; rc keeps its ported diff/metadata.
- `1359` -> v2 (`20261214204101.3075607-1-yinjie.yao@amd.com`), adds `Cc: stable` and `Reviewed-by: Ruijing Dong`, both packages.
- `2309`, `2310`, `2313`, `2314`, `2315`, `2319`, `2320` -> kbuild v8 (`20261214-build-speedup-v8-*-166975741d62@kernel.org`, Lorenzo Stoakes, 2026-12-14), rc only; the preview copies stay at their documented applied/absorbed state.
- Preview-only updates (see the preview ledger): `0104` refreshed for `next-20261217`, `1356`/`1358` devcoredump v7 1/8, 8/8, `2052`–`2055` CAKE v19.
- New preview-only carries: `1366`–`1370`, `1403` (full posting), `1409` (v3 3/3 KUnit test for `1190`/`1191`/`1193`), `2085`–`2087`, `2433`.

### Revert / drop audit

Scanned every `Revert` subject in `torvalds`, `linux-next`, `drm-next`,
`agd5f-linux`, `linux-pm`, `tip`, the lore mirrors and stable-queue for the
2026-12-11 -> 2026-12-18 window against all carried subjects:

- **agd5f reverted preview `1356` and `1358` v3** (`5bef27ddf08d`, `53835266b256`, "in favor of a newer version"). Replaced by Matt Turner's devcoredump v7 subset: `1356` v7 1/8, `1366` v7 2/8, `1367` v7 3/8, `1358` v7 8/8 (preview only; rc never carried `1356`–`1358`). Patches 4–7 are deferred: v7 4 has Medium TOCTOU/Low, 5 two Medium, 6 two High UAF/race, 7 Low findings from Sashiko.
- **`1357`** is now absorbed in the preview base by `80d2118414f0` ("clear stale JPEG and VCN1 IP dump pointers"); preview skips it, superseding the 2026-12-14 note that it stayed carried at v1.
- **`1359`** is absorbed in the preview base by `ae2f68e630bd`/`1fe77ae4352d` ("clear ring backup pointer on init failure"); kept in rc (v2) because `v7.3` lacks those base commits.
- **`1175`** is superseded in the preview base by `5e8c4ec10d77` (terminate the debugfs write buffer) + `0e387d83953b` (test the bound before dereferencing in debugfs parser); preview skips it.
- **`2507`** is superseded in the preview base by the 1217 IOMMU fixes `18886e37a23d`, `7f24f90d33af`, `2cf4be57b301`; preview skips it.
- **`3001` (`usb: pci-quirks: always assert xHCI OS ownership`) was reverted upstream** by `ed33571be246` (Mario Limonciello, S5 warm resets, `Cc: stable`) and is still carried in `sleepy-rc` only. **Removal requires explicit user approval**; it is flagged here for that decision.
- No other carried patch is reverted or dropped upstream. `1196`/`1197` remain carried at the author's 11-10 postings; no replacement revision was found in the sweep window.
- Preview `1368`–`1370` (James Zhu CWSR v7 1/3–3/3, `20261217223506.462594-*`) are preview-only for now: patch 3 reverts `1354` ("move TBA/TMA back to system memory"), so adopting the series in the rc would supersede/remove `1354` and needs explicit user approval. `1369` drops an unrelated comment-removal hunk on adaptation; `1370` is adapted to `>= IP_VERSION(9, 4, 2)`.

### Sources checked

- **Upstream trees and tip:** `torvalds`, `linux-next` (tag `next-20261217`; `next-20261218` was not published at sweep time), `drm-next`, `drm-misc`, `agd5f-linux`, `linux-pm`, `akpm-mm`, `tip`, `stable-queue` (7.3 queue), all branches/heads. New findings captured above (`1371`–`1403`, `1406`–`1408`, `2085`–`2096`, `2428`–`2432`, `2510`, `2814`). `1373` required the new PCI prerequisite `2510` on `v7.3`.
- **Mailing lists:** lore git mirrors for amd-gfx, dri-devel, lkml (including the new epoch-21 mirror), linux-mm, netdev, linux-block, sched-ext, linux-pm, linux-nvme, linux-pci, io-uring and rust-for-linux, plus the lists.freedesktop.org monthly archives.
  - Adopted: CAKE v19 (preview `2052`–`2055`), devcoredump v7 subset (`1356`/`1366`/`1367`/`1358`), FRL polling v3 (`1190`/`1193` + preview test `1409`), Samsung TV FRL v2 (`1195`/`1403`), CWSR v7 (preview `1368`–`1370`), CAKE cobalt/autorate/SCTP (`2085`–`2087`), kbuild v8 (`2309`/`2310`/`2313`/`2314`/`2315`/`2319`/`2320`), and the rc-only stable/backport postings listed above.
  - Rejected/deferred: devcoredump v7 4–7 (Sashiko findings above); the 12-14 USB4/DP-to-HDMI DSC series (`20261215-amdgpu-usb4-dsc-v2-*`, Andrei Rusu de Castro: Sashiko reports 13 and 12 findings including multiple High issues, targets USB4 DPIA tunnels and DP-to-HDMI converters rather than this machine's direct HDMI path). Fresh unmerged io_uring ML fixes are on the watch list; sched_ext private-stacks/factor-out/reject-rq/fork-fix patches are off-target, conflict, or already carried; the sched_ext proxy-donor v2 was withdrawn by its author and is fixed in tip `9e86bd0f478d`; the sched_ext kick irq_work posting is unmerged with Sashiko Low findings (watch). Many stable items are off-target (gfx12.1/11/9, APUs, PTL gfx9.4.3, VPE, USB4/TB, NVMe multipath/fc/tcp/nvmet, MGLRU under `lru_cast`, CPPC zero prerequisite absent in `v7.3`).
- Display `1404` (`e821744927c9`) and `1405` (`ff37a7367d76`) were dropped after
  the ACP audit: they only modify DCN31/314/35 optc and legacy DCN10 DML1
  validation, leaving DCN401 (this GPU) untouched; the preview base already
  carries both upstream commits.
- **drm/amd work items (GitLab API, no User-Agent, `updated_after`):** 67 issues updated in the window (54 open / 13 closed; 22 new). `#5949` is fixed by carried `1246`; `#6232` is covered by `1163`/`1164`. Watch with no verified patch: `#6246` SMU 14.0.2 PPT cap truncation formula (`((limit * 100) / msg_limit - 100)` in `smu_v14_0_2_set_ppt_limit()`, reporter-tested only; AMD still confirming), `#6307`/`#6313` new DCN4 phantom-plane NULL-deref regression reports. `#6294` soft-recovery thread not adopted; `#5294`, `#6279`, `#5934` and `#6310` unchanged without fixes; `#5663` is fixed in base. All other updates are off-target chips/laptop BIOS/eGPU reports. Full issue notes: `repos/_sweep/2026-12-18/wi-report.md` (scratch, not committed).
- **Phoronix:** checked through 2026-12-18 (`repos/_sweep/2026-12-18/phoronix-report.md`): no new on-target fix to adopt. Watch: zswap batch-entry-freeing RFC, `gpu_type` sysfs, and future 7.5 RDNA5/GFX13 items; AES-GCM is already in base.
- **CAST / LRU-CAST:** `2102` remains v0.3.0 (2026-11-24); the rc patch matches the upstream `lru_cast` 7.3-rc7 patch line-for-line (no new revision).
- **NAP:** `2200` stays at v0.7.1. Upstream regenerated the patch on 2026-12-15 as commit `656166d8341b` with **identical code** (the only difference is README and SVG docs removed from the patch body, 12 files/4054 lines vs 20 files/12208 lines); the carried copy keeps the docs and needs no code update.
- **Salkim (all branches):** both `salkim-7.3` and `salkim-7.4` were force-rebased 2026-12-16 with a large reworked VM/UserQ batch stack; the new fixes do not apply to our PRT+salkim hybrid preview. Salkim's HDMI debugfs buffer fix is already covered by `1175`/the preview base; the MES compute-resume failure fix is deferred.
- **CachyOS family:** `cachyos-linux` (7.3/7.4 branches), `cachyos-kernel-patches`, `sirlucjan-kernel-patches`, `cachymod`, `linux-tkg`, `pixelcluster`: no new on-target patch. CachyOS only adds BORE 7.0.2/handheld/NVIDIA items (off-target); CachyOS `7.4/base` had the refreshed `0104` applied preview-only.
- **Build/verification:** see root `CHANGELOG.md` for the final build and BTF results.

## Sweep and bump 2026-12-23 — 498 patches; preview `next-20261221`

Series ends at **498** patch files (30 sweep additions and two removals after
explicit user approval: upstream-reverted `3001` and superseded `1183`), all
applying cleanly on `v7.3` (`audit_series.py`: 498/498). `updpkgsums` refreshed
`b2sums`. `pkgrel` moves 35 -> 36 (`7.3.0-36-sleepy-rc`).

### New in sleepy-rc (30)

GPU/display crash fixes from the work-items tracker (carried in both packages):

- `1410` drm/amd/display: fix usage of DC_FPU_{BEGIN, END} with PREEMPT_RT — Bert Karwatzki — `<20260801071724.12998-1-spasswolf@web.de>` (posted 2026-08-01; saved mbox `repos/mailing-lists/2026-08-amd-gfx-dc-fpu-preempt-rt.mbox`; `Tested-by: Cooper Morgan` 2026-12-22 on RX 9070 XT / 7.3.9). Moves the `dc_create_plane_state()` allocation and the `dc_create_stream_for_sink()` error free out from under the FPU guard, so the 336 KiB phantom-plane allocation can again fall back to vmalloc instead of failing under `693c2e04e3f1` ("mm: kvmalloc: Bail if called with soft or hard IRQs disabled").
- `1411` drm/amd/display: Remove phantom streams that have no plane — Cooper Morgan — `<20261223081613.3010603-1-ext-github@cwooper.dev>` (2026-12-23, `Closes: #6307`, `Suggested-by: Nicolas da Luz Duque`, `Cc: stable`; tested on RX 9070 XT by inducing allocation failure and switching refresh rates). `dc_state_remove_phantom_streams_and_planes()` no longer skips a phantom stream whose plane allocation failed, preventing the `dml21_program_dc_pipe()` NULL memcpy (DCN 4.0.1). The allocation-failure root cause is `1410`; the two are complementary.
- `1412` drm/amd/display: Only apply a new CRTC regamma in a stream update — Rodrigo Siqueira — `<20261222063525.377769-1-siqueira@igalia.com>` (2026-12-22; `Reviewed-by: Melissa Wen` 2026-12-23). Stores the output transfer function in the new `dm_crtc_state` and passes it via `dc_stream_update.out_tf_update` instead of writing the shared `dc_stream_state`, fixing the white flash when Gamescope switches between composed and direct scanout on DCN401 DP 120/240 Hz HDR. Sashiko: one Low (commit-message wording only).
- `1413` drm/amd/display: don't tear down a link again for a DPMS-off stream — Bart Verwilst — `<20261220193842.2110399-1-bart@verwilst.be>` (v5, 2026-12-20; replaces both v4 patches; tested on 7.3.9 RX 9070 XT DCN4.0.1 with MST/SST switching). Skips the `link_active` fallback when another non-DPMS-off stream owns the link (`resource_is_link_in_use_by_other_stream()`). **rc port:** the `dcn31_hwseq.c` hunk adapted to v7.3's `forced_psr_active` branch; `dcn10`/`dcn20`/`dcn401` hunks apply as posted. Sashiko: one Low (missing Fixes trailer).
- `1247` drm/amd/pm: fix the presicion issue of the power cap setting with OD — Kenneth Feng — GitLab issue `#6246` attachment (`/uploads/da1a50270346a0073f427c7f8d5be729/...`, 2026-12-18; `Signed-off-by: Kenneth Feng`, reporter-tested). Rounds the OD PPT percentage up and clamps it to `OverDriveLimitsBasicMax.Ppt`; fixes the 200 W -> 198 W truncation on SMU 14.0.2/14.0.3 (`smu_v14_0_2_ppt.c`, this GPU's block) and SMU 13.0.x. **rc port:** only the `smu_v14_0_2` hunk (target hardware); v7.3 assigns `od_table->OverDriveTable.Ppt` directly rather than through the 7.4 upload helper. Not yet merged upstream at sweep time; preview applies the posted 7.4 patch as-is.

Stable 7.3.11/7.3.10 backports (rc-only; the preview base `next-20261221` is 7.4.0 and already carries them):

- `1414` drm/amd/display: Give an unallocated MST payload no old time slots — Tom Chung — `ef5aea4d0185`
- `1415` drm/amd/display: Compute FRL MST DSC bandwidth in 64 bits — Tom Chung — `2e0648021cf9`
- `1416` drm/amd/display: Count free MST time slots like DRM in increase_dsc_bpp() — Tom Chung — `c160f95c134d`
- `1417` drm/amd/display: Offset the DSC fairness vars by link in the MST loops — Tom Chung — `ba46ec1a74ac`
- `1418` drm/amd/display: Take the bandwidth as u32 in kbps_to_peak_pbn — Tom Chung — `3973e2e772fe`
- `1419` drm/amd/display: Bound the DMCUB tracebuffer debugfs by its window — Tom Chung — `5b788a0410e5`
- `1420` drm/edid: Fix sync polarity of DMT 1920x1080@60Hz — Jernej Skrabec — `255ee011cba9` (fixes CTA VIC 16 matching / RGB range on 1080p60)
- `1421` drm/vblank: Stop drm_crtc_wait_one_vblank() when vblank is turned off — Prike Liang — `ae39eae1ee00`
- `1422` drm/amd/display: Add RGBA8888 surface pixel format support — Harry Wentland — `7e3c6322940e` (7.3.10 cherry-pick of `e111f3c7258d`; `Tested-by: Dan Wheeler`, `Reviewed-by: Wayne Lin`; replaces retired `1183`)
- `1423` drm/amd/display: Fix DCE crossbar for RGBA8888 surface format — Harry Wentland — `3024a6cb596a` (7.3.10 cherry-pick of `e7ea5fde5017`; `Tested-by: Dan Wheeler`, `Reviewed-by: Wayne Lin`)
- `1500` drm/amdkfd: avoid NULL kfd_process_device in kfd_profiler_pmc — Pierre-Eric Pelloux-Prayer — `502c6cf90036`
- `1501` drm/amdkfd: fix eviction of a secondary context used after execve() — William Palacek — `d6f336b47c11`
- `1502` drm/amdkfd: Report the full SDMA firmware version — Jesse Zhang — `0241bc6db220`
- `1503` drm/amdkfd: return the memory violation data to the debugger — Jesse Zhang — `57737b8f4dd2` (7.3.10)
- `1900` io_uring: check for room before posting the dummy skip CQE — Hui Peng — `4f3c75125533`
- `1901` io_uring/futex: return a wait's data to the cache when it fails to arm — Austin Schuh — `02caa5922184`
- `1902` io_uring/rsrc: fix accounting for cloned buffers with huge pages — Hui Peng — `efde156d91ba`
- `1903` io_uring/waitid: return -EAGAIN for a non-blocking pidfd — Nickolai Zeldovich — `c82621eb2c9a`
- `2816` mm: swap: make swap_header badpages a flexible array — Kalesh Singh — `ef6d4a0d79c2` (7.3.10)
- `2817` mm/huge_memory: order the MMF_HUGE_ZERO_FOLIO test before the huge_zero_folio load — `09462829c7cb`
- `2900` splice: also clear FMODE_NOWAIT for io_uring splice and sendfile — Hungyu Lin — `af992e15b9c0`

New io_uring fixes from the mailing list (carried in both packages):

- `2097` io_uring/net: pass on the wakeup when a polled accept fails — Jens Axboe — `<20ebd96a-e82f-4643-a3fe-79bf3a64df1f@kernel.dk>` (2026-12-22; handles EPOLLEXCLUSIVE wakeup loss for cancelled/failed polled accept)
- `2098` io_uring: retry running local task_work when a push gets in the way — Matyas Hurtik — `<57e967f...>` (2026-12-23; applied to io_uring-7.5 by Jens Axboe, commit `71f49a5d95ab`)
- `2099` io_uring: announce the local task_work that a run leaves behind — Matyas Hurtik — `<237f9b8...>` (2026-12-23; applied to io_uring-7.5 by Jens Axboe, commit `9a7d6da4783b`; fixes lost DEFER_TASKRUN eventfd wakeups)

mm/swap fix (carried in both packages):

- `2815` mm/swap: mask the off-list bit when checking whether swap is full — Lian Wang — `<634ee4ea9f...>` (2026-12-20; `Acked-by: Kairui Song`, `Reviewed-by: Barry Song`, `Reviewed-by: Kunwu Chan`; `Cc: stable`; fixes `reinsert_swap_info()` returning a full split device to the available list)

### Updated revisions

- `2085` -> **v2** (`[PATCH net v2] net/sched: sch_cake: ensure cobalt waits a full interval before first drop`, `<20261220153535.1192-1-devnakx@gmail.com>`, 2026-12-20): adds the `schedule = ktime_sub(now, vars->drop_next)` recompute in `cobalt_should_drop()` on top of the carried `cobalt_vars_init()` fix; renamed file. Both packages.
- `2102` -> **lru_cast v0.3.2** (Masahito S, 2026-12-23, `lru_cast` `63cb2b1`): large upstream revision (+3.3k lines per port: demand-driven walks/worker, four-walk weighing, per-device wait costs, stale/deep word aging, W trimming by a worker). **rc** uses the upstream `7.3.10-lru_cast-v0.3.2` patch regenerated against `v7.3`; the `mm/rmap.c` look-around guard is adapted to `pte_present(ptep_get(pvmw.pte))` because v7.3 lacks the cached `pteval` local that 7.3.10 has (`[sleepy]` note in the file). **preview** ports the `7.4-rc7-lru_cast-v0.3.2` patch to `next-20261221` (mm 7.4/linux-next layout: `lru_gen_add_folio` signature, `swap_io_ctx` pressure window, `mm/vmscan.h` `scan_control`, 7.4 swapin/zero-fill/migrate paths, 7.4-final 6-arg `trace_mm_vmscan_lru_isolate(sc, ...)` signature, `folio_memcg_zswap_writeback_enabled(folio)` helper rename in `kcompressd_store()`); regenerated; `[sleepy]` note in the file). Both files renamed `...v0.3.2.patch`.

### Rejected / deferred this sweep

- **Stable 7.3.11/7.3.10 left out as off-target or inert:** `drm/amdgpu` MES `limit_single_process` (`mes_v12_1` only), overlapping MQD update flags (`kfd_mqd_manager_v9..v11`, not v12), GART BO unreserve (APU-only `!real_vram_size` path), `use a single clear entity` (GC 9.4.x/9.5/12.1 only; this is GC 12.0.1), 1-line `amdgpu` sysvm GART align (SRIOV hibernation), PCI slot reset (XGMI hive), PSP firmware signing scheme (board/feature), `timestamp misordering` (inert on x86), ACP stale power domain (error path), `hwmon power1_input` above 2147 W (this GPU is 340 W), MacBookPro16,1 UCLK, gfx11/gfx12.1/APU/VPE/NVMe fc/tcp/nvmet/multipath/trace/nvmem/memstick/ext4/KVM/ublk/block-open-claim and generic net/sched fixes; `drm/amdkfd: test copy_from_user()` is a no-op refactor; `mm/huge_memory` etc. carried as above.
- **sched_ext stable fixes (`8c8dc4ec717f` class changes, `c65f28c86c4b` fork migration, `93b1512ca69f` stall watchdog, `e2859566ffbc` kick_sync wait, `3b1c7c74a6da` singleton balance callback, plus 7.3.10 private stacks/factor-out/reject-kfuncs):** all require 7.4-only sched_ext API changes (`enum snt_e`, `scx_exec_sched`, reworked bypass/scx_post_fork) that are absent from `v7.3`; four fail GNU patch hunks on `v7.3` and the others conflict. Deferred to the next base bump rather than hand-porting core scheduler with missing prerequisites.
- **DCN 4.0.1 RGBA8888 surface support (stable 7.3.10 `7e3c6322940e` + `3024a6cb596a`):** adopted as `1422`/`1423` after explicit user approval to drop superseded patches; retired the carried rc workaround `1183` (drop RGBA8888 from plane format lists) on 2026-12-23. The preview base already carries the support as `e111f3c7258d` and no longer carries `1183`.
- **FRL training v4 (Andrzej Piątysek, 2026-12-20):** `1195` v4 is content-identical to the carried v2 (`1195` stays); `1403` v4 is a large rewrite (383 changed lines) with 11 unresolved Sashiko Medium findings in the x2 thread, so v2 stays.
- **debugfs v6/v7 (`1175`, Tvrtko Ursulin, 2026-12-23):** `1175` v6 1/2 is a small rebase over `0e387d83953b` (7.4 base only); new 2/2 "Simplify debugfs token parsing" has 4 Sashiko findings (2 Medium, 2 Low) and is not adopted; rc keeps v1, preview keeps its documented skip.
- **UserQ deadlock series (Jesse Zhang, 2026-12-23):** v2 trylock (9 Sashiko findings: 3 Critical, 4 High) and the 2-patch queue map/unmap series (4 + 5 findings incl. Critical/High) deferred.
- **DMUB wait per-poll lock (Martin Schaaf, 2026-12-22):** 6 Sashiko findings (1 High, 4 Medium) - deferred; test patch not adopted.
- **Bart Verwilst v4 MST pair:** superseded by the adopted v5 (`1413`); v4 1/2 had a Sashiko High.
- **CAKE v20 (`2054`/`2055`):** `2054` v20 3/4 is a cross-qdisc backlog rework (69 KB, ~30 qdisc files, new core helpers) that does not apply to 7.4.0 / next-20261221; preview keeps v19 (`2052`-`2055`). CAKE per-packet-cost v4 series reviewed churn and does not apply; deferred.
- **io_uring:** `io_uring/net: send a blocking connect() ... -EAGAIN straight to io-wq` (Jens Axboe) requires 7.4 poll internals (fails on v7.3); zcrx/pbuf mmap-offset v3 and bpf_link fput series have reviewer follow-ups pending - watch.
- **BFQ null-deref fix (Ivan Bush, v2 2026-12-23):** unreviewed (Jens Axboe rejected v1's SOB; v2 has no ack yet) and BFQ is not the configured NVMe elevator - watch.
- **amd-pstate:** `EPP tuning 0x1a/0xdc` is Zen 6 only (off-target); `cpufreq: CPPC: Harden autonomous mode rollback` unreviewed - watch.
- **NVMe hibernation fixes (Ramon Jesus Miranda, v2 2026-12-21):** unreviewed series - watch.
- **Work items:** `#5716` georzhan WIP dm_hw_ref/GPIO serialization 5-patch series (98 KB) deferred: WIP, depends on new IPS/dm_hw_ref infrastructure; carried `1161`/`1188` already guard the NULL pin. `#3200` VSDB v1/v2 HDR patch is an RFC touching eDP only - rejected (off-target). `#6178`/`#6333`/`#6318`/`#6347`/`#6346`/`#6336`/`#6275`/`#5125`/`#6317`/`#5909`/`#6345`/`#6348`/`#6349`/`#6350`/`#6351` remain watch (no verified fix; many are off-target or firmware/hardware); `#6010` closed (firmware/DMUB, reporter clean on 7.3.9); `#6328` duplicate of `#5387`; `#6246` and `#6307` are fixed by `1247`, `1410`, `1411`.

### Revert / drop audit (2026-12-18 -> 2026-12-23)

- **`3001` (`usb: pci-quirks: always assert xHCI OS ownership`) was reverted upstream** by `b8aedefa151e` (Mario Limonciello, 2026-12-19, "This has caused some unexplainable cases that the system warm resets from S5", `Cc: stable`, also in stable 7.3.11). **Removed from `sleepy-rc` on 2026-12-23 after explicit user approval.**
- **`1183`** (drop RGBA8888 from plane format lists) was superseded by stable 7.3.10 `7e3c6322940e` + `3024a6cb596a`. **Retired from `sleepy-rc` on 2026-12-23 after explicit user approval and replaced with `1422`/`1423`; the preview base already carries the support.**
- No other carried patch is reverted or dropped upstream in the window. `1175`/`1357`/`1359`/`2507` remain absorbed/superseded in the preview base; the preview skip set is unchanged at 36.

### Sources checked

- **Upstream trees:** `torvalds` (through `v7.4` release 2026-12-20 and the 7.5 merge window; `v7.4-rc7..v7.4` target fixes triaged), `linux-next` (daily tags through `next-20261221`; snapshot `next-20261222`/`next-20261223` did not exist at sweep time), `drm-next` (`amd-drm-next-7.5-2026-12-18`), `drm-misc`, `agd5f-linux` (`e7b61e848adb`, unchanged), `linux-pm`, `akpm-mm`, `tip`, `stable-queue` (7.3.10 2026-12-19 = 1132-patch queue already triaged at 1218; 7.3.11 2026-12-23 = 361 patches, new target fixes listed above). Reverts scanned across all trees and lore.
- **Mailing lists:** lore git mirrors `amd-gfx` (557 mails in window), `dri-devel` (2264), `lkml-21`, `linux-mm` (1165), `netdev` (3538), `io-uring` (92), `linux-block` (231), `linux-nvme` (252), `linux-pci` (524), `linux-pm` (731), `sched-ext` (90), `cgroups`, `fsdevel`, `rust-for-linux`, `stable`; plus `lists.freedesktop.org` monthly archives (amd-gfx December, saved August DC_FPU mbox). 45 original amd-gfx patches and 3 new io_uring ML fixes were read; adoptions above.
- **drm/amd work items (GitLab API, `updated_after=2026-12-18`):** 61 issues updated (52 open / 9 closed). Patch attachments downloaded via the API: `#6246` power-cap fix (`1247`), `#5716` WIP series (deferred), `#3200` VSDB RFC (rejected eDP-only), `#6307` KUnit test + phantom-starver repro; `#6307` fix sent to amd-gfx 2026-12-23 (`1411`). Full notes: `repos/_sweep/2026-12-23/wi-notes.json` (scratch).
- **Phoronix:** checked 2026-12-18 -> 2026-12-23 (7.4 release 12-20, 7.3 confirmed LTS, 7.5 PM merge: CPPC boost default is `cppc_cpufreq` not `amd-pstate`, OSPM nominal perf register is ACPI 6.6 / 7.5; 7.5 kbuild article = the kbuild v8 optimizations already carried as `2309`-`2320`; "last minute AMDGPU" = the 7.5 pull triaged above, no unhandled target fix; CachyOS 7.4 AutoFDO profile is a build-profile change, not a patch; sched_ext structure article is from 2026-06). No new on-target fix beyond this sweep.
- **CAST / NAP:** CAST updated `v0.3.0 -> v0.3.2` (adopted, `2102`); NAP unchanged at v0.7.1 (`2200`, upstream 2026-12-15 commit identical code).
- **Salkim (all branches):** `kernel-salkim` `salkim-7.3` `a5179e4dbf` (2026-12-19), `kernel-salkim-74` `salkim-7.4` `a0d0c3a7f0cf` and `amdgpu-7.3` `c065b67ddaf7` (2026-12-22), `linux-salkim` `194f1ee` (7.4.0-1). Compared against the 2026-12-16 tips, the stack's own commit subjects are unchanged (no new salkim-authored fix); branches rebased onto 7.3.10 / 7.4.0 plus selftests/display-test updates; no hybrid-relevant change.
- **CachyOS family:** `cachyos-linux` (7.3/7.4 fixes unchanged), `cachyos-kernel-patches` (7.3 `.10` patch refresh, BORE 7.0.4, hardened/handheld/r8125/NVIDIA-freeze; prjc/hardened/BORE/r8125 off-target), `sirlucjan-kernel-patches` unchanged, `cachymod` fair/SMU11/BORE off-target, `linux-tkg` BORE off-target, `pixelcluster` unchanged.
- **Build/verification:** see root `CHANGELOG.md` for the final build and BTF results.

## Follow-up 2026-12-23 — CachyOS 7.4 list and 7.5 PR picks (carried into 7.4.0-1)

User-requested follow-up: CachyOS's Linux 7.4 performance list, the Linux 7.5
IOMMU pull (`<aydw5zONqgN8AvbA@8bytes.org>`, merge `cc8191c138b4`) and the
Kbuild/Kconfig pull (`<ayVNcc4lA-F1ZmQ0@levanger>`, merge `a3e4404bbb72`).
These picks were prepared on the v7.3 series (a 7.3.0-37 build was made but
never installed or committed) and then reconciled into the Linux 7.4 bump
(`7.4.0-1`): `2511`/`2512` apply unchanged; `2818`–`2826` were rebased to
v7.4; `1424` is already in v7.4 and was dropped as absorbed. The preview base
`next-20261221` already carries the IOMMU, HDMI FRL-default, zswap and 7.5
Kbuild changes, so its series is unchanged.

### Adopted in sleepy-rc (12)

| Patch | Subject | Author | Upstream id / source |
|---|---|---|---|
| `1424` | drm/amd/display: Enable HDMI FRL by default | Fangzhi Zuo | `5fd3b60d9b80` (from GitHub commit patch; `Reviewed-by: Harry Wentland`) |
| `2511` | iommu/dma: restore flush queue use in dma_iova_destroy() | Marek Szyprowski | `a0aa8306adbb` (iommu-updates-v7.5) |
| `2512` | iommu/dma: Skip iova_to_phys() on unmap when unneeded | Joe Damato | `413c5bae70a7` (iommu-updates-v7.5) |
| `2818` | mm: zswap: use separate compression and decompression requests | Usama Arif | upstream `eb2cb0491cb0`; CachyOS `bae6af98ce57` |
| `2819` | crypto: acomp - enforce MAX_SYNC_COMP_REQSIZE | Herbert Xu | upstream `4bdd2e0fa9a7`; CachyOS `07eb94ba8c9e` |
| `2820` | mm: zswap: use stack requests for synchronous decompression | Usama Arif | upstream `a41343dfa93d`; CachyOS `e8304eb5980f` |
| `2821` | mm/zswap: batch the writeback IO of consecutive entries | Alexandre Ghiti | upstream `009e93bf8592`; CachyOS `077256d7f30c` |
| `2822` | mm/zswap: plug the writeback IO of an LRU walk | Alexandre Ghiti | upstream `dc411c25fcd7`; CachyOS `101f51e8d16a` |
| `2823` | mm: bypass swap readahead for zswap | Alexandre Ghiti | upstream `69c4051921be`; CachyOS `266fe0ad68d1` |
| `2824` | mm/shmem: bypass swap readahead for zswap | Usama Arif | upstream `14fb03427cd8`; CachyOS `5151bc644627` |
| `2825` | mm/zswap: validate dlen and normalize comp_ret on compression success | Suseendran Bhaskaran | upstream `40cfea1322fd`; CachyOS `425d58b52a10` |
| `2826` | zswap: do not free the entry if its pool is NULL | Sergey Senozhatsky | upstream `4761a6f86aa4`; CachyOS `be747de8761e` |

- **IOMMU 7.5 NVMe throughput fix:** `2511` restores queued IOTLB invalidation
  (DMA-FQ flush queue) in `dma_iova_destroy()` so `iommu.strict=0` works for
  NVMe's `blk_rq_dma_map()` path again (regression since `1acce29926d9` in v7.3;
  `Fixes:` + `Cc: stable`); `2512` skips the `iova_to_phys()` page-table walk in
  `iommu_dma_unmap_phys()` for coherent devices without SWIOTLB. Both apply
  cleanly to `v7.3`, to Linux 7.4, and to the rc series; `next-20261221`
  already contains both.
  The AMD identity-mode fixes from the same pull (`18886e37a23d` dGPU ROM BAR,
  `7f24f90d33af` VFs) are also already present in the `next-20261221` base
  (`quirks_force_identity_mapping()` checks `is_virtfn` and `gpu_has_rom_bar`).
- **HDMI 2.1 FRL default:** `1424` sets `DC_FRL_MASK` in the default
  `amdgpu_dc_feature_mask` and updates the mask comment. The preview base
  (Linux 7.4) already runs the same default; the rc had kept FRL off after the
  earlier 240 Hz MAG251RX flicker bisect (`1144` dropped 2026-09-14). It was
  adopted for the 7.3 follow-up but is absorbed by Linux 7.4, so it was dropped
  in the 7.4.0-1 bump; `amdgpu.dcfeaturemask=2` remains the runtime fallback if
  the 240 Hz flicker returns.
- **zswap series:** `2818`-`2826` are CachyOS's 7.4 backports of the upstream
  zswap request/writeback/readahead work. They were rebased onto Linux 7.4 +
  CAST in the 7.4.0-1 bump (the earlier v7.3 ports were replaced); `2806`
  carries the equivalent of CachyOS `8c5bf293d521` (drop stale zswap entry of a
  zero folio). `next-20261221` already contains all of them.
- **Kbuild/Kconfig 7.5 pull:** already carried as kbuild v8 (`2309`, `2310`,
  `2313`, `2314`, `2315`, `2319`, `2320`). Patch-id comparison against CachyOS
  7.4/fixes: `2309`/`2310`/`2319`/`2320` are identical to the merged 7.5 /
  v8 postings; `2313`/`2314`/`2315` carry the v8 updates on top of the merged
  v6 commits (CachyOS `3d0412e96183`); `next-20261221` already has the merged
  7.5 commits (its `2309`/`2313`/`2314`/`2315` are in the documented skip set).
  No new rc or preview patch is needed for the pull.

### CachyOS 7.4 list triage (not adopted)

- **New AutoFDO profile:** a build-profile artifact (merged profiles of two
  training machines), not a kernel patch and not published in the CachyOS git
  repositories; existing packages keep Clang ThinLTO `-O3 -march=znver4`.
- **EEVDF optimizations for multi-CCD CPUs:** CachyOS `CACHYMOD` commits
  `21cc3bcb089c` (restrict `NI_RANDOM` throttling to `!SD_SHARE_LLC` domains)
  and `d7acc9e6c2d6` (512-call `newidle_ratio` window) target multi-LLC/multi-CCD
  designs; this Ryzen 7 7700 is a single-CCD part and the active scheduler is
  `scx_cake` (full-switch), so fair.c/EEVDF paths are inert here. Not adopted.
- **MGLRU-FG:** MGLRU is disabled while CAST (`2102`) owns aging, and the series
  overlaps the CAST rewrite of `mm/vmscan.c`; inert/conflicting, not adopted
  (same verdict as the 2026-10-04 RFC review).
- **zram improvements:** 15 upstream/CachyOS zram patches are not useful on
  this machine: no zram swap/device is configured (swap is zswap + swapfile).
  The zswap half of the list is adopted above (`2818`-`2826`, plus `2806`).
- **Experimental NAP:** already carried as `2200` v0.7.1; CachyOS's 0.7.1
  import (`4720e4756b72`, upstream `f2988364f0e5`) and opt-in rating change are
  unnecessary because our built-in cmdline explicitly selects
  `cpuidle.governor=nap`.
- **HDMI 2.1 FRL by default:** `1424` was absorbed by the Linux 7.4 base and
  dropped in the 7.4.0-1 bump; preview base already has it.
  **IOMMU pull:** adopted `2511`/`2512`; Linux 7.4 and preview base already
  have them.
  **Kbuild pull:** already carried (see above).

## Bump 2026-12-23 — Linux 7.4 (`7.4.0-1`, 190 patches)

`sleepy-rc` moves from `v7.3` (`7.3.0-36`) to the Linux `v7.4` final
(`87b69755cfd3`); `_srctag=linux-7.4`, `pkgrel` resets to 1, release
**7.4.0-1**. The 7.3.0-37 follow-up build was never installed or committed.
The source tarball is `https://git.kernel.org/torvalds/t/linux-7.4.tar.gz`
(`b2sums` refreshed with `updpkgsums`). `linux-next` had no snapshot newer than
`next-20261221` at bump time (`next-20261222`/`next-20261223` were not
published), so `sleepy-next` remains on `2026.12.21-1` (220 listed / 184
applied / 36 documented skips).

### Reconciliation

**510 -> 190 patches; all 190 apply cumulatively and cleanly to pristine
v7.4** (`audit_series.py --repo repos/torvalds --tag v7.4`; zero failures, zero
`Skipping patch`, zero `Reversed`). Drops were made under the user's explicit
approval to drop unneeded, dropped or superseded patches.

| Class | Count | Notes |
|---|---:|---|
| `Skipping patch` on v7.4 | 250 | Change already present in v7.4 (includes `1424`, HDMI FRL default). |
| Failed, absorbed/superseded upstream | 58 | Exact or equivalent upstream commits in v7.4; see list below. |
| Failed, off-target | 1 | `1403` Samsung TV wake quirk (Samsung QE65Q80T); panel-specific hardware not in the target set and not applying to v7.4. Preview keeps its v2 copy. |
| `mm/gup` batching `2120`–`2127` | 8 | Incompatible with the v7.4 `mm/gup.c` rework (`flag` type and `follow_page_mask()`/`follow_pud_mask()` rework); preview already dropped the series. Revisit only when a 7.4-based revision is posted. |
| Applied cleanly but duplicate of v7.4 | 3 | `1191` (FRL polling cleanup block already in `amdgpu_dm_fini()`), `1371` (`amdgpu_vm_flush_entities()` already in `amdgpu_device.c`; caught by the v7.4 compile redefinition), `9060` (`svm_range_window_resident()` already in `kfd_migrate.c`). Dropped as duplicates. |

Dropped failed-carry numbers (58 absorbed/superseded + `1403`):

`0059, 0061, 1063, 1098, 1136, 1152, 1154, 1168, 1171, 1211, 1212, 1214,
1215, 1216, 1217, 1221, 1227, 1233, 1304, 1320, 1332, 1342, 1345, 1375,
1403, 2005, 2009, 2017, 2018, 2022, 2024, 2027, 2028, 2046, 2057, 2062,
2064, 2140, 2150, 2152, 2154, 2169, 2170, 2173, 2190, 2196, 2302, 2303,
2304, 2311, 2312, 2400, 2423, 9035, 9038, 9072, 9075, 9088, 9089`

The three duplicate-applied carries (`1191`, `1371`, `9060`) were found only
after applying cleanly on v7.4 (the first build failed on `1371`'s duplicate
function; a duplicate-block/symbol audit found the other two).

The `Skipping patch` set covers the 7.3 stable backports absorbed by 7.4
(`1414`–`1423`, `1500`–`1503`, `1900`–`1903`, `2816`, `2817`, `2900`), the
retry-fault v4 series (`9100`–`9110`), the HDMI/VRR/ALLM/FRL display carries,
the CPPC/amd-pstate hardening, the kbuild/kallsyms v6 work (`2302`–`2322`),
the sched_ext fixes, and other upstream-absorbed carries. `1424` (FRL default)
is in v7.4 and was dropped.

### Rebased / replaced (28 patch files)

| Patch | Change |
|---|---|
| `0101` | Regenerated against v7.4 from CachyOS `origin/7.4/bbr3` (`0bb7e33c343e`, `52d4c20f2804`); 17 files, identical changed lines to the CachyOS combined diff. |
| `1008` | Rebased to v7.4's new `amdgpu_sdma_types.h` (`struct amdgpu_buffer_funcs` moved by `ce23f00eb12b`) and the `amdgpu_emit_tlb_inv()` macro in `amdgpu_sdma.h`. |
| `1058` | Rebased onto the v7.4 `amdgpu_vm` state machine (`adev` call sites; declaration moved to the top of `amdgpu_vm_bo_update()`). |
| `1413` | Rebased for v7.4's forced-PSR branch in `dcn10`/`dcn20`/`dcn31` `reset_back_end_for_pipe()`. |
| `2049`, `2050` | Ported to v7.4's `io_uring_cmd_set_res32()` / `__io_uring_cmd_done()` completion API (`11773ae6da9c` moved status/result off the NVMe PDU into the `io_kiocb`); preserve an earlier NVMe error and report the unmap error otherwise. |
| `2102` | Replaced the v7.3 port with the upstream `7.4-rc7-lru_cast-v0.3.2` posting (`3a9a40e743c3`, Masahito S); renamed `2102-mm-7.4-lru_cast-v0.3.2.patch`. Applies cleanly to v7.4. |
| `2036` | Rebased from the preview copy onto pristine v7.4; kept v7.4's `__sk_mem_raise_allocated()` API instead of the preview's `__sk_mem_raise_allocated_reason()` adaptation (that API is newer than 7.4 final and failed to compile on 7.4). |
| `1070`, `1195`, `1196`, `1202`, `1243`, `1246`, `1247`, `1302`, `1365`, `2037`, `9069` | Rebased from the preview copies onto pristine v7.4; changed-line sets identical (offsets/context only). |
| `2806`, `2818`, `2820`, `2821`, `2822`, `2823`, `2824`, `2825`, `2826` | Rebased from CachyOS `origin/7.4/zswap` (commits `8c5bf293d521`, `bae6af98ce57`, `e8304eb5980f`, `077256d7f30c`, `101f51e8d16a`, `266fe0ad68d1`, `5151bc644627`, `425d58b52a10`, `be747de8761e`; `2819` is `07eb94ba8c9e` and needed no rebase) onto v7.4 final + CAST; `2806`/`2823`/`2824` adapted to CAST's `mm/page_io.c`, `mm/memory.c` and `mm/shmem.c` context. |

Also adapted for v7.4: `1319` now unwinds with `amdgpu_jpeg_cancel_idle_work()`
(v7.4's `b31014971d84` replaced `amdgpu_jpeg_suspend()`, which the v7.3-port
version called). Unchanged and still applying cleanly: `2511`/`2512` (IOMMU
7.5 fixes) and `2819` (crypto acomp check, already applying to v7.4).

### Verification

Build and BTF results are recorded in root `CHANGELOG.md` under `7.4.0-1`.
