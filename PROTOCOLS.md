# Protocols, or how the parts talk to each other

*Part of the spec; README.md names the version. First written in Hennri (`PROTOCOLS.md`, 2026-10-27: "interfaces is great to model as a
protocol, I think") and Jasper's Street Studio (`docs/17`, section 3; `docs/27`, the review
against REST, Oct 30: "analyze if the website is acting in accordance with REST semantics").
Hennri's rules come from Google's Fuchsia FIDL API rubric and API evolution guidelines and
Chromium's Mojo guide, restated in the org's own words; the sources are the authority, and each
rule links its source.*

## 1. What a protocol is

Two parts talk through a protocol when neither reaches into the other: they hand each other
messages, and that is all. A file one part writes and another reads is a protocol, as are a
channel, a queue, an HTTP API, and a call across a language boundary.

The boundary decision (the owner, Oct 27): "Async, large payloads, no calls going deep into the
stack, ever." The rules below are what that means.

## 2. Designing a protocol

**protocol-message-passing-not-method-calls.** Design a protocol like a network protocol, not like an object's
methods: what crosses, how often, in what order, and what happens while the other side is slow.
*Why:* a protocol that looks like method calls invites deep calls. *Source:* [FIDL rubric,
"Protocols not objects"](https://fuchsia.dev/docs/development/api/fidl). *Checked by:* review of
the protocol doc. *Not yet checked.*

**protocol-schema-first.** Write down what crosses before what each side does with it: the messages and
their parts first, then the requests. One name and one shape for one idea everywhere; an
important idea gets its own named type even when only a number or a string sits inside.
*Why:* a type written first is a type both sides agree on. *Source:* [FIDL rubric, "Focus on the
types", "Be consistent", "Prefer semantic types"](https://fuchsia.dev/docs/development/api/fidl).
*Checked by:* the protocol doc's order; `design-shared-schema-in-one-file`. *Not yet checked.*

**protocol-bounded-sizes.** Every list and every text in a message has a stated largest size. What can be
larger crosses in parts the receiver asks for, or in one bulk handover. *Why:* a sender must
never flood a receiver, and a check can test a limit. *Source:* [FIDL rubric, "Specify bounds for
vector and string"](https://fuchsia.dev/docs/development/api/fidl). *Checked by:* a lint over
the definitions for an unbounded field. *Not yet checked.*

**protocol-coarse-grained-messages.** Each crossing carries a lot, so crossings are few. A small message is fine
when it crosses rarely. *Why:* each crossing costs a context switch and a serialization.
*Source:* the boundary decision, "large payloads". *Checked by:* `runtime-stated-loop-rate` on the crossing's
loop. *Not yet checked.*

**protocol-asynchronous-messages.** A side sends and carries on. A reply is another message that arrives later, never
a return value the sender waits for. *Why:* a side that waits is a side that hangs. *Source:*
the boundary decision, "async". *Checked by:* review; a test with a slow fake on the far side.
*Not yet checked.*

**protocol-enum-not-boolean.** Where a value has two states today and could have more, use a named set
of states, not true/false. *Why:* a bool cannot gain a third state. *Source:* [FIDL
rubric, "Avoid booleans if more states are
possible"](https://fuchsia.dev/docs/development/api/fidl). *Checked by:* review of the
definitions. *Not yet checked.*

**protocol-one-error-shape.** A protocol has one kind of error, a named set of what can go wrong, sent as a
message like any other, in one shape. *Why:* a receiver handles one shape. *Source:* [FIDL
rubric, "How should I represent errors?"](https://fuchsia.dev/docs/development/api/fidl).
*Checked by:* a lint over the definitions. *Not yet checked.*

**protocol-minimal-shared-state.** Keep as little as possible that both sides must keep in step. A
protocol that needs "first do A, then B, or C fails" should instead hand back something that works
only the right way. *Why:* shared state is where two sides disagree. *Source:* [Mojo
guide, "Simplicity"](https://chromium.googlesource.com/chromium/src/+/HEAD/docs/security/mojo.md).
*Checked by:* review. *Not yet checked.*

**protocol-no-unimplemented-messages.** Do not declare a message no side handles yet: it looks like a promise and no test
can reach it. *Why:* `compatibility-definition-and-code-change-together`. *Source:* [Mojo guide, "Do not define unimplemented
methods"](https://chromium.googlesource.com/chromium/src/+/HEAD/docs/security/mojo.md). *Checked
by:* a test that every declared message has a handler. *Not yet checked.*

**protocol-states-roles-and-trust.** Each protocol says which side sends what, which side answers, and what each side
trusts the other about. For a file: who writes it (one part, DESIGN.md principle 3), who reads
it, and its shape. *Why:* a protocol with no stated trust has every trust. *Source:* [Mojo
guide, "Documentation"](https://chromium.googlesource.com/chromium/src/+/HEAD/docs/security/mojo.md).
*Checked by:* the protocol doc has the section. *Not yet checked.*

**protocol-single-authority.** One side alone decides anything that matters (what to allow, how much,
which one); the other side asks and hears the answer. *Why:* two deciders disagree. *Source:* [Mojo
guide, "Security"](https://chromium.googlesource.com/chromium/src/+/HEAD/docs/security/mojo.md),
generalized. *Checked by:* review. *Not yet checked.*

*Dropped (the owner, Oct 27): P-order,* "messages arrive in the order they were sent". It holds
only where the transport gives it, so as a rule no check could test it: "just drop order then.
it's basically inferred from context."

## 3. Changing a protocol

Sessions make most changes, so a protocol has to survive a change by something that did not
design it.

**compatibility-deprecation-lifecycle.** A part of a protocol (a message, a field, a value) goes through steps: added,
deprecated, removed, deleted. A change is a new step, never an edit in place. Replacing a part
marks the old one replaced and the new one added at the same step. For a file contract: a
missing field means its old default. *Why:* a reader on the old step keeps working. *Source:*
[Fuchsia API evolution guidelines](https://fuchsia.dev/fuchsia-src/development/api/evolution).
*Checked by:* a breaking-change check against the last version (section 5). *Not yet checked.*

**compatibility-definition-and-code-change-together.** A protocol's definition and the code that implements it change in the
same change, never one ahead of the other. *Why:* a definition ahead of its code is a stub
(protocol-no-unimplemented-messages); code ahead of its definition is an undocumented protocol (DESIGN.md, principle
7). *Source:* bandit, rule 7 ("every change to a spec must land with the code change that
implements it"); the owner, Nov 4: "that's actually kind of a big deal to me". *Checked by:*
review; a hook that refuses a commit touching a definition and no implementation is the check
to write. *Not yet checked.*

**compatibility-open-forms-tolerant-reader.** Prefer the open forms (a set of values that can grow, a record that can
gain fields, readers that accept fields they do not know). A closed form only for what never
changes. *Why:* a closed form breaks at the first addition. *Source:* the same, "Designing APIs
that evolve gracefully". *Checked by:* review of the definitions. *Not yet checked.*

**compatibility-no-delete-before-deprecation-ends.** Deleting a part before its deprecation has run its course fails the
compatibility check; a change that needs one is a proposal for the owner. *Why:* a reader still
on the part breaks. *Source:* [FIDL API compatibility
testing](https://fuchsia.dev/fuchsia-src/development/testing/ctf/fidl_api_compatibility_testing).
*Checked by:* the compatibility check. *Not yet checked.*

**compatibility-experimental-mark.** A session can mark a protocol experimental: it changes freely, and the
compatibility check skips it until a session marks it stable. Every protocol starts
experimental; marking one stable is part of maintain. *Why:* a protocol nobody depends on yet
should change cheaply. *Source:* Hennri, a *proposal* the owner has not yet kept or struck.
*Checked by:* the compatibility check reads the mark. *Not yet checked.*

## 4. HTTP and REST

From Jasper's Street Studio (`docs/27`). Two things, kept apart because they are different:

- **REST** is Fielding's set of constraints for a system like the web: client and server apart;
  no session state on the server between requests; answers that say whether a cache may keep them;
  one uniform interface (things identified by addresses, handled through representations, in
  messages that describe themselves, with the next step given as a link); layers the client
  cannot see; code on demand. Richardson's levels are the usual shorthand: level 0, one address
  and commands in the body; level 1, an address per thing; level 2, HTTP's methods and status
  codes used as meant; level 3, links in the answers.
- **HTTP semantics** ([RFC 9110](https://www.rfc-editor.org/rfc/rfc9110)) are what any server on
  the protocol owes, whatever its design.

**REST is a design choice; a server owes HTTP semantics.** A server may choose against most of
REST. It owes HTTP in full.

### What every server owes (the H- rules)

All from RFC 9110 unless a rule names another source; checked by a test per rule against the real
server on a temporary folder (Jasper's Street Studio, `tests/test_server.py`, is the shape).

**http-head-matches-get.** HEAD works wherever GET does and gives the same headers with no body. *Why:* a body
after HEAD corrupts a kept-alive connection, since the client reads the next answer on it from
the wrong bytes.
*Source:* RFC 9110, 9.3.2. *Checked by:* a HEAD then a GET on one connection. *Not yet checked*
in every repo.

**http-get-head-safe.** GET and HEAD change nothing the client asked to change. The server may count or log
what it likes; that is not a violation. *Why:* caches and crawlers send GET freely. *Source:*
RFC 9110, 9.2.1. *Checked by:* a GET on every path, then a read of the state. *Not yet checked.*

**http-put-delete-idempotent.** PUT and DELETE are idempotent, so sending one twice leaves the same state. A
client takes a 404 on DELETE as done. A client never retries a change that is not idempotent (a
POST that makes a new thing) automatically after a lost reply. *Why:* every client retries after
a lost reply. *Source:* RFC 9110, 9.2.2. *Checked by:* each twice, then a read. *Not yet
checked.*

**http-status-codes-meaningful.** The status code means what it says. A known path with the wrong method is 405 with
an `Allow` header, not 404. A body past the cap is 413, and the server never parses the rest
as the next request. Something not ready yet is 503 with `Retry-After`. A bad body or an unknown
action is 400; a bad credential 403; a missing thing 404; a state that cannot take the change
409; a missing capability on the server 501. *Why:* a client acts on the code. *Source:* RFC
9110, 15. *Checked by:* a test per code. *Not yet checked.*

**http-one-error-shape.** Under an API, every error has one shape (JSON, `{"error": "..."}`), the 404 for
an unknown path included. An HTML "Not found" from an API is two shapes. *Why:* `protocol-one-error-shape`.
*Source:* `protocol-one-error-shape`. *Checked by:* a test of the unknown path and the wrong method. *Not yet
checked.*

**http-departs-from-problem-details.** The org's one error shape is `{"error": "..."}` (`http-one-error-shape`), a
departure from RFC 9457's problem details. An API that serves a client the org does not write
uses RFC 9457 and says so in its design doc. *Why:* every client in the org is the org's own and
reads one field; a reviewer who knows the RFC asks, and the written reason answers. *Source:* RFC
9457; the owner, Nov 21. *Checked by:* review. *Not yet checked.*

**http-content-type-and-length.** `Content-Type` and `Content-Length` on every answer. *Why:* a client
that guesses the type guesses wrong. *Source:* RFC 9110, 8.3, 8.6. *Checked by:* a test over
every path. *Not yet checked.*

**http-etag-last-modified.** A file the server sends gets a validator: `ETag` (a weak `W/"<size>-<mtime>"`
from the file's own stat is enough) and `Last-Modified`, and a conditional GET that matches gets
304. `Accept-Ranges: bytes` only once the server honours `Range`, and then 206 for a range.
     *Why:* after the cache runs out every file goes again in full, and a large download cut off
     on a weak link starts again from zero. *Source:* RFC 9110, 8.8, 13, 14. *Checked by:* a
     conditional GET and a range request. *Not yet checked.*

**http-cache-control-per-kind.** Cache headers fit each kind of thing, with `no-store` (or short) for what changes
and a long cache life for what never changes. A changed file gets a new address
(`/picture.jpg?t=<mtime>`), which does what validators would. *Why:* a wrong cache header shows
a stale page or sends every byte twice. *Source:* RFC 9111. *Checked by:* a test per kind of
path. *Not yet checked.*

**http-proxy-passes-validators.** A proxy, a worker or a gateway in front of a store passes the store's
validators, HEAD, and ranges through. A pass-through that copies only `Content-Type` loses them
all. *Why:* the client sees the proxy, not the store. *Source:* RFC 9110, 7.6. *Checked by:* the
same tests through the proxy. *Not yet checked.*

**http-capability-in-fragment-or-header.** A secret that is a capability lives where neither a send nor a log carries it: a
key in the URL's fragment (`/g#<key>`), which a browser never sends, or a token in a header
(`X-Token`) for changes. Never a credential or anything personal in a query string. *Why:* every
proxy on the way logs a query string. *Source:* RFC 9110, 17.9; DESIGN.md, `user-no-identifying-data-kept`.
*Checked by:* a lint over the routes for a secret in a query. *Not yet checked.*

### Choosing how RESTful to be

- **Reads at level 2**: an address per thing, GET, the right status codes, the right cache
  headers. This costs little and every client and cache understands it.
- **Changes may go through one command door** (`POST /api/state {"action": ...}`, a Command
  table behind one token check: level 0 with level 2's status codes) **when the server has one
  client it knows**. Say so and why in the project's DESIGN.md. The uniform interface is for
  clients the server does not know; a server that knows its only one gains nothing from an
  address and a method per action, and spreads its token check over a dozen paths.
- **Mark each command's nature** even behind one door: which are PUTs in spirit (set a state;
  safe to send again), which are DELETEs in spirit, which are commands that are not idempotent
  (and so are never retried).
- **A thing made by a POST** answers with its address (`{"url": ...}`).
- **Not to do** for its own sake: an address and a method per action, links in every answer,
  DELETE with a body. Each is REST by the book; where it costs a rewrite of what holds and gives
  the person nothing, leave it.

### Reviewing a server against these

Measure every claim: `curl -sI`, `curl -s -H 'If-None-Match: ...'`, `curl -s -r 0-9`, a HEAD
then a GET on one connection, the wrong method on a known path. Write each header and status as
measured, with the date; a claim made by reading the code alone says so. Order what to fix by
harm to a person: a corrupted connection first, a download that cannot resume next, the rest for
correctness. Each fix gets a test.

## 5. The kinds of check

This section names the kinds of check for these rules once the spec writes them down. Which
tools a project uses is its own choice; these are the kinds, with examples of each (from Hennri,
none chosen there yet).

| kind | what it does | examples |
|---|---|---|
| lint over the definitions | reads the protocol definitions and flags rules broken; findings name the rule and can carry a fix | [fidl-lint](https://fuchsia.googlesource.com/fuchsia/+show/HEAD/docs/development/languages/fidl/guides/cli.md); [Google's api-linter](https://linter.aip.dev/); [buf lint](https://docs.buf.build/configuration/v1/buf-yaml) |
| breaking change against the last version | compares the definitions to an earlier commit and fails on a break | [buf breaking](https://docs.buf.build/breaking); cargo-semver-checks |
| one suite, every language | test cases written once, run against each side | [GIDL](https://fuchsia.googlesource.com/fuchsia/+/HEAD/tools/fidl/gidl) |
| who may use whom | which modules may import which | [import-linter](https://import-linter.readthedocs.io/en/v2.0/contract_types.html): layers, forbidden, independence |
| the HTTP rules | a test per H- rule against the real server on a temporary folder | `tests/test_server.py` in Jasper's Street Studio |
| an LLM reads the rule | the LLM is the check, or writes the check | below |

**Checks written by an LLM.** Owner, Oct 27: rules "should be in something that an LLM can
understand enough that it can write its own linter. And that we should be developing things at
that level." What exists: Google's AutoCommenter (the LLM is the check, linking each finding to
the written practice; [paper](https://arxiv.org/pdf/2405.13565)); LintCFG, which turns written
standards into linter settings ([paper](https://www.arxiv.org/pdf/2602.07783)); KNighter, which
writes static checkers from bug-fix patches ([paper](https://arxiv.org/pdf/2503.09002)); Autogrep
and SemOpt, which write Semgrep rules from patches. What they share: each runs a written
check against a known bad example and a known good one, and refines or throws away a check that
gives a wrong answer on either.
That is why every rule here asks for a bad and a good example, and a check written by an LLM is
code like any other, checked the same way.

## 6. Secrets and credentials

The first rule of a family the spec did not have, the owner's (Nov 4: "that's probably the one
that I want to see first"). http-capability-in-fragment-or-header, in section 4, says where a secret goes on the wire; a general
rule about where secrets live comes after this one (README.md, "Named, not yet written").
A program never reads a secret from its own command line (`command-line-no-secret-in-an-argument`,
section 7); whether it may hand one to another program as an argument (bandit, rule 8) sits
under that general rule once the spec writes it.

**secret-separate-credentials-test-and-operation.** Testing and maintenance use a credential set wholly separate from
operation's. A key, a token, an account, or a password that a test, a check, a hook, or a
maintenance process holds is never one that operation holds, and the two are not derived from
each other. *Why:* a test or a session can leak or misuse what it holds, and the work that runs
most often, on the cheapest backend, should hold the least. *Source:* the owner, Nov 4
("testing, maintenance, is a completely different credential set than operation"). *Checked by:*
a check that the names and the values of the credentials in test and maintenance configuration
appear nowhere in operation's, and the reverse, *proposal*. *Not yet checked.*

## 7. A command line

A program's command line is a protocol: a person, a script and a session each call it, and each
reads what it prints. The rules restate the Command Line Interface Guidelines
([clig.dev](https://clig.dev/)), Heroku's [style guide for its command-line
tool](https://devcenter.heroku.com/articles/cli-style-guide), the manual of GitHub's [`gh
api`](https://cli.github.com/manual/gh_api), [kubectl's
reference](https://kubernetes.io/docs/reference/kubectl/) and, where the newer guides keep an
older convention, the [GNU Coding Standards, section
4.8](https://www.gnu.org/prep/standards/html_node/Command_002dLine-Interfaces.html) and POSIX's [Utility
Conventions](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap12.html). The
sources are the authority, and each rule links its source. Where the guides for web tools and
the Unix tradition differ, the rules take the guides for web tools (the owner, Dec 12).
[docs/16](docs/16-command-line-guidelines.md) is the study: what each source says, and what the
rules leave out.

**command-line-output-to-stdout-messages-to-stderr.** A command prints its result on standard
output, and everything else on standard error: an error, a warning, a line of progress. *Why:* a caller that pipes or parses the output gets only the output, and a
person still sees the messages. *Source:* [clig.dev, "The Basics"](https://clig.dev/#the-basics)
("Send output to `stdout`", "Send messaging to `stderr`"); [Heroku,
"Stdout/Stderr"](https://devcenter.heroku.com/articles/cli-style-guide#stdout-stderr). *Checked
by:* a test through the binary that reads each stream alone, when the command succeeds and when
it fails. *Not yet checked.*

**command-line-exit-status-says-what-happened.** A command exits 0 when it succeeded and
non-zero when it failed, and its help states each non-zero status it uses and the failure
that status means. A program uses few: one status for each failure a caller would handle
differently. *Why:* a script and a session branch on the status before they read a word.
*Source:* [clig.dev, "The Basics"](https://clig.dev/#the-basics) ("Return zero exit code on
success, non-zero on failure", "Map the non-zero exit codes to the most important failure
modes"). *Checked by:* a test through the binary for each status the help states. *Not yet
checked.*

**command-line-machine-output-is-json.** Output a program reads is JSON. A command that prints
for a person prints the same facts as JSON under `--json`, and a command whose output is
already JSON needs no flag. *Why:* a caller parses JSON with the tool it already
has, and text laid out for a person changes whenever the layout does. *Source:* [clig.dev,
"Output"](https://clig.dev/#output) ("Display output as formatted JSON if `--json` is passed");
[Heroku, "Human-readable output vs machine-readable
output"](https://devcenter.heroku.com/articles/cli-style-guide#human-readable-output-vs-machine-readable-output).
*Checked by:* a test that parses the output of each command as JSON. *Not yet checked.*

**command-line-flags-over-arguments.** A command takes at most one kind of positional argument,
the thing it acts on, and takes everything else as a named flag. *Why:* a flag says what its
value is, a reader of a script need not know the order, and a later version can add a flag without
breaking a call already written. *Source:* [clig.dev, "Arguments and
flags"](https://clig.dev/#arguments-and-flags) ("Prefer flags to args"); [Heroku,
"Flags"](https://devcenter.heroku.com/articles/cli-style-guide#flags) ("Flags are preferred to
args"). *Checked by:* review of the command's usage line. *Not yet checked.*

**command-line-standard-flag-names.** Every flag has a full-length name, and a flag that does
what a standard flag does takes the standard name: `--help`, `--version`, `--json`, `--output`,
`--quiet`, `--force`, `--dry-run`, `--no-input`. A one-letter form is only for a flag used often.
*Why:* a full name reads in a script, and a caller guesses a standard name right the first time.
*Source:* [clig.dev, "Arguments and flags"](https://clig.dev/#arguments-and-flags) ("Have
full-length versions of all flags", "Use standard names for flags, if there is a standard");
[GNU Coding Standards, section
4.8](https://www.gnu.org/prep/standards/html_node/Command_002dLine-Interfaces.html) ("All
programs should support two standard options: '--version' and '--help'").
*Checked by:* review of the help against clig.dev's list. *Not yet checked.*

**command-line-dash-means-standard-input.** Where a flag or an argument names a file to read,
the name `-` means standard input, and where it names a file to write, `-` means standard
output. A command that expects its input on standard input and finds a terminal there prints its
help, then exits. *Why:* one command's output becomes the next one's input with no temporary
file, and a command that waits in silence for typing looks broken. *Source:* [clig.dev,
"Arguments and flags"](https://clig.dev/#arguments-and-flags) ("If input or output is a file,
support `-`") and ["Help"](https://clig.dev/#help); [POSIX.1-2024, Utility Syntax Guidelines,
guideline 13](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap12.html); [`gh
api`, `--input`](https://cli.github.com/manual/gh_api). *Checked by:* a test that pipes the
input in. *Not yet checked.*

**command-line-subcommands-in-one-order.** A program's subcommands follow one order, a verb
alone, or a noun and then a verb, and never a mix; the same flag has the same name and the same
meaning in every subcommand; no two subcommands have names a caller could take for each other.
*Why:* a caller who knows one subcommand can write the next one without the help. *Source:*
[clig.dev, "Subcommands"](https://clig.dev/#subcommands) ("Be consistent across subcommands",
"Don't have ambiguous or similarly-named commands"). *Checked by:* review of the program's help.
*Not yet checked.*

**command-line-no-catch-all-subcommand.** Every action of a program that has subcommands has a
subcommand of its own, and the program never takes a first argument that is no subcommand as the
argument of a default action. A subcommand is never matched by a shorter form of its name, only
by an alias the help states. *Why:* once any word may be an argument, a new subcommand breaks
every call that used that word; clig.dev's example is that the program can never add a
subcommand named `echo`. *Source:* [clig.dev, "Future-proofing"](https://clig.dev/#future-proofing)
("Don't have a catch-all subcommand", "Don't allow arbitrary abbreviations of subcommands").
*Checked by:* a test that the program refuses an unknown first argument with the usage status. *Not yet
checked.*

**command-line-mirrors-the-http-interface.** A command that makes one request to an HTTP
interface takes the request's method as its name, takes the resource as the interface names it,
and prints the reply's body unchanged. With no name given, the command asks for the whole list. The command adds no word of its own
for a thing the interface already names. *Why:* whoever knows the interface knows the command, and the reply's
documentation is the output's. *Source:* [`gh api`](https://cli.github.com/manual/gh_api)
("Makes an authenticated HTTP request to the GitHub API and prints the response"); [kubectl's
reference](https://kubernetes.io/docs/reference/kubectl/) ("If the name is omitted, details for
all resources are displayed"); `doc-controlled-vocabulary`. *Checked by:* a test that compares the command's output with the
reply to the same request. *Not yet checked.*

**command-line-no-prompt-without-a-terminal.** A command asks a question only when its standard
input is a terminal, and every question it can ask has a flag that answers it, so no call needs
a person. With `--no-input` it asks nothing and fails where it would have asked. *Why:* a script
and a session cannot answer a prompt, and the owner does not type
(`accessibility-no-commands-or-files-for-owner`). *Source:* [clig.dev,
"Interactivity"](https://clig.dev/#interactivity) ("Only use prompts or interactive elements if
`stdin` is an interactive terminal"); [Heroku,
"Prompting"](https://devcenter.heroku.com/articles/cli-style-guide#prompting). *Checked by:* a
test that runs each command with standard input closed. *Not yet checked.*

**command-line-no-secret-in-an-argument.** A command never reads a secret from a flag or an
argument. It reads a secret from a file a flag names, from standard input, or from the variable
the settings name (`runtime-config-from-environment`). *Why:* the process list shows an argument
to every user of the machine, and the shell's history keeps it. *Source:* [clig.dev,
"Arguments and flags"](https://clig.dev/#arguments-and-flags) ("Do not read secrets directly
from flags"). clig.dev also asks that no secret come from an environment variable; the spec
departs there, since `runtime-config-from-environment` puts a key's location in one. *Checked
by:* review of the help for a flag that takes a secret. *Not yet checked.*

**command-line-flag-over-variable-over-file.** Where one setting can come from more than one
place, a flag stands over an environment variable, a variable over the project's settings file,
and that file over the user's. A variable's name is uppercase letters, digits and underscores,
and starts with the program's name. *Why:* the place nearest the call is the one the caller
meant, and a caller can always override what a file says for one call. *Source:* [clig.dev,
"Configuration"](https://clig.dev/#configuration) ("Apply configuration parameters in order of
precedence") and ["Environment variables"](https://clig.dev/#environment-variables); [kubectl's
reference](https://kubernetes.io/docs/reference/kubectl/) ("Flags that you specify from the
command line override default values and any corresponding environment variables"). *Checked
by:* a test that sets one setting in two places. *Not yet checked.*

**command-line-help-leads-with-an-example.** A program and each of its subcommands prints its
help for `-h` and for `--help`, whatever else is on the line, and exits 0. The help says in one
line what the command does, shows one or two whole calls first, then each flag, and the statuses
it exits with. *Why:* a person and a session both copy an example before they read a
description. *Source:* [clig.dev, "Help"](https://clig.dev/#help) ("Display help when passed `-h`
or `--help` flags", "Lead with examples"). *Checked by:* a test that asks each subcommand for
`--help`. *Not yet checked.*

**command-line-network-call-has-a-timeout.** A command that asks something over a network gives
up after a stated time, which a flag can change, and when it fails it says where it asked.
*Why:* a command that hangs for ever stops the script or the session that called it, and an
error with no address gives the caller nothing to act on. *Source:* [clig.dev,
"Robustness"](https://clig.dev/#robustness) ("Make things time out"). *Checked by:* a test with
a fake on the far side that never answers. *Not yet checked.*

**command-line-changes-are-additive.** A program's subcommands, flags, variables, exit statuses
and JSON output are an interface, and a change to any of them follows the `compatibility-`
rules: add, do not change; deprecate with a warning before removing. Output laid out for a
person may change freely. *Why:* a script written against a command line breaks without telling
anyone, and a session's step does too. *Source:* [clig.dev,
"Future-proofing"](https://clig.dev/#future-proofing) ("Keep changes additive where you can",
"Changing output for humans is usually OK"). *Checked by:* `compatibility-deprecation-lifecycle`;
a test of the help's text kept beside the code. *Not yet checked.*
