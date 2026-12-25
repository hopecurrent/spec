# SPDX-License-Identifier: LicenseRef-Proprietary
"""tools/sanitize.py, checked on the material it exists to stop.

Every case starts from a made-up repo and a made-up person. The tool never
reads the real `.sanitize` file in these tests.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / "tools"))

import sanitize  # noqa: E402 - the tool under test lives beside the generator


def findings(text: str, terms: set[str] | None = None) -> list[sanitize.Finding]:
    """The tool's findings for one block of text."""
    return sanitize.scan_text(text, terms or set(), "sample.md")


def git(repo: Path, *args: str) -> None:
    """Run a git command that must succeed."""
    subprocess.run(
        [
            "git",
            "-C",
            str(repo),
            "-c",
            "user.name=Alice Example",
            "-c",
            "user.email=alice@example.com",
            *args,
        ],
        check=True,
        capture_output=True,
        text=True,
    )


class TextTest(unittest.TestCase):
    """The patterns that find material in one text."""

    def test_a_home_path_is_found(self):
        self.assertEqual(
            [finding.kind for finding in findings("open /Users/alice/work\n")],
            ["home-path"],
        )

    def test_a_windows_home_path_is_found(self):
        self.assertEqual(
            [finding.kind for finding in findings("open C:\\Users\\alice\\work\n")],
            ["windows-home"],
        )

    def test_a_generic_test_home_passes(self):
        self.assertEqual(findings("open /Users/p/work\n"), [])
        self.assertEqual(findings("open /home/me/work\n"), [])
        self.assertEqual(findings("open C:\\Users\\p\\work\n"), [])

    def test_a_private_key_header_is_found(self):
        header = "-----BEGIN " + "PRIVATE KEY-----"
        self.assertEqual([finding.kind for finding in findings(header + "\n")], ["private-key"])

    def test_a_github_token_is_found_and_redacted(self):
        token = "ghp_" + "a" * 36
        found = findings(f"token {token}\n")
        self.assertEqual([finding.kind for finding in found], ["github-token"])
        self.assertNotIn(token, found[0].message)

    def test_a_credential_assignment_is_found_and_redacted(self):
        secret = "supersecretvalue"
        found = findings(f"API_KEY={secret}\n")
        self.assertEqual([finding.kind for finding in found], ["credential"])
        self.assertNotIn(secret, found[0].message)
        self.assertEqual(findings('TOKEN = "a-workflow-token-0123456789abcdef"\n'), [])
        self.assertEqual(findings('TOKEN = "an-e2e-page-token-0123456789abcdef"\n'), [])
        self.assertEqual(findings("token = readWhenThere(path, until)\n"), [])

    def test_a_public_key_token_in_an_assembly_identity_passes(self):
        # Windows' Common Controls manifest, the same on every machine.
        self.assertEqual(
            findings("name='Microsoft.Windows.Common-Controls' publicKeyToken='6595b64144ccf1df'\n"),
            [],
        )
        self.assertEqual(findings('<assemblyIdentity publicKeyToken="6595b64144ccf1df"/>\n'), [])

    def test_a_secret_beside_a_public_key_token_is_found(self):
        self.assertEqual(
            [finding.kind for finding in findings('apiToken = "6595b64144ccf1df0a1b"\n')],
            ["credential"],
        )
        self.assertEqual(
            [finding.kind for finding in findings('token = "6595b64144ccf1df"\n')],
            ["credential"],
        )
        self.assertEqual(
            [
                finding.kind
                for finding in findings(
                    "publicKeyToken='6595b64144ccf1df' token='q8Rk2vLm9XwZ4tYb'\n"
                )
            ],
            ["credential"],
        )

    def test_a_personal_email_is_found(self):
        self.assertEqual(
            [finding.kind for finding in findings("write to alice@real.example.org\n")],
            ["email"],
        )

    def test_a_mac_address_is_found(self):
        self.assertEqual(
            [finding.kind for finding in findings("host 00:11:22:33:44:55\n")],
            ["mac-address"],
        )

    def test_a_private_ip_is_found(self):
        self.assertEqual(
            [finding.kind for finding in findings("server 192.168.1.10\n")],
            ["private-ip"],
        )

    def test_a_public_ip_passes(self):
        self.assertEqual(findings("dns 8.8.8.8\n"), [])

    def test_an_ssh_public_key_is_found(self):
        self.assertEqual(
            [finding.kind for finding in findings("ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIExample\n")],
            ["ssh-public-key"],
        )

    def test_a_local_hostname_is_found(self):
        self.assertEqual(
            [finding.kind for finding in findings("reach da5f2c.local\n")],
            ["local-host"],
        )

    def test_a_file_called_settings_local_is_not_a_host(self):
        self.assertEqual(findings("open settings.local.json\n"), [])
        self.assertEqual(findings("ignore .sanitize.local\n"), [])

    def test_a_multi_label_local_host_is_found(self):
        self.assertEqual(
            [finding.kind for finding in findings("reach build.desk.local\n")],
            ["local-host"],
        )

    def test_an_address_at_a_reserved_top_level_domain_passes(self):
        self.assertEqual(findings('("http://127.0.0.1:1@clickhouse.example", false),\n'), [])
        self.assertEqual(findings("write to alice@box.localhost\n"), [])

    def test_an_address_at_a_name_like_a_reserved_one_is_found(self):
        for line in (
            "write to alice@clickhouse.examples\n",
            "write to alice@example.co\n",
            "write to alice@localhost.example.org\n",
        ):
            self.assertEqual([finding.kind for finding in findings(line)], ["email"], line)

    def test_an_example_email_passes(self):
        self.assertEqual(findings("write to alice@example.com\n"), [])
        self.assertEqual(findings("write to alice@thread-flow.invalid\n"), [])
        self.assertEqual(findings("GitHub <noreply@github.com>\n"), [])

    def test_a_term_is_found_as_a_word(self):
        self.assertEqual(findings("Alice wrote this.\n", {"Alice"})[0].kind, "term")
        self.assertEqual(findings("Alicea wrote this.\n", {"Alice"}), [])

    def test_clean_text_has_no_finding(self):
        self.assertEqual(findings("The owner wrote the spec.\n"), [])


class TreeTest(unittest.TestCase):
    """The tool over a real repository's tracked files."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.repo = Path(self.temp.name)
        git(self.repo, "init", "-q")
        (self.repo / "README.md").write_text("The owner wrote the spec.\n", encoding="utf-8")
        git(self.repo, "add", "README.md")
        git(self.repo, "commit", "-q", "-m", "docs: start")

    def tearDown(self):
        self.temp.cleanup()

    def test_a_secret_file_is_found(self):
        (self.repo / ".env").write_text("TOKEN=1\n", encoding="utf-8")
        git(self.repo, "add", "-f", ".env")
        self.assertIn("secret-file", [finding.kind for finding in sanitize.scan_tree(self.repo, set())])

    def test_a_clean_tree_has_no_finding(self):
        self.assertEqual(sanitize.scan_tree(self.repo, set()), [])

    def test_the_repository_name_is_not_a_term(self):
        with tempfile.TemporaryDirectory() as folder:
            repo = Path(folder) / "loom"
            repo.mkdir()
            git(repo, "init", "-q")
            git(repo, "config", "user.name", "loom")
            git(repo, "config", "user.email", "loom@hopecurrent")
            self.assertNotIn("loom", sanitize.derived_terms(repo))

    def test_a_public_bot_identity_is_not_a_term(self):
        git(self.repo, "config", "user.name", "flax")
        git(self.repo, "config", "user.email", "flax@bots.noreply.github.com")
        terms = sanitize.derived_terms(self.repo)
        self.assertNotIn("flax", terms)
        self.assertNotIn("flax@bots.noreply.github.com", terms)

    def commit_as(self, name: str, email: str) -> None:
        """One empty commit by an identity."""
        subprocess.run(
            ["git", "-C", str(self.repo), "-c", f"user.name={name}",
             "-c", f"user.email={email}", "commit", "-q", "--allow-empty", "-m", "chore: run"],
            check=True,
        )

    def listed(self, text: str) -> tuple[frozenset[str], list[sanitize.Finding]]:
        """The machine identities a list holding `text` gives."""
        path = Path(self.temp.name) / "identities"
        path.write_text(text, encoding="utf-8")
        return sanitize.machine_identities(path)

    def test_a_listed_machine_identity_gives_no_term(self):
        self.commit_as("loom2 worker", "worker@loom2.invalid")
        machines, problems = self.listed("worker@loom2.invalid  # loom2's own program\n")
        self.assertEqual(problems, [])
        terms = sanitize.derived_terms(self.repo, machines)
        self.assertNotIn("worker", terms)
        self.assertNotIn("loom2 worker", terms)
        self.assertNotIn("worker@loom2.invalid", terms)

    def test_the_same_name_at_an_address_not_listed_is_a_term(self):
        self.commit_as("loom2 worker", "worker@elsewhere.invalid")
        machines, _ = self.listed("worker@loom2.invalid  # loom2's own program\n")
        self.assertIn("worker", sanitize.derived_terms(self.repo, machines))

    def test_a_name_of_dictionary_words_is_a_term(self):
        self.commit_as("Rose Hill", "rose@hill.example.org")
        machines, _ = self.listed("worker@loom2.invalid  # loom2's own program\n")
        terms = sanitize.derived_terms(self.repo, machines)
        self.assertIn("Rose", terms)
        self.assertIn("Hill", terms)

    def test_a_listed_identity_without_a_reason_is_not_taken(self):
        machines, problems = self.listed("worker@loom2.invalid\nhelper@x.invalid #  \n")
        self.assertEqual(machines, frozenset())
        self.assertEqual([finding.kind for finding in problems], ["identity-list"] * 2)

    def test_the_spec_list_gives_a_reason_for_every_identity(self):
        machines, problems = sanitize.machine_identities()
        self.assertEqual(problems, [])
        self.assertIn("worker@loom2.invalid", machines)

    def add(self, path: str, text: str) -> None:
        """Commit one file."""
        (self.repo / path).write_text(text, encoding="utf-8")
        git(self.repo, "add", path)
        git(self.repo, "commit", "-q", "-m", "build: an image")

    IMAGE = (
        "FROM debian\n"
        "RUN useradd --create-home --uid 1000 agent \\\n"
        "    && mkdir -p /home/agent/.cache\n"
        "ENV HOME=/home/agent\n"
    )

    def kinds(self) -> list[str]:
        """The kinds of finding in the tree and the history."""
        found = sanitize.scan_tree(self.repo, set())
        found += sanitize.scan_history(self.repo, "HEAD", set())
        return [finding.kind for finding in found]

    def test_a_home_an_image_creates_passes_in_its_dockerfile(self):
        self.add("Dockerfile", self.IMAGE)
        self.add("Dockerfile", self.IMAGE + "COPY models.json /home/agent/models.json\n")
        self.assertEqual(self.kinds(), [])

    def test_another_home_in_the_dockerfile_is_found(self):
        self.add("Dockerfile", self.IMAGE + "COPY /home/alice/key /tmp/key\n")
        self.assertEqual(self.kinds(), ["home-path", "home-path"])

    def test_a_home_no_line_creates_is_found_in_a_dockerfile(self):
        self.add("Dockerfile", "FROM debian\nENV HOME=/home/agent\n")
        self.assertEqual(self.kinds(), ["home-path", "home-path"])

    def test_the_same_home_outside_a_dockerfile_is_found(self):
        self.add("Dockerfile", self.IMAGE)
        self.add("notes.md", "the key is in /home/agent/.ssh\n")
        self.assertEqual(self.kinds(), ["home-path", "home-path"])

    def test_a_line_that_looks_like_a_diff_header_is_scanned(self):
        # The second commit removes "-- a/ ..." and adds "++ b/ ...": in its
        # diff the two lines start "--- a/" and "+++ b/", as a header does.
        self.add("q.sql", "-- a/ /home/alice/db\n")
        self.add("q.sql", "++ b/ /home/alice/db\n")
        history = sanitize.scan_history(self.repo, "HEAD", set())
        commits = {finding.where.split(":")[0] for finding in history if finding.kind == "home-path"}
        self.assertEqual(len(commits), 2)

    def test_a_term_removed_from_the_tree_is_found_in_history(self):
        (self.repo / "README.md").write_text("Alice wrote this.\n", encoding="utf-8")
        git(self.repo, "add", "README.md")
        git(self.repo, "commit", "-q", "-m", "docs: name the owner")
        (self.repo / "README.md").write_text("The owner wrote this.\n", encoding="utf-8")
        git(self.repo, "add", "README.md")
        git(self.repo, "commit", "-q", "-m", "docs: do not name the owner")
        self.assertEqual(sanitize.scan_tree(self.repo, {"Alice"}), [])
        found = sanitize.scan_history(self.repo, "HEAD", {"Alice"})
        self.assertTrue(found)
        self.assertEqual(found[0].kind, "term")

    def test_a_clean_history_has_no_finding(self):
        self.assertEqual(sanitize.scan_history(self.repo, "HEAD", set()), [])

    def test_a_commit_that_removes_a_flagged_line_passes(self):
        # The commit that added the line is the one to report; the fix is not.
        self.add("notes.md", "the key is in /home/" + "alice/.ssh\n")
        self.add("notes.md", "the key is in the owner's home\n")
        self.assertEqual(sanitize.scan_history(self.repo, "HEAD~1..HEAD", set()), [])

    def test_a_commit_that_adds_a_flagged_line_is_found(self):
        self.add("notes.md", "the key is in /home/" + "alice/.ssh\n")
        found = sanitize.scan_history(self.repo, "HEAD~1..HEAD", set())
        self.assertEqual([finding.kind for finding in found], ["home-path"])

    def test_a_flagged_commit_message_is_found(self):
        git(self.repo, "commit", "-q", "--allow-empty", "-m", "docs: see /home/" + "alice/notes")
        found = sanitize.scan_history(self.repo, "HEAD~1..HEAD", set())
        self.assertEqual([finding.kind for finding in found], ["home-path"])


def run_outside_utf8(repo: Path) -> subprocess.CompletedProcess[str]:
    """The tool as a command, with Python's UTF-8 mode and locale coercion off.

    The locale is then ASCII on Linux and macOS, and the ANSI code page on
    Windows, as on a desk where `PYTHONUTF8` is not set.
    """
    env = dict(os.environ, LC_ALL="C", LANG="C", PYTHONCOERCECLOCALE="0")
    env.pop("PYTHONUTF8", None)
    env.pop("PYTHONIOENCODING", None)
    return subprocess.run(
        [
            sys.executable,
            "-X",
            "utf8=0",
            str(HERE / "tools" / "sanitize.py"),
            "--root",
            str(repo),
            "--no-git-identity",
            "--tree",
            "--history",
            "HEAD",
        ],
        capture_output=True,
        env=env,
        check=False,
    )


class PrePushTest(unittest.TestCase):
    """The spec's pre-push hook, run as git runs it, on a desk without `python3`.

    Windows has no `python3`: the name is a Store alias that prints a hint
    and exits 49. The hook must find a Python 3 that runs, and say so when
    there is none.
    """

    def setUp(self):
        self.sh = shutil.which("sh")
        if not self.sh:
            self.skipTest("no sh on this machine; git's hooks need one")
        self.temp = tempfile.TemporaryDirectory()
        self.repo = Path(self.temp.name) / "repo"
        self.bin = Path(self.temp.name) / "bin"
        self.repo.mkdir()
        self.bin.mkdir()
        bot = ("-c", "user.name=tester", "-c", "user.email=tester@bots.noreply.github.com")
        subprocess.run(["git", "-C", str(self.repo), "init", "-q"], check=True)
        (self.repo / "README.md").write_text("The owner wrote the spec.\n", encoding="utf-8")
        subprocess.run(["git", "-C", str(self.repo), "add", "README.md"], check=True)
        subprocess.run(
            ["git", "-C", str(self.repo), *bot, "commit", "-q", "-m", "docs: start"],
            check=True,
        )
        self.head = subprocess.run(
            ["git", "-C", str(self.repo), "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        self.fake("python3", 'echo "Python was not found" >&2\nexit 49\n')

    def tearDown(self):
        self.temp.cleanup()

    def fake(self, name: str, body: str) -> None:
        """A program on the hook's PATH."""
        path = self.bin / name
        path.write_text("#!/bin/sh\n" + body, encoding="utf-8", newline="\n")
        path.chmod(0o755)

    def push(self) -> subprocess.CompletedProcess[str]:
        """The hook, as git calls it for a push of HEAD to the public org."""
        tools = [str(Path(shutil.which(name)).parent) for name in ("git", "sh")]
        env = dict(os.environ, PATH=os.pathsep.join([str(self.bin), *tools]))
        return subprocess.run(
            [
                self.sh,
                str(HERE / ".githooks" / "pre-push"),
                "origin",
                "https://github.com/hopecurrent/repo.git",
            ],
            cwd=self.repo,
            input=f"refs/heads/main {self.head} refs/heads/main {'0' * 40}\n",
            capture_output=True,
            text=True,
            env=env,
            check=False,
        )

    def test_the_hook_runs_python_when_python3_does_not_run(self):
        self.fake("python", f'exec "{Path(sys.executable).as_posix()}" "$@"\n')
        done = self.push()
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("sanitize: clean", done.stdout)

    def test_the_hook_refuses_the_push_when_no_python_runs(self):
        self.fake("python", "exit 127\n")
        done = self.push()
        self.assertEqual(done.returncode, 1)
        self.assertIn("no Python 3", done.stderr)


ZERO = "0" * 40


class PushCheckTest(unittest.TestCase):
    """tools/sanitize-push.sh, run as git runs a pre-push hook.

    The remote already holds two commits: one that published a home path and
    one that took it out. A push can stop only what it is about to publish,
    so the check reads the commits the push adds, not those already there.
    """

    def setUp(self):
        self.sh = shutil.which("sh")
        if not self.sh:
            self.skipTest("no sh on this machine; git's hooks need one")
        self.temp = tempfile.TemporaryDirectory()
        self.repo = Path(self.temp.name)
        self.run_git("init", "-q", "-b", "main")
        self.commit("notes.md", "the key is in /home/" + "alice/.ssh\n")
        self.commit("notes.md", "the key is in the owner's home\n")
        self.published = self.rev("HEAD")
        self.run_git("update-ref", "refs/remotes/origin/main", self.published)

    def tearDown(self):
        self.temp.cleanup()

    def run_git(self, *args: str) -> str:
        """Run git as a public bot identity, which gives no term to look for."""
        return subprocess.run(
            ["git", "-C", str(self.repo), "-c", "user.name=tester",
             "-c", "user.email=tester@bots.noreply.github.com", *args],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()

    def rev(self, name: str) -> str:
        return self.run_git("rev-parse", name)

    def commit(self, path: str, text: str) -> str:
        """Commit one file and return the commit."""
        (self.repo / path).write_text(text, encoding="utf-8")
        self.run_git("add", path)
        self.run_git("commit", "-q", "-m", "docs: a note")
        return self.rev("HEAD")

    def push(self, *lines: tuple[str, str, str, str]) -> subprocess.CompletedProcess[str]:
        """The check, given git's lines for a push to the public org."""
        return subprocess.run(
            [
                self.sh,
                str(HERE / "tools" / "sanitize-push.sh"),
                "origin",
                "https://github.com/hopecurrent/repo.git",
            ],
            cwd=self.repo,
            input="".join(" ".join(line) + "\n" for line in lines),
            capture_output=True,
            text=True,
            check=False,
        )

    def posix(self, path: Path) -> str:
        """The MSYS form of a path, which is what a hook on Windows hands."""
        found = shutil.which("cygpath")
        if not found:
            self.skipTest("cygpath is not here; only Windows hands a POSIX path")
        return subprocess.run(
            [found, "-u", str(path)], capture_output=True, text=True, check=True
        ).stdout.strip()

    def test_a_posix_script_path_still_reaches_the_check(self):
        # A hook on Windows hands the script a POSIX path, which the native
        # Python the check runs cannot open; the script must hand the tool the
        # Windows form. Every other case here passes a native path.
        script = self.posix(HERE / "tools" / "sanitize-push.sh")
        head = self.commit("README.md", "The owner wrote the spec.\n")
        done = subprocess.run(
            [self.sh, script, "origin", "https://github.com/hopecurrent/repo.git"],
            cwd=self.repo,
            input=f"refs/heads/main {head} refs/heads/main {self.published}\n",
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)

    def test_a_clean_commit_over_published_history_passes(self):
        head = self.commit("README.md", "The owner wrote the spec.\n")
        done = self.push(("refs/heads/main", head, "refs/heads/main", self.published))
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)

    def test_a_new_commit_with_a_finding_is_refused(self):
        head = self.commit("README.md", "see /home/" + "alice/spec\n")
        done = self.push(("refs/heads/main", head, "refs/heads/main", self.published))
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        self.assertIn("home-path", done.stdout)

    def test_a_new_branch_is_read_from_where_it_leaves_the_remote(self):
        self.run_git("checkout", "-q", "-b", "topic")
        head = self.commit("README.md", "The owner wrote the spec.\n")
        done = self.push(("refs/heads/topic", head, "refs/heads/topic", ZERO))
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)

    def test_a_new_branch_with_a_finding_is_refused(self):
        self.run_git("checkout", "-q", "-b", "topic")
        head = self.commit("README.md", "see /home/" + "alice/spec\n")
        done = self.push(("refs/heads/topic", head, "refs/heads/topic", ZERO))
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)

    def test_a_remote_with_no_refs_has_the_whole_history_read(self):
        self.run_git("update-ref", "-d", "refs/remotes/origin/main")
        head = self.commit("README.md", "The owner wrote the spec.\n")
        done = self.push(("refs/heads/main", head, "refs/heads/main", ZERO))
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        self.assertIn("home-path", done.stdout)

    def test_a_remote_commit_not_here_is_read_from_the_remote_refs(self):
        # A forced push over a commit this clone never fetched.
        head = self.commit("README.md", "The owner wrote the spec.\n")
        done = self.push(("refs/heads/main", head, "refs/heads/main", "1" * 40))
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)

    def test_a_finding_left_in_the_working_folder_is_not_pushed(self):
        head = self.commit("README.md", "The owner wrote the spec.\n")
        (self.repo / "README.md").write_text("see /home/" + "alice/spec\n", encoding="utf-8")
        done = self.push(("refs/heads/main", head, "refs/heads/main", self.published))
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)

    def test_the_tree_of_the_pushed_commit_is_read(self):
        # A branch from before the fix still holds the published finding;
        # the working folder, on main, does not.
        self.run_git("checkout", "-q", "-b", "old", self.published + "~1")
        head = self.commit("README.md", "The owner wrote the spec.\n")
        self.run_git("checkout", "-q", "main")
        done = self.push(("refs/heads/old", head, "refs/heads/old", ZERO))
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        self.assertIn("notes.md:1: home-path", done.stdout)

    def test_a_deleted_branch_is_not_read(self):
        done = self.push(("(delete)", ZERO, "refs/heads/old", self.published))
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)


class EncodingTest(unittest.TestCase):
    """The tool reads git's output as UTF-8 whatever the system's locale."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.repo = Path(self.temp.name)
        git(self.repo, "init", "-q")

    def tearDown(self):
        self.temp.cleanup()

    def commit(self, text: str) -> None:
        """Commit one file holding `text`, in UTF-8."""
        (self.repo / "README.md").write_text(text, encoding="utf-8")
        git(self.repo, "add", "README.md")
        git(self.repo, "commit", "-q", "-m", "docs: start")

    def test_a_history_in_utf8_is_read_outside_a_utf8_locale(self):
        # "Ł" is C5 81 in UTF-8: 0x81 is no character in Windows-1252, and
        # neither byte is ASCII.
        self.commit("Łódź, a city.\n")
        done = run_outside_utf8(self.repo)
        self.assertNotIn(b"Traceback", done.stderr)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn(b"sanitize: clean", done.stdout)

    def test_a_finding_is_printed_outside_a_utf8_locale(self):
        self.commit("Łódź; write to alice@real.example.org\n")
        done = run_outside_utf8(self.repo)
        self.assertNotIn(b"Traceback", done.stderr)
        self.assertEqual(done.returncode, 1, done.stderr)
        self.assertIn(b"email", done.stdout)


if __name__ == "__main__":
    unittest.main()
