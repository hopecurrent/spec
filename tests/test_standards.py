# SPDX-License-Identifier: LicenseRef-Proprietary
"""tools/standards.py, the lane check run on a made-up repo that breaks its rule and one that keeps it.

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

LANES = """# Lanes

| id | what it is | whose | state | waits on | branch | doc |
|---|---|---|---|---|---|---|
| `a` | the first | session | in progress | | `a` | |
| `b` | the second | owner | waiting | `a` | | |
"""


def repo(**changes) -> standards.Repo:
    """A repo that keeps every rule, with the changes a test names; a text of None removes a file."""
    texts = {"LANES.md": LANES}
    for path, text in changes.items():
        if text is None:
            del texts[path]
        else:
            texts[path] = text
    return standards.Repo(tuple(texts), texts)


def rules_found(a_repo: standards.Repo) -> set[str]:
    return {finding.rule for finding in standards.findings_of(a_repo)}


class GoodRepoTest(unittest.TestCase):
    def test_a_repo_that_keeps_every_rule_has_no_finding(self):
        self.assertEqual(standards.findings_of(repo()), [])


class BadExamplesTest(unittest.TestCase):
    """Each rule the tool names, broken once."""

    BAD = {
        "work-item-file-in-repo": {"LANES.md": None},
        "work-item-file-checked-against-git": {"LANES.md": LANES.replace("| waiting | `a` |", "| waiting | |")},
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


class KnownFaultsTest(unittest.TestCase):
    """A repo's list of the faults it already had: it passes those, and it only gets shorter."""

    def setUp(self):
        self.found = standards.findings_of(repo(**{"LANES.md": LANES.replace("| waiting | `a` |", "| waiting | |")}))
        self.known = standards.read_known(standards.known_file(self.found))

    def test_a_fault_on_the_list_passes(self):
        self.assertEqual(standards.against_known(self.found, self.known), ([], []))

    def test_a_fault_not_on_the_list_is_found(self):
        more = standards.findings_of(repo(**{"LANES.md": None}))
        new, gone = standards.against_known(more, self.known)
        self.assertEqual([finding.rule for finding in new], ["work-item-file-in-repo"])
        self.assertEqual([line.split(" ", 1)[0] for line in gone], ["work-item-file-checked-against-git"])

    def test_a_listed_fault_that_is_gone_is_found(self):
        fixed = standards.findings_of(repo())
        new, gone = standards.against_known(fixed, self.known)
        self.assertEqual(new, [])
        self.assertEqual([line.split(" ", 1)[0] for line in gone], ["work-item-file-checked-against-git"])

    def test_a_line_number_is_not_part_of_what_the_list_holds(self):
        moved = [standards.Finding(f.rule, f.file, f.line + 40, f.message) for f in self.found]
        self.assertEqual(standards.against_known(moved, self.known), ([], []))


if __name__ == "__main__":
    unittest.main()
