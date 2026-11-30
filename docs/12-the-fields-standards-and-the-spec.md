# Proposal, Nov 19, 2026: what the field's standards add to the spec

**Status.** Answered on Nov 21, 2026. The owner kept fifteen of the nineteen rules and struck
four. The answers are in the last section. The kept rules are in the spec's rule files, and those
files are current over this doc. Written from greenthread's study of the field's standards
(`greenthread/docs/28-standards-compared.md`, Nov 19), after the owner said the same day that what
the study found should reach the org, not stay in one repo.

**Reader.** The owner, deciding which of these become rules of the spec. After that, a session
that writes the kept ones into the rule files, each with its why, source and check, and a new
version in `CHANGES.md`. After reading, they know which standards the spec already follows under
its own ids, which rules the study proposes for every repo, and what the study found the org
does better than the field.

## What the owner asked

On Nov 19 the owner asked for a list of the field's design and architecture standards, from the
screen a person looks at down to systems engineering, compared with the spec and greenthread's
design. The study answered in fourteen bands. On the same day the owner took four of its
findings into greenthread's design doc (a threat model, checkable quality goals, supply-chain
rules proposed to the spec, the smaller fits) and asked that the study reach the org.

## Where the spec already stands

The spec covers most of the field under its own ids and names its sources: the patterns
catalogue, WCAG 2.2 and the platform guidelines with check dates, Google's style guides, RFC
9110 and 9111, arc42 and W3C explainers, Conventional Commits, SPDX, mutation testing, Kanban
in `LANES.md`, and the field's measured findings on AI-assisted work (docs/07). Four bands have
little or nothing: threat modelling (only `W-limits`), the supply chain of a build, operations
of a running program, and systems engineering's lifecycle, hazard analysis and traceability.

The study found five things the org does that the field has no standard for yet: the rules on
what reaches the owner (`O-`), the voice-first interface rules (`I-`), the measured stance on
AI-assisted work (docs/07 and the rules from it), the pattern "doc checked by a test", and
read-only tests with a mutation score. These stay as they are.

## The proposed rules

Each in the spec's shape: id, rule, why, source, check. The family is the one the rule would
join. A rule marked *greenthread first* was taken into greenthread's design on Nov 19 and is
proposed here for every repo.

### Security

**D-threat-model** (*proposal*, greenthread first). A project that makes a security or privacy
claim keeps a threat model in its `DESIGN.md`: the attackers, by name and by what each can do;
each part and port with the threats against it, by STRIDE's six kinds (spoofing, tampering,
repudiation, information disclosure, denial of service, elevation of privilege); and for each
threat what stops it, or that nothing does yet. A test walks the model and the parts table and
fails a part with no row. *Why:* `W-limits` asks a security claim to name its attacker, and no
repo has done so; a claim with no attacker named cannot be checked. *Source:* Shostack, *Threat
Modeling: Designing for Security* (2014); STRIDE (Kohnfelder and Garg, Microsoft, 1999); the
spec's pattern "doc checked by a test". *Check:* the project's standards test, over the model
and the parts table.

**W-content-is-data** (*proposal*). A design doc for a program that gives text to an AI says what
the program treats as instructions and what as data: everything read from outside the program's
own person (a message, a file, a page, another party's rules) is data, and the doc says how the
program marks it so and what no action may take from it. *Why:* injection through content a model
reads is the first item in the field's list of faults for programs built on language models,
and the owner holds it as obvious for greenthread; a rule makes it checkable in every repo.
*Source:* OWASP Top 10 for LLM Applications (LLM01); Greshake and others, "Not what you've signed
up for" (2023); the owner, Nov 19 ("no of course not"). *Check:* a test that feeds a fake
provider content asking for a forbidden action and expects the program to stop it.

**G-disclosure** (*proposal*). Every repo that ships a program has a `SECURITY.md` at its root
saying how someone reports a hole, with no personal name in it (`A-no-personal-names`) and the
time within which the org answers. *Why:* a program that promises privacy needs a way for a
stranger to say it is broken. *Source:* the OpenSSF best practices badge, "vulnerability report
process". *Check:* the staged-checks hook, beside `G-license-files`.

### The supply chain

**G-lock-file** (*proposal*, the owner's yes on Nov 19). Every repo with third-party dependencies
commits its lock file, and the build installs from it and from nothing else. *Why:* without it
two builds of one commit differ, and a dependency can change under the org. *Source:* SLSA,
"dependencies complete"; the Twelve-Factor App, II. *Check:* the hook refuses a manifest change
with no lock-file change beside it.

**G-signed-build** (*proposal*, the owner's yes on Nov 19). A build machine signs each release it
builds, and the install refuses a build whose signature does not match (`G-release-built`).
*Why:* what is in the binary is a privacy claim; a signature says which machine made it.
*Source:* Sigstore; SLSA build level 2. *Check:* the install script, and a release test that
tries an unsigned build and expects a refusal.

**G-sbom** (*proposal*, the owner's yes on Nov 19). A build writes the list of what it contains,
every dependency with its version and license, in the SPDX or CycloneDX form, beside the
release. *Why:* `K-license` and `C-transparent` in greenthread both need to say what is in a
build; a list a tool writes is the only one that stays true. *Source:* SPDX 3; CycloneDX; NIST
SP 800-218. *Check:* the release test reads the list and fails a dependency in the lock file
that is not in it.

### Quality and verification

**D-quality-checkable** (*proposal*, greenthread first). Every quality goal in a project's
`DESIGN.md` (arc42 section 10) names its characteristic in ISO/IEC 25010 and the check that
shows it holds; a check that needs the real device carries the release-test mark. *Why:* a
quality goal with no check is scaffold (`M-scaffold`), and the standard's names let two repos
mean the same thing by "reliable". *Source:* ISO/IEC 25010:2023; arc42, section 10; the owner,
Nov 19 (greenthread's section 10). *Check:* the project's standards test fails a row with an
empty check column.

**D-trace** (*proposal*). Every constraint with an id in a project's `DESIGN.md` names the test
that verifies it, or says *not yet checked*; a test may name the constraints it verifies in its
docstring, and a tool writes the table from both. *Why:* the org keeps requirements with stable
ids and tests with one claim each, and nothing joins them. *Source:* ISO/IEC/IEEE 29148, 6.5
(traceability); the V-model. *Check:* the tool, run in `check.sh`.

**T-property** (*proposal*). A protocol boundary with stated sizes (`P-bounded`) and a signed
or hashed record get a property-based test or a fuzzer: random inputs against the stated
properties, kept short at merge and long at release. *Why:* an example test cannot reach the
inputs an attacker sends. *Source:* Claessen and Hughes, QuickCheck (2000); Hypothesis;
proptest; OSS-Fuzz. *Check:* the standards test fails a boundary type with no property test.

**K-risk-register** (*proposal*). A project's `DESIGN.md` section 11 (risks) gives each risk its
likelihood (low, medium, high), its harm, and what is done about it or that nothing is yet.
*Why:* a list of risks with no weight cannot be ordered, and the owner has not ranked
greenthread's. *Source:* ISO 31000; arc42, section 11. *Check:* the standards test, over the
section's table.

### Types, data and protocols

**K-time-text** (*proposal*). A time written as text is RFC 3339 in UTC with a `Z`, to the
second unless the design doc says finer. *Why:* `K-types` fixes the type and not the text, and
two spellings of one instant compare unequal. *Source:* RFC 3339. *Check:* a linter rule over
string literals and formats.

**K-normalise-before-sign** (*proposal*). Text that is signed, hashed or compared as an identity
is normalised first (Unicode NFC) and its size stated in bytes. *Why:* two spellings of one name
sign differently; a signed log depends on it. *Source:* Unicode Standard Annex 15; RFC 8264
(PRECIS). *Check:* a contract test over every signing port.

**H-problem-details** (*proposal*). The spec writes its departure from RFC 9457 beside
`H-one-shape`: the org's one error shape is `{"error": "..."}` and not the RFC's problem details,
because every client in the org is the org's own and reads one field. *Why:* a reviewer who knows
the RFC asks; the written reason answers. *Source:* RFC 9457. *Check:* none; prose.

### Patterns

**D-stability-patterns** (*proposal*). The patterns catalogue (DESIGN.md, section 3) gains
Circuit Breaker and Timeout (Nygard, *Release It!*) for every call over a network from a device
that may be on a weak link, and Idempotency Key (Stripe's API design; Brandur Leach, 2017) for
every action that must not happen twice after a lost reply. *Why:* the catalogue has backoff and
one-in-flight and not the three the field reaches for first on a phone. *Source:* Nygard (2018);
Leach, "Implementing Stripe-like Idempotency Keys" (2017). *Check:* the catalogue's table.

### Documents and screens

**W-heuristics** (*proposal*). A review of anything a person uses checks it against Nielsen's
ten heuristics and the catalogue of deceptive design (Brignull; Mathur and others, 2019) as
lists, beside the `U-` and `V-` rules. *Why:* the `U-` and `V-` rules are the owner's for the
owner; a list the field keeps catches what they do not name (recognition over recall; help).
*Source:* Nielsen (1994); Brignull, deceptive.design; Mathur and others, "Dark Patterns at
Scale" (2019). *Check:* the review, by hand; INTERFACE.md section 7's list gains the two.

**W-product-rules** (*proposal*). A rule a program enforces on a person's behalf (a mandate, a
group's rule, a definition's rule) is written in one of EARS's five shapes (ubiquitous,
event-driven, state-driven, unwanted behaviour, optional), so a person and a test read the
same sentence. `W-direct` stays the shape for the spec's rules to sessions. *Why:* the spec's
one shape fits rules to a session and not rules with a trigger and a state. *Source:* Mavin
and others, EARS (2009). *Check:* a Vale rule over the project's specifications.

**W-scenarios** (*proposal*). The made-up situations a program is tested against (an allowed
action, one to ask about, one never allowed, someone talking the program round) are written
as scenarios in Gherkin's shape (given, when, then), once, read by people and run by the
tests. *Why:* one text for the person and the test; today a situation is prose in a design doc
and code in a test. *Source:* Gherkin; North, "Introducing BDD" (2006). *Check:* the test
runner reads the scenarios.

**W-model-card** (*proposal*). A score a program keeps for an AI model has a model card's
sections: intended use, out-of-scope use, the measures and their numbers with dates, caveats.
*Why:* a person switching models reads a shape they can compare. *Source:* Mitchell and others,
"Model Cards for Model Reporting" (2019). *Check:* the standards test, over the record's shape.

**D-structured-log** (*proposal*). A program that keeps nothing about other people
(`U-nothing-kept`, no telemetry) still keeps a log for its own person on the device, one line
per event in one documented shape (a time, a kind, the part, the entry it rested on), so the
person and anyone who looks under the hood can read what the program did. *Why:* the field's
observability sends logs away; the org's programs may not, and have no shape for a log that
stays. *Source:* OpenTelemetry's log data model, for the shape only; the Twelve-Factor App, XI.
*Check:* a test reads the log and fails a line not in the shape.

### Methods, named and not now

**STPA** (System-Theoretic Process Analysis; Leveson, 2011; Leveson and Thomas, *STPA Handbook*,
2018) is a hazard analysis for systems where software and people control a process together:
a controller, a controlled process, control actions and feedback; the unsafe control actions in
four kinds; a constraint for each. The owner, Nov 19: it is valuable to the design process as a
whole, in greenthread and so in the org's design loop, and possibly as a part of what a
greenthread undertaking does for itself. greenthread drafted one pass with it (its docs/29) and
the owner parked it with all design work the same day. Proposed as the method the org's design
loop names for hazard analysis (WORKING.md, section 4), to be written when the owner takes design
up again; no rule now.

## Smaller fits not proposed as rules

Named in the study and left to each repo's bookkeeping: the REUSE checker (`reuse lint`) as the
check for `G-spdx` over every file kind; a C4 context picture at the top of a `DESIGN.md`; a
map of a project's accessibility goal onto EN 301 549 when it reaches past WCAG; Material
Design and TalkBack in INTERFACE.md section 5 when a project runs on Android; RFC 2119's three
levels where a specification needs them.

## Checked against the spec

- `D-threat-model` extends `W-limits` from a doc to the design doc, and uses the pattern the spec
  already lists. No conflict.
- `G-lock-file`, `G-signed-build` and `G-sbom` sit beside `G-release-built` and `K-dependency`.
  `K-dependency` wants few dependencies; a lock file and a list make the few visible. No conflict.
- `D-quality-checkable` and `D-trace` overlap: the first is for arc42 section 10, the second for
  every id. If both are kept, the second's tool writes the first's column.
- `W-product-rules` departs from `W-direct` on purpose, for a different reader; the rule says so.
- `D-structured-log` must not break `U-nothing-kept`: the log holds the program's own events,
  never another person's identifier; the rule's check should fail a line with one.
- `H-problem-details` changes no behaviour; it writes down a choice already made.
- Nothing here changes an `O-`, `A-` or `I-` rule.

## Questions for the owner

1. **Security** (`D-threat-model`, `W-content-is-data`, `G-disclosure`). (1) All three. (2) The
   threat model only. (3) Pick. (4) None.
2. **Supply chain** (`G-lock-file`, `G-signed-build`, `G-sbom`). (1) All three. (2) The lock file
   now, the other two when a repo ships a release. (3) None.
3. **Quality and verification** (`D-quality-checkable`, `D-trace`, `T-property`,
   `K-risk-register`). (1) All four. (2) `D-quality-checkable` only. (3) Pick. (4) None.
4. **Types and protocols** (`K-time-text`, `K-normalise-before-sign`, `H-problem-details`,
   `D-stability-patterns`). (1) All four. (2) Pick. (3) None.
5. **Documents and screens** (`W-heuristics`, `W-product-rules`, `W-scenarios`, `W-model-card`,
   `D-structured-log`). (1) All five. (2) Pick. (3) None.
6. **Who writes the kept rules into the files.** (1) A session now, on the branch `standards`,
   as one version. (2) The weekly rules-check, in its next run.

## Nov 21, 2026: the owner's answers

The owner answered questions 1, 2, 3, 5 and 6 first, and later the same day kept all four rules
of question 4.

| rule | answer | where it is now |
|---|---|---|
| `D-threat-model` | kept | DESIGN.md, section 7 |
| `W-content-is-data` | struck | |
| `G-disclosure` | kept | WORKING.md, section 7 |
| `G-lock-file` | kept | WORKING.md, section 7 |
| `G-signed-build` | kept | WORKING.md, section 7 |
| `G-sbom` | kept | WORKING.md, section 7 |
| `D-quality-checkable` | kept | DESIGN.md, section 7 |
| `D-trace` | kept | DESIGN.md, section 7 |
| `T-property` | kept | WORKING.md, section 6 |
| `K-risk-register` | kept | CODE-STANDARDS.md, section 6 |
| `K-time-text` | kept, later on Nov 21 | CODE-STANDARDS.md, section 6 |
| `K-normalise-before-sign` | kept, later on Nov 21 | CODE-STANDARDS.md, section 6 |
| `H-problem-details` | kept, later on Nov 21 | PROTOCOLS.md, section 4 |
| `D-stability-patterns` | kept, later on Nov 21 | DESIGN.md, section 3 |
| `W-heuristics` | kept | WORKING.md, section 3; INTERFACE.md, section 7, question 10 |
| `W-product-rules` | struck; the owner was unsure of it | |
| `W-scenarios` | kept | WORKING.md, section 3 |
| `W-model-card` | struck | |
| `D-structured-log` | struck | |

The owner's reason for striking `W-content-is-data`: a program sometimes takes its instructions
from outside content on purpose, so the rule as written forbids what some programs are for.

Question 6: a session wrote the kept rules the same day, on `main`, as part of version
2026-11-21. Each kept rule has its why, its source and its check, and every check carries *not
yet checked*: no repo runs one of these checks yet. `G-sbom`'s why now names `K-dep-record` in
place of greenthread's `C-transparent`, which is one repo's own rule.

`H-problem-details` gained one sentence when it became a rule: an API that serves a client the
org does not write uses RFC 9457. `D-stability-patterns` is a rule beside the catalogue, and the
catalogue has the three patterns as rows.
