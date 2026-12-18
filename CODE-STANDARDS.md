# Code standards

*Part of the spec; README.md names the version. First written in Jasper's Street Studio
(`docs/17-code-standards.md`, `ruff.toml`) and Hennri (`CONVENTIONS.md`). The owner, Oct 27, after a camera search that asked every address on the
network about 130 times a second: "Ensure we never write code like this. Pull basic standards
from the hennri project and apply them here." And: "older code that does not match style should
be updated now. it could catch bugs."*

## 1. The style guides

**style-google-guide.** The code follows Google's style guide for its language. The guides are the
authority; where this file and a guide differ, the guide wins unless the project writes a
departure, with why. *Why:* one guide every tool and reader knows. *Source:* the owner, Oct 27
("Pull basic standards from the hennri project and apply them here"; "older code that does not
match style should be updated now. it could catch bugs"). *Checked by:* the tools in the table.

| language | guide | checked by (the tools Jasper's Street Studio uses) |
|---|---|---|
| Python | [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html) | `ruff format`; `ruff check` with the selection in section 3 |
| Python inside shell scripts (`<<'PY'`) | the same | ruff on each block (Jasper's `lint_embedded.py`) |
| C++ | [Google C++ Style Guide](https://google.github.io/styleguide/cppguide.html) | `clang-format` (Google); a build with `-Wall -Wextra -Wpedantic -Wshadow -Werror`; `clang-tidy` with Google's names and the bug checks; `cppcheck` |
| Shell | [Google Shell Style Guide](https://google.github.io/styleguide/shellguide.html) | `shfmt -i 2 -ci -bn`; `shellcheck`; 80 columns |
| JavaScript, TypeScript, HTML, CSS | [Google JavaScript](https://google.github.io/styleguide/jsguide.html), [TypeScript](https://google.github.io/styleguide/tsguide.html) and [HTML/CSS](https://google.github.io/styleguide/htmlcssguide.html) guides | `prettier`; `eslint` with the recommended rules and Google's where a rule can hold them |
| Rust | [Google Rust Style Guide](https://google.github.io/styleguide/rustguide.html), and through it the [Rust Style Guide](https://doc.rust-lang.org/style-guide/) and the [Rust API Guidelines](https://rust-lang.github.io/api-guidelines/checklist.html) | `rustfmt`; `clippy` with warnings as errors; `cargo-semver-checks` for a crate's public API |

**style-maker-guide-fallback.** A language Google has no guide for uses its maker's guide and its maker's
analyzer, and says so (PowerShell: PSScriptAnalyzer, Microsoft's rules; Beep Do's `lint.sh`).
A project uses the maker's own guidelines in full where they add to the org's; where they
conflict, the org's win unless the conflict would cost the org a large loss of quality in the
long term. A
conflict settled the maker's way is a departure, written with why. *Why:* the maker knows its
tool. *Source:* the owner, Nov 4 ("use any and all doc you can find from the maker as far as
coding guidelines"). *Checked by:* review of the lint script. *Not yet checked.*

**style-one-lint-script.** One lint script per project (`lint.sh`) runs every linter; `--fix` lets the
formatters rewrite what they own, then checks. The pre-commit hook runs it: no commit while it
finds anything. A missing tool fails it; it never passes by skipping a linter. *Why:* one
command, the same everywhere (WORKING.md, `test-one-command-every-machine`). *Source:* Jasper's Street Studio.
*Checked by:* the lint test (`style-linter-self-test`).

**style-linter-self-test.** A test keeps each linter honest by running it on a bad example (a fault
the code once had) and a good one, and fails if the linter misses the first or flags the second.
*Why:* a misconfigured linter passes everything. *Source:* Jasper's Street Studio,
`tests/test_lint.py`. *Checked by:* that test. *Not yet checked* in every repo.

**style-clone-detector.** A clone detector runs in `lint.sh` with a stated threshold, over every
language in the tree (DESIGN.md, `design-no-duplicate-code`); which tool is open, jscpd the candidate. *Why:*
the one check that finds what no design foresaw. *Source:* the owner, Nov 3. *Checked by:* the
lint script. *Not yet checked.*

**style-finding-names-rule-id.** A finding names its rule with file, line and rule id (`py-2.4`,
`runtime-exponential-backoff`), in a form a program can read, so an automated change can act on it. *Why:* a
person or a program looks up and counts a finding by its id. *Source:* Google's api-linter. *Checked
by:* review of lint output. *Not yet checked.*

**style-suppression-needs-reason.** Switching a check off in one place needs a written reason beside it
(`# noqa: <rule> - <why>`). *Why:* a silent suppression hides a decision. *Source:* Google's
api-linter asks for the same. *Checked by:* a lint rule on bare `noqa`. *Not yet checked.*

**style-free-offline-tools.** The tools are free and work offline once installed. Python's come from a
`requirements-dev.txt`, `package.json` pins the web ones (`npm ci` once per checkout,
a worktree included), C++ on Windows from MSYS2. *Why:* DESIGN.md, principle 6. *Source:*
Jasper's Street Studio. *Checked by:* review. *Not yet checked.*

**The linters find real faults**, not only layout. What they found in Jasper's Street Studio on
Oct 27, as the kinds of thing to expect: a script that had done nothing for three days (it read
a file that had moved, and stopped under `set -e`); a file renamed into place without checking
that `fsync` and `close` succeeded; 31 files opened and never closed and 8 opened without an
encoding; eight `except Exception` that hid faults (a malformed file read as "nothing there");
`localtime` from two threads sharing its buffer (`localtime_r`); a test helper that went on as
if a server had started when it had not; page elements reached through the browser's named
access (an id as a global); a script that was not JavaScript until a server filled it in, so no
tool could check it (data now comes in a JSON block the script reads).

## 2. Python: the rules that shape interfaces

From Hennri (`CONVENTIONS.md`). A rule takes its name from the guide's section: `py-2.2` is
section 2.2. In short; read the guide for the whole rule.

| id | rule | why it matters |
|---|---|---|
| `py-2.2` | import packages and modules, not single names; full package paths, no relative imports | a reader, or a checker, sees where every name comes from |
| `py-2.4` | use the built-in exceptions where they fit; a new one ends in `Error`; no bare `except:` and no `except Exception` that hides a fault; keep `try` small; no `assert` for checking arguments | failure is part of an interface |
| `py-2.5` | no mutable global state; if the code cannot do without it, keep it private, and reach it through functions | state that anything can change is a deep call in disguise |
| `py-2.6` | nest a function only to close over a local value; don't nest to hide | a test cannot call a nested function on its own |
| `py-2.13` | properties only for cheap, unsurprising work | an attribute read should not do a crossing |
| `py-2.17` | no `staticmethod`; a module-level function instead | a static method is a module function with a worse name |
| `py-2.19` | no power features: metaclasses, import hacks, bytecode | an automated change must be able to read what the code does |
| `py-2.21`, `py-3.19` | type annotations on every public function | a checker can read the interface |
| `py-3.8.3` | a public function's docstring says how to call it and what it means, not how it works; `Args:`, `Returns:`, `Raises:` | the docstring is the interface for whoever calls it |
| `py-3.15` | no getters and setters that only get and set | a getter that only gets hides nothing and costs a call |
| `py-3.16` | naming, using the project glossary's words | one word for one idea (WORKING.md, section 2) |
| `py-3.18` | prefer small, focused functions | a reader reads a small function whole, and a test tests it alone |

And from the faults found: **`open()` always with an encoding**, always in a `with`; **write a
shared file atomically** (DESIGN.md, principle 3) and check every step; **catch only what you
mean**, and let anything else show in the log.

## 3. Python: the ruff selection

Jasper's Street Studio's `ruff.toml`, which holds as much of the Google guide as ruff can. A
project starts from it; a change to that file is a departure with its reason in a comment.

```toml
line-length = 80
indent-width = 4

[format]
quote-style = "double"

[lint]
# One preview rule, named: open() without an encoding reads the Windows code
# page on Windows.
preview = true
explicit-preview-rules = true
select = [
  "PLW1514",
  "E", "W",  # pycodestyle: layout, one import per line, 80 columns
  "F",       # pyflakes: unused names, undefined names
  "B",       # bugbear: likely bugs (mutable defaults, loop variables in closures)
  "N",       # naming (Google 3.16)
  "D",       # docstrings, Google convention (3.8)
  "I",       # import order (3.13)
  "PL",      # pylint's checks; Google says run pylint (2.1)
  "UP",      # no syntax older than the target Python
  "SIM",     # simpler forms, and files opened without `with`
  "S",       # security: shells, temp files, unsafe loads
  "BLE",     # no bare `except Exception` that hides a fault (2.4)
  "RUF",     # ruff's own bug checks
  "C4",      # comprehensions
  "RET", "PIE",
]
ignore = [
  "D105", "D107",  # magic methods and __init__ need no docstring of their own (Google 3.8.3)
  "PLR2004",       # magic values: explained where they are used
  "S603",          # subprocess without a shell is the safe form
]

[lint.per-file-ignores]
# tests: names say what they test; assert is how pytest checks
"tests/*" = ["D1", "S101", "PLR2004"]

[lint.pydocstyle]
convention = "google"

[lint.pylint]
max-args = 6
```

Each project sets `target-version` to the oldest Python it runs on. A type checker over the
annotated code (`py-2.21` asks for type checking in the build) is not in either project yet.

## 4. Rust: the rules that shape interfaces

From Hennri (`CONVENTIONS.md`), for code written in Rust.

| id | rule | the same as |
|---|---|---|
| `rs-api` | library code follows the API Guidelines; application code treats them as a strong recommendation and does not generalize early | |
| `rs-inputs` | take the most flexible borrowed type (`&[T]`, not `&Vec<T>`; `&str`, not `&String`) | |
| `rs-enum-not-bool` | an `enum`, not a `bool`, when the argument's meaning is unclear | `protocol-enum-not-boolean` |
| `rs-newtypes` | a new type, not an alias, when two values mean different things | `protocol-schema-first` |
| `rs-traits` | a trait only for generic code, `impl Trait` / `dyn Trait`, or an extension; otherwise plain methods; provide the standard traits | |
| `rs-errors` | `Option` for simple failures, `Result` when the caller needs to recover, `panic!` for bugs and broken invariants; `expect` over `unwrap` | `protocol-one-error-shape` at a boundary |
| `rs-non-exhaustive` | `#[non_exhaustive]` on public enums and structs that cross a boundary | `compatibility-open-forms-tolerant-reader` |
| `rs-must-use` | `#[must_use]` where ignoring the result is a mistake | |
| `rs-no-macros` | prefer functions, types, and traits to macros | |
| `rs-modules` | small crates; a non-leaf module only declares and re-exports; no glob imports | |

## 5. Runtime rules

From Jasper's Street Studio (`docs/17`, section 2): the rules the camera search's flood broke.
They apply to every loop, in every language, on every machine, and in every page.

**runtime-exponential-backoff.** A retry that keeps failing waits longer each time: double the wait, up to a stated
cap, and start again from the first wait when something changes. A fixed wait repeated for ever
is a bug. *Why:* a thing that is not there now is likely not there in 3 s either, and the cost of
asking falls on others. *Source:* Brooker, "Exponential Backoff and Jitter" (2015); Google SRE
book, chapter 22. *Checked by:* a test with a fake clock that counts the knocks. *Not yet
checked* in every repo.

**runtime-events-over-polling.** When something can say that a thing changed, wait for it instead of
asking again and again; poll only what cannot tell you, and say why in a comment. *Why:* a poll
costs every turn; an event costs once. *Source:* Observer, GoF. *Checked by:* review of every
loop against its comment. *Not yet checked.*

**runtime-talks-only-to-own-systems.** A part talks only to what is the system's own: its devices, its files, its
services. It never scans a network, and sends only to the addresses handed to it. *Why:* the
flood asked every address on the network 130 times a second. *Source:* the owner, Oct 27.
*Checked by:* a test with a fake network that fails any address not in the names file. *Not yet
checked.*

**runtime-stated-loop-rate.** Every loop that touches a network, a device, the disk or the CPU says in a comment
how often it runs and what one turn costs, and a test measures it where a fake makes that
possible. *Why:* a loop with no stated rate has no wrong rate. *Source:* Nygard, *Release It!*,
"Steady State". *Checked by:* the test the rule asks for. *Not yet checked.*

**runtime-one-request-in-flight.** A page or loop that asks something asks again only after the last answer
came, never on a fixed clock regardless (`setInterval` keeps firing when the other side is slow,
and the questions pile up). It asks nothing while the screen is off. *Why:* questions that
pile up are the flood again. *Source:* Nygard, "Timeouts". *Checked by:* a test with a slow fake
that counts requests in flight. *Not yet checked.*

**runtime-bounded-resources.** Every queue, list, cache, thread count and retry has a stated largest size.
*Why:* what has no bound grows until the machine stops. *Source:* `protocol-bounded-sizes` (PROTOCOLS.md).
*Checked by:* review; a test that fills each to its bound. *Not yet checked.*

**runtime-measured-claims.** A claim about time, CPU, packets, or power comes from a measurement on the
target and carries the number and the date. *Why:* WORKING.md, `doc-measured-claims-with-date`. *Source:* Jasper's
Street Studio. *Checked by:* review. *Not yet checked.*

**runtime-rule-becomes-check.** A rule that must hold every time is a hook, a refusal in the server, a linter, or a
check; a prompt file holds only what may bend. Adding emphasis to an ignored prose rule is a
finding, not a fix: the rule moves to a check. *Why:* a session follows a prose rule 17 to 78
percent of the time, and compliance falls about 5.6 percent with every function a session writes.
*Source:* arXiv 2611.04367; arXiv 2605.10039; Anthropic's best practices, 2026
([docs/07](docs/07-what-the-field-has-found.md)). *Checked by:* the rules-check session lists
the rules with no check whose breach turned up since the last run. *Not yet checked.*

**runtime-unattended-run-conditions.** A session runs unattended only with every one of these: a stated done
condition, a check it can run itself, a worktree and a branch that it alone may change, a cap on
turns and on spend, an issue the owner approved before the run, a gate that lands only a merged
tree that passed the checks, and its first runs watched. The owner's approval of the issue is the
only approval: a run that passes the gate lands without a second question. *Why:* nobody
corrects the wrong assumption at three in the morning, and the owner's hours go to choosing the
work, not to approving each merge. *Source:* Anthropic's best practices; Pocock; Huntley
([docs/07](docs/07-what-the-field-has-found.md)); the owner, Dec 3 ("the whole point of loom is
to land things so all i do is approve issues for the queue"). *Checked by:* the job's file
in the setup repo's cron folder names each (`bounds`, `rate`). *Not yet checked.*

**runtime-state-outside-source-tree.** A program keeps its state (databases,
logs, keys, caches, clones, worktrees) under one root that an environment
variable names. Without the variable it uses the platform's state directory:
`$XDG_STATE_HOME/<program>` (`~/.local/state/<program>`) on Linux and the
desk, `/var/lib/<program>` on a server. The source tree holds no state; a test
writes to a temporary directory it removes.
*Why:* in a checkout, state follows the working directory, so each worktree
gets its own empty store. A `git clean -fdx` deletes the store and the key, and
only `.gitignore` keeps a key out of a commit. Loom has all three today
(`var/loom.db`, `var/loomwork.key`, `var/worktrees/`).
*Source:* the Twelve-Factor App, VI; the XDG Base Directory Specification; the
Filesystem Hierarchy Standard, `/var/lib`.
*Checked by:* a test that runs the program from a temporary working directory
and asserts that it wrote nothing outside its state root. *Not yet checked.*

**runtime-config-from-environment.** Every value that differs between deploys
comes from an environment variable or from a settings file that a variable
names: a path, an address, a model, a key's location. No default names a
person's home, a live repository, or another deploy's resources.
*Why:* on 3 Dec `bin/loom-worker` used the live thread-flow checkout by default
when `LOOM_REPO` was unset. A worker also inherited the owner's model and OAuth 2.0
key and spent the owner's monthly budget ("i just wasted my monthly budget",
the owner, 3 Dec).
*Source:* the Twelve-Factor App, III; the owner, 3 Dec.
*Checked by:* the spec's `sanitize.py` refuses a home path in tracked files; a
test runs the program with an empty environment and asserts that it refuses to
start, by name, rather than guessing. *Not yet checked.*

**runtime-stop-stops-everything.** A process that starts others stops them when
it stops. On a stop signal it finishes or abandons its current step within a
stated time and exits, and no process it started outlives it. A supervisor
(systemd, launchd, a container runtime) stops the process; a person never hunts
for it by name.
*Why:* a forced shutdown of a loom worker leaves its agent running, because the
agent runs in its own process group and nothing signals it (brief 0033,
non-goals). The only remedy so far has been to force a shutdown by name, and on
2 Dec that ended every pi process on the desk.
*Source:* the Twelve-Factor App, IX; the owner ("loom shouldn't own the PIDs").
*Checked by:* a test that starts the program with a child that ignores the stop
signal, sends the stop signal, and asserts that no process from the tree remains
after the stated time. *Not yet checked.*

**runtime-agent-runs-in-container.** A run that executes a coding agent, or code
that no one has reviewed, runs in a container. The container sees the run's
worktree and the variables handed to the run, and nothing else: no home
directory of the desk, no auth file, no other repository. The run pins its image by
digest, and the desk and the server run the same image. Stopping the run stops
the container.
*Why:* this moves "a worker cannot use the owner's credentials" from a
preflight check (`loom worker check`, an instance check) to a boundary the
worker cannot cross (the files are not there). It also gives
`runtime-stop-stops-everything` to every run without code in loom. Loom's
deployment planned worker containers in its Rust era (`deploy/worker.Dockerfile`);
the TypeScript port replaced them with a per-run home and a macOS sandbox
profile (`var/worker.sb`).
*Source:* the Twelve-Factor App, X; the owner, 3 Dec; loom's
`test/checks-container` tests ("the image is pinned by digest", "nothing is
mounted").
*Checked by:* a test that runs a fake agent in the image and asserts that the
desk's home, `~/.pi`, and any other repository are absent, and that stopping the
run leaves no container. *Not yet checked.*

**The bad and the good**, from the flood: the bad asked every address on every network the box
was on, waited 3 s, and did it again for as long as nothing came (one turn every 24 s, 10 min of
CPU in 8 min). The good asks only the device's own address, only while it can be there, woken by
the event that says it might be, backing off 3 s, 6, 12, 24, 48, then every 60 s, and starting
again from 3 s when that event comes again. A test with a fake counted six knocks in 18 s where
the old code made 21, and failed the old code.

## 6. Standing decisions: the K- rules

The rule a session follows when no one has decided. The owner, Nov 7: "there should be basic
operating procedure for handling types for example. i should never have to answer that because
we should have a set of rules that cover literally any situation where it might be hard to make
a decision." Each rule closes a decision that sessions asked the owner more than once
([docs/06](docs/06-what-the-git-history-says.md), "What a rule could have decided"); kept by the
owner on Nov 8.

**decided-standard-types.** A value takes the field's standard type for its kind, and the project's design doc
names it once: a count is an unsigned integer sized to its stated bound; a measurement is a
32-bit float unless the design doc says 64; a time is a UTC
timestamp; text is UTF-8 with a stated largest size. "Nothing there" is a declared absence (the
language's option type; NaN only for floats where the field uses it), never a sentinel 0 or -1.
*Why:* sessions put one grid's cell type and no-data value to the owner three times. *Source:*
hennri question 18 (Oct 24), `4866e7b` (Nov 4), docs/26 (Nov 7). *Checked by:* a lint on
sentinel comparisons (`== -1`, `== 0` as "none"); review. *Not yet checked.*

**decided-boundary-validation-no-guessing.** The boundary refuses an input that is out of range, empty, or missing, with the
protocol's one error shape (`protocol-one-error-shape`); inside a part it takes the standard library's
behaviour; the code clamps or guesses nothing unless the design doc says so, and then the doc
says what a person sees. *Why:* a session put "what a position out of range gives" to the owner
as a choice. *Source:* hennri `c6fd67c`, `4866e7b`. *Checked by:* review; a contract test per
boundary for the three cases. *Not yet checked.*

**decided-standard-term-names.** A name in code, a scope, a lane id or a branch uses the field's standard term; docs
restate the owner's words in standard terms (`doc-restates-owner-in-standard-terms`) and never adopt them as a name; no person's name appears
anywhere in a repo but as a commit's author (`git-commit-author-name`). *Why:* 104 renames in one repo in one
day; "the whale's album" cost 41 files; a rename of "dream" changed 7 docs. *Source:* banty docs/18;
jaspers `271e76b`; hennri `ae5250a`, `f103705`. *Checked by:* GLOSSARY.md and a project's
glossary, by a blocked-term check over the tree. *Not yet checked.*

**decided-built-in-error-types.** A program uses its language's built-in error kinds (`py-2.4`, `rs-errors`); it makes a
new error type only when a caller would branch on it; across a boundary the protocol's one error
shape (`protocol-one-error-shape`, `http-one-error-shape`). The program shows a fault and never swallows it. *Why:* "what
should this raise" recurs in reviews. *Source:* the existing rules, gathered. *Checked by:* the
lint selection (`BLE`, `py-2.4`). *Not yet checked* for the branch test.

**decided-file-layout.** Source lives in one package named for the repo; a test lives in `tests/` at the
path of what it tests; a specification is `specs/NN-what-it-specifies.md` (WORKING.md,
`doc-specification-holds-only-behaviour`); a dated doc is `docs/NN-what-it-is.md`; a script is in `scripts/`; a test
record lives outside the tree (`decided-test-reports-outside-tree`). A new top-level folder is a design-doc change.
*Why:* sessions asked about file placement per repo, and record folders had three names. *Source:*
[docs/05](docs/05-are-the-rules-consistent.md) D6; [docs/06](docs/06-what-the-git-history-says.md),
section 7. *Checked by:* the project's standards test. *Not yet checked.*

**decided-test-reports-outside-tree.** A test run's record goes to a store outside the tree, named in the design doc,
or to one line in the merge commit; records are never committed as files. *Why:* 1,142 record
files in one tree; 211 record-only commits; 115,000 lines of XML in history. *Source:*
[docs/06](docs/06-what-the-git-history-says.md) (sections 1 and 7). *Checked by:* the server
refuses a `records/` or `test-runs/` path (proposal); the lint script. *Not yet checked.*

**decided-fix-carries-failing-test.** A `fix` commit carries the test that failed before it, in the same commit;
the hook refuses a fix with no test file in its diff unless its scope is `docs`. *Why:* 13
fixes in two days in a repo with no tests; 14 fixes with no test nearby. *Source:*
[docs/06](docs/06-what-the-git-history-says.md), section 2. *Checked by:* the setup repo's `githooks/fix-with-test.sh`, tested there and copied into every repo's
`.githooks/commit-msg` on 2026-11-08.

**decided-one-license.** The org has one license, all rights reserved, kept in one place: the setup repo's
`LICENSE`. A new repo copies it and asks nothing; the SPDX identifier is `LicenseRef-Proprietary`
(`git-spdx-license-identifier`). *Why:* the license came up for decision four times in three weeks. *Source:* the owner,
Nov 8 ("All rights reserved for now. Defining one place, of course"). *Checked by:* the
server's `git-license-and-conduct-files`; a test that the file equals setup's. *Not yet checked.*

**decided-utf8-lf-full-paths.** Every repo has `.gitattributes` with `* text=auto eol=lf`; files are UTF-8; the code
resolves a tool by its full path, never by the first match on PATH. *Why:* four repos each fixed
CRLF and PATH bugs on their own. *Source:* bandit `fada19f`, banty `ba4c9b5`, setup `4625e9e`,
`9c91bf4`. *Checked by:* the lint script checks the file exists. *Not yet checked.*

**decided-decision-recorded-once.** One file records a decision; every other place links to it and restates
nothing. *Why:* a session wrote one answer to six files in one repo, and three of the four
most-changed files in the org are those files. *Source:* hennri `68c2430`;
[docs/06](docs/06-what-the-git-history-says.md), section 3. *Checked by:* the rules-check
session's duplicate search. *Not yet checked.*

**decided-compose-existing-technology.** The org combines existing technology in new ways; it does not make new
technology. The project's own code is the glue. Anything common (interface controls and
gestures, threads, scheduling, networking, parsing, storage, dates, retries) comes from the
platform's framework or a widely used, maintained library. The session picks it: the
platform's own first, then the library most used for the job; the design doc lists it with what
it does for the project. Where no such library does the job, the design doc says so and why.
*Why:* a session wrote its own swipe handling and then asked
the owner whether it had swapped X and Y; a proven library settled that long ago. *Source:* the
owner, Nov 14. *Checked by:* review; the design doc's dependency list against the manifest.
*Not yet checked.*

The next four rules are the procedure that carries out `decided-compose-existing-technology` (the owner kept them,
Nov 20).

**decided-library-search-before-building.** A session looks for an existing library before it builds any part its design
doc names, and before it writes code for anything `decided-compose-existing-technology` calls common. It writes what it
found in the design doc's dependency list, "none fits" included. *Why:* the cheapest dependency
decision is the one made before code exists; the first question is whether something already
does the job. *Source:* OpenSSF, *Concise Guide for Evaluating Open Source Software* (2025),
"Consider Necessity"; Cox, "Our Software Dependency Problem" (2019); the owner, Nov 19 (asked
for this procedure) and Nov 20 (kept it). *Checked by:* review: every part in the design doc has a row in its
dependency list. *Not yet checked.*

**decided-library-search-order.** A session looks in this order: the platform and the frameworks the project
already uses; then the language's package registry (crates.io, npm, PyPI), ranked by use; then
the projects the design doc cites as sources. Among the libraries that pass `decided-library-acceptance-criteria`, it
picks the most used for the job, and says why when it picks another. *Why:* wide use is a
hedge against a maintainer leaving and means more of the bugs are already found; the platform's
own has the fewest moving parts. *Source:* `decided-compose-existing-technology`; Cox (2019), "Usage"; OpenSSF (2025),
"Adoption". *Checked by:* review of the dependency list's measures. *Not yet checked.*

**decided-library-acceptance-criteria.** A library passes with a permissive license, a release in the last 12 months, no
unfixed known vulnerability, nothing sent home, and the project's platforms; each is checked on
the day against the registry or the repo. The license lets the org ship it inside an
all-rights-reserved program (`decided-one-license`): MIT, Apache 2.0, BSD or the Unlicense pass, and a
copyleft license that would bind the org's code fails. A known vulnerability is one OSV lists for
the version used, through deps.dev. Nothing is sent home by default, or one setting stops it (the
spec's principle 6). The library runs on every platform the project's design names. One
maintainer alone, or a version that starts at 0 or says alpha or beta, is a warning written in
the row, not a failure. *Why:* each test is a published check for whether a dependency will
still be safe and supported; a warning is a risk to watch, not a reason to write the thing
anew. *Source:* Cox (2019), "Licensing", "Maintenance", "Security"; OpenSSF (2025), "License
Clarity", "Release Recency", "Vulnerability Status", "Maintainer Diversity", "Version
Stability"; OpenSSF Scorecard's "Maintained" and "Vulnerabilities" checks; the spec's principle
6. *Checked by:* review; a script over the registries could check 1 to 3. *Not yet checked.*

**decided-dependency-list-row.** The design doc's dependency list has one row per library: the part it serves,
what it does there, the version, the license, the last release, its use as measured, the day it
was checked, and any warning. A library that fails a test stays only with the reason written in
its row. A row older than 90 days is checked again by the weekly `rules-check` session. *Why:*
the list is how a reader sees what the project stands on, and a library's state changes after
the day it was picked. *Source:* `decided-compose-existing-technology` (the design doc lists it); Cox (2019),
"Dependencies"; OpenSSF Scorecard, whose "Maintained" check looks at the last 90 days.
*Checked by:* the list against the manifest; the row dates. *Not yet checked.*

**decided-work-item-is-one-branch.** A lane's branch carries its code, its tests and its doc together; a lane
closes with one merge and one record; code and docs of one lane never merge separately. *Why:*
docs merged to main while the code stayed on a branch; 23 branches in one repo, 35 in another.
*Source:* hennri `53ec13e`; [docs/06](docs/06-what-the-git-history-says.md), section 9 F.
*Checked by:* `work-item-file-checked-against-git`. *Not yet checked.*

**decided-done-means-ran-on-device.** A change the owner sees or touches is "built" only after it ran on the real
device, and that walkthrough becomes a test where a session can write one; before that the
change is "ready to try". *Why:* 6 tablet fixes in 22 hours and 6 Kindle fixes in 6 hours after
"done". *Source:* [docs/06](docs/06-what-the-git-history-says.md), section 2. *Checked by:* the
report names the device the change ran on (`screen-viewed-at-real-size-first`). *Not yet checked.*

**decided-risk-register.** A project's `DESIGN.md`, in its risks section (arc42, section 11), gives each
risk its likelihood (low, medium, high), its harm, and what the project does about it, or that it
does nothing yet. *Why:* a list of risks with no weight cannot be put in order. *Source:* ISO
31000; arc42, section 11; the owner, Nov 21. *Checked by:* the template, which creates the risks table; the project's standards test, over the
section's table. *Not yet checked.*

**decided-rfc3339-utc-time.** A time written as text is RFC 3339 in UTC with a `Z`, to the second unless the
design doc says finer. *Why:* `decided-standard-types` fixes a time's type and not its text, and two spellings of
one instant compare unequal. *Source:* RFC 3339; the owner, Nov 21. *Checked by:* a linter rule
over string literals and formats. *Not yet checked.*

**decided-nfc-normalise-before-signing.** Text that a program signs, hashes or compares as an identity is
normalised first (Unicode NFC), and its largest size is stated in bytes. *Why:* two spellings of
one name sign differently, and a signed log depends on one spelling. *Source:* Unicode Standard
Annex 15; RFC 8264 (PRECIS); the owner, Nov 21. *Checked by:* a contract test over every signing
port. *Not yet checked.*
