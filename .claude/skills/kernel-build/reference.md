# Configuration and packaging reference

Detail doc for `kernel-build`. Read before modifying `prepare()`,
`scripts/config`, version strings, or `net-tune`.

## Contents

- [Authoritative config source (`PKGBUILD`)](#authoritative-config-source-pkgbuild)
- [Config traps (`olddefconfig` and `make all`)](#config-traps-olddefconfig-and-make-all)
- [Version string](#version-string)
- [net-tune](#net-tune)
- [Why not `ld.mold`](#why-not-ldmold)

## Authoritative config source (`PKGBUILD`)

Read `sleepy-rc/PKGBUILD` (`prepare()`) and `sleepy-next/PKGBUILD` directly for
exact `scripts/config` flags and the built-in cmdline:

```bash
rg -n 'scripts/config|disable_configs' sleepy-rc/PKGBUILD sleepy-next/PKGBUILD
```

Subsystem rationale:

- **MM (`lru_cast`) & CPUIdle (`NAP`)**: `lru_cast` runs active by default and
  claims reclaim (MGLRU stays inactive at runtime so both never run together);
  `NAP` needs explicit cmdline activation alongside its Kconfig toggle.
- **TCP congestion (`BBR3`)**: legacy `BBR` and `BBR3` share
  `BTF_KFUNCS_START(tcp_bbr_check_kfunc_ids)`, so `prepare()` disables legacy
  `TCP_CONG_BBR` both before and after `olddefconfig`.
- **Target hardware, tracers, CAKE SQM**: `MZEN4`, ThinLTO, `-O3`, `CACHY`
  (`0110`), bloat removal via `disable_configs.py`, BPF/ftrace symbols, and
  `ifb`/`u32`/`mirred`/ingress for CAKE shaping.
- **BTF & DWARF5**: `prepare()` forces `DEBUG_INFO_DWARF5` explicitly (not
  toolchain default) and passes `LLVM=1` with the PKGBUILD LLVM `bin/` on `$PATH`.

## Config traps (`olddefconfig` and `make all`)

- **`--set-str` on removed symbols silently no-ops.** `DEFAULT_IOSCHED` was
  removed in blk-mq (NVMe uses udev `60-ioschedulers.rules`), and `MQ_IOSCHED_ADIOS`
  has no in-tree source without a patch adding `block/adios.c`. Search the tree
  with `rg` before trusting a `scripts/config` toggle.
- **`select`ed symbols return during `make all` (`syncconfig`).** Verify the
  **packaged** `.config` (headers pkg or `/proc/config.gz`), not only the saved
  pre-build config: platform selectors restore `SND_INTEL_NHLT` and `RESCTRL_FS`,
  and `CRYPTO_DEV_SP_PSP=y` selects `PCI_TSM`.
- **Any `.patch` edit changes its BLAKE2 checksum** — always run `updpkgsums`.

## Version string

```bash
echo "-$pkgrel" > localversion.10-pkgrel
echo "-${pkgbase#linux-}" > localversion.20-pkgname
scripts/config --set-str LOCALVERSION ""
```

Produces `<version>-<pkgrel>-sleepy-rc` (or dotted-date
`YYYY.MM.DD-<pkgrel>-sleepy-next` so `depmod` and `mkinitcpio` see leading
dotted decimal notation).

## `net-tune`

See `sleepy-rc/net-tune/README.md` for the CAKE SQM service and live checks.

## Why not `ld.mold`

`ld.mold` crashes on kernel vDSO linker scripts (`unknown linker script token`).
Keep `LD=ld.lld`.
