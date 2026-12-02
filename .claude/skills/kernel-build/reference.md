# Configuration and packaging reference

Detail doc for the `kernel-build` skill. Load it when touching `prepare()`,
`scripts/config`, version strings, or the `net-tune` service.

## Contents

- [Authoritative config source (`PKGBUILD`)](#authoritative-config-source-pkgbuild)
- [Config traps (`olddefconfig` and `make all`)](#config-traps-olddefconfig-and-make-all)
- [Version string](#version-string)
- [net-tune](#net-tune)
- [Why not `ld.mold`](#why-not-ldmold)

## Authoritative config source (`PKGBUILD`)

**Read `sleepy-rc/PKGBUILD` (`prepare()`) and `sleepy-next/PKGBUILD` directly
for the exact `scripts/config` flags and built-in cmdline** — do not rely on a
copied flag block here. Inspect them with:

```bash
rg -n 'scripts/config|disable_configs' sleepy-rc/PKGBUILD sleepy-next/PKGBUILD
```

Why each category is shaped the way it is:

- **Memory management (`lru_cast`) and CPU idle (`NAP`)**: `lru_cast` boots active
  by default and claims inactive/active reclaim when enabled (keeping runtime
  MGLRU disabled so both never run together); `NAP` cpuidle requires explicit
  cmdline activation alongside its Kconfig toggle.
- **TCP congestion (`BBR3`)**: legacy `BBR` and `BBR3` both define
  `BTF_KFUNCS_START(tcp_bbr_check_kfunc_ids)`, so `resolve_btfids` fails if both
  are built in. `olddefconfig` can re-select legacy `BBR` via dependencies, so
  `prepare()` disables it both before and after `olddefconfig`.
- **Target hardware, tracers, and CAKE SQM**: `MZEN4`, ThinLTO, `-O3`,
  `CACHY` (`0110` sysctl/scheduler hooks), non-target driver bloat removal via
  `disable_configs.py`, BPF/ftrace symbols, and `ifb`/`u32`/`mirred`/ingress for
  CAKE shaping.
- **BTF and DWARF5**: Clang 23 with the toolchain default emits DWARF that
  `pahole` 1.31 cannot convert to BTF; `prepare()` forces DWARF5 explicitly and
  sets `LLVM=1` with `llvm-*/bin` prepended to `$PATH`.

## Config traps (`olddefconfig` and `make all`)

- **`--set-str` on a removed symbol is silently dropped.** For example,
  `DEFAULT_IOSCHED` was removed in blk-mq (NVMe scheduling uses udev's
  `60-ioschedulers.rules`), and `MQ_IOSCHED_ADIOS` has no in-tree source unless a
  patch adds `block/adios.c`. Always search the kernel tree with `rg` before
  trusting a `scripts/config` toggle.
- **A `select`ed symbol returns after `olddefconfig` or `make all`.** Even when
  `prepare()` disables a symbol in its post-`olddefconfig` block (and in saved
  `config-*-sleepy-*`), Kconfig dependencies re-enable `select`ed options during
  `make all` (`syncconfig`). Verify the **packaged** `.config` (in the built
  headers package or `/proc/config.gz`), not only the pre-build saved config:
  - Hardware/platform selectors bring back `SND_INTEL_NHLT` and `RESCTRL_FS`.
  - `CRYPTO_DEV_SP_PSP=y` selects `PCI_TSM`, so `PCI_TSM` still lands `=y` in
    the final kernel `.config` despite `prepare()`'s disable call.
- **Editing any `.patch` file changes its BLAKE2 checksum**, even a commit-message
  edit. Run `updpkgsums` after any patch change or `makepkg` refuses to start.

## Version string

```bash
echo "-$pkgrel" > localversion.10-pkgrel
echo "-${pkgbase#linux-}" > localversion.20-pkgname
scripts/config --set-str LOCALVERSION ""
```

Resolves `uname -r` to `<version>-<pkgrel>-sleepy-rc` (or dotted-date
`YYYY.MM.DD-<pkgrel>-sleepy-next` so `depmod`/`mkinitcpio` see leading dotted
decimal notation).

## `net-tune`

See `sleepy-rc/net-tune/README.md` for the service, CAKE SQM configuration, and
live verification commands.

## Why not `ld.mold`

`ld.mold` crashes on the kernel's vDSO linker scripts (`unknown linker script
token`). Keep `LD=ld.lld` — never adopt `ld.mold` for this build.
