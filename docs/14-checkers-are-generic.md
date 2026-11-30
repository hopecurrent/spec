# Study, Nov 30, 2026: a checker checks a property, a template holds a layout

**Status.** Built, Nov 30, 2026, at the owner's word: "these checkers need to be
generic. we can't write a 'repo has a file called quality' check, that makes no
sense." The split is in `tools/standards.py`; the build is recorded at the end.

**Reader.** The session that trims `tools/standards.py`, and whoever adds a
check afterwards. After reading, they can tell a property from a layout.

## The principle

A check answers a question about any repository:

- does every link resolve?
- does every code file carry an SPDX line?
- does the build reproduce from the committed lock file?
- does the commit subject match the pattern?
- does the lane file agree with git?

Those are true or false whatever the layout. A check about one organisation's
layout answers a different question: does this repository look like this
organisation's? That
question has two failures. It passes for a repo whose `quality/` holds one line
that says "good". It fails for a repo that works and lays its docs out another
way. The check measures obedience, and it rewards the empty file.

A layout belongs in the scaffold. `setup` creates `design.md`, `quality.md` and
`SECURITY.md` in a new repository, with the sections the spec names. The owner
reads them. If a content property matters, it becomes a lint for the template,
opted into by the repos that use it.

## What each check is now

| check | kind | where it goes |
|---|---|---|
| `check_lanes` | property: the lane file agrees with git | keep, and only where a repo opts in |
| `check_spdx` | property: code carries its licence id | `reuse lint` |
| `check_lock_file` | property: the build reproduces | `npm ci`, `cargo --locked` |
| `check_license_files` | part property, part layout | licence to `reuse`; conduct to the template |
| `check_disclosure` | layout: a file called `SECURITY.md` | the template, and review |
| `check_hooks_on` | property of the clone, not the repo | `setup`'s hook installer |
| `check_design`, `check_quality`, `check_risks`, `check_threat_model`, `check_dated_docs` | layout: named files, named sections | the template |

## The change this proposes

Delete from `tools/standards.py`: `check_design`, `check_quality`,
`check_risks`, `check_threat_model`, `check_dated_docs`, `check_disclosure`,
`check_hooks_on`, `check_license_files`, `check_spdx`, `check_lock_file`. Keep
`check_lanes` and its two rule ids.

Each deleted rule points at a delegate instead, in its "Checked by" line:

| rule | checked by, after this |
|---|---|
| `git-spdx-license-identifier` | `reuse lint` in each repo's check |
| `git-license-and-conduct-files` | `reuse` for the licence; `setup` for the conduct file |
| `git-lock-file-committed` | the build tool, which refuses a lockless install |
| `git-security-policy-file` | the template, and the owner's review |
| `git-hooks-path-set` | `setup`'s installer, which sets the hooks path in the clone |
| `doc-arc42-questions-before-design-change` and the doc rules | the template |

`tools/standards.py` then holds one property, tested by
`tests/test_standards.py` with the lanes fixtures alone. The file shrinks by
about two thirds.

## Why not keep the convenient version

One command that holds every repo to the spec is convenient. That's also the
argument for a second linter inside a product repository, which the owner
rejected on the same day. A checker made generic stays useful to a repo outside this
organisation. A checker made specific stops being a checker.

## Reversal

If a delegate can't hold a rule, the rule returns to the spec as a property
check with a sentence saying why. The one candidate is the conduct file, which
neither `reuse` nor the build tool knows. It stays in the template instead.

## Built, Nov 30, 2026

**What changed.** `tools/standards.py` holds one property, `check_lanes`, and the
two rule ids it names, `work-item-file-in-repo` and
`work-item-file-checked-against-git`. The ten checks the table lists as kept
by a delegate, and every constant, regex, helper, import and table that only
they used, are gone. `CLONE_RULES` and its special case are gone too, because
no remaining rule is a fault of the clone. Each of the twelve rules the tool
no longer checks names its delegate in its *Checked by* line: `reuse lint` for
the SPDX identifier; `reuse` for the licence and `setup` for the conduct file;
the build tool for the lock file; the template and the owner's review for the
security policy; `setup`'s installer for the hooks path; and the template for
the doc and design rules. A rule that already named a second check keeps it.
`tests/test_standards.py` holds the lanes fixtures, a bad example for each
remaining rule, and the known-faults tests.

**How it was checked.** `python3 -I tools/rules.py --check` printed `up to
date`, so the generated files are current. `python3 -m unittest discover tests`
passed. `python3 -I tools/standards.py .` printed no finding before the change
and no finding after it, so the change hides none. `git diff --check` was
clean.

**What is not checked.** This build adds no check to another repo and runs no
delegate here, so `reuse lint`, `setup`, the build tool and the template are
named, not verified. The rule text and every rule id are unchanged. Where a
delegate cannot hold a rule, the Reversal section above returns the rule to
the spec as a property check with a sentence saying why.
