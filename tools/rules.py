# SPDX-License-Identifier: LicenseRef-Proprietary
"""The rules, read from the spec's files, and the two files generated from them.

README.md, "Every rule, in one line", and SESSION.md are written by this
script, never by hand: `python -I tools/rules.py` rewrites both, and
`tests/test_spec.py` fails when either is older than the rules.

A rule is stated as "**runtime-exponential-backoff.** text" in one of the five files, or as a
table row whose first cell is an id in backticks (the `py-` and `rs-` tables).
The one-line form is the rule's first sentence.
"""

from __future__ import annotations

import datetime
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = (
    "WORKING.md",
    "DESIGN.md",
    "CODE-STANDARDS.md",
    "PROTOCOLS.md",
    "INTERFACE.md",
)
# Families in the order the one-line list shows them, with a heading each.
FAMILIES = (
    ("owner", "What reaches the owner, and what a session decides alone", "WORKING.md, section 1"),
    ("doc", "Words and docs", "WORKING.md, sections 2 and 3"),
    ("maintain", "The loops and what the work stands on", "WORKING.md, sections 4 and 5"),
    ("work-item", "Lanes", "WORKING.md, section 4"),
    ("test", "Tests and their records", "WORKING.md, section 6"),
    ("git", "Commits and the git server", "WORKING.md, section 7"),
    ("account", "Actions with an account", "WORKING.md, section 9"),
    ("design", "Patterns, dependencies, and what a design doc holds", "DESIGN.md, sections 2, 3, 5 and 7"),
    ("user", "Anyone a program serves", "DESIGN.md, section 4"),
    ("screen", "How a screen looks", "DESIGN.md, section 4"),
    ("style", "The style guides and what holds them", "CODE-STANDARDS.md, section 1"),
    ("py", "Python, by the Google guide's section", "CODE-STANDARDS.md, section 2"),
    ("rs", "Rust", "CODE-STANDARDS.md, section 4"),
    ("runtime", "Runtime, every loop on every machine", "CODE-STANDARDS.md, section 5"),
    ("decided", "Standing decisions", "CODE-STANDARDS.md, section 6"),
    ("protocol", "Protocol design", "PROTOCOLS.md, section 2"),
    ("compatibility", "Changing a protocol", "PROTOCOLS.md, section 3"),
    ("http", "HTTP", "PROTOCOLS.md, section 4"),
    ("secret", "Secrets", "PROTOCOLS.md, section 6"),
    ("command-line", "A command line", "PROTOCOLS.md, section 7"),
    ("accessibility", "How the owner uses a program", "INTERFACE.md, sections 3 and 5"),
)

STATED = re.compile(r"^\*\*([a-z]+(?:-[a-z]+)*-[a-z0-9-]+)\.\*\* (.*?)(?=\n\n|\Z)", re.MULTILINE | re.DOTALL)
TABLE_ROW = re.compile(r"^\| `((?:py|rs)-[a-z0-9.,` -]*?)` \| ([^|]*) \|", re.MULTILINE)
ID = re.compile(r"`([A-Za-z]+-[a-z0-9.-]+)`")
FIELD = re.compile(r" \*(Why|Source|Checked by|Bad|Good):\*")
START = "## Every rule, in one line"
END = "## How a rule is written"
VERSION = re.compile(r"\*\*Version (\d{4}-\d{2}-\d{2})\.\*\*")


def read(name: str) -> str:
    with open(os.path.join(HERE, name), encoding="utf-8") as file:
        return file.read()


def write(name: str, text: str) -> None:
    with open(os.path.join(HERE, name), "w", encoding="utf-8", newline="\n") as file:
        file.write(text)


def first_sentence(text: str) -> str:
    """The rule's first sentence, on one line, without its fields."""
    text = FIELD.split(text)[0]
    text = " ".join(text.split())
    match = re.match(r"(.+?[.!?])(?:\s|$)(?![a-z])", text)
    sentence = match.group(1) if match else text
    return sentence.rstrip(".")


def rules(files: dict[str, str]) -> list[tuple[str, str, str]]:
    """Every rule as (id, one line, file), in file order."""
    found: list[tuple[str, str, str]] = []
    for name, text in files.items():
        for rule_id, body in STATED.findall(text):
            found.append((rule_id, first_sentence(body), name))
        for cell, rule in TABLE_ROW.findall(text):
            for rule_id in ID.findall(f"`{cell}`"):
                found.append((rule_id, " ".join(rule.split()), name))
    return found


def family_of(rule_id: str) -> str:
    """The longest family word the id starts with, so `work-item-` is one family."""
    for prefix, _, _ in sorted(FAMILIES, key=lambda family: -len(family[0])):
        if rule_id.startswith(prefix + "-"):
            return prefix
    return rule_id.split("-", 1)[0]


def one_line_list(found: list[tuple[str, str, str]]) -> str:
    """The README section, from its heading to just before the next one."""
    lines = [
        START,
        "",
        "Each id is stable, so a check or a review can name it. `tools/rules.py` writes this",
        "list from the rules in the files; `tests/test_spec.py` fails when the list is older",
        "than the rules. Each line is a rule's first sentence; the file named holds the rule,",
        "its reason, its source, and its check.",
        "",
    ]
    by_family: dict[str, list[tuple[str, str]]] = {}
    for rule_id, line, _ in found:
        by_family.setdefault(family_of(rule_id), []).append((rule_id, line))
    for prefix, title, where in FAMILIES:
        rows = by_family.pop(prefix, [])
        if not rows:
            continue
        lines += [f"**{title}** ({where}).", "", "| id | rule |", "|---|---|"]
        lines += [f"| `{rule_id}` | {line} |" for rule_id, line in rows]
        lines.append("")
    if by_family:
        raise SystemExit(f"families with no heading in FAMILIES: {sorted(by_family)}")
    return "\n".join(lines) + "\n"


def version(readme: str) -> str:
    match = VERSION.search(readme)
    if not match:
        raise SystemExit("README.md names no version")
    return match.group(1)


def session_file(found: list[tuple[str, str, str]], spec_version: str) -> str:
    """SESSION.md: what every session reads first, on a desk or in the cloud."""
    def named(*prefixes: str) -> str:
        """The ids of these families, in file order, each in backticks."""
        return ", ".join(f"`{rule_id}`" for rule_id, _, _ in found if family_of(rule_id) in prefixes)

    a_ids, v_ids, k_ids = named("account"), named("screen"), named("decided")
    d_ids, u_ids, i_ids = named("design"), named("user"), named("accessibility")
    protocol_ids, t_ids, r_ids = named("protocol", "compatibility", "http", "secret", "command-line"), named("test"), named("runtime")
    o_ids, m_ids, l_ids, w_ids = named("owner"), named("maintain"), named("work-item"), named("doc")
    g_ids, c_ids, py_ids, rs_ids = named("git"), named("style"), named("py"), named("rs")
    text = f"""# Every session in the org reads this first

Written by `tools/rules.py` from the spec, version {spec_version}; do not edit it by hand. On the
owner's desk the folder's read-first file is a copy of it, and in the cloud the session start
prints it. It stays short on purpose: the rules are in the spec, and this file says where and what every session owes before its first edit.

## Where the rules are

Every repo in the org follows the spec, the `spec` repo on the org's git worker, beside the other
repos on the owner's desk. `spec/README.md` is the whole spec in short, with every rule in one
line and its id; the rules in full are in `WORKING.md`, `DESIGN.md`, `CODE-STANDARDS.md`,
`PROTOCOLS.md` and `INTERFACE.md`, and the org's words are in `GLOSSARY.md`. Where a repo's own
docs say nothing, the spec decides; where a repo departs, that repo writes the departure beside
the rule. A repo's read-first file holds only what is that repo's own.

Read, in order: this file; the repo's read-first file and its `LANES.md`; then, for the lane
taken, its doc and, in the repo's design doc, the rules of its topic, and the rows of the parts
it changes; in the spec, the file for the lane's topic: `DESIGN.md` for a part or a
screen, `INTERFACE.md` for anything the owner uses, `PROTOCOLS.md` for a message, an HTTP
answer or a command line, `CODE-STANDARDS.md` for code; the spec's `README.md` before changing a rule or when a
rule is in doubt. On a desk, run the org's scheduled-jobs check first and tell the owner whatever it prints
(`maintain-check-runs-first`). A lane's record goes in a dated section of its own doc, never in a log
every lane writes to.

## Before the first edit

- Inside the task the owner approved, go on to the next step without asking; stop only at the end of
  the task, at a blocker or a large question, or at an always-ask item (`owner-not-asked-inside-approved-task`).
- In a lane the repo's read-first file marks as a long run, a commit is a checkpoint and a large
  question queues: write it in the lane doc with numbered choices, take the choice a later commit
  can undo or park the step, and go on until the goal holds or every step left waits on the owner
  (`owner-long-run-queues-questions`).
- Never ask what the standing decisions settle: a type, a default, a name, a file's place, an
  error's shape, a test's or a record's place, the license, line endings
  ({k_ids}). Decide, do, and say so in one line.
- Always ask before changing what to build or its scope; before anything the owner sees, hears,
  or touches; before anything that touches an account or spends money; before merging
  or deleting; before changing a rule; and before acting on a reading of the owner's
  words that could go two ways. Where the owner already said to do it, plainly,
  that is the yes: do it, and ask only about what you add.
- Write or change the lane's row in `LANES.md` before the work, `in progress` with its branch
  ({l_ids}). A lane's branch carries its code, tests, and doc together.
- Every rule on what reaches the owner and what a session decides alone applies from the first
  word: {o_ids}.
- Before taking work up, running in the background, or changing a core part, the rules of the
  loops apply: {m_ids}.

## While working

- A fix carries the test that failed before it (`decided-fix-carries-failing-test`).
- Before any action that touches an account (a browser, a cloud vendor's tool, `git push`,
  `npm publish`, a `curl` that writes), the account rules apply: {a_ids}. Only the owner's own
  words start one; say first what changes; never type or show a secret; write it down.
- Before drawing or changing anything the owner looks at, the screen rules apply: {v_ids}. Look
  at the screen at its real size before the owner does.
- Before changing anything a person uses, the rules for people apply: {u_ids}. For anything the
  owner uses, the voice-first rules apply too: {i_ids}. Answer the questions in
  `INTERFACE.md`, section 7, before the change reaches the owner.
- Before adding or changing a part, the design rules apply: {d_ids}. Write the part's row in the
  design doc's parts table, and each port's row, before the code.
- Before changing a system's design, answer arc42's questions for the change in the repo's
  `DESIGN.md` (`doc-arc42-questions-before-design-change`, `doc-explainer-and-arc42`): the constraint that applies; what crosses
  the system's edge; the part and its responsibility; how the parts run together; where it runs;
  the decision and the options rejected; the quality goal and the scenario that tests it; the
  risk it adds. A section the design doc lacks is added by the change that needs it.
- Before adding or changing a message, a protocol, an HTTP answer or a command line, the protocol rules apply:
  {protocol_ids}.
- Before writing a test, the test rules apply: {t_ids}. Before writing a loop, a retry, a queue
  or anything that waits, the runtime rules apply: {r_ids}.
- When someone says something broke, try it as a person does before asking
  (`owner-reproduce-before-asking`). Before saying something worked or broke, look it up in the test
  records. Nothing that worked stops working (`owner-no-regression`).
- Before writing code, the style rules apply: {c_ids}. For Python: {py_ids}. For Rust:
  {rs_ids}. The repo's `lint.sh` runs them all.
- Before a commit or a push, the git rules apply: {g_ids}.
- A commit subject is `type(scope): description`, lowercase, 10 to 1024 characters (`git-conventional-commit-subject`);
  every code file carries `SPDX-License-Identifier:` (`git-spdx-license-identifier`). The author on the desk is the owner's git identity.
- To push from a desk, run the push and ask for the key's touch as one broad action; relay the
  worker's approval code word for word if the key does not answer. In the cloud, push the lane's
  branch before the session ends; `main` only when the owner said to merge (`git-push-only-own-branch`).
- A fresh session that ran the program and the checks declares "Done", with the command and
  its output (`test-independent-session-declares-done`); a change the owner touches stays "ready to try" until it ran on
  the real device (`decided-done-means-ran-on-device`).

## Every report to the owner

Ask every question in the text with its own numbered choices, blockers first; the session may
use the program's own question card, not one it draws itself
(`owner-answers-by-number-or-button`). Never ask the owner to run a command, open a terminal, edit a settings file or run a script (`accessibility-no-commands-or-files-for-owner`);
ask for one plain observation or one broad action at most (`owner-never-troubleshoots`). What does not
fit goes in a dated doc in the repo's `docs/`, linked.

## Words

Use words with one meaning where they stand, and never a project's word in another sense
(`doc-normalized-term-list`, `GLOSSARY.md`). Restate the owner's words in standard
terms, not as quotations (`doc-restates-owner-in-standard-terms`); never adopt them as a name (`decided-standard-term-names`).
Write whole sentences. Call the owner "the owner", never by name. Before writing or changing a
doc, the doc rules apply: {w_ids}.
"""
    unnamed = [rule_id for rule_id, _, _ in found if f"`{rule_id}`" not in text]
    if unnamed:
        raise SystemExit(f"rules SESSION.md does not name: {unnamed}")
    return text


def main(argv: list[str]) -> int:
    files = {name: read(name) for name in FILES}
    found = rules(files)
    readme = read("README.md")
    start = readme.index(START)
    end = readme.index(END)
    new_readme = readme[:start] + one_line_list(found) + "\n" + readme[end:]
    new_session = session_file(found, version(readme))
    if "--check" in argv:
        stale = []
        if new_readme != readme:
            stale.append("README.md")
        if new_session != read("SESSION.md"):
            stale.append("SESSION.md")
        print("up to date" if not stale else f"stale: {', '.join(stale)}")
        return 1 if stale else 0
    write("README.md", new_readme)
    write("SESSION.md", new_session)
    print(f"{len(found)} rules; README.md and SESSION.md written")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
