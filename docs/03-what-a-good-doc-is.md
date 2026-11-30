# Proposal, Nov 6, 2026: what a good doc is

**Status.** Decided by the owner, Nov 6, 2026. A decision study, kept as written; the rules now live
in WORKING.md.

**Reader.** The owner, deciding whether the spec takes these rules. After that, any session that
writes a doc in any repository, and anyone who writes a check for one.

## The owner's words

Nov 5: "I let this project get ahead of itself. We started writing doc before we defined what good
doc was." And on one doc: "To me, is not written like technical documentation ... This language
isn't technical." Nov 6: "Just do a very thorough look on what makes good technical doc. And what
doesn't."

**The spec, this organization's rule book for every repository, should take fifteen rules for
writing docs,** with a new prefix for their ids, `W-`. A good doc says who it is for. That reader
can find what they came for, understand it on the first reading, and act on it correctly. Everything
in it is also true and current.

The spec says how a doc is laid out, and it says little about whether a reader can understand one.
That gap became visible in Banty, a privacy software library in this organization. The owner kept
these rules for Banty on Nov 6, after one doc was rewritten to them. The rules themselves name no
project, and AI sessions write docs in every repository, so they belong here.

**What it costs.** Every doc gets a reader line and a status line. A doc is not finished until
someone who did not write it has restated its summary. Two lines of WORKING.md change and the README
gains a table, as listed below. Each repository then moves to the new version of the spec, and its
old docs do not have to be rewritten at once.

**The owner has two things to decide,** at the end: whether the spec takes the rules, and whether
one of the spec's rule fields is renamed.

## Words

| word | meaning here |
|---|---|
| doc | any text a person reads to understand or use a project |
| requirement | a statement that a named party must do something, which a test or a reviewer can find true or false |
| informative text | anything in a doc that is not a requirement: explanation, reasons, examples |
| standard term | a word that a working engineer in the field already knows, used in its usual sense |
| project term | a word that one project uses in a meaning of its own |
| false friend | a project term that is also an ordinary word, so that a reader does not know they need to look it up |
| cold reader | a reader who did not write the doc and has not been told what it means |

## What the research found

The full research, with its sources and what was and was not read, is in Banty's
`docs/17-what-a-good-doc-is.md`. It read RFCs, GPU extension specifications, programming-language
proposals, guides in six other languages, and studies of documentation. In short:

- **Wrong, missing and stale content hurts readers most.** Surveys of developers put content
  problems ahead of presentation problems. Clarity is the one style fault with strong support.
- **Good technical docs share five habits.** They say who they are for. They give different readers
  different kinds of document. They open with a summary that makes sense alone. They keep
  requirements apart from explanation, with stable names that programs can check. They record
  rejected options and what is not protected.
- **Readability scores and length limits missed this kind of fault.** A useful check flags bad
  sentences and leaves good ones alone. In a trial on 22 sentences, a grade limit flagged 5 of 12
  bad sentences and 8 of 10 good ones. The trial was small and its author was not blind to it.
  Published studies point the same way, and report that writing to a formula makes text worse.
- **Writers cannot see their own gaps.** One study found that writers predicted few of the problems
  that readers found. A session reading its own doc is not a test.
- **The aim is the same in every language, and the numbers are not.** Limits are counted in words or
  in characters, and each is its own convention. These rules therefore set no sentence limit. A flag
  at 25 words only warns.

## Options considered

- **Adopt an existing style guide whole, such as Google's.** Rejected. Style guides cover sentences
  and words, and say little about kinds of doc, rejected options, security limits or reader tests.
  The rules below take from them where they fit.
- **Require a readability score.** Rejected, for the reasons above.
- **Leave the rules in Banty until another repository has tried them.** This is question 1.
- **Add these fifteen rules to the spec.** Recommended.

## The rules


Each rule below follows the spec's form, with one change. The spec's field "held by" is written
here as *Checked by*, and question 2 says why. The examples are invented, so that the spec names no
project. Two are marked as quoted from Banty, as a source. Banty's doc gives real examples. No check
exists yet.

### The doc as a whole

**`W-reader`.** A doc says near its top who it is for and what they can do after reading it.
*Why:* every other choice in a doc depends on this one. *Source:* Google's technical writing course;
CUDA's and PostgreSQL's prefaces. *Bad:* "Study, Nov 5. The owner's words first, then the answer."
*Good:* "Reader. An operator restoring a backup after a disk has failed." *Checked by:* a check that
the line exists.

**`W-kind`.** A doc is one kind from the table below and has that kind's sections, in order. A
section with nothing to say says "None", with a reason where a reader would expect one. *Why:* a
fixed shape lets a reader find things, and it makes a writer face the hard sections. *Source:*
OpenGL's extension template; IETF required content; Python's PEP 12. *Bad:* a study that also holds
the only description of a part's behaviour. *Good:* a specification with Words, Requirements, What
is not protected, and Tests, in that order. *Checked by:* a check of the headings. It proves that a
section exists, and nothing about its quality.

| kind | who reads it | what they came for | model to copy |
|---|---|---|---|
| Decision study | the owner, deciding; later, someone asking why | a choice, or the reasons for one | Vulkan proposal, Rust RFC, decision record |
| Specification | someone building or testing a part | exact behaviour | RFC, OpenGL or Vulkan extension |
| Rule | a session; someone writing a check | what must be true, by its id | Vulkan's Valid Usage statements |
| Explanation | an expert or a curious visitor | how it works and why | W3C explainer |
| How-to guide | someone doing one task | that task done correctly and safely | Diátaxis how-to |
| Research record | a session checking a source | what a source said on a stated day | RFC 4949 |

**`W-status`.** Every dated doc is a record. It says at its top whether it is a proposal, decided,
or replaced, and by what. What is true now lives in one current place, and a later doc changes that
place instead of patching an earlier doc. *Why:* a reader should not have to merge a chain of
corrections. *Source:* PEP 1; SQLite's labels on obsolete documents; complaints about OpenGL
extensions; WORKING.md, section 3. *Bad:* "Read past section 4 of the design, which is struck."
*Good:* "Replaced by `docs/09-key-scheme.md`, Nov 5." *Checked by:* a check that the line exists and
that a replaced doc names a file that exists.

**`W-summary-alone`.** A doc's summary makes sense with nothing else. It says what was decided or
found, why, and what it costs. It uses standard terms. A project term appears in it only with its
meaning beside it. *Why:* many readers read only this part. *Source:* RFC 7322 on abstracts;
OpenGL's Overview. *Bad:* "We should take the second way, fresh at each drop." *Good:* "The backup
tool should keep one key per user, because with one key per file a restored backup either brings a
deleted file back or restores nothing." *Checked by:* a check that no term from the doc's Words
table appears in the summary without its meaning, and a cold read.

**`W-requirement`.** In a specification or a rule, each requirement stands alone and has a stable
id. It names who must act, under what condition, and what they must do. MUST, MUST NOT and SHOULD in
capitals appear only in requirements. Everything else is marked as informative. An id is never
reused for a changed meaning. *Why:* a tool can report a stable id, and a test can name one.
*Source:* Vulkan's style guide; RFC 2119 and RFC 8174; Mark Nottingham on reading RFCs. *Bad:* "A
key made for one job is refused." *Good:* "`keys.one-role`: The key store MUST refuse a request to
use a key for any role but the one it was made for." *Checked by:* a check that every id is unique
and appears in a test record, as Vulkan compares its spec, code and tests.

**`W-limits`.** A doc that makes a security claim names the attacker first. It then lists what is
protected and under which conditions, and what is not protected and why. *Why:* a claim with no
attacker cannot be tested. *Source:* RFC 3552, section 5; RFC 8446, Appendix E. *Bad:* "Protection
against a malicious party is narrow." *Good:* "Attacker: a storage host that keeps every byte. The
host cannot read a file without its key. A user who was once given a key keeps it, so their copy
stays readable." *Checked by:* a required heading, and a reviewer.

**`W-reasons-kept`.** A decision study lists the options considered, says why each rejected one was
rejected, and keeps numbered issues, each marked OPEN or RESOLVED. *Why:* written reasons stop
settled questions from coming back. *Source:* OpenGL's Issues section; Vulkan's proposal template;
PEP's Rejected Ideas; Nygard's decision records. *Bad:* "Decided: one key per user." *Good:* "Issue
1. One key per file, or one per user? RESOLVED: one per user, because with one per file a restored
backup brings a deleted file back." *Checked by:* a check for the section and the marks.

### Words

**`W-standard-term`.** Where the field has a standard term, a doc uses it, in its usual meaning. A
project term is allowed only for something the field has no word for, and its first use in a doc
gives the nearest standard term. *Why:* a false friend is worse than a new word, because the reader
does not know that a definition exists. *Source:* Swift's API guidelines; RFC 4949; the owner, Nov
5. *Bad:* "A claim held by word is worded as a request." (Banty.) *Good:* "A property that depends
   on the other side's client is described as a request." *Checked by:* a list of known false
   friends. Only a reader can find a new one.

**`W-defined-first`.** A doc defines each project term before it uses it, in the doc itself or by a
link at first use to a glossary entry. One term has one meaning across a project. Abbreviations are
spelled out at first use, unless the reader will know them at once. *Why:* a reader should not need
another doc to parse a sentence. *Source:* RFC 7322, section 3.6; Google's course on words. *Bad:*
"The design's words mean what they mean there." *Good:* "fake: a working stand-in at a port, which
logs what it was asked." *Checked by:* a check against a glossary file that a program can read.

**`W-literal`.** A claim is stated literally. A figure of speech may illustrate a claim that has
already been stated, and it never carries the claim. Quoting the owner's figures is fine, and a name
the owner chose stays as a name. *Why:* readers across languages and fields do not share the
picture. *Source:* WORKING.md, section 2; Google and Microsoft on idioms. *Bad:* "Their revocation
bites at the next backup." *Good:* "In their system, a revoked file stays readable until the next
backup." *Checked by:* a cold read.

### Sentences

**`W-whole-sentence`.** A claim is a whole sentence, with an actor, a verb and what is acted on.
Prefer the explicit form to the short one: keep *that*, articles, subjects and verbs. Headings and
table labels are exempt. *Why:* small words signal structure to readers and to translators.
*Source:* Google and Microsoft on writing for a global audience; the owner, Nov 5. *Bad:* "Promises
stay a hard line." (Banty.) *Good:* "The product never states a property as a guarantee unless
cryptography enforces it." *Checked by:* a flag on a sentence with no verb, which needs a
part-of-speech tagger.

**`W-name-the-thing`.** A pronoun or a label such as *it* or *the first way* refers to something
named in the same or the previous sentence. Otherwise the doc repeats the noun. *Why:* a reader who
lands in the middle of a doc has no earlier labels. *Source:* Google's course on words. *Bad:*
"Backups decide it, not speed." *Good:* "Backup behaviour decided the choice of key scheme, and
speed did not." *Checked by:* a flag on a paragraph that opens with *it* or *this*, and a cold read.

**`W-subject-near-verb`.** The subject and its verb stay close together. A clause does not sit
between them, and a sentence does not hold a clause inside a clause. *Why:* of the sentence faults
studied, this has the best evidence of harm, and it hurt experienced readers too. *Source:*
Martínez, Mollica and Gibson (2022); Gibson (1998). *Bad:* "The key, which a host that kept a copy
could replay, expires." *Good:* "The key expires. A host that kept a copy could still replay it."
*Checked by:* partly a syntax parser; untried.

**`W-lists-and-reasons`.** Parallel items go in a real list, with each item a whole sentence. A
chain of reasoning stays in sentences, with its connecting words. *Why:* lists help readers find
things, and they hide the links between ideas. *Source:* Google's short-sentences lesson; the
Columbia accident report, chapter 7. *Bad:* "It has three costs: work grows; a backup needs the
newest file; old keys fail." *Good:* a list of three whole sentences. *Checked by:* a flag on two or
more semicolons in a sentence, and on sentences over 25 words. These are flags for a person, and
never a failure.

### Testing

**`W-cold-read`.** A doc is not finished until a cold reader has restated its summary in their own
words, and the writer has fixed what they got wrong. A session cannot pass its own doc. A model can
run a first pass and find faults, but only a person can pass a doc. A doc that no person has read
says so. *Why:* writers miss most of what readers trip on, and the research found no study that
validates a model as a stand-in for a person. *Source:* de Jong and Lentz (1996); digital.gov on
paraphrase testing; the owner, Nov 5: "comprehensible to people". *Bad:* "Reviewed: the writer read
it again." *Good:* "Not verified: no person has read this doc." *Checked by:* a record in "not done
or not verified".

## What would change in the spec

- **README.md.** The new family `W-` gets a table of one-line rules, and the list of id families
  names it. The screen at the top gains one line.
- **WORKING.md, section 2.** "The owner's words over invented ones" gains a limit: the owner decides
  what things are named, and in technical text the field's standard term comes first. The rules on
  words go here.
- **WORKING.md, section 3.** "The answer first" adds that the summary stands alone. The rules on
  docs and testing go here.
- **CHANGES.md.** A line for the new version.

The spec's own test, `tests/test_spec.py`, already requires the README's one-line list to match the
rules in the files, so it will cover the new rules.

Banty keeps one more rule, on the words *cannot* and *must not*, because it is about what Banty's
cryptography guarantees. It also keeps its glossary and its own list of kinds. Until the spec takes
these rules, Banty follows rules that the spec does not have.

## What is not done or not verified

- **No person has read this doc.** On Nov 6 a model read it cold. It stated the proposal and its
  cost correctly, answered PARTLY on deciding from the summary alone, and listed places that were
  then fixed. It said the evidence is named more than shown here, which is true: the evidence is in
  Banty's doc.
- **The rules are one day old,** and they have been tried on one rewrite in one repository.
- **No check exists.** The trial used a throwaway script.
- **The sources were read mostly through a tool that summarizes pages.** Banty's doc says which.
- **The spec is unchanged.** No rule file, list or version moved.

## Questions for the owner

1. **Does the spec take these fifteen rules, as the next version?** OPEN. This doc recommends yes.
   The other choice is to leave them in Banty until another repository has tried them.
2. **Should the spec's rule field "held by" become "checked by"?** OPEN. The spec marks a rule with
   no check as "not yet held". A reader has to guess what that means, and model readers did. This
   doc recommends the change, which touches every rule in the spec's files. The other choice is to
   keep "held by" and define it.

## Built, Nov 6, 2026

The owner answered on a card: the spec takes the fifteen rules, and "held by" becomes "checked
by". The rules are in WORKING.md, sections 2 and 3, and the README's one-line list. The field is
renamed in the rule files; dated docs and `CHANGES.md` keep the old words as a record, and rule ids
do not change. No check enforces the `W-` rules yet. `tests/test_spec.py` holds the list to the
files, and its run is the check for this change.
