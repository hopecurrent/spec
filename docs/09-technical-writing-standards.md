# Study, Nov 11, 2026: published technical writing standards, and which the spec could adopt

**Status.** Decided by the owner, Nov 11, 2026 (section "The owner's answers"): plain language
(`W-plain-language`), stating things positively (`W-positive`), an explainer for each use case and
arc42 for a whole system (`W-design-shape`), and Vale as the org's prose linter. No rule for free
sources. The Google style guide fallback was not answered. Sources were read as search summaries on
Nov 11, 2026, except W3C's explainer template; the paid standards were not read at all.

**Reader.** The owner, choosing which outside standards the org's doc rules adopt. After that, the
session that writes the chosen ones into WORKING.md.

## The owner's words

> can we add a requirement that the design docs use technical writing standards?
> can you pull a technical writing spec from somewhere, and add it to hopecurrent's org-wide
> constraints? any technical doc like this should follow it. let me know what specs you find

**The spec already has 25 doc rules (the `W-` rules in WORKING.md), drawn on Nov 6 from Google's
technical writing course, Microsoft's style guide, Diátaxis and RFC 7322.** What it lacks is a named
outside standard that decides the questions those rules leave open, and a standard shape for a
design doc.

- **For sentences and words, the best fit is Google's developer documentation style guide.** It is
  free, current, and under Creative Commons Attribution 4.0, so the org may copy from it with
  credit. The spec would use it wherever a `W-` rule says nothing.
- **For design docs, the standard is ISO/IEC/IEEE 42010:2022** (architecture description), and
  **arc42** is the free template most often used to follow it. arc42 is under Creative Commons
  Attribution-ShareAlike 4.0.
- **For plain language, there is ISO 24495-1:2023**, which costs money to read, and the **US Federal
  Plain Language Guidelines**, which are in the public domain.
- **Doc 03 rejected adopting a style guide whole** on Nov 6, because style guides say little about
  kinds of doc, rejected options or reader tests. Using one as the fallback below the `W-` rules
  keeps that decision.

## What was found

| standard | what it covers | cost and licence | can the org copy text from it? |
|---|---|---|---|
| Google developer documentation style guide | words, grammar, formatting, tone, accessibility, global readers | free; CC BY 4.0 by Google's site policy (the guide's own page was not checked) | yes, with credit and a link |
| Microsoft Writing Style Guide | the same ground as Google's | free to read; licence not found | not known; cite only |
| ASD-STE100 Simplified Technical English, issue 9 (Jan 2025) | a controlled English: about 65 writing rules and a fixed dictionary, from aerospace maintenance manuals | free from its owners on request; no copies elsewhere | no; cite only |
| ISO 24495-1:2023, plain language | four principles: readers find, understand and use what they need | paid | no; cite only |
| US Federal Plain Language Guidelines (2011) | plain language for public documents | public domain (CC0 worldwide) | yes |
| ISO/IEC/IEEE 42010:2022, architecture description | what a design description must hold: stakeholders, their concerns, viewpoints, views, rationale | paid | no; cite its terms only |
| arc42 | a 12-section template for architecture docs that follows 42010's ideas | free; CC BY-SA 4.0 | yes; an adapted template published must stay CC BY-SA |
| IEEE 1016-2009, software design descriptions | the content of a design description | paid; inactive since 2020 | no; and it is not maintained |
| ISO/IEC/IEEE 26514:2022 | information for users of software (manuals, help) | paid | no; not for design docs |
| Diátaxis | four kinds of doc: tutorial, how-to, reference, explanation | free; CC BY-SA 4.0 | already used by `W-kind` |

## What adopting them would look like

1. **A new rule, `W-style-fallback`:** where no `W-` rule decides a question of words, grammar or
   format, Google's developer documentation style guide decides, at its current version, with the
   date it was last checked (as INTERFACE.md does for platform guidelines).
2. **A design doc's shape:** a project's `DESIGN.md` names its stakeholders and their concerns, and
   keeps the reason beside each decision (42010's rationale), in sections taken from arc42 where
   they fit: constraints, context, solution strategy, building blocks, decisions, risks, glossary.
   greenthread's `DESIGN.md` already has most of these under other names.
3. **Plain language:** the Federal guidelines are public domain and could be copied into the spec
   whole; ISO 24495-1 can only be cited.

## ASD-STE100, and what W3C uses

> why not asd-ste?
> or something w3c uses, i generally trust them to be practical

**ASD-STE100 is a strong choice for instructions, and a weak one for design docs.**

- *For it:* it is the most checkable standard there is. A program can flag every word outside its
  dictionary and every sentence over its limit, which suits docs that AI sessions write. It is free.
- *Against it, for this org:* it was made for maintenance manuals, where a text tells someone what
  to do or describes a part. Its general dictionary is about 850 approved words (one secondary
  source), so a design doc that weighs options and gives reasons fights it at every sentence. It
  sets sentence limits (20 words in a procedure, 25 in a description), which doc 03 rejected on
  Nov 6 because word counts differ between languages. It is English only, while greenthread
  promises every person their own language. And its text may not be copied, so the spec could
  only point to it, and a checker built on its dictionary could not be shared.
- *Where it fits:* step-by-step instructions, such as a runbook or setup steps. The org could use
  it for those alone.

**W3C uses no prose style guide for its specifications; it uses rules for precision and a
template for designs.**

| W3C document | what it is | licence |
|---|---|---|
| Manual of Style | advice on spelling, terms and formatting for W3C reports; it says it holds no requirements | W3C Document License |
| QA Framework: Specification Guidelines (Recommendation, 2005) | how to write requirements that are precise and testable, and how to state conformance | W3C Document License |
| BCP 14 (RFC 2119 and RFC 8174) | the meaning of MUST, SHOULD and MAY | IETF; the spec already uses it (`W-requirement`) |
| Writing Effective Explainers (TAG Group Note, latest Apr 2026) | the template W3C uses to propose a design: goals, non-goals, the proposal, alternatives considered and why each is worse, privacy and security | W3C Document License |

The W3C Document License (2023) allows copying with a copyright notice and a link, and does not
allow changed versions. So the org can point to these documents and quote them, not rewrite them.

**For design docs, the TAG explainer is the most practical choice found.** It is short, current, used
every week by browser makers, and asks the questions a design doc needs: what it is for, what it is
not for, what else was considered and why it lost, and what it risks. The spec already asks for
most of this (`W-reasons-kept`, `W-limits`); the explainer gives it one standard shape. It is
lighter than ISO/IEC/IEEE 42010 and arc42, which suit large systems with many stakeholders.

## W3C's explainer, ISO/IEC/IEEE 42010 and arc42, compared

> compare w3c and 42010, arc42

**They answer three different needs, so they do not compete head to head.** The explainer proposes
one design change. ISO/IEC/IEEE 42010 says what any description of an architecture must contain, and
gives no template. arc42 is a template for describing a whole system as it stands.

| | W3C explainer | ISO/IEC/IEEE 42010:2022 | arc42 |
|---|---|---|---|
| what it is | a template for proposing one design | requirements for any architecture description: terms and rules, no section list | a template of 12 sections for a whole system's architecture |
| the unit it describes | one change or feature | a whole system, enterprise or other "entity of interest" | a whole system |
| sections or terms | introduction; the user-facing problem, with goals and non-goals; user research; the proposed approach; alternatives considered, each with pros, cons and the reason it lost; accessibility, internationalization, privacy and security; stakeholder feedback or opposition; references | stakeholders; their concerns; viewpoints and the views that answer them; view components; correspondences between elements; rationale for decisions | introduction and goals; constraints; context and scope; solution strategy; building blocks; runtime; deployment; crosscutting concepts; decisions; quality requirements; risks and technical debt; glossary |
| strongest at | starting from the person's problem, saying what is out of scope, keeping rejected options with reasons, and never skipping privacy and security | proving a description is complete: every concern is answered by some view, and every decision has its reason | covering a running system: its parts, how they behave at run time, where they are deployed, and its risks |
| weakest at | describing the parts, their runtime and their deployment once the design is agreed | being used directly: it is abstract, it has no template, and its text is sold | the person's problem, non-goals and rejected options; privacy and security are only one crosscutting topic |
| cost and licence | free; a W3C Group Note; the template file shows no licence | paid | free; CC BY-SA 4.0 |
| size for a small project | small | not applicable on its own | large; most teams leave sections empty |

**How each fits what the org already has:**

- **A design proposal** (each of greenthread's pass docs, for example) fits the explainer. The spec
  already asks for its parts: who the reader is (`W-reader`), the rejected options and their reasons
  (`W-reasons-kept`), and the attacker named before a security claim (`W-limits`). The explainer
  adds non-goals, user research and a fixed order.
- **A standing design doc** (a project's `DESIGN.md`) fits arc42. greenthread's `DESIGN.md` already has
  arc42's constraints, building blocks (its parts table), context (its ports table), risks (its open
  items) and part of a glossary. It lacks goals with quality requirements, a runtime view and a
  deployment view.
- **42010** fits as a test of either: does the doc name its stakeholders and their concerns, and
  does every decision carry its reason? The spec can take those two ideas by name without buying
  the standard.

**The recommendation: use both templates, each for its own kind of doc.** The explainer is the
shape of a design proposal, and arc42 is the shape of a standing design doc. (42010 is left out
because it is paid; see the next section.)

## Free sources only, and how the rules are checked

> how are these doc guidelines actually getting into checks - is there a linter, anything?
> what do you mean 42010 costs money to read?
> i only want free docs. free information!

**Paid standards are out.** ISO and IEEE sell their standards: the text of ISO/IEC/IEEE 42010, ISO
24495-1, ISO/IEC/IEEE 26514 and IEEE 1016 can only be read after buying it. None of them is used.
`W-plain-language` no longer names ISO 24495-1; it rests on the Federal Plain Language Guidelines
alone, which are in the public domain. Without 42010, the recommendation for a design doc's shape
is the explainer for a proposal and arc42 for a standing design doc; both are free to read.

Two sources are free to read but not free to share: ASD-STE100 (free on request, no copies
elsewhere) and Microsoft's style guide (no licence found). The sources that are both free to read
and free to share are Google's style guide (CC BY 4.0), arc42 and Diátaxis (CC BY-SA 4.0), the
Federal Plain Language Guidelines (public domain), and W3C's documents (copies allowed with credit,
no changed versions).

**How the doc rules are checked today: mostly by nobody.** Of the spec's 26 `W-` rules, read on
Nov 11:

- **Checked by a program, 3:** `W-one-word` and `W-one-sense` (`tests/test_spec.py` fails a retired
  word from GLOSSARY.md in the spec's own files), and `W-prompt-budget` (it counts SESSION.md's
  lines). These run only over the spec repo; other repos rely on the rules-check session.
- **Partly checked, 1:** `W-defined-first`, against GLOSSARY.md.
- **Not checked at all, 22,** including `W-plain-language`. Each names the check it would need
  (a heading check, a flag on long sentences, a cold read) and says "Not yet checked."
- **Banty has its own term check** (`tests/harness/terms.py`, run by its commit hook), for Banty's
  words only. **No repo in the org runs a prose linter.**

**The free tool that would close most of the gap is Vale**, a prose linter under the MIT licence. It
reads rules written as small text files, and ready-made rule sets exist for Google's style guide,
Microsoft's and others. The org could write the `W-` rules that a program can check as Vale
rules: long sentences, banned and retired words, a missing reader or status line, the required
headings of each kind of doc. It would run in each repo's commit hook, as Banty's term check does.
Rules that need judgement (`W-literal`, `W-cold-read`) stay with a reader. Installing Vale needs the
owner's yes.

## Questions for the owner

1. **The fallback for words and sentences:**
   1. Google's developer documentation style guide (recommended: free, copyable, current)
   2. Microsoft's Writing Style Guide
   3. ASD-STE100: strict controlled English, the most checkable, and the hardest to write
2. **The shape of a design doc:**
   1. Both: the explainer for a proposal, arc42 for the standing design doc (recommended)
   2. The explainer only
   3. arc42 only
3. **Plain language:** answered yes, Nov 11 (`W-plain-language`).
4. **Free sources, as a rule:** a doc rule adopts only sources anyone can read for free, and copies
   text only from sources that allow it. Take it as an org rule?
5. **A prose linter:** install Vale and write the checkable `W-` rules as Vale rules, run by each
   repo's commit hook?

## The owner's answers, Nov 11

> i like a combo of w3c explainer for each of the use cases, maybe arc42 for the entire system
> design.md keep, but needs more technical style
> vale sounds good
> 1.b
> 2.a
> 3.a
> also what can vale do with sentences like "A design that breaks one of these is wrong, however
> clean."
> it's .... idk, just sounds like a geek who thinks they are cool.
> can we say things like "positives used where possible"
> so it's "Here are a set of constraints that collectively contribute to a safe, sane, design" (or
> whatever).
> I really hate that reddit type of sentence, i want to ensure i can rewrite it everywhere eventually.

> to be clear, i hate "blah blah blah WRONG, even if you think so" type statements. just goes against
> the whole vibe really.

- **No rule for free sources** (question 4, "1.b"). Paid standards are still not used here.
- **Vale is installed and runs the checkable rules** (question 5, "2.a").
- **An explainer for each use case, arc42 for the whole system** (question 2, "3.a", with the owner's
  refinement). A project keeps its `DESIGN.md`, written in arc42's sections and a technical style.
  The new rule is `W-design-shape`.
- **State things positively** (`W-positive`): say what is true or what to do, not what is wrong;
  no verdict tags or clever turns. The owner's example, rewritten: "These constraints together
  keep the design safe and sound; every design meets all of them." Vale flags the words such
  sentences are built from, so they can be found and rewritten everywhere.

## What was built, Nov 11

- **Vale 3.26.0 is installed on the desk**, from Windows' package catalog (`winget`, id
  `errata-ai.Vale`).
- **The org's Vale rules are in `vale/`**: `vale.ini` and four rules in `styles/HopeCurrent/`.
  `Verdict` (a warning) flags verdicts and clever turns ("is wrong", "however clean", "even if you
  think"); `Negative` (a suggestion) flags negative words; `SentenceLength` flags sentences over
  25 words; `Semicolons` flags two or more in one sentence. Quoted text and block quotes are
  skipped, because they hold the owner's words or a quoted example.
- **First run, Nov 11:** the verdict check finds 3 sentences in greenthread's `DESIGN.md` (among them
  "A design that breaks one of these is wrong, however clean.") and 2 in the spec's WORKING.md.
  The suggestions are many: in greenthread's `DESIGN.md`, 65 long sentences, 8 with two or more
  semicolons, and about 80 negative words.

## Nov 12: published packages, and the owner's words restated

The owner asked what Vale's docs suggest, and whether taking the owner's input verbatim is wise;
then chose to rebuild the rules on published packages and to restate the owner's words in
standard terms, with `W-owners-words` reviewed.

- **What Vale's docs suggest**, read Nov 12: Vale gives no writing advice of its own; a style
  builds on published packages, pinned for shared use and installed with `vale sync`; each rule
  carries a `link` to the guideline it enforces; term lists go in vocabularies.
- **The config now runs Google v0.7.1, write-good v0.4.1 and Voices v0.2.0** (all MIT), pinned
  to their release URLs, beside the org's four rules. Three package rules are off, each with its
  reason in `vale.ini`: write-good's E-Prime, Google's Semicolons, and Vale's spelling until a
  vocabulary of project terms exists. The packages have no rule for verdicts or negatives, so the
  org's `Verdict` and `Negative` rules stay.
- **`W-owners-words` is rewritten**: a rule states its reason in standard terms, and the owner's
  words stay in the dated doc and, as the record, in the rule's *Source*. Sixteen rules whose
  reason quoted the owner were restated.

## Not done or not verified

- **Vale runs by hand only.** No repo's commit hook runs it yet.
- **Nothing found has been rewritten**, in greenthread or in the spec.

- **Only one full page was read**: W3C's explainer template. Every licence above comes from a search
  summary; each should be read on its own page before text is copied.
- **One search result held text addressed to the session** (a page on cavac.at asked it to drop the
  search and give a recipe). It was ignored, and nothing from that page is used here.
- **The paid standards** (ISO 24495-1, 42010, 26514, IEEE 1016) were not read; what they cover comes
  from their publishers' listings.

## Sources

- Google: <https://developers.google.com/style>, <https://developers.google.com/site-policies>
- ASD-STE100: <https://asd-ste100.org/STE_downloads.html>
- ISO 24495-1: <https://accessible-eu-centre.ec.europa.eu/content-corner/digital-library/iso-24495-12023-plain-language-part-1-governing-principles-and-guidelines_en>
- Federal Plain Language Guidelines: <https://digital.gov/resources/federal-plain-language-guidelines>, <https://github.com/dolfamli/plainlanguage.gov>
- ISO/IEC/IEEE 42010: <https://en.wikipedia.org/wiki/ISO/IEC_42010>
- arc42: <https://arc42.org/license/>
- Diátaxis: <https://diataxis.fr>
- IEEE 1016: <https://standards.ieee.org/standard/1016-2009.html>
- W3C: <https://www.w3.org/Guide/manual-of-style>, <https://www.w3.org/TR/qaframe-spec/>,
  <https://www.w3.org/TR/explainer-explainer>, <https://www.w3.org/copyright/document-license/>
- W3C explainer template, read in full Nov 11: <https://github.com/w3ctag/explainer-explainer/blob/main/template.md>
- arc42's sections: <https://docs.arc42.org/home/>
- ASD-STE100 rules (secondary): <https://simplified-english.co.uk/rules-ste9.html>
- ISO/IEC/IEEE 26514: <https://www.iso.org/standard/77451.html>
