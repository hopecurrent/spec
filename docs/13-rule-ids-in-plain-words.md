# Proposal, Nov 21, 2026: every rule id in plain words

**Reader.** The owner, deciding the new name of each rule; then the session that applies the
rename as a new version of the spec. After reading, the owner knows what each id would be called,
why, and what the rename touches.

**Status.** Kept by the owner on Nov 21, 2026, and applied the same day (CHANGES.md,
2026-11-21). The owner's answers to the four questions at the end: the family words stand as
proposed; `lane` stays as a word and `LANES.md` keeps its name for now, since the glossary's words
and the file cross every repo and get a change of their own; the line budget is no longer a rule,
so `SESSION.md` names every kept rule and the question of its length is moot; and 37 rules were
dropped rather than renamed, listed in CHANGES.md. In the tables below a struck proposed name
marks a dropped rule.

## What the owner asked for

The owner, Nov 21: no house names. Each rule id names its rule with the field's standard term
where one exists, or with a whole phrase where none does, so that a reader who has not read the
rule knows what it covers, and so that the id translates word for word into another language.
The owner's own examples: `W-one-word` becomes a name like `controlled-vocabulary`, `W-one-sense`
a name like `normalized-term-list`.

## The test for a name

A name passes when all four hold.

1. A reader who knows the field, and has not read the rule, can say what the rule is about.
2. Each word in it translates into another language without a footnote. "Lane", "crossing",
   "one dot" and "weight-bearing" fail; "work item", "message", "Law of Demeter" and "critical
   component" pass.
3. Where the field has a standard term, the name uses it (`W-standard-term`, now
   `doc-standard-terminology`).
4. It is as long as it needs to be. A rule id is read far more often than it is typed.

## The family prefixes

The one-letter prefixes are house codes too. Each becomes a word.

| today | proposed | the family |
|---|---|---|
| `O-` | `owner-` | what reaches the owner, and what a session decides alone |
| `W-` | `doc-` | words and docs |
| `M-` | `maintain-` | the loops and what the work stands on |
| `L-` | `work-item-` | lanes, which become work items (the field's term; see the glossary table) |
| `T-` | `test-` | tests and their records |
| `G-` | `git-` | commits and the git server |
| `A-` | `account-` | actions with an account |
| `D-` | `design-` | patterns, dependencies, the design doc |
| `U-` | `user-` | anyone a program serves |
| `V-` | `screen-` | how a screen looks |
| `C-` | `style-` | the style guides and what holds them |
| `py-`, `rs-` | unchanged | Google's guides by section number; the number is the standard reference |
| `R-` | `runtime-` | every loop on every machine |
| `K-` | `decided-` | the standing decisions |
| `P-` | `protocol-` | protocol design |
| `E-` | `compatibility-` | changing a protocol |
| `H-` | `http-` | HTTP |
| `S-` | `secret-` | secrets |
| `I-` | `accessibility-` | how the owner uses a program |

## The ids, family by family

The third column names the field's term where the new id rests on one, so the owner can check
the match. Where it is empty, the field has no one term and the id is a whole phrase.

### What reaches the owner (`O-` to `owner-`)

| today | proposed | standard term |
|---|---|---|
| `O-what-and-how` | ~~`owner-decides-what-session-decides-how`~~ dropped | |
| `O-undefined` | ~~`owner-asked-for-definition-not-option`~~ dropped | |
| `O-ask-first` | ~~`owner-large-questions-before-first-edit`~~ dropped | |
| `O-go-on` | `owner-not-asked-inside-approved-task` | |
| `O-reading` | ~~`owner-spoken-words-reading-stated`~~ dropped | |
| `O-test-before-asking` | `owner-reproduce-before-asking` | reproduce |
| `O-rule-in-the-way` | ~~`owner-settles-rule-in-the-way`~~ dropped | |
| `O-goal-only` | `owner-goal-and-deadline-are-the-plan` | |
| `O-task-list` | ~~`owner-follows-task-list`~~ dropped | task list |
| `O-ask-again` | ~~`owner-set-aside-questions-asked-again`~~ dropped | |
| `O-owner-closes` | ~~`owner-closes-open-questions`~~ dropped | |
| `O-no-memory` | `owner-decisions-in-docs-not-session-memory` | |
| `O-dont-regress` | `owner-no-regression` | regression |
| `O-any-llm` | `owner-model-agnostic` | model-agnostic |
| `O-report` | ~~`owner-report-150-words-fixed-shape`~~ dropped | |
| `O-three-kinds` | ~~`owner-question-kinds-blocker-large-detail`~~ dropped | |
| `O-noise` | ~~`owner-triage-before-reporting`~~ dropped | triage |
| `O-answer-where-asked` | `owner-answers-by-number-or-button` | |
| `O-one-plain-thing` | `owner-never-troubleshoots` | |
| `O-always-ask` | ~~`owner-always-asked-list`~~ dropped | |
| `O-never-ask` | ~~`owner-never-asked-list`~~ dropped | |

### Words and docs (`W-` to `doc-`)

| today | proposed | standard term |
|---|---|---|
| `W-owners-words` | `doc-restates-owner-in-standard-terms` | |
| `W-they` | `doc-gender-neutral-pronouns` | gender-neutral pronoun |
| `W-one-word` | `doc-controlled-vocabulary` | controlled vocabulary |
| `W-one-sense` | `doc-normalized-term-list` | normalized terminology; one meaning per term |
| `W-standard-term` | `doc-standard-terminology` | standard terminology |
| `W-plain-language` | `doc-plain-language` | plain language |
| `W-positive` | `doc-positive-statements` | |
| `W-design-shape` | `doc-explainer-and-arc42` | W3C explainer; arc42 |
| `W-design-questions` | `doc-arc42-questions-before-design-change` | arc42 |
| `W-defined-first` | ~~`doc-term-defined-before-use`~~ dropped | |
| `W-literal` | ~~`doc-literal-claims`~~ dropped | |
| `W-whole-sentence` | `doc-claims-are-whole-sentences` | |
| `W-name-the-thing` | `doc-pronoun-has-antecedent` | antecedent |
| `W-subject-near-verb` | `doc-subject-near-verb` | |
| `W-lists-and-reasons` | `doc-parallel-items-as-list` | parallelism |
| `W-prompt-budget` | ~~`doc-startup-file-under-200-lines`~~ dropped | |
| `W-direct` | `doc-rule-form-do-x-because-y` | |
| `W-dated-doc` | `doc-dated-record-per-study` | |
| `W-one-current-place` | `doc-single-source-of-truth` | single source of truth |
| `W-newer-says-so` | `doc-newer-supersedes-and-says-so` | supersede |
| `W-measured` | `doc-measured-claims-with-date` | |
| `W-audience` | `doc-states-audience` | audience |
| `W-kind` | `doc-kind-fixes-sections` | document type |
| `W-specification` | `doc-specification-holds-only-behaviour` | specification |
| `W-status` | ~~`doc-record-states-status`~~ dropped | |
| `W-requirement` | `doc-requirement-has-stable-id` | requirement id |
| `W-limits` | `doc-security-claim-names-attacker` | threat model |
| `W-reasons-kept` | `doc-architecture-decision-record` | architecture decision record |
| `W-cold-read` | ~~`doc-paraphrase-test`~~ dropped | paraphrase testing |
| `W-heuristics` | ~~`doc-usability-heuristics-review`~~ dropped | Nielsen's heuristics |
| `W-scenarios` | `doc-gherkin-scenarios` | Gherkin |

### The loops (`M-` to `maintain-`)

| today | proposed | standard term |
|---|---|---|
| `M-pick-up` | ~~`maintain-handover-steps`~~ dropped | handover |
| `M-maintain-first` | `maintain-check-runs-first` | |
| `M-background` | ~~`maintain-background-process-limits`~~ dropped | |
| `M-weight-bearing` | ~~`maintain-critical-components-named`~~ dropped | critical component |
| `M-one-command` | `maintain-single-check-command` | |
| `M-core-change` | ~~`maintain-core-change-test-first`~~ dropped | test-first |
| `M-scaffold` | ~~`maintain-untested-code-listed`~~ dropped | |

### Lanes (`L-` to `work-item-`)

| today | proposed | standard term |
|---|---|---|
| `L-in-the-source` | `work-item-file-in-repo` | work item |
| `L-held` | `work-item-file-checked-against-git` | |

### Tests (`T-` to `test-`)

| today | proposed | standard term |
|---|---|---|
| `T-record` | `test-run-writes-junit-report` | JUnit report |
| `T-no-hand-record` | `test-reports-automated-only` | |
| `T-real-not-stand-in` | `test-end-to-end-not-proxy` | end-to-end; proxy metric |
| `T-records-kept` | ~~`test-reports-immutable`~~ dropped | immutable |
| `T-look-it-up` | ~~`test-reports-before-claims`~~ dropped | |
| `T-devices-by-part` | `test-reports-name-device-by-role` | |
| `T-known-answer` | ~~`test-known-answer`~~ dropped | known-answer test; golden file |
| `T-one-claim` | `test-checks-one-behaviour` | |
| `T-fresh-case` | ~~`test-isolation`~~ dropped | test isolation |
| `T-every-implementation` | `test-contract-suite-every-implementation` | contract test |
| `T-release-marked` | `test-end-to-end-marked-release-only` | end-to-end test |
| `T-builder` | `test-data-builder` | Test Data Builder |
| `T-read-only` | `test-not-edited-by-changing-session` | |
| `T-mutation` | `test-mutation-score` | mutation testing |
| `T-property` | `test-property-based-and-fuzz` | property-based testing; fuzzing |
| `T-evaluator` | `test-independent-session-declares-done` | independent verification |
| `T-full-run-at-merge` | `test-lint-at-commit-full-run-at-merge` | pre-commit; merge gate |
| `T-one-workflow` | `test-one-command-every-machine` | |

### Commits and the git server (`G-` to `git-`)

| today | proposed | standard term |
|---|---|---|
| `G-subject` | `git-conventional-commit-subject` | Conventional Commits |
| `G-hooks-on` | `git-hooks-path-set` | |
| `G-spdx` | `git-spdx-license-identifier` | SPDX |
| `G-no-key-shape` | `git-no-cloud-key-pattern` | secret scanning |
| `G-license-files` | `git-license-and-conduct-files` | |
| `G-protected` | `git-protected-branches` | protected branch |
| `G-file-size` | `git-file-size-limit` | |
| `G-author` | `git-commit-author-name` | |
| `G-credential-helper` | `git-credential-helper` | credential helper |
| `G-push` | `git-push-only-own-branch` | |
| `G-encrypted-remote` | `git-encrypted-remote-force-push` | |
| `G-release-built` | `git-install-from-build-artifact` | build artifact |
| `G-lock-file` | `git-lock-file-committed` | lock file |
| `G-signed-build` | `git-code-signed-release` | code signing |
| `G-sbom` | `git-sbom` | software bill of materials |
| `G-disclosure` | `git-security-policy-file` | security policy |

### Actions with an account (`A-` to `account-`)

| today | proposed | standard term |
|---|---|---|
| `A-owner-starts` | ~~`account-action-only-on-owner-words`~~ dropped | |
| `A-say-first` | ~~`account-change-stated-before-acting`~~ dropped | |
| `A-read-before` | ~~`account-current-state-read-first`~~ dropped | |
| `A-owner-types-secrets` | ~~`account-owner-types-secrets`~~ dropped | |
| `A-no-secret-shown` | `account-no-secret-in-output` | |
| `A-own-browser` | ~~`account-program-browser-first`~~ dropped | |
| `A-sign-in-lasts-task` | ~~`account-sign-in-per-task`~~ dropped | |
| `A-sign-in-settings` | ~~`account-auth-settings-are-owners`~~ dropped | authentication settings |
| `A-delete-own-yes` | ~~`account-each-deletion-confirmed`~~ dropped | |
| `A-check-it-took` | `account-change-verified-applied` | |
| `A-write-it-down` | `account-change-recorded-in-doc` | |
| `A-no-personal-names` | `account-no-personal-names` | |
| `A-behind-sign-in` | ~~`account-apps-behind-authentication`~~ dropped | authentication |

### Patterns, dependencies, the design doc (`D-` to `design-`)

| today | proposed | standard term |
|---|---|---|
| `D-pattern-named` | `design-named-pattern-per-part` | design pattern |
| `D-pattern-table` | `design-pattern-table` | |
| `D-stability-patterns` | `design-timeout-circuit-breaker-idempotency-key` | Timeout; Circuit Breaker; Idempotency Key |
| `D-seam-at-volatile` | `design-port-for-volatile-dependency` | volatile dependency |
| `D-no-seam-at-stable` | `design-no-port-for-stable-dependency` | stable dependency |
| `D-one-root` | `design-one-composition-root` | Composition Root |
| `D-constructor-only-assigns` | `design-constructor-injection-only` | constructor injection |
| `D-one-dot` | `design-law-of-demeter` | Law of Demeter |
| `D-fake-per-port` | `design-fake-and-contract-test-per-port` | Fake; contract test |
| `D-unit-test-one-unit` | `design-unit-test-imports-one-unit` | unit test |
| `D-no-twice` | `design-no-duplicate-code` | DRY; clone detection |
| `D-published-types` | `design-shared-schema-in-one-file` | Published Language; schema |
| `D-ports-table` | `design-ports-table` | |
| `D-threat-model` | `design-stride-threat-model` | STRIDE; threat model |
| `D-quality-checkable` | `design-quality-goal-iso-25010-checked` | ISO/IEC 25010 |
| `D-trace` | `design-requirement-traceability` | traceability |

### Anyone a program serves (`U-` to `user-`)

| today | proposed | standard term |
|---|---|---|
| `U-four-principles` | `user-review-against-four-principles` | |
| `U-no-leading` | `user-no-social-proof-nudges` | social proof; nudge |
| `U-no-surprises` | `user-screen-stable-and-predictable` | |
| `U-leaving-free` | `user-free-to-leave` | |
| `U-fewer-words` | `user-fewer-words` | |
| `U-one-tap` | `user-one-tap-controls` | |
| `U-copy` | `user-copy-is-owners-words` | copy |
| `U-nothing-kept` | `user-no-identifying-data-kept` | personal data |

### How a screen looks (`V-` to `screen-`)

| today | proposed | standard term |
|---|---|---|
| `V-no-echo` | `screen-no-echo-of-choice` | |
| `V-earns-its-space` | `screen-every-element-serves-purpose` | |
| `V-each-fact-once` | `screen-each-fact-once` | |
| `V-no-obvious-labels` | `screen-no-redundant-labels` | |
| `V-short-labels` | `screen-short-labels` | |
| `V-one-screen` | `screen-dashboard-fits-one-screen` | |
| `V-glanceable` | `screen-glanceable-tiles` | glanceable |
| `V-content-first` | `screen-content-first` | |
| `V-still` | `screen-reduced-motion` | reduced motion |
| `V-seen` | `screen-viewed-at-real-size-first` | |

### The style guides (`C-` to `style-`)

| today | proposed | standard term |
|---|---|---|
| `C-google-style` | `style-google-guide` | |
| `C-maker-guides` | `style-maker-guide-fallback` | |
| `C-one-lint` | `style-one-lint-script` | |
| `C-honest-linter` | `style-linter-self-test` | |
| `C-clone-detector` | `style-clone-detector` | clone detection |
| `C-finding-names-rule` | `style-finding-names-rule-id` | |
| `C-off-with-reason` | `style-suppression-needs-reason` | suppression |
| `C-free-tools` | `style-free-offline-tools` | |

### Runtime (`R-` to `runtime-`)

| today | proposed | standard term |
|---|---|---|
| `R-backoff` | `runtime-exponential-backoff` | exponential backoff |
| `R-wait-for-a-reason` | `runtime-events-over-polling` | event-driven; polling |
| `R-only-ours` | `runtime-talks-only-to-own-systems` | |
| `R-rate` | `runtime-stated-loop-rate` | |
| `R-one-in-flight` | `runtime-one-request-in-flight` | in flight; backpressure |
| `R-bounded` | `runtime-bounded-resources` | bounded |
| `R-measured` | `runtime-measured-claims` | |
| `R-enforce` | `runtime-rule-becomes-check` | (the rule is about rules, not runtime; a better family is `decided-`) |
| `R-unattended` | `runtime-unattended-run-conditions` | |

### Standing decisions (`K-` to `decided-`)

| today | proposed | standard term |
|---|---|---|
| `K-types` | `decided-standard-types` | |
| `K-defaults` | `decided-boundary-validation-no-guessing` | input validation |
| `K-names` | `decided-standard-term-names` | |
| `K-errors` | `decided-built-in-error-types` | |
| `K-where` | `decided-file-layout` | |
| `K-records` | `decided-test-reports-outside-tree` | |
| `K-fix-with-test` | `decided-fix-carries-failing-test` | regression test |
| `K-license` | `decided-one-license` | |
| `K-text` | `decided-utf8-lf-full-paths` | |
| `K-record-once` | `decided-decision-recorded-once` | single source of truth |
| `K-dependency` | `decided-compose-existing-technology` | |
| `K-dep-when` | `decided-library-search-before-building` | |
| `K-dep-pick` | `decided-library-search-order` | |
| `K-dep-pass` | `decided-library-acceptance-criteria` | acceptance criteria |
| `K-dep-record` | `decided-dependency-list-row` | |
| `K-lane-is-branch` | `decided-work-item-is-one-branch` | feature branch |
| `K-on-the-device` | `decided-done-means-ran-on-device` | definition of done |
| `K-risk-register` | `decided-risk-register` | risk register |
| `K-time-text` | `decided-rfc3339-utc-time` | RFC 3339 |
| `K-normalise-before-sign` | `decided-nfc-normalise-before-signing` | Unicode NFC |

### Protocol design (`P-` to `protocol-`)

| today | proposed | standard term |
|---|---|---|
| `P-protocols-not-objects` | `protocol-message-passing-not-method-calls` | message passing; RPC |
| `P-types-first` | `protocol-schema-first` | schema-first |
| `P-bounded` | `protocol-bounded-sizes` | bounded |
| `P-few-crossings` | `protocol-coarse-grained-messages` | coarse-grained interface |
| `P-no-wait` | `protocol-asynchronous-messages` | asynchronous; fire-and-forget |
| `P-enums-not-flags` | `protocol-enum-not-boolean` | |
| `P-one-error` | `protocol-one-error-shape` | |
| `P-little-shared-state` | `protocol-minimal-shared-state` | shared state |
| `P-no-stubs` | `protocol-no-unimplemented-messages` | stub |
| `P-say-who` | `protocol-states-roles-and-trust` | trust boundary |
| `P-one-side-decides` | `protocol-single-authority` | single authority |

### Changing a protocol (`E-` to `compatibility-`)

| today | proposed | standard term |
|---|---|---|
| `E-lifecycle` | `compatibility-deprecation-lifecycle` | deprecation |
| `E-change-together` | `compatibility-definition-and-code-change-together` | |
| `E-open-by-default` | `compatibility-open-forms-tolerant-reader` | tolerant reader; open enum |
| `E-no-early-delete` | `compatibility-no-delete-before-deprecation-ends` | |
| `E-experimental` | `compatibility-experimental-mark` | experimental |

### HTTP (`H-` to `http-`)

| today | proposed | standard term |
|---|---|---|
| `H-head` | `http-head-matches-get` | |
| `H-safe` | `http-get-head-safe` | safe method |
| `H-idempotent` | `http-put-delete-idempotent` | idempotent |
| `H-status` | `http-status-codes-meaningful` | |
| `H-one-shape` | `http-one-error-shape` | |
| `H-problem-details` | `http-departs-from-problem-details` | RFC 9457 |
| `H-self-descriptive` | `http-content-type-and-length` | |
| `H-validators` | `http-etag-last-modified` | validator |
| `H-cache` | `http-cache-control-per-kind` | Cache-Control |
| `H-pass-through` | `http-proxy-passes-validators` | |
| `H-secrets` | `http-capability-in-fragment-or-header` | capability URL |

### Secrets (`S-` to `secret-`)

| today | proposed | standard term |
|---|---|---|
| `S-two-credential-sets` | `secret-separate-credentials-test-and-operation` | credential separation |

### How the owner uses a program (`I-` to `accessibility-`)

| today | proposed | standard term |
|---|---|---|
| `I-voice-everything` | `accessibility-every-action-by-voice` | |
| `I-no-typing` | `accessibility-no-typing-required` | |
| `I-broad-strokes` | `accessibility-large-targets-44px` | target size (WCAG 2.5.8) |
| `I-label-is-the-name` | `accessibility-label-in-name` | Label in Name (WCAG 2.5.3) |
| `I-platform-semantics` | `accessibility-name-role-value` | Name, Role, Value (WCAG 4.1.2) |
| `I-say-what-happened` | `accessibility-audible-feedback` | |
| `I-undo-not-confirm` | `accessibility-undo-over-confirmation` | |
| `I-what-can-i-say` | `accessibility-lists-own-voice-commands` | |
| `I-no-time-limits` | `accessibility-no-time-limits` | Timing Adjustable (WCAG 2.2.1) |
| `I-follow-the-platform-settings` | `accessibility-follows-system-settings` | |
| `I-no-low-level` | `accessibility-no-commands-or-files-for-owner` | |
| `I-tested-by-voice` | `accessibility-tested-with-voice-and-screen-reader` | screen reader |
| `I-current` | `accessibility-guidelines-checked-within-90-days` | |

## The glossary's house words

The same test over `GLOSSARY.md`. Words that are already the field's stay.

| word | proposed | the field's term |
|---|---|---|
| lane | work item | work item (the `LANES.md` file becomes `WORK-ITEMS.md`) |
| record | test report | JUnit test report |
| check | check | plain; stays |
| picture | dashboard | dashboard |
| box | question box | plain; stays |
| root | composition root | Composition Root; already so |
| port | port | ports and adapters; stays |
| the maintain check | the check command | |
| approval code, one-time code, release, hook, session, the owner, design doc, spec, specification, dated doc, report, proposal | unchanged | plain or already standard |

## What the rename touches

Counted on Nov 21 with a search for ids in backticks.

| repo | references |
|---|---|
| spec | 1050 |
| greenthread | 812 |
| banty | 165 |
| jaspers-studio | 32 |
| dashboard | 26 |
| the git worker | 11 |
| setup | 7 |
| beep-do | 7 |
| streetnton | 5 |
| bandit | 3 |

In the spec: the five rule files, `GLOSSARY.md`, `README.md` and `SESSION.md` (both written by
`tools/rules.py`, whose pattern `[A-Z]-[a-z0-9-]+` becomes `[a-z]+-[a-z0-9-]+`), `tests/test_spec.py`
(the same pattern), the hooks and scripts under `vale/` and `tools/`, and every dated doc. The other
repos move when each takes the new version, in a change of its own, as the spec already says.

## Two rules this changes

- `W-requirement` says an id is never renamed. The new version keeps that rule for the future and
  departs from it once, with this mapping in `CHANGES.md` as the record. A session reading an old
  id finds the new one in that table.
- `W-prompt-budget` holds `SESSION.md` under 200 lines. The longer ids add about 60 lines to the
  generated file. Either the budget rises to 300, or `SESSION.md` names families instead of every
  id in its lists. The second keeps the budget and loses nothing, since the rules are in the spec.

## Questions for the owner

1. The family words: keep the table above, or different words for any family?
2. `lane` to `work item`, and `LANES.md` to `WORK-ITEMS.md`: yes, or keep the file name?
3. `SESSION.md`: name families instead of every id (keeps 200 lines), or raise the budget?
4. Any id in the tables above to change before the rename is applied?

## Not done or not verified

- Applied on Nov 21 in the spec; the other repos still carry the old ids until each moves to this version.
- The other repos' counts came from one search pattern and may miss ids written without backticks.
- The spec repo had uncommitted edits to eight docs from another session when this was written; they were left alone.
