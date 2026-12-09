---
name: patch-cachy-branches
description: >
  Refreshes the carried CachyOS squashes (the 01xx range) when a kernel bump breaks one — re-squashing the bbr3, kbuild and cpu-isa branches from sirlucjan's separated patch directories. Use when a CachyOS squash conflicts during a version bump or sirlucjan ships a newer branch version.
---

> Targets **`sleepy-rc/`** unless stated otherwise (`CLAUDE.md` → Two packages).

# CachyOS squash refresh

Read `sleepy-rc/patches/0101-0113/` and `PATCH_SOURCES.md` for the live carried set:

| Kind | Branches | Source | Refresh method |
|---|---|---|---|
| Branch squashes | `bbr3`, `kbuild`, `cpu-isa` | sirlucjan dirs (below; `-sep` only where present) | re-squash (below) |
| Curated singles | `CONFIG_CACHY` hooks, AMD ACPI bus-master check | CachyOS/linux fork | re-apply or hand-regenerate |

`0104` (sched/core: keep `finish_task_switch()` inline) is a single patch from
`cachyos-fixes-patches-*`; refresh by re-extracting that commit from a newer
fixes version.

Retired branches (`fixes`/`drops`, `hdmi`, `preempt-ipi`, `vesa-dsc-bpp`,
`cgroup-vram`, removed `0112`/`0113`) and their conflicts/workarounds are
archived in [`references/old-patterns.md`](references/old-patterns.md) — read it
before re-adopting any of them.

## Source

`repos/sirlucjan-kernel-patches/<line>/` holds `-sep` and `-all` dirs. For
`7.3-rc` (verify with `ls` before use — names drift per line):

| Squash | Dir in `7.3-rc/` |
|---|---|
| `0101` bbr3 | `bbr3-cachyos-patches-sep/` (2 files) |
| `0102` kbuild | `kbuild-cachyos-patches/` (no `-sep` dir) |
| `0103` cpu-isa | `cpu-isa-patches/` (no `-sep` dir) |

Pick the highest versioned dir (`ls -d <dir>-v* | sort -V | tail -1`) where
versioned. Clones in `repos/` are shallow and user-managed — re-clone or
`git fetch` before treating a missing dir as withdrawn. (NAP tracks
`repos/firelzrd-nap`, not sirlucjan or BORE.)

## Squash procedure

Generate squashes against the **actual series state** (base + all preceding
patches), never a clean rc — earlier patches touch shared files like `drm_edid.c`:

Run from the repository root; `<tree>` is the series-applied scratch tree (see
`patch-sweep` Step 5). If that tree carries the whole series as uncommitted
changes, commit the baseline first (`git -C <tree> add -A && git -C <tree>
commit -m baseline`), so the `git diff` below contains only the branch delta:

```bash
BASE="$PWD/repos/sirlucjan-kernel-patches/7.3-rc"
for f in "$BASE"/<branch-dir>/*.patch; do
  patch -d <tree> -p1 --forward < "$f" || echo "FAILED: $f"
done
find <tree> -name '*.orig' -delete
find <tree> -name '*.rej' -delete
git -C <tree> diff --binary > "$PWD/sleepy-rc/patches/0101-0113/01NN-cachy-<branch>.patch"
```

Build the baseline with `patch -p1 --forward` (`0003`/`0004` overlap fails
strict `git apply` but passes `patch` fuzz as in `prepare()`). **Always delete
`.orig`/`.rej` before `git diff`** — a staged `.orig` inflated one `0105`
squash from 51 KB to 628 KB. Removing any patch needs explicit user approval
(`CLAUDE.md` YOU MUST NOT 8).

## After regenerating

Run `rm -rf src && makepkg -o` (triage `.rej` via `kernel-build`), run
`updpkgsums`, and document per-hunk provenance in `PATCH_SOURCES.md` (Google doc
style: `.claude/style-guides/google-docguide/`) **before** committing.

## Known rebase hazards

- **`0101` (bbr3)**: upstream `cb145191e9d3` renames `min_tso_segs()` → `tso_segs()`, which the squash also does; regenerate when a bump picks up that commit.
- **`0110`**: `bus_lock.c` carries `CONFIG_PROC_SYSCTL` context and requires `-F2` fuzz (`git apply --check` rejects it while `audit_series.py` / `prepare()` accept it).
