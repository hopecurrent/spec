# SPDX-License-Identifier: LicenseRef-Proprietary
"""vale/prose-check.sh, run over a made-up commit that changes two hunks of one file.

The awk step that reads the changed lines from the diff took its hunk list as a
`-v` value; on this desk's awk a value with a newline in it died with "newline in
string", so a file with more than one changed hunk was skipped whole. The test
builds a two-hunk change and a fake Vale that answers two alerts, then asserts
both alerts reach the output.
"""

from __future__ import annotations

import os
import stat
import subprocess
import tempfile
import unittest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(HERE, "vale", "prose-check.sh")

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


if __name__ == "__main__":
    unittest.main()
