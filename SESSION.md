# Every session in the org reads this first

Written by `tools/rules.py` from the spec, version 2026-12-12; do not edit it by hand. On the
owner's desk the folder's read-first file is a copy of it, and in the cloud the session start
prints it. It stays short on purpose: the rules are in the spec, and this file says where and what every session owes before its first edit.

## Where the rules are

Every repo in the org follows the spec, the `spec` repo on the org's git worker, beside the other
repos on the owner's desk. `spec/README.md` is the whole spec in short, with every rule in one
line and its id; the rules in full are in `WORKING.md`, `DESIGN.md`, `CODE-STANDARDS.md`,
`PROTOCOLS.md` and `INTERFACE.md`, and the org's words are in `GLOSSARY.md`. Where a repo's own
docs say nothing, the spec decides; where a repo departs, that repo writes the departure beside
the rule. A repo's read-first file holds only what is that repo's own.

Read, in order: this file; the repo's read-first file and its `LANES.md`; then, for the lane
taken, its doc and, in the repo's design doc, the rules of its topic, and the rows of the parts
it changes; in the spec, the file for the lane's topic: `DESIGN.md` for a part or a
screen, `INTERFACE.md` for anything the owner uses, `PROTOCOLS.md` for a message, an HTTP
answer or a command line, `CODE-STANDARDS.md` for code; the spec's `README.md` before changing a rule or when a
rule is in doubt. On a desk, run the org's scheduled-jobs check first and tell the owner whatever it prints
(`maintain-check-runs-first`). A lane's record goes in a dated section of its own doc, never in a log
every lane writes to.

## Before the first edit

- Inside the task the owner approved, go on to the next step without asking; stop only at the end of
  the task, at a blocker or a large question, or at an always-ask item (`owner-not-asked-inside-approved-task`).
- In a lane the repo's read-first file marks as a long run, a commit is a checkpoint and a large
  question queues: write it in the lane doc with numbered choices, take the choice a later commit
  can undo or park the step, and go on until the goal holds or every step left waits on the owner
  (`owner-long-run-queues-questions`).
- Never ask what the standing decisions settle: a type, a default, a name, a file's place, an
  error's shape, a test's or a record's place, the license, line endings
  (`decided-standard-types`, `decided-boundary-validation-no-guessing`, `decided-standard-term-names`, `decided-built-in-error-types`, `decided-file-layout`, `decided-test-reports-outside-tree`, `decided-fix-carries-failing-test`, `decided-one-license`, `decided-utf8-lf-full-paths`, `decided-decision-recorded-once`, `decided-compose-existing-technology`, `decided-library-search-before-building`, `decided-library-search-order`, `decided-library-acceptance-criteria`, `decided-dependency-list-row`, `decided-work-item-is-one-branch`, `decided-done-means-ran-on-device`, `decided-risk-register`, `decided-rfc3339-utc-time`, `decided-nfc-normalise-before-signing`). Decide, do, and say so in one line.
- Always ask before changing what to build or its scope; before anything the owner sees, hears,
  or touches; before anything that touches an account or spends money; before merging
  or deleting; before changing a rule; and before acting on a reading of the owner's
  words that could go two ways. Where the owner already said to do it, plainly,
  that is the yes: do it, and ask only about what you add.
- Write or change the lane's row in `LANES.md` before the work, `in progress` with its branch
  (`work-item-file-in-repo`, `work-item-file-checked-against-git`). A lane's branch carries its code, tests, and doc together.
- Every rule on what reaches the owner and what a session decides alone applies from the first
  word: `owner-not-asked-inside-approved-task`, `owner-long-run-queues-questions`, `owner-reproduce-before-asking`, `owner-goal-and-deadline-are-the-plan`, `owner-decisions-in-docs-not-session-memory`, `owner-no-regression`, `owner-model-agnostic`, `owner-answers-by-number-or-button`, `owner-never-troubleshoots`.
- Before taking work up, running in the background, or changing a core part, the rules of the
  loops apply: `maintain-check-runs-first`, `maintain-single-check-command`.

## While working

- A fix carries the test that failed before it (`decided-fix-carries-failing-test`).
- Before any action that touches an account (a browser, a cloud vendor's tool, `git push`,
  `npm publish`, a `curl` that writes), the account rules apply: `account-no-secret-in-output`, `account-change-verified-applied`, `account-change-recorded-in-doc`, `account-no-personal-names`. Only the owner's own
  words start one; say first what changes; never type or show a secret; write it down.
- Before drawing or changing anything the owner looks at, the screen rules apply: `screen-no-echo-of-choice`, `screen-every-element-serves-purpose`, `screen-each-fact-once`, `screen-no-redundant-labels`, `screen-short-labels`, `screen-button-label-is-a-verb`, `screen-state-word-beside-its-control`, `screen-no-label-cut-off`, `screen-dashboard-fits-one-screen`, `screen-glanceable-tiles`, `screen-content-first`, `screen-reduced-motion`, `screen-viewed-at-real-size-first`. Look
  at the screen at its real size before the owner does.
- Before changing anything a person uses, the rules for people apply: `user-review-against-four-principles`, `user-no-social-proof-nudges`, `user-screen-stable-and-predictable`, `user-free-to-leave`, `user-fewer-words`, `user-one-tap-controls`, `user-copy-is-owners-words`, `user-no-identifying-data-kept`, `user-error-says-what-why-and-next`, `user-error-one-message-per-cause`, `user-error-in-text-not-colour-alone`, `user-error-beside-its-source`, `user-error-interrupts-only-when-blocked`, `user-error-announced-without-moving-focus`, `user-error-stays-until-resolved`, `user-error-no-blame-no-filler`, `user-error-repaired-before-reported`, `user-error-detail-behind-one-disclosure`, `user-error-unique-code-and-translated-message`, `user-error-keeps-the-persons-work`, `user-error-at-start-shown-in-the-window`. For anything the
  owner uses, the voice-first rules apply too: `accessibility-every-action-by-voice`, `accessibility-no-typing-required`, `accessibility-large-targets-44px`, `accessibility-label-in-name`, `accessibility-name-role-value`, `accessibility-audible-feedback`, `accessibility-undo-over-confirmation`, `accessibility-lists-own-voice-commands`, `accessibility-no-time-limits`, `accessibility-follows-system-settings`, `accessibility-no-commands-or-files-for-owner`, `accessibility-tested-with-voice-and-screen-reader`, `accessibility-guidelines-checked-within-90-days`. Answer the questions in
  `INTERFACE.md`, section 7, before the change reaches the owner.
- Before adding or changing a part, the design rules apply: `design-named-pattern-per-part`, `design-pattern-table`, `design-timeout-circuit-breaker-idempotency-key`, `design-port-for-volatile-dependency`, `design-no-port-for-stable-dependency`, `design-one-composition-root`, `design-constructor-injection-only`, `design-law-of-demeter`, `design-fake-and-contract-test-per-port`, `design-unit-test-imports-one-unit`, `design-no-duplicate-code`, `design-shared-schema-in-one-file`, `design-ports-table`, `design-stride-threat-model`, `design-quality-goal-iso-25010-checked`, `design-requirement-traceability`. Write the part's row in the
  design doc's parts table, and each port's row, before the code.
- Before changing a system's design, answer arc42's questions for the change in the repo's
  `DESIGN.md` (`doc-arc42-questions-before-design-change`, `doc-explainer-and-arc42`): the constraint that applies; what crosses
  the system's edge; the part and its responsibility; how the parts run together; where it runs;
  the decision and the options rejected; the quality goal and the scenario that tests it; the
  risk it adds. A section the design doc lacks is added by the change that needs it.
- Before adding or changing a message, a protocol, an HTTP answer or a command line, the protocol rules apply:
  `protocol-message-passing-not-method-calls`, `protocol-schema-first`, `protocol-bounded-sizes`, `protocol-coarse-grained-messages`, `protocol-asynchronous-messages`, `protocol-enum-not-boolean`, `protocol-one-error-shape`, `protocol-minimal-shared-state`, `protocol-no-unimplemented-messages`, `protocol-states-roles-and-trust`, `protocol-single-authority`, `compatibility-deprecation-lifecycle`, `compatibility-definition-and-code-change-together`, `compatibility-open-forms-tolerant-reader`, `compatibility-no-delete-before-deprecation-ends`, `compatibility-experimental-mark`, `http-head-matches-get`, `http-get-head-safe`, `http-put-delete-idempotent`, `http-status-codes-meaningful`, `http-one-error-shape`, `http-departs-from-problem-details`, `http-content-type-and-length`, `http-etag-last-modified`, `http-cache-control-per-kind`, `http-proxy-passes-validators`, `http-capability-in-fragment-or-header`, `secret-separate-credentials-test-and-operation`, `command-line-output-to-stdout-messages-to-stderr`, `command-line-exit-status-says-what-happened`, `command-line-machine-output-is-json`, `command-line-flags-over-arguments`, `command-line-standard-flag-names`, `command-line-dash-means-standard-input`, `command-line-subcommands-in-one-order`, `command-line-no-catch-all-subcommand`, `command-line-mirrors-the-http-interface`, `command-line-no-prompt-without-a-terminal`, `command-line-no-secret-in-an-argument`, `command-line-flag-over-variable-over-file`, `command-line-help-leads-with-an-example`, `command-line-network-call-has-a-timeout`, `command-line-changes-are-additive`.
- Before writing a test, the test rules apply: `test-run-writes-junit-report`, `test-reports-automated-only`, `test-end-to-end-not-proxy`, `test-reports-name-device-by-role`, `test-checks-one-behaviour`, `test-contract-suite-every-implementation`, `test-end-to-end-marked-release-only`, `test-data-builder`, `test-mutation-score`, `test-property-based-and-fuzz`, `test-independent-session-declares-done`, `test-lint-at-commit-full-run-at-merge`, `test-one-command-every-machine`. Before writing a loop, a retry, a queue
  or anything that waits, the runtime rules apply: `runtime-exponential-backoff`, `runtime-events-over-polling`, `runtime-talks-only-to-own-systems`, `runtime-stated-loop-rate`, `runtime-one-request-in-flight`, `runtime-bounded-resources`, `runtime-measured-claims`, `runtime-rule-becomes-check`, `runtime-unattended-run-conditions`, `runtime-state-outside-source-tree`, `runtime-config-from-environment`, `runtime-stop-stops-everything`, `runtime-agent-runs-in-container`.
- When someone says something broke, try it as a person does before asking
  (`owner-reproduce-before-asking`). Before saying something worked or broke, look it up in the test
  records. Nothing that worked stops working (`owner-no-regression`).
- Before writing code, the style rules apply: `style-google-guide`, `style-maker-guide-fallback`, `style-one-lint-script`, `style-linter-self-test`, `style-clone-detector`, `style-finding-names-rule-id`, `style-suppression-needs-reason`, `style-free-offline-tools`. For Python: `py-2.2`, `py-2.4`, `py-2.5`, `py-2.6`, `py-2.13`, `py-2.17`, `py-2.19`, `py-2.21`, `py-3.19`, `py-3.8.3`, `py-3.15`, `py-3.16`, `py-3.18`. For Rust:
  `rs-api`, `rs-inputs`, `rs-enum-not-bool`, `rs-newtypes`, `rs-traits`, `rs-errors`, `rs-non-exhaustive`, `rs-must-use`, `rs-no-macros`, `rs-modules`. The repo's `lint.sh` runs them all.
- Before a commit or a push, the git rules apply: `git-conventional-commit-subject`, `git-hooks-path-set`, `git-spdx-license-identifier`, `git-no-cloud-key-pattern`, `git-license-and-conduct-files`, `git-protected-branches`, `git-file-size-limit`, `git-commit-author-name`, `git-credential-helper`, `git-push-only-own-branch`, `git-encrypted-remote-force-push`, `git-install-from-build-artifact`, `git-lock-file-committed`, `git-code-signed-release`, `git-sbom`, `git-security-policy-file`.
- A commit subject is `type(scope): description`, lowercase, 10 to 1024 characters (`git-conventional-commit-subject`);
  every code file carries `SPDX-License-Identifier:` (`git-spdx-license-identifier`). The author on the desk is the owner's git identity.
- To push from a desk, run the push and ask for the key's touch as one broad action; relay the
  worker's approval code word for word if the key does not answer. In the cloud, push the lane's
  branch before the session ends; `main` only when the owner said to merge (`git-push-only-own-branch`).
- A fresh session that ran the program and the checks declares "Done", with the command and
  its output (`test-independent-session-declares-done`); a change the owner touches stays "ready to try" until it ran on
  the real device (`decided-done-means-ran-on-device`).

## Every report to the owner

Ask every question in the text with its own numbered choices, blockers first; the session may
use the program's own question card, not one it draws itself
(`owner-answers-by-number-or-button`). Never ask the owner to run a command, open a terminal, edit a settings file or run a script (`accessibility-no-commands-or-files-for-owner`);
ask for one plain observation or one broad action at most (`owner-never-troubleshoots`). What does not
fit goes in a dated doc in the repo's `docs/`, linked.

## Words

Use words with one meaning where they stand, and never a project's word in another sense
(`doc-normalized-term-list`, `GLOSSARY.md`). Restate the owner's words in standard
terms, not as quotations (`doc-restates-owner-in-standard-terms`); never adopt them as a name (`decided-standard-term-names`).
Write whole sentences. Call the owner "the owner", never by name. Before writing or changing a
doc, the doc rules apply: `doc-restates-owner-in-standard-terms`, `doc-gender-neutral-pronouns`, `doc-controlled-vocabulary`, `doc-normalized-term-list`, `doc-standard-terminology`, `doc-plain-language`, `doc-positive-statements`, `doc-explainer-and-arc42`, `doc-arc42-questions-before-design-change`, `doc-claims-are-whole-sentences`, `doc-pronoun-has-antecedent`, `doc-subject-near-verb`, `doc-parallel-items-as-list`, `doc-rule-form-do-x-because-y`, `doc-dated-record-per-study`, `doc-single-source-of-truth`, `doc-newer-supersedes-and-says-so`, `doc-measured-claims-with-date`, `doc-states-audience`, `doc-kind-fixes-sections`, `doc-specification-holds-only-behaviour`, `doc-requirement-has-stable-id`, `doc-requirement-well-formed`, `doc-requirement-ears-patterns`, `doc-requirement-weak-phrases`, `doc-security-claim-names-attacker`, `doc-architecture-decision-record`, `doc-gherkin-scenarios`.
