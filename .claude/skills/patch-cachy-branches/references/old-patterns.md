# Retired CachyOS patterns

These decisions explain gaps in `0101-0113`. Re-evaluate only on a request
or new evidence. Check the selected package's history and ledger for the
actual revisions.

- The old `0105` fixes squash and `0106` inverse drops had to be tested
  together. Reversing off-target groups could silently undo other fixes.
  Compare the net code and dependencies before selecting individual commits.
- The HDMI squash overlapped the EDID carries. The earlier series removed
  `dc_edid_parser.h` and an upstream hunk duplicated `0055`. Check the
  current base for FRL defaults and identical code before carrying it again.
- Preempt IPI, VESA DSC and cgroup VRAM squashes were retired. Historical
  `0104` cgroup work predates the current scheduler single. Match by subject
  and diff when searching history.
- The AMD S5 eviction workaround `0112` and `0113` micro-optimizations
  were removed. Preserve the decision unless there is fresh evidence.
- Legacy MARIE `vma_flags_t` workarounds no longer apply to CAST. Check
  sched_ext, disk scheduling and support for this hardware separately
  before revisiting gaming scheduler, ADIOS or whole fixes branches.
