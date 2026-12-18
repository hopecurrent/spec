# How the work goes

*Part of the spec; README.md names the version. First written in Jasper's Street Studio
(`CLAUDE.md`, "Guidelines"; `docs/04`; `docs/17`, section 8) and Hennri (`LOOPS.md`,
`WEIGHT-BEARING.md`). The dates are the days the owner said each thing.*

## 1. The owner and a session

The rules for how a session works with the owner. Ids `owner-`; each takes the form README.md, "How
a rule is written", asks. The owner's words that started each rule are its *Source*; the
studies are in `docs/`.

**owner-not-asked-inside-approved-task.** A session goes on to its next step without asking while that step stays inside the
task the owner approved. It stops with a report only when the task is complete, when a blocker or a
large question comes up, or when the next step is one the owner always decides. In a lane its
repo marks as a long run, a large question queues instead (`owner-long-run-queues-questions`).
*Why:* a yes asked before every step of approved work is a stop the owner did not need, and
the always-ask list already names what needs the owner's word. *Source:* the owner, Nov 8 ("I
keep getting asked before going to the next step ... it's annoying"; "Yes, change both").
*Checked by:* review: no report mid-task whose only question is the yes for a step inside the
approved task. *Not yet checked.*

**owner-long-run-queues-questions.** In a lane its repo's read-first file marks as a long run, a
session works until the lane's goal holds and the full check passes, or until every step left
waits on the owner. A commit is a checkpoint, not the end of the run. A large question goes into
the lane doc's dated section with numbered choices; the session takes the choice that stays
inside the approved task and that a later commit can undo, writes that it did, and goes on. When
no choice qualifies, the session parks that step and takes up another. An always-ask item parks
its own step and never ends the run while other steps remain. The run ends with one report that
carries the queue. *Why:* a session that stops at each commit or question hands the owner a
human-sized pull request and waits, when the rest of the lane needed nothing from the owner.
*Source:* the owner, Nov 23 ("i want to do work essentially forever until it's done or it can't
do it"; build lanes only). *Checked by:* review: no report ends a long run while a step that
needs nothing from the owner remains. *Not yet checked.*

**owner-reproduce-before-asking.** When someone says something broke, the session does it as a person
does, on the dev site or the kit, before asking; it asks only what no test can tell. *Why:* the
owner is not the test. *Source:* the owner, Nov 2. *Checked by:* review. *Not yet checked.*

**owner-goal-and-deadline-are-the-plan.** When the owner names a goal and a deadline, the plan is those things and
nothing else. Tooling, "while we're here" refactors and larger designs are the known sidetrack:
they go to the project's parked list or its proposals, not into the work at hand. A report says
whether the session is still on the task it started on. *Why:* one session started for
guidelines ended in the credential installer, and none of its 25 reports said so
([docs/01](docs/01-how-a-session-reports.md)). *Source:* the owner, Nov 5 ("looks like we've
departed a little bit"). *Checked by:* review of reports. *Not yet checked.*

**owner-decisions-in-docs-not-session-memory.** Nothing goes in a session's memory. A decision goes in the project's docs; a
rule in the spec; a study or a plan in its own dated doc. A tool's own memory, where the tool
keeps one, holds only pointers to those files. *Why:* a decision in a memory is a decision one
session knows. *Source:* the owner, Oct 28 ("all these decisions, all these questions that are
general, they all have to go into the guidelines ... you should be able to go through and not
see any conflicting information"). *Checked by:* the rules-check session reads the memory files
on the desk. *Not yet checked.*

**owner-no-regression.** Not regressing means the linters are clean, every test passes in the full
run, and nothing that worked stops working; when something does, the session stops, then names
what stopped working. Merging waits for the owner's final OK. Pushing: `git-push-only-own-branch`.
*Why:* the owner decides what ships. *Source:* the owner, Oct 30. *Checked by:* the full run at
merge (`test-lint-at-commit-full-run-at-merge`). *Not yet checked.*

**owner-model-agnostic.** "A session" is whatever runs the work, any maker's model; nothing in the spec or
in a repo's read-first file targets one. What a tool needs (its hooks, its settings) is a
pointer to the spec, kept in the setup repo, and names its tool. *Why:* maintenance
and testing move to a lower-cost backend. *Source:* the owner, Nov 4 ("I do want to make the
Claude-specific stuff more LLM-generic"). *Checked by:* the rules-check session: no model's or
tool's name in a rule. *Not yet checked.*

**What reaches the owner.** For every session in the org. The owner, Nov 5, on reports that
ran long and raised everything a session had found: "it's not evaluating the severity of
things before moving on"; "so that I don't have to deal with noise. Because that's really the
main problem."

**owner-answers-by-number-or-button.** The owner can answer every question in a report by saying a number or
clicking a button. A report asks all its questions in its text, after the report, each with its
own numbered choices, in the order of the kinds. The program's own question card may carry a
report's questions instead of the numbered text, each with its choices; no session draws a card
of its own. A report asks a question whose answer is not a choice in its text, and the owner
answers it by voice. *Why:* the owner reads on a phone and answers by pointer and by speaking,
not by typing; a report that asked one question in its text and another in a box gave the owner
buttons for only one of them, and the owner tried and refused the cards a session drew.
*Source:* the owner, Nov 5 ("I only see a button to answer one of the questions. So what do I do
there?"), Nov 6 ("Stop using cards everywhere"), Nov 7 ("make it honestly as easy as possible
for pointer and mouse"; "It's okay to use those little cards, just not the big ones"), Nov 8
("there's no card or easy to push button in new chats"; "Yes, change both"; "The big question
card is fine ... As long as it's just the normal card, but bigger"; "Yes, app's card"). *Checked
by:* review: no question in a report without its choices, no card a session drew. *Not yet checked.*

**owner-never-troubleshoots.** A session never asks the owner to troubleshoot. When it needs the owner's
hands or eyes, it asks for one plain observation or one broad action, said plainly, and does
the rest itself. *Why:* the owner is not the debugger. *Source:* the owner, Nov 6 ("don't ask me
to troubleshoot ... ask me for one plain thing"), Nov 7 ("Always do it yourself if you can").
*Checked by:* review. *Not yet checked.*

## 2. Words

**doc-restates-owner-in-standard-terms.** A rule, a design doc, a summary and a dated doc state each of the owner's
decisions in the field's standard terms, restated from the owner's words, not quoted. A session reads the owner's words for their technical
meaning and writes that meaning, restated, with the day the owner said it. A doc quotes the owner
only where the exact wording is itself the decision, such as a word the owner chose for a screen,
or the go-ahead that starts an account action (`account-change-recorded-in-doc`). Where the words could mean two
things, the session asks. No marketing language,
metaphors, or flourishes appear in code comments, docs, or anything else a person reads
(`doc-positive-statements`). The owner decides what to name things, and a name uses the field's
standard term (`doc-standard-terminology`); the owner's word is never adopted as an identifier
(CODE-STANDARDS.md, `decided-standard-term-names`). *Why:* an invented word has one reader who knows it, and a
quotation carries the tone and the loose ends of a conversation to a reader who needs the decision.
*Source:* Jasper's Street Studio, Oct; the owner, Nov 5; the owner, Nov 12 (the owner's words
restated in standard terms; docs/09); the owner, Nov 12 (the words read for their technical
meaning and restated, in place of quotations). *Bad:* a dated doc that opens with a paragraph of
the owner's speech, quoted. *Good:* the same doc opening with what the owner decided, in standard
terms, with its day. *Checked by:* review; a
check that no *Why* opens with a quotation mark is the smallest check. *Not yet checked.*

**doc-gender-neutral-pronouns.** No gendered pronoun for anyone unless the owner set it. A person is "they" or "the
person". *Why:* a guessed pronoun misnames someone. *Source:* the owner, Oct 25 (Henri is
"they", never "it"). *Checked by:* review. *Not yet checked.*

**doc-controlled-vocabulary.** One word for one idea. The spec keeps the org's words in
[GLOSSARY.md](GLOSSARY.md), each with its one meaning and the senses it retires; a project
keeps its own glossary for its own words. Names in code use those words, and a word that changes
there changes in the code and the docs the same day. Where a published style the org's checks use
suggests another word for an idea the glossary names, the glossary's word stands, and the org's own
style says it in the published style's place. *Why:* two words for one idea, or one word for two,
is where readers and sessions go wrong; and a check that suggests a word the owner already turned
down makes the next session ask again. *Source:* Hennri, the Words loop; the owner, Nov 6; the
owner, Dec 18 (forced shutdown, in GLOSSARY.md). *Checked by:* `tests/test_spec.py` reads
GLOSSARY.md and fails a retired sense used in the spec's own files; the prose check's
`HopeCurrent.ForcedShutdown` answers the retired words for a forced shutdown with the org's word,
and `tests/test_prose_check.py` runs it.

**doc-normalized-term-list.** A word that names something in the project is never used in another sense
anywhere the owner reads. In a project about sound, say "it works", not "it is sound"; where a
test "checks", say "it waits" or "it was stopped", not "it is held". If a reader could take a word
two ways where it stands, use another. *Why:* the owner read "sound if it grows alike
everywhere" as audio. *Source:* the owner, Nov 6 ("I am hoping for some way that I can
instruct you to use words that are not ambiguous like that"). *Checked by:* GLOSSARY.md's
retired senses, by `tests/test_spec.py` for the spec and by the rules-check session for the
repos. *Not yet checked* in the repos.

The rules for words and sentences (the owner, Nov 6; the reasons are in
[docs/03](docs/03-what-a-good-doc-is.md)):

**doc-standard-terminology.** Where the field has a standard term, a doc uses it, in its usual meaning. A
doc uses a project term only for something the field has no word for, and its first use in a doc
gives the nearest standard term. *Why:* a false friend is worse than a new word, because the reader
does not know that a definition exists. *Source:* Swift's API guidelines; RFC 4949; the owner, Nov
5. *Bad:* "A claim held by word is worded as a request." (Banty.) *Good:* "A property that depends
   on the other side's client is described as a request." *Checked by:* a list of known false
   friends. Only a reader can find a new one. *Not yet checked.*

**doc-plain-language.** A doc uses plain language, so its reader finds what they need,
understands it the first time, and can use it. Where no other `doc-` rule decides a question of words,
sentences or layout, the US Federal Plain Language Guidelines decide (March 2011, revision 1 of May
2011; in the public domain; last checked Nov 11, 2026). *Why:* a reader who understands a doc on the
first reading acts on it correctly, and plain language is the published standard for writing that
way. *Source:* the owner, Nov 11; the Federal Plain Language Guidelines, free from the US
government at <https://digital.gov/guides/plain-language> (the address the 2011 edition's old
links now lead to; checked Dec 10, 2026); docs/09. *Bad:* "Utilization of
the aforementioned mechanism facilitates remediation of synchronization anomalies." *Good:* "The
lock stops two writers from changing the file at once." *Checked by:* review. *Not yet checked.*

**doc-positive-statements.** A doc states what is true and what to do, in positive terms where it can, in
plain words, and without a verdict or a clever turn of phrase. A rule says what a thing does or
must do, and a sentence carries its meaning in its words. *Why:* a positive statement tells the
reader what is true or what to do; a verdict or a clever turn adds tone without information and
reads as talking down to the reader. *Source:* the owner, Nov 11; docs/09. *Bad:* "A design that
breaks one of these is wrong, however clean." *Good:* "These constraints together keep the
design safe and sound; every design meets all of them." *Checked by:* Vale's
`HopeCurrent.Positive` rule, which flags verdict words and negative turns for a person to
rewrite (`vale/`). *Not yet checked* in every repo.

**doc-explainer-and-arc42.** A project's design for one use case is a W3C explainer, and its design for the
whole system is its `DESIGN.md`, in arc42's sections and a technical style. *Why:* a proposal and a
standing description answer different questions: the explainer keeps the person's problem, the
goals, the non-goals, and the rejected options with reasons; arc42 keeps the parts, how they run,
where they run, the decisions, and the risks. *Source:* the owner, Nov 11 ("i like a combo of w3c
explainer for each of the use cases, maybe arc42 for the entire system"; "design.md keep, but needs
more technical style"); W3C TAG, *Writing Effective Explainers*, and its template; arc42 (CC BY-SA
4.0); docs/09. *Bad:* a `DESIGN.md` that holds a use case's rejected options beside the parts table.
*Good:* `docs/NN-explainer-what-it-is.md` for the use case, and its decision written into
`DESIGN.md`'s decisions section. *Checked by:* the template, which creates `DESIGN.md` in arc42's twelve sections; `doc-kind-fixes-sections`'s check of the headings. *Not yet checked.*

**doc-arc42-questions-before-design-change.** Before a session changes a system's design, it answers arc42's questions
for the change in the project's `DESIGN.md`: which constraint applies (section 2); what crosses
the system's edge (3); which part holds the change and what that part is responsible for (5); how
the parts run together in the scenario the change serves (6); where it runs (7); what the session
decided and which options it rejected (9); which quality goal the change serves and the scenario
that tests it (10); and what risk it adds (11). A section the change does not touch stays as it
is. A `DESIGN.md` that lacks a section the change needs gains that section in the same change.
*Why:* arc42's sections are the questions a design answers, and a design stays good when each
change answers them before the code; a session that reads only the parts table never meets a
constraint, a quality goal or a risk. *Source:* the owner, Nov 21, that arc42 helps a design stay
good because it asks the right questions; arc42, sections 1 to 12 (CC BY-SA 4.0);
`doc-explainer-and-arc42`. *Checked by:* review. *Not yet checked.*

**doc-claims-are-whole-sentences.** A claim is a whole sentence, with an actor, a verb, and the thing it acts
on. Prefer the explicit form to the short one, and keep *that*, articles, subjects, and verbs.
Headings and table labels are exempt. *Why:* small words signal structure to readers and to
translators. *Source:* Google and Microsoft on writing for a global audience; the owner, Nov 5.
*Bad:* "Promises stay a hard line." (Banty.) *Good:* "The product never states a property as a
guarantee unless cryptography enforces it." *Checked by:* a flag on a sentence with no verb,
which needs a part-of-speech tagger. *Not yet checked.*

**doc-pronoun-has-antecedent.** A pronoun or a label such as *it* or *the first way* refers to something
named in the same or the previous sentence. Otherwise the doc repeats the noun. *Why:* a reader who
lands in the middle of a doc has no earlier labels. *Source:* Google's course on words. *Bad:*
"Backups decide it, not speed." *Good:* "Backup behaviour decided the choice of key scheme, and
speed did not." *Checked by:* a flag on a paragraph that opens with *it* or *this*, and a cold read. *Not yet checked.*

**doc-subject-near-verb.** The subject and its verb stay close together. A clause does not sit
between them, and a sentence does not hold a clause inside a clause. *Why:* of the sentence faults
studied, this has the best evidence of harm, and it hurt experienced readers too. *Source:*
Martínez, Mollica and Gibson (2022); Gibson (1998). *Bad:* "The key, which a host that kept a copy
could replay, expires." *Good:* "The key expires. A host that kept a copy could still replay it."
*Checked by:* partly a syntax parser; untried. *Not yet checked.*

**doc-parallel-items-as-list.** Parallel items go in a real list, with each item a whole sentence. A
chain of reasoning stays in sentences, with its connecting words. *Why:* lists help readers find
things, and they hide the links between ideas. *Source:* Google's short-sentences lesson; the
Columbia accident report, chapter 7; the Federal Plain Language Guidelines, "Write short
sentences" and "Use lists for easy scanning" (<https://digital.gov/guides/plain-language>,
checked Dec 10, 2026). *Bad:* "It has three costs: work grows; a backup needs the
newest file; old keys fail." *Good:* a list of three whole sentences. *Checked by:* a flag on two or
more semicolons in a sentence, and on sentences over 25 words. These are flags for a person, and
never a failure. *Not yet checked.*

**doc-rule-form-do-x-because-y.** A rule takes the form "do X" or "do X, because Y". A session rewrites a rule of the
form "if A, then X" as a statement about A's case, and tries a new rule on the model in use before
it enters the spec. *Why:* every model measured followed conditional wording least, and the
effect of wording differs by model. *Source:* arXiv 2611.04367
([docs/07](docs/07-what-the-field-has-found.md)). *Checked by:* review; a flag on "if ... then"
in a rule is the smallest check. *Not yet checked.*

## 3. The docs

**doc-dated-record-per-study.** A study, a plan, a review, a design, or an account of work done is its own dated
doc, `docs/NN-what-it-is.md`, titled with its kind and day ("review, Oct 30, 2026"). It opens with
what the owner asked, restated in standard terms (`doc-restates-owner-in-standard-terms`), then the
sections, then what is not done or not verified, then questions for
the owner. A dated doc holds what a specification leaves out (`doc-specification-holds-only-behaviour`): what happened
and why, the reasons for what a specification requires, what is not verified about a
specification, and every question for the owner. When the owner answers and the session builds
it, a dated section at its end says what the session built and how it checked it.
*Why:* one shape for every doc that asks the owner something, and one place for what happened on
a day, apart from what a part does. *Source:* Jasper's Street Studio, `docs/04`; the owner, Nov 14
(the reasons and the questions go in a dated doc, and a specification holds neither). *Checked
by:* the template, which opens a dated doc with no `O-answer-first` heading or bold label;
`doc-kind-fixes-sections`'s check of the headings. *Not yet checked.*

**doc-single-source-of-truth.** One place holds the decisions, the parked items, and the work in
progress: the project's design doc for decisions, `LANES.md` for the work in progress, and the
docs for the rest. Parked means parked. One file records a decision, and every other place
links to it (CODE-STANDARDS.md, `decided-decision-recorded-once`). *Why:* a reader should not merge files.
*Source:* Jasper's Street Studio, Oct; [docs/06](docs/06-what-the-git-history-says.md).
*Checked by:* the rules-check session's duplicate search. *Not yet checked.*

**doc-newer-supersedes-and-says-so.** Where two docs disagree, the newer one says so at its top, and the
project's current place is current over any dated doc. Where the code and a doc disagree, the
code is current and the doc needs an edit. *Why:* a reader with two docs needs to know which to
trust. *Source:* Jasper's Street Studio, Oct. *Checked by:* review. *Not yet checked.*

**doc-measured-claims-with-date.** A doc measures each claim about a header, a time, a count, or a rate, and writes
it with the number and the date; a claim made by reading alone says so. *Why:* a number
nobody measured is a guess with a decimal point. *Source:* Jasper's Street Studio, `docs/27`.
*Checked by:* review. *Not yet checked.*

The rules for a doc as a whole (the owner, Nov 6;
[docs/03](docs/03-what-a-good-doc-is.md)). A doc is good when the reader it names can find what
they came for, understand it on the first reading, and act on it correctly, and when all its
content is true and current. A doc that states something false fails, even when its writing is
good. The table lists the kinds of doc.

| kind | who reads it | what they came for | model to copy |
|---|---|---|---|
| Decision study | the owner, deciding; later, someone asking why | a choice, or the reasons for one | Vulkan proposal, Rust RFC, decision record |
| Specification | someone building or testing a part | exact behaviour, and nothing else (`doc-specification-holds-only-behaviour`) | RFC, or an OpenGL or Vulkan extension |
| Rule | a session; someone writing a check | what must be true, by its id | Vulkan's Valid Usage statements |
| Explanation | an expert or a curious visitor | how it works and why | W3C explainer |
| Use case design | the owner, deciding; later, someone building it | the problem, the goals, the proposal, and the rejected options with reasons | W3C explainer (`doc-explainer-and-arc42`) |
| System design | someone building, running, or changing the system | its constraints, parts, runtime, deployment, decisions, and risks | arc42 (`doc-explainer-and-arc42`) |
| How-to guide | someone doing one task | that task done correctly and safely | Diátaxis how-to |
| Research record | a session checking a source | what a source said on a stated day | RFC 4949 |

**doc-states-audience.** A doc says near its top who its audience is and what they can do after reading it.
*Why:* every other choice in a doc depends on this one. *Source:* Google's technical writing course;
CUDA's and PostgreSQL's prefaces. *Bad:* "Study, Nov 5."
*Good:* "Audience. An operator restoring a backup after a disk has failed." *Checked by:* a check that
the line exists. *Not yet checked.*

**doc-kind-fixes-sections.** A doc is one kind from the table below and has that kind's sections, in order. A
section with nothing to say says "None", with a reason where a reader would expect one. A doc has
its kind's sections and no others: a specification gains no section for its status, its history,
its reasons, or its questions (`doc-specification-holds-only-behaviour`). The kind also decides where a doc lives: a
specification in the repo's `specs/`, and a study, a plan, a review, a design, or an account of
work done in `docs/` (`doc-dated-record-per-study`). *Why:* a
fixed shape lets a reader find things, and it makes a writer face the hard sections. *Source:*
OpenGL's extension template; IETF required content; Python's PEP 12; the owner, Nov 14 (a
specification and a dated doc stay apart). *Bad:* a study that also holds
the only description of a part's behaviour. *Good:* a specification with Words, Requirements, What
is not protected, and Tests, in that order. *Checked by:* a check of the headings. It proves that a
section exists, and nothing about its quality. *Not yet checked.*

**doc-specification-holds-only-behaviour.** A specification says what one thing is and does, and holds nothing else. It
lives in the repo's `specs/` folder, as `specs/NN-what-it-specifies.md`, the current place for
what its subject is and does (`doc-single-source-of-truth`). Its title names its subject and carries no
date. It has no status line, no history, no reason for what it requires, and no question. It
reads as the first account of its subject: it states what is true now, and git keeps what
changed, what a session added, and what an earlier version said. It defines every term it uses,
or links at first use to the specification or the glossary that defines the term
A session changes it in place. A rule is another kind of doc, and keeps its
reason and its source beside it (README.md, "How a rule is written"). The reasons for what a
specification requires, what is not
verified about it, and every question for the owner go in a dated doc (`doc-dated-record-per-study`), and the
specification changes once the owner has answered. *Why:* a reader who wants to know what a part
does reads that and no account of a past day; a builder who meets a question, a struck sentence,
or a reason in a specification can read it as something the part must do, and build the wrong
part. *Source:* the owner, Nov 14 (a specification and a dated doc are two kinds of doc, and the
owner keeps them apart, first in one project's docs and then across the org; a rule keeps its
reason beside it); greenthread,
`specs/README.md`; Banty's `specs/` folder, the org's first; docs/11. *Bad:* "Spec 4 on the
store. Nov 5, 2026. Experimental. `store.one-writer` was added after the first test run; whether
a reader may also hold the lock is a question for the owner." *Good:* "The specification of the
store. `store.one-writer`: The store MUST refuse a second writer while a first holds the lock."
*Checked by:* a check that no file in `specs/` has a date in its title, a status line, or a
heading for its history, its reasons, its questions, or what is not verified. *Not yet checked.*

**doc-requirement-has-stable-id.** In a specification or a rule, each requirement stands alone and has a stable
id. It names who must act, under what condition, and what they must do. MUST, MUST NOT,
SHOULD, SHOULD NOT and MAY in capitals appear only in requirements, with the meanings BCP 14
gives them; in lower case these words carry their ordinary English meaning. A label marks
everything else as informative. An id is never reused for a changed meaning. *Why:* a tool can
report a stable id, and a test can name one. *Source:* Vulkan's style guide; BCP 14, which is RFC
2119, "Key words for use in RFCs to Indicate Requirement Levels" (Bradner, March 1997), and RFC
8174, "Ambiguity of Uppercase vs Lowercase in RFC 2119 Key Words" (Leiba, May 2017), both free
at <https://www.rfc-editor.org/info/bcp14> (checked Dec 10, 2026); Mark Nottingham on reading
RFCs. *Bad:* "A key made for one job is refused." *Good:* "`keys.one-role`: The key store MUST
refuse a request to use a key for any role but the one it was made for." *Checked by:* a check
that every id is unique and appears in a test record, as Vulkan compares its spec, code, and
tests. *Not yet checked.*

**doc-requirement-well-formed.** A requirement in a specification, a rule or an issue a session
will build is unambiguous, complete, singular and verifiable. Unambiguous means it has one
reading. Complete means it states everything a builder needs and leaves no part to be decided
later. Singular means it asks for one thing; a requirement that asks for two becomes two, each
with its own id. Verifiable means a test, an inspection or a measurement can show that the built
part meets it, so it gives a number and its unit where a vague word would stand. *Why:* a builder,
a session and a test each read a requirement once and act on it. A second reading, a missing
part, two asks joined by "and", or a claim no test can decide each lets the part that is built
differ from the part that was asked for, and a requirement no test can decide has no test to
trace to (`design-requirement-traceability`). *Source:* ISO/IEC/IEEE 29148:2018, *Systems and
software engineering — Life cycle processes — Requirements engineering*, second edition
(November 2018), its characteristics of an individual requirement, sold by ISO
(<https://www.iso.org/standard/72089.html>) and by IEEE
(<https://standards.ieee.org/ieee/29148/6937/>); INCOSE, *Guide to Writing Requirements*,
version 4 (INCOSE-TP-2010-006-04, July 2023), sold in the INCOSE store and free to INCOSE
members, with a free summary sheet; both restated here in the org's words; the owner, Dec 10.
*Bad:* "The sync SHOULD be fast and MUST handle errors appropriately." *Good:* "`sync.send`:
When the phone regains a network connection, the sync service MUST send every queued change
within 5 seconds." *Checked by:* review, against the four characteristics; Vale's
`HopeCurrent.WeakPhrases` flags the vague words (`doc-requirement-weak-phrases`). *Not yet
checked* for singular and verifiable.

**doc-requirement-ears-patterns.** A requirement in a specification or an issue a session will
build takes one of the five EARS patterns, with a BCP 14 keyword where EARS writes "shall". The
patterns are ubiquitous (`The <system> MUST <response>.`), event-driven (`When <trigger>, the
<system> MUST <response>.`), state-driven (`While <state>, the <system> MUST <response>.`),
unwanted behaviour (`If <unwanted condition>, then the <system> MUST <response>.`), and optional
feature (`Where <feature is included>, the <system> MUST <response>.`). MUST NOT, SHOULD, SHOULD
NOT or MAY take the place of MUST where the requirement's level calls for it
(`doc-requirement-has-stable-id`). A rule in this spec keeps the form
`doc-rule-form-do-x-because-y` asks for, and takes no EARS pattern. *Why:* a fixed pattern makes
a requirement name its actor, its trigger or state, and its response, so a reader and a test find
the same three parts, and a check can find a requirement that lacks one. The org writes the
keywords of BCP 14, so the patterns use MUST where EARS uses "shall". *Source:* Mavin, Wilkinson,
Harwood and Novak, "Easy Approach to Requirements Syntax (EARS)", 17th IEEE International
Requirements Engineering Conference (RE '09), August 2009, pages 317 to 322,
doi:10.1109/RE.2009.9, in IEEE Xplore; Alistair Mavin's guide to EARS, free at
<https://alistairmavin.com/ears/> (checked Dec 10, 2026); the owner, Dec 10, who on Nov 21 had
struck a narrower EARS rule (docs/12). *Bad:* "Errors from the server are retried." *Good:*
"`sync.retry`: If the server answers a send with an error, then the sync service MUST send the
change again after 30 seconds." *Checked by:* review; a check that each requirement opens with
"When", "While", "If", "Where" or "The" and carries one BCP 14 keyword is the smallest check.
*Not yet checked.*

**doc-requirement-weak-phrases.** A requirement leaves out weak phrases, options and incompletes,
and states the measure, the choice or the missing part in their place. The org's list, after the
categories of NASA's Automated Requirement Measurement (ARM) tool, has three parts. The weak
phrases are adequate, as appropriate, as applicable, as a minimum, be able to, be capable of,
capability of, capability to, easy, effective, if practical, normal, provide for and timely, with
the org's own additions and/or, as needed, etc., if possible, sufficient and user-friendly. The
options are can and optionally; ARM also counts "may", and the org leaves it out, because MAY in
capitals is a BCP 14 keyword (`doc-requirement-has-stable-id`). The incompletes are TBD, TBC, TBE,
TBR, TBS, not defined, not determined and but not limited to. *Why:* each of these words leaves
the reader to decide how much, which one, or what is missing, and a requirement that a session
must decide for itself is not yet a requirement. ARM counted these words in NASA's requirement
documents because they mark a requirement that needs another pass. *Source:* Wilson, Rosenberg and Hyatt, "Automated Analysis of Requirement Specifications",
Proceedings of the 19th International Conference on Software Engineering (ICSE '97), ACM, 1997,
pages 161 to 171, doi:10.1145/253228.253258, in the ACM Digital Library; Wilson, "Writing
Effective Requirements Specifications", Software Technology Conference, April 1997, for ARM's
weak phrases and options; Rosenberg, Hyatt, Hammer, Huffman and Wilson, "Testing, Requirements,
and Metrics" (1998), which describes ARM, free on NASA's technical reports server at <https://ntrs.nasa.gov/citations/19990095055>
(checked Dec 10, 2026); the owner, Dec 10. *Bad:* "The log viewer MUST load in a timely manner
and show errors, warnings, etc." *Good:* "`log.load`: When the person opens the log viewer, the
viewer MUST show the newest 200 lines within 1 second." *Checked by:* Vale's
`HopeCurrent.WeakPhrases` rule (`vale/`), a suggestion for a person to read, which flags every
item on the list but "can". "Can" is too common in other prose for a check, so review finds it.
*Not yet checked* in every repo.

**doc-security-claim-names-attacker.** A doc that makes a security claim names the attacker first. It then lists what the
system protects and under which conditions, and what it leaves unprotected and why. *Why:* a
test needs an attacker to check a claim against. *Source:* RFC 3552, section 5; RFC 8446,
Appendix E. *Bad:* "Protection against a malicious party is narrow." *Good:* "Attacker: a
storage host that keeps every byte. The host cannot read a file without its key. A user who was
once given a key keeps it, so their copy stays readable." *Checked by:* a required heading, and
a reviewer. *Not yet checked.*

**doc-architecture-decision-record.** A decision study lists the options considered, gives the reason for each one
it rejected, and keeps numbered issues that each carry the mark OPEN or RESOLVED. *Why:* written
reasons stop settled questions from coming back. *Source:* OpenGL's Issues section; Vulkan's
proposal template; PEP's Rejected Ideas; Nygard's decision records. *Bad:* "Decided: one key per
user." *Good:* "Issue
1. One key per file, or one per user? RESOLVED: one per user, because with one per file a
   restored backup brings a deleted file back." *Checked by:* a check for the section and the
   marks. *Not yet checked.*

**doc-gherkin-scenarios.** The made-up situations a program is tested against (an allowed action, one to ask
about, one never allowed, someone talking the program round) are written once, as scenarios in
Gherkin's shape (given, when, then). People read that text and the tests run it. *Why:* one text
serves the person and the test; without it a situation is prose in a design doc and code in a
test, and the two drift apart. *Source:* Gherkin; North, "Introducing BDD" (2006); the owner,
Nov 21. *Checked by:* the test runner reads the scenarios. *Not yet checked.*

## 4. The loops

From Hennri (`LOOPS.md`). The steps are the owner's words.

**The general loop is reach, test, measure, maintain, reach again.**

| step | what it means | what it leaves behind |
|---|---|---|
| **reach** | take on one thing just beyond what the system does now. Small. | the item moved to "in progress", with the loop named |
| **test** | write down what doing it looks like before trying. A test that already passes reaches nothing. | a test, failing at first |
| **measure** | run it and take numbers; take a part away to see what changes | the numbers and the command that made them |
| **maintain** | "don't step back. Get the weight-bearing parts secure, and rest on them instead of the scaffold." | the parts the rest stands on, named and checked by tests; scaffold taken away |
| **reach again** | the next item, now from a higher place | |

A reach that still stands on scaffold (mocks no longer needed, special cases, hand-held steps)
is not finished.

**Test, optimize, test.** Make a thing better without changing what it does: record the numbers
before, change one thing, record them after; keep the change only if it improves the measure in
question and makes the rest no worse.

**Heal and rest.** Keep the code organized and following good design. Larger designs come up as
proposals inside this loop, not as changes made in passing by another.

**Other loops, already run:**

- **Talk, propose, decide.** The session writes up design talk; what is not decided goes to
  proposals; what the owner decides goes into the project's design doc, under its topic
  (`doc-single-source-of-truth`).
- **Mock, then real.** A thing first works against a fake at its boundary, then against the
  real surface.
- **Take a part away.** Remove a part and measure what changes, to show which part is doing the
  work.
- **Words.** See section 2.

**maintain-check-runs-first.** The maintain check runs first. If something stepped back, that is the
work. On a desk, the check includes the org's scheduled jobs: the session runs `cron/status.py`
from the `setup` repo and tells the owner whatever it prints, as a blocker. *Why:* a backup's
failure could only show in a log until a session looked. *Source:* the owner, Nov 6 (every
session checks, in words any tool can follow, never a tool's own setup). *Checked by:*
`status.py` itself prints nothing when all is well. *Not yet checked* that a session ran it.

**Lanes, the work in progress written in the source.** The owner, Nov 6: "there needs to
be that in the code somehow, reflected, that what's being worked on. Flipping the script and
making issues go into the source."

**work-item-file-in-repo.** Every repo keeps a file at its root, `LANES.md`, with one table, a row
for each lane: its id, what it covers, who works it (`owner`, a question to answer; `session`, code
or docs), its state (`open`, `waiting`, `in progress`, `done`), the lanes it waits on, its
branch while in progress, and the doc that says more. A row is one line; what is longer
goes in the lane's doc. A lane opens, starts, and closes with a commit that changes its row.
A session that takes work up writes its lane's row first, and closes it once the work
merges; work done on `main` names `main` as its branch. *Why:* the work in progress then sits
where the work is, in one shape, and the org's picture of every open lane draws on these files
and on nothing else. *Source:* the owner, Nov 6. *Checked by:* the spec's `tools/standards.py`, in a repo whose check runs it; `work-item-file-checked-against-git`.

**work-item-file-checked-against-git.** A check holds each lanes file to what is really open: every state is one of the
four; a lane in `waiting` names at least one lane, and every lane it names is in the file; a
session's lane in progress names a branch git has; a lane in progress names every branch not
merged into `main`; no two lanes share an id. *Why:* a list of work that nothing checks
drifts from the work within a week. *Source:* proposal ([docs/02](docs/02-lanes-in-the-source.md)),
kept. *Checked by:* the spec's `tools/standards.py`, in a repo whose check runs it; the org's picture of the lanes (the dashboard repo's `lanes.py`), which
reads every repo's file and shows what does not hold. *Not yet checked* in each repo's own lint
script.

## 5. What the work stands on

From Hennri (`WEIGHT-BEARING.md`).

**maintain-single-check-command.** One command is the whole maintain check. It runs every test and every
suite; the check takes in a new suite the moment it appears, because the runner finds suites by
itself. *Why:* a check nobody has to remember is a check that runs. *Source:* Hennri.
*Checked by:* the runner's own test that it found every suite. *Not yet checked.*

## 6. Tests and their records

From Jasper's Street Studio (`docs/04`, "Record what you see"; the owner, Oct 27: "it was working -
wasn't it? did we even record that?").

**test-run-writes-junit-report.** Every test run leaves a record of when it ran, which machine, which commit and
whether the tree had changes not committed, each test's result and the number it measured. The
test runner writes it, passed or failed, as JUnit XML, one file per run. The record goes to the
store the project's design doc names, outside the tree (`decided-test-reports-outside-tree`). *Why:* "it worked at the
demo" is not a record. *Source:* the owner, Oct 27. *Checked by:* the runner's own test. *Not
yet checked.*

**test-reports-automated-only.** Every record comes from an automatic process. Something that matters on
the real device gets a test that does it, run by something nobody has to remember. *Why:* a
record made by hand varies with the person and the day; an automatic record comes from the same
process every time, so a reader can compare two records. *Source:* the owner, Oct 27 ("Nothing
should be by hand here. It's all automatic. It's got to be the same process every time.").
*Checked by:* review. *Not yet checked.*

**test-end-to-end-not-proxy.** A test checks what the person does, not a stand-in. "The network is on
the air" is not "a phone can join it". When a test can only check a stand-in, its name and its
result line say so. A device that is not attached is a skip that says so, never a pass. *Why:*
readers take a pass on a stand-in as a pass on the thing. *Source:* the owner, Oct 27. *Checked by:*
review of skip reasons in the records. *Not yet checked.*

**test-reports-name-device-by-role.** Records name devices by their part ("the tablet"), never by hardware
address, and never a person's own device. *Why:* DESIGN.md, section 4, "What is never kept".
*Source:* the owner, Oct 27. *Checked by:* a check of the records for addresses. *Not yet checked.*

**How to write a test**, with ids so a check can name them. Found across the org in
Hennri's long look (`docs/03`, Nov 3); the owner, Nov 4: "yes."

**test-checks-one-behaviour.** A test checks one thing the owner or a person would name. When a change makes
an old test expect something new outside its subject, the test had two claims: the new claim
gets its own test, the old one keeps only its own, and the session runs the new test against the
code from before, where it fails. *Why:* a test with two claims fails for either, and says
which only to someone who reads it. *Source:* the owner, Nov 1 (`docs/04`, rule 6). *Checked by:*
review. *Not yet checked.*

**test-contract-suite-every-implementation.** One suite runs against every implementation of a part: the fake and
the real one, the CPU and the GPU, each language's side of a protocol. The suite knows the
answer, kept with the suite; the suite checks each implementation against that answer, never one
against another. *Why:* a fake that is not checked against the suite drifts from the real thing,
and a second implementation that is not checked against it amounts to a second design. *Source:*
*Software Engineering at Google*, ch. 13 ("Fakes Should Be Tested"); Hennri,
`core/tests/think.rs`; Fuchsia's GIDL. *Checked by:* a suite runner that takes the
implementation as a parameter, and a test that lists them. *Not yet checked.*

**test-end-to-end-marked-release-only.** A test that runs a whole program as a person runs it (a browser, the
device, a watch run for real) carries the release-test mark and runs at release, not at merge; a
test finds one left unmarked. *Why:* the merge run stays fast enough to run; what is slow is
still run, on purpose, before anything ships. *Source:* the owner, Oct 31 (`docs/29`). *Checked by:*
Jasper's `tests/test_standards.py`, which is the shape. *Not yet checked elsewhere.*

**test-data-builder.** Test data comes from a builder that fills in every default and takes overrides
for what the test is about (`ctx({commits: [...]}, rules)`; `chat("alpha", answer="Done.")`).
*Why:* a test shows only its subject, and a new field changes the builder, not every test.
*Source:* Meszaros, Test Data Builder; the git worker, `test/policy.test.ts`; Beep Do,
`tests/test_brain.py`. *Checked by:* review. *Not yet checked.*

**test-mutation-score.** A mutation score over a change's changed lines measures its test quality;
a score below the repo's stated threshold fails the check. Coverage and "test-first was
followed" are not the measure. *Why:* a mutation score separated good tests from hollow ones
where coverage and test-first instructions did not. *Source:* Böckeler, Aug 10, 2026; TDAD,
arXiv 2603.17973 ([docs/07](docs/07-what-the-field-has-found.md)). *Checked by:* a mutation tool
in the merge run, per language; which tool is open. *Not yet checked.*

**test-property-based-and-fuzz.** A protocol boundary with stated sizes (PROTOCOLS.md, `protocol-bounded-sizes`) and a signed or
hashed record each get a property-based test or a fuzzer: random inputs against the stated
properties, a short run at merge and a long run at release. *Why:* an example test cannot reach
the inputs an attacker sends. *Source:* Claessen and Hughes, QuickCheck (2000); Hypothesis;
proptest; OSS-Fuzz; the owner, Nov 21. *Checked by:* the project's standards test fails a
boundary type with no property test. *Not yet checked.*

**test-independent-session-declares-done.** A fresh session that runs the program and the checks declares "Done" and
reports the command and its output. The session that built the change does not declare it
done; agreement among sessions is not evidence, a passing check is. *Why:* a session
approves its own work, and eighty agents once agreed on a fault that did not exist. *Source:*
Anthropic's harness post, Mar 24, 2026; arXiv 2604.19049
([docs/07](docs/07-what-the-field-has-found.md)). *Checked by:* the merge record names the
evaluating session. *Not yet checked.*

**How tests stay fast.** The owner, Nov 4: "Nobody wants testing to become a constant factor
... You want to reorganize your code so that testing's fast, because then you can write code
faster." What is in force, and where it comes from; more is to come here (README.md, "Named,
not yet written").

- **The merge run and the release run are apart** (below), and a test is a unit test unless
  it says otherwise (DESIGN.md, design-unit-test-imports-one-unit).
- **The code's layout lets most tests use no device, file, clock, or process.** A
  part takes its ports and makes nothing itself (DESIGN.md, section 5), so a unit test builds
  it with fakes and calls a function. A test that needs the real thing is the exception and
  says so (`test-end-to-end-not-proxy`; `test-end-to-end-marked-release-only`).
- **Checks run cheapest first and stop at the first finding.** The lint script stops at the
  first tool that finds anything; the git server's policy layers run in the same order
  (the git worker).
- **Every subprocess in a test has a timeout**, and a test that may hang runs alone under one
  ([docs/08](docs/08-things-that-bite.md)).
- *Proposal:* the record says how long each test took (JUnit XML carries it), and maintain
  looks at the slowest tests of the merge run.

**test-lint-at-commit-full-run-at-merge.** A commit runs the linters and nothing else (the pre-commit hook). While
working, a session runs by hand only the tests that cover what it changed. The full run happens
once per change, when the work is complete and the owner has said to merge or install; the
change keeps its record (`decided-test-reports-outside-tree`), and then the change merges. *Why:* a full run is slow, so
it runs once, when the owner gives the final yes to merge, and a commit stays fast. *Source:*
the owner, Oct 30 ("i don't want tests run in full until it's time to merge and i give the final
ok"). *Checked by:* the merge record. *Not yet checked.*

**test-one-command-every-machine.** The full run is one command, the same on every machine. The script or test that
needs something a machine lacks handles the lack, skipping and saying so; never a second list in the
workflow. Tests run on any machine without the target hardware, through fakes at the boundary
(DESIGN.md, "Fake"). *Why:* one command on every machine makes results comparable; code that depends
on a platform sits below that command. *Source:* the owner, Oct 30 ("all machines should be the
same. platform dependent code can be delegated further down"). *Checked by:* the runner. *Not yet
checked.*

## 7. Commits and the git server

The org's repos live behind one git worker (the the git worker repo), which refuses a push that
breaks `git-protected-branches`, `git-file-size-limit` or `git-no-cloud-key-pattern`; each repo's hooks check the rest. This section holds these rules once; the cloud's `ORG-INSTRUCTIONS.txt` and
every repo's hooks point here.

**git-conventional-commit-subject.** A commit subject matches the server's pattern
`^(feat|fix|docs|chore|refactor|test|ci|build|perf|style)(\([a-z0-9-]+\))?!?: [a-z].+`: a type,
an optional one-word scope, an optional `!`, a description that starts with a lowercase letter;
10 to 1024 characters. The subject says what the change does rather than where or how the writer
made it. *Why:* one pattern the hook and a reader share; a subject that says where
serves only the writer. *Source:* the git worker, `commitMessage.subjectPattern`; the owner, Nov 4
("it really should be about what the subject does"). *Checked by:* each repo's `.githooks/commit-msg`.

**git-hooks-path-set.** Each clone turns its hooks on once (`git config core.hooksPath .githooks`).
The pre-commit hook runs the linters: no commit while they find anything. *Why:* a check at
commit time costs seconds; the same finding at push time cost two history rewrites. *Source:*
[docs/06](docs/06-what-the-git-history-says.md). *Checked by:* `setup`'s installer, which sets the hooks path in the clone; `org clone` and `org adopt` turn a clone's hooks on, and the cloud session
start turns them on for every repo in its container.

**git-every-commit-builds.** Every commit on a branch builds, passes the linters, and passes the tests of the
code it changes, by itself, on each system its parent commit built on. A merge commit is a commit
and keeps the rule. A commit that changes an interface changes every caller and every test that
names it, in the same commit. The commit that first makes a repo build on another system is the
first that must build there. A refactor that moves code before the other system's own code is
written keeps that system building with what its parent had, moved as it is, and a later commit
replaces it. A lane that needs another lane's interface starts from the commit that adds the
interface, or merges that lane before it goes on, so no lane commits code or a test that
compiles only after a join. Before a session proposes a branch for `main`, it folds each commit
that does not build into the commit that makes it build; it rewrites only its own lane's branch
and never `main` (`git-protected-branches`). The full run still happens once, at merge
(`test-lint-at-commit-full-run-at-merge`): this rule asks of each commit the build, the linters
and the tests a session already runs while working. *Why:* a commit that builds can be reviewed
alone, reverted alone, and found by `git bisect`; a commit that does not build is a checkpoint
nobody can go back to (`owner-long-run-queues-questions`), and its reviewer must read the whole
branch to judge any part of it. On one branch of Dec 17, made by parallel lanes and built on
Windows, where its tip builds, 18 of 23 commits sampled did not compile with their tests, 4 of
them not in the code that ships, and 9 of its 14 merge commits did not either (CHANGES.md,
2026-12-17). *Source:* the owner, Dec 17
(each commit builds by itself; a change nobody can review is not reviewed); the Linux kernel's
"Submitting patches", section "Separate your changes", which asks that the kernel build and run
after each patch of a series, for `git bisect`; Git's `git-bisect` manual. *Checked by:* a job
on each pull request that checks out each commit from `main` to the branch's tip in turn and
runs the build and the linters there, on each system the repo builds on; on a desk the pre-push
hook does the same for the desk's one system (`git rebase --exec` runs a command at each
commit). *Not yet checked.*

**git-change-one-purpose-reviewable.** A change proposed for `main` has one purpose, which its title says in one
sentence, and is small enough for one person to read all of it in one sitting (*proposal*). One
purpose is one of these: code moved with nothing changed that a test can see; one new behaviour
with its tests; one fix with its test (`decided-fix-carries-failing-test`); a dependency added
or moved to another version; a document. Work with more than one purpose is more than one lane
(`decided-work-item-is-one-branch`); the lanes merge in the order they depend on each other, and
`main` passes its full run after each. A session that finds a second purpose in its work opens
that lane or parks it (`owner-goal-and-deadline-are-the-plan`); it does not stop to ask about a
size, and no check refuses a change for its line count (the owner, Nov 21). The change's
description gives its size by kind, each measured: new code, moved code, tests, generated files
(a lock file, a baseline, an icon) and documents. Where the new code passes 400 lines, the
description says why the change is one purpose and not two. *Why:* "one purpose and its checks
pass" was true, as its session read it, of a branch with 13,802 added lines in 180 files (Dec
17), and the owner could not review it; a reviewer finds fewer of a change's faults as the
change grows, and past a few hundred lines mostly approves. The cap of 300 lines made sessions
stop and split by count (the owner struck it on Nov 21); this rule splits by purpose and asks
for the sizes, and stops nobody. *Source:* the owner, Dec 17 (a change of that size cannot be
reviewed); Google's Engineering Practices, "Small CLs"; Cohen, *Best Kept Secrets of Peer Code
Review* (SmartBear, 2006), on reviews at Cisco: 200 to 400 lines of code at a time. *Checked by:*
review of the title and the description; the job of `git-every-commit-builds` can print the
sizes by kind. *Not yet checked.*

**git-spdx-license-identifier.** Every code file (`.py`, `.js`, `.ts`, `.go`, `.rs`) carries `SPDX-License-Identifier:`
in its first 2000 characters, built files included; the identifier is the org's
(`decided-one-license`). *Why:* a built bundle once had its branch's history rewritten for the lack. *Source:* the git worker's rules; the owner, Oct 29.
*Checked by:* `reuse lint` in each repo's check; each repo's `.githooks/commit-msg`, through the setup repo's tested `githooks/staged-checks.sh`; the lint script. (refactor(standards): keep the lane check and delegate the rest)

**git-no-cloud-key-pattern.** Nothing shaped like a cloud key (`AKIA` and sixteen capitals, even
Amazon's documented example) goes into a commit; a test that needs one writes it in two halves
joined with `+`. *Why:* a key in history is a key leaked. *Source:* the git worker's rules.
*Checked by:* the server.

**git-license-and-conduct-files.** Every repo has `LICENSE` and `CODE_OF_CONDUCT.md` at its root on `main`,
copied from the setup repo before the first push. *Why:* the license is the org's one license (`decided-one-license`). *Source:* the git worker's rules.
*Checked by:* `reuse` for the licence and `setup` for the conduct file; each repo's `.githooks/commit-msg`, through the setup repo's tested `githooks/staged-checks.sh`. (refactor(standards): keep the lane check and delegate the rest)

**git-protected-branches.** The server protects `main` and `release`: no force push, no delete. *Why:* history
that can be rewritten is not a record. *Source:* the git worker's rules. *Checked by:* the server.

**git-file-size-limit.** No single file over 5 MB. *Why:* a repo is for source; large things go to a
store. *Source:* the git worker's rules. *Checked by:* the server.

**git-commit-author-name.** Commits carry an author name. On the owner's desk the author is the
owner's git identity; in a cloud session the author is the session's own name. Signing is on when
the environment has the key.
*Why:* a commit says who made it. *Source:* the owner, Nov 8.
*Checked by:* git refuses a commit without an author.

**git-credential-helper.** The org's installer points git's global config at `org-credential` for
the worker's host, so every clone of a worker repo uses it, whatever command made the clone.
Every repo's lint script checks it first, as the cheapest check: git asks `org-credential` for
the worker, or lint fails saying the installer has not run. A session that meets "authentication
required" runs the installer's check and then the installer; it never asks the owner for
credentials and never lets git ask. *Why:* three clones made with plain git fell back to the
Windows prompt. *Source:* the owner, Nov 4 ("set up scripts just check the globals from the
beginning"). *Checked by:* the installer's own `--check`, and each repo's lint script (Hennri's
`org-check.sh`), kept honest by its lint test.

**git-push-only-own-branch.** A session pushes only the branch its lane names. On a desk, a push needs the owner's
key and a touch: the session runs the push and asks for the touch as one broad action; when the
key does not answer, the worker issues an approval code, which the session relays word for word
and nothing else. A cloud session pushes its branch before it ends, because the container goes
away with the session; it pushes to `main` only when the owner has said to merge. *Why:*
unpushed cloud work disappears with the container; a desk push is the owner's key. *Source:* the
owner, Oct 30 (merging waits for the OK), Nov 8 ("At the end of every session, otherwise it's
gone"). *Checked by:* the server's protection of `main`; review. *Not yet checked.* Open: a way
to push from the desk that needs only the touch when the key does not answer (`accessibility-no-commands-or-files-for-owner`).

**git-encrypted-remote-force-push.** An encrypted remote (git-remote-gcrypt) has no server side, so every
push is in effect forced. A pre-push hook fetches each branch first and refuses a push that
does not contain the remote's tip; any project with such a remote takes it. *Why:* a forced
push without the check loses someone's work. *Source:* Hennri, `.githooks/pre-push`. *Checked
by:* the hook.

**git-install-from-build-artifact.** A build machine builds a release and the install copies it to the device; an
install is never a checkout. Built output in git is a departure, written in that repo's design doc.
*Why:* a device that cannot build should not hold a checkout. *Source:* the owner, Nov 4 ("we
build on a build machine; the Pi can't build it itself; then copy the release"), a reading the
owner has not yet confirmed. *Checked by:* review of each repo's install script. *Not yet
checked.*

**git-lock-file-committed.** Every repo with third-party dependencies commits its lock file, and the build
installs from it and from nothing else. *Why:* without a lock file two builds of one commit
differ, and a dependency can change under the org. *Source:* SLSA, "dependencies complete"; the
Twelve-Factor App, II; the owner, Nov 19 and Nov 21. *Checked by:* the build tool, which refuses a lockless install; the staged-checks hook refuses
a manifest change with no lock-file change beside it. *Not yet checked.*

**git-code-signed-release.** A build machine signs each release it builds, and the install refuses a build
whose signature does not match (`git-install-from-build-artifact`). *Why:* what is in the binary is a privacy
claim, and a signature says which machine made it. *Source:* Sigstore; SLSA, build level 2; the
owner, Nov 19 and Nov 21. *Checked by:* the install script, and a release test that tries an
unsigned build and expects a refusal. *Not yet checked.*

**git-sbom.** A build writes the list of what it contains, every dependency with its version and
license, in the SPDX or CycloneDX form, beside the release. *Why:* `decided-one-license` and `decided-dependency-list-row`
both need to say what is in a build, and a list a tool writes is the only one that stays true.
*Source:* SPDX 3; CycloneDX; NIST SP 800-218; the owner, Nov 19 and Nov 21. *Checked by:* the
release test reads the list and fails a dependency in the lock file that is not in it. *Not yet
checked.*

**git-security-policy-file.** Every repo that ships a program has a `SECURITY.md` at its root. It says how
someone reports a hole and the time within which the org answers, and it holds no personal name
(`account-no-personal-names`). *Why:* a program that promises privacy needs a way for a stranger to say
it is broken. *Source:* the OpenSSF best practices badge, "vulnerability report process"; the
owner, Nov 21. *Checked by:* the template, and the owner's review; the staged-checks hook, beside `git-license-and-conduct-files`. *Not yet checked.*

## 8. Things that bite on these machines

What a session needs to know about the machines, not rules: [docs/08](docs/08-things-that-bite.md),
a how-to guide kept current by whoever hits the next problem. A rule file holds rules only
(README.md, "How a repo follows the spec").

## 9. Actions with an account

For every session in the org, before each action that touches an account: a click, a typed word
or a page opened in a browser; a cloud vendor's tools and command lines (`wrangler`, `gh`,
`aws`, `cloudflared`); `git push`; `npm publish`, `npm login`; a `curl` that writes. The owner,
Nov 7: "I need a set of rules to be checked every single time any action is taken that has to
deal with accounts." On a desk, the setup repo's hook `hooks/account_rules.py` puts the ids
below in front of the session before each such action; in the cloud the same hook runs from
the session's settings. A rule goes in or changes only at the owner's word. Where the session
cannot keep one, it stops and says which.

**account-no-secret-in-output.** No token, key, password, or one-time code goes into the chat, a file, a
log, or a commit. A secret never passes through a session: a bucket's access key, a device's
token, a tunnel's token. The worker's approval code is not a secret, and the session relays it word
for word (`git-push-only-own-branch`). *Why:* what a session shows stays somewhere. *Source:* the owner, Nov 7;
PROTOCOLS.md, section 6. *Checked by:* the server's refusal of key shapes (`git-no-cloud-key-pattern`);
review. *Not yet checked* for the rest.

**account-change-verified-applied.** After a change, the session looks as a person would (opens the page) and
says what it saw; if the change did not take, it says so. *Why:* a tool's success message is not
the page. *Source:* the owner, Nov 7. *Checked by:* review. *Not yet checked.*

**account-change-recorded-in-doc.** Every account change goes into the repo's dated doc: the day, the owner's
words, what was there before and what is there now. *Why:* an account has no history of its
own. *Source:* the owner, Nov 7. *Checked by:* review of the docs. *Not yet checked.*

**account-no-personal-names.** Nothing entered into an online account or sent to the web carries anybody's
personal name: not a policy, a key, a page, a file, a list, a form, a message, nor a comment inside
a page. Name a thing by what it does. *Why:* a personal name online ties a real person to an
account where anyone can find it; a role or a generic name serves the same purpose. *Source:* the
owner, Nov 7 ("you do not use personal names on accounts that are online, period"). *Checked by:*
review; for a push to the public GitHub org, the spec's `tools/sanitize.py`, which a repo's
pre-push hook runs through the spec's `tools/sanitize-push.sh`, looks in the tree and in every
commit for each name in the clone's git identities and in a local list of terms; an identity at
an address that the spec's `tools/sanitize-identities` lists as a program, with its reason, gives
no name. *Not yet checked* for what is entered into an account.

