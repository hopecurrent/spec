# Glossary of the org's words, one meaning each

**Reader.** A session writing anything the owner reads, in any repo; the check in
`tests/test_spec.py`, which reads the table. After reading, the reader knows the one meaning of
each word the org uses, and which senses the org has retired.

**Status.** Current. Started 2026-11-08 from the seventeen words found used in more than one
sense ([docs/05](docs/05-are-the-rules-consistent.md), section 7). A word joins the table or
changes only at the owner's word, or through a session that records the owner's words beside it.
A project keeps its own glossary for its own words (WORKING.md, `doc-controlled-vocabulary`).

A program reads the table. The first column is the word, the second its one meaning, and the
third the retired phrases, exact and separated by `;`, which must not appear in the spec's files
(`doc-normalized-term-list`). An id that carries a retired word (`work-item-file-checked-against-git`) keeps its id, since an id is never
renamed (`doc-requirement-has-stable-id`).

| word | meaning | retired phrases |
|---|---|---|
| checked by | the check that enforces a rule, or "not yet checked"; a test checks a part | held by a test; Not yet held; not yet held; holds it; held to the |
| lane | one row in a repo's `LANES.md`: a piece of work with an id, a state and a branch; nothing else is a lane | |
| record | a test run's JUnit XML file, written by the runner; a dated doc is "a dated doc", a log line is "a log line" | |
| proposal | the mark on a rule or a doc that waits for the owner's word; nothing else | |
| box | the small question box under a report, with one or two buttons; "card" is the program's own big question card, which a session may use; a card a session draws itself is never used | |
| approval code | the eight-character code the git worker issues when the key does not answer; relayed word for word | |
| one-time code | the code a hardware key types on a touch; never repeated | |
| spec | this repo and its rules; a project's own document of exact behaviour is "a specification" | |
| specification | a doc in a repo's `specs/` that says what one thing is and does, and holds nothing else (`doc-specification-holds-only-behaviour`); in a doc it keeps its whole name, since "the spec" is this repo | |
| dated doc | a doc in a repo's `docs/`, titled with its kind and day: what happened and why, what is not verified, and the questions for the owner (`doc-dated-record-per-study`) | |
| report | what a session writes to the owner at the end of a turn, 150 words at most; a doc that reports a day's work is "a dated doc" | |
| check | a program that enforces a rule; "the maintain check" is the project's one command; a session "reviews" by reading | |
| port | a dependency seam (DESIGN.md, section 5); a network port is "a TCP port" | |
| root | the Composition Root; a repo's top folder is "the repo's top" | |
| release | the release run of the slow tests, and the protected `release` branch; a signed build is "a build" | |
| hook | a git hook; a session tool's hook is "a session hook" | |
| guideline | a platform's human interface guideline (INTERFACE.md, section 5); the org's rules are "rules" | |
| session | an AI session doing the work; a browser's is "a browser session", a sign-in's is "a sign-in" | |
| the owner | the one person every session works for, in every project; never a name, and never a project's name as a speaker | Jasper, Oct; Jasper, Nov; Hennri, Oct; Hennri, Nov |
| design doc | a project's `DESIGN.md`, the pattern table and the ports table; the spec's DESIGN.md is "the spec's DESIGN.md"; how a screen looks is "the V- rules" | |
| picture | the org's picture of its lanes (the dashboard); a photograph is "a photo"; a function's output is "its output" | |
| forced shutdown | the operating system ends a process, and everything it started, without the process's say, after a request to stop that the process did not follow; "stop" is the request, and a forced shutdown is what follows when the request fails. In prose the words "kill", "terminate" and "abort" are not used for it, in any form; the real name of a system call or a signal is a code name and stays, in code formatting (`kill`, `killpg`, `SIGKILL`, `TerminateProcess`). To force a shutdown of a process is the verb | |

**forced shutdown**, decided by the owner on 2026-12-18. Asked why the docs needed the exact word
"kill" for ending a process, and told that it names a different act from asking a process to stop,
the owner said:

> call it 'forced shutdown' then. easy

and then:

> please add a note in the style guides about this. don't want it brought up again!

The owner settled the word. A published style that suggests another word for it (Google's word list
suggests "stop", "exit", "cancel" or "end") gives way to it (WORKING.md,
`doc-controlled-vocabulary`). The retired words have no entry in the table's third column, since the
check there matches text exactly and cannot tell a code name from prose.
