# Rebasing a large subsystem patch (`lru_cast` / legacy `LRU-MARIE`)

> **Note:** `LRU-MARIE` (`2101`) is **retired** and replaced by `lru_cast`
> (`2102` in `patches/2100-2199/`). Keep `mm/lru_cast/` byte-identical to
> `repos/lru_cast`, regenerate only changed host-hook sections (`vmscan.c`,
> `memcontrol.h`, `folio.c`, `filemap.c`, `huge_memory.c`, `khugepaged.c`) with
> `diff -u`, and verify via `audit_series.py`.

## Method (legacy notes kept for technique reference)

1. **Fresh tree at the new base** (a detached `git worktree` at the base tag).
2. **Apply and collect rejects**: `patch -p1 --forward -F2 < <patch>` (typically 1–4 host-file hunks).
3. **Fix rejects in-tree** against the base's actual API, keeping changes minimal and semantically identical.
4. **Regenerate only changed host sections** with `diff -u <pristine-copy> <fixed-file>`, where `<pristine-copy>` is `git show <tag>:<path>` (never a copy kept in this repo). **Never hand-edit hunk headers** (`@@` counts / literal `\t` break patches) and **never `git diff` after `git add -A`** (duplicates new-file sections).
5. **Splice** regenerated sections into the patch with git-style headers (`diff --git`, `--- a/<file>`, `+++ b/<file>`). Do **not** add `index 000000000000..000000000000 100644` for an existing file (`patch` treats it as a new file and skips it).
6. **Verify** on a fresh tree (`patch -p1 --forward -F2`: 0 `FAILED`, 0 `.rej`, hooks present) and check subsystem files (`mm/lru_cast/*`, legacy `mm/lru_marie/*`) remain byte-identical to upstream except documented compile fixes.

## Pitfalls

- `patch --forward` exits `0` when it prints `Skipping patch` / `Reversed` — always scan output.
- `git apply --check` passing does not prove GNU `patch` (used by `prepare()`) will accept it.
- Subsystem hooks gated `#ifdef CONFIG_LRU_CAST` (legacy `CONFIG_LRU_MARIE`) must reduce to stock when disabled.
