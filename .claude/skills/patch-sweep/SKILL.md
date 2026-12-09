---
name: patch-sweep
description: >
  Runs the periodic multi-source sweep for new hardware-relevant patches across the upstream kernel trees, mailing lists, distro patchsets, and the drm/amd work-items tracker, then triages and dry-runs the candidates. Use when asked to check for new patches, to sync sources, or to bring carried patches up to their latest revisions.
---

# Multi-source patch sweep

Finds adoptable patches and checks carried patches against newer postings. A
sweep outputs a **report plus triage**, not a build.

Run from the repository root. Target `sleepy-rc/` for the boot default and
track `sleepy-next/` deltas explicitly. Report any source as *unrefreshed*
instead of silently skipping it.

## The three passes

Run all three:

1. **New sources** — upstream trees, lists, trackers, and distro patchsets since
   the last sweep (Steps 1–6).
2. **Version sweep** — every carried patch vs latest posted revision →
   [`references/version-sweep.md`](references/version-sweep.md).
3. **Branch sweep** — every branch of every repo, not just tips (Step 2).

## Step 1 — refresh every source

`repos/` is user-managed and pruned (a missing clone is intentional — re-clone
on demand). Full inventory, fetch/URL commands, bare-mirror detection
(`rev-parse --git-dir`), and clone-health checks live in
[`references/sources.md`](references/sources.md). Critical traps before scanning:

- Verify `git ls-remote` against local `refs/remotes/origin/<branch>` —
  `fetch --all` can exit 0 while staying stale; scan `origin/<branch>`, never
  stale local `master`.
- Scan `linux-next` via its newest `next-YYYYMMDD` tag, not stale `master`.
- Use `--depth=N` where `--shallow-since` fails (`error processing shallow info: 4`).
- Shallow clones break `git merge-base --is-ancestor` — confirm membership with
  `git cat-file -e` + a content probe.

## Step 2 — scan the trees, every branch

```bash
SINCE="YYYY-MM-DD"   # date of the last sweep

# --all is required: tip-only passes miss on-target commits and wrong-chip traps.
KEY='navi48|gfx12|dcn4|dcn401|smu14|smu_v14|psp14|sdma_v7|vcn_v5|amdgpu|amdkfd|
amd_pstate|amd-pstate|cppc|r8169|nvme|phison|zswap|lru_cast|cast|nap|zstd|
sched_ext|scx|bbr3|bfq|mq-deadline|io_uring|x86/mm|x86/pat|x86/bugs|mce'

for r in torvalds linux-next drm-next agd5f-linux amd-staging-drm-next drm-misc \
         linux-pm akpm-mm tip; do
  git -C "repos/$r" log --all --since="$SINCE" --no-merges \
      --format='%ad %h %s' --date=short -E --grep="$KEY" 2>/dev/null | head -30
done
```

Also scan x86/security (`SRSO`, `MCE/RAS`, `KVM`) and non-`HEAD` remote refs:

```bash
git -C repos/<r> for-each-ref --sort=-committerdate \
    --format='%(committerdate:short) %(refname:short) %(subject)' refs/remotes | head
```

## Step 3 — mailing lists

Use `lists.freedesktop.org` monthly archives (`amd-gfx`, `dri-devel`) and lore
git mirrors for everything else (extraction scripts, `git mailinfo`, `safe_decode`
for the `quopri` `==` corruption bug, and Outlook diff rebuilds live in
[`references/sources.md`](references/sources.md)). Anchor on `diff --git` **or**
`--- a/`, keep the commit message + trailers up to `-- `, and assert counts of
`Signed-off-by`, `--- a/`, and `@@`.

## Step 4 — drm/amd work items

Plain `curl`, **no User-Agent** (browser UAs trigger Anubis). Always filter by
`updated_after` — plain `per_page=100` returns only the newest 100 by creation
date and hides recently active older issues:

```bash
curl -s "https://gitlab.freedesktop.org/api/v4/projects/drm%2Famd/issues?state=opened&updated_after=YYYY-MM-DDT00:00:00Z&per_page=100"
```

Comments require GraphQL (complexity rules in
[`references/sources.md`](references/sources.md)). Verify every SHA extracted
from descriptions/comments with `git cat-file -t` — non-commit hashes (image
uploads) recur across issues.

## Step 5 — dry-run the candidates

Ensure the series-applied scratch tree exists (`patch` prints `Can't change to
directory` and exits `0` when missing, so assert existence first; remove
`repos/_audit` when done):

```bash
[ -d repos/_audit ] || python3 .claude/skills/kernel-build/scripts/audit_series.py --keep --worktree repos/_audit
r=$(patch -d repos/_audit -R -p1 --batch --forward -F2 --dry-run < "$cand" 2>&1)
f=$(patch -d repos/_audit -p1 --batch --forward -F2 --dry-run < "$cand" 2>&1)
```

| Reverse | Forward | Verdict |
|---|---|---|
| clean | — | already carried |
| fails | clean | new, adoptable |
| fails | fails | partial — prerequisite missing, or different base |

Reverse-applicability is only reliable for recent commits: for older commits,
search the base with `rg` for introduced identifiers and check `base + 1` symbol
counts. Before marking any candidate new, search `sleepy-rc/patches/` (and
`sleepy-next/patches/`) with `rg` for subject, author, and changed function —
carried patches often use shortened filenames.

## Step 6 — triage every candidate

Full IP table, `ip_discovery`/`dmesg` commands, wrong-chip traps, and
inert-under-config rules live in [`references/triage.md`](references/triage.md).

- **Check 0 — reverts & wrong chip**: `rg` for `Revert "…"` of carried patches
  (a revert is NOT a supersession — read the thread for maintainer objections)
  and verify target silicon matches this machine (`gfx_v12_0`, `dcn401`,
  `smu_v14_0_2`, `sdma_v7_0`, `vcn_v5_0`).
- **Check 1 — hardware relevance**: target hardware only (`CLAUDE.md`); reject
  Intel/Nvidia, ARM/SoC, Apple T2, laptop audio, TV tuners, datacenter
  (`aqua_vanjaram`/`soc_v1_0`/`gfx_v9_4_2`).
- **Check 2 — symbol existence**: every referenced symbol/member must exist in
  the clean base tree (not just staging).
- **Check 3 — applies**: passes **both** `git apply --check` and GNU
  `patch -p1 --forward -F2 --dry-run` with no `Skipping patch` / `Reversed`.
- **Check 4 — provenance**: named human author, `Signed-off-by`, traceable
  commit SHA or Message-ID (`Assisted-by:` allowed; never fabricate diffs).

## Step 7 — number and document

Assign the next unused number in the matching `patch-audit` range (never reuse a
vacated gap). Record adopted and rejected candidates (**with rejection reasons**)
in the target package ledger — `sleepy-rc/PATCH_SOURCES.md` for the boot
default, `sleepy-next/PATCH_SOURCES.md` for preview deltas — **before** adding
to that package's `PKGBUILD`, then run `updpkgsums`.

## Reporting

Report per-source status explicitly: distinguish **no candidates**, **not
checked**, and **check failed**.
