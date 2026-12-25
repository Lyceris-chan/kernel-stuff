# Sweep sources and access

## Inventory

Paths below are relative to `repos/`. Check each local remote and the
target ledgers for exact branches. Clones are user-managed. Restore only
a source needed for this task, with history covering the full scan.

| Area | Sources and non-default refs |
|---|---|
| Bases | `torvalds`, newest published `linux-next` tag, `stable-queue` |
| DRM | `drm-next`, `drm-misc`, `agd5f-linux` including `amd-staging-drm-next`, `pixelcluster-kernel`, merge-window pulls |
| CPU and memory | `linux-pm`, `tip`, `akpm-mm` including `mm-everything`, fixes and unstable refs |
| Distributions | `cachyos-linux` per-line branches, `linux-cachyos`, `cachyos-kernel-patches`, `sirlucjan-kernel-patches`, `linux-tkg` and extracted `xanmod/` files |
| Independent | `lru_cast`, `firelzrd-nap`, `kernel-salkim`, `kernel-salkim-74` and `linux-salkim` |
| Discussions | DRM work items and uploads, list archives, lore git mirrors, upstream review threads and Phoronix leads |

## Confirm coverage

- Check `.git` or a bare mirror's `HEAD`, `objects` and `refs`. Verify the
  absolute git directory belongs to the intended clone. `git -C` in a
  plain archive directory can silently walk up into sleepy-kernel.
- For a verified clone compare `git ls-remote --heads origin` with
  `git for-each-ref refs/remotes/origin` after fetching. Check refspecs,
  fetch missed branches explicitly and record stale or failed refs.
  A bare mirror may store heads directly. Avoid a bulk prune.
- Query `git ls-remote --tags --refs origin 'next-*'` in `linux-next`.
  Verify the exact tag and peeled commit. Do not rely on local `master`.
  Search subjects and paths across refreshed refs. Keep the complete
  log and exit status before sampling the output.
- Use `--shallow-since` with overlap or sufficient depth on servers that
  reject date-based fetches. Inspect shallow boundaries before ancestry
  tests. Avoid overriding `GIT_SHALLOW_FILE`. Confirm a change at the
  target ref using the code itself. An object lookup proves availability
  only. Trace news and third-party claims to the original diff.

## Obtain the original mail

Use lore's **git** endpoints (`https://lore.kernel.org/LIST/EPOCH`) and
the active epoch. Use `git show COMMIT:m` for raw mail. Check LKML, mm,
sched-ext, PM, block, io-uring, NVMe, PCI, netdev, fsdevel, cgroups,
stable and relevant driver lists. Also check `amd-gfx` and `dri-devel`
monthly archives at `https://lists.freedesktop.org/archives/` and local
`mailing-lists/`. Verify month coverage, sizes, gzip integrity and dates.
Avoid the lore browser UI.

Use `git mailinfo` on the original MIME message. Retain the header fields,
Message-ID, commit message and trailers. Look for `diff --git` or `--- a/`.
Verify `Signed-off-by`, file and hunk counts, whitespace and operators.
Blind quoted-printable decoding once turned `==` into assignment. Compare
added lines with the raw original. If HTML or a mailer lost indentation,
prefer a clean upstream copy. Document any verified reconstruction.
Sanitize folded subjects and path separators before creating files.

## DRM work items

Use GitLab's published API with plain `curl -fsS`. The code project is
`agd5f%2Flinux`. Issues belong to `drm%2Famd`. For a first page set `since`
to a UTC timestamp covering the previous sweep.

```bash
curl -fsS -G 'https://gitlab.freedesktop.org/api/v4/projects/drm%2Famd/issues' \
  --data-urlencode "updated_after=${since:?}" --data 'state=all' \
  --data 'per_page=100' --data 'page=1' --dump-header -
```

Follow pagination to the end and check totals when available. Inspect
recent notes on older items, including links, attachments and patch files.
Use public GraphQL issue notes if REST notes are unavailable. Paginate
the notes connection too. Small batches of ten avoided a complexity error
seen at fifteen. Check GraphQL `errors` even on HTTP 200. If access is
unavailable, record the gap. Verify that each proposed SHA resolves to a
commit in the correct project. Image uploads also contain hex strings.
