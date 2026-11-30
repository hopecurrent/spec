# Review, Nov 7, 2026: are the rules, the prompts and the owner's decisions consistent?

**Reader.** The owner, deciding what to merge and what to strike; later, a session cleaning up one of the places named here. After reading, the reader knows every place where two rules disagree, where one rule is written twice, where a reference is stale, and which words carry more than one meaning.

**Status.** A record, read-only, written by a session on 2026-11-07 for the study in [docs/04](04-what-slows-the-work.md). No person has read it. Every line names a file and a line number as it stood that day.

**Publication.** Personal names and machine paths are restated generically in this copy.

The owner, 2026-11-07: "a process that goes through those rules that are written and my decisions and make sure that it's all consistent. Because it's an additive process, so I'm not sure everything's been checked along the way. I'm starting to feel like even the prompts themselves are getting a little haywire."

Scope read in full: the spec (README, WORKING, DESIGN, CODE-STANDARDS, PROTOCOLS, INTERFACE, CHANGES, LANES, docs/01 to 03, tests/test_spec.py), hopecurrent/CLAUDE.md, ACCOUNT-RULES.md, use-case-push-approval.md, setup-design/DESIGN-GUIDELINES.md, setup-cron (ORG-INSTRUCTIONS.txt, AGENTS.md, AI.md, ADMIN.md, SECURITY.md, README.md, settings.json, session-start.sh, session-guard.sh, cron/README.md), both hooks, `the session settings`, the org's session settings, and the CLAUDE, AGENTS, DESIGN and LANES files of bandit, banty, beep-do, dashboard, hennri, jaspers-studio, oasis-mod, streetnton and setup (main, via `git show`), plus hennri docs/03, 04 and guidelines, jaspers docs/01, 04, 08 and the dashboard's `lanes.py`. Paths are relative to the org folder unless they start with `~`.

A binding rule can live in any of seven places today, and the newest change always lands in the layer closest to the owner (a `CLAUDE.md`), not in the spec. The result is 14 pairs of rules that cannot both be followed, 11 rules stated in two or more places with different details, 13 stale references, 115 rules of which 51 have no *why* and none is checked by a program, and 17 words used in more than one sense. A desk session in hennri reads about 6,200 words of instruction before its first edit, and about 20,700 in jaspers-studio; a cloud session gets no report shape, no account rules and no design rules at all. The fix is structural, not a round of edits: one home per rule, one precedence sentence, rules separated from records and from machine state, one generated session file delivered the same way on the desk and in the cloud, one version stated once, and a glossary a test can read.

## 1. Contradictions: two rules that cannot both be followed

| # | Rule A | Rule B | Note |
|---|---|---|---|
| C1 | spec/README.md:30 "no session uses a question card"; spec/WORKING.md:89-90 "no second question in a box under the report, and no question card, whether the program's own or a drawn one" | CLAUDE.md:34-37 "The yes for the next step may also be the one question in the small box under the report ... 'It's okay to use those little cards'" | Owner changed the rule on 11-07; the spec (version 11-06) was not updated. Both files claim to bind "every session". |
| C2 | CLAUDE.md:26-29 "ask all of its questions in the text of the message, each with its own numbered choices" | jaspers-studio/CLAUDE.md:282-285 "a report asks at most one question, in the small box under it, with one or two buttons. Everything else a session decides itself ... This departs from the spec's numbered choices" | Same owner, same day (Nov 7, "I just want the buttons to click ... This is too much"). A desk session in jaspers-studio receives both. |
| C3 | jaspers-studio/CLAUDE.md:286-290 "every question on a card has a last choice, 'Let me say something'" (Nov 6) | spec/WORKING.md:95 Nov 6 "Stop using cards everywhere"; CLAUDE.md:37-38 "Never use the big question card" | A rule about how to build cards sits beside a ban on cards, inside one file. |
| C4 | spec/WORKING.md:44-45 "Merging, pushing and installing wait for the owner's final ok (Jasper, Oct 30)" | jaspers-studio/CLAUDE.md:242 "Don't regress; otherwise commit, bring it into `main` and install it on the Pi, without asking (the owner, Oct 28)" | Oct 28 vs Oct 30 quotes from the same project; the repo kept the older one. Also jaspers-studio/CLAUDE.md:768 "Installing waits for the owner's ok" for the tablet. |
| C5 | spec/WORKING.md:44-45 (pushing waits for the ok) | setup-cron/ORG-INSTRUCTIONS.txt:29-31 "Commit as you go. Push before the session ends"; :33 "Work on main unless told otherwise" | Every cloud session is told to push to main without asking. |
| C6 | spec/INTERFACE.md:94-96 `I-no-low-level` "never handed a command ... in a session's reply"; spec/WORKING.md:28-30 "never asks the owner to run something ... or type a command" | setup-cron/AI.md:14 "Hand those over ready to paste"; AI.md:25-32 install one-liners in code blocks; ORG-INSTRUCTIONS.txt:11-13 "ask them to run org-approve <code>"; session-guard.sh:17 prints a curl install line; spec/WORKING.md:493 itself: "A new machine first needs `org-approve <code>` on a desk"; use-case-push-approval.md:19 | The access flow is built on the owner typing a command. The spec names the gap once (WORKING.md:491-492 "an open question") but the rule is stated absolutely. |
| C7 | spec/WORKING.md:39-42 "Nothing goes in a session's memory"; spec/README.md:23 | `the session memory file` exists with three memory files, e.g. hopecurrent-org-repo-conventions.md, 40 lines of rules and decisions | The auto-memory holds org rules (push gate, the owner's identity, "never close those two again") that the spec says belong in docs. |
| C8 | spec/WORKING.md:456-460 commit subject `type(scope): description` with the server's regex | ORG-INSTRUCTIONS.txt:58-60 `"type: description"` ... "Optional scope and bang are allowed"; streetnton/CLAUDE.md:32 "`type: description`" | Same server rule, three wordings; the ORG text omits the one-word-scope limit (`[a-z0-9-]+`) the spec states. |
| C9 | spec/WORKING.md:469 SPDX line in "every `.py`, `.js` and `.ts` file" | the git worker/rules.example.json:27 `["ts","js","go","rs","py"]`; ORG-INSTRUCTIONS.txt:63 ".ts .js .go .rs .py"; banty/DESIGN.md:15-16 "all code ... also .mjs, .cjs, .tsx, .rs, .sh, .html, .css"; streetnton/CLAUDE.md:30 "Every file" | The spec omits `.rs` and `.go`, which the server refuses; hennri is a Rust repo. |
| C10 | setup-cron/SECURITY.md:38 "A code is not a secret, but relay it to a person word for word" | use-case-push-approval.md:38 "the pending code is the only thing written to disk, and it is not a secret" vs spec/WORKING.md:493 "The key's touch may type its one-time code: never repeat it" | Two "codes": the 8-char approval code (relay it) and the YubiKey OTP (never repeat). Same word, opposite rules (section 7). |
| C11 | jaspers-studio/CLAUDE.md:61-63 "The owner is never called by name (Nov 7) ... the docs, the code, its comments, the tests and the commit messages" | jaspers-studio/docs/01-values.md:45, docs/04-technical-guidelines.md:60, docs/08-glossary.md:69 "Refer to the owner by name" / "By name, always"; oasis-mod/CLAUDE.md:25 "Commits ... are made as the owner"; the session settings:14 `user.name=the owner`; spec/WORKING.md:23,462,479 "(the owner, Oct 31 ...)" | Rule changed Nov 7 in one file; three docs in the same repo and the org's commit identity still name the owner. Scope unclear (jaspers-only or org). |
| C12 | spec/DESIGN.md:128 "Reduced motion is the default"; INTERFACE.md:90-92 `I-follow-the-platform-settings` (reduced motion is followed) | setup-design/DESIGN-GUIDELINES.md:38 `V-still` "No animation." | Follow-the-setting vs none-ever. |
| C13 | setup-cron/ORG-INSTRUCTIONS.txt:49-50 "Read the README first when you enter a repo" | every repo CLAUDE.md:1 "Read this before touching anything"; spec/README.md:7 "Read this page first"; jaspers-studio/CLAUDE.md:79 "Read it first when coming back" (docs/11) | Four different "read first" files. |
| C14 | spec/WORKING.md:304-308 maintain check = "run `cron/status.py` from the `setup` repo's main" | hennri/docs/guidelines/LOOPS.md:80 maintain check = `uv run python -m pytest -q`; hennri/CLAUDE.md:25 full check = `bash check.sh`; hennri/CLAUDE.md:13 "CONTEXT.md, LOOPS.md and AGENDA.md before any next step" | Three different first commands for a hennri session. |

## 2. Duplicates with drift

| # | Rule | Places (count) | Drift |
|---|---|---|---|
| D1 | The report shape (150 words, Last step / Blockers / Large questions / Details / Next step) | spec/README.md:27-30; spec/WORKING.md:58-96 (4 rules); CLAUDE.md:7-39; hennri/CLAUDE.md:7-9; spec/docs/01 (record) = 4 live copies | README says "the last step, the questions, the next step"; WORKING `O-report` says the same; CLAUDE.md adds "and how it was checked" to Last step and "Large questions and details are left out when there are none" (WORKING.md:98-99 marks that a *proposal*). |
| D2 | Lanes table and its rules | spec/WORKING.md:324-340; spec/README.md:81-82; CLAUDE.md:70-84; dashboard/DESIGN.md:51-66; spec/docs/02:29-54; every LANES.md preamble (10 files) | CLAUDE.md says "`whose` is `owner` (a question for the owner) or `session`"; WORKING says a lane is "opened, started and closed by a commit"; CLAUDE.md says "Before you start work, write or change your lane's row" (no commit). Dashboard's `lanes.py:133-137` adds checks the spec does not state (waiting-on-nothing; only a *session's* in-progress lane needs a branch). |
| D3 | "Never hand the owner a command" | spec/WORKING.md:23-30; spec/INTERFACE.md:37-38, 94-99; spec/DESIGN.md:145-148; spec/README.md:13-15; banty/CLAUDE.md:92; beep-do/CLAUDE.md:20-22; oasis-mod/CLAUDE.md:22-23; dashboard/CLAUDE.md:25 = 9 statements | INTERFACE.md:97-99 adds the exception ("one broad action ... a voice or whistle shortcut offered afterwards"); the others state it absolutely. |
| D4 | Words: one meaning, standard term, whole sentences | spec/WORKING.md:120-176 (`W-standard-term`, `W-defined-first`, `W-literal`, `W-whole-sentence`); CLAUDE.md:56-68 "Words with one meaning ... Not yet a rule in the spec" | CLAUDE.md says it is not yet a rule while WORKING.md has four rules covering it; CLAUDE.md adds "never use a word that names something in the project in any other sense", which no `W-` rule says. |
| D5 | The short version of the spec | spec/README.md:10-49 (one screen); beep-do/CLAUDE.md:18-41 (copy of the 10-31 version); banty/CLAUDE.md:90-100 (5 lines); hennri/CLAUDE.md:7-9 | beep-do's copy lacks the 11-04 to 11-06 lines (tests, lanes, reports). |
| D6 | Test records | spec/WORKING.md:357-383 (7 rules); jaspers-studio/CLAUDE.md:52-55; jaspers docs/04 "Record what you see" | jaspers keeps `test-runs/`, every other repo `records/<date>/`. |
| D7 | When tests run (merge run vs release run) | spec/WORKING.md:440-452; jaspers-studio/CLAUDE.md:246-264 (290 words for the same rule) | jaspers adds "A session also runs by hand the tests that touch what it changed, release ones included" and the tablet-may-fail exception. |
| D8 | Push rules of the server | spec/WORKING.md:456-466; ORG-INSTRUCTIONS.txt:56-68; jaspers docs/04:100-107; jaspers CLAUDE.md:843-853; streetnton/CLAUDE.md:30-32; memory file | Subject length "under 10 or over 1024" only in spec; LICENSE+CODE_OF_CONDUCT at root only in ORG-INSTRUCTIONS; 5 MB only in ORG-INSTRUCTIONS; AKIA refusal only in spec/jaspers. |
| D9 | Account-action triggers | CLAUDE.md:44-45 "a browser action, Cloudflare's tools, `wrangler`, `gh`, `aws`, `git push`" | ACCOUNT-RULES.md:4-6 adds `cloudflared`, `npm publish`, "a `curl` that writes"; `~/.claude/hooks/account_rules.py:3-6` adds "a desktop action" and `npm login/adduser/token` | Three lists, three lengths. |
| D10 | Design-guideline trigger | CLAUDE.md:51-53 "before each edit to a file that draws a screen and before each artifact is published" | DESIGN-GUIDELINES.md:19-22 adds "every cloud session by ORG-INSTRUCTIONS.txt"; hook adds `mcp__visualize__show_widget` | ORG-INSTRUCTIONS on setup `main` has no such line (only the unmerged `design-guidelines` branch does). |
| D11 | The README's claim (spec/README.md:65-66) that `tests/test_spec.py` holds the one-line list to the files | Verified: 83 bold-stated rules + 22 table ids all match. But rules "Without ids" (README.md:238-250, 17 rules) are outside the check by design, and the `V-` family (DESIGN-GUIDELINES.md:28-39, 10 ids) is a rule family with ids that no test and no README list knows. The test also only reads `FILES + README + CHANGES` for links (test_spec.py:123), so docs/ and LANES.md are unchecked. |

## 3. Stale references

| # | Where | Says | Reality |
|---|---|---|---|
| S1 | CLAUDE.md:50-51 | "`DESIGN-GUIDELINES.md` in the `setup` repo, on its `main` since 2026-11-07" | `git -C setup ls-tree main` has no such file; it exists only on branch `design-guidelines` (setup-design). `design_rules.py:18-19` says the opposite: "until that branch is merged". |
| S2 | setup-design/DESIGN-GUIDELINES.md:21-22 | "every cloud session by `ORG-INSTRUCTIONS.txt` in this repo" | The line exists only on the unmerged branch; setup `main`'s ORG-INSTRUCTIONS.txt is identical to setup-cron's and has no design line. |
| S3 | spec/LANES.md:16 | lane `rules-decide` doc `docs/04-what-slows-the-work.md` | Did not exist at the time of reading; written by the same session later that day. |
| S4 | spec version headers | README.md:3 "Version 2026-11-06"; WORKING.md:3 "version 2026-11-06"; DESIGN.md:3, CODE-STANDARDS.md:3, PROTOCOLS.md:3 "version 2026-11-04"; INTERFACE.md:3 "version 2026-10-31" | Five files, three versions. Repos: hennri, banty, dashboard, oasis-mod name 11-06; beep-do names 10-31 (CLAUDE.md:3, DESIGN.md:3); hennri/DESIGN.md:3 names 11-04 while hennri/CLAUDE.md:3 names 11-06; bandit, streetnton, jaspers-studio, the git worker, setup name no version at all (README.md:275 requires it). |
| S5 | spec/CHANGES.md:37-41 (2026-11-05 entry) | `O-answer-where-asked` "every question has its own choices, all on one card" | Dated record, but it describes a rule that was reversed the next day; a reader of CHANGES alone gets two opposite rules for one id. |
| S6 | LANES files vs git (`L-held`) | setup main LANES names `forwarding`, `commit-hook` | Unmerged also: `design-guidelines`, `passkey` (2 unnamed). bandit: `claude/yubikey-sign-in-47937a` unnamed. banty: 7 unmerged branches, 0 named. oasis-mod: `claude/weather-home-app-mod-66fd16` unnamed. hennri: `claude/blimp` unnamed. jaspers-studio: 8 unmerged branches, 1 named (`claude/fuji-tether-ios-port-215516`), 7 unnamed. the git worker: no LANES.md at all; 4 unmerged branches. |
| S7 | jaspers-studio/LANES.md:16 | row `no-pi` | 11 cells instead of 7 (two rows spliced); `dashboard/lanes.py:72-75` raises `LanesError` on it, so the org picture shows this repo as not holding. |
| S8 | beep-do/CLAUDE.md:3; beep-do/DESIGN.md:3 | "version 2026-10-31" | Three versions behind; its "short version" (lines 18-41) predates the `T-`, `D-`, `O-`, `L-`, `W-` families. |
| S9 | spec/INTERFACE.md:165 | ARIA Authoring Practices Guide "not yet checked" | `test_spec.py:95` skips rows with no date, so a never-checked guideline passes "checked within 90 days" (README.md:18-19, 295-296). Other rows: all checked 2026-10-31, due 2027-01-29, not overdue. |
| S10 | spec/WORKING.md:3-5; DESIGN.md:3-6 | "First written in Jasper's Street Studio (`CLAUDE.md`, "Guidelines"; `docs/04`; `docs/17`...)" | jaspers-studio/CLAUDE.md still carries the full "Guidelines" section (lines 221-866) the spec was lifted from; hennri docs/03:43-47 records the owner saying "that should reference the org's repo" (Nov 4). jaspers-studio/CLAUDE.md names the spec once (line 284) and gives no version. |
| S11 | setup-cron/README.md:67 | "`settings.json` ... copied to `the session settings`" | `the session settings` on this desk holds the two PreToolUse hooks and no SessionStart/UserPromptSubmit hooks; the cloud and desk settings have diverged, and neither file mentions the other. |
| S12 | hennri/CLAUDE.md:7-9 | "Versions 2026-11-05 and 2026-11-06 ask nothing of the tree" | 11-06 added `L-in-the-source` (LANES.md in every repo) and 15 `W-` rules for docs; hennri has LANES.md, so the claim is false for both. |
| S13 | spec/README.md:300-302 | "Hennri (`hennri/docs/guidelines/`, `PROTOCOLS.md`, `CONVENTIONS.md`, `LOOPS.md`, `WEIGHT-BEARING.md`)" | hennri/docs/guidelines/CONVENTIONS.md:3-6 now says "The spec's rules are the rules; this file keeps only what is Hennri's own" (fine), but LOOPS.md:75-87 still carries the full "Picking the work up" list that WORKING.md:302-313 duplicates with different steps (see C14). |

## 4. Prompt layering: what a session receives

**Desk session, in repo X (Claude Code on this PC):**

| layer | file | words | loaded how |
|---|---|---|---|
| 1 | hopecurrent/CLAUDE.md | 914 | automatic |
| 2 | X/CLAUDE.md | hennri 606, banty 1,011, bandit 1,132, beep-do 612, dashboard 315, oasis-mod 190, streetnton 333, **jaspers-studio 15,140** | automatic |
| 3 | auto-memory MEMORY.md + 3 memory files | ~700 (one file read: 480) | automatic |
| 4 | spec/README.md | 3,960 | by instruction ("read before any change"); not injected |
| 5 | spec's five files | 16,563 | by instruction ("read them in that order the first time") |
| 6 | ACCOUNT-RULES.md via hook | 616 + ~35 wrapper, **re-injected on every account action** | hook (settings.json:16-27) |
| 7 | DESIGN-GUIDELINES.md via hook | 916 + ~30 wrapper, **re-injected on every visual edit or publish** | hook (settings.json:28-38) |
| 8 | X/DESIGN.md, X/LANES.md, X docs "read in this order" | hennri DESIGN 3,921; jaspers DESIGN 7,526; hennri LANES ~2,900 | by instruction |

Minimum before the first edit in hennri: 914 + 606 + 700 + 3,960 = **6,180 words** of instruction, 22,743 with the five spec files, 26,664 with DESIGN.md. In jaspers-studio: **20,714** before the spec. A session editing ten `.html` files reads DESIGN-GUIDELINES ten times (9,160 words).

**Cloud session:** ORG-INSTRUCTIONS.txt (524) + repo list, then AGENTS.md/CLAUDE.md of the repo, then the spec by instruction. No ACCOUNT-RULES, no DESIGN-GUIDELINES, no report shape (CLAUDE.md is desk-only; spec/docs/01:179-180 admits this: "to none on another machine").

**Instructions repeated across layers** (counted above): the report shape (4 places), never-a-command (9), lanes (6 + 10 preambles), words (2), push rules (6), read-the-spec-first (every CLAUDE.md + ORG-INSTRUCTIONS:51-55 + README:7).

**Overrides:** CLAUDE.md:34-39 overrides spec `O-answer-where-asked` (small box allowed); jaspers-studio/CLAUDE.md:282-285 overrides both; jaspers-studio/CLAUDE.md:242 overrides spec on installing; ORG-INSTRUCTIONS:29-34 overrides spec on pushing; DESIGN-GUIDELINES `V-still` overrides DESIGN.md section 4 on motion. The precedence rule exists (README.md:4-5 "where the repo's own docs say nothing, the spec decides") but no layer says whether CLAUDE.md (folder) or the spec wins when they disagree, and CLAUDE.md is the newer one in every case.

**Owner quotes used as the rule rather than a rule with a source** (the rule text is the quote): CLAUDE.md:32-34 (a cut-off quote), CLAUDE.md:36-37, :45-46, :53-54, :59-60; ACCOUNT-RULES.md:25-26 ("It's too important"; then "can you update it for me"), :34-35, :38-40; WORKING.md:9-14, 23-26, 46-51; jaspers-studio/CLAUDE.md:238-241, 271-290 (every bullet opens with the quote). Count in CLAUDE.md alone: 6 quotes in 85 lines.

**Notes-to-self and conversation fragments (not rules):**

- CLAUDE.md:51 "On this desk the `setup` checkout is on another branch, so the file is read from `setup-design` beside it" (desk state, not a rule).
- CLAUDE.md:39 "the little ones were allowed on 2026-11-07" (history).
- WORKING.md:478-482 the three-clone credential story; :496 "Hennri's `.githooks/pre-push`"; :503-527 "Things that bite on these machines" (a troubleshooting log inside the spec: `netstat -ano`, MSYS2 env line, Edge screenshot command).
- WORKING.md:92-94 "Cards were tried next, and one sent three times and showed nothing" (incident narrative in a rule's *Why*).
- ACCOUNT-RULES.md:20 "`TABLET_KEY`, the tunnel's token, the Pi's token" (jaspers-specific names in an org rule; README.md:292 "The spec names no project").
- DESIGN-GUIDELINES.md:12-13 the Kindle "House" anecdote as the preamble; :79-81 "I'm realizing there's probably no way for you to check things".
- setup-cron/cron/README.md:40-41 "the daily task runs from the `hopecurrent\setup-cron` worktree: move the task before removing that worktree".
- jaspers-studio/CLAUDE.md:654-853 "Working on the kit": IPs, serial numbers, adb paths, account ids, 200 lines of operational state inside the read-first file.
- hennri/LANES.md rows of 150-300 words each (e.g. line 12, 20, 42) are progress logs, not lane rows.

## 5. Rules with no "why" or no check, by family

Counted from the bold-stated rules; README.md:252-267 defines the fields.

| family | rules | no *Why* | no *Source* | no *Checked by* field at all | says "Not yet checked" | with bad/good |
|---|---|---|---|---|---|---|
| O | 4 | 0 | 0 | 0 | 4 | 0 |
| L | 2 | 0 | 0 | 0 | 1 | 0 |
| W | 15 | 0 | 0 | 0 | 15 | 15 |
| T | 5 | 0 | 0 | 0 | 5 | 0 |
| D | 10 | 2 (`D-published-types`, `D-ports-table`) | 0 | 0 | 9 | 0 |
| R | 7 | 6 | 0 | **7** | 0 | 0 (one shared bad/good paragraph) |
| py (table) | 12 | 3 (`py-2.17`, `py-3.15`, `py-3.18`) | n/a | all (table has no column) | — | 0 |
| rs (table) | 10 | 6 | n/a | all | — | 0 |
| P | 11 | 9 | 0 | **11** | 0 | 0 |
| E | 5 | 4 | 1 (`E-change-together` has one; `E-experimental` is itself a *Proposal*) | 4 | 1 | 0 |
| H | 10 | 8 | 6 | **10** | 0 | 0 |
| S | 1 | 0 | 0 | 0 | 1 | 0 |
| I | 13 | **13** | **13** | **13** | 0 | 0 |
| V (outside spec) | 10 | 0 (sources section) | 0 | 10 | — | 0 |
| **total** | **115** | **51** | **20** | **55** | **36** | **15** |

Of 115 rules, 0 are checked by a program in the spec repo. The only enforced checks are: the README list matches the files; links in 7 files resolve; INTERFACE dates (which skip empty rows).

**Checks that test something different from the rule:**

- `I-current` / README.md:295-296 "every platform guideline ... checked within 90 days" vs test_spec.py:95 `if day is not None` (never-checked passes).
- README.md:294 "every link between the files resolves" vs test_spec.py:123 (five files + README + CHANGES only; LANES.md:16 points to a missing doc, docs/* unchecked).
- `L-held` (WORKING.md:334-336) "a session's lane in progress names a branch git has; every branch not merged into `main` is named by a lane" vs CLAUDE.md:82-83 "Every branch that is not merged is named by a lane in progress" vs `lanes.py:133-137` which also fails "waiting and says on nothing" (stated nowhere) and requires a branch only when `whose == session` (CLAUDE.md does not say "session's").
- `O-report` *Checked by* "a count of the words and a match of the names": the names it would match (CLAUDE.md:14-18) differ from WORKING.md:58-60 ("the last step ... the questions ... the next step") and from the example at WORKING.md:102-106.
- `T-release-marked` says checked by "Jasper's `tests/test_standards.py`" but WORKING.md:413 "*Not yet checked elsewhere*" while dashboard, banty and hennri each have their own `test_standards.py` that do not check release marks.

## 6. Owner decisions in docs that the rules do not reflect, or contradict

| # | Decision (where recorded) | Rule state |
|---|---|---|
| O1 | Nov 7, "It's okay to use those little cards, just not the big ones" (CLAUDE.md:36-37) | spec `O-answer-where-asked`, README one-screen, LANES `no-cards` lane ("done") all still say no card of any kind. |
| O2 | Nov 7, "I just want the buttons to click ... This is too much" (jaspers-studio/CLAUDE.md:282) | Recorded as a repo departure; spec and CLAUDE.md still require every question numbered in text. The owner's words were about reports generally. |
| O3 | Nov 7, "Always do it yourself if you can" (jaspers-studio/CLAUDE.md:276-281) | In one repo only; ACCOUNT-RULES rule 8 carries the exception but not the rule; spec WORKING section 1 has only the older "asks for the yes and does the step itself". |
| O4 | Nov 6, "don't ask me to troubleshoot ... ask me for one plain thing" (jaspers-studio/CLAUDE.md:271-275) | Repo only; not in `O-` rules. |
| O5 | Nov 7, "I do not want to be called by name" (jaspers-studio/CLAUDE.md:61) | Repo only; contradicted by jaspers docs 01/04/08 (C11); the org commits under the owner's git identity (settings.local.json:14, oasis-mod/CLAUDE.md:25, memory). |
| O6 | Nov 4, "I do want to make the Claude-specific stuff more LLM-generic" (hennri/docs/03:30; WORKING.md:46-51) | Since then: two new Claude-only hooks (`~/.claude/hooks`), `AskUserQuestion` named in CLAUDE.md:38, the report shape lives in a `CLAUDE.md`. README.md:325-327 still lists it as "not yet written". |
| O7 | Nov 4, "that should reference the org's repo. I want to consolidate everything to use the org's stuff" (hennri/docs/03:44-46, about jaspers-studio) | jaspers-studio/CLAUDE.md names no spec version and keeps 650 lines of Guidelines the spec absorbed. |
| O8 | Nov 4, "Share the scaffolding: yes" and "a separate repo ... coding guidelines, testing guidelines, test frameworks" (hennri/docs/03:20-21, 49-57) | README.md:328-332 lists it; meanwhile dashboard/CLAUDE.md:30-31, dashboard/DESIGN.md:38,45-49, banty/DESIGN.md:36-42 record 5+ hand copies of Hennri's `lint.sh`, `check.sh`, `run.py`, `org-check.sh`, hooks ("waiting for the org's tooling repo"), against `D-no-twice`. |
| O9 | Nov 4, "sections about language, intent ... a validator on the cultural attitude" (hennri/docs/03:36) | Listed as not yet written (README.md:333-335); bandit's `VOCABULARY.md` + hook and banty's `terms.py` are two repo-local versions of the smallest piece, neither referenced from the spec. |
| O10 | Nov 5, "Also one page" for the dashboard of blockers and questions (spec/docs/01:191-193), then Nov 6 the questions were taken off the page (dashboard/CLAUDE.md:10-12, DESIGN.md:71-72) | docs/01 still says "The page is not designed or built" and ends "Do it here"; nothing records that the blockers half was dropped too. |
| O11 | Nov 6, "I need a set of rules to be checked every single time any action is taken that has to deal with accounts" (ACCOUNT-RULES.md:6-7) | Desk only (user settings hook); cloud sessions, which do `git push` on every turn (ORG-INSTRUCTIONS:29), get no account rules. |
| O12 | Nov 7, "they have to be checked whenever any visual interface is being done" (DESIGN-GUIDELINES.md:14-15) | Desk only; the cloud line is on an unmerged branch (S2). INTERFACE.md section 7 "Before any change the owner will use" is a second, older checklist for the same moment. |
| O13 | Nov 4, "a release is built on a build machine and copied ... never a checkout" marked *Reading* (WORKING.md:497-501) | jaspers-studio/CLAUDE.md:47-48 still commits `control/dist/` and :694-705 installs by `git archive ... | ssh photos 'tar -x'`, with no departure written in jaspers DESIGN.md as WORKING.md:500-501 requires. |

## 7. Terminology: one word, more than one sense

| word | senses | where |
|---|---|---|
| **held / holds** | (a) a test enforces a rule or part (WORKING.md:279,346; hennri/CLAUDE.md:39 "Held", dashboard/CLAUDE.md:27 "Not yet held", hennri CONVENTIONS.md:8 "Held by"); (b) renamed "checked by" in the spec (CHANGES.md:14-16) but `L-held` keeps the name; (c) CLAUDE.md:65-66 says not to use "held" for a test at all ("say 'it waits' or 'it was stopped'"); (d) "ejecting is held" for a stopped action (beep-do/DESIGN.md:43); (e) "a print held while it turns" (jaspers CLAUDE.md:787) | 26 uses in spec README/WORKING/DESIGN alone |
| **lane** | (a) a row in LANES.md (spec); (b) "an engine lane: one at a time in `check.rs`..." = a file-ownership convention (hennri/LANES.md:31-33); (c) banty "lane L0 / L2" of the operational guide (banty/DESIGN.md:8-9); (d) "the lanes that run at once" (banty/CLAUDE.md:30); (e) bandit's lane referenced by jaspers LANES:26 as "bandit's lane for it" (a waits-on across repos, which `lanes.py` cannot resolve) | |
| **record** | (a) JUnit XML test record (WORKING.md:360); (b) every dated doc "is a record" (`W-status`, WORKING.md:220); (c) "Research record", a doc kind (WORKING.md:204); (d) "a record in 'not done or not verified'" (`W-cold-read`); (e) "Leave a record: the date, the item..." = a log entry (WORKING.md:312); (f) "the Archive" of a photo (jaspers) | |
| **proposal** | (a) a marker on a rule awaiting the owner (WORKING.md:36-37); (b) a doc kind/title ("Proposal, Nov 6, 2026"); (c) hennri `docs/PROPOSALS.md` list; (d) "Vulkan proposal" (a model doc); (e) "larger designs as proposals" (what a background process may do, WORKING.md:317); (f) INTERFACE.md:60 "(*proposal*)" on a number inside a rule that is otherwise in force | 12 uses in WORKING.md |
| **card** | (a) the app's question card (`AskUserQuestion`); (b) the "small box" under a report, also called "little cards" (CLAUDE.md:36); (c) a card drawn by a session (WORKING.md:90); (d) the camera's SD card (jaspers docs/04:10); (e) a gallery card in the admin page deck (jaspers docs/18:40); (f) a GPU card (hennri DECISIONS:1477); (g) the owner's 129 "cards" of Oct 22 (jaspers docs/09:5) | |
| **code** | (a) the 8-character approval code, "not a secret, relay it" (SECURITY.md:38); (b) the YubiKey one-time code, "never repeat it" (WORKING.md:493); (c) QR code (jaspers throughout); (d) source code | C10 |
| **spec / specification** | (a) the org spec repo; (b) bandit's `specs/` "microspecs" (bandit/CLAUDE.md:6-7); (c) banty's "three specifications"; (d) "Specification", a doc kind (WORKING.md:200); (e) `test_spec.py` | |
| **check** | (a) `check.sh`, the full run; (b) `org-check.sh`; (c) "checked by", a rule's enforcement; (d) a guideline "checked" on a date (INTERFACE section 5); (e) "the maintain check"; (f) `--check` of the installer; (g) a session "checks each rule" (ACCOUNT-RULES) | |
| **port** | (a) a dependency seam (DESIGN section 5); (b) a TCP port (`camera_port`, jaspers CLAUDE.md:338; dashboard/DESIGN.md:35 "the org's folder and the port") | dashboard/DESIGN.md:35 uses both senses in one row |
| **root** | (a) Composition Root; (b) repo root (`LANES.md` at its root); (c) banty "the root: the software the organization runs on" (banty/CLAUDE.md:37); (d) root of trust (the git worker docs/01); (e) `ROOT_SECRET` | |
| **store** | (a) hennri "shared stores" in a core; (b) bandit "the store is static files"; (c) `FsStore`, `KeyStore` ports in banty | |
| **release** | (a) release run / release test (`T-release-marked`); (b) release tag; (c) bandit signed release; (d) `release` protected branch (rules.example.json:3) | |
| **hook** | (a) git hooks (`.githooks/`); (b) Claude Code hooks (`~/.claude/hooks`, SessionStart); (c) "widen the hook" (WORKING.md:462) | CLAUDE.md:43 and WORKING.md:467 use the word for different programs |
| **guidelines** | (a) platform HIG (INTERFACE section 5); (b) hennri `docs/guidelines/`; (c) `DESIGN-GUIDELINES.md`; (d) jaspers CLAUDE.md "Guidelines" section; (e) "the maker's own guidelines" (CODE-STANDARDS section 1); (f) beep-do "The guidelines moved to the spec" | |
| **session** | (a) an AI session (WORKING.md:46); (b) "a tab's session storage" (SECURITY.md:12); (c) "sign-in session" (ACCOUNT-RULES rule 7) | |
| **the owner / Jasper / Hennri** as speaker labels | WORKING.md:10 "(Jasper, Oct 24 ...)", :12 "(the owner, Nov 4 ...)", :119 "(Hennri, Oct 25 ...)" are all the same owner speaking in different projects, while "Jasper is 'he'" is a character (jaspers CLAUDE.md:63) and Henri is "they" (WORKING.md:119) | three names for one speaker, two of which are also project names and one a persona |
| **design** | (a) spec `DESIGN.md` (architecture); (b) repo `DESIGN.md` (pattern table); (c) `DESIGN-GUIDELINES.md` (how a screen looks); (d) "the design document" (banty/CLAUDE.md:20 = docs/00); (e) "Decision study ... design" doc kind | |
| **picture** | (a) the org's lanes picture (dashboard); (b) photographs (jaspers); (c) "a picture out" of a pure function (DESIGN.md:84) | |

## What one consistent structure would look like

Today a binding rule can live in any of seven places (spec files, spec README one-screen, hopecurrent/CLAUDE.md, repo CLAUDE.md, ACCOUNT-RULES.md, DESIGN-GUIDELINES.md, hooks' docstrings) plus ORG-INSTRUCTIONS for the cloud, and the newest change always lands in the layer closest to the owner (CLAUDE.md), not in the spec. Concretely:

1. **One home per rule: the spec repo, and only id-bearing rules.** Move the four org-wide rule sets that are now outside it into it as families with ids: `A-` (ACCOUNT-RULES.md, 13 rules), `V-` (DESIGN-GUIDELINES.md, 10), the push and access rules of ORG-INSTRUCTIONS (as `G-`), and the "Words with one meaning" bullets (folded into the existing `W-` rules). Every rule in the "Without ids, in short" paragraph (README.md:238-250, 17 rules) either gets an id or is struck; then `test_spec.py` covers the whole rule set, and the README one-screen is generated from the id list rather than hand-kept.

2. **Fix the precedence in one sentence and one direction.** The spec decides; a repo departs in writing beside the rule (already README.md:277-279). Delete the rule text from every `CLAUDE.md` and `ORG-INSTRUCTIONS.txt`; those files become pointers: "Follows the spec, version X. Departures: DESIGN.md." The owner's Nov 7 decisions (small box, one question with buttons, do it yourself, no troubleshooting, not by name) go into the spec as `O-` and `W-` rules with their dates, and the three conflicting statements (C1 to C3) collapse into one.

3. **Split "rule" from "record" from "state".** The spec files keep rules only. Owner quotes move to the *Source* field (one line, dated) or to `docs/NN`. Machine state (WORKING.md section 8 "Things that bite", jaspers CLAUDE.md "Working on the kit", cron worktree notes, "setup is on another branch on this desk") moves to each repo's `RUNNING.md` or `docs/`, never a read-first file. Progress narrative leaves LANES.md rows (one line each, as `L-in-the-source` says) and goes to the lane's doc.

4. **One delivery mechanism per surface, and the same text on desk and cloud.** The spec repo publishes one generated file, `SESSION.md` (target 400 to 600 words): spec version, the report shape, the lanes duty, the "read first" order, the three hook-delivered families named by id. hopecurrent/CLAUDE.md on the desk and session-start.sh in the cloud both print exactly that file; the hooks print only the ids of the rules they guard plus a path, not 616 or 916 words on every tool call. This also delivers ACCOUNT-RULES and DESIGN-GUIDELINES to cloud sessions, which today get neither (O11, O12).

5. **One spec version, stated once.** The five files drop their own "Part of the spec, version ..." lines (S4); the version lives in README.md and CHANGES.md only, and `test_spec.py` fails a repo `CLAUDE.md` or `DESIGN.md` that names two different versions or none (S4, S8).

6. **Make the checks match the rules or weaken the rules.** `test_spec.py` fails an INTERFACE row with no date; checks links in `docs/` and `LANES.md`; the dashboard's extra lane checks (`lanes.py:133-137`) are written into `L-held` or removed. For the 55 rules with no *Checked by* field, add the field with "not yet checked" so the count is visible; for the 13 `I-` rules add *Why* and *Source* (INTERFACE.md:3-19 already holds the source quote once).

7. **A glossary the test reads.** One `GLOSSARY.md` in the spec with the words in section 7, each with its one meaning, and the per-repo synonyms that are retired ("held" becomes "checked"; "lane" only for a LANES row; "code" split into "approval code" and "one-time code"; speaker labels of the projects become "the owner, in <project>"). `W-defined-first` says "a check against a glossary file that a program can read"; this is that file, and banty's `terms.py` already shows the check.

Net effect on size: a hennri desk session would start with about 600 words of injected instruction instead of about 6,200, the spec would hold about 115 ids in one place instead of 115 ids plus 17 id-less rules plus 23 rules in four other files, and every "for every session in any repo here" claim would be true on both the desk and the cloud.

## What is not done or not verified

- No person has read this doc (`W-cold-read`).
- Line numbers are as of 2026-11-07 and move with every edit.
- The word counts were made by a program over the files; the "what a session receives" layering is by reading the settings and hooks, not by capturing a live session.

## Questions for the owner

Carried into [docs/04](04-what-slows-the-work.md), which asks them together with the other findings.
