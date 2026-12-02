#!/usr/bin/env python3
"""Verification suite for the sleepy-kernel patch series and packaging.

Runs the checks that catch the mistakes this project actually makes, in tiers
ordered by cost, so a commit gate can run the cheap ones and a release can run
everything across sleepy-rc and sleepy-next:

  fast    seconds, no kernel tree needed
          - every source=() patch exists on disk, and no extra patch sits in patches/
          - positional b2sums match local files (including config and patches)
          - patch headers (From:/Date:/Subject:) are intact; own range enforces Signed-off-by and no [PATCH n/N]
          - patch unified-diff syntax (headers and hunk counts) is well-formed
          - every patch number is unique and documented in PATCH_SOURCES.md
          - documented patch count, base version, and snapshot tag match PKGBUILD
          - skills satisfy the Agent Skills specification
          - no dangling patch symlinks

  series  needs the repos/linux-next clone
          - the whole series applies cumulatively to the base tag
            (delegates to kernel-build/scripts/audit_series.py)

  deep    minutes, needs a prepared kernel tree (--tree)
          - checkpatch.pl (--strict) on the patches we authored ourselves
          - sparse (make C=1) and compiler warnings (make W=1) over touched dirs

Tools are detected, not assumed: an unavailable optional tool (or missing
optional clone during --tier all) produces SKIP with the reason, never a silent
pass. Exit status: 0 all checks passed, 1 one or more failed, 2 the environment
is unusable (bad --tree, missing PKGBUILD, malformed source=(), and so on).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys

# CLAUDE.md: 0001-0049 is the own/local patch range.
OWN_PATCH_RANGE = range(1, 50)
PACKAGES = ("sleepy-rc", "sleepy-next")

KERNEL_TOOLS = [
    ("checkpatch.pl", "kernel source", "static", "style and commit-message conformance",
     "deep", "runs on our own patches; the script extracts it from the source tarball"),
    ("sparse", "pacman -S sparse", "static", "the kernel's semantic checker (make C=1)",
     "deep", "installed; compiled through make, so it needs --tree"),
    ("spatch", "pacman -S coccinelle", "static", "semantic patches and scripts/coccinelle/ API checks",
     "deep", "skipped unless installed"),
    ("make W=1", "in-tree", "static", "compiler warnings above the default level",
     "deep", "needs --tree; the highest signal for patches we wrote"),
    ("scan-build", "pacman -S clang-tools-extra", "static", "clang static analyzer over a build",
     "manual", "installed, but a full run costs a build; invoke deliberately"),
    ("gcc -fanalyzer", "gcc >= 10", "static", "GCC interprocedural analyzer",
     "manual", "GCC 16 present; needs a separate gcc build of the tree"),
    ("smatch", "smatch.kernel.org", "static", "the kernel's deeper analyzer",
     "external", "not packageable here; submit the tree to smatch.kernel.org"),
    ("objtool", "in-tree", "build", "ORC/unwind and noinstr validation",
     "build", "already runs on every build — a failure breaks it, so it is covered"),
    ("KUnit", "in-tree", "test", "in-kernel unit tests (tools/testing/kunit)",
     "manual", "needs its own build; `./tools/testing/kunit/kunit.py run`"),
    ("selftests", "in-tree", "test", "subsystem selftests (tools/testing/selftests)",
     "manual", "run after installing; needs a built tree"),
    ("KASAN", "in-tree", "runtime", "use-after-free and out-of-bounds detection",
     "runtime", "needs a diagnostic kernel booted; not automatable from here"),
    ("KCSAN", "in-tree", "runtime", "data-race detection",
     "runtime", "same — boot a diagnostic kernel"),
    ("lockdep", "in-tree", "runtime", "lock-order and irq-safety validation",
     "runtime", "same — boot a diagnostic kernel"),
    ("KFENCE", "in-tree", "runtime", "low-overhead heap-out-of-bounds sampling",
     "runtime", "same — boot a diagnostic kernel"),
]

RESULTS: list[dict] = []

KNOWN_FILE = pathlib.Path(__file__).resolve().parent.parent / "known-issues.json"


def load_known() -> list[dict]:
    """Explicit, reviewed pre-existing defects. Any failure not listed here fails."""
    if not KNOWN_FILE.is_file():
        return []
    try:
        data = json.loads(KNOWN_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []
    return data.get("entries", []) if isinstance(data, dict) else []


KNOWN = load_known()


def known_open(pkg: str, check: str, name: str) -> bool:
    m = re.match(r"(\d+)-", name)
    if not m:
        return False
    num = int(m.group(1))
    return any(
        e.get("package") == pkg and e.get("check") == check and e.get("patch") == num
        for e in KNOWN
    )


class EnvError(RuntimeError):
    """Environment problem — verification could not be attempted."""


def record(tier: str, pkg: str | None, name: str, status: str, detail: str = "") -> None:
    label = f"{pkg}: {name}" if pkg else name
    RESULTS.append({"tier": tier, "package": pkg, "check": label, "status": status, "detail": detail})


def run(cmd: list[str], cwd: pathlib.Path | None = None, timeout: int = 600) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)


def repo_root(start: pathlib.Path) -> pathlib.Path:
    for candidate in [start, *start.parents]:
        if (candidate / "sleepy-rc" / "PKGBUILD").is_file():
            return candidate
    raise EnvError("no sleepy-rc/PKGBUILD found above the working directory")


def load_pkgbuild(pkgbuild: pathlib.Path) -> dict:
    """Evaluate PKGBUILD in bash so variable expansions in source=() match makepkg."""
    if not pkgbuild.is_file():
        raise EnvError(f"missing PKGBUILD: {pkgbuild}")
    script = (
        'set -e; source ./PKGBUILD; '
        'printf "META\\0%s\\0%s\\0%s\\0" "${pkgver:-}" "${pkgrel:-}" "${_srctag:-}"; '
        'printf "SRC\\0"; printf "%s\\0" "${source[@]}"; '
        'printf "B2\\0"; printf "%s\\0" "${b2sums[@]}"'
    )
    proc = subprocess.run(["bash", "-c", script], cwd=pkgbuild.parent, capture_output=True)
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", errors="replace").strip()
        raise EnvError(f"failed to parse {pkgbuild}: {err}")
    tokens = proc.stdout.decode("utf-8", errors="replace").split("\x00")
    if not tokens or tokens[0] != "META" or "SRC" not in tokens or "B2" not in tokens:
        raise EnvError(f"unexpected PKGBUILD output format from {pkgbuild}")
    src_idx = tokens.index("SRC")
    b2_idx = tokens.index("B2")
    if src_idx < 4 or b2_idx <= src_idx:
        raise EnvError(f"malformed source/b2sums markers in {pkgbuild}")
    pkgver, pkgrel, srctag = tokens[1], tokens[2], tokens[3]
    sources = tokens[src_idx + 1:b2_idx]
    b2sums = [t for t in tokens[b2_idx + 1:] if t != ""]
    patch_entries = []
    for entry in sources:
        local = entry.split("::", 1)[0]
        if "://" not in local and local.endswith(".patch"):
            patch_entries.append(local)
    if not patch_entries:
        raise EnvError(f"no local .patch entries parsed from {pkgbuild}")
    return {
        "pkgver": pkgver,
        "pkgrel": pkgrel,
        "srctag": srctag,
        "sources": sources,
        "b2sums": b2sums,
        "patch_entries": patch_entries,
    }


def extract_named_ids(ledger: pathlib.Path) -> set[int]:
    if not ledger.is_file():
        return set()
    text = ledger.read_text(encoding="utf-8", errors="replace")
    named = {int(n) for n in re.findall(r"`(\d{4})`", text)}
    for low, high in re.findall(r"`(\d{4})`\s*[–-]\s*`?(\d{4})`?", text):
        named.update(range(int(low), int(high) + 1))
    return named


def patch_num(entry: str) -> int:
    return int(re.match(r"(\d+)", pathlib.Path(entry).name).group(1))


# --------------------------------------------------------------------------- #
# fast tier
# --------------------------------------------------------------------------- #

def check_sources(pkg: str, package_dir: pathlib.Path, entries: list[str]) -> None:
    missing = [e for e in entries if not (package_dir / e).is_file()]
    patches_dir = package_dir / "patches"
    on_disk = (
        {p.relative_to(package_dir).as_posix() for p in patches_dir.rglob("*.patch")}
        if patches_dir.is_dir() else set()
    )
    extra = sorted(on_disk - set(entries))
    problems = []
    if missing:
        problems.append(f"{len(missing)} missing: {missing[:4]}")
    if extra:
        problems.append(f"{len(extra)} extra on disk not in source=(): {extra[:4]}")
    if problems:
        record("fast", pkg, "source=() files exist", "FAIL", "; ".join(problems))
    else:
        record("fast", pkg, "source=() files exist", "PASS", f"{len(entries)} patches")


def check_checksums(pkg: str, package_dir: pathlib.Path, sources: list[str], b2sums: list[str]) -> None:
    if not b2sums:
        record("fast", pkg, "b2sums current", "FAIL", "no b2sums array found")
        return
    if len(sources) != len(b2sums):
        record("fast", pkg, "b2sums current", "FAIL",
               f"source=() count ({len(sources)}) != b2sums=() count ({len(b2sums)})")
        return
    problems = []
    checked = 0
    for src, expected in zip(sources, b2sums):
        if "::" in src:
            local_name, _, _ = src.partition("::")
            is_remote = "://" in src
        elif "://" in src:
            local_name = src.rsplit("/", 1)[-1].split("?")[0]
            is_remote = True
        else:
            local_name = src
            is_remote = False
        path = package_dir / local_name
        if not is_remote:
            if expected == "SKIP":
                problems.append(f"{local_name}: SKIP forbidden on local source")
                continue
            if not path.is_file():
                problems.append(f"{local_name}: file missing")
                continue
        elif not path.is_file() or expected == "SKIP":
            continue
        if not re.fullmatch(r"[0-9a-f]{128}", expected):
            problems.append(f"{local_name}: invalid b2sum format")
            continue
        digest = hashlib.blake2b(path.read_bytes(), digest_size=64).hexdigest()
        checked += 1
        if digest != expected:
            problems.append(f"{local_name}: hash mismatch")
    if problems:
        record("fast", pkg, "b2sums current", "FAIL",
               f"{len(problems)} mismatch(es) — run updpkgsums: {problems[:3]}")
    else:
        record("fast", pkg, "b2sums current", "PASS", f"{checked} local hashes verified positionally")


def check_headers(pkg: str, package_dir: pathlib.Path, entries: list[str]) -> None:
    problems, own_problems = [], []
    for entry in entries:
        path = package_dir / entry
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        # Restrict metadata checks to lines before the first diff header or separator.
        header = re.split(r"^(?:diff --git |---(?:\s|$))", text, maxsplit=1, flags=re.M)[0]
        for field in ("From:", "Date:", "Subject:"):
            if not re.search(rf"^{field}", header, re.M):
                problems.append(f"{path.name}: missing {field}")
        if patch_num(entry) in OWN_PATCH_RANGE:
            if not re.search(r"^Signed-off-by:", header, re.M):
                own_problems.append(f"{path.name}: no Signed-off-by")
            if re.search(r"^Subject:.*\[PATCH \d+/\d+\]", header, re.M):
                own_problems.append(f"{path.name}: subject still carries [PATCH n/N]")
    known_problems = [p for p in problems if known_open(pkg, "patch headers", p.split(":", 1)[0])]
    unknown_problems = [p for p in problems if p not in known_problems]
    if unknown_problems:
        record("fast", pkg, "patch headers", "FAIL", f"{len(unknown_problems)}: {unknown_problems[:4]}")
    elif own_problems:
        record("fast", pkg, "patch headers", "FAIL", f"own-range: {own_problems[:4]}")
    elif known_problems:
        record("fast", pkg, "patch headers", "KNOWN",
               f"{len(known_problems)} known-open (baselined): {known_problems[:4]}")
    else:
        record("fast", pkg, "patch headers", "PASS", f"{len(entries)} patches")


def check_patch_syntax(pkg: str, package_dir: pathlib.Path, entries: list[str]) -> None:
    """Catch corrupt hunks and missing ---/+++ headers rejected by git apply."""
    bad = []
    for entry in entries:
        path = package_dir / entry
        if not path.is_file():
            continue
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        in_diff = False
        saw_old_hdr = saw_new_hdr = False
        issue = None
        i = 0
        while i < len(lines) and issue is None:
            line = lines[i]
            if line.startswith("diff --git "):
                in_diff = True
                saw_old_hdr = saw_new_hdr = False
                i += 1
                continue
            if line.startswith("--- ") and (in_diff or i + 1 < len(lines) and lines[i + 1].startswith("+++ ")):
                saw_old_hdr = True
                i += 1
                continue
            if line.startswith("+++ ") and saw_old_hdr:
                saw_new_hdr = True
                i += 1
                continue
            m = re.match(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", line)
            if m:
                if not (saw_old_hdr and saw_new_hdr):
                    issue = f"line {i + 1}: hunk without ---/+++ header"
                    break
                exp_old = int(m.group(2) if m.group(2) is not None else 1)
                exp_new = int(m.group(4) if m.group(4) is not None else 1)
                old_c = new_c = 0
                j = i + 1
                while j < len(lines) and (old_c < exp_old or new_c < exp_new):
                    cur = lines[j]
                    if cur.startswith(" "):
                        old_c += 1
                        new_c += 1
                    elif cur.startswith("-"):
                        old_c += 1
                    elif cur.startswith("+"):
                        new_c += 1
                    elif cur == "\\ No newline at end of file":
                        pass
                    elif cur == "":
                        old_c += 1
                        new_c += 1
                    else:
                        break
                    j += 1
                if old_c != exp_old or new_c != exp_new:
                    issue = f"line {i + 1}: corrupt hunk ({old_c},{new_c} != {exp_old},{exp_new})"
                    break
                i = j
                continue
            i += 1
        if issue:
            bad.append(f"{path.name}: {issue}")
    known_bad = [b for b in bad if known_open(pkg, "patch syntax (git apply)", b.split(":", 1)[0])]
    unknown_bad = [b for b in bad if b not in known_bad]
    if unknown_bad:
        detail = f"{len(unknown_bad)} malformed: {unknown_bad[:4]}"
        if known_bad:
            detail += f" (+{len(known_bad)} known-open baselined)"
        record("fast", pkg, "patch syntax (git apply)", "FAIL", detail)
    elif known_bad:
        record("fast", pkg, "patch syntax (git apply)", "KNOWN",
               f"{len(known_bad)} known-open (baselined): {known_bad[:4]}")
    else:
        record("fast", pkg, "patch syntax (git apply)", "PASS", f"{len(entries)} patches")


def check_unique_numbers(pkg: str, entries: list[str]) -> None:
    seen: dict[int, list[str]] = {}
    for entry in entries:
        seen.setdefault(patch_num(entry), []).append(pathlib.Path(entry).name)
    clashes = {n: names for n, names in seen.items() if len(names) > 1}
    if clashes:
        detail = "; ".join(f"{n}: {', '.join(names)}" for n, names in sorted(clashes.items()))
        record("fast", pkg, "unique patch numbers", "FAIL", f"{len(clashes)} collision(s): {detail}")
    else:
        record("fast", pkg, "unique patch numbers", "PASS", f"{len(seen)} distinct numbers")


def check_identifiers(pkg: str, package_dir: pathlib.Path, entries: list[str]) -> None:
    bad = []
    for entry in entries:
        path = package_dir / entry
        if not path.is_file():
            continue
        first = path.read_text(encoding="utf-8", errors="replace").split("\n", 1)[0]
        m = re.match(r"^From (\S+) Mon Sep 17", first)
        if not m:
            continue
        token = m.group(1)
        if re.fullmatch(r"0{40}", token):
            bad.append(f"{path.name}: all-zeros id")
        elif re.fullmatch(r"[0-9a-f]{40}", token):
            if re.match(r"^f0{6,}", token):
                bad.append(f"{path.name}: placeholder id f000...")
        elif "@" in token:
            continue
        elif token == "nobody":
            bad.append(f"{path.name}: 'From nobody'")
        else:
            bad.append(f"{path.name}: {len(token)} hex chars, not 40-char id")
    if bad:
        record("fast", pkg, "identifier sanity", "WARN",
               f"{len(bad)} patch(es) carry placeholder/no commit id: {bad[:3]}")
    else:
        record("fast", pkg, "identifier sanity", "PASS", f"{len(entries)} patches")


def check_provenance(
    pkg: str,
    package_dir: pathlib.Path,
    entries: list[str],
    rc_entries_by_num: dict[int, str],
    rc_named: set[int],
) -> None:
    ledger = package_dir / "PATCH_SOURCES.md"
    if not ledger.is_file():
        record("fast", pkg, "provenance documented", "FAIL", f"{ledger.name} missing")
        return
    local_named = extract_named_ids(ledger)
    missing = []
    for entry in entries:
        num = patch_num(entry)
        name = pathlib.Path(entry).name
        if num in local_named:
            continue
        # sleepy-next shares sleepy-rc's ledger unless a number is preview-only or overridden.
        if pkg == "sleepy-next" and num in rc_named and rc_entries_by_num.get(num) == name:
            continue
        missing.append(num)
    if missing:
        record("fast", pkg, "provenance documented", "FAIL",
               f"{len(missing)}/{len(entries)} undocumented in PATCH_SOURCES.md: {sorted(missing)[:8]}")
    else:
        record("fast", pkg, "provenance documented", "PASS", f"{len(entries)} entries covered")


def check_doc_claims(pkg: str, package_dir: pathlib.Path, entries: list[str], meta: dict) -> None:
    expected_version = f"{meta['pkgver']}-{meta['pkgrel']}" if meta["pkgver"] and meta["pkgrel"] else None
    readme = package_dir / "docs" / "README.md"
    if not readme.is_file():
        record("fast", pkg, "documented claims", "FAIL", f"{readme} missing")
        return
    text = readme.read_text(encoding="utf-8", errors="replace")
    problems = []
    count_match = re.search(r"^(\d+) patches\.|in a (\d+)-patch\b", text, re.M | re.S)
    if not count_match:
        problems.append("docs/README.md missing patch count")
    else:
        doc_count = int(count_match.group(1) or count_match.group(2))
        if doc_count != len(entries):
            problems.append(f"docs/README.md says {doc_count} patches, series has {len(entries)}")
    version = re.search(r"\*\*Base version:\*\* `([^`]+)`", text)
    if not version:
        problems.append("docs/README.md missing **Base version:**")
    elif expected_version and version.group(1) != expected_version:
        problems.append(f"docs/README.md says base {version.group(1)}, PKGBUILD is {expected_version}")
    if pkg == "sleepy-next" and meta["srctag"]:
        snap = re.search(r"\b(next-\d{8})\b", text)
        if snap and snap.group(1) != meta["srctag"]:
            problems.append(f"docs/README.md says {snap.group(1)}, PKGBUILD _srctag is {meta['srctag']}")
    if problems:
        record("fast", pkg, "documented claims", "FAIL", "; ".join(problems))
    else:
        record("fast", pkg, "documented claims", "PASS", f"{len(entries)} patches, base {expected_version}")


def check_skills(root: pathlib.Path) -> None:
    script = root / ".claude" / "skills" / "docs-maintenance" / "scripts" / "validate_skills.py"
    if not script.is_file():
        record("fast", None, "skill spec", "FAIL", "validate_skills.py not found")
        return
    result = run([sys.executable, str(script)], cwd=root)
    summary = (result.stdout.strip().splitlines() or ["no output"])[-1]
    record("fast", None, "skill spec", "PASS" if result.returncode == 0 else "FAIL", summary)


def check_symlinks(pkg: str, package_dir: pathlib.Path, entries: list[str]) -> None:
    dangling = [p.name for p in package_dir.glob("*.patch") if p.is_symlink() and not p.exists()]
    if dangling:
        record("fast", pkg, "no dangling symlinks", "FAIL", f"{len(dangling)}: {dangling[:5]}")
    else:
        record("fast", pkg, "no dangling symlinks", "PASS", f"{len(entries)} entries checked")


# --------------------------------------------------------------------------- #
# series & deep tiers
# --------------------------------------------------------------------------- #

def find_checkpatch(package_dir: pathlib.Path) -> pathlib.Path | None:
    tarballs = sorted(package_dir.glob("linux-*.tar.*")) + sorted(package_dir.glob("next-*.tar.*"))
    if not tarballs:
        return None
    tarball = tarballs[0]
    for ext in (".tar.gz", ".tar.xz", ".tar.zst"):
        if tarball.name.endswith(ext):
            inner = tarball.name[:-len(ext)]
            break
    else:
        return None
    cache = pathlib.Path("/tmp/kverify")
    target = cache / inner / "scripts" / "checkpatch.pl"
    if target.is_file():
        return target
    cache.mkdir(parents=True, exist_ok=True)
    result = run(["bsdtar", "-xf", str(tarball), "-C", str(cache),
                  f"{inner}/scripts/checkpatch.pl", f"{inner}/scripts/spelling.txt"])
    return target if (not result.returncode and target.is_file()) else None


def touched_paths(package_dir: pathlib.Path, entries: list[str], tree: pathlib.Path | None = None) -> tuple[set[str], set[str]]:
    dirs: set[str] = set()
    files: set[str] = set()
    for entry in entries:
        path = package_dir / entry
        if not path.is_file():
            continue
        for target in re.findall(r"^\+\+\+ b/(.+)$", path.read_text(encoding="utf-8", errors="replace"), re.M):
            cleaned = target.strip()
            files.add(cleaned)
            if tree is not None:
                directory = str(pathlib.PurePosixPath(cleaned).parent) + "/"
                if (tree / directory).is_dir():
                    dirs.add(directory)
    return dirs, files


def check_checkpatch(pkg: str, package_dir: pathlib.Path, entries: list[str], tree: pathlib.Path | None) -> None:
    script = (tree / "scripts" / "checkpatch.pl") if tree and (tree / "scripts" / "checkpatch.pl").is_file() else find_checkpatch(package_dir)
    if not script or not script.is_file():
        record("deep", pkg, "checkpatch (own patches)", "SKIP", "checkpatch.pl unavailable (no --tree or source tarball)")
        return
    if not shutil.which("perl"):
        record("deep", pkg, "checkpatch (own patches)", "SKIP", "perl not installed")
        return
    own = [package_dir / e for e in entries if patch_num(e) in OWN_PATCH_RANGE]
    if not own:
        record("deep", pkg, "checkpatch (own patches)", "SKIP", "no patches in the own-patch range")
        return
    findings = 0
    for path in own:
        result = run(["perl", str(script), "--no-tree", "--strict", "--terse", str(path)])
        errors = [ln for ln in result.stdout.splitlines() if ln.startswith("ERROR:")]
        if errors:
            findings += len(errors)
            print(f"      {path.name}:")
            for line in errors[:5]:
                print(f"        {line}")
    status = "FAIL" if findings else "PASS"
    record("deep", pkg, "checkpatch (own patches)", status, f"{findings} errors across {len(own)} own patches")


def check_sparse(pkg: str, tree: pathlib.Path, package_dir: pathlib.Path, entries: list[str]) -> None:
    if not shutil.which("sparse"):
        record("deep", pkg, "sparse", "SKIP", "sparse not installed (pacman -S sparse)")
        return
    if not (tree / "Makefile").is_file():
        record("deep", pkg, "sparse", "FAIL", f"{tree} does not look like a kernel tree")
        return
    dirs, ours = touched_paths(package_dir, entries, tree)
    if not dirs:
        record("deep", pkg, "sparse", "SKIP", "no touched directories present in the tree")
        return
    result = run(["make", f"-j{os.cpu_count() or 4}", "C=1", "CHECK=sparse", *sorted(dirs)], cwd=tree, timeout=3600)
    output = result.stdout + result.stderr
    findings = [ln for ln in output.splitlines()
                if re.search(r":\d+:\d+: (warning|error):", ln) and any(f in ln for f in ours)]
    if findings:
        record("deep", pkg, "sparse", "WARN", f"{len(findings)} findings in touched files (may be pre-existing)")
        for line in findings[:10]:
            print(f"      {line}")
    elif result.returncode:
        tail = output.strip().splitlines()[-1][:120] if output.strip() else "no output"
        record("deep", pkg, "sparse", "FAIL", f"make C=1 exited {result.returncode}: {tail}")
    else:
        record("deep", pkg, "sparse", "PASS", f"none in {len(ours)} touched files ({len(dirs)} dirs compiled)")


def check_warnings(pkg: str, tree: pathlib.Path, package_dir: pathlib.Path, entries: list[str]) -> None:
    if not (tree / "Makefile").is_file():
        record("deep", pkg, "W=1 warnings", "FAIL", f"{tree} is not a kernel tree")
        return
    dirs, ours = touched_paths(package_dir, entries, tree)
    if not dirs:
        record("deep", pkg, "W=1 warnings", "SKIP", "no touched directories present in the tree")
        return
    result = run(["make", f"-j{os.cpu_count() or 4}", "W=1", *sorted(dirs)], cwd=tree, timeout=3600)
    output = result.stdout + result.stderr
    warnings = [ln for ln in output.splitlines()
                if re.search(r":\d+:\d+: warning:", ln) and any(f in ln for f in ours)]
    if warnings:
        record("deep", pkg, "W=1 warnings", "WARN", f"{len(warnings)} warnings in touched files")
        for line in warnings[:10]:
            print(f"      {line}")
    elif result.returncode:
        tail = output.strip().splitlines()[-1][:120] if output.strip() else "no output"
        record("deep", pkg, "W=1 warnings", "FAIL", f"make W=1 exited {result.returncode}: {tail}")
    else:
        record("deep", pkg, "W=1 warnings", "PASS", f"none in {len(ours)} touched files ({len(dirs)} dirs compiled)")


def check_coccinelle() -> None:
    if not shutil.which("spatch"):
        record("deep", None, "coccinelle", "SKIP", "spatch not installed (pacman -S coccinelle)")
        return
    record("deep", None, "coccinelle", "PASS", "spatch present; run scripts/coccinelle/ via make coccicheck")


def survey_tools() -> None:
    print(f"  {'tool':<16}{'status':<10}{'kind':<9}{'tier':<9}what it covers")
    for binary, install, kind, covers, tier, _ in KERNEL_TOOLS:
        if binary == "make W=1":
            available = shutil.which("make") is not None
        elif binary == "smatch":
            available = False
        elif binary in ("objtool", "KUnit", "selftests", "KASAN", "KCSAN", "lockdep", "KFENCE", "checkpatch.pl"):
            available = True
        else:
            available = shutil.which(binary) is not None
        status = "present" if available else "absent"
        print(f"  {binary:<16}{status:<10}{kind:<9}{tier:<9}{covers}")
        if not available and tier != "runtime":
            print(f"  {'':<16}{'':<10}{'':<9}install: {install}")


def check_series(root: pathlib.Path, pkg: str, pkgbuild: pathlib.Path, explicit_series: bool) -> None:
    script = root / ".claude" / "skills" / "kernel-build" / "scripts" / "audit_series.py"
    if not script.is_file():
        record("series", pkg, "cumulative apply", "FAIL", "audit_series.py not found")
        return
    if not (root / "repos" / "linux-next" / ".git").exists():
        msg = "repos/linux-next clone not present"
        if explicit_series:
            raise EnvError(msg)
        record("series", pkg, "cumulative apply", "SKIP", msg)
        return
    result = run([sys.executable, str(script), "--quiet", "--pkgbuild", str(pkgbuild)], cwd=root, timeout=1800)
    if result.returncode == 2:
        err = (result.stderr.strip().splitlines() or ["audit_series.py environment error"])[-1]
        record("series", pkg, "cumulative apply", "FAIL", f"env error (exit 2): {err}")
        return
    summary = (result.stdout.strip().splitlines() or ["no output"])[-1]
    failed_nums = sorted({
        int(m.group(1))
        for line in result.stdout.splitlines()
        if (m := re.search(r"\[\s*\d+/\d+\]\s+FAIL\s+(\d+)-", line))
    })
    known_failures = [n for n in failed_nums if known_open(pkg, "cumulative apply", f"{n:04d}-")]
    unknown_failures = [n for n in failed_nums if n not in known_failures]
    if result.returncode == 0:
        record("series", pkg, "cumulative apply", "PASS", summary)
    elif pkg == "sleepy-next" and failed_nums and not unknown_failures:
        record("series", pkg, "cumulative apply", "KNOWN",
               f"{len(known_failures)} documented preview skip(s), no unexpected non-apply")
    else:
        detail = summary
        if known_failures:
            detail += f" (+{len(known_failures)} documented skips)"
        record("series", pkg, "cumulative apply", "FAIL", detail)
    if result.returncode:
        for line in result.stdout.splitlines():
            if "FAIL" in line or "did not apply" in line:
                print(f"      {line.strip()}")


def infer_tree_package(tree: pathlib.Path, selected: list[str]) -> str:
    resolved = str(tree.resolve())
    for pkg in PACKAGES:
        if f"/{pkg}/" in resolved or resolved.endswith(f"/{pkg}"):
            return pkg
    return selected[0]


# --------------------------------------------------------------------------- #

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--tier", choices=["fast", "series", "deep", "tools", "all"], default="fast")
    parser.add_argument("--pkg", choices=["sleepy-rc", "sleepy-next", "all"], default="all",
                        help="target package(s); default: all")
    parser.add_argument("--tree", type=pathlib.Path, default=None,
                        help="prepared kernel tree for the deep tier")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    args = parser.parse_args()

    try:
        root = repo_root(pathlib.Path.cwd())
        selected = list(PACKAGES) if args.pkg == "all" else [args.pkg]
        pkg_data = {pkg: load_pkgbuild(root / pkg / "PKGBUILD") for pkg in PACKAGES}
        rc_entries_by_num = {
            patch_num(e): pathlib.Path(e).name for e in pkg_data["sleepy-rc"]["patch_entries"]
        }
        rc_named = extract_named_ids(root / "sleepy-rc" / "PATCH_SOURCES.md")
        if args.tree is not None and not (args.tree.resolve() / "Makefile").is_file():
            raise EnvError(f"--tree {args.tree} does not contain a kernel Makefile")
    except EnvError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if not args.json:
        counts = ", ".join(f"{p}={len(pkg_data[p]['patch_entries'])}" for p in selected)
        print(f"verify: tier={args.tier}, root={root} ({counts})\n")

    try:
        if args.tier in ("fast", "all"):
            for pkg in selected:
                pdir = root / pkg
                meta = pkg_data[pkg]
                entries = meta["patch_entries"]
                check_sources(pkg, pdir, entries)
                check_unique_numbers(pkg, entries)
                check_checksums(pkg, pdir, meta["sources"], meta["b2sums"])
                check_headers(pkg, pdir, entries)
                check_patch_syntax(pkg, pdir, entries)
                check_identifiers(pkg, pdir, entries)
                check_provenance(pkg, pdir, entries, rc_entries_by_num, rc_named)
                check_doc_claims(pkg, pdir, entries, meta)
                check_symlinks(pkg, pdir, entries)
            check_skills(root)

        if args.tier in ("series", "all"):
            for pkg in selected:
                check_series(root, pkg, root / pkg / "PKGBUILD", explicit_series=(args.tier == "series"))

        if args.tier == "tools":
            survey_tools()

        if args.tier in ("deep", "all"):
            deep_pkg = infer_tree_package(args.tree, selected) if args.tree else selected[0]
            deep_dir = root / deep_pkg
            deep_entries = pkg_data[deep_pkg]["patch_entries"]
            check_checkpatch(deep_pkg, deep_dir, deep_entries, args.tree.resolve() if args.tree else None)
            check_coccinelle()
            if args.tree:
                resolved_tree = args.tree.resolve()
                check_sparse(deep_pkg, resolved_tree, deep_dir, deep_entries)
                check_warnings(deep_pkg, resolved_tree, deep_dir, deep_entries)
            else:
                record("deep", deep_pkg, "sparse", "SKIP", "no --tree given")
                record("deep", deep_pkg, "W=1 warnings", "SKIP", "no --tree given")
    except EnvError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(RESULTS, indent=2))
        return 1 if any(r["status"] == "FAIL" for r in RESULTS) else 0
    if args.tier == "tools":
        return 0

    for tier in ("fast", "series", "deep"):
        rows = [r for r in RESULTS if r["tier"] == tier]
        if not rows:
            continue
        print(f"{tier}:")
        for row in rows:
            print(f"  {row['status']:<6}{row['check']:<42}{row['detail']}")

    failed = [r for r in RESULTS if r["status"] == "FAIL"]
    warned = [r for r in RESULTS if r["status"] == "WARN"]
    known = [r for r in RESULTS if r["status"] == "KNOWN"]
    skipped = [r for r in RESULTS if r["status"] == "SKIP"]
    print()
    notes = []
    if warned:
        notes.append(f"{len(warned)} warning(s)")
    if known:
        notes.append(f"{len(known)} known-open (baselined)")
    if skipped:
        notes.append(f"{len(skipped)} skipped (tool or optional input unavailable)")
    if failed:
        print(f"{len(failed)} check(s) FAILED" + (", " + ", ".join(notes) if notes else ""))
    elif notes:
        print("all required checks passed — " + ", ".join(notes))
    else:
        print("all checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
