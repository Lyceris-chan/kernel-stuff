---
name: patch-cachy-branches
description: Refreshes a carried CachyOS 01xx squash or curated single when a kernel bump conflicts or the corresponding upstream branch changes.
---

# Refresh a CachyOS carry

Read the selected package's `patches/0101-0113/` and ledger. Check
[retired patterns](references/old-patterns.md) only when reconsidering one.

| Carry | First place to check |
|---|---|
| `0101` BBR3 | sirlucjan `bbr3-cachyos-patches-sep` |
| `0102` kbuild and `0103` CPU ISA | `kbuild-cachyos-patches` and `cpu-isa-patches` |
| `0104` inline scheduler fix | Single commit from the fixes series |
| `0110` config hooks and `0111` AMD ACPI | Selected changes in the CachyOS Linux fork |

1. Check the actual release line and branch tip in
   `repos/sirlucjan-kernel-patches` and `repos/cachyos-linux`. Directory
   names drift, and a new line can arrive in the fork first. Compare
   versioned directories in version order. Record exact refs and paths.
   Where a matching squash is unchanged and clean, keep it.
2. In a **fresh detached worktree** at the package tag, replay only
   preceding entries in order using the recipe's forward `-F2` behavior.
   Review the resulting diff, ensure no rejects or backup files remain
   and stage only the intended baseline paths in this scratch tree.
3. Apply each upstream component in order. Stop at the first discrepancy.
   Resolve against the live API, then replay from the baseline. For newly
   created files use `git add -N -- PATH` in the scratch tree. Inspect
   `git diff --stat` and `git diff --check` before exporting `git diff --binary`
   to a separate candidate file. Check for stray `.orig` or `.rej` files.
   One staged backup grew a 51 KB squash to 628 KB.
4. Preserve attribution and record per-hunk provenance. Check both tools
   at the insertion point via `patch-audit` and verify the full series
   after the replacement. Refresh checksums and test clean preparation.

Watch for an already-renamed `min_tso_segs` in BBR3. On `0110` inspect
`bus_lock.c` and `CONFIG_PROC_SYSCTL` when GNU patch accepts fuzzy context
that Git rejects. Document any existing exception and regenerate new
changes with correct context.
