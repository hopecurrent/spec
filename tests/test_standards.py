# SPDX-License-Identifier: LicenseRef-Proprietary
"""tools/standards.py, each check run on a made-up repo that breaks its rule and one that keeps it.

A check that passes a bad example checks nothing (`style-linter-self-test`), so every rule the tool
names has a bad example here, and the good repo below has no finding at all.
"""

from __future__ import annotations

import os
import sys
import unittest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HERE, "tools"))

import standards  # noqa: E402 - the tool under test lives beside the generator

SPDX = "# SPDX-License-Identifier: LicenseRef-Proprietary\n"
LANES = """# Lanes

| id | what it is | whose | state | waits on | branch | doc |
|---|---|---|---|---|---|---|
| `a` | the first | session | in progress | | `a` | |
| `b` | the second | owner | waiting | `a` | | |
"""
SECTIONS = "\n\n".join(
    f"## {number}. {name.capitalize()}\n\nText." for number, name, _ in standards.ARC42 if number not in ("5", "10", "11")
)
DESIGN = f"""# The design

{SECTIONS}

## 5. Building block view

| part | pattern | source | departs |
|---|---|---|---|
| `main.py` | Composition Root | Seemann | |

| port | who depends on it | adapters |
|---|---|---|
| Clock | `main.py` | the system clock, a fake |

## 10. Quality requirements

| id | constraint | ISO/IEC 25010 | check |
|---|---|---|---|
| `C-offline` | works with no network | reliability | the walk with every fake refusing |

## 11. Risks and technical debt

| risk | likelihood | harm | what is done |
|---|---|---|---|
| the vendor closes | low | no sync | a second adapter |
"""


def repo(**changes) -> standards.Repo:
    """A repo that keeps every rule, with the changes a test names; a text of None removes a file."""
    texts = {
        "LANES.md": LANES,
        "DESIGN.md": DESIGN,
        "CLAUDE.md": "Read the spec first.\n",
        "LICENSE": "",
        "CODE_OF_CONDUCT.md": "",
        "SECURITY.md": "",
        ".githooks/commit-msg": "",
        "main.py": SPDX + "print(1)\n",
        "package.json": '{"dependencies": {"left-pad": "1.0.0"}}',
        "package-lock.json": "{}",
    }
    hooks_path = changes.pop("hooks_path", ".githooks")
    for path, text in changes.items():
        if text is None:
            del texts[path]
        else:
            texts[path] = text
    return standards.Repo(tuple(texts), texts, hooks_path)


def rules_found(a_repo: standards.Repo) -> set[str]:
    return {finding.rule for finding in standards.findings_of(a_repo)}


class GoodRepoTest(unittest.TestCase):
    def test_a_repo_that_keeps_every_rule_has_no_finding(self):
        self.assertEqual(standards.findings_of(repo()), [])

    def test_a_repo_with_no_code_needs_no_design_doc_and_no_security_file(self):
        docs_only = repo(**{"main.py": None, "DESIGN.md": None, "SECURITY.md": None, "package.json": None})
        self.assertEqual(standards.findings_of(docs_only), [])

    def test_the_spec_keeps_its_rule_file_named_design(self):
        the_spec = repo(**{"tools/rules.py": SPDX, "WORKING.md": "", "DESIGN.md": "# How to build a system\n"})
        self.assertEqual(standards.findings_of(the_spec), [])


class BadExamplesTest(unittest.TestCase):
    """Each rule the tool names, broken once."""

    BAD = {
        "work-item-file-in-repo": {"LANES.md": None},
        "work-item-file-checked-against-git": {"LANES.md": LANES.replace("| waiting | `a` |", "| waiting | |")},
        "git-license-and-conduct-files": {"LICENSE": None},
        "git-security-policy-file": {"SECURITY.md": None},
        "git-spdx-license-identifier": {"main.py": "print(1)\n"},
        "git-hooks-path-set": {"hooks_path": ""},
        "git-lock-file-committed": {"package-lock.json": None},
        "doc-explainer-and-arc42": {"DESIGN.md": DESIGN.replace("## 7. Deployment view", "## 7. Where it runs")},
        "design-pattern-table": {"DESIGN.md": DESIGN.replace("| part | pattern |", "| file | idea |")},
        "design-ports-table": {"DESIGN.md": DESIGN.replace("| port | who", "| edge | who")},
        "design-quality-goal-iso-25010-checked": {"DESIGN.md": DESIGN.replace("| the walk with every fake refusing |", "| |")},
        "decided-risk-register": {"DESIGN.md": DESIGN.replace("| low | no sync |", "| some | no sync |")},
        "design-stride-threat-model": {"DESIGN.md": DESIGN.replace("Text.", "Messages are encrypted.", 1)},
        "doc-dated-record-per-study": {"docs/01-a-review.md": "# A review, Nov 21, 2026\n\n## The answer first\n\nIt works.\n"},
    }

    def test_every_rule_the_tool_names_has_a_bad_example(self):
        self.assertEqual(sorted(self.BAD), sorted(standards.RULES))

    def test_each_bad_example_gives_its_rule_and_no_other(self):
        for rule, changes in self.BAD.items():
            with self.subTest(rule=rule):
                self.assertEqual(rules_found(repo(**changes)), {rule})


class LanesTest(unittest.TestCase):
    def test_a_state_outside_the_four_is_found(self):
        found = standards.check_lanes(repo(**{"LANES.md": LANES.replace("in progress", "started")}))
        self.assertEqual([finding.line for finding in found], [5])

    def test_a_lane_in_progress_with_no_branch_is_found(self):
        found = standards.check_lanes(repo(**{"LANES.md": LANES.replace("| `a` | |\n", "| | |\n")}))
        self.assertIn("names no branch", found[0].message)

    def test_a_second_lane_with_one_id_is_found(self):
        found = standards.check_lanes(repo(**{"LANES.md": LANES.replace("| `b` |", "| `a` |")}))
        self.assertIn("a second lane", found[0].message)

    def test_the_second_column_may_be_worded_differently(self):
        self.assertEqual(standards.check_lanes(repo(**{"LANES.md": LANES.replace("what it is", "the lane")})), [])


class LockFileTest(unittest.TestCase):
    def test_a_manifest_with_no_dependencies_needs_no_lock_file(self):
        bare = repo(**{"package.json": '{"name": "x"}', "package-lock.json": None})
        self.assertEqual(standards.check_lock_file(bare), [])

    def test_a_workspace_member_is_covered_by_the_lock_file_above_it(self):
        member = repo(**{"crates/a/Cargo.toml": "[dependencies]\nserde = \"1\"\n", "Cargo.lock": ""})
        self.assertEqual(standards.check_lock_file(member), [])

    def test_a_crate_with_dependencies_and_no_lock_file_is_found(self):
        crate = repo(**{"crates/a/Cargo.toml": "[dependencies]\nserde = \"1\"\n"})
        self.assertEqual([finding.file for finding in standards.check_lock_file(crate)], ["crates/a/Cargo.toml"])


class DatedDocTest(unittest.TestCase):
    def test_the_bold_label_is_found_on_its_line(self):
        doc = "# A study, Nov 21, 2026\n\nThe owner asked.\n\n**Answer first:** it works.\n"
        found = standards.check_dated_docs(repo(**{"docs/02-a-study.md": doc}))
        self.assertEqual([(finding.file, finding.line) for finding in found], [("docs/02-a-study.md", 5)])

    def test_a_mention_in_running_text_is_not_found(self):
        doc = "# A study, Nov 21, 2026\n\nThe spec once put the answer first; it no longer does.\n"
        self.assertEqual(standards.check_dated_docs(repo(**{"docs/02-a-study.md": doc})), [])

    def test_a_doc_outside_docs_is_not_read(self):
        self.assertEqual(standards.check_dated_docs(repo(**{"notes.md": "## The answer first\n"})), [])


class DesignTest(unittest.TestCase):
    def test_a_threat_model_section_answers_a_claim(self):
        text = DESIGN.replace("Text.", "Messages are encrypted.", 1) + "\n### Threat model\n\nThe attackers.\n"
        self.assertEqual(standards.findings_of(repo(**{"DESIGN.md": text})), [])

    def test_a_risks_section_that_lists_risks_with_no_table_is_found(self):
        start = DESIGN.index("| risk |")
        found = standards.check_risks(DESIGN[:start] + "- The vendor may close.\n")
        self.assertEqual([finding.rule for finding in found], ["decided-risk-register"])

    def test_a_section_that_says_only_that_it_is_not_yet_written_has_no_finding(self):
        start = DESIGN.index("| risk |")
        self.assertEqual(standards.check_risks(DESIGN[:start] + "Not yet written: no risk is stated.\n"), [])
        start = DESIGN.index("| id | constraint |")
        end = DESIGN.index("## 11.")
        self.assertEqual(standards.check_quality(DESIGN[:start] + "Not yet written.\n\n" + DESIGN[end:]), [])

    def test_a_quality_goal_with_no_characteristic_is_found(self):
        found = standards.check_quality(DESIGN.replace("| reliability |", "| |"))
        self.assertIn("25010", found[0].message)

    def test_a_finding_names_the_line_of_its_row(self):
        text = DESIGN.replace("| the walk with every fake refusing |", "| |")
        found = standards.check_quality(text)
        self.assertTrue(text.split("\n")[found[0].line - 1].startswith("| `C-offline`"))


class KnownFaultsTest(unittest.TestCase):
    """A repo's list of the faults it already had: it passes those, and it only gets shorter."""

    def setUp(self):
        self.found = standards.findings_of(repo(**{"SECURITY.md": None, "hooks_path": ""}))
        self.known = standards.read_known(standards.known_file(self.found))

    def test_a_fault_on_the_list_passes(self):
        self.assertEqual(standards.against_known(self.found, self.known), ([], []))

    def test_a_fault_not_on_the_list_is_found(self):
        more = standards.findings_of(repo(**{"SECURITY.md": None, "hooks_path": "", "LICENSE": None}))
        new, gone = standards.against_known(more, self.known)
        self.assertEqual(([finding.rule for finding in new], gone), (["git-license-and-conduct-files"], []))

    def test_a_listed_fault_that_is_gone_is_found(self):
        fixed = standards.findings_of(repo(hooks_path=""))
        new, gone = standards.against_known(fixed, self.known)
        self.assertEqual(new, [])
        self.assertEqual([line.split(" ", 1)[0] for line in gone], ["git-security-policy-file"])

    def test_a_clone_with_its_hooks_on_does_not_fail_another_clones_list(self):
        self.assertEqual(standards.against_known(standards.findings_of(repo(**{"SECURITY.md": None})), self.known), ([], []))

    def test_a_line_number_is_not_part_of_what_the_list_holds(self):
        moved = [standards.Finding(f.rule, f.file, f.line + 40, f.message) for f in self.found]
        self.assertEqual(standards.against_known(moved, self.known), ([], []))


if __name__ == "__main__":
    unittest.main()
