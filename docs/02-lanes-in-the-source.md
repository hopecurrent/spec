# Proposal, Nov 6, 2026: what is being worked on, written in the source

The owner, 2026-11-06: "I would actually like something more visual. With schematic of the
current lanes that are open ... for the last part of the coding guidelines ... there needs
to be that in the code somehow, reflected, that what's being worked on. Flipping the script
and making issues go into the source." And, when a first draft said to start with one repo:
"This is outside of Henri. This is for the whole org." Of the first schematic: "I do like
the picture though."

Follows [01-how-a-session-reports.md](01-how-a-session-reports.md). Everything below is a
*proposal*.

**Every repo in the org keeps its lanes in one file in its source, and a check holds the
file to what is really open.** The picture of open lanes, for the whole org, is drawn from
those files and from nothing else.

**Today the lanes cannot be drawn from the source.** One repo names its lanes, in a dated
map (`hennri/docs/01-surface-area.md`), and a first picture of them was made by hand on
Nov 6. To find each lane's state took the map's tables, its seven "Built" and "Answered"
sections, the agenda, and the names of six branches; one lane's state is written nowhere.
The other nine repos have no lanes written. What git can say for all of them is which
branches are open and when each last changed, and that is what the first org-wide picture
is drawn from.

## What a lane's row would hold

One file at each repo's root, `LANES.md`, a table, one row for each lane:

| field | what it is |
|---|---|
| id | short and stable: `C3`, `O2`, `engine-1105` |
| what it is | one line, in the owner's words where there are any |
| whose | the owner's (a question to answer) or a session's (code or docs) |
| state | open, in progress, waiting, done |
| waits on | the lanes that have to be done first; empty when none |
| branch | the branch it is worked on, while it is in progress |
| doc | the dated doc that says more, when there is one |

A lane is opened, started and closed by a commit that changes its row, so the history of the
file is the history of the work. A session that picks work up starts by writing its lane's
row; one that finishes closes it.

## What would hold it

A test in each repo, as a standards test holds a repo's `DESIGN.md` now:

| what is checked | how |
|---|---|
| every row has an id, a state from the four, and whose it is | read the table |
| a lane in progress names a branch that exists | ask git |
| every branch that is not merged is named by a lane in progress | ask git |
| a lane that waits names lanes that are in the file | read the table |

## The picture

One screen for the org, in the form the owner liked: columns by state (yours to answer,
ready or waiting, in progress, done), a box for each lane, an arrow where one lane unblocks
another, and each repo's lanes together. Made from every repo's `LANES.md`. It is the
operations view the owner asked for: "a ongoing report of everything where everything is
at ... full screen thing that I check out and kind of get high level view of development."

## What is not done or not verified

- Nothing is written into the spec's rules, and no repo has the file.
- The first pictures were drawn by hand and from git's branches; they may be wrong where the
  docs are silent, and a branch is not always a lane.
- Whether a lane is the right size of thing for repos that have never used the word is not
  known.
- Where the picture lives (the dashboard repo is the likely place) is not designed.

## Questions for the owner

1. **Next step:** write this as a rule in the spec for every repo, have each repo's lanes
   file written from what its docs and branches say, and build the picture from the files?

## Built, Nov 6, 2026

The owner, asked whether to write the rule, the files and the picture: "Yeah, go ahead, that
sounds great."

- **The rule**: WORKING.md, section 4, `L-in-the-source` and `L-held`; in README.md's list
  and one screen; CHANGES.md. The folder every repo sits in tells each session to keep its
  lane's row.
- **The files**: `LANES.md` on `main` in nine of the ten repos. One was written by hand from
  its map, its agenda and its branches, 20 lanes; the others from their branches, each
  branch not merged a lane in progress described by its last change, for a session that
  knows the work to correct. Two repos have their checkout on another branch; their file was
  committed on `main` through a scratch checkout.
- **The picture**: in the dashboard repo, the one page of its program (at first beside a
  page of questions, which the owner took off the same day): a row for each
  repo, a column for each state, a box for each lane, read from every repo's file as it is on
  `main`; under it, what does not hold. The check (`L-held`) is its `dashboard/lanes.py`.
- **Checked:** the spec's own test, 6 passed; the dashboard repo's full run, 143 passed; the
  picture opened in the app's browser from the real files, where every file holds.
- **Not done or not verified:** one repo has no file: its commit check needs a formatter
  that is not installed on this desk, so nothing could be committed there. No repo's own
  lint script runs the check yet. Nothing of this is pushed. The lanes written from branches
  are a reading of git, not of the work. Arrows for "unblocks" are words on the box ("waits
  on"), not lines. The picture has not been tried by voice or with Narrator.
