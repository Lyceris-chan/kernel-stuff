---
name: kernel-verify
description: >
  Runs the sleepy-kernel verification suite — patch hygiene, checksums, provenance, documented claims, skill-spec compliance, the cumulative apply, plus checkpatch and sparse in the deep tier. Use before committing or releasing, when asked to verify the series or the packaging, or when a change to patches, PKGBUILD, or docs needs checking.
---

> Defaults to checking **both `sleepy-rc/` and `sleepy-next/`** (`--pkg all`); pass `--pkg sleepy-rc` or `--pkg sleepy-next` to narrow a run (see `CLAUDE.md` → Two packages).

# Verify the series and the packaging

One entry point:

```bash
python3 .claude/skills/kernel-verify/scripts/verify.py            # fast tier (both packages)
python3 .claude/skills/kernel-verify/scripts/verify.py --pkg sleepy-rc
python3 .claude/skills/kernel-verify/scripts/verify.py --tier series
python3 .claude/skills/kernel-verify/scripts/verify.py --tier deep --tree <prepared-tree>
python3 .claude/skills/kernel-verify/scripts/verify.py --tier all --tree <tree>
```

Exit status is `0` when every check passed, `1` when one failed, and `2` when
the environment is unusable (no PKGBUILD, malformed `source=()`, bad `--tree`,
or `--tier series` without `repos/linux-next`). `--json` emits the results for
a hook or CI to consume.

## What the tiers cost and cover

| Tier | Cost | Needs | Checks |
|---|---|---|---|
| `fast` | seconds | nothing | `source=()` patches exist and nothing extra sits in `patches/`; no two patches share a number; positional `b2sums` match local files; `From:`/`Date:`/`Subject:` intact (own range enforces `Signed-off-by` and no `[PATCH n/N]`); patch unified-diff syntax (`git apply` clean); each patch carries a real commit id or none; every patch number documented in `PATCH_SOURCES.md`; documented patch count, base version, and snapshot tag match PKGBUILD; skills satisfy the Agent Skills spec; no dangling symlinks |
| `series` | minutes | `repos/linux-next` | the whole series applies cumulatively to the base tag |
| `deep` | minutes | a prepared kernel tree | `checkpatch.pl --strict` on the own-patch range; `coccinelle` availability; `sparse` (`make C=1`) and `make W=1` warnings over touched directories |

**A missing optional tool or absent optional clone in `--tier all` is a `SKIP`
with the reason, never a silent pass.** `--tier all` without `--tree` still
runs `checkpatch` (if a tarball or extracted tree provides it) and `coccinelle`,
while recording `SKIP` for `sparse` and `W=1`. Explicit `--tier series` without
`repos/linux-next` exits `2`. Do not invoke `agy` as a default verifier,
subagent, or fallback — AGY is opt-in only.

## The wrong tools, and why

Do not reach for `cppcheck` here. It cannot parse kernel headers or the macro
soup in `linux/`, and no kernel developer runs it on the tree — it produces
thousands of false positives and hides real findings. The kernel's own tooling
is strictly better and is what this suite uses:

| Tool | Role | Availability here |
|---|---|---|
| `checkpatch.pl` | style and commit-message conformance | ships in the kernel source; the script extracts it from the source tarball into `/tmp/kverify` |
| `sparse` | the kernel's semantic checker (`make C=1`) | installed; `pacman -S sparse` elsewhere |
| `scan-build` | clang static analyzer | installed |
| `coccinelle` (`spatch`) | semantic patching and its `scripts/coccinelle/` checks | not installed; `pacman -S coccinelle` |
| `smatch` | the kernel's deeper analyzer | a separate build; run it at smatch.kernel.org instead |

## Where each check comes from

Each check exists because this project has actually got it wrong:

- **`b2sums` current** — forgetting `updpkgsums` after a patch edit is the
  single most common cause of a build that refuses to start.
- **Patch numbers documented** — a patch in `source=()` but absent from
  `PATCH_SOURCES.md` is a provenance failure.
- **No duplicate patch numbers** — every other check works on *sets* of numbers,
  so a collision comes out one short and stays invisible; only a check that
  keeps the full list can see it. Two different DCN4 patches both shipped as
  `1140`, which made "patch 1140" ambiguous in the ledger and the changelog.
- **Identifier sanity** — the `From <id> Mon Sep 17` line is checked for its
  *shape*, because `patch headers` checks `From:`/`Date:`/`Subject:`. An
  extraction tool previously wrote placeholder IDs or `From nobody` into
  patches without failing header checks.
- **Documented claims** — `docs/README.md` in either package can drift from its
  `PKGBUILD` when counts, versions, or `_srctag` move on.
- **Dangling symlinks** — dropped patches leave their `NNNN-*.patch` symlink
  behind, which misleads the next audit.
- **Cumulative apply** — neither `git apply --check` nor a single-patch dry-run
  is sufficient; see the `kernel-build` skill.
- **checkpatch on our own patches only** — `CLAUDE.md` defines `0001`–`0049` as
  the own-patch range so upstream style checks focus there rather than drowning
  in upstream backport noise.

## Deep tier needs a prepared tree

`--tree` must point at a kernel tree that has been configured and built — sparse
compiles through `make`, so it needs the generated headers and `.config`:

```bash
cd sleepy-rc && rm -rf src pkg && makepkg -o     # prepare only, keeps src/
python3 .claude/skills/kernel-verify/scripts/verify.py --tier deep \
    --tree sleepy-rc/src/linux-<version>     # the directory makepkg -o created
```

Run `--tier all` before a release; run the `fast` tier before every commit (the
repository's commit hook does this automatically).
