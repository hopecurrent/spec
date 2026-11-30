# Research record, Nov 7, 2026: what the git history of the org says slows the work

**Reader.** The owner, deciding which rules to add; later, a session checking a number quoted in [docs/04](04-what-slows-the-work.md). After reading, the reader knows what the eleven repos' commits measure: how much of the work is docs, rework, tooling and bookkeeping, where decisions were reversed, and which decisions were asked more than once.

**Status.** A record, measured on 2026-11-07 by a session with scripts over the local checkouts under the org folder. No person has read it. Figures marked "inference" are readings, not measurements.

**Publication.** Personal names and machine paths are restated generically in this copy.

The owner, 2026-11-07: "a higher level loop over all the repos as whole and especially the git history to analyze what's slowing down development".

Scope: 11 local checkouts, `git log --all --no-merges`, 2026-10-15 to 2026-11-07. Raw commits across all branches: **1,479**. Of these **248** are same-subject copies made within 3 minutes of each other (rebase and reword copies: banty 161, jaspers-studio 41, beep-do 31, hennri 14, setup 1), leaving **1,231 distinct changes**. Figures below use the deduplicated set unless marked "raw". Two days (Nov 6 and 7) hold 42% of all work (293 + 225 commits).

## 1. Volume, types, docs vs code

| repo | total | feat | fix | docs | test | refactor | chore | other/none | md-only commits |
|---|---|---|---|---|---|---|---|---|---|
| jaspers-studio | 368 | 118 | 50 | 97 | 86 | 5 | 2 | 10 | 22% |
| hennri | 334 | 41 | 4 | 170 | 51 | 4 | 1 | 63* | 45% |
| banty | 208 | 20 | 9 | 118 | 27 | 30 | 2 | 2 | 43% |
| beep-do | 70 | 25 | 8 | 20 | 12 | 0 | 2 | 3 | 27% |
| setup | 57 | 18 | 13 | 25 | 0 | 0 | 1 | 0 | 22% |
| the git worker | 56 | 27 | 8 | 14 | 1 | 0 | 6 | 0 | 18% |
| oasis-mod | 57 | 9 | 6 | 39 | 2 | 0 | 1 | 0 | 65% |
| bandit | 49 | 17 | 4 | 25 | 0 | 3 | 0 | 0 | 43% |
| spec | 20 | 0 | 0 | 20 | 0 | 0 | 0 | 0 | 76% |
| dashboard | 7 | 4 | 1 | 2 | 0 | 0 | 0 | 0 | 14% |
| streetnton | 3 | 1 | 0 | 2 | 0 | 0 | 0 | 0 | 33% |
| **all** | **1,231** | **263 (21%)** | **103 (8%)** | **533 (43%)** | **203 (16%)** | **41** | **14** | **74** | **36%** |

\* hennri's first 46 commits have no `type(scope):` prefix at all, plus 19 with capitalised non-standard types (`Design`, `Decision`, `Engine`, `Names`, `Words`). The subject rule arrived later and cost a history rewrite elsewhere (section 5).

- **fix : feat = 0.39** (103 : 263). `revert` type: 0 commits; reversals are done as `feat` or `docs` (section 8).
- **docs commits (43%) are double feat commits (21%).** 36% of all commits touch only `.md` files. In hennri, banty, bandit and oasis-mod, over 40% of commits touch nothing but Markdown.
- **Lines**: docs 121k, code 228k, tests 197k, other 72k (raw). But 115k of the "test" lines are **test-run records** (XML, JSON and text under `test-runs/` and `records/`): 1,356 record file touches. jaspers-studio alone carries 1,142 record files in its tree (of 1,471 files total) and 44k record lines in history.
- **203 `test` commits, of which 127 are `test(check)` or `test(records)` "the merge run ... all green" commits** that add no test code, only a record (jaspers 73, hennri 34, beep-do 13, banty 7). 211 commits (17% of all) consist only of records plus Markdown.

Per day (deduplicated):

| day | commits | note |
|---|---|---|
| 10-15 to 10-19 | 25 | bandit alone |
| 10-21 to 10-24 | 187 | setup and the git worker credential infrastructure (69), jaspers (68) |
| 10-25 to 10-28 | 35 | |
| 10-29 to 10-31 | 155 | jaspers 105 |
| 11-01 to 11-02 | 52 | jaspers only |
| 11-03 | 100 | hennri 33, beep-do 29, bandit 21 |
| 11-04 | 54 | |
| 11-05 | 105 | banty 84 |
| **11-06** | **293** | docs 158, test 55, feat 36, refactor 31, fix 7: the spec, lanes and rename day |
| 11-07 | 225 | hennri 106, jaspers 68, oasis-mod 39 |

Commits land in 164 of 528 possible clock-hours; the median gap between commits in one repo is **3.6 minutes**. Work is in bursts: 1,310 of 1,478 raw inter-commit gaps are under 15 minutes; 40 gaps are over 3 hours.

## 2. Rework

**File re-touch rate within 48 hours: 63% of all file touches (5,914 of 9,454).** Per repo: banty 83%, setup 73%, spec 69%, beep-do 68%, bandit 63%, hennri 63%, the git worker 62%, dashboard 51%, jaspers 50%, oasis-mod 50%.

Subjects containing fix, again, back, restore, no longer or instead: **169 of 1,479 raw (11%)**; jaspers-studio 20%, setup 26%, the git worker 16%.

Consecutive-fix chains on one scope are short (max 4) because `test(check)` and `docs` commits interleave. The real chains show when all fixes of a scope are listed.

**setup (unscoped), Oct 22 to 24, 13 fixes, the YubiKey and Windows installer:**

```
e08e11b fix: install org-repos on a directory that is on PATH
6b4c01a fix: drop the blank trailing line from org-repos output
965c848 fix: say plainly that the org does not use github when the variables are missing
a6586d5 fix: never block prompts; only git waits for the approval
ae9e556 fix: org-key opens the Cloudflare token form already filled in; no hunting, no pasting
0beeee8 fix: only our helper answers for the worker's host; no credential manager or keychain dialog
2804359 fix: windows installer passes the empty helper entry in a way powershell keeps, and checks the result
1e0e652 fix: windows installer passes the empty helper entry through cmd, which keeps it        (25 min later, same bug)
26bc890 fix: windows check reports its own result; only ykman.exe counts as ykman; the check is not counted
4625e9e fix: use the ykman that answers, not the first file of that name on PATH
9c91bf4 fix: one touch prompt; strip the carriage return from the key's answer; say when the answer is not one
28142f9 fix: ask the key up to three times; one line on failure, no traceback
988414f fix: org-agent's --window stops at 900 s, the worker's new cap
```

Zero of these 13 fixes touch a test file (setup has 0 test files, 7 source files).

**jaspers-studio `frame`, 11 fixes Oct 24 to Nov 7**, e.g. "the picture no longer shifts by a pixel on a turn", "the wall page's codes right under the sign" then 40 minutes later "the wall page's codes over every print", "a thumb resting on the wall no longer throws it".

**jaspers-studio `tablet`, 8 fixes, 6 of them in 22 hours (Nov 6 23:29 to Nov 7 21:38):** "the door names the tablet itself, not by number", "the door asks the camera program on ipv4", "the code stays on until the page turns it off", "the admin code comes back each time the app starts", "the admin page shows the photos that land on the tablet", "the tablet's admin page shows only what works there". Each is a requirement discovered on the device by the owner ("I restarted the app and there's no code for the admin page", docs/42).

**oasis-mod `house`, 6 fixes in 6 hours on Nov 7**, all after trying on the Kindle.

## 3. Churn hot spots

Most-committed files (raw):

| commits | file | what it is |
|---|---|---|
| 162 | hennri/docs/guidelines/AGENDA.md | 2,079-line living log, edited in 158 of hennri's 334 commits (47%) |
| 159 | jaspers-studio/CLAUDE.md | edited in 144 of 368 commits (39%); 22 times on Oct 31 alone |
| 151 | hennri/docs/DECISIONS.md | 3,422 lines, 94 dated headings, 65 numbered questions |
| 98 | hennri/LANES.md | created Nov 6; 93 commits in two days |
| 72 | jaspers-studio/DESIGN.md | pattern table |
| 66 | jaspers-studio/README.md | |
| 66 | jaspers-studio/server.py | |
| 58 | jaspers-studio/docs/06-decisions-and-parked.md | |
| 57 | jaspers-studio/tests/test_server.py | |
| 54 / 53 | banty/README.md, banty/LANES.md | |

Nine of the top ten are Markdown. Every commit in hennri and jaspers carries a tax of 2 to 4 bookkeeping-file edits (agenda, decisions, lanes, CLAUDE.md), which is also why the 48-hour re-touch rate is so high.

Code files that grew and then shrank:

| file | commits | added | removed |
|---|---|---|---|
| jaspers-studio/server.py | 66 | 2,762 | 4,314 (split into handoff/, then retired for Node) |
| jaspers-studio/control.html | 38 | 1,917 | 3,513 |
| banty/spikes/25-expire/* (8 files) | 6 each | ~4,100 total | all of it ("delete the expire spike, as the owner said") |
| jaspers-studio/handoff/routes.py | 20 | 2,088 | 1,179 |
| hennri/harness/evolve.py, runner.py | 6 / 11 | 361 / 250 | all ("remove the ear-era parts (lane C5)") |
| bandit/bandit/devices.py | 9 | 313 | 313 |
| dashboard/dashboard/page.py | 5 | 244 | 244 (in a 7-commit repo) |

## 4. Session boundaries, waiting, and the owner's answers

- Commits whose body quotes the owner: **about 165 distinct**. **158 commits (13% of all) are `docs` commits that transcribe the owner's spoken answers and touch no code** (hennri 88, banty 39, jaspers 19).
- "waits on" 15, "blocked" 3, "put back to the owner / is asked" 14, "still open / undecided" 31.
- **Session scope drift is documented by the sessions themselves.** spec/docs/01: one session started Oct 27 for "coding guidelines" was by Nov 4 working in the setup repo on git credentials and on Hennri's DESIGN.md; its reports ran "26 to 879 words", and "none of them said the work had left the guidelines task".

docs/ folders (177 docs, about 39,700 lines; classification by heuristic, about 15% uncertain):

| repo | docs | lines | study/proposal | decision | other | end with open questions for the owner |
|---|---|---|---|---|---|---|
| hennri | 40 | 17,296 | 15 | 18 | 7 | 9 |
| jaspers-studio | 48 | 8,572 | 10 | 11 | 27 | 16 |
| banty | 21 | 8,517 | 11 | 6 | 4 | 7 |
| bandit | 9 | 2,874 | 2 | 2 | 5 | 3 |
| beep-do | 6 | 611 | 2 | 0 | 4 | 4 |
| spec | 3 | 555 | 1 | 2 | 0 | 1 |
| others | 10 | 1,264 | 5 | 1 | 4 | 5 |
| **all** | **177** | **39,689** | 46 | 40 | 51 | **45 (25%)** |

hennri's DECISIONS.md: 94 dated entries, 65 numbered questions, 11 struck, 23 lines saying replaced, withdrawn, struck or superseded.

LANES.md (introduced Nov 6):

| repo | rows | owner lanes | open | waiting | in progress | done |
|---|---|---|---|---|---|---|
| hennri | 43 | 12 | 11 | 2 | 5 | 25 |
| jaspers-studio | 26 | 6 | 5 | 3 | 1 | 18 |
| banty | 10 | 2 | 0 | 0 | 0 | 10 |
| oasis-mod | 8 | 2 | 1 | 0 | 0 | 7 |

spec 5, dashboard 2, bandit 1; beep-do and streetnton have empty tables; the git worker and setup have no file on the checked-out branch. 22 lanes are the owner's to answer; 8 of them are open. The dashboard repo (7 commits, 143 tests) exists only to draw this table.

## 5. Tooling and infrastructure friction (time not on the product)

**Four repos are pure infrastructure** (setup, the git worker, spec, dashboard): **142 commits, 12%.** Add commits in product repos whose subject or body is about hooks, lint, test runners, records, CLAUDE.md, settings, SPDX and license, credentials, Windows paths, lanes, DESIGN.md tables, report format or renames: **503 of 1,231 (41%)** are process or tooling rather than product behaviour (keyword union; overcounts a little).

| class | commits (raw) | examples |
|---|---|---|
| credentials, tokens, secrets | 56 | setup `06051e3` "the shared PUSH_TOKEN is gone from the worker"; spec `26249d3` "Three clones on the desk were made with plain git and git fell back to the Windows prompt" |
| YubiKey, ykman, passkey, FIDO | 40 | setup `1e4373b` "pyscard 2.2 and 2.3 wheels ship an empty arm64 slice"; the 13 setup fixes above |
| Windows, PATH, CRLF, MSYS, PowerShell | 67 | bandit `fada19f` (Git Bash turns /dev/null paths into folders); banty `ba4c9b5` "A checkout here turns LF into CRLF"; jaspers `b067e17` (which python has pytest) |
| hooks | 46 | jaspers `26ad557` commit-msg hook, then `770f5f5` "uses the server's own subject pattern" |
| lint, formatters, style | 48 | jaspers `fcdba86` "every file held to google's style guide by lint.sh": **81 files, 17,711 lines in one commit** |
| test runner, harness | 61 | banty 40 of them (own harness in `tests/harness/`, 32 commits to `terms.py`) |
| test records | 114 | 211 record-only commits; 115k lines of XML and JSON in history |
| CLAUDE.md edits | 38 name it; 159 touches in jaspers | `aa35685`, `113c967` "one question a report, with buttons", `4bfa6b0` "the owner is called the owner, never by name" |
| SPDX, license | 17 | the git worker `b5efab3` proprietary; streetnton MIT + CC BY-SA; bandit `20fcee9` "license stays all rights reserved for now" |
| merge, rebase, conflict | 139 | jaspers 72: every lane merge gets a `test(check)` commit |
| commit-subject history rewrite | 2 repos | banty docs/20: "all 205 commits past the server's last commit have new hashes"; jaspers has `main-before-reword`. The source of most of the 248 duplicates. |
| cloudflare, wrangler, worker | 69 | |

## 6. Spec propagation cost

The spec repo has 20 commits, all docs, in 6 versions over 7 days. Commits elsewhere that exist to follow it: **66 identified** (hennri 22, banty 14, oasis-mod 7, spec's own 8, others 15), plus the bookkeeping tax in section 3.

- **Lanes (`L-in-the-source`, Nov 6):** one proposal, then one identical commit in 9 repos the same day, then 93 further LANES.md commits in hennri and 53 in banty within 36 hours, and a repo (dashboard) created to draw them.
- **Report format (`O-report`, Nov 5 to 7):** 32 commits in product repos touch report or card wording. The rule changed **four times in 30 hours**: "every question answered where it is asked, on one card" (`cbadd8d`), "a card sends by itself, once" (`ac824cf`), "a report carries a summary of the concept" (`df647f8`, with a matching hennri commit the same day), "struck the day it was tried" (`aac87c2`, the owner: "scratch the summary completely ... I actually just wanted a report"), "questions go in the report's text, and no session uses a card" (`f06d6bb`, the owner: "Stop using cards everywhere"), then the folder CLAUDE.md the next day re-allows "the little cards".
- **Test rule "a test knows the right answer" (Nov 4):** spec `e2a4944`, hennri `8634833` docs, hennri `f30886b` "the GPU tests held to known answers, not to the CPU" (149 added, 156 removed).
- **Writing rules (15 `W-` rules, Nov 6):** banty docs/18 rename list, **104 rows**, 72 `refactor(terms)` and `docs(terms)` commits in banty on Nov 6, plus 6 `fix(terms)` the same day.
- **Commit-subject rule:** commit-msg hooks in 3 repos (copied, drifted), two history rewrites.
- **License:** the git worker proprietary Oct 21; streetnton MIT and CC BY-SA Oct 23; bandit asked again Nov 3; beep-do MIT to proprietary Nov 3. Four decisions, one needed.

## 7. Test strategy

| repo | source files | test files | record files | test:source |
|---|---|---|---|---|
| banty | 59 | 65 | 65 | 1.10 |
| jaspers-studio | 121 | 97 | **1,142** | 0.80 |
| dashboard | 10 | 8 | 6 | 0.80 |
| beep-do | 20 | 15 | 13 | 0.75 |
| oasis-mod | 12 | 5 | 5 | 0.42 |
| the git worker | 41 | 13 | 0 | 0.32 |
| hennri | 81 | 16 | 131 | 0.20 (Rust tests sit inside `core/tests`, many cases per file) |
| bandit | 26 | 3 (shell e2e) | 0 | 0.12 |
| setup | 7 | **0** | 0 | 0 |

- **Tests ship with features:** 91% of jaspers code feats, 98% hennri, 87% bandit, 86% banty, 74% the git worker, 54% beep-do, **9% setup** include a test file in the same commit.
- **Fixes:** of 103, 60 carry a test in the same commit, 25 within the next 3 commits, 4 within the previous 3, **14 have none nearby, 13 of them in setup**. The pattern is fix-then-test: records named `wall-thumb-before-the-fix` show the failing case is written after the bug is seen on the device.
- **Test files deleted: 42** (hennri 19 in `da149ca`, the whole Python suite of the first architecture; banty 8 with the expire spike; jaspers 4 when the server split). **Rewritten (over 60% replaced, 40 lines or more): 22 events**, 11 in hennri.
- "flaky": 0 mentions. "skip": 49. "slow": 17. "timeout": 4. A tolerated unstable test, jaspers `ae16c1e`: "2 failed: the Wi-Fi watch's broken3 and broken4 cases hit the 20 s limit in the long run under load ... run alone right after, all 7 cases pass".
- **The record habit costs commits:** 127 `test(check)` or `test(records)` commits, one per lane merge in jaspers and hennri.
- `T-every-implementation` was broken then fixed: the GPU engine was tested against the CPU engine's output until the owner said "I think what the test should do is know what the correct output is."

## 8. Decision churn: ten clear reversals

1. **"whale's album" to Walk of Fame** (jaspers, Oct 29, three commits in one day, 41 files, 2,132 lines; the owner: "i think it was miscommunication").
2. **Guessed answer withdrawn** (hennri `56809fd`, Oct 24): "withdraw the guessed answer to 18"; the owner: "don't guess on question 18, don't assume."
3. **Rule ordering** (hennri DECISIONS line 130): the Oct 20 weights replaced Oct 28 by "rules are tried in list order".
4. **The "done" flag** (hennri DECISIONS 1180 and 1212): withdrawn; the scheduler clears the flag instead.
5. **Summary in every report** (spec): added `df647f8` Nov 6 and struck `aac87c2` the same day.
6. **Question cards:** one card, then an auto-sending card, then no cards, then little cards allowed, Nov 5 to 7.
7. **Installer sets git's global helper:** spec `26249d3` Nov 4 morning, reversed by `24e58d3` the same day.
8. **Camera needs old WPA** (jaspers `d98b88d`): an Oct 17 finding reversed a week later by a probe on the device.
9. **"dream" to "the evolver"** (hennri `ae5250a`, Nov 6): renamed in 7 docs.
10. **Crop to Select** (hennri docs/17): built and replaced the same day.

Also: Python core to Rust core (hennri, 19 test files deleted); Python server to Node (jaspers, 86 files); "no cloud in the loop" (jaspers docs/06) to a 5G backup to a Cloudflare bucket; banty's 104-row rename; the expire spike built (4,100 lines) and deleted; bandit restarted as banty from a design doc.

## 9. Classes of recurring problems, from 51 sampled commit bodies and the recent docs

**A. Requirements discovered only on the device, in the owner's hands.** The largest class in jaspers, oasis-mod and beep-do. The fix chains on `frame`, `tablet` and `house` are all of this kind.

**B. Underdefined interfaces and types decided mid-build** (hennri). `4866e7b`: "an empty pull gives NaN where the cells have one, zeros otherwise; a rule sees time as now and as a buffer's timestamp, how not settled"; docs/26 (written after phase 1 was built): a 0 in a whole-number grid cannot say "no data"; `c6fd67c`: "engine-1105's choices, for the owner to keep or strike: how a value is taken at a position, what a position out of range gives, how a value becomes a number". DECISIONS holds 65 numbered questions of this kind.

**C. Sessions interpreting spoken words, then asking whether the reading was right.** 14 commits say "is a reading" or "read as". jaspers docs/46: "This plan reads 'just the Pi' as: no router and no internet ... That is a reading, not the owner's words"; and "the message stops there", quoting a truncated dictation.

**D. Vocabulary and ambiguity.** hennri `f103705`: the owner "read 'sound if it grows alike everywhere' as audio." banty docs/18: about 180 words in meanings of their own, then 104 renames in one day. Bespoke naming ("the ear wing", "the whale's album", "the door", "Moonbeam", "Finbox", "coreunit") persists in commit subjects.

**E. Environment and tooling repeated across repos.** CRLF (bandit, banty), PATH and `.cmd` shims (bandit, setup three times), PowerShell quoting (setup, two commits 25 minutes apart), credential prompts from plain git (spec, setup), "a formatter that is not installed on this desk" blocking a LANES.md commit. Each repo solved these alone; hennri/docs/03 found the scaffolding "copied, not shared ... already drifted".

**F. Scope drift and parallel lanes colliding.** The guidelines session that ended in setup (spec/docs/01); jaspers `be7bd55` "left uncommitted in the main checkout; committed as it was"; hennri `53ec13e` code on one branch while docs merge to main (23 branches, 7 worktrees); jaspers 35 branches; banty's 161 duplicate commits from the reword.

**G. Bookkeeping that outweighs the change.** `d320cbc` "The choices made writing a two-dimensional string out, the agenda's log, the glossary's words, the behaviours the tests hold, and the lanes' rows"; `ae5250a` renames one word in 7 docs; 158 transcription-only commits; 127 record-only merge commits.

**H. Reports and questions in a form the owner could not use.** 879-word reports; "129 cards answered yes, no, not quite or later" in one Oct 22 pass (jaspers `c743acc`); the owner Nov 7: "I just want the buttons to click ... This is too much"; Nov 5: "so that I don't have to deal with noise. Because that's really the main problem."

## What a rule could have decided

Each item was decided or asked more than once.

1. **Where "nothing there" lives, and the number type of a cell.** Asked in hennri Oct 24 (question 18 guessed, withdrawn), Nov 4 (`4866e7b` NaN vs zeros), Nov 7 (docs/26 "f32 now, declared no-data word later"). A standing type rule would have closed three rounds.
2. **Interface defaults for out-of-range, empty and missing inputs.** hennri `c6fd67c` lists them as owner choices. Rule: a session picks the field's convention and records it; the owner is asked only when behaviour visible to a person changes.
3. **Naming: standard terms only, no project words, no personal names.** banty's 104-row rename, hennri `f103705` and `ae5250a`, jaspers `4bfa6b0`, bandit `572468e` "rename controller to workstation". `W-standard-term` came after about 180 terms were coined; it should also cover branch names, lane ids and commit subjects.
4. **Commit subject format enforced at commit time from day one, hook served centrally.** Two history rewrites, 46 unprefixed hennri commits, hooks copied into three repos and fixed twice. the git worker's `commit-hook` branch is the right shape and is unmerged.
5. **One shared scaffold** (lint, test runner, record writer, standards test, commit hook) installed by the setup repo, not copied per repo. hennri/docs/03 finding 2; banty 40 harness commits; jaspers 17,711-line lint commit; 114 record-related commits.
6. **What a test run leaves behind.** Records are committed as files in 4 repos (1,142 files in jaspers; 115k lines in history; 211 record-only commits). Rule: records go to a store outside the tree, or one line in the merge commit.
7. **A fix comes with its failing test in the same commit.** 14 fixes with no test nearby, 13 in setup, which has no tests at all.
8. **License and SPDX decided once at the org level.** Four decisions, one needed.
9. **Line endings and paths** in the shared scaffold: `.gitattributes` with `eol=lf`, tools resolved by full path. Four repos learned it separately.
10. **Git credentials:** the installer sets the helper for the worker host. Decided Nov 4 after three bad clones, reversed within the day; should have been the first line of the setup repo on Oct 21.
11. **Report shape and question shape**, tested by a script on transcripts (the docs/01 script exists). Include: a report says whether the session is still on the task it was started for.
12. **When to stop and ask versus decide.** The spec says "a step with one right answer is done, not asked", yet 14 commits still "put back to the owner" how-questions and 22 lanes are the owner's. Rule: a session asks only when a person would see the difference; everything else is recorded as the session's choice with "strike if wrong".
13. **Where decisions are recorded, once.** hennri writes each answer to DECISIONS.md, AGENDA.md, PROPOSALS.md, GLOSSARY.md, the lane row and the design doc. That is why 3 of the 4 most-changed files in the org are hennri Markdown. Rule: one file is the record; others link.
14. **Lane = branch = worktree, and code and docs merge together.** hennri docs merged to main while the code stayed on a branch; 23 branches in hennri, 35 in jaspers.
15. **Build and test on the target before a feature is called done.** 6 tablet fixes in 22 hours, 6 Kindle fixes in 6 hours. A UI feature is "built" only after a walkthrough on the real device, scripted as a test where possible.
16. **The owner's vocabulary is preserved as quotes, not adopted as identifiers.** "the whale's album", "dream", "sound". Extend `W-literal` and `W-standard-term` to code names and scopes.

## What is not done or not verified

- Inference: the 248 duplicate commits are explained by the two documented rewords plus merge-and-keep-both lanes.
- Inference: the 41% process share is a keyword union and may overcount by a few points.
- The doc classification (study vs decision) is a heuristic, about 15% uncertain.
- No person has read this doc.

Scratch files used for the measurements (nothing in any repo was changed): the parsed dataset `commits.json` and the scripts `an1.py` to `an6.py`, `docs.py`, in the session's scratchpad; they are not kept.
