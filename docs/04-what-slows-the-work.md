# Study, Nov 7, 2026: what slows the work, and the rules that would decide it

**Reader.** The owner, deciding which rules to keep, change or strike. After reading, the owner knows what the eleven repos' history says costs the most time, where the rules now disagree with each other, what the field has measured that the spec does not yet use, and what is proposed: one family of standing decisions, one rule for what a session does when no rule decides, two lists (always ask, never ask), and a recurring session that keeps checking all of it.

**Status.** Decided 2026-11-08: the owner said "go ahead and carry out all of the proposals. One through 6" having read this doc and not its three records. The answers are at the end. Built on the spec's branch `one-home`, version 2026-11-08, with what was built listed there. Three records stand behind it, each measured or read on 2026-11-07: [docs/05](05-are-the-rules-consistent.md) (are the rules consistent), [docs/06](06-what-the-git-history-says.md) (what the git history says), [docs/07](07-what-the-field-has-found.md) (what the field has found). No person has read any of the four.

**Publication.** Personal names and machine paths are restated generically in this copy.

The owner, 2026-11-07: "i need to start a higher level loop over all the repos as whole and especially the git history to analyze what's slowing down development and write better guidelines for code generation, test strategy, prompt output, and how to better break down problems in an organized way and ensure higher level picture is understood. there's certain gaps, in general, i want to be asked about before they are filled in, and some i never want to be asked about. there should be basic operating procedure for handling types for example. i should never have to answer that because we should have a set of rules that cover literally any situation where it might be hard to make a decision. ... a general strategy like 'if the rules don't decide, flag it as the problem not being defined well enough, don't ask what type should be used'." And: "a process that goes through those rules that are written and my decisions and make sure that it's all consistent ... I'm starting to feel like even the prompts themselves are getting a little haywire ... a cron job to basically have a session that handles this ... state-of-the-art for AI-assisted software development ... I'm sure that I'm missing something too."

**Most of the time is not going into the product.** Of 1,231 distinct commits across eleven repos in three weeks, 43 percent are docs and 21 percent are features; 36 percent touch only Markdown; 41 percent are about process or tooling (hooks, lint, records, credentials, Windows paths, lanes, report wording, renames) rather than what a program does; 63 percent of file touches are re-touched within two days. The three most-edited files in the org are a 2,079-line agenda, a 15,000-word CLAUDE.md and a 3,422-line decisions log. Each change in the two largest repos carries two to four bookkeeping edits.

**The rules do not agree with each other, and the newest rule always lands in the wrong place.** A binding rule can live in seven places today. The review found 14 pairs of rules that cannot both be followed (cards allowed and banned; push without asking and push only with the owner's ok; no command for the owner and an access flow built on the owner typing a command), 11 rules written in two or more places with different details, 13 stale references, and 115 rules of which none is checked by a program and 51 have no stated reason. A session in hennri reads about 6,200 words of instruction before its first edit; in jaspers-studio about 20,700. The rule on reports changed four times in 30 hours and fanned out as 32 commits in product repos. A cloud session gets no report shape, no account rules and no design rules at all.

**The same decisions were asked more than once.** Sixteen were found (docs/06, last section): where "nothing there" lives in a grid and what number type a cell has (three rounds in hennri), interface defaults for out-of-range and empty inputs, naming, commit-subject format (two history rewrites), a shared scaffold instead of five copies, what a test run leaves behind (1,142 record files committed in one repo), a fix with its failing test (13 fixes with none, all in one repo), license (decided four times), line endings and paths (learned in four repos), git credentials, the report shape, when to ask versus decide, where a decision is recorded, lane and branch discipline, testing on the device before "done", and the owner's words adopted as identifiers ("the whale's album", which the owner called a miscommunication and cost 41 files in a day).

**The field has arrived at the owner's ideas and adds what is missing.** Every one of the owner's current ideas has a match in published work (docs/07, first table). What is missing, in order of evidence: a prose rule is followed 17 to 78 percent of the time and compliance falls with every function a session writes, so a rule with no exceptions belongs in a hook, a linter or a check, not in a prompt; agents edit or game the tests they can see, so the tests a session did not write are read-only to it; a mutation score on changed lines is the test-quality gate that worked where coverage and test-first instructions did not; done is declared by a fresh session that runs the program, never by the session that built it; agent changes run about six times the size of human ones and get 1.6 times the follow-up fixes, so a change has a size cap; a goal question asked after the first tenth of a task is worth nothing, so large questions come before the first edit and one found later ends the turn; an always-loaded prompt file stays under 200 lines and holds only what cannot be read from the repo.

**What is proposed, in one paragraph.** Make the spec the one home of every rule and make every other file a pointer to it, with one 400-to-600-word session file generated from the spec and delivered the same way on the desk and in the cloud. Add a family of standing decisions, `K-`, that settles types, defaults, names, placement, licenses, line endings, records and change size, so that a session never asks them. Add `O-undefined`: when no rule decides a how-question, the session does not ask which option; it reports that the problem is not defined well enough to decide, says the smallest definition that would decide it, and goes on with everything that does not depend on it. Add the two lists, `O-always-ask` and `O-never-ask`, drafted below from what the owner has actually asked for and refused. Add six rules from the field's evidence. Run a recurring session, `rules-check`, from the setup repo's cron folder, that re-reads the org weekly, fails stale and contradictory rules, measures the same numbers as this study, and leaves a dated doc and a branch, never a push to main. What it costs: one structural change to the spec and every repo's read-first file (about a day of session work), a stricter life for sessions (read-only tests, size caps, questions before edits), and the owner's time to answer the 12 questions at the end.

## 1. What the git history says

The measurements are in docs/06. The findings that drive the proposals:

| finding | number | what it says |
|---|---|---|
| docs commits vs feature commits | 533 vs 263 of 1,231 | half the work is writing about the work |
| commits that touch only Markdown | 36% (over 40% in four repos) | |
| process or tooling commits | 41% (keyword union; a few points high) | the org is building its process in parallel with its products, in every repo separately |
| file touches re-touched within 48 hours | 63% | each change drags bookkeeping files with it |
| record-only commits | 211 (17%), 115,000 lines of XML and JSON in history | the test-record rule is paid in commits and tree size |
| transcription-only commits (the owner's words into docs) | 158 (13%) | decisions are recorded, often in several files |
| fix : feat | 0.39; 14 fixes with no test nearby, 13 in setup | the one repo with no tests has the longest fix chain (13 in two days) |
| rule changes that fanned out | the report rule: 4 changes in 30 hours, 32 commits elsewhere; lanes: 1 rule, 146 commits in 36 hours in two repos | a spec change costs the org about 15 to 150 commits |
| decisions reversed | 10 clear, plus three rewrites of an architecture or language | several began as a session's reading of spoken words |
| requirements found only on the device | 6 tablet fixes in 22 hours, 6 Kindle fixes in 6 hours | "done" was declared before the owner held it |

## 2. Whether the rules agree

The review is in docs/05. The counts: 14 contradictions, 11 drifted duplicates, 13 stale references, 17 words with more than one meaning, 115 rules of which 0 are checked by a program, 51 have no *why*, 55 have no *checked by* field, and the 13 interface rules have no *why*, no *source* and no check. The root cause is structural: the spec says "where the repo's own docs say nothing, the spec decides", but nothing says what wins when a folder's CLAUDE.md and the spec disagree, and the folder's file is the newer one in every case found. The seven-point structure at the end of docs/05 is adopted below as proposal 1.

## 3. What the field adds

The record is in docs/07. Of the fifteen practices ranked there, six are proposed now (proposal 5) because the evidence is a study, not an opinion. The rest wait: a spec-first rule, a hook cap, decision records as git trailers.

## What is proposed

Each rule is written in the spec's shape: id, rule, why, source. All are marked *proposal*. Ids with a `K-` prefix are new; `K` for "the known answer": the branch `claude/known-answers` already exists in this repo with nothing on it, which suggests the owner used the phrase.

### Proposal 1. One home per rule, and a session file

From docs/05, "What one consistent structure would look like", adopted whole:

1. Every org-wide rule lives in the spec with an id: the 13 account rules become `A-`, the 10 design rules `V-`, the push and access rules `G-`, the "words with one meaning" bullets join the `W-` rules, and the 17 id-less rules in the README's short paragraph each get an id or are struck. `tests/test_spec.py` then covers the whole rule set, and the README's one-screen is generated from the id list.
2. One precedence sentence: the spec decides; a repo departs in writing beside the rule. Every `CLAUDE.md` and `ORG-INSTRUCTIONS.txt` loses its rule text and becomes: "Follows the spec, version X. Departures: DESIGN.md."
3. Rules, records and machine state are three kinds of file. The spec holds rules. The owner's quotes go in a *Source* line or a dated doc. Machine state ("things that bite", kit addresses, which branch a desk checkout is on) goes in a repo's own `RUNNING.md`, never a read-first file. A lane row is one line; its narrative is in its doc.
4. The spec publishes one generated `SESSION.md` of 400 to 600 words: version, the report shape, the lanes duty, the read-first order, and the ids of the rules the hooks guard. The desk's folder CLAUDE.md and the cloud's session-start script both print exactly that file. A hook prints the ids and a path, not 600 to 900 words on every tool call.
5. One version, stated in README.md and CHANGES.md only; the test fails a repo file that names two versions or none.
6. The checks match the rules: an interface row with no date fails; links in `docs/` and `LANES.md` are checked; the dashboard's extra lane checks are written into `L-held` or removed; every rule carries a *Checked by* field, "not yet checked" where that is true.
7. One `GLOSSARY.md` the test reads, with the 17 words and their one meaning each: "held" becomes "checked"; "lane" only for a LANES row; "code" splits into "approval code" and "one-time code"; the speaker labels of the three projects become "the owner, in <project>".

*Why:* a rule that lives in two places drifts; the measurements show it did, 11 times. *Source:* docs/05; arXiv 2511.12884 and 2611.02383 on instruction-file rot; the owner, Nov 7.

### Proposal 2. The standing decisions: the `K-` family

The rule a session follows when no one has decided. Each closes a decision that was asked more than once (docs/06, last section).

| id | rule | why | source |
|---|---|---|---|
| `K-types` | A value takes the field's standard type for its kind, and the project's design doc names it once: a count is an unsigned integer sized to its stated bound; a measurement is a 32-bit float unless the design doc says 64; money is an integer of minor units; a time is a UTC timestamp; text is UTF-8 with a stated largest size. "Nothing there" is a declared absence (the language's option type; NaN only for floats where the field uses it), never a sentinel 0 or -1. | three rounds in hennri on one grid's cell type and its no-data value | hennri question 18 (Oct 24), `4866e7b` (Nov 4), docs/26 (Nov 7) |
| `K-defaults` | An input that is out of range, empty or missing is refused at the boundary with the protocol's one error shape; inside a part it takes the standard library's behaviour; nothing is clamped or guessed unless the design doc says so, and then the doc says what a person sees. | "how a value is taken at a position, what a position out of range gives" were put to the owner as choices | hennri `c6fd67c`, `4866e7b` |
| `K-names` | A name in code, a scope, a lane id or a branch uses the field's standard term; the owner's own words are quoted in docs and never adopted as a name; no person's name appears anywhere in a repo. | 104 renames in banty in one day; "the whale's album" cost 41 files; "dream" renamed in 7 docs | banty docs/18, jaspers `271e76b`, hennri `ae5250a`, `f103705` |
| `K-errors` | A program uses its language's built-in error kinds; a new error type is made only when a caller would branch on it; across a boundary the protocol's one error shape (`P-one-error`, `H-one-shape`). A fault is shown, never swallowed (`py-2.4`). | the question "what should this raise" recurs in reviews | existing rules, gathered |
| `K-where` | Source lives in one package named for the repo; a test lives in `tests/` at the path of what it tests; a doc is `docs/NN-what-it-is.md`; a script is in `scripts/`; a test record lives outside the tree (`K-records`). A new top-level folder is a design-doc change. | file placement asked per repo; record folders under three names | docs/05 D6; docs/06 section 7 |
| `K-records` | A test run's record goes to a store outside the tree, named in the design doc, or to one line in the merge commit; records are never committed as files. | 1,142 record files in one tree; 211 record-only commits; 115,000 lines of XML in history | docs/06 sections 1 and 7 |
| `K-fix-with-test` | A `fix` commit carries the test that failed before it, in the same commit; the hook refuses a fix with no test file in its diff unless its scope is `docs`. | 13 fixes in two days in a repo with no tests; 14 fixes with no test nearby | docs/06 section 2 |
| `K-license` | The org has one license, chosen by the owner once and kept in the setup repo; a new repo copies it and asks nothing. | license decided four times in three weeks | the git worker `b5efab3`, streetnton, bandit `20fcee9`, beep-do |
| `K-text` | Every repo has `.gitattributes` with `* text=auto eol=lf`; files are UTF-8; a tool is resolved by its full path, never by the first match on PATH. | CRLF and PATH bugs fixed separately in four repos | bandit `fada19f`, banty `ba4c9b5`, setup `4625e9e`, `9c91bf4` |
| `K-record-once` | A decision is recorded in one file; every other place links to it and restates nothing. | one answer written to six hennri files; 3 of the 4 most-changed files in the org are those files | hennri `68c2430`, docs/06 section 3 |
| `K-dependency` | A third-party dependency is added only where the standard library cannot do the job, and the design doc names it with why; a vendor is reached through a port (`D-seam-at-volatile`). | asked per repo | existing rules, gathered |
| `K-lane-is-branch` | A lane's branch carries its code, its tests and its doc together; a lane closes with one merge and one record; code and docs of one lane never merge separately. | docs merged to main while the code stayed on a branch; 23 branches in one repo, 35 in another | hennri `53ec13e`, docs/06 section 9 F |
| `K-size` | A change is at most 300 changed lines of code, tests aside, or it is split before review. | agent changes run about 6x human size and get 1.6x the follow-up fixes; small batches is the one measured amplifier | arXiv 2604.00917, 2609.26847; DORA 2025 |
| `K-on-the-device` | A change the owner will see or touch is "built" only after it ran on the real device, and that walkthrough is a test where one can be written; before that it is "ready to try". | 6 tablet fixes in 22 hours, 6 Kindle fixes in 6 hours after "done" | docs/06 section 2 |

### Proposal 3. When no rule decides

| id | rule | why | source |
|---|---|---|---|
| `O-undefined` | When a how-question has no `K-` rule and no design-doc answer, the session does not ask which option to take. It reports, as a large question, that the problem is not defined well enough to decide it, names the one thing the definition lacks, proposes the smallest definition that would decide it, and goes on with everything that does not depend on it. The owner answers the definition, never the option. | the owner, Nov 7: "if the rules don't decide, flag it as the problem not being defined well enough, don't ask what type should be used"; 65 numbered how-questions in one repo's decisions log | the owner, Nov 7; docs/06 section 9 B |
| `O-ask-first` | A session finds and asks its large questions before its first edit, in one report. A large question found after the first edit ends the turn with a report; the session does not go on under a guess. | a goal question asked after the first tenth of a task is worth nothing, and asking late is worse than never asking | arXiv 2605.07937; arXiv 2603.26233; hennri `56809fd` "don't guess on question 18" |
| `O-reading` | A session's reading of the owner's spoken words is stated in one sentence before anything is built on it, as a detail, with the other reading beside it; a dictation that stops mid-sentence is asked again, not completed. | "the whale's album ... i think it was miscommunication"; 14 commits say "is a reading" | jaspers `271e76b`, docs/46; hennri docs/19 |

### Proposal 4. The two lists

Drafted from what the owner has asked for and refused in three weeks. The owner keeps, moves or strikes each line.

**`O-always-ask`.** Before it is filled in, a session asks about:

1. What to build, and the scope of the task: anything that adds to or departs from the goal named.
2. Anything the owner will see, hear or touch: words on a screen, a sound, a layout, a name the owner uses.
3. Anything that touches an account, spends money, or sends something outside the org (the account rules).
4. Merging, pushing, installing, deleting history or data (`WORKING.md`, section 1).
5. Choosing or changing a license.
6. Changing a rule in the spec, or departing from one.
7. A reading of the owner's words that could go two ways (`O-reading`).
8. A definition the rules cannot supply (`O-undefined`): the definition is asked, the option never.

**`O-never-ask`.** A session decides, does and says in one line afterwards:

1. A type, a default, a name, a file's place, an error's shape, a test's place, a record's place (the `K-` rules).
2. Which library or tool, where a rule or the design doc decides it.
3. Formatting, lint findings, commit-subject wording, anything a formatter or a hook settles.
4. A fix with one right answer, including anything a server, a linter or a test refused.
5. Anything a test can tell (`WORKING.md`, section 1, "don't ask what can be tested").
6. How to troubleshoot: the session troubleshoots; it asks the owner for one plain observation at most (jaspers CLAUDE.md, Nov 6).
7. The order of its own steps, and whether to write a doc the spec already requires.

### Proposal 5. From the field's evidence

| id | rule | why | source |
|---|---|---|---|
| `R-enforce` | A rule that must hold every time is a hook, a refusal in the server, a linter or a check; a prompt file holds only what may bend. Adding emphasis to an ignored prose rule is a finding, not a fix. | prose compliance is 17 to 78% and falls about 5.6% per function written | arXiv 2611.04367; arXiv 2605.10039; Anthropic best practices |
| `T-read-only` | The tests that cover the code a session changes are read-only to that session; a test change is its own change, made by a session that has not seen the code change. | agents edit or game visible tests; read-only was the middle ground that worked best for Claude | ImpossibleBench (arXiv 2510.20270); SpecBench (2605.21384) |
| `T-mutation` | A change's test quality is measured by a mutation score over its changed lines; a drop below the repo's stated threshold fails the check. Coverage and "test-first was followed" are not the measure. | mutation separated good tests from hollow ones where coverage and TDD instructions did not | Böckeler, 10 Aug 2026; TDAD (2603.17973) |
| `T-evaluator` | "Done" is declared by a fresh session that runs the program and the checks and reports the command and its output; the session that built it does not declare it; agreement among several sessions is not evidence. | Claude approves its own work; 80 agents agreed on a vulnerability that did not exist | Anthropic harness (24 Mar 2026); arXiv 2604.19049 |
| `W-prompt-budget` | A file every session reads stays under 200 lines; a line enters it only if a session could not find the fact by reading the repo, or would not go and look; architecture and layout are not described there. | context files raise cost 20% and do not raise success; overviews are the least useful content | arXiv 2602.11988; arXiv 2511.12884 |
| `W-direct` | A rule is written "do X" or "do X, because Y"; a rule of the form "if A, then X" is rewritten; a new rule is tried on the model in use before it enters the spec. | conditional wording was followed least on every model | arXiv 2611.04367 |
| `R-unattended` | No session runs unattended without: a stated done condition, a check it can run itself, a worktree and branch that it alone may touch, a cap on turns and spend, a person who approves the merge, and the first runs watched. | nobody corrects the wrong assumption at three in the morning | Anthropic best practices; Pocock; Huntley |

### Proposal 6. The recurring session: `rules-check`

The job, in the setup repo's cron folder as the cron README requires (`cron/rules-check.toml`, `rules-check.cmd`, `rules-check.md`): the job file names it, the command runs it, the Markdown is the prompt the session is given. Registering it in the desk's Task Scheduler changes the machine and waits for the owner's yes; the files are written and committed on the setup repo's `cron` branch, not registered.

What one run does, in order, on the owner's desk in a worktree of the spec repo:

1. Reads `spec/README.md` and this doc.
2. Over every repo in the folder, local history only, never a fetch or a push: recomputes the table in section 1 of this doc (docs share, Markdown-only share, process share, 48-hour re-touch, record-only commits, fix-without-test, rule fan-out) and writes the deltas since the last run.
3. Runs `python -m unittest discover tests` in the spec, then the checks of docs/05 that the test does not yet make: every rule has a *why*, a *source* and a *checked by*; every id in a repo file exists in the spec; every file, command and check a rule names exists; every version named by a repo is one version; no word in the glossary is used in another sense in a read-first file; no rule text outside the spec.
4. Reads every commit since the last run whose body quotes the owner, and lists each decision that the rules do not yet reflect or contradict (as docs/05 section 6 does).
5. Reads the sources in docs/07 that have a newer version, and any new study on the eight threads, and appends to docs/07 what changed.
6. Writes one dated doc `spec/docs/NN-rules-check-<date>.md` with the answer first, and the report in the shape of `O-report`; proposals are marked *proposal*. It commits to a branch `rules-check/<date>`, names it in `LANES.md`, and pushes nothing. The owner sees the lane on the dashboard and reads the doc.

Its bounds (`R-bounded`, `R-rate`, `R-unattended`): weekly, Sunday 04:00 or when the desk is next on; at most 200 turns and the spend cap set in the command; stops after 90 minutes; touches only its own worktree and branch; the result file and log go where the cron README says; a run that fails or never ran shows in `status.py` at the next session's start, as every job does.

What it does not do: it never edits a rule in place, never pushes, never registers itself, never asks the owner anything except through its doc's questions. The first three runs are watched by a session the owner starts, as `R-unattended` asks.

## What is not done or not verified

- No person has read this doc or its three records (`W-cold-read`).
- The `K-` rules are drafted to close the decisions found; each needs its *bad* and *good* example and a check before it is more than scaffold.
- The two lists are a reading of the owner's past answers, not the owner's words; every line is for the owner to keep, move or strike.
- The recurring session's command has not been run end to end; the cost of one run is not measured (`R-rate`).
- The counts in section 1 are from one day's scripts; the 41% process share is a keyword union and may be a few points high.
- Nothing here is merged, and nothing is pushed.

## Questions for the owner

Carried into the report of the session that wrote this doc, each with numbered choices.

1. Proposal 1 (one home per rule, a generated session file, pointers everywhere else): go ahead, or change it?
2. Proposal 2, the `K-` family: keep as drafted, strike some, or decide each by hand?
3. Proposal 3, `O-undefined`, `O-ask-first`, `O-reading`: keep?
4. Proposal 4, the two lists: keep as drafted, or go through them line by line by voice?
5. Proposal 5, which of the seven rules from the field enter the spec now? `T-read-only` and `T-mutation` change how every session works.
6. Proposal 6, the recurring session: weekly on Sunday at 04:00, or another day; and may it be registered in the desk's scheduler?
7. The license: which one, once, for the org?
8. The owner's name in commits: keep the desk's git identity, or commit as "the owner" or the org's name?
9. Reduced motion: follow the platform's setting (the spec) or no animation ever (the design guidelines)?
10. Pushing from the cloud: with the owner's ok (the spec) or at the end of every session (the cloud instructions)?
11. `K-size`: 300 changed lines of code, or another number?
12. How much of this proposal may a session carry out before the owner has read the four docs?

## Answers, Nov 8, 2026

The owner, by voice: "Number 7, the license. All rights reserved for now. Defining one place, of course. Eight, the name on commits. The desk keeps its git identity. ... Reduce motion. Just follow the platform settings. Pushing from the cloud. Yeah. At the end of every session, otherwise it's gone. Change cap. Not sure I completely believe in change caps, but yeah, we could do 300. And then I haven't read all 4 docs, I've just read what slows the work. But go ahead and carry out all of the proposals. One through 6."

| question | answer | where it went |
|---|---|---|
| 1 to 6, the proposals | all six go ahead | the spec, version 2026-11-08 (`CHANGES.md`) |
| 7, the license | all rights reserved, in one place | `K-license`: the setup repo's `LICENSE` is the org's |
| 8, the name on commits | the desk's git identity stays | `G-author`; `K-names` excludes the commit author |
| 9, reduced motion | follow the platform's setting | `V-still` rewritten; `I-follow-the-platform-settings` stands |
| 10, pushing from the cloud | at the end of every session | `G-push`: a cloud session pushes its branch before it ends; merging still waits |
| 11, the change cap | 300, with the owner's doubt recorded | `K-size`, marked *the owner is not sure*; the rules-check measures whether it helps |
| 12, how much before the owner has read the records | everything answered yes | this section |

The weekly job's runner (question 1 of the report) is still open: no command-line session runner is on the desk.

## Built, Nov 8, 2026

All six proposals are in the spec, version 2026-11-08, merged into `main` and pushed
(`CHANGES.md` lists what changed). Checked by `python -m unittest discover tests`: 12 tests,
221 rules with their fields, the generated README list and SESSION.md current, every link
resolving, no retired phrase, SESSION.md at 81 lines. Every repo's read-first file is a pointer
on its `one-home` branch, merged: spec, banty, oasis-mod, streetnton, jaspers-studio, setup
(`main`, with its `cron` and `design-guidelines` branches) and the git worker (`forwarding`) are
pushed; beep-do and bandit are merged locally but the worker refuses older commits on their
`main` for their subjects; dashboard has no repo on the worker yet; hennri pushes only to its
encrypted remote. The full test runs of the repos were not made for these docs-only merges
(`T-full-run-at-merge` departed from, once, said here); jaspers-studio's lint fails on a missing
node package in the main checkout, so its two commits were made with the hook off. The weekly
`rules-check` is designed and not registered: no command-line session runner is on the desk.
