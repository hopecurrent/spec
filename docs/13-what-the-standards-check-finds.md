# Review, Nov 21, 2026: what the standards check finds in each repo

**Status.** A record of one run, on the owner's desk, of `tools/standards.py` at the version
this doc came in with. Each repo was read as it stood on the desk that day, on the branch it had
checked out, with its changes not yet committed.

**Reader.** The owner, deciding which faults to fix first, and a session taking a repo up. After
reading, they know which rules a program now checks, what each repo fails today, and what the
check does not look at.

## The answer

The spec has one check, `tools/standards.py`, for fourteen rules. Run over the thirteen repos on
the desk it finds 41 faults. Three kinds make up 31 of them: a design doc that is not in arc42's
sections or is not there (11 repos), no `SECURITY.md` (11 repos), and hooks not turned on in the
clone (9 repos). No repo's own check runs the tool yet, so nothing stops a commit that adds a
fault.

## What each repo fails

| repo | faults | rules |
|---|---|---|
| bandit | 3 | `G-disclosure`, `G-hooks-on`, `W-design-shape` (no `DESIGN.md`) |
| banty | 4 | `G-disclosure`, `G-hooks-on`, `G-lock-file` (`tools/reference/pyproject.toml`), `W-design-shape` |
| beep-do | 3 | `G-disclosure`, `G-hooks-on`, `W-design-shape` |
| the git worker | 3 | `G-disclosure`, `G-hooks-on`, `W-design-shape` (no `DESIGN.md`) |
| dashboard | 3 | `G-disclosure`, `G-hooks-on`, `W-design-shape` |
| greenthread | 6 | `G-disclosure`, `G-hooks-on`, `D-threat-model`, `K-risk-register`, `L-held` (two lanes that wait and name nothing) |
| handoff-pi | 4 | `G-disclosure`, `L-in-the-source` (no `LANES.md`), `W-design-shape`, `D-pattern-table` |
| jaspers-studio | 2 | `G-disclosure`, `W-design-shape` |
| oasis-mod | 3 | `G-disclosure`, `G-hooks-on`, `W-design-shape` |
| setup | 2 | `G-hooks-on`, `W-design-shape` (no `DESIGN.md`) |
| silverforge | 3 | `G-license-files` (both files), `L-in-the-source` (no `LANES.md`) |
| spec | 2 | `G-disclosure`, `G-hooks-on` |
| streetnton | 3 | `G-disclosure`, `G-hooks-on`, `W-design-shape` (no `DESIGN.md`) |

greenthread's branch on the desk that day was `claude/app-skeleton`; its threat model and risk
table may be on another branch.

## What the check looks at, and what it does not

| rule | what the check reads | what it leaves to a person or a project's own test |
|---|---|---|
| `L-in-the-source`, `L-held` | the lanes table: its columns, each state, what a waiting lane names, a branch for a lane in progress, one id per lane | whether git has the branch, and whether every branch not merged has a lane |
| `G-license-files`, `G-disclosure` | that the files are in git at the root | what `SECURITY.md` says |
| `G-spdx` | the first 2000 characters of every `.py`, `.js`, `.ts`, `.go` and `.rs` file | other kinds of code file |
| `G-hooks-on` | the clone's `core.hooksPath` | |
| `G-lock-file` | a lock file in git for each `package.json`, `Cargo.toml`, `pyproject.toml` and `Package.swift` that names a dependency | that the build installs from the lock file and nothing else |
| `W-prompt-budget` | the line count of `CLAUDE.md` and `AGENTS.md` | what the lines say |
| `W-design-shape` | arc42's twelve sections, by the words in the headings | what each section answers (`W-design-questions`) |
| `D-pattern-table`, `D-ports-table` | that the two tables are there | that every code file has a row (Banty's standards test does this) |
| `D-quality-checkable` | a check and an ISO/IEC 25010 characteristic in every row of the quality table | that the check exists and passes |
| `K-risk-register` | a likelihood of low, medium or high, and a harm, in every row of the risks table | whether the weights are right |
| `D-threat-model` | a threat model heading where the design doc uses a word such as privacy or encrypted | the model's content; a claim in other words |

## Not done or not verified

- No repo's `check.sh` runs the tool. Until one does, the tool reports and stops nothing.
- The staged-checks hook does not yet check `G-lock-file` or `G-disclosure`.
- The spec's rules say a design doc keeps its parts and ports tables; where they sit inside
  arc42's section 5 is not checked.
- No person has read this doc.

## Questions for the owner

1. **Which repos run the tool in their check first.** (1) Every repo with a `check.sh`, with
   today's faults listed as known so only a new fault stops a commit. (2) greenthread and Banty
   first. (3) None yet; the weekly rules check runs it and reports.
2. **Hooks in the nine clones that have them off.** (1) Turn them on now. (2) Leave them to
   `org adopt`.

## Nov 21, 2026, later: six repos' checks run the tool

The owner said to have each repo's check run the tool, with the faults of the day listed as
known. `tools/standards.py` gained `--known`: a repo's `standards-known.txt` lists the faults
it had, a fault on the list passes, a fault not on it fails, and a listed fault that is gone
fails until someone deletes its line, so a list only gets shorter.

| repo | where the tool runs | known faults | commit on `main` |
|---|---|---|---|
| banty | `lint.sh` | 4 | `9e85d6b` |
| beep-do | `lint.sh` | 3 | `40f7590` |
| dashboard | `lint.sh` | 3 | `7de97f9` |
| oasis-mod | `lint.sh` | 3 | `5779f17` |
| handoff-pi | `check.sh` | 4 | `c3195ad` |
| greenthread | `lint.sh` | 8 | `da76b53` |

Not done or not verified:

- jaspers-studio is not wired. Its hooks are on, and its pre-commit hook runs `lint.sh`, which
  needs the repo's installed tools; the working copy made for this change had none, and the hook
  refused the commit. Another session was also rewriting that repo's dated docs on `main` the
  same hour, which would have changed its list.
- bandit, the git worker, setup, silverforge and streetnton have no `lint.sh` or `check.sh` to run
  the tool from.
- Each added block was run by itself in its repo and passed, and `shfmt` and `shellcheck` pass
  on the changed `lint.sh` files. No repo's whole `lint.sh` or `check.sh` was run.
- None of the six commits is pushed.
- A clone's `G-hooks-on` fault is on a list where the clone that wrote it had its hooks off; the
  tool never calls that line gone, because another clone may still have them off.

## Nov 21, 2026, last: the faults fixed, and the ones left

The owner said to fix the faults and commit the fixes to `main`. Each fix below is on its repo's
`main`. Nothing is pushed.

| repo | fixed | left |
|---|---|---|
| bandit | a first `DESIGN.md` in arc42's sections, with the parts and ports tables; hooks on | `G-disclosure` |
| banty | `DESIGN.md` in arc42's sections; hooks on | `G-disclosure`; `G-lock-file` |
| beep-do | `DESIGN.md` in arc42's sections; hooks on | `G-disclosure` |
| the git worker | a first `DESIGN.md`, with a threat model from its own docs; hooks on | `G-disclosure` |
| dashboard | `DESIGN.md` in arc42's sections; hooks on | `G-disclosure` |
| greenthread | the `prototype` lane's state; hooks on | `G-disclosure`; `D-threat-model` and `K-risk-register` (the owner parked its design work on Nov 19); two lanes that wait and name nothing; a read-first file of 202 lines |
| handoff-pi | `DESIGN.md` in arc42's sections, a parts table, a first `LANES.md` | `G-disclosure` |
| jaspers-studio | nothing by this session; another session was changing its docs on `main` | `G-disclosure`; `W-design-shape` |
| oasis-mod | `DESIGN.md` in arc42's sections; hooks on | `G-disclosure` |
| setup | a first `DESIGN.md`, with a threat model from `SECURITY.md`; hooks on | none |
| silverforge | nothing; the repo has no commit yet | `G-license-files`; `L-in-the-source` |
| spec | hooks on | `G-disclosure` |
| streetnton | a first `DESIGN.md`; the lanes table's rows now follow its heading; hooks on | `G-disclosure` |

The owner said on Nov 21 to leave `SECURITY.md`: `G-disclosure` asks for a way to report a hole
and a time within which the org answers, and the owner has named neither.

How the design docs were written. One session per repo wrote each doc from that repo's own
files, in a working copy of its own. Where a repo's files state nothing for a section, the
section says "Not yet written" and names what is missing; section 10, the quality requirements,
says so in six of the nine. Every risk's likelihood, and every ISO/IEC 25010 characteristic,
is a session's estimate that the owner has not confirmed, and each doc says so. A part whose
pattern is not plain from the code has "not yet named" in its pattern cell.

Not done or not verified:

- No person has read any of the nine design docs.
- Banty's standards test could not run: the desk has Python 3.9 and the test needs 3.11. Its row
  checks were run by hand on the new doc and found nothing new.
- Beep Do's and the dashboard's standards tests each fail one case, and failed it before this
  work: two hook scripts have no row in the parts table.
- Banty's design doc leaves out the README's sentence on privacy, so the check asks it for no
  threat model. Banty's threats are in its docs/00, section 12, not in its design doc.
- Three repos on the desk have a branch other than `main` checked out (the git worker, greenthread,
  setup), so the check run in those folders reads that branch, not `main`.
- What the sessions found wrong in the repos and did not fix is in each doc's section 11.
