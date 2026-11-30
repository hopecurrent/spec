# Study, Nov 5, 2026: how a session reports to the owner

The owner, 2026-11-05: "this was all started as part of the coding guidelines session. looks
like we've departed a little bit ... start a task for general QA for sessions, because I'm
seeing some I want to have a format for how I'm communicated with for these long-running
projects."

About every session in the org, so it is kept here, in the spec's own `docs/`, and what is
decided goes into WORKING.md, section 1. First written in Hennri (`hennri/docs/05`), where
the session it measures ran, and moved here on Nov 6 at the owner's word: "This is outside
of Henri. This is for the whole org."

**The spec has four lines on reporting and no format.** It says the answer comes first, that
anything substantial goes in a doc, that the owner follows a session by its task list, and
that a question left behind is asked again. It does not say what a report at the end of a turn
holds, how long it may be, or that it says whether the session is still on the task it was
started for.

**This session shows what that leaves open.** Its reports ran to 879 words, most named code,
and none of them said the work had left the guidelines task (the numbers are below).

**A format of five lines is proposed below**, with what could check each line. It is a
*proposal*, written before the owner said what they have been seeing, so that is the first
question at the end.

## What the spec says now

WORKING.md, section 1:

- "The answer first, then the details. Anything substantial goes in a doc in `docs/`, not a
  long chat answer."
- "The owner follows a session by its task list while it works."
- "A question asked earlier and left while other work ran gets asked again."
- A question is for a real choice the owner has not made; the owner is never handed a command.

Section 3 gives a dated doc its order (the owner's words, the answer first, what is not done,
questions for the owner). A report at the end of a turn has no such order.

## What this session did

Measured 2026-11-05 by a script over this session's transcript: the 25 turns the owner
started, Oct 27 to Nov 5, counting the last message of each turn.

| what | number |
|---|---|
| words in the last message of a turn | 26 to 879; the middle one 317; 13 of 25 over 300 |
| last messages that name code in backticks | 22 of 25; up to 18 names in one |
| last messages with a table | 2 of 25 |
| last messages with more than one question mark | 4 of 25; up to 8 in one |

**How the task moved**, by reading, not counted:

| day | the owner's words | what the session was doing |
|---|---|---|
| Oct 27 | "I'd like to start developing some coding guidelines." | the guidelines |
| Nov 4 | "Go ahead and move it." | the rules into the spec repo |
| Nov 4 | "Git keeps trying to ask me for credentials, why?" | the org's installer, in the setup repo |
| Nov 4 | "Yes, DESIGN.md" | Hennri's design doc and its test |
| Nov 5 | "Yes, the port" | Rust in Hennri's core |

*A reading:* each move was the owner's yes to a next step the session itself named at the end
of a report. No report said "this is no longer the guidelines task", so the yes was given
without that being said.

**What the owner had to say about the reports themselves** (Nov 4): "Answer the questions
first"; "I never did a forwarding checkout. I don't check out anything on my own. It's all
you.", after a report spoke of a checkout as the owner's.

## The format, proposed

*Proposal.* A report at the end of a turn holds these lines, in this order, and nothing else:

1. **The task.** The task the session was started for, in the owner's words, and whether this
   turn was that task. If it was another, which, and by whose word.
2. **What is true now.** What changed, in plain words. A code name only where the owner will
   need to say it.
3. **How it was checked.** What ran, with its count; what did not run or was not checked.
4. **Waiting for the owner.** One question at most, a real choice. Left out when there is none.
5. **Next.** The one next step, and whether it is still the task.

The details go in the dated doc or the agenda's log, linked in one line. The report has a
stated largest size, the owner's to set. *Proposal, after the owner's answer below:* 60 words,
no headings and no table.

## What could check it

*A reading* of "general QA for sessions": a check on the session itself, as the lint script is
a check on the code. Each line of the format would be a rule with an id, so a checker can be
made from it (the spec's README, "How a rule is written").

| what is checked | how |
|---|---|
| a report is within the largest size | count the words |
| it opens with the task line | match the line |
| one question at most | count |
| code names only where needed | count the backticks; the "where needed" takes a reader |
| nothing is handed to the owner to run | no command block in a message to the owner |
| the turn was the task, or the report says it was not | takes a reader, a model or the owner |

Where it runs is not designed: at the end of a turn, or over transcripts afterwards. It
touches two of the spec's "Named, not yet written": written for any LLM, and the validator of
language and intent.

## What is not done or not verified

- One session was measured. The script is not in the tree; it counted only the last message of
  a turn, missed the words the owner sent while a turn was running, and counts question marks,
  which is rough.
- The format has not been tried on a report.
- Nothing in the spec is changed.

## Questions for the owner

1. **What have you been seeing?** Your words stopped at "because I'm seeing some".
2. **Is "general QA for sessions" a check on the session itself**, as read above, or something
   wider?
3. **Do you read a report or hear it?** That sets the largest size and whether a table is ever
   right.
4. **When the next step is no longer the task**, what should a session do: stop and say so,
   offer a new session for it, or carry on with your yes as now?
5. **Is the format's home WORKING.md, section 1**, with its checks in the tooling repo when
   that exists?

## Answers, Nov 5, 2026

1. "Too long." Said of the first report written in the format above, which ran to about 280
   words under five headings. The format's lines each grew into a section; the size has to
   be part of the rule, not left open.
2. The size and the shape: "I think it can be 150 words. But the important part is that it
   needs to be in a format I can parse. Things like the last step that was complete, the
   questions that are from it that need answering, and then the next step."
3. What the owner has been seeing: "there's some internal prompting by Claude that's saying,
   find issues with this, do this, do that. And it's not evaluating the severity of things
   before moving on."
4. The questions, sorted: "a dashboard that's got like immediate blockers, that's always asked
   to me up front. Is there anything that's stopping work from going on? The second one is a
   list of large questions that need to be answered. Before whatever can be complete. The
   current task, etc. The third is a set of details. Things that are arbitrary, but do need
   some deciding. And can affect the shape of things. And then between details and what I call
   noise, I want there to be err on the side of noise, because I'll catch it later. It will
   bubble up if it's a real problem. That is as far as I want the formatting to go for
   questions."
5. For whom: "for basically every session that starts underneath Hope Current. In this entire
   org, so that I don't have to deal with noise. Because that's really the main problem."

These replace the five lines proposed above: the line for the task is not in the owner's
format, and the 60 words became 150.

## Built, Nov 5, 2026

- **The spec, version 2026-11-05**: WORKING.md, section 1, "What reaches the owner":
  `O-report`, `O-three-kinds`, `O-noise`, each with the owner's words as its source, a good
  and a bad example; the three in README.md's list and its one screen; CHANGES.md. Checked by
  the spec's own test, 6 passed, which knows the new id family.
- **The folder every repo sits in** (`CLAUDE.md` beside the repos, which every session on the
  desk is given): the shape and the sorting written out, so a session has them without
  opening the spec.
- **Hennri** names version 2026-11-05 in its `CLAUDE.md`.
- **Every question answered where it is asked** (`O-answer-where-asked`, the same day), after
  a report put one question in its text and another in a box, and the owner had buttons for
  only one: "I only see a button to answer one of the questions. So what do I do there? ...
  Can I get a little mini UI on these chats somehow?" All of a report's questions go on one
  card, each with its own choices. In the spec and in the folder's `CLAUDE.md`.
- **A microphone button on the card** (the owner: "put a microphone button on the prompt
  too"): tried once, on a panel the session drew with the open questions, their buttons, a
  Speak button and a Send button. The app's own question card has no microphone button and
  a session cannot add one. *Not verified:* whether the app lets a drawn panel listen; the
  panel says so on itself if it cannot.

**The summary of the concept** (asked for on Nov 6, "the conceptual summary is missing"; added to
`O-report` that day) was struck by the owner the same day, once tried: "scratch the summary
completely. It's not correct." The rule now says it was tried and struck.

**Not done or not verified.** No check holds the three rules yet: nothing counts a report's
words or matches its names. The names "Last step" and "Next step", and leaving out a kind
that is empty, are a *proposal*. The other repos' `CLAUDE.md` still name the version they
were on; the folder's file carries the rules to their sessions on this desk, and to none on
another machine.

**A drawn card cannot send** (found Nov 5, by the owner using it three times). A panel a
session draws in Claude's app can only put the answers into the owner's message box; they sit
there unsent, and what the owner dictates next is added to them. The owner: "these questions
aren't getting sent automatically. I clicked both of them". So the card that
`O-answer-where-asked` asks for is the app's own question card, which has no microphone
button, and the folder's `CLAUDE.md` now says so. *Not verified:* whether the app's own card
sends without a last press once every question is answered; whether a drawn card's Speak
button listens.

**The dashboard, answered Nov 5:** "Also one page." It is the shape of each session's report
and also one page that gathers every session's blockers and questions. The page is not
designed or built. The owner, asked where: "Do it here."
