# Lanes

The work in this repo, a row for each lane (the spec, WORKING.md, section 4,
`work-item-file-in-repo`). A commit that changes a lane's row opens, starts, or closes the lane.

First written 2026-11-06 from this repo's branches: each branch that is not merged into
`main` is a lane in progress, described by its last change. A session that knows the work
corrects its row, and adds the lanes that have no branch yet.

| id | what it is | whose | state | waits on | branch | doc |
|---|---|---|---|---|---|---|
| `reports` | What reaches the owner, the `O-` rules | session | done | | | docs/01-how-a-session-reports.md |
| `lanes` | The work in progress, kept in the source, with the `L-` rules and every repo's file | session | in progress | | `main` | docs/02-lanes-in-the-source.md |
| `doc-standard` | What a good doc is, in fifteen `W-` rules the owner kept | session | done | | | docs/03-what-a-good-doc-is.md |
| `no-cards` | Questions go in the report's text with numbered choices; no session uses a question card | session | done | | `main` | WORKING.md |
| `rules-decide` | What slows the work across the org, whether the rules, the owner's decisions and the prompts agree, what the field adds, and a recurring session that keeps checking: toward standing-decision rules and the always-ask and never-ask lists | session | done | | | docs/04-what-slows-the-work.md |
| `one-home` | One home per rule, with every org-wide rule in the spec with an id, every other file a pointer, one generated SESSION.md, one glossary, checks that match the rules (docs/04, proposal 1) | session | done | | | docs/04-what-slows-the-work.md |
| `go-on` | A session goes on inside approved work without asking (`owner-not-asked-inside-approved-task`), and the yes is always in the small box (`owner-answers-by-number-or-button`) | session | done | | `main` | WORKING.md |
| `app-card` | A session may use the program's own question card again, not one it draws itself (`owner-answers-by-number-or-button`) | session | done | | `main` | WORKING.md |
| `long-runs` | A lane a repo marks as a long run goes on past each commit and queues its large questions until the goal holds or every step left waits on the owner (`owner-long-run-queues-questions`); the owner's word, Nov 23 | session | done | | `main` | WORKING.md |
| `reading-order` | What a new session reads first, and its record in its lane's doc, not a shared log (`M-pick-up`, SESSION.md); the owner's word, Nov 11 | session | done | | `main` | CHANGES.md |
| `writing-standards` | Published writing standards for the org's docs: plain language, positive statements, an explainer per use case and arc42 per system, and Vale's first rules in `vale/` | session | in progress | | `main` | docs/09-technical-writing-standards.md |
| `active-voice` | Every top-level doc in active voice, with no Vale warning or error left apart from the listed ones | session | done | | `main` | docs/10-prose-checks-in-the-hook.md |
| `owners-meaning` | A doc states what the owner decided in standard terms, restated from the owner's words, and quotes them only where the exact wording is the decision (`doc-restates-owner-in-standard-terms`, `doc-dated-record-per-study`, `decided-standard-term-names`); the owner's word, Nov 12 | session | done | | `main` | CHANGES.md |
| `size-one-purpose` | A change over 300 lines of code goes on in one piece when it has one purpose and its checks pass (`K-size`); the owner's word, Nov 13 | session | done | | `main` | CHANGES.md |
| `glue` | Common things come from a library and the project's code is the glue (`decided-compose-existing-technology`); no answer-first or summary rule; `doc-states-audience`; the owner's word, Nov 14 | session | done | | `main` | CHANGES.md |
| `no-change-cap` | `K-size` deleted and installing struck from `O-always-ask` and `owner-no-regression`; the owner's word, Nov 21 | session | done | | `main` | CHANGES.md |
| `specifications` | A specification says what one thing is and does, in a repo's `specs/`; its reasons, status and questions go in a dated doc (`doc-specification-holds-only-behaviour`); the owner's word, Nov 14 | session | done | | | docs/11-specifications-and-dated-docs.md |
| `wrangler-sign-in` | Every session leaves `wrangler` signed in after its task; every other tool's sign-in still lasts only as long as the task (`A-sign-in-lasts-task`); the owner's word, Nov 18 | session | done | | | CHANGES.md |
| `dependency-procedure` | The procedure that carries out `decided-compose-existing-technology`: when a session looks, where, what a library must pass, and how the design doc records it; four rules, kept by the owner Nov 20 (the owner, Nov 19); merged into `main` at the owner's word, Nov 20 | session | done | | `main` | CODE-STANDARDS.md |
| `session-names-rules` | The session file names every rule in the spec at the moment it applies, and sends a session to the spec's file for its topic; a new rule, `doc-arc42-questions-before-design-change`, has a design change answer arc42's questions; the owner's word, Nov 21 | session | done | | `main` | CHANGES.md |
| `blockers-optional` | A report leaves out the `Blockers` line when nothing stops the work, as it already does large questions and details (`O-report`, `O-three-kinds`); the owner's word, Nov 21 | session | done | | `main` | CHANGES.md |
| `standards` | What the field's standards add to the spec: nineteen rules proposed from greenthread's study of Nov 19; the owner kept fifteen and struck four on Nov 21, and the kept ones are in the rule files | session | done | | `main` | docs/12-the-fields-standards-and-the-spec.md |
| `enforce` | One check in the spec for the rules a program can check in any repo, `tools/standards.py`, with a bad example for each rule; what it finds in each repo on Nov 21; each repo's check still has to run it; the owner's word, Nov 21 | session | done | | `main` | docs/13-what-the-standards-check-finds.md |
| `no-process-principle` | The spec no longer has a second principle. A part is a process only where a boundary needs one, and the fault rule already lives in principle 4 and the Supervisor pattern. The list skips 2, at the owner's word, Nov 23 | session | done | | `main` | CHANGES.md |
| `security-policy` | The reporting policy the `git-security-policy-file` rule asks for | session | done | | | `SECURITY.md` |
| `agent-rules-file` | The rules a coding agent follows for slow commands, kept here so that a run on any machine can read them; the owner's word, Dec 5 | session | done | | `main` | `tools/AGENT-RULES.md` |
| `generic-checks` | A checker checks a property; a layout belongs in the template. The doc proposes trimming `tools/standards.py` to the lane check and delegating the rest; the owner's word, Nov 30 | session | done | | `main` | docs/14-checkers-are-generic.md |
| `proof-bar` | The bar for new code: a model and reproducible evidence for custody and canonization, and the tasks to bring the existing code up; the owner's word, Nov 30 | session | in progress | | `main` | docs/15-the-canonization-loop.md | (refactor(standards): keep the lane check and delegate the rest)
| `requirements-standards` | The published standards behind the checks on a requirement (BCP 14, ISO/IEC/IEEE 29148, the INCOSE guide, EARS, NASA's ARM, plain language) cited in the rules, with three new `doc-requirement-` rules and a Vale rule for weak phrases; the owner's word, Dec 10 | session | in progress | | `docs/requirements-standards` | CHANGES.md |
| `every-commit-builds` | Every commit on a branch builds and passes its linters and its own tests by itself (`git-every-commit-builds`), and, as a proposal, a change has one purpose and a size a person can review (`git-change-one-purpose-reviewable`); the owner's word, Dec 17 | session | in progress | | `docs/every-commit-builds` | CHANGES.md |
| `sanitize-on-windows` | The publication check, `tools/sanitize.py` and the pre-push hook, runs on Windows, reads git's output as UTF-8 on every system, and stops reporting four kinds of false finding (an automation identity's name, a `publicKeyToken`, a container's own home, a reserved example domain) while it still reports the true case beside each | session | in progress | the owner, to merge | `fix/sanitize-on-windows` | CHANGES.md |
