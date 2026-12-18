#!/usr/bin/env python3
# SPDX-License-Identifier: LicenseRef-Proprietary
"""Find personal, machine, and secret material before a repository is published.

The tool has three jobs:

- secrets: private-key headers, provider tokens, credential assignments, and
  tracked `.env`, key, and certificate files;
- a machine: absolute home paths on macOS, Linux, and Windows, and the local
  hostname;
- a person: names and email addresses read from the repository's own git
  identity and history, plus anything in a local `.sanitize` file.

An identity in git is a person's unless it is a public GitHub machine
address, or its address is in `sanitize-identities` beside this file: the
spec's reviewed list of programs that commit, each with its reason. The list
lives in the spec, not in the repository scanned, so that no repository adds
to the list that judges it.

The local `.sanitize` file is never tracked. It holds terms that are not in
git, one per line, with `#` for a comment. The same terms may come from
`SANITIZE_TERMS`, one per line or comma-separated.

    python3 tools/sanitize.py                 # the tree and HEAD's history
    python3 tools/sanitize.py --tree          # tracked files only
    python3 tools/sanitize.py --tree REV      # the files of commit REV only
    python3 tools/sanitize.py --history REV   # commits reachable from REV
    python3 tools/sanitize.py --history A..B  # commits on B and not on A
    python3 tools/sanitize.py --history REV --not-on origin  # not yet on origin
    python3 tools/sanitize.py --no-git-identity

The exit status is 1 when anything is found, 0 when the scan is clean.
"""

from __future__ import annotations

import argparse
import dataclasses
import os
import re
import socket
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

EXAMPLES = {
    "example.com",
    "example.org",
    "example.net",
    "noreply.github.com",
    "users.noreply.github.com",
    "bots.noreply.github.com",
}
# The top-level domains RFC 2606 reserves, where no one receives mail.
RESERVED_DOMAINS = (".example", ".invalid", ".localhost", ".test")
SECRET_PATTERNS = (
    ("private-key", re.compile(r"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----")),
    (
        "github-token",
        re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b"),
    ),
    ("provider-key", re.compile(r"\bsk-[A-Za-z0-9]{20,}\b")),
    ("slack-token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("aws-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    (
        "mac-address",
        re.compile(r"\b(?:[0-9A-Fa-f]{2}[:-]){5}[0-9A-Fa-f]{2}\b"),
    ),
    (
        "private-ip",
        re.compile(
            r"\b(?:10\.\d{1,3}\.\d{1,3}\.\d{1,3}"
            r"|192\.168\.\d{1,3}\.\d{1,3}"
            r"|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3})\b"
        ),
    ),
    (
        "ssh-public-key",
        re.compile(r"\b(?:ssh-rsa|ssh-ed25519|ecdsa-sha2-nistp\d+) [A-Za-z0-9+/=]{20,}"),
    ),
    ("local-host", re.compile(r"(?<!\.)\b(?:[A-Za-z0-9][A-Za-z0-9-]*\.)+local\b(?!\.)")),
)
CREDENTIAL = re.compile(
    r"(?i)(?P<name>\b[A-Z][A-Z0-9_]*(?:KEY|TOKEN|SECRET|PASSWORD|PASSWD)\b"
    r"|\b(?:api[_-]?key|secret|token|password|passwd|pwd|private[_-]?key)\b)"
    r"\s*[:=]\s*(?:[\"'](?P<quoted>[A-Za-z0-9_./+=-]{12,})[\"']"
    r"|(?P<bare>[A-Za-z0-9_./+=-]{16,})(?=\s*(?:$|[#;,])))"
)
# Names whose value is public by definition. A `publicKeyToken` in an assembly
# identity (a Windows manifest, .NET) is the last 8 bytes of the SHA-1 hash of
# the publisher's public key, published so that every machine can check it.
PUBLIC_NAMES = {"publickeytoken"}
TEST_SECRET = re.compile(r"(?i)(example|test|e2e|dummy|fake|sample|placeholder|workflow|replay|invalid)")
HOME_PATTERNS = (
    ("home-path", re.compile(r"(?:/Users/|/home/)[A-Za-z0-9._-]+")),
    (
        "windows-home",
        re.compile(r"\b[A-Za-z]:[\\/]+Users[\\/]+[^\\/\s\"']+", re.IGNORECASE),
    ),
    ("windows-unc", re.compile(r"\\\\Users\\\\[^\\\s\"']+")),
)
EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
SECRET_FILE = re.compile(
    r"(^|/)(?:\.env(?:\.|$)|id_rsa|id_ed25519|.*\.pem|.*\.key)$", re.IGNORECASE
)
HOME_KINDS = {"home-path", "windows-home", "windows-unc"}
# A container image's build file, and the account a line of it creates. The
# home of an account the image creates is the image's own, not a machine's.
CONTAINER_FILE = re.compile(r"(?:^|/)(?:Dockerfile|Containerfile)(?:\.[^/]*)?$|\.Dockerfile$")
CREATES_ACCOUNT = re.compile(r"\b(?:useradd|adduser)\s+([^;&|\n\\]*)")
SELF = {"tools/sanitize.py", "tests/test_sanitize.py"}
IDENTITIES = Path(__file__).resolve().parent / "sanitize-identities"
TEST_HOMES = {"p", "me", "someone", "cwd-canary", "example", "user", "nobody"}
COMMON_WORDS = {
    "and",
    "com",
    "for",
    "from",
    "github",
    "home",
    "local",
    "net",
    "org",
    "the",
    "user",
    "with",
}


@dataclasses.dataclass(frozen=True)
class Finding:
    """One place that must not be published."""

    where: str
    kind: str
    message: str


def git(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    """Run git in `root` and return its result, its output read as UTF-8.

    Git writes paths, names, and commit text in UTF-8 on every system; the
    system's locale (the ANSI code page on Windows) is not what git wrote. A
    byte that is not UTF-8 becomes U+FFFD, so the scan goes on past it.
    """
    return subprocess.run(
        ["git", "-C", str(root), *args],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )


def add_identity(terms: set[str], value: str) -> None:
    """Add a git name or email, and the parts that identify it on their own."""
    value = value.strip()
    if len(value) < 3:
        return
    terms.add(value)
    if "@" in value:
        local = value.split("@", 1)[0]
        if len(local) >= 3:
            terms.add(local)
    else:
        for part in value.split():
            if len(part) >= 3:
                terms.add(part)


def is_bot(email: str) -> bool:
    """Whether an address is a public machine identity, not a person."""
    address = email.strip().lower()
    return address == "noreply@github.com" or address.endswith(
        ("@bots.noreply.github.com", "@users.noreply.github.com")
    )


def machine_identities(
    path: Path = IDENTITIES,
) -> tuple[frozenset[str], list[Finding]]:
    """The addresses a reviewed list names as programs, and its unusable entries.

    An entry is an address, then `#` and the reason it is not a person. An
    entry without a reason is not taken and is reported, so that the list
    stays a reviewed one.
    """
    machines: set[str] = set()
    problems: list[Finding] = []
    if not path.is_file():
        return frozenset(), problems
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        entry, _, reason = line.partition("#")
        address = entry.strip().lower()
        if not address:
            continue
        if not reason.strip():
            problems.append(
                Finding(f"{path.name}:{number}", "identity-list", "an entry without a reason")
            )
            continue
        machines.add(address)
    return frozenset(machines), problems


def read_terms(path: Path | None, root: Path) -> set[str]:
    """Terms from a named file, `.sanitize`, the environment, and the machine."""
    terms: set[str] = set()
    files = [path] if path else [root / ".sanitize", root / ".sanitize.local"]
    for candidate in files:
        if candidate and candidate.is_file():
            for line in candidate.read_text(encoding="utf-8").splitlines():
                line = line.split("#", 1)[0].strip()
                if line:
                    terms.add(line)
    for line in os.environ.get("SANITIZE_TERMS", "").replace(",", "\n").splitlines():
        if line.strip():
            terms.add(line.strip())
    return terms


def derived_terms(root: Path, machines: frozenset[str] = frozenset()) -> set[str]:
    """What this checkout knows about its person and machine; never committed.

    `machines` holds the addresses of identities that are programs, whose
    names and addresses are not terms.
    """

    def is_machine(address: str) -> bool:
        return is_bot(address) or address.strip().lower() in machines

    terms: set[str] = set()
    name = git(root, "config", "--get", "user.name")
    email = git(root, "config", "--get", "user.email")
    if name.returncode == 0 and email.returncode == 0:
        if not is_machine(email.stdout):
            add_identity(terms, name.stdout)
            add_identity(terms, email.stdout)
    done = git(root, "log", "--all", "--format=%an%x1f%ae%x1f%cn%x1f%ce%x1e")
    if done.returncode == 0:
        for row in done.stdout.split("\x1e"):
            parts = row.strip("\n").split("\x1f")
            if len(parts) < 4:
                continue
            for who, address in ((parts[0], parts[1]), (parts[2], parts[3])):
                if is_machine(address):
                    continue
                add_identity(terms, who)
                add_identity(terms, address)
    home = Path.home()
    terms.update(
        {
            str(home),
            home.name,
            f"/Users/{home.name}",
            f"/home/{home.name}",
            f"C:\\Users\\{home.name}",
        }
    )
    for host in (socket.gethostname(), socket.gethostname().split(".")[0]):
        if len(host) >= 3:
            terms.add(host)
    if sys.platform == "darwin":
        for key in ("ComputerName", "LocalHostName"):
            done = subprocess.run(
                ["scutil", "--get", key],
                capture_output=True,
                encoding="utf-8",
                errors="replace",
                check=False,
            )
            if done.returncode == 0 and done.stdout.strip():
                terms.add(done.stdout.strip())
    done = git(root, "remote", "-v")
    if done.returncode == 0:
        for line in done.stdout.splitlines():
            parts = line.split()
            if len(parts) < 2:
                continue
            host = urlparse(parts[1]).hostname
            if host and host not in {"github.com", "localhost"}:
                terms.add(host)
    terms.discard(root.name)
    terms.discard(root.name.lower())
    return {term for term in terms if len(term) >= 3 and term.lower() not in COMMON_WORDS}


def term_pattern(term: str) -> re.Pattern[str]:
    """A term with word boundaries when it is a word, and as text otherwise."""
    escaped = re.escape(term)
    if re.match(r"^\w", term) and re.search(r"\w$", term):
        return re.compile(rf"(?<!\w){escaped}(?!\w)", re.IGNORECASE)
    return re.compile(escaped, re.IGNORECASE)


def redact(text: str) -> str:
    """A match long enough to identify, short enough not to leak."""
    return text[:4] + "…" if len(text) > 4 else "[redacted]"


def image_accounts(path: str, text: str) -> frozenset[str]:
    """The accounts a container file's `useradd` or `adduser` lines create.

    The account is the last word of the command; a file that is not a
    container's build file creates none.
    """
    if not CONTAINER_FILE.search(path):
        return frozenset()
    accounts = set()
    for match in CREATES_ACCOUNT.finditer(text):
        words = match.group(1).split()
        if words and re.fullmatch(r"[a-z_][a-z0-9_-]*", words[-1]):
            accounts.add(words[-1])
    return frozenset(accounts)


def scan_text(
    text: str,
    terms: set[str],
    where: str,
    generic: bool = True,
    own_homes: frozenset[str] = frozenset(),
) -> list[Finding]:
    """Every finding in one text, line by line.

    `generic` is false for the sanitizer and its fixtures, which hold the
    patterns and examples the scan exists to find. `own_homes` holds the
    accounts a container image creates, whose homes are the image's.
    """
    found: list[Finding] = []
    patterns = [(kind, regex) for kind, regex in SECRET_PATTERNS]
    patterns += [(kind, regex) for kind, regex in HOME_PATTERNS]
    term_regexes = [(term, term_pattern(term)) for term in sorted(terms)]
    for number, line in enumerate(text.splitlines(), 1):
        place = f"{where}:{number}"
        if generic:
            for kind, regex in patterns:
                for match in regex.finditer(line):
                    if kind in HOME_KINDS:
                        name = re.split(r"[/\\]", match.group(0))[-1]
                        if name.lower() in TEST_HOMES:
                            continue
                        if kind == "home-path" and name in own_homes:
                            continue
                    found.append(Finding(place, kind, redact(match.group(0))))
                    break
            for match in CREDENTIAL.finditer(line):
                if match.group("name").lower() in PUBLIC_NAMES:
                    continue
                value = match.group("quoted") or match.group("bare") or ""
                if not TEST_SECRET.search(value):
                    found.append(Finding(place, "credential", redact(value)))
                    break
            for match in EMAIL.finditer(line):
                address = match.group(0).lower()
                domain = address.split("@", 1)[1]
                allowed = domain in EXAMPLES or domain.endswith(RESERVED_DOMAINS)
                if address != "noreply@github.com" and not allowed:
                    found.append(Finding(place, "email", redact(match.group(0))))
        for term, regex in term_regexes:
            if regex.search(line):
                found.append(Finding(place, "term", term))
    return found


def text_files(root: Path) -> list[str]:
    """Every tracked path."""
    done = git(root, "ls-files", "-z")
    return [path for path in done.stdout.split("\0") if path]


def files_at(root: Path, rev: str) -> list[tuple[str, bytes | None]]:
    """Every file in the tree of commit `rev`, with its bytes.

    A tree git cannot read gives one entry whose bytes are None.
    """
    listed = subprocess.run(
        ["git", "-C", str(root), "ls-tree", "-r", "-z", rev],
        capture_output=True,
        check=False,
    )
    if listed.returncode != 0:
        return [(rev, None)]
    entries = []
    for entry in listed.stdout.split(b"\0"):
        meta, _, path = entry.partition(b"\t")
        fields = meta.split()
        if len(fields) == 3 and fields[1] == b"blob":
            entries.append((path.decode("utf-8", errors="replace"), fields[2]))
    batch = subprocess.run(
        ["git", "-C", str(root), "cat-file", "--batch"],
        input=b"".join(sha + b"\n" for _, sha in entries),
        capture_output=True,
        check=False,
    ).stdout
    files: list[tuple[str, bytes | None]] = []
    at = 0
    for path, _ in entries:
        # Each blob comes back as "<sha> blob <size>\n<bytes>\n".
        end = batch.index(b"\n", at)
        header = batch[at:end].split()
        if len(header) != 3:  # "<sha> missing": no blob to read
            at = end + 1
            continue
        size = int(header[2])
        files.append((path, batch[end + 1 : end + 1 + size]))
        at = end + 1 + size + 1
    return files


def scan_tree(root: Path, terms: set[str], rev: str | None = None) -> list[Finding]:
    """Every tracked file's paths and text, in the working folder or at `rev`."""
    found: list[Finding] = []
    if rev is None:
        files = [(path, None) for path in text_files(root)]
    else:
        files = files_at(root, rev)
        if files and files[0] == (rev, None):
            return [Finding(rev, "git", "cannot read the tree")]
    for path, data in files:
        if SECRET_FILE.search(path):
            found.append(Finding(path, "secret-file", "a key, certificate, or env file"))
        if data is None:
            try:
                data = (root / path).read_bytes()
            except OSError:
                continue
        if b"\0" in data[:8000]:
            continue
        generic = path not in SELF
        text = data.decode("utf-8", errors="replace")
        found += scan_text(path, terms, path, generic)
        found += scan_text(text, terms, path, generic, image_accounts(path, text))
    return found


def scan_history(
    root: Path, rev: str, terms: set[str], not_on: tuple[str, ...] = ()
) -> list[Finding]:
    """Every commit message and added line in the commits reachable from `rev`.

    A removed line is not read: the commit that added it published it, and
    is the one reported. A commit that takes a finding out is then clean.
    A commit already on a ref of a remote named in `not_on` is not read.
    """
    found: list[Finding] = []
    seen: set[tuple[str, str, str]] = set()
    revs = [rev]
    if not_on:
        revs += ["--not", *(f"--remotes={remote}" for remote in not_on)]
    meta = git(
        root,
        "log",
        "--format=%H%x1f%an%x1f%ae%x1f%cn%x1f%ce%x1f%B%x1e",
        *revs,
    )
    if meta.returncode == 0:
        for row in meta.stdout.split("\x1e"):
            parts = row.strip("\n").split("\x1f")
            if len(parts) < 6:
                continue
            short = parts[0][:12]
            for finding in scan_text("\n".join(parts[1:]), terms, f"commit {short}"):
                key = (finding.where, finding.kind, finding.message)
                if key not in seen:
                    seen.add(key)
                    found.append(finding)
    done = git(root, "log", "-p", "--no-color", "--format=commit %H", *revs, "--")
    if done.returncode != 0:
        return [Finding(rev, "git", done.stderr.strip() or "cannot read history")]
    commit = rev
    path = "?"
    changed: list[tuple[str, str, str]] = []
    header = False
    for line in done.stdout.splitlines():
        if line.startswith("commit "):
            commit = line.split(" ", 1)[1]
            header = False
            continue
        if line.startswith("diff --git "):
            header = True
            continue
        if line.startswith("@@"):
            header = False
            continue
        if header:
            # A deleted file's header ends at "+++ /dev/null": its path is the old one.
            if line.startswith(("--- a/", "+++ b/")):
                path = line[6:]
            continue
        if not line.startswith("+"):
            continue
        changed.append((commit, path, line[1:]))
    accounts: dict[tuple[str, str], frozenset[str]] = {}
    for commit, path, body in changed:
        if CONTAINER_FILE.search(path) and (commit, path) not in accounts:
            # The file as the commit left it, and every line the commit changed in it.
            shown = git(root, "show", f"{commit}:{path}")
            lines = [line for c, p, line in changed if (c, p) == (commit, path)]
            text = (shown.stdout if shown.returncode == 0 else "") + "\n".join(lines)
            accounts[(commit, path)] = image_accounts(path, text)
    for commit, path, body in changed:
        own_homes = accounts.get((commit, path), frozenset())
        where = f"{commit[:12]}:{path}"
        for finding in scan_text(body, terms, where, path not in SELF, own_homes):
            key = (finding.where, finding.kind, finding.message)
            if key not in seen:
                seen.add(key)
                found.append(finding)
    return found


def main(argv: list[str]) -> int:
    """Scan the tree and history and print one line per finding."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="the repository root")
    parser.add_argument(
        "--tree",
        nargs="?",
        const="",
        metavar="REV",
        help="scan tracked files in the working folder, or the tree of commit REV",
    )
    parser.add_argument(
        "--history", nargs="?", const="HEAD", metavar="REV", help="scan history from REV"
    )
    parser.add_argument(
        "--not-on",
        action="append",
        default=[],
        metavar="REMOTE",
        help="leave out of the history the commits already on REMOTE's refs",
    )
    parser.add_argument("--terms", type=Path, help="a file of extra terms")
    parser.add_argument(
        "--no-git-identity", action="store_true", help="do not read names from git"
    )
    parser.add_argument("--max", type=int, default=0, help="stop after N findings")
    args = parser.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        # A finding's text may hold a character the console cannot show.
        stream.reconfigure(errors="backslashreplace")
    root = Path(args.root).resolve()
    if not (root / ".git").exists():
        print(f"sanitize: {root} is not a git repository", file=sys.stderr)
        return 2
    terms = read_terms(args.terms, root)
    machines, found = machine_identities()
    if not args.no_git_identity:
        terms |= derived_terms(root, machines)
    if args.tree is not None or not args.history:
        found += scan_tree(root, terms, args.tree or None)
    if args.history:
        found += scan_history(root, args.history, terms, tuple(args.not_on))
    for finding in found[: args.max or None]:
        print(f"{finding.where}: {finding.kind}: {finding.message}")
    if found:
        print(f"sanitize: {len(found)} finding(s); do not publish this tree.", file=sys.stderr)
        return 1
    print("sanitize: clean")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
