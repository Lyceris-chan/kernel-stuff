# sleepy-kernel

Build for this Arch desktop. Start at the repository root. Read the selected
package's `PKGBUILD` and `PATCH_SOURCES.md` before assuming a base, count, or
patch order. Use `rg` and target ignored trees such as `repos/` explicitly.

## Pick the target

- `sleepy-rc/` builds `linux-sleepy-rc`, the boot default. Its name stays
  the same through release candidates and final mainline releases.
- `sleepy-next/` builds the preview from an exact published `next-YYYYMMDD`
  snapshot. Keep the dotted release string and distinct module directory.
- Treat the series independently. Even a matching patch number can have a
  different implementation. Read the preview ledger for its deltas and skips.
  Change both packages only when the task covers both.

## Check relevance first

- Ryzen 7 7700, single CCD, Zen 4, AMD P-state and CPPC. Check whether
  `scx_cake` has fully switched tasks before promising a `fair.c` speedup.
  BORE is retired. Verify NAP at runtime and check whether CAST owns reclaim
  before proposing MGLRU changes. Check for an actual zram device.
- RX 9070 XT, Navi 48, gfx1201. Trace GC 12.0, DCN401 and SMU 14.0.3
  (`smu_v14_0_2` dispatch) in the target source. Exclude DCN42 and GC 12.1.
  AMD reverted the `9051` and `9052` flip changes. Keep them out.
- RTL8125B uses `r8169`. Check the Phison E16 queue's live scheduler. Use
  Quad9 (`9.9.9.9`) in network scripts. Keep unrelated hardware out.

## Work in scope

- Use `kernel-version-bump` for tags, `patch-sweep` for discovery and
  `patch-audit` for one candidate. A sweep reports candidates and reasons.
  Only apply changes within the request. Removing carries needs explicit
  authorization. Honor approval already given for this task.
- Keep upstream clones and detached checks in `repos/`. Missing clones may
  be intentional. Fetch only what is needed, with enough history for the
  sweep. Use `--shallow-since` or a meaningful depth if unsupported.
- Preserve provenance and sign-offs. Record each addition in the package
  ledger before editing `source=()`. Run `updpkgsums` inside that package
  after source or patch edits. Leave generated root patch symlinks alone.
- Use `kernel-build` and `kernel-verify`. A successful `prepare()` can hide
  skipped patches. Compare cumulative results by patch ID and verify the
  packaged BTF. Track built, installed and running releases separately.
- For incidents match logs to the boot, exact loaded module and reproducer.
  Look up the relevant incident in `LESSONS.md`. Check the applied code and
  measure before changing a watchdog, tunable or resource limit.
- Inspect local evidence directly. Use a venv for Python dependencies.
  Leave interactive config, AGY, install, reboot, shutdown, notifications
  and publication to explicit requests. Never store credentials here.
  Preserve unrelated work and stage only named files if asked to commit.
