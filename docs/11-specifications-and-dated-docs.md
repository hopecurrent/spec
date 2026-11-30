# Proposal, Nov 14, 2026: a specification says what a thing is and does, and a dated doc holds the rest

**Status.** Decided by the owner, Nov 14, 2026 (section "The owner's answers"): the rule
`W-specification` is the org's rule in the wording below, and the branch `specifications` merged
into `main` that day.

**Reader.** The owner, deciding whether this wording becomes the org's rule. After that, a
session in any repo that moves the repo's docs to the rule. After reading, they know what the
rule says, what changed in the spec, which docs in the other repos differ from the rule, and
what waits for a check.

## What the owner asked

On Nov 14 the owner reviewed greenthread's docs and set a rule for them. A doc that specifies a
thing holds what the thing is and does, and holds no more. A doc about a day's work holds the
rest: what happened, why, what waits for a check, and the questions for the owner. The owner
then decided that the rule covers every repo in the org. The owner's reason has two parts.
Someone who wants to know what a thing does should read that alone, without the events of a past
day. A doc that mixes the two leads a builder to build the wrong software.

**The spec has one new rule, `W-specification`, and five rules that now agree with it.**

- A specification says what one thing is and does, and holds no more than that.
- A specification lives in a repo's `specs/` folder, as `specs/NN-what-it-specifies.md`.
- A specification has no status line, no date in its title, no history, no reasons, and no
  questions. A session changes it in place, and git keeps its history.
- A dated doc in `docs/` holds what happened and why, the reasons for what a specification
  requires, what waits for a check, the status, and every question for the owner.
- Docs in four repos differ from the rule today (section 3). This lane changed none of them.
  Each repo follows the rule in a lane of its own.

The rule costs each of those repos one lane. Banty's three files and Hennri's one file each
split into a specification and a dated doc, and bandit's 23 files need a reading.

## 1. What changed in the spec

| file | what changed |
|---|---|
| `WORKING.md` | The new rule `W-specification` sits in section 3, after `W-kind`. |
| `WORKING.md` | `W-dated-doc` names an account of work done as a dated doc, and lists what a dated doc holds that a specification leaves out. |
| `WORKING.md` | `W-kind` gives a doc its kind's sections and no others, and says where a specification and a dated doc live. The table's row for a specification names the new rule. |
| `WORKING.md` | `W-status` says that a specification carries no status. The rule already asked only a dated doc for one. |
| `WORKING.md` | `W-cold-read` has the dated doc about a specification say that no person has read the specification. |
| `CODE-STANDARDS.md` | `K-where` places a specification in `specs/` and a dated doc in `docs/`. |
| `README.md` | The one-screen summary and "How a repo follows the spec" each gain a sentence. `tools/rules.py` wrote the one-line list. |
| `GLOSSARY.md` | Three words join the table (section 2). |
| `CHANGES.md` | One entry under 2026-11-14. The version stays 2026-11-14, since its date names a version. |
| `LANES.md` | The row of the lane `specifications`. |

`tools/rules.py` left `SESSION.md` unchanged. The new rule adds no `A-`, `V-`, or `K-` id, and
those ids are the part of `SESSION.md` that the rules decide.

## 2. The words

The owner used the short forms of both words. The rule's text says "specification" and "dated
doc" instead, for two reasons.

- `GLOSSARY.md` gives the short form of "specification" to this repo and its rules, and already
  names a project's own document of exact behaviour "a specification".
- `O-report` gives "report" to what a session writes to the owner at the end of a turn. The
  rules already call a doc in `docs/` "a dated doc".

A word has one meaning in the org (`W-one-sense`), and a doc restates the owner's words in
standard terms (`K-names`). The glossary now has a row for each of the three words, so a reader
who meets a short form finds the whole name. Question 1 asks whether the owner keeps these
words.

## 3. Docs in the other repos that differ from the rule

A session read each repo's checked-out branch on the desk on Nov 14, at the commit named.

| repo | docs | how they differ | what following the rule takes |
|---|---|---|---|
| Banty, `main` at `4619996` | `specs/02-manifest.md`, `specs/03-keys.md`, `specs/22-verifier.md` | Each opens with its day, its lane, the docs it came from, and the mark "Experimental". Each has a section of choices with their reasons, and a section "Not done or not verified". `03` has "The question left for the owner" and one of the owner's decisions with its day. `22` has "Questions for the owner" with the owner's decisions of Nov 5. Each title starts with "Spec" and its number. | One dated doc in `docs/` takes the reasons, the decisions, the questions, and what waits for a check. The three files keep the words, the guarantee, the contract, the types, and the tests. |
| bandit, `main` at `94df2ab` | `specs/`, 23 files | `00` opens with "Replaced Nov 3, 2026" and describes the earlier overview. `09` is a withdrawn specification that stays as a file. `02` has a section of reasons. `11` says "At the time of writing". `19` has "design; no code yet" in its title. `20` to `28` each open with the status "Design, no code", and eight of them carry a list of open points. | The status lines, the reasons, and the open points move to a dated doc. Removing `09` needs the owner's yes. |
| Hennri, `main` at `1ed38c8` | `docs/41-the-engines-language.md` | A specification that lives in `docs/`, with its day in its title, a status line, and six dated sections of history after its tests. | The specification moves to `specs/`, and the status and the six dated sections stay in a dated doc. |
| greenthread, branch `claude/cli-1e34e9` at `40a9985` | `specs/README.md` | The two specifications follow the rule. The folder's `README.md` restates the rule and has a section on where it differs from the org's rules. | After the merge here, that file links to `W-specification` and loses that section (`K-record-once`). |
| Banty, `main` at `4619996` | `docs/16-what-holds-it.md` | A proposal that states rules with MUST beside its questions and the owner's answers. A session read its title and headings, and no more. | A session reads the doc and says which of its rules are in force. A rule in force moves to a specification or to Banty's design doc. |

**Banty's files in `banty/specs` differ from the rule.** Banty's folder and its numbered file
names already match it. bandit's files `01`, `03` to `08`, `10`, and `12` showed none of these
marks in a search.

## 4. Not done or not verified

- **No person has read this doc or the rule's wording** (`W-cold-read`).
- **No fresh session ran the checks** (`T-evaluator`). The session that wrote the change ran
  them, and the last section has the numbers.
- **No check enforces `W-specification`.** The rule names the smallest check.
- **The search of the other repos went by names and words.** It looked for a folder or a file
  named for a specification, a first heading with that word, the word in a doc's first twelve
  lines, and MUST in capitals. A doc that specifies a part under another title stays unfound.
  A session read the tops and the headings of the docs in section 3, and read none of them in
  full. The search left out every branch but the checked-out one, and every session's worktree
  but greenthread's.
- **The org's own rules keep each rule's reason and source beside the rule** (`README.md`, "How
  a rule is written"). This lane left that unchanged. Question 2 asks whether it stays.
- **`E-experimental` names no place for a protocol's experimental mark.** Banty writes the mark
  at the top of each specification, which `W-specification` now rules out. The smallest
  definition that decides it: the mark sits in the protocol's definition file, where the
  compatibility check reads it.
- **`M-pick-up` and `SESSION.md` leave the specifications out of what a session reads** before it
  changes a part.
- **The docs already written in this repo stay as written.**
- This lane deleted nothing. It pushed `main` once, after the owner's yes (the lane's record).

## 5. Questions for the owner

1. **Detail. Which words does the rule use for the two kinds of doc?**
   1. "Specification" and "dated doc", as the branch has them. Each word keeps one meaning.
   2. The two short forms the owner used. This repo and the report at the end of a turn then
      each need another name.
2. **Detail. Do the org's own rules keep each rule's reason and source beside the rule?**
   1. Yes. A rule is its own kind of doc, and `W-specification` leaves it alone.
   2. No. The reasons and sources move to dated docs, in a lane of its own.
3. **Does the branch `specifications` merge into `main`?**
   1. Yes.
   2. Not yet.

## The owner's answers, Nov 14

The owner answered all three questions on Nov 14, 2026.

1. **ANSWERED. The words.** The owner took the first choice: the rule says "specification" and
   "dated doc".
2. **ANSWERED. The org's own rules.** The owner took the first choice: a rule keeps its reason
   and its source beside it. `W-specification` now says so.
3. **ANSWERED. The merge.** The owner said yes, and the branch merged into `main`.

## The lane's record, Nov 14

The lane is `specifications`, the loop is talk, propose, decide, and the branch is
`specifications`, in a worktree of its own beside the repo.

- **What the session did.** It read the spec's rules, greenthread's `specs/README.md`, its two
  specifications, and its `docs/28`, then wrote the rule, the glossary rows, the entry in
  `CHANGES.md`, and this doc.
- **The generator.** `python -I tools/rules.py` printed "226 rules; README.md and SESSION.md
  written". The count on `main` is 225. `SESSION.md` came out unchanged.
- **The checks.** `python -m unittest discover tests` ran 12 tests, and all 12 passed.
  `python -I tools/rules.py --check` printed "up to date".
- **The prose check.** `vale/prose-check.sh` ran over each commit's changed lines and stopped
  none of them. Its first run found 12 warnings on the changed lines, and the session rewrote
  those lines. A new worktree has none of Vale's published packages, so the check ran from the
  main checkout's copy of the script, which has them.
- **What the session learned.** `W-status` already covered dated docs alone, so the rule differed
  from the spec less than greenthread's `specs/README.md` says.
- **The close.** After the owner's yes, the lane's row went to done, and the branch merged into
  `main` as a fast-forward, the way this repo's earlier lanes reached `main`. The 12 tests passed
  on the closing commit, and the generator printed "up to date".
- **The push.** The account is the org's git server, and the repo is `spec`. On Nov 14 the
  session asked whether `main` goes to the server, and the owner's words were "Yes, push".
  Before the push the server had `main` at `5eb112b`. The push went through the org's helper as
  a fast-forward of four commits, and the worker printed no approval code. The session then read
  the server's `main` and saw `8e58919`. The commit that holds this paragraph came after the
  push.
