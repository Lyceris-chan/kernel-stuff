# Triage: what disqualifies a candidate

Ways a patch that applies cleanly can still do nothing or cause harm.

## Contents

- [This machine's IP blocks](#this-machines-ip-blocks)
- [Wrong-chip traps](#wrong-chip-traps)
- [Inert-under-config](#inert-under-config)
- [Upstream reverts](#upstream-reverts)
- [Provenance](#provenance)
- [Apply checking](#apply-checking)
- [Base mismatch](#base-mismatch)

## This machine's IP blocks

Verify via hardware IP discovery and `amdgpu_smu.c` dispatch — dmesg's generic
`<smu_v14_0_0>` label is the family block name, not the PowerPlay table version:

```bash
head -n1 /sys/class/drm/card*/device/ip_discovery/die/0/*/*/0/{major,minor,revision}
sudo dmesg | rg -i 'detected ip block'
```

| Block | This machine | Not this machine |
|---|---|---|
| GPU core | `gfx_v12_0_0` (GC 12.0.1) | `gfx_v12_1` (GC 12.1), `gfx_v9_4_2` (CDNA) |
| Display | **DCN 4.0.1** (`dcn401`) | `dcn42`/`dcn42b`, `dcn50`, `dcn60`, `dcn30` |
| SMU | **`smu_v14_0_2`** (`MP1 14.0.3`, `SMUIO 14.0.2`, shared `smu_v14_0.c`) | `smu_v14_0_0` (Strix Halo), `smu_v14_0_1` |
| PSP | `psp_v14_0_0` (`MP0 14.0.3`) | — |
| SDMA | `sdma_v7_0_1` | `sdma_v7_1` |
| VCN | `vcn_v5_0_0` | `vcn_v4_*` |
| CPU | Zen 4, `amd-pstate` on CPPC | Intel, ARM/SoC |

Reject datacenter files (`aqua_vanjaram.c`, `soc_v1_0.c`, `gfx_v9_4_2.c`,
`kfd_int_process_v9.c`).

## Wrong-chip traps

Patches targeting a sibling IP file pass apply checks, compile, and never execute:

- `dcn30_apply_idle_power_optimizations()` (DCN 3.0) vs `dcn401_apply_idle_power_optimizations()` (`dcn401_init.c`).
- `smu_v14_0_0_ppt.c` (IP `14.0.0`/`14.0.1`, Strix Halo) or `amdgpu_sriov_vf()` guards vs `smu_v14_0_2_ppt.c` (`smu_v14_0_2_set_ppt_funcs()`) and shared `smu_v14_0.c`.
- `gfx_v12_1.c` vs `gfx_v12_0.c`.
- `dcn42_hwseq.c` (Strix APUs under `AMDGPU_FAMILY_GC_11_5_0`).

Verify `drivers/gpu/drm/amd/` targets against dispatch before adopting:

```bash
rg -n 'IP_VERSION\(12, 0|IP_VERSION\(14, 0, [23]\)' \
  repos/torvalds/drivers/gpu/drm/amd/amdgpu/amdgpu_smu.c \
  repos/torvalds/drivers/gpu/drm/amd/amdgpu/amdgpu_discovery.c
```

## Inert-under-config

| Subsystem | Status here | Consequence |
|---|---|---|
| `kernel/sched/ext/` (`scx_cake`) | **live** scheduler (`switch_all=1`); BORE retired | `sched_ext` is live; `fair.c` EEVDF paths do not run while `scx_cake` owns tasks |
| MGLRU (`mm/vmscan.c` `lru_gen`) | inert while `lru_cast` (`2102`) runs active | `mm/mglru` patches do nothing unless `lru_cast` is off |
| ASPM | `pcie_aspm=off` on cmdline | ASPM refactors are inert |
| SME | `CONFIG_AMD_MEM_ENCRYPT=y`, SME inactive | `mem_encrypt.c` fixes unreachable |
| `select`ed symbols | `RESCTRL_FS`, `SND_INTEL_NHLT`, `PCI_TSM` (`CRYPTO_DEV_SP_PSP=y`) | re-enabled by `make all` even if disabled in `prepare()` |
| `--set-str` on removed symbol | — | silently no-ops |

## Upstream reverts

```bash
git -C repos/torvalds log --all --oneline --grep='Revert' --since=<date>
zcat /tmp/amd-gfx-*.txt.gz 2>/dev/null | rg '^Subject:.*Revert' | sort -u
```

If AMD reverts its own fix (as with DCN4 flip-schedule `9051`/`9052`), drop the
carried copy too.

## Provenance

Require a named human author, `Signed-off-by`, and traceable commit SHA or
Message-ID (`Assisted-by:` / `Co-developed-by:` allowed; never fabricate diffs).
Maintainer `Signed-off-by` (e.g., Alex Deucher, Mario Limonciello) signals
upstream readiness.

## Apply checking

Always run both:

```bash
git -C <tree> apply --check "$cand"
patch -d <tree> -p1 --forward -F2 --dry-run < "$cand"
```

Read the full output, not just `$?`: `Skipping patch` / `Reversed …` is an
inert no-op, and a missing `<tree>` makes `patch` print `Can't change to
directory` and exit `0` — assert `<tree>` exists first. If a patch touches a
file absent from the base, strip that file's hunks + stats line and record it in
`PATCH_SOURCES.md`.

## Base mismatch

Test both directions before adopting a newer revision:

- Fails **both** directions → targets post-base API changes (e.g., `gso_segment`
  signature changes, `in_nmi()` kfunc guards); keep current patch and defer to
  the next version bump.
- Reverse-applies cleanly → already carried (resend under a higher `vN` label).
