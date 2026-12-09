#!/usr/bin/env python3
"""Verify that every patch in the series applies, in order, to a pristine base.

This is the authoritative check for the sleepy-kernel series. Applying the
patches one at a time in isolation gives false negatives, and GNU patch's exit
status alone is not enough: with ``--forward`` a patch whose content is already
present is *skipped* and reported as success. A skipped patch is an inert
no-op, so this script detects three failure modes per patch:

* a non-zero exit from ``patch``,
* ``FAILED`` (a rejected hunk), and
* ``Skipping patch`` / ``Reversed`` (silently did nothing).

Run it before a build, and after any change to the series or to source=():

    python3 .claude/skills/kernel-build/scripts/audit_series.py

It creates an isolated scratch worktree and removes only worktrees it created,
leaving any pre-existing directory untouched. Exit status is 0 when every
patch applied, 1 when any patch failed or was skipped, and 2 when the
environment is not usable.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

# `patch` prints these when it did NOT apply the patch cleanly. "Skipping patch"
# and "Reversed" appear when patch believes the change is already present.
FAILURE_MARKERS = ("FAILED", "Skipping patch", "Reversed (or previously applied)")


class AuditError(RuntimeError):
    """Environment problem — the audit could not be attempted."""


def find_repo_root(start: Path) -> Path:
    """Walk up from *start* until a directory containing sleepy-rc/PKGBUILD is found."""
    for candidate in [start, *start.parents]:
        if (candidate / "sleepy-rc" / "PKGBUILD").is_file():
            return candidate
    raise AuditError(
        "could not find the repository root (no sleepy-rc/PKGBUILD above "
        f"{start}). Run this from inside the sleepy-kernel checkout."
    )


def parse_pkgbuild(pkgbuild: Path) -> tuple[str, list[str]]:
    """Evaluate PKGBUILD in bash to extract (_srctag, local patch paths)."""
    if not pkgbuild.is_file():
        raise AuditError(f"no PKGBUILD at {pkgbuild}")
    script = 'set -e; source ./PKGBUILD; printf "%s\\0" "${_srctag:-}"; printf "%s\\0" "${source[@]}"'
    proc = subprocess.run(["bash", "-c", script], cwd=pkgbuild.parent, capture_output=True)
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", errors="replace").strip()
        raise AuditError(f"failed to evaluate {pkgbuild}: {err}")
    tokens = proc.stdout.decode("utf-8", errors="replace").split("\x00")
    if not tokens:
        raise AuditError(f"empty PKGBUILD output for {pkgbuild}")
    srctag = tokens[0]
    entries = []
    for raw in tokens[1:]:
        local = raw.split("::", 1)[0]
        if "://" not in local and local.endswith(".patch"):
            entries.append(local)
    if not entries:
        raise AuditError(f"source=() in {pkgbuild} lists no .patch files")
    return srctag, entries


def derive_tag(srctag: str) -> str:
    """Map PKGBUILD _srctag to the upstream git ref without stale fallbacks."""
    if not srctag:
        raise AuditError("_srctag is missing from PKGBUILD; pass --tag explicitly")
    if srctag.startswith("linux-"):
        return "v" + srctag[len("linux-"):]
    if srctag.startswith("next-"):
        return srctag
    raise AuditError(f"cannot derive base git tag from _srctag={srctag!r}; pass --tag explicitly")


def run(cmd: list[str], cwd: Path | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def make_worktree(repo: Path, worktree: Path, tag: str) -> None:
    """Create a fresh detached worktree at *tag* without clobbering an existing path."""
    if worktree.exists():
        raise AuditError(
            f"worktree path {worktree} already exists; remove it first or pass another --worktree"
        )
    result = run(["git", "worktree", "add", "--quiet", "--detach", str(worktree), tag], cwd=repo)
    if result.returncode:
        raise AuditError(
            f"could not create a worktree at {tag} in {repo}:\n"
            f"  {result.stderr.strip()}\n"
            "Fetch the tag first, or pass --tag with one that exists."
        )


def audit(worktree: Path, patches: list[Path], quiet: bool = False) -> list[tuple[Path, str]]:
    """Apply each patch in order; return the failures as (patch, reason) pairs."""
    failures: list[tuple[Path, str]] = []
    for index, patch in enumerate(patches, start=1):
        content = patch.read_bytes()
        # Mirror prepare(): dry-run first, and skip the patch entirely when the
        # dry-run fails, so rejected hunks cannot dirty the tree for the
        # patches that follow.
        result = subprocess.run(
            ["patch", "-p1", "--forward", "-F2", "--dry-run"],
            input=content,
            cwd=worktree,
            capture_output=True,
        )
        output = (result.stdout + result.stderr).decode("utf-8", "replace")
        marker = next((m for m in FAILURE_MARKERS if m in output), None)
        failed = result.returncode != 0 or marker is not None
        if not failed:
            result = subprocess.run(
                ["patch", "-p1", "--forward", "-F2"],
                input=content,
                cwd=worktree,
                capture_output=True,
            )
            output = (result.stdout + result.stderr).decode("utf-8", "replace")
            marker = next((m for m in FAILURE_MARKERS if m in output), None)
            failed = result.returncode != 0 or marker is not None
        if failed:
            reason = marker or f"patch exited {result.returncode}"
            rejected = [ln.strip() for ln in output.splitlines() if "FAILED at" in ln]
            if rejected:
                reason = f"{reason} ({'; '.join(rejected[:3])})"
            failures.append((patch, reason))
        if not quiet or failed:
            print(f"  [{index:>3}/{len(patches)}] {'FAIL' if failed else 'ok  '} {patch.name}")
    return failures


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pkg", choices=["sleepy-rc", "sleepy-next"], default="sleepy-rc",
                        help="target package directory (default: sleepy-rc)")
    parser.add_argument("--pkgbuild", type=Path, default=None, help="override PKGBUILD path")
    parser.add_argument("--repo", type=Path, default=None, help="clone to branch the worktree from; default: repos/linux-next")
    parser.add_argument("--tag", default=None, help="base tag; default: derived from _srctag in PKGBUILD")
    parser.add_argument("--worktree", type=Path, default=None, help="explicit scratch worktree path (must not already exist)")
    parser.add_argument("--keep", action="store_true", help="leave the worktree in place afterwards")
    parser.add_argument("--quiet", action="store_true", help="print only failures and summary")
    args = parser.parse_args()

    created_worktree = False
    worktree: Path | None = None
    repo: Path | None = None

    try:
        root = find_repo_root(Path.cwd())
        pkgbuild = (args.pkgbuild or root / args.pkg / "PKGBUILD").resolve()
        package_dir = pkgbuild.parent
        repo = (args.repo or root / "repos" / "linux-next").resolve()

        if not (repo / ".git").exists():
            raise AuditError(
                f"{repo} is not a git clone. Clone it with "
                '--shallow-since="YYYY-MM-DD" (never --depth=1), or pass --repo.'
            )

        srctag, entries = parse_pkgbuild(pkgbuild)
        tag = args.tag or derive_tag(srctag)

        patches: list[Path] = []
        missing: list[str] = []
        for entry in entries:
            path = package_dir / entry
            (patches if path.is_file() else missing).append(path if path.is_file() else entry)
        if missing:
            raise AuditError(
                "source=() lists patch files that do not exist on disk:\n  "
                + "\n  ".join(str(m) for m in missing)
            )

        if run(["git", "rev-parse", "--verify", f"{tag}^{{commit}}"], cwd=repo).returncode:
            raise AuditError(
                f"tag {tag} is not in {repo}. Fetch it (git fetch origin tag {tag}) "
                "or pass --tag with one that exists."
            )

        if args.worktree is not None:
            worktree = args.worktree.resolve()
        else:
            repos_dir = (root / "repos").resolve()
            repos_dir.mkdir(parents=True, exist_ok=True)
            tmp_dir = Path(tempfile.mkdtemp(prefix="_audit_", dir=repos_dir))
            tmp_dir.rmdir()
            worktree = tmp_dir

        if not args.quiet:
            print(f"Base tag:  {tag}", flush=True)
            print(f"Series:    {len(patches)} patches, from {pkgbuild}", flush=True)
            print(f"Worktree:  {worktree}", flush=True)

        make_worktree(repo, worktree, tag)
        created_worktree = True
        failures = audit(worktree, patches, quiet=args.quiet)
    except AuditError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    finally:
        if created_worktree and worktree is not None and repo is not None and not args.keep:
            run(["git", "worktree", "remove", "--force", str(worktree)], cwd=repo)
            run(["git", "worktree", "prune"], cwd=repo)

    if failures:
        print(f"\nFAILED: {len(failures)} of {len(patches)} patches did not apply cleanly:")
        for patch, reason in failures:
            print(f"  {patch.name}: {reason}")
        print(
            "\nA 'Skipping patch' entry is inert, not a success — either the change is\n"
            "already upstream in the base, or its context has drifted and it needs a rebase."
        )
        return 1

    print(f"\nOK: all {len(patches)} patches applied cleanly to {tag}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
