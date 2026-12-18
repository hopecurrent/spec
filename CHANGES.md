# Changes

One line per version: the date that names it, what changed, and why. The newest is first.

## 2026-12-18

**Forced shutdown is the org's word**, at the owner's word. GLOSSARY.md has a new row: a forced
shutdown is the operating system ending a process, and everything it started, without the
process's say, after a request to stop that the process did not follow. In prose "kill", "terminate" and
"abort" are not used for it; the real names of system calls and signals (`kill`, `killpg`,
`SIGKILL`, `TerminateProcess`) stay, in code formatting. The glossary records the decision with
the owner's words as said. `doc-controlled-vocabulary` now says that where a published style
suggests another word for an idea the glossary names, the glossary's word stands. The rule
`runtime-stop-stops-everything` and the how-to guide on things that bite use the word; dated docs
and this file's older entries keep their words. Why: the owner, Dec 18, asked why the docs needed
the word "kill", and a session answered that it names a different act from asking a process to stop;
Google's word list, which the org's prose check runs, answers it with "stop", and sessions kept
asking which to use.

**The prose check gives the org's word.** The org's style has a new rule,
`HopeCurrent.ForcedShutdown`, at the warning level, so it stops a commit: "kill", "terminate" and
"abort" in prose, in any form, get "forced shutdown" or "force a shutdown of". The check
skips text in code formatting, as before. `Google.WordListCase` gave "stop" for the same words; Vale
turns off a whole rule, not one entry, so `vale.ini` turns that rule off and the org's style
carries its other 53 entries unchanged, as `HopeCurrent.WordList`, under Google's MIT license.
A writer now gets one word for the act, not two. `write-good.TooWordy` still calls "terminate"
too wordy, which agrees. `tests/test_prose_check.py` runs the real Vale over the old words in
prose, the code names in code formatting, and one of the carried entries; it skips where Vale or
the published styles are not installed.

## 2026-12-17

**Every commit builds by itself**, at the owner's word. WORKING.md, section 7, has a new rule,
`git-every-commit-builds`: every commit on a branch builds, passes the linters and passes the
tests of the code it changes, on each system its parent built on; a merge commit keeps the rule;
a change to an interface carries its callers and its tests in the same commit; a lane that needs
another lane's interface starts from the commit that adds it; and a session folds a commit that
does not build into the one that makes it build before it proposes the branch. Until now the spec
asked a commit for the linters alone (`test-lint-at-commit-full-run-at-merge`,
`git-hooks-path-set`) and called a commit a checkpoint (`owner-long-run-queues-questions`); no
rule said a commit builds. No check enforces the rule yet; the rule names the job that can.

Why: the owner, Dec 17, read one day's branch in Thread Flow, 99 commits from parallel lanes
joined by 14 merges, and asked that each commit build by itself. Measured that day by `cargo check` on a copy of each
commit's tree, on Windows, the shell left out: of 23 commits sampled, 5 compiled with their
tests, 14 compiled only without them, and 4 did not compile; of the 14 merge commits, 5 compiled
with their tests, 7 only without, and 2 not at all. `main` itself compiled only without its
tests there, so the first failures are older than the branch; the later ones are the branch's
own: code lanes changed an interface and left its tests to a tests lane, and a tests lane wrote
against code another lane held. The sister branch in stol, sampled the same way, compiled with
its tests at 6 of the 13 commits sampled after the commit that first built on Windows.

**A change has one purpose and a size a person can review**, a proposal that waits for the
owner's word. WORKING.md, section 7, has a new rule marked *proposal*,
`git-change-one-purpose-reviewable`: a change proposed for `main` has one purpose from a short
list (a move, one behaviour, one fix, a dependency, a document); work with more purposes is more
lanes, merged in order; the description gives the change's size by kind, and past 400 lines of
new code says why the change is not two. No check counts lines and no session stops to ask about
a size, so the owner's word of Nov 21 against a cap stands. Why: the owner, Dec 17, said that a
change of 13,802 added lines in 180 files cannot be reviewed, and since Nov 21 the spec has had
no rule on a change's size at all. The number 400 and the list of purposes are the session's,
and the owner's to keep, change or strike.

**The publication check runs on Windows and stops four false findings.** `tools/sanitize.py`,
which stops a push to the public GitHub org that carries a personal name, a machine path or a
secret, was written on macOS; on a Windows desk every push was either refused falsely or made
with the hooks off. The tool now reads git's output as UTF-8 itself, on every system, where it
read it in the ANSI code page and stopped at the first byte that code page lacks. The check that
every repo's pre-push hook runs is now `tools/sanitize-push.sh`, beside the tool: it runs
`python3` where that runs, else `python`, else refuses the push and says no Python 3 runs; on
Windows `python3` is a Store alias that exits 49, which the hook took for a finding. The spec's
own hook is that one line. Four false findings stop, each with a test that the true case beside
it is still found:

- An identity in git whose address the spec's reviewed list, `tools/sanitize-identities`, names
  as a program gives no name to look for. The spec's own history holds a commit by "loom2
  worker" at `worker@loom2.invalid`, so the word "worker" was looked for as a person's name and
  found 108 times in the spec. The list matches whole addresses, each with its reason, and lives
  in the spec, not in the repository scanned; the same name at any other address is still a
  person's.
- A `publicKeyToken` in an assembly identity is public by definition (Thread Flow's Windows
  manifest, Microsoft's token `6595b64144ccf1df`); any other name holding the same value is
  still a credential.
- In a Dockerfile, the home of an account that the same file creates with `useradd` is the
  image's (the home of stol's `agent` account); any other home, and the same home in another
  file, is still found.
- An address at a top-level domain RFC 2606 reserves (`.example`, `.localhost`, beside `.test`
  and `.invalid`) is an example.

The history scan also reads a diff's header only where git writes one, so a changed line that
starts like `--- a/` is scanned. `account-no-personal-names` says what checks it.

Why: the owner's desk runs Windows, and the check is the only thing between the org's work and
its public copy; a check that refuses every push is turned off, and then it checks nothing.

## 2026-12-12

**A program's command line has rules**, at the owner's word. PROTOCOLS.md has a new section 7,
"A command line", with fifteen rules whose ids start `command-line-`: output to standard output
and messages to standard error; an exit status that says what happened; JSON for a program;
flags over positional arguments; standard flag names; `-` for standard input; subcommands in one
order; no catch-all subcommand; a command over HTTP named for the method; no prompt without a
terminal; no secret in an argument; a flag over a variable over a file; help that leads with an
example; a timeout on a network call; additive changes. The sources are the Command Line
Interface Guidelines (clig.dev), Heroku's style guide for its command-line tool, the manual of `gh api`, kubectl's
reference, the GNU Coding Standards and POSIX's Utility Conventions, and where the guides for web tools and the Unix tradition differ the rules
take the guides for web tools. [docs/16](docs/16-command-line-guidelines.md) is the study.
`tools/rules.py` knows the family, and SESSION.md names the rules with the protocol rules.

The owner, Dec 12, asked a session to find the published guides on a command line and add them,
when stol's new subcommands had no rule to choose their arguments by. No check enforces a rule
yet. stol breaks `command-line-no-catch-all-subcommand` today, which docs/16 asks the owner
about.

## 2026-12-10

**The published standards behind the checks on a requirement are in the spec**, at the owner's
word. An issue is checked before a coding agent takes it, and the spec now names the standard
behind each check, in WORKING.md, section 3:

- `doc-requirement-has-stable-id` adds SHOULD NOT and MAY to its keywords, says that only the
  capitalised words carry BCP 14's meaning, and cites RFC 2119 and RFC 8174 with their titles,
  dates and address.
- A new rule, `doc-requirement-well-formed`, asks that a requirement be unambiguous, complete,
  singular and verifiable, from ISO/IEC/IEEE 29148:2018 and the INCOSE Guide to Writing
  Requirements, restated in the org's words.
- A new rule, `doc-requirement-ears-patterns`, puts a requirement in a specification or an issue
  in one of EARS's five patterns, with MUST where EARS writes "shall". The owner had struck a
  narrower EARS rule on Nov 21 (docs/12), and this rule is the owner's newer word.
- A new rule, `doc-requirement-weak-phrases`, lists the weak phrases, options and incompletes a
  requirement leaves out, after NASA's ARM tool, and a new Vale rule,
  `HopeCurrent.WeakPhrases`, flags them as suggestions.
- `doc-plain-language` and `doc-parallel-items-as-list` cite the Federal Plain Language
  Guidelines at their current address, <https://digital.gov/guides/plain-language>; the old
  address now leads to a topic page. The two Vale rules that linked the old address link the new one.

Why: the owner, Dec 10, asked to add the standards behind these checks to the spec.

## 2026-12-03

**An approved issue is the only approval an unattended run needs**, at the owner's word.
`runtime-unattended-run-conditions` asked for a person who approves the merge, and a session read
that as a second question after a green run. The rule now asks for an issue the owner approved and a
gate that lands only a merged tree that passed the checks. Why: the owner, Dec 3, "all i do is
approve issues for the queue".

**Four runtime rules from the Twelve-Factor App**, at the owner's word, in CODE-STANDARDS.md,
section 5: `runtime-state-outside-source-tree`, `runtime-config-from-environment`,
`runtime-stop-stops-everything` and `runtime-agent-runs-in-container`. They take factors III,
VI, IX, and X. Why: loom keeps its database, key and worktrees in the source tree; on Dec 3 a
worker ran against the live checkout with the owner's key and spent the owner's monthly budget;
and a killed worker leaves its agent running.

## 2026-11-23

**Money is no longer an integer of minor units**, at the owner's word. The clause in
`decided-standard-types` made a cent the smallest amount, and one request to a cheap model costs a
small part of a cent, so greenthread could not record it without a departure. A project's design
doc now names its money type as it names every other. Why: the owner, Nov 23, asked to remove the
rule.

**A new rule, `owner-long-run-queues-questions`, lets a lane run until its goal holds**, at
the owner's word. Sessions stopped at the size of one pull request: each commit or large question
ended the run, though the rest of the lane needed nothing from the owner. In a lane that a repo's
read-first file marks as a long run, a commit is now a checkpoint, and a large question goes into
the lane doc with numbered choices while the session takes an undoable choice or parks the step
and goes on. The always-ask items stay as they are; each one parks its own step. The rule is opt-in for
each repo, and greenthread marks its build lanes. Why: the owner, Nov 23, wants sessions that
work until the lane's goal holds or every step left waits on the owner.

**The second principle has left the list**, at the owner's word. "One job per process, a supervisor over
it" read as though every part is its own process, and greenthread split its core library from
the app into a second, supervised process on the desktop. The fault half already lives in
principle 4, "Fail visible, recover by restart", and the Supervisor pattern in section 3; the
process-count half is a design decision, not a spec principle. The list keeps its numbering and
skips 2, so the citations by number still stand. Why: the owner, Nov 23, "remove it. you don't
have to re-number. you can just leave out 2."

**The rule `accessibility-no-commands-or-files-for-owner` now says what the owner is never asked
to do**, at the owner's word. The old first sentence, "the owner is never handed a command, a
terminal, a settings file or a script", read as a ban on naming a command at all, and the short
line in the generated `SESSION.md`, "never hand the owner a command, a file or a script", lost the
low-level work the rule names. The rule now reads "never asked to run a command, open a terminal,
edit a settings file or run a script", and the generated line carries the same words, so a session
keeps doing the work for the owner instead of stopping at the ban. Why: the owner, Nov 23, "never
hand me a shell command and ask me to do it". The one broad action and the worker's approval
code stay as they are.

**The prose check reads every changed hunk of a file**, at the owner's word. The awk step that
read the changed lines took its hunk list as a `-v` value, and this desk's awk died with "newline
in string" when a file carried more than one changed hunk, so the hook skipped that file whole.
The hunk list now separates its lines with spaces, and `tests/test_prose_check.py` builds a
two-hunk change and holds the check to it.

## 2026-11-22

**Thirteen rules for telling a person what went wrong**, at the owner's word, in
DESIGN.md, section 4, under the ids `user-error-`. They cover what a message says, where it
shows, how it is announced, how long it stays, and where the system's own detail goes. Seven
sources join INTERFACE.md, section 5, each read on Nov 22. Why: a card in greenthread failed and
showed no reason, an alert hid the reason it had, and the owner called the questions about it
low level: "if we don't have hci guidelines that are good enough for a draft then find some and
commit them to our guidelines markdown files" (the owner, Nov 22). The owner kept the twelve drawn from the field and added the
thirteenth, `user-error-unique-code-and-translated-message`: "all errors use a unique error
code, and the message must have translations in all languages" (the owner, Nov 22). The record
is greenthread's
`docs/44-the-shell-the-alert-and-pi-as-an-adapter.md`.

## 2026-11-21

**A session may edit the tests that cover the code it changes**, at the owner's word. The rule
`test-not-edited-by-changing-session` is gone: in greenthread's scratch-area work it kept a
stand-in in the core only so that older tests stayed untouched, and the hook that was to check it
was never built. Why: "the spec doesn't need to say that. it doesn't really make sense" (the
owner, Nov 21). The risk it named, an agent weakening a test to pass, stays with the mutation
check and review.

**Every rule id is a standard term or a whole phrase, and 37 rules are gone**, at the owner's word.
No id is a house name any more: the one-letter family codes are words (`owner-`, `doc-`,
`maintain-`, `work-item-`, `test-`, `git-`, `account-`, `design-`, `user-`, `screen-`, `style-`,
`runtime-`, `decided-`, `protocol-`, `compatibility-`, `http-`, `secret-`, `accessibility-`), and
the rest of each id is the field's term for the rule (`design-law-of-demeter`,
`test-isolation`, `protocol-coarse-grained-messages`) or a whole phrase where the field has none.
The mapping from every old id to its new one is in
[docs/13](docs/13-rule-ids-in-plain-words.md); `py-` and `rs-` ids keep their Google section
numbers. The owner went through all 220 rules and dropped 37; the rest were kept where a field
source or a dated doc backs them, and the owner decided the ten that had neither. Why: "I never
know what they mean ... I don't want all these as culty little code words floating around, easily
translatable to another language is a good test" (the owner, Nov 21). `doc-requirement-has-stable-id`
still holds for the future; this version departs from it once, with the mapping as the record.
The read-first line budget went with `W-prompt-budget`: `SESSION.md` and the standards tool no
longer count lines. Every other repo moves to the new ids in a change of its own.

The rules dropped, by their old ids:

| dropped | said |
|---|---|
| `A-behind-sign-in` | Every application is behind the sign-in before it goes live |
| `A-delete-own-yes` | Every deletion needs its own yes |
| `A-own-browser` | The program's own browser first |
| `A-owner-starts` | Only the owner's own words in chat start an account action |
| `A-owner-types-secrets` | A session never types a password, a code sent by email or text, or a key's PIN |
| `A-read-before` | The session looks at the setting in its current state and keeps what was there |
| `A-say-first` | Before the action, the session names the account, what changes, and its current state |
| `A-sign-in-lasts-task` | A tool's sign-in lasts only as long as the task |
| `A-sign-in-settings` | The sign-in's own settings are the owner's |
| `M-background` | What a background process may change |
| `M-core-change` | A change to a core part passes the whole check and has a test written first |
| `M-pick-up` | What anyone picking the work up does, in order |
| `M-scaffold` | Everything a test does not check is scaffold, and the design doc lists it |
| `M-weight-bearing` | The project names its weight-bearing parts |
| `O-always-ask` | The list of what a session always asks before deciding |
| `O-ask-again` | A session asks again, unprompted, each question it set aside |
| `O-ask-first` | A session asks its large questions before its first edit, in one report |
| `O-never-ask` | The list of what a session never asks |
| `O-noise` | A session sorts what it found as a blocker, a large question, a detail, or noise |
| `O-owner-closes` | Only the owner closes open questions |
| `O-reading` | A session states its reading of the owner's spoken words before building on it |
| `O-report` | A report is 150 words at most, in a fixed shape |
| `O-rule-in-the-way` | A rule that gets in the way is the owner's to settle |
| `O-task-list` | The owner follows a session by its task list |
| `O-three-kinds` | A question for the owner is one of three kinds |
| `O-undefined` | When no rule decides, the session names the missing definition, not the option |
| `O-what-and-how` | What to build is the owner's; how to build is the session's |
| `T-fresh-case` | Every case starts from nothing of its own |
| `T-known-answer` | A test knows the right answer |
| `T-look-it-up` | Before saying something worked or broke, a session looks it up in the records |
| `T-records-kept` | The store keeps records and never changes them |
| `W-cold-read` | A doc is not finished until a cold reader has restated it |
| `W-defined-first` | A doc defines each project term before it uses it |
| `W-heuristics` | A review checks against Nielsen's heuristics and the deceptive-design catalogue |
| `W-literal` | A doc states each claim literally |
| `W-prompt-budget` | A read-first file stays under 200 lines |
| `W-status` | Every dated doc is a record and says its status at its top |

**The answer-first opening is gone from every repo's docs, and a check finds it**, at the
owner's word. Every dated doc in the org lost its answer-first heading or bold label, and the
rules-check job no longer asks for one. `tools/standards.py` now finds the opening in any
`docs/` file (`W-dated-doc`). Why: sessions kept copying the opening from older docs after
`O-answer-first` was deleted on Nov 14 (the owner, Nov 21: "clean it up - nuke that line in the
old docs").

**A report leaves out `Blockers` when nothing stops the work**, at the owner's word. `O-report`
and `O-three-kinds` no longer keep the line as "none"; it is there, and first among the
questions, only when something stops the work, as large questions and details already were. Why:
a line that says "none" is noise in every report (the owner, Nov 21: "that's dumb remove it
please").

**No change cap, and installing a tool waits on no one**, at the owner's word. `K-size` is
deleted: a change is as large as its one purpose needs, and nothing counts its lines. The owner
never believed in the cap (Nov 8), it got in the way (Nov 13), and on Nov 21 a session stopped
to report a change's size once more. `O-always-ask` and `O-dont-regress` no longer list
installing: a session installs what the lint or the build needs and says so; merging still waits
for the owner's OK. Why: a session stopped on a missing `rustfmt` component instead of adding it
(the owner, Nov 21: "don't stop at installing").

**The session file names the rules at the moment each applies**, at the owner's word. Until now
`SESSION.md` named 62 of the spec's 227 rules, and none of the design, people, protocol or
runtime rules; a session could follow it and never open `DESIGN.md` or `INTERFACE.md`. It now
names every rule in the spec by its id, each family before the work it governs, and the
generator stops when a rule is left unnamed. `M-pick-up` and the reading order send
a session to the spec's file for its topic. One new rule, `W-design-questions`: before a session
changes a system's design, it answers arc42's questions for the change in the project's
`DESIGN.md`, and a design doc gains a missing section when a change first needs it. Why: the
owner found the design guidelines little used (Nov 21), and arc42 keeps a design good by asking
the right questions.

**Fifteen rules from the field's standards**, kept by the owner on Nov 21 from the proposal of
Nov 19 (docs/12). A design doc holds a threat model where the project makes a security or privacy
claim (`D-threat-model`), a check for every quality goal (`D-quality-checkable`), and the test
for every constraint (`D-trace`); a risk carries its likelihood, its harm and what is done
(`K-risk-register`). A build installs from a committed lock file (`G-lock-file`), is signed
(`G-signed-build`), and lists what it contains (`G-sbom`); a repo that ships a program says how to
report a hole (`G-disclosure`). A protocol boundary and a signed record get a property-based
test (`T-property`). A review uses Nielsen's heuristics and the deceptive-design catalogue
(`W-heuristics`), and test situations are written once as given, when, then (`W-scenarios`). The
A time as text is RFC 3339 in UTC (`K-time-text`); text is normalised before a program signs it
(`K-normalise-before-sign`); the spec says why its error shape departs from RFC 9457
(`H-problem-details`); and the patterns gain Timeout, Circuit Breaker and Idempotency Key
(`D-stability-patterns`). The owner struck four proposed rules. Why: the spec had little on threat
modelling, the supply chain of a build, and checkable quality. No repo runs these checks yet.

**One check for fourteen rules, in any repo**, at the owner's word (Nov 21: enforce the rules
where a program can). `tools/standards.py` reads a repo and prints each fault with its file, line
and rule id. It checks the lanes file (`L-in-the-source`, `L-held`), the files at a repo's root
(`G-license-files`, `G-disclosure`), the SPDX line (`G-spdx`), that a clone's hooks are on
(`G-hooks-on`), a lock file beside each manifest (`G-lock-file`), a read-first file's length
(`W-prompt-budget`), and the design doc: arc42's sections, the parts and ports tables, a check
for each quality goal, a weight for each risk, and a threat model where the doc makes a privacy
claim (`W-design-shape`, `D-pattern-table`, `D-ports-table`, `D-quality-checkable`,
`K-risk-register`, `D-threat-model`). `tests/test_standards.py` runs each check on a bad example.
No rule changed. No repo's check runs the tool yet; docs/13 has what it finds in each repo today.
Why: 41 of the 43 design and interface rules had no check.

## 2026-11-20

**How a session picks a library**, at the owner's word. Four new rules carry out `K-dependency`:
`K-dep-when` (look for an existing library before building a part or writing common code, and
write what was found), `K-dep-pick` (the platform first, then the registry ranked by use, then
the design's sources; the most used library that passes wins), `K-dep-pass` (a permissive
license, a release in the last 12 months, no unfixed known vulnerability, nothing sent home, and
the project's platforms; one maintainer or a 0.x version is a warning) and `K-dep-record` (one
row per library in the design doc's dependency list, checked again after 90 days). Why:
`K-dependency` said to use a library but not when to look, where, or what a library must pass.
Each rule rests on Cox, "Our Software Dependency Problem" (2019), OpenSSF's *Concise Guide for
Evaluating Open Source Software* (2025), and OpenSSF Scorecard's checks.

## 2026-11-18

**`wrangler` stays signed in after each task**, at the owner's word, for every session.
`A-sign-in-lasts-task` now says that Cloudflare's `wrangler` stays signed in. Until Nov 18 a
session signed it out when its task ended. The owner named `wrangler` alone, so every other
tool's sign-in still lasts only as long as the task. The account hook shows the new line, which
it reads from this README. Why: the owner said a session need not sign `wrangler` out every time.
Each new sign-in waited for the owner to click Allow on Cloudflare's page.

## 2026-11-14

**The owner's instruction is the yes**, at the owner's word. `O-always-ask` now says that where the owner has said to do something on the list, in words that cannot go two ways, the session does it without asking again, and asks only about what it adds. Why: the owner was asked for a yes to what they had already said.

**Common things come from a library; the project's code is the glue**, at the owner's word. `K-dependency` now opens with the principle that the org combines existing technology in new ways and does not make new technology, and says that interface controls and gestures, threads, scheduling, networking, parsing, storage, dates and retries come from the platform or a widely used, maintained library; where none does the job, the design doc says why. It used to allow a library only where the standard library could not do the job, and a session wrote its own swipe handling.

**No "answer first" and no summary rule**, at the owner's word. `O-answer-first` and `W-summary-alone` are deleted, `W-dated-doc` loses the step, and `INTERFACE.md` section 1 is "The principles". `W-reader` is `W-audience`, the standard term.

**A specification holds what a thing is and does, and a dated doc holds the rest** (the owner,
Nov 14, for every repo, after setting it for one project's docs). New
rule `W-specification`: a specification lives in a repo's `specs/`, with no status, no date in
its title, no history, no reasons, and no questions, and a session changes it in place.
`W-dated-doc`, `W-kind`, `W-status`, `W-cold-read` and `K-where` now agree with it: a dated doc
in `docs/` holds what happened, the reasons, what is not verified, and the questions. The
glossary gains "specification", "dated doc" and "report". Docs already written stay as written
until a lane of their repo changes them. Why: a reader who wants to know what a part does should
read only that, and a builder can read a question or a past day's event in a specification as
something the part must do; docs/11.

**The style checks run on the desk; the git server keeps what protects the repos**, at the
owner's word. The server refuses only a force push or a delete of `main` or `release`, a blocked
path, a file over 5 MB and a secret (`G-protected`, `G-file-size`, `G-no-key-shape`). The commit
subject, the SPDX line, the license files, the fix-with-test rule and banned words are checked by
each repo's commit-msg hook; `org clone`, `org adopt` and the cloud session start turn every
clone's hooks on (`G-hooks-on`).

**Shorter reports, and no question about going on**, at the owner's word, as a trial. Three
deletions, nothing added. The report template in `SESSION.md` and the example report in
`WORKING.md` lose their code fences, which sessions copied into every report. `Last step` loses
"and how it was checked", which made every report longer; `T-evaluator` still asks for the
evidence when a session declares something done. `O-answer-where-asked` loses the yes for the
next step and the rule that it is always the question in the small box under a report; `O-go-on`
already says to go on inside an approved task without asking.

## 2026-11-13

**A larger change with one purpose stays in one piece** (the owner, Nov 13: the 300-line limit
got in the way). `K-size` keeps its 300 changed lines of code, tests aside, and now lets a
larger change go on when it has one purpose and its checks pass; the session says so in one
line. The limit counts a change and never caps a file. Why: in greenthread's first model test a
session capped tests files at 300 lines, and their writers folded cases together to fit; an
adapter of 315 lines with one purpose would have split for 15 lines.

## 2026-11-12

**The owner's words restated, not quoted** (the owner, Nov 12: a session reads the owner's words
for their technical meaning and restates it; the rules asked for quotations too often).
`W-owners-words`, `W-dated-doc` and `K-names` now have every doc state what the owner decided in
standard terms, with its day. A doc quotes the owner only where the exact wording is the decision,
or is the go-ahead for an account action. Text already written stays as written. Why: a reader
needs the decision, and a quotation carries a conversation's loose ends.

**Reasons in standard terms, and published Vale packages** (the owner, Nov 12: rules state the
owner's words in standard terms; `W-owners-words` reviewed). `W-owners-words` now keeps the owner's
words in the dated doc and a rule's *Source*, and states each *Why* in standard terms; sixteen
rules' reasons were restated that way. The org's Vale config now runs the published Google,
write-good and Voices packages, pinned to fixed releases, beside its own four rules, each with a
description and a link. Why: Vale's docs build on published styles and link each rule to its
guideline; docs/09.

## 2026-11-11

**Positive statements and the shape of a design** (the owner, Nov 11: "positives used where
possible"; "a combo of w3c explainer for each of the use cases, maybe arc42 for the entire
system"). New rules `W-positive` and `W-design-shape`, two new kinds of doc in `W-kind`'s table,
and Vale as the org's prose linter (`vale/`). Why: docs/09.

**Plain language** (the owner, Nov 11: "plain language yes! thank god"). New rule `W-plain-language`:
a doc is written in plain language, and where no other `W-` rule decides, the US Federal Plain
Language Guidelines decide. Why: the owner asked for a published technical writing standard that
every doc follows; docs/09 lists what was found.

**What a new session reads first, and where its record goes** (the owner, Nov 11: "This should
be part of the hope current based rules. Do the recommended thing."). `M-pick-up` now has a
session take its lane first and then read the lane's doc and, in the design doc, the rules of
the lane's topic and the rows of the parts it will change; it leaves its record in a dated
section of its lane's doc, never in a log every lane writes to. SESSION.md says the same. The
loop "talk, propose, decide" sends a decision to the design doc, as `W-one-current-place`
already did. Why: Hennri's review of its docs found every branch not merged conflicting with
main at the end of a shared log, and a new session sent to 2,300 lines of agenda before its
first step (Hennri, docs/32 and docs/33).

## 2026-11-08

One home per rule, and six proposals built, at the owner's word ("go ahead and carry out all of
the proposals. One through 6"), from the study of what slows the work
([docs/04](docs/04-what-slows-the-work.md)) and its three records: the review of the rules'
consistency ([docs/05](docs/05-are-the-rules-consistent.md)), the measures over all eleven
repos' git history ([docs/06](docs/06-what-the-git-history-says.md)) and what the field has
found ([docs/07](docs/07-what-the-field-has-found.md)).

**Going on, and the box every time** (the owner, Nov 8: "Yes, change both"): `O-go-on` lets a
session go on to its next step without asking while the step stays inside the approved task,
and `O-answer-where-asked` now puts the yes for the next step in the small box under every
report that asks anything, in a new session too. The program's own question card is allowed again (the owner, Nov 8:
"Yes, app's card"); a card a session draws is still not.

**Every rule has an id, a why, a source and a checked-by**, and `tests/test_spec.py` fails one
that does not. The rules that were bullets or one paragraph in the README now have ids: `O-`
(twenty-one rules on the owner and a session, `O-undefined`, `O-ask-first`, `O-reading`,
`O-one-plain-thing` and the two lists `O-always-ask` and `O-never-ask` among them), `W-` for the
rules on words and docs that had none (`W-owners-words`, `W-they`, `W-one-word`, `W-one-sense`,
`W-dated-doc`, `W-one-current-place`, `W-newer-says-so`, `W-measured`, `W-prompt-budget`,
`W-direct`), `M-` for the loops and what the work stands on, `T-` for the seven rules on records
and for `T-full-run-at-merge`, `T-one-workflow`, `T-read-only`, `T-mutation`, `T-evaluator`,
`G-` for the git server's rules, `D-pattern-named` and `D-pattern-table`, `U-` for anyone a
program serves, `C-` for the style guides and what holds them, `R-enforce` and `R-unattended`,
and the `P-`, `E-`, `H-` and `I-` rules gained the fields they lacked.

**Four rule sets that lived outside the spec are in it**: the thirteen account rules (`A-`,
WORKING.md, section 9), the ten screen rules (`V-`, DESIGN.md, section 4), the git server's
push rules (`G-`, WORKING.md, section 7) and the words-with-one-meaning rules (`W-one-sense`).
The folder's read-first file, `ACCOUNT-RULES.md`, `DESIGN-GUIDELINES.md` and the cloud's
`ORG-INSTRUCTIONS.txt` become pointers.

**The standing decisions**, `K-` (CODE-STANDARDS.md, section 6): fourteen rules that close the
decisions sessions asked more than once: types and the no-data value, defaults at a boundary,
names, errors, where files go, where records go (outside the tree), a fix with its test, one
license (all rights reserved, the setup repo's; the owner, Nov 8), line endings, one record per
decision, dependencies, a lane's branch carrying code and docs together, a change cap of 300
lines (the owner: "Not sure I completely believe in change caps, but yeah, we could do 300";
the rules-check measures it), and on-the-device before done.

**Contradictions collapsed** (docs/05, section 1): the small box under a report is allowed and
the big card is not (`O-answer-where-asked`, the owner's Nov 7 words); merging and installing
wait for the owner's ok and a cloud session pushes its branch before it ends (`G-push`, the
owner, Nov 8: "At the end of every session, otherwise it's gone"); reduced motion follows the
platform's setting everywhere (`V-still`, `U-no-surprises`, `I-follow-the-platform-settings`;
the owner, Nov 8); the commit author on the desk stays the owner's git identity (`G-author`; the owner, Nov 8);
the SPDX line is owed in `.go` and `.rs` files too (`G-spdx`); the worker's approval code is
the one named exception to `I-no-low-level`, open; the speaker labels of the three projects
are "the owner"; "held by" is "checked by" everywhere, and the id `L-held` keeps its name.

**Rules, records and machine state apart**: WORKING.md, section 8, "Things that bite on these
machines", is now the how-to [docs/08](docs/08-things-that-bite.md). The five files no longer
each name a version; README.md names it once.

**GLOSSARY.md**: the org's words, one meaning each, with the retired phrases a test refuses in
the spec's own files (`W-one-word`, `W-one-sense`).

**SESSION.md**, generated by `tools/rules.py` with the README's one-line list: what every
session reads first, under 200 lines (`W-prompt-budget`), the same on the desk and in the cloud.
The hooks that show the account and screen rules move to the setup repo and print the ids and
a path, not the whole text, on every action.

**`tests/test_spec.py`**: the generated files are current; every rule has its fields; every
link in the spec resolves, `docs/` and `LANES.md` included; a platform guideline never checked
fails (the ARIA Authoring Practices Guide was checked 2026-11-08: APG 1.2, November 2021); no
retired phrase is used; SESSION.md is under 200 lines.

**The weekly `rules-check`** session is designed (docs/04, proposal 6; the setup repo's
`cron/rules-check.*`) and not yet registered: no command-line session runner is installed on
the desk.

The same day, after the first full rules-check found fixes made without their test: `K-fix-with-test`
is checked by a commit-msg hook in every repo, at the owner's word ("Yes, add the hook").

Not done in this version: each repo's read-first file still holds rule text until its own
change makes it a pointer; the `K-` rules have no bad and good examples yet; the checks that
the rules name as "not yet checked" are not written.

## 2026-11-06

WORKING.md, section 1, and the README: `O-answer-where-asked` now puts every question in the
text of the report, with numbered choices, and no session uses a question card. The owner's
words: "Stop using cards everywhere".

WORKING.md, sections 2 and 3, and the README: fifteen `W-` rules for writing docs, and the kinds
of doc. The owner's words: "We started writing doc before we defined what good doc was." The
study is [docs/03](docs/03-what-a-good-doc-is.md). "The owner's words over invented ones" now
says that the field's standard term comes first in technical text. The rule field "held by"
is now "checked by", and "not yet held" is now "not yet checked", because readers had to
guess what they meant. Rule ids stay, so `L-held` keeps its name.

WORKING.md, section 4, "Lanes": `L-in-the-source` (every repo keeps what is being worked
on in `LANES.md`, a row for each lane) and `L-held` (a check holds the file to what git
says is open). The owner's word, wanting one picture of every open lane in the org:
"there needs to be that in the code somehow, reflected, that what's being worked on.
Flipping the script and making issues go into the source." `tests/test_spec.py` knows the
new id family. The spec's own studies and proposals are now in its `docs/`.

WORKING.md, section 4, "Picking the work up": on a desk, the maintain check includes the
org's scheduled jobs, by `cron/status.py` in the `setup` repo. The owner's word, after a
backup's failure could only show in a log: a note a session follows, not "Claude specific
stuff".

WORKING.md, section 1, `O-report`: a summary of the concept in every report was added on
the owner's word ("the conceptual summary is missing") and struck the same day on the
owner's word, once it had been tried: "scratch the summary completely. It's not correct ...
I actually just wanted a report and I can do that on my own."

## 2026-11-05

WORKING.md, section 1, "What reaches the owner": `O-report` (a report is 150 words at most:
the last step, the questions, the next step), `O-three-kinds` (blockers always and first, then
large questions, then details) and `O-noise` (a session says how much a thing matters before
raising it; noise does not reach the owner), and `O-answer-where-asked` (every question has
its own choices, all on one card, and nothing is asked anywhere else). The owner's word, for every session in the org,
after a session's reports ran to 879 words and raised what it found unsorted
(`docs/01-how-a-session-reports.md`): "so that I don't have to deal with noise. Because that's really the main
problem." `tests/test_spec.py` knows the new id family.

## 2026-11-04

The rules from Hennri's long look at conventions across the org and its study of dependency
inversion (`hennri/docs/03`, `docs/04`, Nov 3), at the owner's word on Nov 4 ("yes"; "into the
spec for every repo. Every repo has a common dependency on these rules"). WORKING.md, section
6: the five `T-` rules on how a test is written, and "How tests stay fast". DESIGN.md, section
5: the ten `D-` rules that make dependency inversion throughout and checkable, with the
volatile and stable line; eight patterns added to the catalogue, "doc held by a test" among
them; the ports table gains the fake and the reason for each port's shape. PROTOCOLS.md:
`E-change-together` (a definition and its code change in one change) and section 6,
`S-two-credential-sets`, the first secrets rule. CODE-STANDARDS.md, section 1: the maker's own
guidelines, where Google has none and beside ours; a clone detector in `lint.sh`. WORKING.md,
section 1: don't ask what can be tested; written for any LLM. Section 7: the subject's length
as the server has it, and that a subject says what the change does; a release is built on a
build machine and copied, never a checkout. README.md, "Named, not yet written": the owner's
items waiting to be designed. `tests/test_spec.py` knows the three new id families. WORKING.md, section 7: the org's
installer points git's global config at `org-credential` for the worker by default, every
repo's lint script checks it first, and a session meeting "authentication required" runs the
installer, never asking the owner for credentials (the setup repo changed the same day).

WORKING.md, section 6, rule 7: a test knows the right answer, and never takes another
implementation's output for it. The owner's word, on Hennri's GPU tests, which held the GPU
engine to the CPU engine's output: "I think what the test should do is know what the correct
output is. Instead of using the output of the CPU", and that it be "floated up" into the spec.

WORKING.md, section 1, rule 1: a step with one right answer is done and said, never asked.
The owner's word, when a session asked whether to fix a commit title the server refused:
"never ask me anything that simple again. Of course you need to rewrite it."

## 2026-10-31

The first version. The general rules from Hennri and Jasper's Street Studio, brought together
in one place for every repo, at the owner's word: "take everything from the Henri project,
H-E-N-N-R-I, and everything from Jasper Studio, basically all the coding guidelines that would make sense not
specific to a certain project" and "flip it into a spec of our own". INTERFACE.md added from the
owner's words the same day: voice first, the platform's accessibility as the contract, the
platform guidelines kept current. WORKING.md, section 7: a failed push is said, never handed to
the owner as a command.
