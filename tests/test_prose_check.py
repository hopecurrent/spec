# SPDX-License-Identifier: LicenseRef-Proprietary
"""vale/prose-check.sh, run over a made-up commit that changes two hunks of one file.

The awk step that reads the changed lines from the diff took its hunk list as a
`-v` value; on this desk's awk a value with a newline in it died with "newline in
string", so a file with more than one changed hunk was skipped whole. The test
builds a two-hunk change and a fake Vale that answers two alerts, then asserts
both alerts reach the output.

The org's word for ending a process that did not stop is forced shutdown
(GLOSSARY.md). The second group runs the real Vale with the spec's vale.ini over
made-up lines: the old words in prose get the org's message and only that one,
and the same names in code formatting pass. It skips where Vale or the
published styles (`vale sync`) are not installed.
"""

from __future__ import annotations

import json
import os
import shutil
import stat
import subprocess
import tempfile
import unittest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(HERE, "vale", "prose-check.sh")
INI = os.path.join(HERE, "vale", "vale.ini")
GOOGLE = os.path.join(HERE, "vale", "styles", "Google")

FAKE_VALE = """#!/bin/sh
# One alert per line, in the shape line.tmpl gives Vale.
printf '1:warning:Test.Rule:the first changed line\\n'
printf '8:error:Test.Rule:the second changed line\\n'
"""

BASE = (
    "line one\nline two\nline three\nline four\nline five\n"
    "line six\nline seven\nline eight\nline nine\n"
)
# Line 1 and line 8 change, so the diff holds two hunks.
CHANGED = (
    "line one changed\nline two\nline three\nline four\nline five\n"
    "line six\nline seven\nline eight changed\nline nine\n"
)


def git(repo: str, *args: str) -> None:
    subprocess.run(("git", *args), cwd=repo, check=True, capture_output=True)


class ProseCheckTest(unittest.TestCase):
    def test_a_file_with_two_changed_hunks_is_checked_whole(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = os.path.join(tmp, "repo")
            os.makedirs(repo)
            git(repo, "init", "-q")
            git(repo, "config", "user.name", "A Tester")
            git(repo, "config", "user.email", "tester@example.com")
            path = os.path.join(repo, "note.md")
            with open(path, "w", encoding="utf-8", newline="\n") as file:
                file.write(BASE)
            git(repo, "add", "note.md")
            git(repo, "commit", "-q", "-m", "base")
            with open(path, "w", encoding="utf-8", newline="\n") as file:
                file.write(CHANGED)
            git(repo, "add", "note.md")
            git(repo, "commit", "-q", "-m", "change")
            fake = os.path.join(tmp, "vale")
            with open(fake, "w", encoding="utf-8", newline="\n") as file:
                file.write(FAKE_VALE)
            os.chmod(fake, os.stat(fake).st_mode | stat.S_IEXEC)
            done = subprocess.run(
                ["sh", SCRIPT, "HEAD~1", "HEAD"],
                cwd=repo,
                capture_output=True,
                text=True,
                env={**os.environ, "VALE": fake},
                check=False,
            )
            self.assertIn("the first changed line", done.stdout)
            self.assertIn("the second changed line", done.stdout)
            self.assertNotIn("newline in string", done.stderr)
            self.assertEqual(done.returncode, 1)


def vale_alerts(text: str) -> list[dict]:
    """The alerts the spec's real Vale config gives on one made-up Markdown file."""
    vale = os.environ.get("VALE") or shutil.which("vale")
    with tempfile.TemporaryDirectory() as tmp:
        with open(os.path.join(tmp, "note.md"), "w", encoding="utf-8", newline="\n") as file:
            file.write(text)
        done = subprocess.run(
            [vale, "--config", INI, "--output=JSON", "note.md"],
            cwd=tmp,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
    if done.returncode >= 2:
        raise AssertionError(f"Vale failed: {done.stderr}")
    return json.loads(done.stdout or "{}").get("note.md", [])


@unittest.skipUnless(
    (os.environ.get("VALE") or shutil.which("vale")) and os.path.isdir(GOOGLE),
    "Vale, or the published styles from `vale sync`, are not installed",
)
class ForcedShutdownTest(unittest.TestCase):
    def test_each_old_word_in_prose_gets_the_orgs_word_and_no_other_message(self):
        for word in (
            "kill", "kills", "killed", "killing", "Kill",
            "terminate", "terminates", "terminated", "terminating", "termination",
            "abort", "aborts", "aborted", "aborting",
        ):
            with self.subTest(word=word):
                alerts = vale_alerts(f"The supervisor will {word} it.\n")
                about = [a for a in alerts if a["Match"].lower() == word.lower()]
                # write-good.TooWordy also calls "terminate" too wordy, which agrees;
                # no other rule names a word in its place.
                checks = [a["Check"] for a in about if a["Check"] != "write-good.TooWordy"]
                self.assertEqual(checks, ["HopeCurrent.ForcedShutdown"])
                ours = next(a for a in about if a["Check"] == "HopeCurrent.ForcedShutdown")
                self.assertEqual(ours["Severity"], "warning")
                self.assertIn("forced shutdown", ours["Message"])

    def test_a_system_call_or_signal_in_code_formatting_passes(self):
        alerts = vale_alerts(
            "The supervisor sends `SIGKILL`, then calls `kill`, `killpg` or `TerminateProcess`.\n"
        )
        self.assertEqual([a for a in alerts if a["Check"] == "HopeCurrent.ForcedShutdown"], [])

    def test_words_that_only_contain_the_old_words_pass(self):
        alerts = vale_alerts("The skill opens a terminal.\n")
        self.assertEqual([a for a in alerts if a["Check"] == "HopeCurrent.ForcedShutdown"], [])

    def test_the_google_word_lists_other_entries_still_answer(self):
        alerts = vale_alerts("Click on the button.\n")
        self.assertIn("HopeCurrent.WordList", [a["Check"] for a in alerts])
        self.assertNotIn("Google.WordListCase", [a["Check"] for a in alerts])


if __name__ == "__main__":
    unittest.main()
