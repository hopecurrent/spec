# Proposal, Nov 11, 2026: the org's prose checks run in each repo's commit hook

**Status.** Decided by the owner, Nov 12, 2026 (section "The owner's answers"): every warning
and error on a changed line stops the commit, and greenthread's hook runs the check first. The
script is `vale/prose-check.sh`.

**Reader.** The owner, deciding whether a warning stops a commit. After that, the session that
puts the check into one repo's hook.

**A commit that changes Markdown runs Vale over the lines it changes, and prints what it finds.**

- The check is one script in the spec, `vale/prose-check.sh`, beside the rules it runs. Each
  repo's `.githooks/pre-commit` calls it with one line.
- It reads the files as they are staged, so it checks what goes into the commit.
- It prints only alerts on changed lines. The old text stays quiet until someone edits it.
- Suggestions are printed and the commit goes through. Whether a warning stops the commit is the
  owner's choice.
- It finds Vale in the places installers put it, and uses PATH last.
- It takes about one second on the desk.

## What is there today

- **Every repo keeps its hooks in `.githooks/`**, turned on once per clone with
  `git config core.hooksPath .githooks` (`G-hooks-on`). Ten of the twelve repos on the desk have
  it on. greenthread has no `.githooks/` yet, and beep-do and oasis-mod have the folder but not
  the setting.
- **`pre-commit` runs `lint.sh`** in Banty, Hennri, the dashboard, Jasper's studio, beep-do and
  oasis-mod. `lint.sh` runs the cheapest check first and stops at the first that finds anything.
  It treats a missing tool as a failure and names what installs it.
- **Banty's term check** (`tests/harness/terms-check.sh`) is the one prose check in a hook today.
  `lint.sh` runs it over every file, after the org check.
- **`commit-msg` checks the subject and `K-fix-with-test`**, from each repo's `.githooks/`. The
  `org` command in `setup-commit-hook` also fetches the server's own `commit-msg` hook into
  `.git/hooks`, and leaves a clone with `core.hooksPath` set alone.
- **The spec's README names a tooling repo** that would hold the pieces every repo copies today.
  Until it exists, the spec is the one place every repo already reaches, at `../spec`.

## What Vale found

Vale 3.26.0 with the spec's `vale/vale.ini`, over greenthread's 21 Markdown files:

| level | count | what it means |
|---|---|---|
| warning | 7 | a verdict word (`HopeCurrent.Verdict`): "is wrong", "however clean" |
| suggestion | 563 | a negative word, a sentence over 25 words, or two semicolons |

`DESIGN.md` alone has 123 alerts. Shown whole on every commit, they would bury the new ones. So the
check shows only alerts on the lines a commit adds or changes. Run over pass 10's commit
(`fe5c99c`, 12 lines of `DESIGN.md` and a new 59-line doc), it printed 18 suggestions and no
warning.

**The rule set grew while this was written.** On Nov 12 the spec's `vale.ini` also turns on
Vale's own rules and three published packages: Google, write-good and Voices. The same commit
then gets 151 alerts, and 16 of them are warnings:

| rule | warnings on pass 10's commit |
|---|---|
| `write-good.Passive` | 11 |
| `write-good.TooWordy` | 2 |
| `write-good.Weasel`, `Google.OxfordComma`, `Voices.ColonReveal` | 1 each |

This doc gets 16 such warnings too, 11 of them passive voice, and none from the org's own rules.
The hook runs whatever `vale.ini` turns on, so the owner's answer to question 1 below depends on
which rules stay.

## How the check works

1. Take the Markdown files the commit adds, changes or renames (`git diff --cached`).
2. For each one, read the changed line numbers from the diff.
3. Write the staged version of the file to a temporary folder, and run Vale on it with the spec's
   `vale.ini`. Vale 3 takes no file on standard input, so the temporary file is needed.
4. Print each alert that falls on a changed line, as `file:line: level (rule): message`. Vale's
   notices about its own config are kept out of this list. If Vale fails, the script prints its
   first error line and lets the commit through.
5. Stop the commit only if an alert on a changed line comes from a rule the owner chose to
   stop on. The hook names those rules in one line.

A small output template beside `vale.ini` gives each alert's level, so the script needs no Python.

**Finding Vale without PATH.** In this order, the first that runs wins:

1. The `VALE` environment variable, for a machine that keeps Vale somewhere of its own.
2. winget's package folder, `%LOCALAPPDATA%\Microsoft\WinGet\Packages\errata-ai.Vale_*\vale.exe`.
   This is where it is on the desk.
3. winget's links folder, Scoop, Chocolatey, `/usr/local/bin`, Homebrew, `/usr/bin` and
   `~/.local/bin`.
4. PATH, last.

**Before the first run on a machine**, `vale sync` installs the published packages that
`vale.ini` names into `spec/vale/styles`. Until then Vale stops with an error, and the script
treats that as a missing Vale.

**When Vale or the spec is missing**, the script prints one line, "prose not checked", and lets
the commit through. Suggestions are flags for a person (`W-lists-and-reasons`), so a missing
linter costs a missed flag. `lint.sh` stops on a missing tool instead, because a code check
guards what the program does.

## What the owner decides

1. **Does any alert stop the commit?** Over the spec's four rule files the new config gives about
   500 warnings, mostly passive voice (230), colons (85) and wordiness (73). Stopping on every
   warning would stop nearly every docs commit, so two ways remain:
   - **The hook shows everything, and the commit goes through.**
   - **Two kinds of sentence stop the commit:** `HopeCurrent.Verdict`, and the Voices core (its
     nine rules at error level, such as banned words and "this is not X, it's Y"). The rest
     show. Pass 10's commit has none of these. greenthread's whole tree has 10: 7 verdicts and
     3 banned words.

   A quoted sentence is skipped in both.
2. **Go ahead in greenthread?** greenthread is a docs repo with no hooks yet, so it shows the check
   alone. The change: the script and its template in `spec/vale/`, a `.githooks/pre-commit` in
   greenthread that calls it, and `core.hooksPath` turned on in greenthread's clone. Then one real
   commit shows the output.

## Details decided, and why

- **Only changed lines.** The old text has 570 alerts. Those are rewritten when someone edits
  them, as the owner asked ("i want to ensure i can rewrite it everywhere eventually").
- **The script lives in the spec.** One copy, next to the rules, until the tooling repo exists.
- **Suggestions only print**, as the task set.

## After greenthread

The other repos get the same one line in their `pre-commit`, one repo at a time. Banty-style
repos call it after `lint.sh`. The WORKING.md entries for `W-positive` and `W-lists-and-reasons`
then change from "Not yet checked" to the hook. `W-positive` names a rule
`HopeCurrent.Positive`, while the spec's rules are named `Verdict` and `Negative`; that line is
the spec session's to correct.

## The whole org under the new rules, Nov 12

The owner, Nov 12: "since we added new rules, we'll need a comprehensive update on the docs, it
seems". Vale over every tracked Markdown file in the twelve repos on the desk:

| repo | files | errors | warnings | suggestions |
|---|---|---|---|---|
| hennri | 59 | 241 | 6,117 | 14,451 |
| jaspers-studio | 59 | 308 | 3,436 | 8,188 |
| banty | 32 | 147 | 3,094 | 8,859 |
| spec | 19 | 79 | 1,224 | 3,600 |
| bandit | 38 | 90 | 951 | 2,640 |
| greenthread | 24 | 22 | 739 | 2,064 |
| beep-do | 15 | 54 | 308 | 822 |
| streetnton | 15 | 18 | 144 | 305 |
| setup | 17 | 1 | 131 | 139 |
| the git worker | 7 | 0 | 112 | 245 |
| oasis-mod | 7 | 3 | 105 | 189 |
| dashboard | 7 | 1 | 89 | 180 |
| **all** | **299** | **964** | **16,450** | **about 41,700** |

`write-good.Passive` gives about 7,100 of the warnings, 43 percent. Then come `write-good.TooWordy`,
`Voices.ColonReveal`, `Google.Colons`, `Google.OxfordComma` and `Google.WordListCase`.

**What gets rewritten.** The owner, Nov 12: "the dated records aren't doc. Just doc." So the
rewrite covers the docs alone: each repo's design doc, rules, README and the like. The dated
records stay as they were written.

**Passive voice.** The owner, Nov 12: "i'd like all the passive voice fixed." So
`write-good.Passive` stays a warning, and the rewrite turns every passive sentence in the docs
active. The docs' top-level files hold about 1,100 of them: 408 in the spec, 168 in Hennri,
134 in Jasper's studio, 105 in Banty, 87 in greenthread, and fewer than 50 in each other repo.
An example: "a deletion is the one change that cannot be read back" becomes "a session can read
back every change except a deletion."

## The owner's answers, Nov 12

> the hook shoud stop commits - why wouldn't it

> the rounds of fixes should be running. i want all the doc updated

- **Every warning and error on a changed line stops the commit.** Suggestions show and never
  stop it. Replayed over greenthread's last six docs commits, this would have stopped five, each
  for 5 to 16 warnings. So each repo's docs are cleared of every warning and error first, one
  session per repo.
- **greenthread's hook runs it first**: `.githooks/pre-commit` calls `../spec/vale/prose-check.sh`,
  with `core.hooksPath` turned on in its clone (`G-hooks-on`).
- **New dated records are checked too.** The hook checks every Markdown line a commit adds or
  changes; the dated records already written stay as they were until someone edits them.
- **Three alerts stay in greenthread's `DESIGN.md`**, because fixing them would change the
  owner's words ("the bots will ban them"), a book's title (*Patterns of Enterprise Application
  Architecture*) or a pattern's standard name (test harness). A commit that changes one of those
  lines stops until the org's rules accept them.
