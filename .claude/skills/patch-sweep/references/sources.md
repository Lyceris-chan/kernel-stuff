# Sources and access mechanics

Everything `patch-sweep` and `patch-audit` query, and how to fetch/extract from
each source.

## Contents

- [Source inventory](#source-inventory)
- [Cloning and refreshing](#cloning-and-refreshing)
- [Bare mirrors](#bare-mirrors)
- [lore.kernel.org](#lorekernelorg)
- [Mailing list archives](#mailing-list-archives)
- [GitLab REST API (without git)](#gitlab-rest-api-without-git)
- [drm/amd work items](#drmamd-work-items)
- [Distro and third-party patchsets](#distro-and-third-party-patchsets)
- [Repository health](#repository-health)

## Source inventory

| Source | Local path | Upstream URL / notes |
|---|---|---|
| Mainline torvalds | `repos/torvalds` | `git.kernel.org/.../torvalds/linux.git` |
| linux-next | `repos/linux-next` | `https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git` (`next-YYYYMMDD` tags) |
| drm-next | `repos/drm-next` | `https://gitlab.freedesktop.org/drm/kernel.git` (`drm-next`); HTTP 503 fallback via `repos/linux-next` |
| amd-staging | `repos/agd5f-linux` | `https://gitlab.freedesktop.org/agd5f/linux.git` (branch `amd-staging-drm-next`); ~130 branches. No separate `repos/amd-staging-drm-next` clone exists |
| drm-misc | `repos/drm-misc` | TTM / dmemcg / dmabuf |
| linux-pm | `repos/linux-pm` | `https://git.kernel.org/pub/scm/linux/kernel/git/rafael/linux-pm.git` |
| tip | `repos/tip` | x86 / core / locking |
| akpm MM | `repos/akpm-mm` | check `mm-everything` (not just `master` / `mm-unstable` / `mm-hotfixes-*`) |
| lore mirrors | `repos/lore-<list>` | `lore-lkml` tracks active epoch on `lore.kernel.org` |
| ML archives | — | `lists.freedesktop.org` (`amd-gfx`, `dri-devel`) |
| drm/amd work items | — | `gitlab.freedesktop.org` project `drm%2Famd` |
| CachyOS | `repos/cachyos-linux` | `<major>.<minor>` branches (`base`, `cachy`, `fixes`) matching active PKGBUILD |
| sirlucjan | `repos/sirlucjan-kernel-patches` | `https://github.com/sirlucjan/kernel-patches.git` (`<major>.<minor>-rc/`) |
| `lru_cast` & `nap` | `repos/lru_cast`, `repos/firelzrd-nap` | `https://github.com/firelzrd/nap` (`2200-*`) |
| Salkim | `repos/kernel-salkim`, `repos/kernel-salkim-74`, `repos/linux-salkim` | preview UserQ/VM |
| XanMod & linux-tkg | `repos/linux-tkg` | third-party (`origin/<branch>`; skip `-hardened`). `repos/xanmod/` is extracted patch files, **not** a git clone — `git -C` there walks up to the sleepy repo; there is no `repos/xanmod-linux` |
| pixelcluster | `repos/pixelcluster-kernel` | `https://gitlab.freedesktop.org/pixelcluster/kernel.git` (VRAM work; scan `origin/*`) |
| ML mboxes | `repos/mailing-lists/` | extracted `amd-gfx` mboxes (plain dir, not a clone) |

Phoronix is a signal, not a source — trace every claim to the actual commit or
series. Check non-tip branches in `akpm-mm` (`mm-everything`) and `agd5f-linux`.

## Cloning and refreshing

`repos/` is user-managed and pruned (re-clone on demand).

```bash
# Pre-check linux-next before running a slow fetch:
git ls-remote --tags https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git 'next-*' \
  | awk -F/ '{print $NF}' | rg -v '\^\{\}' | sort -V | tail -1
git -C repos/linux-next tag -l 'next-*' | sort -V | tail -1

# Fetch core trees in parallel (only dirs that exist as clones):
for r in torvalds linux-next drm-next agd5f-linux drm-misc \
         linux-pm akpm-mm tip; do
  git -C "repos/$r" fetch --all --prune --quiet &
done
wait
```

Search & single-commit extract examples:

```bash
git -C repos/drm-next log --oneline --grep="gfx12\|navi48\|dcn4\|smu14\|psp14\|mmhub_4\|sdma_v7\|vcn_v5\|dcn42b" origin/drm-next
git -C repos/linux-pm log --oneline --grep="amd-pstate\|amd_pstate\|CPPC\|k10temp\|epp_boost" origin/master
git -C repos/<repo> format-patch -1 <commit_hash> -o ../../
```

- **`--shallow-since` fails** on some repos (`fatal: error processing shallow info: 4`) — use `--depth=300` for those.
- **Verify fetches against remote** (`fetch --all` can exit 0 while staying stale):
  `git ls-remote <url> refs/heads/<branch>` vs `git -C repos/<r> rev-parse origin/<branch>`.
- **Shallow clones break `merge-base --is-ancestor`** — use `git cat-file -e <sha>` or range queries.
- **Never set `GIT_SHALLOW_FILE=/dev/null`** for range queries — it silently truncates traversal (415 commits → 0).
- **`linux-next`'s `master` goes stale** — fetch tags directly: `git -C repos/linux-next fetch origin tag next-YYYYMMDD`.

## Bare mirrors

Lore mirrors use `git clone --mirror` (no `.git/` subdir):

```bash
git -C "repos/$r" rev-parse --git-dir >/dev/null 2>&1
```

Probe `lore.kernel.org/<list>/` for the highest epoch (`0` is oldest, not
current, on multi-epoch lists like `netdev` or `linux-mm`); `lore-sched-ext` is
small and easy to miss.

## lore.kernel.org

Never fetch the web UI (Anubis-gated). Git endpoints work directly:

```bash
git clone --mirror https://lore.kernel.org/<list>/<epoch> repos/lore-<name>
```

Each commit is one email; raw message is blob `m` (`git show <sha>:m`). Anchor
extraction on the earliest of `diff --git` **or** `--- a/` (some mailers omit
`diff --git`), keep the commit message and trailers from end-of-headers to `-- `
(never cut before the message or you lose `Signed-off-by`), and assert counts:

```python
starts = [m.start() for m in re.finditer(r'^(diff --git |--- a/)', raw, re.M)]
assert starts, "no diff in this mail"
```

Assert `Signed-off-by`, `--- a/`, `@@`, and dry-run before accepting.

## Mailing list archives

Only `amd-gfx` and `dri-devel` sit outside lore. `WebFetch` gets HTTP 403; use
`curl` with a browser User-Agent:

```bash
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
MONTH=$(date +%Y-%B)
curl -s -A "$UA" "https://lists.freedesktop.org/archives/amd-gfx/${MONTH}.txt.gz" -o /tmp/amd-gfx-${MONTH}.txt.gz
[ -s /tmp/amd-gfx-${MONTH}.txt.gz ] && gunzip -f /tmp/amd-gfx-${MONTH}.txt.gz

curl -s -A "$UA" "https://lists.freedesktop.org/archives/dri-devel/${MONTH}/thread.html" -o /tmp/dri-thread.html
rg -o '<LI><A HREF="[0-9]+\.html">[^<]*' /tmp/dri-thread.html | sed -E 's/<LI><A HREF="([0-9]+)\.html">/\1: /'
```

(`rg` has no `-E` extended-regex flag; the pattern above needs none.)

Extraction gotchas:

- **Monthly mbox splitting**: split on original submissions (unquoted `diff --git`,
  author `Signed-off-by`), extract with `git mailinfo <msgfile> <patchfile>`,
  and rebuild with `From:`/`Date:`/`Subject:`/`Message-ID:`. Sanitize folded
  `Subject:` newlines from filenames (`subj.split('] ',1)[-1].replace('\n',' ').replace('/','-')`).
- **Quoted-printable mboxes**: `git am` in a scratch worktree decodes them.
- **Python `quopri.decodestring` corrupts bare `==` into `=`** (once turned
  `p->scx.dsq == ...` into assignment `=` silently). Decode with explicit
  `=XX` / soft-break handling and diff against `quopri`:
  ```python
  def safe_decode(b):
      out, i = [], 0
      while i < len(b):
          if b[i] == 0x3D:
              if i+2 < len(b) and re.match(rb'[0-9A-Fa-f]{2}', b[i+1:i+3]):
                  out.append(bytes([int(b[i+1:i+3], 16)])); i += 3; continue
              if i+1 < len(b) and b[i+1:i+2] == b'\n':
                  i += 2; continue
          out.append(bytes([b[i]])); i += 1
      return b''.join(out).decode('utf-8', 'replace')
  ```
  Always read added lines of extracted patches manually.
- **`dri-devel` HTML pages**: decode `&nbsp;` / `\xa0` to ASCII spaces, extract
  original `[PATCH]` (not quoted replies), truncate after `-- `.
- **Outlook-mangled diffs**: if context spaces/tabs were stripped, rebuild diff
  from clean base tree and verify added/removed lines match modulo whitespace;
  record reconstruction + Message-ID in `PATCH_SOURCES.md`.
- **`amdgpu_dm` split check**: missing `amdgpu_dm_connector.c` /
  `amdgpu_dm_freesync.c` in the detached base worktree means the patch targets a
  newer split than that base.

## GitLab REST API (without git)

`gitlab.freedesktop.org` serves Anubis challenges to browser UAs (headless
browsers cannot clear PoW) but answers plain `curl` (**no User-Agent**) in ~0.1s:

```bash
API=https://gitlab.freedesktop.org/api/v4/projects
P=agd5f%2Flinux          # AMD staging code; drm%2Famd code mirror is stale (2025)
curl -s "$API/$P/repository/branches?search=amd-staging"
curl -s "$API/$P/repository/commits?ref_name=amd-staging-drm-next&per_page=20"
curl -s "$API/$P/repository/commits/<sha>/diff"
curl -s "$API/$P/repository/files/<url%2Fencoded%2Fpath>/raw?ref=<ref>"
```

No GitHub or kernel.org mirror exists for `agd5f/linux`. `git fetch` against
`agd5f/linux` works but intermittently times out on ref advertisement — retry
before declaring unreachable (or cover `drm-next` via `repos/linux-next` when
GitLab returns HTTP 503).

## drm/amd work items

Plain `curl`, **no User-Agent**. Filter by `updated_after`, never page 1 alone
(which returns only the newest 100 by creation date and hides older active
issues; `sort=updated_desc&order_by=updated_at` can also return an error object):

```bash
curl -s "https://gitlab.freedesktop.org/api/v4/projects/drm%2Famd/issues?state=opened&updated_after=YYYY-MM-DDT00:00:00Z&per_page=100"
```

Check `x-total` vs returned row count to ensure pagination did not truncate.

Comments are 401-gated over REST; query via GraphQL. **Complexity cap is 200**:
requesting `title description notes { nodes { author { username } body } }` on 15
issues hits 211 and returns a single error with no partial data — batch at **10**
and check `d['errors']`:

```bash
curl -s "https://gitlab.freedesktop.org/api/graphql" -H "Content-Type: application/json" \
  --data '{"query":"query { project(fullPath: \"drm/amd\") { issue(iid: \"5868\") { title notes { nodes { createdAt author { username } body } } } } }"}'
```

Verify every SHA extracted from issues/comments with `git cat-file -t` (most
hex tokens such as `112d2111f50a…` are image-upload paths, not commits). High-signal
`rg` keywords: `SMU`, `lost from bus`, `black screen`, `IF version`, `Navi 48`,
`9070`, `flip_done`, `FRL`, `VRR`.

## Distro and third-party patchsets

- **sirlucjan**: `repos/sirlucjan-kernel-patches/<major>.<minor>-rc/` (matching
  `sleepy-rc/PKGBUILD`); pick newest `-v*` dir when versioned; byte-check
  `2000–2004` (block) and `2100`/`2102` (MM).
- **CachyOS**: `repos/cachyos-linux`, `<major>.<minor>/*` branches.
- **`lru_cast` & `nap`**: `repos/lru_cast` (`2102`) and `repos/firelzrd-nap`
  (`2200`; `git -C repos/firelzrd-nap fetch --tags origin && git -C repos/firelzrd-nap log -n 10 --oneline --decorate`).
  (`firelzrd-lru-marie` and `-bore-scheduler` are retired.)
- **linux-tkg, xanmod, salkim**: scan `origin/<branch>` on-target changes only;
  skip `-hardened`.

## Repository health

Before trusting a sweep:

```bash
git -C repos/<r> fsck --no-progress 2>&1 | head
git -C repos/<r> log -1 --format='%ad %cd %h %s' --date=short
```

Nonsense dates (e.g., 2085, 2077) or fetch failures mean a damaged clone — re-clone.
