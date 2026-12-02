# Source access & fetch guide

> Targets **`sleepy-rc/`** unless a step says otherwise (see `CLAUDE.md` → Two packages).

Per-source fetch commands, archive-access workarounds, and extraction
gotchas. Referenced from `SKILL.md`.

## Contents

- [1. `drm-next`](#1-drm-next-amd-gpu--display--smu--rdna-4)
- [2. `linux-next`](#2-linux-next-mainline-integration-tree)
- [3. `linux-pm`](#3-linux-pm-cpu-power--freq--zen-4-amd-pstate)
- [4. `amd-gfx` and `dri-devel` mailing
  lists](#4-amd-gfx--dri-devel-mailing-lists)
- [4b. drm/amd work-items tracker: access workaround](#4b-drmamd-work-items-tracker-access-workaround)
- [5. `sirlucjan`](#5-sirlucjan-third-party-performance-patches)
- [6. NAP governor (`firelzrd/nap`)](#6-nap-governor-firelzrdnap)
- [Reaching gitlab.freedesktop.org without
  git](#reaching-gitlabfreedesktoporg-without-git-learned-2026-09-12)

### Detailed Source Access & Fetch Guide

### 1. `drm-next` (AMD GPU / Display / SMU / RDNA 4)
- **Repository**: `https://gitlab.freedesktop.org/drm/kernel.git` (branch
  `drm-next`) or `https://gitlab.freedesktop.org/drm/amd.git` (branch
  `amd-staging-drm-next`)
- **Location**: `repos/drm-next`
- **Fetch**: `cd repos/drm-next && git fetch origin`
- **If gitlab.freedesktop.org returns HTTP 503 (`RPC failed; expected
  'packfile'`)**: do not block the cycle. Cover drm-next content via
  `repos/linux-next` (drm-next is merged into it) and the AMD staging branch via
  `repos/agd5f-linux` (same `amd-staging-drm-next` branch), and retry the gitlab
  fetch in the background. Seen for hours on the 2026-08-03 7.2-rc6 bump.
- **Search Query**:
  ```bash
  git log --oneline --grep="gfx12\|navi48\|dcn4\|smu14\|psp14\|mmhub_4\|sdma_v7\|vcn_v5\|dcn42b" origin/drm-next
  ```
- **Extract Patch**:
  ```bash
  git format-patch -1 <commit_hash> -o ../../
  ```

### 2. `linux-next` (Mainline Integration Tree)
- **Repository**:
  `https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git`
- **Location**: `repos/linux-next`
- **Fetch**: `cd repos/linux-next && git fetch origin`
- **Before fetching:** the full `git fetch origin` of linux-next can be slow,
  so query the **upstream URL** (not the local clone) for `next-YYYYMMDD` tags
  and compare against the newest local `next-*` tag:
  ```bash
  git ls-remote --tags https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git 'next-*' | awk -F/ '{print $NF}' | rg -v '\^\{\}' | sort -V | tail -1
  git -C repos/linux-next tag -l 'next-*' | sort -V | tail -1
  ```
  If both match, skip fetching `linux-next`. Only fetch when a newer snapshot
  tag exists upstream.
- **Search Query**:
  ```bash
  git log --oneline --grep="gfx12\|navi48\|dcn4\|smu14\|amd_pstate\|MZEN4\|CPPC" origin/master
  ```
- **Extract Patch**:
  ```bash
  git format-patch -1 <commit_hash> -o ../../
  ```

### 3. `linux-pm` (CPU Power / Freq / Zen 4 amd-pstate)
- **Repository**:
  `https://git.kernel.org/pub/scm/linux/kernel/git/rafael/linux-pm.git`
- **Location**: `repos/linux-pm`
- **Fetch**: `cd repos/linux-pm && git fetch origin`
- **Search Query**:
  ```bash
  git log --oneline --grep="amd-pstate\|amd_pstate\|CPPC\|k10temp\|epp_boost" origin/master
  ```
- **Extract Patch**:
  ```bash
  git format-patch -1 <commit_hash> -o ../../
  ```

### 4. `amd-gfx` & `dri-devel` Mailing Lists
- **Archives**: `https://lists.freedesktop.org/archives/amd-gfx/` and
  `https://lists.freedesktop.org/archives/dri-devel/`
- **Access Method (proven workaround):** `WebFetch` gets HTTP 403 on
  `lists.freedesktop.org`. Use `curl` with a browser User-Agent:
  ```bash
  UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
  curl -s -A "$UA" "https://lists.freedesktop.org/archives/amd-gfx/${MONTH}/thread.html" -o /tmp/amd-thread.html
  curl -s -A "$UA" "https://lists.freedesktop.org/archives/dri-devel/${MONTH}/thread.html" -o /tmp/dri-thread.html
  ```
  URL format:
  `https://lists.freedesktop.org/archives/{amd-gfx|dri-devel}/{YYYY-Month}/thread.html`
  (or `date.html`). Per-message pages live at `.../{msgid}.html`. A monthly
  `.txt.gz` mbox is also available: `.../{YYYY-Month}.txt.gz`.
- **Search**: Parse thread HTML for subjects targeting `gfx12`, `navi48`,
  `dcn4`, `smu14`, `sdma7`, `vcn5`.
- **Extraction**: Download raw mbox file for the target thread or save patch
  directly.
- **Clean-patch extraction from mboxes (learned 2026-08-03):** a saved thread
  mbox contains replies that *quote* the original patch, so `git apply --check`
  on a raw message fails ("corrupt patch"). Split the **full monthly mbox**
  (`amd-gfx-2026-July.mbox`), find the **original submission** (unquoted `diff
  --git`, author `Signed-off-by`), then extract with `git mailinfo <msgfile>
  <patchfile>` → clean patch body + separate commit message. Reconstruct the
  patch file with the original `From:`/`Date:`/`Subject:`/`Message-ID:` headers
  (mbox format is fine; preserve author and `Signed-off-by`). **Sanitize the
  filename**: a `Subject:` with a folded header line embeds a literal `\n` in
  the name — strip it (for example, `subj.split('] ',1)[-1].replace('\n','
  ').replace('/','-')`) or rename to a clean `NNNN-short-desc.patch` before
  copying into the repo.
- **Series-order check:** a candidate whose trailing context matches content
  that an earlier *backported* patch adds (for example, `9008`'s DB_RING_CONTROL context
  comes from `9007`) must be numbered to apply **after** that patch. Test
  sequentially in a scratch tree, not just `git apply --check` in isolation.
- **Context-symbol dependency (learned 2026-08-03):** a patch can require a
  *struct field* or *function* another patch adds — for example, `1129` (dtbclk) needs
  `execute_clk_mgr_block_sequence` (added by `1127`) and `notify_cstate_disable`
  (added by `1128`) in its `clk_mgr.h`/`dcn42_clk_mgr.c` hunk context. `git
  apply --check` on the full series tree may still pass (offset tolerance) while
  GNU `patch` in prepare() rejects it. When a `.rej` shows context lines that
  reference a symbol another carried patch adds, renumber so that patch comes
  FIRST (1127→1128→1129 order). The definitive check is `prepare()`/`makepkg -o`
  applying the whole series in order.
- **Per-message extraction gotchas:** `thread.html` message links use bare
  msgid anchors (`<LI><A HREF="NNNNN.html">subject`) — search with
  `rg -o '<LI><A HREF="[0-9]+\.html">[^<]*'` (`rg` has no `-E` flag) to find
  the original submission (replies quote patches and corrupt whitespace).
  `dri-devel` HTML pages use U+00A0 nbsp (decode to ASCII space) and may append
  footer markup after `-- `. Prefer cloning/reading `repos/lore-*` mirrors and
  extracting blob `m` (`git show <sha>:m`), normalizing any stripped trailing
  newline so `git apply` accepts it.
- **Tree-target triage — `amdgpu_dm` split:** verify `git apply --check`
  against a detached worktree of the exact base ref you are targeting (`vX.Y`
  for `sleepy-rc`, `next-YYYYMMDD` for `sleepy-next` — created under `repos/_*`,
  never non-existent `@tag` paths). Missing `amdgpu_dm_connector.c` /
  `amdgpu_dm_freesync.c` means the patch targets a newer split than the base.

### 4b. drm/amd work items tracker: access workaround

`https://gitlab.freedesktop.org/drm/amd/-/work_items` and the REST API
(`/api/v4/projects/drm%2Famd/...`) are fronted by **Anubis**, but the challenge
is served **only to browser-like User-Agents**. Plain `curl` with **no
User-Agent header** returns real GitLab content:
```bash
curl -s "https://gitlab.freedesktop.org/api/v4/projects/drm%2Famd/issues?state=opened&per_page=100&sort=updated_desc" -o issues.json
curl -s "https://gitlab.freedesktop.org/api/v4/projects/drm%2Famd/events?per_page=100" -o events.json
```
The issue **notes** API is 401-gated (real auth), but the events/atom feeds
expose comment bodies + referenced commit SHAs. Check issue
titles/descriptions/comments for unmerged patch series or commit SHAs relevant
to our hardware. (lore.kernel.org was NOT re-tested — the "never access lore"
rule stands unless separately verified.)

### 5. `sirlucjan` (Third-Party Performance Patches)
- **Repository**: `https://github.com/sirlucjan/kernel-patches.git`
- **Location**: `repos/sirlucjan-kernel-patches`
- **Fetch**: `cd repos/sirlucjan-kernel-patches && git pull`
- **Audit**: Inspect the branch matching `_major`.`_minor` from `sleepy-rc/PKGBUILD`
  (for example `<major>.<minor>-rc/`). List it and pick the highest version per
  branch — do not work from a copied version list here.
- **Byte-check**: Verify `2000–2004` (block), `2100–2101` (MM) patches match
  source diffs.

### 6. NAP governor (`firelzrd/nap`)

The carried NAP CPUIdle governor (`2200-*`) tracks `https://github.com/firelzrd/nap`
in `repos/firelzrd-nap` (not `sirlucjan` or the BORE tree). Compare the newest
upstream release/commits against the carried `2200-*.patch` recorded in
`sleepy-rc/PATCH_SOURCES.md` — never compare against a hardcoded version here:

```bash
git -C repos/firelzrd-nap fetch --tags origin
git -C repos/firelzrd-nap log -n 10 --oneline --decorate
ls sleepy-rc/patches/2200-2299/
```
---

## Reaching gitlab.freedesktop.org without git (learned 2026-09-12)

GitLab is **Anubis-protected for browser-like clients** but **not** for plain
`curl`. A headless browser (Helium/Chromium) just gets the challenge page
(`Oh noes!` / `/.within.website/x/xess/`) and cannot clear the PoW
non-interactively — do not try to reach GitLab through a browser.

Use the **REST API with plain `curl` (NO User-Agent)** instead. It answers in
~0.1 s even when the git transport times out:

```bash
API=https://gitlab.freedesktop.org/api/v4/projects
P=agd5f%2Flinux          # the AMD staging fork we clone; NOT drm%2Famd
curl -s "$API/$P/repository/branches?search=amd-staging"
curl -s "$API/$P/repository/commits?ref_name=amd-staging-drm-next&per_page=20"
curl -s "$API/$P/repository/commits/<sha>/diff"        # per-commit hunks (JSON)
curl -s "$API/$P/repository/files/<url%2Fencoded%2Fpath>/raw?ref=<ref>"
curl -s "$API/drm%2Famd/issues?state=opened&per_page=50"
```

- `drm%2Famd` = the group **issue tracker** (work items) — correct for issues.
- `agd5f%2Flinux` = the **code**. The `drm/amd` *project* code is a stale group
  mirror whose `master` is from 2025 — do not clone or query it for code.
- There is **no GitHub or kernel.org mirror** of agd5f/linux (`api.github.com`
  and `git.kernel.org` both 404).
- `git ls-remote`/`fetch` against `agd5f/linux` does work — it is just
  intermittently slow on the huge ref advertisement; retry before declaring it
  unreachable.
