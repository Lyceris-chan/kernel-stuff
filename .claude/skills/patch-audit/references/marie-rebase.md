# Rebase CAST host hooks

MARIE is retired. For `lru_cast` compare the exact upstream revision to
`mm/lru_cast/` and preserve its contents except documented compile fixes.

1. Prepare a detached tree with the series through the preceding entry.
   Save pristine copies of the affected host files at that point.
2. Apply the subsystem patch in scratch space and inspect rejects in
   `vmscan.c`, `memcontrol.h`, `folio.c`, `filemap.c`, `huge_memory.c` and
   `khugepaged.c` as applicable. Preserve stock behavior with
   `CONFIG_LRU_CAST` disabled.
3. Regenerate only changed host sections from the before and after files.
   Use `diff -u` with accurate `a/` and `b/` labels or a scoped git diff.
   Keep the existing mail headers and untouched new-file sections. Avoid
   hand-counted `@@` headers and all-zero index lines for existing files.
4. Replay in a fresh tree. Check every intended hook, the final hunk in
   each file and the upstream subsystem diff. Check later carries against
   CAST too, especially zswap changes. Run the cumulative and build checks.
