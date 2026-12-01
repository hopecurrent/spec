# SPDX-License-Identifier: LicenseRef-Proprietary
"""The spec's one property check: a repo's lanes file agrees with its git.

`python -I tools/standards.py REPO...` prints one line per finding,
`repo/file:line: RULE-ID: what is wrong` (`style-finding-names-rule-id`), and exits 1
when there is one. `--summary` prints a count per repo and rule instead.

`--known FILE` names a repo's list of the faults it had on the day its check
first ran the tool, one per line as the tool prints them without the line
number. A fault on the list passes; a fault not on it fails, and so does a
line whose fault is gone, so the list only gets shorter. `--write-known FILE`
writes the list from what the tool finds now.

The check is a function of a `Repo`: its tracked files and the text of the ones
it reads. `load` reads a real repo; a test hands the check a made-up one
(`tests/test_standards.py`).

A layout belongs to the template, not to a check here: `docs/14-checkers-are-generic.md`
says which delegate holds each rule this tool no longer checks.
"""

from __future__ import annotations

import dataclasses
import os
import re
import subprocess
import sys
from collections.abc import Callable

STATES = ("open", "waiting", "in progress", "done")
LANE_COLUMNS = ["id", "what it is", "whose", "state", "waits on", "branch", "doc"]


@dataclasses.dataclass(frozen=True)
class Finding:
    rule: str
    file: str
    line: int
    message: str


@dataclasses.dataclass(frozen=True)
class Repo:
    """What the check reads of a repo: its tracked paths and the text of the files it reads."""

    tracked: tuple[str, ...]
    texts: dict[str, str]

    def text(self, path: str) -> str | None:
        return self.texts.get(path)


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


CHECKS: tuple[Callable[[Repo], list[Finding]], ...] = (check_lanes,)
# Every rule a check here can find a fault against.
RULES = (
    "work-item-file-in-repo",
    "work-item-file-checked-against-git",
)


def key(finding: Finding) -> str:
    """A finding as a known-faults file holds it: no line number, so an edit above it changes nothing."""
    return f"{finding.rule} {finding.file}: {finding.message}"


def read_known(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.strip() and not line.startswith("#")]


def against_known(found: list[Finding], known: list[str]) -> tuple[list[Finding], list[str]]:
    """The findings not on the list, and the list's lines whose fault is gone."""
    keys = {key(finding) for finding in found}
    new = [finding for finding in found if key(finding) not in known]
    gone = [line for line in known if line not in keys]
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
    """A real repo: what git tracks, and the working tree's text of the files the check reads."""
    if not os.path.exists(os.path.join(folder, ".git")):
        raise SystemExit(f"{folder}: not a git repo's top folder")
    tracked = tuple(path for path in git(folder, "ls-files", "-z").split("\0") if path)
    texts = {}
    if "LANES.md" in tracked:
        try:
            with open(os.path.join(folder, "LANES.md"), encoding="utf-8", errors="replace") as file:
                texts["LANES.md"] = file.read()
        except OSError:
            pass
    return Repo(tracked, texts)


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
