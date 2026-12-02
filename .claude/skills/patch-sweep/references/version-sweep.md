# Version sweep: bringing carried patches to their latest revision

Compares every carried patch against newer postings in the mirrors and filters
out draft history, resends, and incompatible bases.

## Contents

- [Match on the subject, not the index](#match-on-the-subject-not-the-index)
- [Filter 1: already merged upstream](#filter-1-already-merged-upstream)
- [Filter 2: content-identical](#filter-2-content-identical)
- [Filter 3: written against a different base](#filter-3-written-against-a-different-base)
- [Reporting](#reporting)

## Match on the subject, not the index

Identify postings by **normalised subject** and `vN` revision in `[PATCH vN …]`.
**Ignore `n/m` denominators** (a resized series renumbers every patch, which
previously hid ACPI CPPC v7 when `N/15` became `N/20`). Skip `Re:` replies:

```python
def norm(s):                      # strip [PATCH ...] and punctuation
    return re.sub(r'[^a-z0-9]', '', re.sub(r'\[PATCH[^\]]*\]', '', s).strip().lower())

def ver(s):                       # the vN, defaulting to 1
    m = re.search(r'\[PATCH[^\]]*\bv(\d+)\b', s)
    return int(m.group(1)) if m else 1
```

Check the posting **date** as well as `vN` — older postings can carry higher `vN`
numbers (e.g., `1151` had an older "v4").

## Filter 1: already merged upstream

If the carried patch came from a merged commit, a newer mailing-list posting is
draft history. Test commit presence directly (`torvalds` vs `linux-next` can
differ on hashes/subjects):

```bash
git -C repos/torvalds cat-file -e <sha> 2>/dev/null && echo merged
```

## Filter 2: content-identical

Higher `vN` postings are often plain resends/rebases. Compare changed lines as a
set — **never hash the diff body** (shifted hunk offsets change hashes):

```python
def lset(t):
    return sorted(l for l in t.split('\n')
                  if l[:1] in '+-' and not l.startswith(('+++', '---')))

delta = set(lset(newer)) - set(lset(ours))
```

Empty `delta` → resend with no semantic change; ignore. Non-empty → Filter 3.

## Filter 3: written against a different base

Test both directions against the **series-applied** tree (never a plain source
copy without `.git`, or `git -C` walks up to the enclosing repo):

```bash
[ -d repos/_audit ] || python3 .claude/skills/kernel-build/scripts/audit_series.py --keep --worktree repos/_audit
patch -d repos/_audit -R -p1 --batch --forward -F2 --dry-run < cand.patch
patch -d repos/_audit -p1 --batch --forward -F2 --dry-run < cand.patch
```

| Result | Meaning |
|---|---|
| reverse clean | already carried — no action |
| forward clean | adoptable |
| **neither clean** | targets post-base API — keep current patch and defer to next version bump |

## Reporting

For every hit record: carried number, both `vN` versions, posting date and list,
changed-line delta, and which filter decided it. Never report an unfiltered
"N updates available" count.
