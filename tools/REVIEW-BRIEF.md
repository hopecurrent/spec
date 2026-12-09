# What a review flags

Paste this into a task file, or reference it from one.

**Reader.** A session that reviews a change or a file in a repository it has
not seen before. After reading, the session can name twelve smells, find each
one, and report it in a form the next session can act on.

The repository's own check already holds what a linter can hold: formatting,
lints, tests, coverage. This brief covers what a linter cannot see. Read the
repository's read-first file before you start, because smell 2 depends on it.

## How to report

Write one finding per line: the path and line, the smell's id, one sentence
that says what is wrong, and one sentence that says the change
(`style-finding-names-rule-id`). For example:

```text
src/store.rs:214  review-silent-default  A failed parse becomes an empty list. Return the parse error.
```

Report only what you opened and read. A finding about a caller names the
search you ran. The review is done when you have applied every smell below to
every file in scope, and each smell has either a finding or the words "none
found".

## The smells

### 1. `review-survivor`: old code kept alive beside its replacement

A design was replaced, and parts of the earlier one still compile. Tests still
cover them, so they look live.

Find it: a public item whose only callers are its own tests; a parameter the
body never reads; a re-export or a comment that says "kept for", "as before"
or "legacy"; two types that do one job.

- Do: delete the old path in the change that replaces it, with its tests.
- Avoid:

  ```rust
  /// The table handed in here is not read.
  fn submit(&self, _table: &Table, record: Record) -> Result<(), SubmitError>
  ```

Before you report, search the tree for the name and separate the callers in
source from the callers in tests.

### 2. `review-house-rule`: the code breaks a rule the repository wrote down

The read-first file states the repository's own rules: where tests live, what
a commit holds, which words to use. A linter holds few of them.

Find it: list the rules in the read-first file, then check each against the
files in scope.

- Do: follow the rule, or change the rule in its own commit and say why.
- Avoid: a read-first file that says "a source file holds no tests" beside a
  source file with two hundred lines of code and five hundred of tests.

### 3. `review-twin`: one thing written once for each place that uses it

Two programs, hosts or layers each carry their own copy of a type, a constant
or a parser, and the copies drift (`design-no-duplicate-code`).

Find it: a type, constant or function in one part with the same name or the
same comment as one in another part; a field kept only so that the other
part's input still parses.

- Do: put the shared, pure piece in the part both depend on. Each side adds
  only what touches its own input and output.
- Avoid: `struct Leaf` and `const DEFAULT_LIMIT` defined in both `server/` and
  `worker/`.

### 4. `review-stale-claim`: a document says what the tree does not keep

Find it: every path, command, count, percentage and every "today" or
"planned" in a Markdown file or a doc comment. Check each one against the
tree (`doc-measured-claims-with-date`).

- Do: name the file or the command and let the reader look. Leave a count to
  the tool that prints it, or write it with its date.
- Avoid: a README that says "91 tests, all passing" in a tree with 440; a
  read-first file that names a script the tree does not hold.

### 5. `review-rename-scar`: text broken by a find-and-replace

A term was renamed across the tree, and the sentences and names around it no
longer read.

Find it: a sentence that does not parse around a term from the glossary; a
name that disagrees with the value it holds.

- Do: after a rename, reread every changed sentence and rename the locals to
  match.
- Avoid: "An reply with no state bound is not kept"; `let replied =
  declares_result(effect)`, a boolean that means "is a declared result".

### 6. `review-wrong-message`: an error that describes another failure

Find it: a message or an error variant used for a cause it was not written
for; a comment that explains why the wrong variant is used
(`user-error-one-message-per-cause`).

- Do: give each cause its own variant and its own message, and say what the
  caller can change.
- Avoid: a record of a type the program does not accept, refused with "no
  transition from state X"; a failed write to disk returned as a validation
  error because the error type has no variant for storage.

### 7. `review-silent-default`: a failure turned into an empty value

Where a lint forbids a crash on error, the easy way round is a default value,
and the default hides the failure.

Find it: `unwrap_or_default()`, `.ok()`, `let _ =`, `except: pass`, `|| []`,
`?? ""` on a result whose error means something went wrong.

- Do: return the error, or shape the types so the failure cannot happen.
- Avoid:

  ```rust
  static TABLE: LazyLock<Vec<Row>> =
      LazyLock::new(|| definition().build().unwrap_or_default());
  ```

  A definition that fails to build gives an empty table, and the program
  starts.

### 8. `review-sentinel`: meaning carried by a magic value

Find it: a fixed string such as `"*"` compared against a field; an empty
option that means "error"; a check that returns `Some(reason)` on failure; an
error that is a bare string; a tuple parameter that groups unrelated
arguments.

- Do: write an enum for the cases, a result type for a check, and a named
  struct for grouped arguments.
- Avoid: `Transition { to: None }` where `None` means "this row is an error";
  `fn guard(..) -> Option<String>` where `Some` is the failure.

### 9. `review-confession`: a comment that apologises for the line below it

Find it: a comment that says a step is done twice, is done oddly, is "not
used here", or is "a workaround".

- Do: fix what the comment admits, then delete the comment.
- Avoid: `// Parsed twice: once to save and once to step.` above two calls to
  one parser.

### 10. `review-essay`: a comment that restates a rule held elsewhere

One rule is explained in a module header, on a type, on a field and on three
functions. Each copy can drift from the others
(`doc-single-source-of-truth`).

Find it: a doc comment longer than about fifteen lines; one requirement
explained in more than one place in a file.

- Do: explain a rule once, where the code enforces it, and link to that place
  from the others. A function's comment says what the function takes, what it
  returns and how it fails.
- Avoid: a seventy-line comment on one function that retells the design.

### 11. `review-vague-name`: a name that does not say what the thing does

Find it: a function named with a bare participle or noun (`kept`, `sent`,
`found`, `data`, `handle`); one word used for unrelated things in one tree
(`doc-normalized-term-list`).

- Do: name a function with a verb and its object: `append_and_save`,
  `into_response`, `find_command`.
- Avoid: `kept` as a function that appends then saves, as a second function
  that picks a store, and as a field, all in one crate.

### 12. `review-open-door`: a surface that trusts whoever reaches it

Find it: a listener bound to every interface; a route with no check on the
caller; a command, a path or a query built from request data; a program that
runs commands named by a file it was handed
(`doc-security-claim-names-attacker`).

- Do: bind to loopback unless the operator says otherwise, and say in the
  same change who may call a new route.
- Avoid: `listen("0.0.0.0")` written into the program, with a route that
  accepts records from any caller and a second that starts a shell command.

## What a review leaves alone

- Anything the repository's check already fails on: formatting, lints,
  missing docs, a failing test.
- The repository's prose style, where its read-first file sets one. Report
  only smells 4, 5 and 10 against prose.
- Names inside data that the design says is data, such as the state names in
  a definition file. Smell 8 is about the signatures in the code.
