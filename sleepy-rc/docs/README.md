# linux-sleepy-rc

`linux-sleepy-rc` is a custom Arch Linux kernel for one machine: an AMD
Ryzen 7 7700 (Zen 4) desktop with a Radeon RX 9070 XT (Navi 48 / RDNA 4). It is
built from **mainline Linux 7.4** plus a sanitized
[CachyOS](https://github.com/CachyOS/linux-cachyos) patchset, in a 234-patch
series. It is not a general-purpose kernel.

**Base version:** `7.4.0-3` · **Artifact:**
`linux-sleepy-rc-7.4.0-3-x86_64.pkg.tar.zst`

## Target hardware

| Component | Hardware | Kernel identifiers |
|---|---|---|
| CPU | Ryzen 7 7700 (Zen 4) | `MZEN4`, `amd-pstate`, `CPPC`, `k10temp` |
| GPU | Radeon RX 9070 XT (Navi 48) | `gfx1201` (GC 12.0), `DCN401` (DCN 4.0.1), `SMU14`, `PSP14` |
| NIC | Realtek RTL8125B | in-kernel `r8169` |
| NVMe | Phison E16 PCIe 4.0 | `kyber` (`bfq`, `mq-deadline` built) |
| Scheduler | **`scx_cake`** (sched_ext) | `CONFIG_SCHED_CLASS_EXT=y`, `CONFIG_EXT_SUB_SCHED=y`; BORE unset |
| CPUIdle | NAP governor | `CONFIG_CPU_IDLE_GOV_NAP=y` |

## Highlights

- **Clang ThinLTO `-O3 -march=znver4`** via the kernel.org ClangBuiltLinux
  pre-built LLVM 23.1.7.
- **lru_cast v0.3.2 (CAST)** page eviction — Masahito Suzuki's successor to
  LRU-MARIE, carried as `2102`. It keeps Marie's per-PFN state array, SIMD PTE
  walker, rmap-fed bloom filter, look-around, kcompressd and clean-file floor,
  and ranks pages with a measured, self-tuning LRFU key. v0.3.2 adds
  demand-driven walks/worker, four-walk weighing, per-device wait costs,
  stale/deep word aging and worker W trimming, with per-lruvec reclaim and a
  runtime switch at `/sys/kernel/mm/lru_cast/enabled`. Both packages carry
  v0.3.2; the preview applies a port of the same patch to the linux-next base.
- **zswap request and writeback improvements** — separate compression and
  decompression acomp requests, stack requests for synchronous decompression,
  batched and plugged writeback, and swap-readahead bypass for zswap and shmem
  (`2818`–`2826` with `2806`).
- **BBR3** default + CAKE SQM via `net-tune`; ACPI CPPC hardening + per-core EPP
  boost for `amd-pstate`.
- **DCN4 display work**: HDMI FreeSync/VRR/ALLM, colorops, and the upstream
  HF-VSDB MCCS fix.
- **kbuild build-speedup series**. Build parallelism is `_jobs=16` in the
  PKGBUILD. It was briefly capped at 8 after an rc4-7 build thrashed — but that
  measurement was taken with MARIE's swappiness clamp cleared, so the machine
  was already thrashing before the build started, and the kills blamed on
  parallelism were in the patch phase, before any compilation. Re-measured
  against the fixed policy, `MemAvailable` never fell below 19 GB at `-j16`.
  Note the build is dominated by its serial stages: `-j8` takes 6m22s and
  `-j16` 6m03s, so the job count is not a meaningful speed lever.
- **userq hardening** — Zhu Lingshan's kref lifecycle series closes use-after-free
  races in the user-queue submission path (`9062`–`9071`).
- **sched-ext fixes** — the batch that closed a use-after-free (an error raised
  before the scheduler finished enabling left it running but undisableable) and
  a NULL sub-sched dereference in the compat kfuncs. Those landed upstream in
  `v7.3-rc4` and are no longer carried as patches.
- **zswap + swapfile** — a zstd-compressed pool in RAM in front of a 16 GiB
  swapfile on the NVMe. Chosen because its drain is automatic: the shrinker
  writes pool entries back to the entry's own swap device, so a real file
  behind the pool keeps anonymous pages reclaimable. zram's writeback never
  runs on its own, and `backing_dev` rejects a file outright.
  `swap-stack/` carries the userspace side. It replaced an xswap device on
  2026-09-22 (series removed, 15 patches).
- **CAST ranking is active; the anon/file split is held file-first.**
  `vm.swappiness` stays **1**, which CAST treats as a promise: reclaim file
  down to the `clean_min_ratio` floor (10% of memory), then anon. That is the
  measured-correct policy for this workload — roughly 27 GB of largely-cold
  page cache against ~2.3 GB of live anonymous working set. Letting anon go
  first was tried under MARIE on 2026-09-22 and produced 201M anon steals,
  192M anon refaults and PSI `full` at 16%. CAST's own measured split sits
  behind that promise: setting `vm.swappiness` to `60` would enable it, but
  that is a user decision, not a default. The LRFU ordering, per-lruvec
  reclaim, kcompressd and the clean-file floor all remain active. See
  `../swap-stack/README.md`.

## Build and install

```bash
cd sleepy-rc
rm -rf src pkg
updpkgsums          # after any source=()/patch edit
makepkg -f -s -c
sudo pacman -U linux-sleepy-rc-<version>-x86_64.pkg.tar.zst \
               linux-sleepy-rc-headers-<version>-x86_64.pkg.tar.zst
```

Name the packages explicitly instead of globbing
`linux-sleepy-rc-*.pkg.tar.zst`: older builds stay in this directory, so the
glob installs several versions at once.

Pacman regenerates the boot entry itself. The hook
`/usr/share/libalpm/hooks/sdboot-kernel-update.hook` fires on
`usr/lib/modules/*/vmlinuz` and runs `sdboot-manage autogen`; the `mkinitcpio`
hook rebuilds the initramfs in the same transaction. To do it by hand, run
`sudo sdboot-manage autogen`.

This machine boots **systemd-boot**, so there is no `grub-mkconfig` step. The
effective default entry comes from an EFI variable, not from
`/boot/loader/loader.conf` — check it with `bootctl status`, which is
authoritative, rather than by reading that file.

The build prompts for CAKE SQM speeds (default on, 80/80 Mbit); non-interactive
builds install the shipped config.

## Kernel command line (baked in)

```
cpuidle.governor=nap amd_pstate.epp_boost=1 pcie_aspm=off amdgpu.aspm=0 amdgpu.runpm=0 amdgpu.dcdebugmask=0x800
```

`pcie_aspm=off` + `amdgpu.aspm=0/runpm=0` are the drm/amd !5538 SMU bus-drop
stopgaps (DPM stays on). `cpuidle.governor=nap` activates the NAP governor, and
`amd_pstate.epp_boost=1` enables the per-core EPP boost.

`amdgpu.dcdebugmask=0x800` disables the DCN4 idle power states. The 7.2 line
dropped it after the display "box" turned out to be a COSMIC compositor bug,
and the rc3 line re-added it while bisecting the MSI MAG251RX flicker at
1920x1080@240Hz (worst under cursor movement). The flicker itself stopped in
rc3-9: patch `1164` restores the rc2 MCCS clear so the MAG251RX is no longer
advertised as VRR-capable, matching the cachyos-rc kernel that was verified
clean on this monitor. The mask stays because it reduced the flicker frequency
before that fix and covers the clock-gated HUBP flip-pending misread: when the
HUBP is clock-gated, `hubp2_is_flip_pending()` reports no pending flip, so flip
completion can arrive before the hardware latches (AMD's `f64a9be56536`
concedes the gap). It costs idle power; drop it if a proper DCN4 flip-pending
fix lands.

## Patch series

234 patches after the Linux 7.4 rebase (the 7.4 base absorbed most of the
previous 510-patch series; see `PATCH_SOURCES.md`). The 2026-12-29 sweep added
35 rc patches: GPU/display/io_uring/mm fixes and 18 `queue-7.4` io_uring
backports that are already in the preview base. `PATCH_SOURCES.md` is the
authoritative per-patch ledger.

| Range | Category |
|---|---|
| `0001–0049` | Handmade local (SMU14, DCN401, GFX12) |
| `0050–0099` | Upstream EDID/display ML patches |
| `0101–0113` | CachyOS squashes |
| `1000–1099` | GPU core (GFX12, GMC, SDMA, PSP, TTM, TLB) |
| `1100–1199` | AMD Display (DCN4, colorops) |
| `1200–1299` | AMD PM (amd-pstate, ACPI CPPC) |
| `1300–1399` | GPU core follow-ups (KFD SMI/VM/ioctl validation, CS validation) |
| `1400–1499` | AMD display follow-ups (VRR, color LUT, HDMI RGB range, DPMS, MST/DSC/DMCUB, EDID, vblank) |
| `1500–1599` | GPU core follow-ups II (drm/sched, amdkfd checkpoint/procfs, debugger) |
| `1900–1999` | Block / I/O follow-ups (io_uring, CAKE, 7.4-stable io_uring backports) |
| `2000–2099` | Block / I/O / network (bfq, mq-deadline, NVMe, io_uring, CAKE) |
| `2100–2199` | Memory and swap (zstd, lru_cast, zswap) |
| `2200–2299` | CPU idle (NAP) |
| `2300–2399` | Build system / kbuild |
| `2400–2499` | Core scheduler (non-CachyOS) |
| `2500–2599` | x86 / arch / PCI / IOMMU core (x86/mm SafeRET) |
| `2600–2699` | Time / timers |
| `2800–2899` | Memory / swap and zswap follow-ups |
| `2900–2999` | VFS / core filesystem (initramfs pinning, fs_struct, splice) |
| `3000–3099` | Platform / USB / hwmon (PROM21 chipset temperature) |
| `9000–9099` | agd5f staging + userq lifecycle backports |
| `9100–9199` | Retry-fault handling v4 (agd5f staging) |
| `9300–9399` | Local fixups (`9320`/`9321` UserQ wedge fix, also in `sleepy-next`) |

## Documentation

`GUIDE.md` (this directory) covers toolchain, PROFILE_PEAK, troubleshooting, and
net-tune. `../net-tune/README.md` documents the SQM service, and
`../swap-stack/README.md` the zswap + swapfile stack and the swappiness policy.
`../../CLAUDE.md` holds the maintenance rules; `../PATCH_SOURCES.md` the ledger.
