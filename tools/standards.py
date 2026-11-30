# SPDX-License-Identifier: LicenseRef-Proprietary
"""The spec's rules that a program can check in any repo, checked.

`python -I tools/standards.py REPO...` prints one line per finding,
`repo/file:line: RULE-ID: what is wrong` (`style-finding-names-rule-id`), and exits 1
when there is one. `--summary` prints a count per repo and rule instead.

`--known FILE` names a repo's list of the faults it had on the day its check
first ran the tool, one per line as the tool prints them without the line
number. A fault on the list passes; a fault not on it fails, and so does a
line whose fault is gone, so the list only gets shorter. `--write-known FILE`
writes the list from what the tool finds now.

Each check is a function of a `Repo`: its tracked files, the text of the ones
a check reads, and its hooks setting. `load` reads a real repo; a test hands
the checks a made-up one (`tests/test_standards.py`).
"""

from __future__ import annotations

import dataclasses
import json
import os
import re
import subprocess
import sys
from collections.abc import Callable

READ_FIRST = ("CLAUDE.md", "AGENTS.md")
CODE = re.compile(r"\.(py|js|ts|go|rs)$")
GENERATED = re.compile(r"\.d\.ts$")
SPDX_WITHIN = 2000
STATES = ("open", "waiting", "in progress", "done")
LANE_COLUMNS = ["id", "what it is", "whose", "state", "waits on", "branch", "doc"]
# arc42's twelve sections, each by the words a heading must hold.
ARC42 = (
    ("1", "introduction and goals", ("introduction", "goals")),
    ("2", "constraints", ("constraints",)),
    ("3", "context and scope", ("context",)),
    ("4", "solution strategy", ("solution strategy",)),
    ("5", "building block view", ("building block",)),
    ("6", "runtime view", ("runtime",)),
    ("7", "deployment view", ("deployment",)),
    ("8", "crosscutting concepts", ("crosscutting",)),
    ("9", "architecture decisions", ("decisions",)),
    ("10", "quality requirements", ("quality",)),
    ("11", "risks and technical debt", ("risks",)),
    ("12", "glossary", ("glossary",)),
)
# The words that show a security or privacy claim; "secure" alone reads too many ways.
CLAIM = re.compile(r"\b(privacy|encrypt\w*|confidential\w*)\b", re.IGNORECASE)
LIKELIHOODS = ("low", "medium", "high")
# A dated doc's opening from the deleted O-answer-first (CHANGES.md, Nov 14), as a heading or a
# bold label; sessions kept copying it from older docs. A mention in running text is not found.
RETIRED_OPENING = re.compile(r"^(#{1,6} +|\*\*)(the |short )?answer first\b", re.IGNORECASE)
DATED_DOC = re.compile(r"^docs/.+\.md$")
# A manifest, what in it shows a third-party dependency, and its lock files.
MANIFESTS = (
    ("package.json", None, ("package-lock.json", "pnpm-lock.yaml", "yarn.lock", "bun.lock", "bun.lockb")),
    ("Cargo.toml", re.compile(r"^\[(.*\.)?(dev-|build-)?dependencies\b", re.MULTILINE), ("Cargo.lock",)),
    (
        "pyproject.toml",
        re.compile(r"^(dependencies\s*=\s*\[\s*[\"']|\[tool\.poetry\.dependencies\])", re.MULTILINE),
        ("uv.lock", "poetry.lock", "pdm.lock"),
    ),
    ("Package.swift", re.compile(r"\.package\("), ("Package.resolved",)),
)


@dataclasses.dataclass(frozen=True)
class Finding:
    rule: str
    file: str
    line: int
    message: str


@dataclasses.dataclass(frozen=True)
class Repo:
    """What the checks read of a repo: tracked paths, texts, and the hooks setting."""

    tracked: tuple[str, ...]
    texts: dict[str, str]
    hooks_path: str = ""

    def text(self, path: str) -> str | None:
        return self.texts.get(path)

    def is_the_spec(self) -> bool:
        """The spec's own DESIGN.md is a rule file, not the design of a system."""
        return "tools/rules.py" in self.tracked and "WORKING.md" in self.tracked

    def has_code(self) -> bool:
        return any(CODE.search(path) and not GENERATED.search(path) for path in self.tracked)


def headings(text: str) -> list[tuple[int, int, str]]:
    """Each heading as (line, level, title in lower case, hyphens as spaces removed)."""
    found = []
    for number, line in enumerate(text.split("\n"), 1):
        match = re.match(r"(#{1,6}) +(.*)", line)
        if match:
            found.append((number, len(match.group(1)), match.group(2).lower().replace("cross-cutting", "crosscutting")))
    return found


def section(text: str, words: tuple[str, ...]) -> tuple[int, str] | None:
    """The first level-two section whose heading holds every word: its line and its text."""
    lines = text.split("\n")
    found = headings(text)
    for index, (number, level, title) in enumerate(found):
        if level == 2 and all(word in title for word in words):
            end = next((n for n, lvl, _ in found[index + 1 :] if lvl <= 2), len(lines) + 1)
            return number, "\n".join(lines[number : end - 1])
    return None


def cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def tables(text: str, first_line: int = 1) -> list[tuple[int, list[str], list[tuple[int, list[str]]]]]:
    """Each Markdown table as (line, header cells in lower case, rows with their lines)."""
    found = []
    lines = text.split("\n")
    index = 0
    while index < len(lines) - 1:
        if lines[index].lstrip().startswith("|") and re.match(r"\s*\|[\s:|-]+\|\s*$", lines[index + 1]):
            header = [cell.lower() for cell in cells(lines[index])]
            rows = []
            at = index + 2
            while at < len(lines) and lines[at].lstrip().startswith("|"):
                rows.append((first_line + at, cells(lines[at])))
                at += 1
            found.append((first_line + index, header, rows))
            index = at
        else:
            index += 1
    return found


def column(header: list[str], *words: str) -> int | None:
    """The first column whose heading holds one of the words."""
    return next((i for i, cell in enumerate(header) if any(word in cell for word in words)), None)


def check_lanes(repo: Repo) -> list[Finding]:
    text = repo.text("LANES.md")
    if text is None:
        return [Finding("work-item-file-in-repo", "LANES.md", 0, "the repo has no LANES.md at its root")]
    # The second column names what the work is, and repos word its heading differently.
    found = [table for table in tables(text) if table[1][:1] + table[1][2:] == LANE_COLUMNS[:1] + LANE_COLUMNS[2:]]
    if not found:
        return [Finding("work-item-file-in-repo", "LANES.md", 0, f"no table with the columns {', '.join(LANE_COLUMNS)}")]
    findings = []
    seen: set[str] = set()
    for line, row in found[0][2]:
        row = row + [""] * (len(LANE_COLUMNS) - len(row))
        lane, state, waits_on, branch = row[0], row[3], row[4], row[5]
        if lane in seen:
            findings.append(Finding("work-item-file-checked-against-git", "LANES.md", line, f"{lane}: a second lane with this id"))
        seen.add(lane)
        if state not in STATES:
            findings.append(Finding("work-item-file-checked-against-git", "LANES.md", line, f"{lane}: the state {state!r} is not one of {', '.join(STATES)}"))
        if state == "waiting" and not waits_on:
            findings.append(Finding("work-item-file-checked-against-git", "LANES.md", line, f"{lane}: waiting, and it names nothing it waits on"))
        if state == "in progress" and not branch:
            findings.append(Finding("work-item-file-checked-against-git", "LANES.md", line, f"{lane}: in progress, and it names no branch"))
    return findings


def check_license_files(repo: Repo) -> list[Finding]:
    return [
        Finding("git-license-and-conduct-files", name, 0, f"{name} is not at the repo's root")
        for name in ("LICENSE", "CODE_OF_CONDUCT.md")
        if name not in repo.tracked
    ]


def check_disclosure(repo: Repo) -> list[Finding]:
    if not repo.has_code() or "SECURITY.md" in repo.tracked:
        return []
    return [Finding("git-security-policy-file", "SECURITY.md", 0, "the repo holds code and has no SECURITY.md at its root")]


def check_spdx(repo: Repo) -> list[Finding]:
    return [
        Finding("git-spdx-license-identifier", path, 1, f"no SPDX-License-Identifier in the first {SPDX_WITHIN} characters")
        for path in repo.tracked
        if CODE.search(path)
        and not GENERATED.search(path)
        and repo.text(path) is not None
        and "SPDX-License-Identifier:" not in repo.texts[path][:SPDX_WITHIN]
    ]


def check_hooks_on(repo: Repo) -> list[Finding]:
    has_hooks = any(path.startswith(".githooks/") for path in repo.tracked)
    if has_hooks and repo.hooks_path != ".githooks":
        return [Finding("git-hooks-path-set", ".githooks", 0, "this clone has not turned its hooks on (core.hooksPath is not .githooks)")]
    return []


def has_dependencies(name: str, shows: re.Pattern[str] | None, text: str) -> bool:
    if shows is not None:
        return bool(shows.search(text))
    try:
        manifest = json.loads(text)
    except ValueError:
        return False
    return any(manifest.get(key) for key in ("dependencies", "devDependencies", "optionalDependencies"))


def check_lock_file(repo: Repo) -> list[Finding]:
    findings = []
    for path in repo.tracked:
        folder, _, base = path.rpartition("/")
        for name, shows, locks in MANIFESTS:
            text = repo.text(path)
            if base != name or text is None or not has_dependencies(name, shows, text):
                continue
            # A workspace keeps one lock file above its members, so any folder above counts.
            above = [folder.rsplit("/", depth)[0] if depth else folder for depth in range(folder.count("/") + 1)] if folder else []
            places = [*above, ""]
            if name == "Package.swift":
                locked = any(tracked.rpartition("/")[2] in locks for tracked in repo.tracked)
            else:
                locked = any((f"{place}/{lock}" if place else lock) in repo.tracked for place in places for lock in locks)
            if not locked:
                findings.append(Finding("git-lock-file-committed", path, 1, f"third-party dependencies, and no {' or '.join(locks)} in git"))
    return findings



def check_design(repo: Repo) -> list[Finding]:
    """The design doc's shape and the tables the rules ask of it."""
    if not repo.has_code() or repo.is_the_spec():
        return []
    text = repo.text("DESIGN.md")
    if text is None:
        return [Finding("doc-explainer-and-arc42", "DESIGN.md", 0, "the repo holds code and has no DESIGN.md at its root")]
    findings = []
    titles = [title for _, level, title in headings(text) if level == 2]
    missing = [f"{number} {name}" for number, name, words in ARC42 if not any(all(word in title for word in words) for title in titles)]
    if missing:
        findings.append(Finding("doc-explainer-and-arc42", "DESIGN.md", 1, f"arc42 sections missing: {'; '.join(missing)}"))
    every = tables(text)
    if not any(column(header, "part") is not None and column(header, "pattern") is not None for _, header, _ in every):
        findings.append(Finding("design-pattern-table", "DESIGN.md", 1, "no table of parts with a pattern column"))
    if not any(header and "port" in header[0] for _, header, _ in every):
        findings.append(Finding("design-ports-table", "DESIGN.md", 1, "no table of ports"))
    findings += check_quality(text)
    findings += check_risks(text)
    findings += check_threat_model(text)
    return findings


def lists_something(body: str) -> bool:
    """Whether a section holds a table or a list: a section that only says it is not yet written holds neither."""
    return bool(tables(body)) or bool(re.search(r"^\s*(?:[-*]|\d+\.) ", body, re.MULTILINE))


def check_quality(text: str) -> list[Finding]:
    found = section(text, ("quality",))
    if found is None:
        return []
    line, body = found
    with_check = [(header, rows) for _, header, rows in tables(body, line + 1) if column(header, "check") is not None]
    if not with_check:
        if not lists_something(body):
            return []
        return [Finding("design-quality-goal-iso-25010-checked", "DESIGN.md", line, "the quality section has no table with a check column")]
    findings = []
    for header, rows in with_check:
        check, standard = column(header, "check"), column(header, "25010")
        if standard is None:
            findings.append(Finding("design-quality-goal-iso-25010-checked", "DESIGN.md", line, "the quality table has no ISO/IEC 25010 column"))
        for row_line, row in rows:
            name = row[0] if row else ""
            if check is not None and (len(row) <= check or not row[check]):
                findings.append(Finding("design-quality-goal-iso-25010-checked", "DESIGN.md", row_line, f"{name}: no check named"))
            if standard is not None and (len(row) <= standard or not row[standard]):
                findings.append(Finding("design-quality-goal-iso-25010-checked", "DESIGN.md", row_line, f"{name}: no ISO/IEC 25010 characteristic named"))
    return findings


def check_risks(text: str) -> list[Finding]:
    found = section(text, ("risks",))
    if found is None:
        return []
    line, body = found
    with_weight = [(header, rows) for _, header, rows in tables(body, line + 1) if column(header, "likelihood") is not None]
    if not with_weight:
        if not lists_something(body):
            return []
        return [Finding("decided-risk-register", "DESIGN.md", line, "the risks section has no table with a likelihood column")]
    findings = []
    for header, rows in with_weight:
        likelihood, harm = column(header, "likelihood"), column(header, "harm")
        if harm is None:
            findings.append(Finding("decided-risk-register", "DESIGN.md", line, "the risks table has no harm column"))
        for row_line, row in rows:
            name = row[0] if row else ""
            if likelihood is not None and (len(row) <= likelihood or row[likelihood].lower() not in LIKELIHOODS):
                findings.append(Finding("decided-risk-register", "DESIGN.md", row_line, f"{name}: the likelihood is not one of {', '.join(LIKELIHOODS)}"))
            if harm is not None and (len(row) <= harm or not row[harm]):
                findings.append(Finding("decided-risk-register", "DESIGN.md", row_line, f"{name}: no harm stated"))
    return findings


def check_threat_model(text: str) -> list[Finding]:
    if any("threat model" in title for _, _, title in headings(text)):
        return []
    for number, line in enumerate(text.split("\n"), 1):
        claim = CLAIM.search(line)
        if claim:
            return [Finding("design-stride-threat-model", "DESIGN.md", number, f"a security or privacy claim ({claim.group(0)!r}), and no threat model section")]
    return []


def check_dated_docs(repo: Repo) -> list[Finding]:
    """No dated doc opens with the retired answer-first heading or label."""
    findings = []
    for path in repo.tracked:
        text = repo.text(path) if DATED_DOC.match(path) else None
        for number, line in enumerate((text or "").split("\n"), 1):
            if RETIRED_OPENING.match(line):
                findings.append(Finding("doc-dated-record-per-study", path, number, "the answer-first opening was deleted on Nov 14 (CHANGES.md); a dated doc opens with what the owner asked"))
    return findings


CHECKS: tuple[Callable[[Repo], list[Finding]], ...] = (
    check_lanes,
    check_license_files,
    check_disclosure,
    check_spdx,
    check_hooks_on,
    check_lock_file,
    check_design,
    check_dated_docs,
)
# Every rule a check here can find a fault against.
RULES = (
    "work-item-file-in-repo",
    "work-item-file-checked-against-git",
    "git-license-and-conduct-files",
    "git-security-policy-file",
    "git-spdx-license-identifier",
    "git-hooks-path-set",
    "git-lock-file-committed",
    "doc-explainer-and-arc42",
    "design-pattern-table",
    "design-ports-table",
    "design-quality-goal-iso-25010-checked",
    "decided-risk-register",
    "design-stride-threat-model",
    "doc-dated-record-per-study",
)


# A fault of the clone, not of what git holds; one clone's list cannot speak for another's.
CLONE_RULES = ("git-hooks-path-set",)


def key(finding: Finding) -> str:
    """A finding as a known-faults file holds it: no line number, so an edit above it changes nothing."""
    return f"{finding.rule} {finding.file}: {finding.message}"


def read_known(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.strip() and not line.startswith("#")]


def against_known(found: list[Finding], known: list[str]) -> tuple[list[Finding], list[str]]:
    """The findings not on the list, and the list's lines whose fault is gone."""
    keys = {key(finding) for finding in found}
    new = [finding for finding in found if key(finding) not in known]
    gone = [line for line in known if line not in keys and line.split(" ", 1)[0] not in CLONE_RULES]
    return new, gone


def known_file(found: list[Finding]) -> str:
    head = (
        "# The faults tools/standards.py (the spec) found here on the day this repo's check first ran it.\n"
        "# A fault listed here passes. Fix one and delete its line; never add a line.\n"
    )
    return head + "".join(f"{key(finding)}\n" for finding in found)


def findings_of(repo: Repo) -> list[Finding]:
    return [finding for check in CHECKS for finding in check(repo)]


def git(folder: str, *args: str) -> str:
    done = subprocess.run(["git", "-C", folder, *args], capture_output=True, text=True, check=False)
    return done.stdout


def load(folder: str) -> Repo:
    """A real repo: what git tracks, and the working tree's text of what a check reads."""
    if not os.path.exists(os.path.join(folder, ".git")):
        raise SystemExit(f"{folder}: not a git repo's top folder")
    tracked = tuple(path for path in git(folder, "ls-files", "-z").split("\0") if path)
    wanted = {"LANES.md", "DESIGN.md", *READ_FIRST}
    manifests = {name for name, _, _ in MANIFESTS}
    texts = {}
    for path in tracked:
        base = path.rpartition("/")[2]
        code = CODE.search(path) and not GENERATED.search(path)
        if path in wanted or base in manifests or code or DATED_DOC.match(path):
            try:
                with open(os.path.join(folder, path), encoding="utf-8", errors="replace") as file:
                    texts[path] = file.read(SPDX_WITHIN) if code else file.read()
            except OSError:
                continue
    return Repo(tracked, texts, git(folder, "config", "core.hooksPath").strip())


def option(argv: list[str], name: str) -> tuple[str | None, list[str]]:
    """The value after a named option, and the arguments without the two."""
    if name not in argv:
        return None, argv
    at = argv.index(name)
    if at + 1 >= len(argv):
        raise SystemExit(f"{name} needs a file")
    return argv[at + 1], argv[:at] + argv[at + 2 :]


def main(argv: list[str]) -> int:
    known_path, argv = option(argv, "--known")
    write_path, argv = option(argv, "--write-known")
    summary = "--summary" in argv
    folders = [arg for arg in argv if not arg.startswith("--")] or ["."]
    if (known_path or write_path) and len(folders) != 1:
        raise SystemExit("a known-faults file is one repo's: name one repo")
    total = 0
    for folder in folders:
        name = os.path.basename(os.path.abspath(folder))
        found = findings_of(load(folder))
        if write_path:
            with open(write_path, "w", encoding="utf-8", newline="\n") as file:
                file.write(known_file(found))
            print(f"{name}: {len(found)} known faults written to {write_path}")
            continue
        gone: list[str] = []
        if known_path:
            with open(known_path, encoding="utf-8") as file:
                found, gone = against_known(found, read_known(file.read()))
        total += len(found) + len(gone)
        if summary:
            counts: dict[str, int] = {}
            for finding in found:
                counts[finding.rule] = counts.get(finding.rule, 0) + 1
            print(f"{name}: {len(found)}", *(f"{rule} {count}" for rule, count in sorted(counts.items())))
        else:
            for finding in found:
                print(f"{name}/{finding.file}:{finding.line}: {finding.rule}: {finding.message}")
        for line in gone:
            print(f"{name}/{known_path}: this known fault is gone, so delete its line: {line}")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
