# SPDX-License-Identifier: LicenseRef-Proprietary
"""The spec, checked where a check can check it.

README.md, "Every rule, in one line", and SESSION.md are generated from the
rules in the files (tools/rules.py) and must be current. Every rule has its
why, its source and its check. Every link in the spec resolves. Every platform
guideline in INTERFACE.md was checked within 90 days, and one never checked
fails. No retired phrase from GLOSSARY.md is used in the spec's own files. Each check also runs on a made-up bad
example, so it is known to catch what it is for.
"""

from __future__ import annotations

import datetime
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HERE, "tools"))

import rules  # noqa: E402 - the generator is the one reader of the rules

FILES = rules.FILES
ALL_TEXT_FILES = (*FILES, "README.md", "CHANGES.md", "GLOSSARY.md", "SESSION.md", "LANES.md")
CHECK_AGAIN_AFTER = datetime.timedelta(days=90)

RULE = re.compile(r"^\*\*([a-z]+(?:-[a-z]+)*-[a-z0-9-]+)\.\*\* (.*?)(?=\n\n|\Z)", re.MULTILINE | re.DOTALL)
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
REQUIRED_FIELDS = ("*Why:*", "*Source:*", "*Checked by:*")


def read(name: str) -> str:
    with open(os.path.join(HERE, name), encoding="utf-8") as file:
        return file.read()


def rules_missing_fields(text: str) -> list[str]:
    """Each bold rule that lacks a why, a source or a checked-by, with what it lacks."""
    return [
        f"{rule_id}: no {field}"
        for rule_id, body in RULE.findall(text)
        for field in REQUIRED_FIELDS
        if field not in " ".join(body.split())
    ]


def broken_links(texts: dict[str, str], exists) -> list[str]:
    """Relative links in the files that point at nothing."""
    return [
        f"{name}: {target}"
        for name, text in texts.items()
        for target in LINK.findall(text)
        if "://" not in target and not exists(name, target)
    ]


def checked_dates(text: str) -> dict[str, datetime.date | None]:
    """INTERFACE.md, section 5: each source and the day it was last checked."""
    start = text.index("## 5. ")
    end = text.find("\n## ", start + 1)
    rows = [
        [cell.strip() for cell in line.strip().strip("|").split("|")]
        for line in text[start : end if end > 0 else None].splitlines()
        if line.startswith("|")
    ]
    column = rows[0].index("checked")
    return {
        row[0]: (
            datetime.date.fromisoformat(row[column]) if row[column] else None
        )
        for row in rows[2:]
    }


def stale(
    checked: dict[str, datetime.date | None], today: datetime.date
) -> list[str]:
    """Sources checked too long ago, and sources never checked (accessibility-guidelines-checked-within-90-days)."""
    return [
        source
        for source, day in checked.items()
        if day is None or today - day > CHECK_AGAIN_AFTER
    ]


def retired_phrases(glossary: str) -> list[str]:
    """The third column of GLOSSARY.md's table, split on ';'."""
    phrases: list[str] = []
    for line in glossary.splitlines():
        if not line.startswith("| ") or line.startswith("| word ") or line.startswith("|---"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and cells[2]:
            phrases += [p.strip() for p in cells[2].split(";") if p.strip()]
    return phrases


def retired_uses(texts: dict[str, str], phrases: list[str]) -> list[str]:
    return [
        f"{name}: {phrase!r}"
        for name, text in texts.items()
        for phrase in phrases
        if phrase in text
    ]


class GeneratedFilesTest(unittest.TestCase):
    def test_the_one_line_list_and_the_session_file_are_current(self):
        files = {name: read(name) for name in FILES}
        found = rules.rules(files)
        self.assertGreater(len(found), 150)
        readme = read("README.md")
        start = readme.index(rules.START)
        end = readme.index(rules.END)
        self.assertEqual(
            readme[start:end],
            rules.one_line_list(found) + "\n",
            "run python -I tools/rules.py: README.md's one-line list is stale",
        )
        self.assertEqual(
            read("SESSION.md"),
            rules.session_file(found, rules.version(readme)),
            "run python -I tools/rules.py: SESSION.md is stale",
        )

    def test_the_check_catches_a_rule_left_out(self):
        files = {"a.md": "**runtime-exponential-backoff.** Wait longer. *Why:* x. *Source:* y. *Checked by:* z.\n"}
        found = rules.rules(files)
        self.assertEqual([r[0] for r in found], ["runtime-exponential-backoff"])
        self.assertIn("| `runtime-exponential-backoff` | Wait longer |", rules.one_line_list(found))
        self.assertNotIn("R-made-up", rules.one_line_list(found))

    def test_ids_are_unique_across_the_files(self):
        found = rules.rules({name: read(name) for name in FILES})
        ids = [r[0] for r in found]
        self.assertEqual(sorted(set(ids)), sorted(ids), "an id is stated twice")


class FieldsTest(unittest.TestCase):
    def test_every_rule_has_a_why_a_source_and_a_check(self):
        missing = [
            f"{name} {gap}"
            for name in FILES
            for gap in rules_missing_fields(read(name))
        ]
        self.assertEqual(missing, [])

    def test_the_check_catches_a_rule_with_no_why(self):
        text = "**runtime-a.** Do x. *Source:* s. *Checked by:* c.\n\n**runtime-b.** Do y. *Why:* w. *Source:* s. *Checked by:* c.\n"
        self.assertEqual(rules_missing_fields(text), ["runtime-a: no *Why:*"])


class LinksTest(unittest.TestCase):
    def test_every_link_in_the_spec_resolves(self):
        names = list(ALL_TEXT_FILES) + [
            os.path.join("docs", f) for f in sorted(os.listdir(os.path.join(HERE, "docs")))
        ]
        texts = {name: read(name) for name in names}

        def exists(name, target):
            base = os.path.dirname(os.path.join(HERE, name))
            return os.path.exists(os.path.normpath(os.path.join(base, target)))

        self.assertEqual(broken_links(texts, exists), [])

    def test_the_check_catches_a_link_to_nothing(self):
        texts = {"a.md": "[b](B.md) [c](GONE.md#x) [w](https://example.com)"}
        self.assertEqual(
            broken_links(texts, lambda n, t: t == "B.md"), ["a.md: GONE.md"]
        )


class GuidelinesCurrentTest(unittest.TestCase):
    def test_every_platform_guideline_was_checked_within_90_days(self):
        checked = checked_dates(read("INTERFACE.md"))
        self.assertGreater(len(checked), 3)
        self.assertEqual(
            stale(checked, datetime.date.today()),
            [],
            "check these sources again and update their rows (INTERFACE.md, accessibility-guidelines-checked-within-90-days)",
        )

    def test_the_check_catches_a_guideline_not_checked_or_checked_too_long_ago(self):
        text = (
            "## 5. Sources\n\n| source | checked |\n|---|---|\n"
            "| new | 2026-10-31 |\n| old | 2026-07-01 |\n| never | |\n"
        )
        self.assertEqual(
            stale(checked_dates(text), datetime.date(2026, 10, 31)), ["old", "never"]
        )


class GlossaryTest(unittest.TestCase):
    def test_no_retired_phrase_is_used_in_the_spec(self):
        phrases = retired_phrases(read("GLOSSARY.md"))
        self.assertGreater(len(phrases), 5)
        texts = {name: read(name) for name in (*FILES, "README.md", "SESSION.md")}
        self.assertEqual(retired_uses(texts, phrases), [])

    def test_the_check_catches_a_retired_phrase(self):
        glossary = "| word | meaning | retired phrases |\n|---|---|---|\n| a | b | held by a test; not yet held |\n"
        phrases = retired_phrases(glossary)
        self.assertEqual(phrases, ["held by a test", "not yet held"])
        self.assertEqual(
            retired_uses({"x.md": "it is held by a test"}, phrases), ["x.md: 'held by a test'"]
        )


if __name__ == "__main__":
    unittest.main()
