# Configuration and packaging

Read the selected `PKGBUILD` from `_set_build_flags` through `prepare()`,
`build()` and `_package-headers()`. Check the final config extracted from
the matching headers. Use `/proc/config.gz` only for the running kernel.

## Configuration traps

- Trace the package's `config`, `disable_configs.py` and `scripts/config`
  before and after `olddefconfig`. Check the symbol exists and its dependencies.
  A removed `DEFAULT_IOSCHED` silently does nothing. Inspect the live block
  queue and udev rules. `select` can restore `RESCTRL_FS`, `SND_INTEL_NHLT`
  and `PCI_TSM` during `syncconfig`.
- Keep explicit `DEBUG_INFO_DWARF5` and `DEBUG_INFO_BTF`. Disable toolchain
  default DWARF. Disable `TCP_CONG_BBR` again after `olddefconfig` because
  `tcp_bbr.c` and `tcp_bbr3.c` share `tcp_bbr_check_kfunc_ids`.
- Check `MZEN4`, ThinLTO, `CACHY` hooks, sched_ext, BPF and tracing in the
  resulting config. Verify the built-in command line alongside bootloader
  overrides. Check NAP in `/sys/devices/system/cpu/cpuidle/current_governor`
  and active sched_ext state. CAST can take over reclaim with MGLRU built in.
- `CONFIG_AUTOFDO_CLANG=y` proves support only. To claim profile use, identify
  the profile, source, applicable base, compiler and actual profile-use flags.
  A different distribution's training file is a separate experiment.

## Release and shaping

- Reconcile `localversion.10-pkgrel`, `localversion.20-pkgname`, empty
  `LOCALVERSION` and `version`. Keep a dotted date for `sleepy-next` so
  `depmod` and `mkinitcpio` recognize the release.
- Check `net-tune/net-tune.conf` and its README. A noninteractive build
  (`AUTO_BUILD` or no TTY) can ship SQM enabled by default. Inspect the
  packaged values and verify CAKE, ifb, ingress, u32 and mirred support.
  Preserve user settings during upgrades.
