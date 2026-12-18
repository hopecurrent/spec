# The spec for building every project here

**Version 2026-12-17.** In force for every repo in the org. A repo says which version it
follows in its read-first file; where the repo's own docs say nothing, this spec decides, and
where a read-first file and the spec disagree, the spec decides unless the repo's design doc
writes the departure beside the rule.

It applies to every change, made, proposed or only thought about, by the owner, by a session,
or by a background process. Every session reads [SESSION.md](SESSION.md) first: what it owes
before its first edit, in under 200 lines. This page is the whole spec in short. The five files
below are the rules in full, and each rule here links to them by its id.

## The spec in one screen

- **Voice is the interface.** The owner does not type and does not make small clicks. The owner
  reaches every action and setting by voice; broad mouse strokes come second. The owner is never
  asked to run a command, edit a settings file or run a script: installing, settings and start at
  sign-in are each program's own work.
- **The platform's accessibility is the contract.** Every control tells the platform its name
  (containing its visible label), role, value and state, so Voice Access and Narrator can use
  it. Every program follows the platform's guidelines at their current version, each checked
  within 90 days.
- **What to build is the owner's; how to build is the session's.** The standing decisions
  (`decided-`) settle types, defaults, names, placement, records, license, line endings, so a
  session never asks them.
- **Anything large goes in a dated doc** in the project's `docs/`.
  Nothing goes in a session's memory: decisions go in the docs, once, and everything else links.
- **A doc names its audience** and uses the field's
  standard terms in whole sentences. The org's words have one meaning each
  ([GLOSSARY.md](GLOSSARY.md)). A doc is not finished until someone who did not write it has
  restated what it says.
- **A specification says what one thing is and does, and holds nothing else.** It lives in a
  repo's `specs/`, with no status, no date in its title, no history, no reasons, and no
  questions; those go in a dated doc in `docs/` (`doc-specification-holds-only-behaviour`, `doc-dated-record-per-study`).
- **Every question to the owner has its own numbered choices**, in the text; the yes for the
  next step is also always the one question in the small box under the report; a session may
  use the program's own question card, not one it draws itself. A session never asks the owner
  to troubleshoot. Inside approved work, a session goes on to the next step without asking.
- **A rule that must hold every time is a check**, a hook or the server's refusal, never only
  prose.
- **The work in progress lives in the source.** Every repo keeps its lanes in `LANES.md`,
  checked against what git says is open; a lane's branch carries its code, tests, and doc
  together; the picture of the org's open lanes comes from those files.
- **Every part names its pattern**, from a standard source. If you cannot name the pattern,
  stop and find it.
- **A seam only where a dependency is volatile**, never at a stable one. One root makes
  the parts; a part takes its ports and makes nothing; every port has a fake; a unit test
  tests one unit; every piece exists once.
- **Depend on contracts, not on parts.** One writer for every piece of shared state, written
  atomically. Fail visible, recover by restart. Only documented protocols.
- **Every loop backs off, asks again only after an answer, states its bounds and its rate, and
  touches only what is the system's own.** Nothing runs unattended without a done condition, a
  check, a cap and a person who approves the merge.
- **The code follows Google's style guide for its language**; one lint script enforces it.
- **Every part follows HTTP's rules; REST is a choice**, said, and justified.
- **A command line is a protocol.** A result goes to standard output and messages to
  standard error; the exit status says what happened; a program reads JSON; flags over
  positional arguments; every action has a subcommand; no prompt without a terminal; no secret
  in an argument (the `command-line-` rules).
- **If it worked, there is a record** from a test that ran itself, kept outside the tree. No
  record, nobody knows.
- **A test makes one claim and knows its answer.** Every case starts fresh; one suite runs
  against every implementation; the slow tests carry a mark and run at release; the session
  making a change may not edit the tests that cover it; a mutation score, not coverage, says
  whether the tests are good; a fresh session that ran the program declares it done.
- **A fix carries its failing test**, and a commit
  subject is `type(scope): description`; every code file carries `SPDX-License-Identifier:`.
  Every commit builds and passes its linters and its own tests by itself.
  Merging waits for the owner's OK; a cloud session pushes its branch before it
  ends.
- **Before an action with an account**, the `account-` rules: only the owner's words start one, say
  it first, never type or show a secret, write it down, every app behind the sign-in.
- **Before a screen the owner looks at**, the `screen-` rules: no echo of what was just chosen, every
  element earns its space, one screen, which the session views at its real size before the owner
  does.

## The files

| file | what it holds |
|---|---|
| [SESSION.md](SESSION.md) | what every session reads first, generated from the rules: where they are, what a session owes before the first edit, the report shape |
| [WORKING.md](WORKING.md) | how the org works: the owner and a session, words, docs, the loops, what the work stands on, tests and their records, commits and the git server, actions with an account |
| [DESIGN.md](DESIGN.md) | how to build a system: eleven principles, the named pattern behind every part and the catalogue of patterns in use, anyone a program serves, how a screen looks |
| [CODE-STANDARDS.md](CODE-STANDARDS.md) | Google's style guides by language and the tools that hold them, the Python and Rust rules that shape interfaces, the ruff selection, the runtime rules, the standing decisions |
| [PROTOCOLS.md](PROTOCOLS.md) | how parts talk: designing a protocol, changing one, HTTP's rules and REST, the kinds of check, secrets, a command line |
| [INTERFACE.md](INTERFACE.md) | how the owner uses a program: voice first, broad strokes, the platform's accessibility, the platform guidelines with the day each was last checked |
| [GLOSSARY.md](GLOSSARY.md) | the org's words, one meaning each, and the retired senses a check refuses |
| [CHANGES.md](CHANGES.md) | one entry per version: what changed and why |
| `docs/` | the spec's own studies, reviews and records, dated and numbered; [docs/08](docs/08-things-that-bite.md) is the how-to for these machines |

Read the five rule files in the order of the table the first time.

## Every rule, in one line

Each id is stable, so a check or a review can name it. `tools/rules.py` writes this
list from the rules in the files; `tests/test_spec.py` fails when the list is older
than the rules. Each line is a rule's first sentence; the file named holds the rule,
its reason, its source, and its check.

**What reaches the owner, and what a session decides alone** (WORKING.md, section 1).

| id | rule |
|---|---|
| `owner-not-asked-inside-approved-task` | A session goes on to its next step without asking while that step stays inside the task the owner approved |
| `owner-long-run-queues-questions` | In a lane its repo's read-first file marks as a long run, a session works until the lane's goal holds and the full check passes, or until every step left waits on the owner |
| `owner-reproduce-before-asking` | When someone says something broke, the session does it as a person does, on the dev site or the kit, before asking; it asks only what no test can tell |
| `owner-goal-and-deadline-are-the-plan` | When the owner names a goal and a deadline, the plan is those things and nothing else |
| `owner-decisions-in-docs-not-session-memory` | Nothing goes in a session's memory |
| `owner-no-regression` | Not regressing means the linters are clean, every test passes in the full run, and nothing that worked stops working; when something does, the session stops, then names what stopped working |
| `owner-model-agnostic` | "A session" is whatever runs the work, any maker's model; nothing in the spec or in a repo's read-first file targets one |
| `owner-answers-by-number-or-button` | The owner can answer every question in a report by saying a number or clicking a button |
| `owner-never-troubleshoots` | A session never asks the owner to troubleshoot |

**Words and docs** (WORKING.md, sections 2 and 3).

| id | rule |
|---|---|
| `doc-restates-owner-in-standard-terms` | A rule, a design doc, a summary and a dated doc state each of the owner's decisions in the field's standard terms, restated from the owner's words, not quoted |
| `doc-gender-neutral-pronouns` | No gendered pronoun for anyone unless the owner set it |
| `doc-controlled-vocabulary` | One word for one idea |
| `doc-normalized-term-list` | A word that names something in the project is never used in another sense anywhere the owner reads |
| `doc-standard-terminology` | Where the field has a standard term, a doc uses it, in its usual meaning |
| `doc-plain-language` | A doc uses plain language, so its reader finds what they need, understands it the first time, and can use it |
| `doc-positive-statements` | A doc states what is true and what to do, in positive terms where it can, in plain words, and without a verdict or a clever turn of phrase |
| `doc-explainer-and-arc42` | A project's design for one use case is a W3C explainer, and its design for the whole system is its `DESIGN.md`, in arc42's sections and a technical style |
| `doc-arc42-questions-before-design-change` | Before a session changes a system's design, it answers arc42's questions for the change in the project's `DESIGN.md`: which constraint applies (section 2); what crosses the system's edge (3); which part holds the change and what that part is responsible for (5); how the parts run together in the scenario the change serves (6); where it runs (7); what the session decided and which options it rejected (9); which quality goal the change serves and the scenario that tests it (10); and what risk it adds (11) |
| `doc-claims-are-whole-sentences` | A claim is a whole sentence, with an actor, a verb, and the thing it acts on |
| `doc-pronoun-has-antecedent` | A pronoun or a label such as *it* or *the first way* refers to something named in the same or the previous sentence |
| `doc-subject-near-verb` | The subject and its verb stay close together |
| `doc-parallel-items-as-list` | Parallel items go in a real list, with each item a whole sentence |
| `doc-rule-form-do-x-because-y` | A rule takes the form "do X" or "do X, because Y" |
| `doc-dated-record-per-study` | A study, a plan, a review, a design, or an account of work done is its own dated doc, `docs/NN-what-it-is.md`, titled with its kind and day ("review, Oct 30, 2026") |
| `doc-single-source-of-truth` | One place holds the decisions, the parked items, and the work in progress: the project's design doc for decisions, `LANES.md` for the work in progress, and the docs for the rest |
| `doc-newer-supersedes-and-says-so` | Where two docs disagree, the newer one says so at its top, and the project's current place is current over any dated doc |
| `doc-measured-claims-with-date` | A doc measures each claim about a header, a time, a count, or a rate, and writes it with the number and the date; a claim made by reading alone says so |
| `doc-states-audience` | A doc says near its top who its audience is and what they can do after reading it |
| `doc-kind-fixes-sections` | A doc is one kind from the table below and has that kind's sections, in order |
| `doc-specification-holds-only-behaviour` | A specification says what one thing is and does, and holds nothing else |
| `doc-requirement-has-stable-id` | In a specification or a rule, each requirement stands alone and has a stable id |
| `doc-requirement-well-formed` | A requirement in a specification, a rule or an issue a session will build is unambiguous, complete, singular and verifiable |
| `doc-requirement-ears-patterns` | A requirement in a specification or an issue a session will build takes one of the five EARS patterns, with a BCP 14 keyword where EARS writes "shall" |
| `doc-requirement-weak-phrases` | A requirement leaves out weak phrases, options and incompletes, and states the measure, the choice or the missing part in their place |
| `doc-security-claim-names-attacker` | A doc that makes a security claim names the attacker first |
| `doc-architecture-decision-record` | A decision study lists the options considered, gives the reason for each one it rejected, and keeps numbered issues that each carry the mark OPEN or RESOLVED |
| `doc-gherkin-scenarios` | The made-up situations a program is tested against (an allowed action, one to ask about, one never allowed, someone talking the program round) are written once, as scenarios in Gherkin's shape (given, when, then) |

**The loops and what the work stands on** (WORKING.md, sections 4 and 5).

| id | rule |
|---|---|
| `maintain-check-runs-first` | The maintain check runs first |
| `maintain-single-check-command` | One command is the whole maintain check |

**Lanes** (WORKING.md, section 4).

| id | rule |
|---|---|
| `work-item-file-in-repo` | Every repo keeps a file at its root, `LANES.md`, with one table, a row for each lane: its id, what it covers, who works it (`owner`, a question to answer; `session`, code or docs), its state (`open`, `waiting`, `in progress`, `done`), the lanes it waits on, its branch while in progress, and the doc that says more |
| `work-item-file-checked-against-git` | A check holds each lanes file to what is really open: every state is one of the four; a lane in `waiting` names at least one lane, and every lane it names is in the file; a session's lane in progress names a branch git has; a lane in progress names every branch not merged into `main`; no two lanes share an id |

**Tests and their records** (WORKING.md, section 6).

| id | rule |
|---|---|
| `test-run-writes-junit-report` | Every test run leaves a record of when it ran, which machine, which commit and whether the tree had changes not committed, each test's result and the number it measured |
| `test-reports-automated-only` | Every record comes from an automatic process |
| `test-end-to-end-not-proxy` | A test checks what the person does, not a stand-in |
| `test-reports-name-device-by-role` | Records name devices by their part ("the tablet"), never by hardware address, and never a person's own device |
| `test-checks-one-behaviour` | A test checks one thing the owner or a person would name |
| `test-contract-suite-every-implementation` | One suite runs against every implementation of a part: the fake and the real one, the CPU and the GPU, each language's side of a protocol |
| `test-end-to-end-marked-release-only` | A test that runs a whole program as a person runs it (a browser, the device, a watch run for real) carries the release-test mark and runs at release, not at merge; a test finds one left unmarked |
| `test-data-builder` | Test data comes from a builder that fills in every default and takes overrides for what the test is about (`ctx({commits: [...]}, rules)`; `chat("alpha", answer="Done.")`) |
| `test-mutation-score` | A mutation score over a change's changed lines measures its test quality; a score below the repo's stated threshold fails the check |
| `test-property-based-and-fuzz` | A protocol boundary with stated sizes (PROTOCOLS.md, `protocol-bounded-sizes`) and a signed or hashed record each get a property-based test or a fuzzer: random inputs against the stated properties, a short run at merge and a long run at release |
| `test-independent-session-declares-done` | A fresh session that runs the program and the checks declares "Done" and reports the command and its output |
| `test-lint-at-commit-full-run-at-merge` | A commit runs the linters and nothing else (the pre-commit hook) |
| `test-one-command-every-machine` | The full run is one command, the same on every machine |

**Commits and the git server** (WORKING.md, section 7).

| id | rule |
|---|---|
| `git-conventional-commit-subject` | A commit subject matches the server's pattern `^(feat|fix|docs|chore|refactor|test|ci|build|perf|style)(\([a-z0-9-]+\))?!?: [a-z].+`: a type, an optional one-word scope, an optional `!`, a description that starts with a lowercase letter; 10 to 1024 characters |
| `git-hooks-path-set` | Each clone turns its hooks on once (`git config core.hooksPath .githooks`) |
| `git-every-commit-builds` | Every commit on a branch builds, passes the linters, and passes the tests of the code it changes, by itself, on each system its parent commit built on |
| `git-change-one-purpose-reviewable` | A change proposed for `main` has one purpose, which its title says in one sentence, and is small enough for one person to read all of it in one sitting (*proposal*) |
| `git-spdx-license-identifier` | Every code file (`.py`, `.js`, `.ts`, `.go`, `.rs`) carries `SPDX-License-Identifier:` in its first 2000 characters, built files included; the identifier is the org's (`decided-one-license`) |
| `git-no-cloud-key-pattern` | Nothing shaped like a cloud key (`AKIA` and sixteen capitals, even Amazon's documented example) goes into a commit; a test that needs one writes it in two halves joined with `+` |
| `git-license-and-conduct-files` | Every repo has `LICENSE` and `CODE_OF_CONDUCT.md` at its root on `main`, copied from the setup repo before the first push |
| `git-protected-branches` | The server protects `main` and `release`: no force push, no delete |
| `git-file-size-limit` | No single file over 5 MB |
| `git-commit-author-name` | Commits carry an author name |
| `git-credential-helper` | The org's installer points git's global config at `org-credential` for the worker's host, so every clone of a worker repo uses it, whatever command made the clone |
| `git-push-only-own-branch` | A session pushes only the branch its lane names |
| `git-encrypted-remote-force-push` | An encrypted remote (git-remote-gcrypt) has no server side, so every push is in effect forced |
| `git-install-from-build-artifact` | A build machine builds a release and the install copies it to the device; an install is never a checkout |
| `git-lock-file-committed` | Every repo with third-party dependencies commits its lock file, and the build installs from it and from nothing else |
| `git-code-signed-release` | A build machine signs each release it builds, and the install refuses a build whose signature does not match (`git-install-from-build-artifact`) |
| `git-sbom` | A build writes the list of what it contains, every dependency with its version and license, in the SPDX or CycloneDX form, beside the release |
| `git-security-policy-file` | Every repo that ships a program has a `SECURITY.md` at its root |

**Actions with an account** (WORKING.md, section 9).

| id | rule |
|---|---|
| `account-no-secret-in-output` | No token, key, password, or one-time code goes into the chat, a file, a log, or a commit |
| `account-change-verified-applied` | After a change, the session looks as a person would (opens the page) and says what it saw; if the change did not take, it says so |
| `account-change-recorded-in-doc` | Every account change goes into the repo's dated doc: the day, the owner's words, what was there before and what is there now |
| `account-no-personal-names` | Nothing entered into an online account or sent to the web carries anybody's personal name: not a policy, a key, a page, a file, a list, a form, a message, nor a comment inside a page |

**Patterns, dependencies, and what a design doc holds** (DESIGN.md, sections 2, 3, 5 and 7).

| id | rule |
|---|---|
| `design-named-pattern-per-part` | Every part follows a pattern a working engineer would name, from a standard source |
| `design-pattern-table` | A project's `DESIGN.md` has a table of every part: part, pattern, source, and *departs*, where the code is not yet what the pattern asks, said plainly |
| `design-timeout-circuit-breaker-idempotency-key` | Every call over a network from a device that may be on a weak link has a Timeout and a Circuit Breaker, and every action that must not happen twice after a lost reply carries an Idempotency Key |
| `design-port-for-volatile-dependency` | A part reaches anything volatile (I/O, a file, the clock, random, a device, the GPU, a process, a vendor, another part's state) only through a port handed to it |
| `design-no-port-for-stable-dependency` | No port for a value type, a pure function, or the standard library |
| `design-one-composition-root` | One Composition Root per program |
| `design-constructor-injection-only` | A constructor takes what it needs and assigns it |
| `design-law-of-demeter` | A part uses what its caller hands it, not what that reaches |
| `design-fake-and-contract-test-per-port` | Every port has a fake beside it, owned with it, that logs every request it gets; the fake and every real adapter pass one contract test (WORKING.md, test-contract-suite-every-implementation) |
| `design-unit-test-imports-one-unit` | A unit test imports the unit, the fakes of its ports, and the standard library; nothing else |
| `design-no-duplicate-code` | No duplicated block over a stated size anywhere in the tree, across languages |
| `design-shared-schema-in-one-file` | The shapes that cross a boundary live in one file that both sides read |
| `design-ports-table` | The project's `DESIGN.md` lists every port, who depends on it, the adapters that plug in today with the fake among them, and the reason for the port's shape: a generic or a trait object, decided per port, with the reason docked beside it and looked at again when the port changes (the owner, Nov 4: "per port ... it needs to be reasoned out, and the important part is that as things change, we know that we should look at that reason again") |
| `design-stride-threat-model` | A project that makes a security or privacy claim keeps a threat model in its `DESIGN.md`: the attackers, by name and by what each can do; each part and port with the threats against it, by STRIDE's six kinds (spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege); and for each threat what stops it, or that nothing does yet |
| `design-quality-goal-iso-25010-checked` | Every quality goal in a project's `DESIGN.md` (arc42, section 10) names its characteristic in ISO/IEC 25010 and the check that shows it holds; a check that needs the real device carries the release-test mark (`test-end-to-end-marked-release-only`) |
| `design-requirement-traceability` | Every constraint with an id in a project's `DESIGN.md` names the test that verifies it, or says *not yet checked* |

**Anyone a program serves** (DESIGN.md, section 4).

| id | rule |
|---|---|
| `user-review-against-four-principles` | Review checks anything a person uses against four principles |
| `user-no-social-proof-nudges` | No order, size, highlight, pre-selection, pre-check, or suggestion comes from what other people chose |
| `user-screen-stable-and-predictable` | Nothing hides and then appears, nothing animates in, nothing changes because someone lingered or came back; the same screen looks the same every time |
| `user-free-to-leave` | Walking away mid-way is a normal exit: no prompt, no penalty, no record |
| `user-fewer-words` | Before adding a string, try a picture, a number, a mark, or nothing |
| `user-one-tap-controls` | Every control a person touches is one tap |
| `user-copy-is-owners-words` | The copy is the owner's exact words |
| `user-no-identifying-data-kept` | A program keeps nothing that tells one person or one device from another: no name, MAC address, IP address, device name, user agent, or per-person counter in any file or log |
| `user-error-says-what-why-and-next` | Tell a person what happened, why, and what happens next or what to do, in plain words |
| `user-error-one-message-per-cause` | Give each cause the program can tell apart its own message |
| `user-error-in-text-not-colour-alone` | Say a failure in text |
| `user-error-beside-its-source` | Show a failure on the thing it concerns: the card, the field, the row |
| `user-error-interrupts-only-when-blocked` | Show a failure in place and let the person go on |
| `user-error-announced-without-moving-focus` | Put a failure in a region the platform announces (on the web, `role="alert"`; `role="status"` for progress), which is in the page before the message arrives, and leave the focus where it was |
| `user-error-stays-until-resolved` | Keep a failure in view until it is resolved or the person sends it away |
| `user-error-no-blame-no-filler` | Say a failure without blame and without filler: no "invalid", no "oops", no "please", no apology for a small thing, no joke |
| `user-error-repaired-before-reported` | Repair or try again before reporting, and prevent the failure where the program can |
| `user-error-detail-behind-one-disclosure` | Put the system's own message, a code, and the last lines of a log behind one labelled control, closed at first, which the person opens |
| `user-error-unique-code-and-translated-message` | Give every error a code of its own, and write its message in every language the program speaks |
| `user-error-keeps-the-persons-work` | Keep what the person wrote and chose when something fails |
| `user-error-at-start-shown-in-the-window` | A program that cannot start opens its window and says so there, with the reason, and keeps trying |

**How a screen looks** (DESIGN.md, section 4).

| id | rule |
|---|---|
| `screen-no-echo-of-choice` | No text repeats what the owner just chose |
| `screen-every-element-serves-purpose` | Every element serves what the owner came to the screen for, now |
| `screen-each-fact-once` | Each fact appears once on a screen |
| `screen-no-redundant-labels` | A screen leaves out a label that only says what the content plainly is ("Weather" on top of a temperature and a sky), unless the content would be unclear without it |
| `screen-short-labels` | A label is as short as it can be while still naming the thing |
| `screen-dashboard-fits-one-screen` | A home screen or a dashboard fits on one screen: no scrolling and no pages |
| `screen-glanceable-tiles` | A tile shows a value and one or two words, so it reads at a glance |
| `screen-content-first` | The owner's content takes the space; bars, frames, and decoration take as little as they can |
| `screen-reduced-motion` | Motion follows the platform's reduced-motion setting (INTERFACE.md, `accessibility-follows-system-settings`), and nothing moves for its own sake |
| `screen-viewed-at-real-size-first` | The session looks at every screen at its real size before the owner sees it: on the device, in an emulator, or in a screenshot |

**The style guides and what holds them** (CODE-STANDARDS.md, section 1).

| id | rule |
|---|---|
| `style-google-guide` | The code follows Google's style guide for its language |
| `style-maker-guide-fallback` | A language Google has no guide for uses its maker's guide and its maker's analyzer, and says so (PowerShell: PSScriptAnalyzer, Microsoft's rules; Beep Do's `lint.sh`) |
| `style-one-lint-script` | One lint script per project (`lint.sh`) runs every linter; `--fix` lets the formatters rewrite what they own, then checks |
| `style-linter-self-test` | A test keeps each linter honest by running it on a bad example (a fault the code once had) and a good one, and fails if the linter misses the first or flags the second |
| `style-clone-detector` | A clone detector runs in `lint.sh` with a stated threshold, over every language in the tree (DESIGN.md, `design-no-duplicate-code`); which tool is open, jscpd the candidate |
| `style-finding-names-rule-id` | A finding names its rule with file, line and rule id (`py-2.4`, `runtime-exponential-backoff`), in a form a program can read, so an automated change can act on it |
| `style-suppression-needs-reason` | Switching a check off in one place needs a written reason beside it (`# noqa: <rule> - <why>`) |
| `style-free-offline-tools` | The tools are free and work offline once installed |

**Python, by the Google guide's section** (CODE-STANDARDS.md, section 2).

| id | rule |
|---|---|
| `py-2.2` | import packages and modules, not single names; full package paths, no relative imports |
| `py-2.4` | use the built-in exceptions where they fit; a new one ends in `Error`; no bare `except:` and no `except Exception` that hides a fault; keep `try` small; no `assert` for checking arguments |
| `py-2.5` | no mutable global state; if the code cannot do without it, keep it private, and reach it through functions |
| `py-2.6` | nest a function only to close over a local value; don't nest to hide |
| `py-2.13` | properties only for cheap, unsurprising work |
| `py-2.17` | no `staticmethod`; a module-level function instead |
| `py-2.19` | no power features: metaclasses, import hacks, bytecode |
| `py-2.21` | type annotations on every public function |
| `py-3.19` | type annotations on every public function |
| `py-3.8.3` | a public function's docstring says how to call it and what it means, not how it works; `Args:`, `Returns:`, `Raises:` |
| `py-3.15` | no getters and setters that only get and set |
| `py-3.16` | naming, using the project glossary's words |
| `py-3.18` | prefer small, focused functions |

**Rust** (CODE-STANDARDS.md, section 4).

| id | rule |
|---|---|
| `rs-api` | library code follows the API Guidelines; application code treats them as a strong recommendation and does not generalize early |
| `rs-inputs` | take the most flexible borrowed type (`&[T]`, not `&Vec<T>`; `&str`, not `&String`) |
| `rs-enum-not-bool` | an `enum`, not a `bool`, when the argument's meaning is unclear |
| `rs-newtypes` | a new type, not an alias, when two values mean different things |
| `rs-traits` | a trait only for generic code, `impl Trait` / `dyn Trait`, or an extension; otherwise plain methods; provide the standard traits |
| `rs-errors` | `Option` for simple failures, `Result` when the caller needs to recover, `panic!` for bugs and broken invariants; `expect` over `unwrap` |
| `rs-non-exhaustive` | `#[non_exhaustive]` on public enums and structs that cross a boundary |
| `rs-must-use` | `#[must_use]` where ignoring the result is a mistake |
| `rs-no-macros` | prefer functions, types, and traits to macros |
| `rs-modules` | small crates; a non-leaf module only declares and re-exports; no glob imports |

**Runtime, every loop on every machine** (CODE-STANDARDS.md, section 5).

| id | rule |
|---|---|
| `runtime-exponential-backoff` | A retry that keeps failing waits longer each time: double the wait, up to a stated cap, and start again from the first wait when something changes |
| `runtime-events-over-polling` | When something can say that a thing changed, wait for it instead of asking again and again; poll only what cannot tell you, and say why in a comment |
| `runtime-talks-only-to-own-systems` | A part talks only to what is the system's own: its devices, its files, its services |
| `runtime-stated-loop-rate` | Every loop that touches a network, a device, the disk or the CPU says in a comment how often it runs and what one turn costs, and a test measures it where a fake makes that possible |
| `runtime-one-request-in-flight` | A page or loop that asks something asks again only after the last answer came, never on a fixed clock regardless (`setInterval` keeps firing when the other side is slow, and the questions pile up) |
| `runtime-bounded-resources` | Every queue, list, cache, thread count and retry has a stated largest size |
| `runtime-measured-claims` | A claim about time, CPU, packets, or power comes from a measurement on the target and carries the number and the date |
| `runtime-rule-becomes-check` | A rule that must hold every time is a hook, a refusal in the server, a linter, or a check; a prompt file holds only what may bend |
| `runtime-unattended-run-conditions` | A session runs unattended only with every one of these: a stated done condition, a check it can run itself, a worktree and a branch that it alone may change, a cap on turns and on spend, an issue the owner approved before the run, a gate that lands only a merged tree that passed the checks, and its first runs watched |
| `runtime-state-outside-source-tree` | A program keeps its state (databases, logs, keys, caches, clones, worktrees) under one root that an environment variable names |
| `runtime-config-from-environment` | Every value that differs between deploys comes from an environment variable or from a settings file that a variable names: a path, an address, a model, a key's location |
| `runtime-stop-stops-everything` | A process that starts others stops them when it stops |
| `runtime-agent-runs-in-container` | A run that executes a coding agent, or code that no one has reviewed, runs in a container |

**Standing decisions** (CODE-STANDARDS.md, section 6).

| id | rule |
|---|---|
| `decided-standard-types` | A value takes the field's standard type for its kind, and the project's design doc names it once: a count is an unsigned integer sized to its stated bound; a measurement is a 32-bit float unless the design doc says 64; a time is a UTC timestamp; text is UTF-8 with a stated largest size |
| `decided-boundary-validation-no-guessing` | The boundary refuses an input that is out of range, empty, or missing, with the protocol's one error shape (`protocol-one-error-shape`); inside a part it takes the standard library's behaviour; the code clamps or guesses nothing unless the design doc says so, and then the doc says what a person sees |
| `decided-standard-term-names` | A name in code, a scope, a lane id or a branch uses the field's standard term; docs restate the owner's words in standard terms (`doc-restates-owner-in-standard-terms`) and never adopt them as a name; no person's name appears anywhere in a repo but as a commit's author (`git-commit-author-name`) |
| `decided-built-in-error-types` | A program uses its language's built-in error kinds (`py-2.4`, `rs-errors`); it makes a new error type only when a caller would branch on it; across a boundary the protocol's one error shape (`protocol-one-error-shape`, `http-one-error-shape`) |
| `decided-file-layout` | Source lives in one package named for the repo; a test lives in `tests/` at the path of what it tests; a specification is `specs/NN-what-it-specifies.md` (WORKING.md, `doc-specification-holds-only-behaviour`); a dated doc is `docs/NN-what-it-is.md`; a script is in `scripts/`; a test record lives outside the tree (`decided-test-reports-outside-tree`) |
| `decided-test-reports-outside-tree` | A test run's record goes to a store outside the tree, named in the design doc, or to one line in the merge commit; records are never committed as files |
| `decided-fix-carries-failing-test` | A `fix` commit carries the test that failed before it, in the same commit; the hook refuses a fix with no test file in its diff unless its scope is `docs` |
| `decided-one-license` | The org has one license, all rights reserved, kept in one place: the setup repo's `LICENSE` |
| `decided-utf8-lf-full-paths` | Every repo has `.gitattributes` with `* text=auto eol=lf`; files are UTF-8; the code resolves a tool by its full path, never by the first match on PATH |
| `decided-decision-recorded-once` | One file records a decision; every other place links to it and restates nothing |
| `decided-compose-existing-technology` | The org combines existing technology in new ways; it does not make new technology |
| `decided-library-search-before-building` | A session looks for an existing library before it builds any part its design doc names, and before it writes code for anything `decided-compose-existing-technology` calls common |
| `decided-library-search-order` | A session looks in this order: the platform and the frameworks the project already uses; then the language's package registry (crates.io, npm, PyPI), ranked by use; then the projects the design doc cites as sources |
| `decided-library-acceptance-criteria` | A library passes with a permissive license, a release in the last 12 months, no unfixed known vulnerability, nothing sent home, and the project's platforms; each is checked on the day against the registry or the repo |
| `decided-dependency-list-row` | The design doc's dependency list has one row per library: the part it serves, what it does there, the version, the license, the last release, its use as measured, the day it was checked, and any warning |
| `decided-work-item-is-one-branch` | A lane's branch carries its code, its tests and its doc together; a lane closes with one merge and one record; code and docs of one lane never merge separately |
| `decided-done-means-ran-on-device` | A change the owner sees or touches is "built" only after it ran on the real device, and that walkthrough becomes a test where a session can write one; before that the change is "ready to try" |
| `decided-risk-register` | A project's `DESIGN.md`, in its risks section (arc42, section 11), gives each risk its likelihood (low, medium, high), its harm, and what the project does about it, or that it does nothing yet |
| `decided-rfc3339-utc-time` | A time written as text is RFC 3339 in UTC with a `Z`, to the second unless the design doc says finer |
| `decided-nfc-normalise-before-signing` | Text that a program signs, hashes or compares as an identity is normalised first (Unicode NFC), and its largest size is stated in bytes |

**Protocol design** (PROTOCOLS.md, section 2).

| id | rule |
|---|---|
| `protocol-message-passing-not-method-calls` | Design a protocol like a network protocol, not like an object's methods: what crosses, how often, in what order, and what happens while the other side is slow |
| `protocol-schema-first` | Write down what crosses before what each side does with it: the messages and their parts first, then the requests |
| `protocol-bounded-sizes` | Every list and every text in a message has a stated largest size |
| `protocol-coarse-grained-messages` | Each crossing carries a lot, so crossings are few |
| `protocol-asynchronous-messages` | A side sends and carries on |
| `protocol-enum-not-boolean` | Where a value has two states today and could have more, use a named set of states, not true/false |
| `protocol-one-error-shape` | A protocol has one kind of error, a named set of what can go wrong, sent as a message like any other, in one shape |
| `protocol-minimal-shared-state` | Keep as little as possible that both sides must keep in step |
| `protocol-no-unimplemented-messages` | Do not declare a message no side handles yet: it looks like a promise and no test can reach it |
| `protocol-states-roles-and-trust` | Each protocol says which side sends what, which side answers, and what each side trusts the other about |
| `protocol-single-authority` | One side alone decides anything that matters (what to allow, how much, which one); the other side asks and hears the answer |

**Changing a protocol** (PROTOCOLS.md, section 3).

| id | rule |
|---|---|
| `compatibility-deprecation-lifecycle` | A part of a protocol (a message, a field, a value) goes through steps: added, deprecated, removed, deleted |
| `compatibility-definition-and-code-change-together` | A protocol's definition and the code that implements it change in the same change, never one ahead of the other |
| `compatibility-open-forms-tolerant-reader` | Prefer the open forms (a set of values that can grow, a record that can gain fields, readers that accept fields they do not know) |
| `compatibility-no-delete-before-deprecation-ends` | Deleting a part before its deprecation has run its course fails the compatibility check; a change that needs one is a proposal for the owner |
| `compatibility-experimental-mark` | A session can mark a protocol experimental: it changes freely, and the compatibility check skips it until a session marks it stable |

**HTTP** (PROTOCOLS.md, section 4).

| id | rule |
|---|---|
| `http-head-matches-get` | HEAD works wherever GET does and gives the same headers with no body |
| `http-get-head-safe` | GET and HEAD change nothing the client asked to change |
| `http-put-delete-idempotent` | PUT and DELETE are idempotent, so sending one twice leaves the same state |
| `http-status-codes-meaningful` | The status code means what it says |
| `http-one-error-shape` | Under an API, every error has one shape (JSON, `{"error": "..."}`), the 404 for an unknown path included |
| `http-departs-from-problem-details` | The org's one error shape is `{"error": "..."}` (`http-one-error-shape`), a departure from RFC 9457's problem details |
| `http-content-type-and-length` | `Content-Type` and `Content-Length` on every answer |
| `http-etag-last-modified` | A file the server sends gets a validator: `ETag` (a weak `W/"<size>-<mtime>"` from the file's own stat is enough) and `Last-Modified`, and a conditional GET that matches gets 304 |
| `http-cache-control-per-kind` | Cache headers fit each kind of thing, with `no-store` (or short) for what changes and a long cache life for what never changes |
| `http-proxy-passes-validators` | A proxy, a worker or a gateway in front of a store passes the store's validators, HEAD, and ranges through |
| `http-capability-in-fragment-or-header` | A secret that is a capability lives where neither a send nor a log carries it: a key in the URL's fragment (`/g#<key>`), which a browser never sends, or a token in a header (`X-Token`) for changes |

**Secrets** (PROTOCOLS.md, section 6).

| id | rule |
|---|---|
| `secret-separate-credentials-test-and-operation` | Testing and maintenance use a credential set wholly separate from operation's |

**A command line** (PROTOCOLS.md, section 7).

| id | rule |
|---|---|
| `command-line-output-to-stdout-messages-to-stderr` | A command prints its result on standard output, and everything else on standard error: an error, a warning, a line of progress |
| `command-line-exit-status-says-what-happened` | A command exits 0 when it succeeded and non-zero when it failed, and its help states each non-zero status it uses and the failure that status means |
| `command-line-machine-output-is-json` | Output a program reads is JSON |
| `command-line-flags-over-arguments` | A command takes at most one kind of positional argument, the thing it acts on, and takes everything else as a named flag |
| `command-line-standard-flag-names` | Every flag has a full-length name, and a flag that does what a standard flag does takes the standard name: `--help`, `--version`, `--json`, `--output`, `--quiet`, `--force`, `--dry-run`, `--no-input` |
| `command-line-dash-means-standard-input` | Where a flag or an argument names a file to read, the name `-` means standard input, and where it names a file to write, `-` means standard output |
| `command-line-subcommands-in-one-order` | A program's subcommands follow one order, a verb alone, or a noun and then a verb, and never a mix; the same flag has the same name and the same meaning in every subcommand; no two subcommands have names a caller could take for each other |
| `command-line-no-catch-all-subcommand` | Every action of a program that has subcommands has a subcommand of its own, and the program never takes a first argument that is no subcommand as the argument of a default action |
| `command-line-mirrors-the-http-interface` | A command that makes one request to an HTTP interface takes the request's method as its name, takes the resource as the interface names it, and prints the reply's body unchanged |
| `command-line-no-prompt-without-a-terminal` | A command asks a question only when its standard input is a terminal, and every question it can ask has a flag that answers it, so no call needs a person |
| `command-line-no-secret-in-an-argument` | A command never reads a secret from a flag or an argument |
| `command-line-flag-over-variable-over-file` | Where one setting can come from more than one place, a flag stands over an environment variable, a variable over the project's settings file, and that file over the user's |
| `command-line-help-leads-with-an-example` | A program and each of its subcommands prints its help for `-h` and for `--help`, whatever else is on the line, and exits 0 |
| `command-line-network-call-has-a-timeout` | A command that asks something over a network gives up after a stated time, which a flag can change, and when it fails it says where it asked |
| `command-line-changes-are-additive` | A program's subcommands, flags, variables, exit statuses and JSON output are an interface, and a change to any of them follows the `compatibility-` rules: add, do not change; deprecate with a warning before removing |

**How the owner uses a program** (INTERFACE.md, sections 3 and 5).

| id | rule |
|---|---|
| `accessibility-every-action-by-voice` | The owner can take every action and change every setting by voice, not only the common ones |
| `accessibility-no-typing-required` | Nothing requires the owner to type, whether a name, a path, a search, or a value |
| `accessibility-large-targets-44px` | Anything the owner can point at is large, with primary actions far larger than WCAG 2.2's 24 by 24 px floor (2.5.8), and nothing the owner uses below 44 by 44 px (*proposal*) |
| `accessibility-label-in-name` | A control's name is what it shows: its accessible name contains its visible label, so "click Next chat" works (WCAG 2.5.3) |
| `accessibility-name-role-value` | Every element tells the platform its name, its role, its value and state, and the actions it supports (WCAG 4.1.2; on Windows, UI Automation's properties and control patterns) |
| `accessibility-audible-feedback` | The owner may be across the room, so a program answers by sound: a short cue or words when it heard, when it acted, when it could not |
| `accessibility-undo-over-confirmation` | Speech is misheard sometimes |
| `accessibility-lists-own-voice-commands` | A program can say its own commands when asked, as Windows' Voice Access does with "What can I say?" |
| `accessibility-no-time-limits` | Nothing times out on the owner (WCAG 2.2.1) |
| `accessibility-follows-system-settings` | A program follows, rather than overrides, high contrast, text size, display scaling, reduced motion, and the system's light or dark theme |
| `accessibility-no-commands-or-files-for-owner` | The owner is never asked to run a command, open a terminal, edit a settings file or run a script, in the program, in a doc, in a README or in a session's reply |
| `accessibility-tested-with-voice-and-screen-reader` | A session tries a change to anything the owner uses the way the owner uses it: the main tasks done by voice alone (Voice Access "click <name>" works without the number overlay), and with Narrator, which must read every control's name, role, and state |
| `accessibility-guidelines-checked-within-90-days` | Each source below carries its own version or date and the day a session last checked it by opening the source itself |


## How a rule is written

Sessions make most changes, so a rule takes the form a checker starts from:

| part | what it says |
|---|---|
| **id** | stable, in the field's term or a whole phrase, so a finding can name the rule and a reader knows what it covers without opening it (`protocol-schema-first`, `runtime-exponential-backoff`, `py-2.4`) |
| **rule** | one or two plain sentences, written "do X" or "do X, because Y", never "if A, then X" (`doc-rule-form-do-x-because-y`) |
| **why** | the reason, so a session can judge a case the rule did not foresee |
| **source** | where it comes from: a link, a book, the owner's words with their date, or "proposal" |
| **bad / good** | a small example that breaks the rule and one that keeps it, added when the rule gets a check |
| **checked by** | the check that enforces it, or *not yet checked* |

Every rule carries its why, its source and its checked-by; `tests/test_spec.py` fails one that
does not. The org keeps a check, written by a session or by hand, only while it flags every
bad example and stays quiet on every good one. A rule with no check yet is still a rule; it stays
scaffold until something checks it (WORKING.md, section 5), and a rule that must hold every
time moves to a check (`runtime-rule-becomes-check`).

An id starts with the word for its family: `owner-` what reaches the owner and what a session
decides alone, `doc-` words and docs, `maintain-` the loops and what the work stands on,
`work-item-` lanes, `test-` tests, `git-` commits and the git server, `account-` actions with an
account (WORKING.md); `design-` patterns and dependencies, `user-` anyone a program serves,
`screen-` how a screen looks (DESIGN.md); `style-` the style guides, `py-` and `rs-` the Google
style guides by section, `runtime-` runtime, `decided-` standing decisions (CODE-STANDARDS.md);
`protocol-` protocol design, `compatibility-` changing a protocol, `http-` HTTP, `secret-`
secrets, `command-line-` a program's command line (PROTOCOLS.md); `accessibility-` how the owner uses a program (INTERFACE.md). The rest
of the id is the field's term for the rule, or a whole phrase where the field has none; no word
in it needs a footnote to translate (the owner, Nov 21).

## How a repo follows the spec

- **Its read-first file names the spec and its version** and holds only what is the repo's
  own: its commands, its parts, its departures. It holds no rule text; the rules are here, and
  every session reads [SESSION.md](SESSION.md) first.
- **Its own docs may add to the spec and may depart from it.** The repo writes a departure,
  with why, beside the rule it departs from (a project's pattern table has a "departs"
  column for this). Where the repo writes nothing, the spec decides; where a read-first file and the
  spec disagree without a written departure, the spec decides.
- **Its own `DESIGN.md`** lists its boundaries and every part with its pattern
  (DESIGN.md, section 2), its glossary, its dependencies, and its record store.
- **It keeps rules, specifications, records, and machine state apart.** A rule lives here. What
  one of the repo's parts is and does lives in a specification in the repo's `specs/`
  (`doc-specification-holds-only-behaviour`). A dated doc is a record. What is true of a machine (addresses, which branch a desk checkout is on, what bites)
  lives in the repo's `RUNNING.md` or the spec's [docs/08](docs/08-things-that-bite.md), never
  in a read-first file.
- **A repo moves to a newer version** of the spec in a change of its own, saying what the new
  version asks of it. A repo names one version, in one place.
- **A tool's own files** (a session tool's hooks and settings) live in the `setup` repo, point
  at the spec by id, and say which tool they are for (`owner-model-agnostic`).

## How the spec changes

- **The owner decides.** A session may propose a rule or a change; it carries the mark
  *proposal* until the owner keeps, changes, or strikes it. Everything marked *proposal* in the
  files is waiting for that.
- **A change is a new version**, named by its date, with an entry in [CHANGES.md](CHANGES.md)
  saying what changed and why. The version at the top of this page is the latest, and the only
  place that states the version.
- **The spec names no project except as a source.** What is about one project stays in that
  project.
- **A weekly session, `rules-check`** (the setup repo's cron folder), re-reads the org: it
  recomputes the measures of [docs/06](docs/06-what-the-git-history-says.md), runs the checks
  below and the ones they do not yet make, lists the owner's decisions the rules do not yet
  reflect, reads the field's new findings, and leaves a dated doc and a branch, never a push.
- **Checked by** `python -m unittest discover tests`: the preceding one-line list and SESSION.md are
  current with the rules, every rule has its why, source and check, every link in the spec
  resolves, every platform guideline in INTERFACE.md has a check date within 90 days, the spec
  uses no retired phrase from GLOSSARY.md, and SESSION.md is under 200 lines.

## Where it came from

Written on 2026-10-31 from the two projects that had their guidelines written down, Hennri
(`hennri/docs/guidelines/`, `PROTOCOLS.md`, `CONVENTIONS.md`, `LOOPS.md`, `WEIGHT-BEARING.md`)
and Jasper's Street Studio (`CLAUDE.md`, `DESIGN.md`, `docs/03`, `04`, `17`, `25`, `27`, `28`),
with INTERFACE.md new that day from the owner's own words. The spec took only what is not about one
project.

What is project-specific stays in its project. That covers Jasper's Street Studio's feeling, the
act, the wordless and no-internet rules for its person's pages, its one Pi, `names.json` and
`lang.json` as files, its network and its kit; Hennri's context and agenda, its coreunits and
rules files, its suites, Whisper's place in its ear. Where a general rule was first written
about one of these, the general rule is here and the example stays there.

On 2026-11-04 the rules on tests, dependencies and secrets came from Hennri's long look across
the org (`hennri/docs/03`, `docs/04`), which read Beep Do (`tests/test_standards.py`,
`tests/test_brain.py`), the git worker and its commit hook, bandit's rules and Jasper's `docs/29`;
each rule quotes the owner's answers of Nov 4.

On 2026-11-05 the rules on what reaches the owner came from the owner's words that day, after
a study of one long session's reports ([docs/01](docs/01-how-a-session-reports.md)). The
spec keeps its own studies and proposals in `docs/`, dated and numbered like any repo's.

On 2026-11-08 the standing decisions, the two lists, `O-undefined`, the rules from the field's
evidence, the account and screen rules, the glossary, the generated session file, and the weekly
rules-check came from a study of all eleven repos' history, a review of the rules' consistency
and a record of the field ([docs/04](docs/04-what-slows-the-work.md) to
[docs/07](docs/07-what-the-field-has-found.md)), at the owner's word on Nov 8.

## Named, not yet written

The owner's, waiting for a design; each is a change to the spec or a repo of its own.

- **Written for any LLM**, the rest of it. `owner-model-agnostic` and SESSION.md are the first step; the
  hooks still name one tool's events, in the setup repo.
- **The tooling repo.** The pieces every repo copies today (the frame of `lint.sh`, the test
  runner that writes the record, the hooks, the lint-honesty helper, the standards test, the
  commit-msg hook with `decided-fix-carries-failing-test`, the mutation gate of `test-mutation-score`) as a
  repo of their own that each repo pulls in: "coding guidelines, testing guidelines, test
  frameworks. Maybe those are all separate repos." An adapter for one repo's own code stays in
  that repo.
- **Language and intent.** A validator of the attitude a text communicates; the blocked-term
  check over the tree and every commit (`decided-standard-term-names`, `account-no-personal-names`) is the smallest piece,
  and GLOSSARY.md is its word list.
- **Where secrets live**, the general rule under which `secret-separate-credentials-test-and-operation` sits
  (PROTOCOLS.md, section 6).
- **How tests stay fast**, more than WORKING.md, section 6, has now.
- **The record store** that `decided-test-reports-outside-tree` names: where records go when they leave the tree.
