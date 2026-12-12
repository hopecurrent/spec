# Study, Dec 12, 2026: what the published guides say about a command line

**Reader.** The owner, deciding whether the `command-line-` rules stand; a session that adds a
subcommand to a program in the org. After reading, the reader knows which published guides the
rules restate, what each guide says, where the guides disagree, and what the rules leave out.

**Status.** Applied the same day as version 2026-12-12 (CHANGES.md). Section 7 of PROTOCOLS.md
holds the fifteen rules. The owner asked for the rules to go into the spec, and then for the merge, both on Dec 12, so
the rules stand (README.md, "How the spec changes").

## What the owner asked

The owner, Dec 12, asked a session to search the published guides for a command line, POSIX and
Unix and the modern ones, to find what clarifies, and to add it to the spec. The owner said that
the field understands this well, and that the rules lean toward the guides for modern and web
tools over the Unix tradition. The request came from stol. Four new subcommands there post, get,
patch and delete what a running program holds over HTTP, and a brief had chosen their arguments
with no rule to choose by.

## The sources, and what the session read of each

A session fetched each page on Dec 12, 2026. A quotation in PROTOCOLS.md, section 7, repeats
the page's own sentence as fetched that day.

| source | what the source is | what the session read |
|---|---|---|
| [Command Line Interface Guidelines](https://clig.dev/), by Prasad, Firshman, Tashian, and Parish | the guide the field cites most for a new program; the page shows no date and no version | the whole page |
| [Heroku's style guide for its command-line tool](https://devcenter.heroku.com/articles/cli-style-guide), last updated Jan 31, 2025 | the rules Heroku's own program and its plugins follow | the whole page |
| [`gh api`, in the manual of GitHub's command-line tool](https://cli.github.com/manual/gh_api) | a command that makes one HTTP request and prints the reply | the whole page |
| [POSIX.1-2024, Base Definitions, Utility Conventions](https://pubs.opengroup.org/onlinepubs/9799919799/basedefs/V1_chap12.html), IEEE Std 1003.1-2024 | the Unix tradition, as a standard | guidelines 3, 4, 5, 9, 10, and 13 |
| [FreeBSD, sysexits(3)](https://man.freebsd.org/cgi/man.cgi?query=sysexits), dated May 9, 2024 | the one published list of exit statuses by meaning | the description and four values |
| [Advanced Bash-Scripting Guide, appendix E](https://tldp.org/LDP/abs/html/exitcodes.html) | the exit statuses a shell gives a meaning to | the table |
| [The GNU Coding Standards, section 4.8, on command-line interfaces](https://www.gnu.org/prep/standards/html_node/Command_002dLine-Interfaces.html), last updated Apr 27, 2026 | where long flag names come from | section 4.8, and section 4.5 on interfaces in general |
| [kubectl's reference](https://kubernetes.io/docs/reference/kubectl/) | a verb, then a kind of thing, then a name | the syntax section, from the page's source in the Kubernetes website's repository |
| Jeff Dickey's article on twelve factors for a command-line program | Heroku's author on the same subject | nothing: the page refused the fetch twice, and the session did not go around the refusal. The session read another writer's summary, and no rule cites it |

The session wrote the address after `#` in each link to clig.dev and to Heroku's guide from the
section's heading and did not open it. The test that every link resolves checks only links
inside the spec.

## What the guides agree on

Every guide the session read says the following, and the rules take each without change.

- A result goes to standard output, and messages go to standard error
  (`command-line-output-to-stdout-messages-to-stderr`).
- The exit status equals 0 on success and differs from 0 on failure
  (`command-line-exit-status-says-what-happened`).
- A program that reads the output gets JSON, under `--json` where the usual output suits a
  person (`command-line-machine-output-is-json`).
- The guides prefer flags to positional arguments (`command-line-flags-over-arguments`).
  clig.dev: "It's a bit more typing, but it makes it much clearer what is going on." Heroku
  allows arguments "in cases where there is only 1 argument, or the arguments are obvious and in
  an obvious order", and the rule keeps the first case only.
- A caller can run every command with no prompt (`command-line-no-prompt-without-a-terminal`).
- A flag stands over an environment variable (`command-line-flag-over-variable-over-file`).
  kubectl's reference: "Flags that you specify from the command line override default values
  and any corresponding environment variables."

## Where the modern guides and the Unix tradition differ

The owner chose the modern guides. Each row says what that choice changes.

| question | the Unix tradition | the modern guides | the rule |
|---|---|---|---|
| a flag's name | one letter, in guideline 3 of POSIX | a full-length name for every flag, one letter only for the common ones: clig.dev | `command-line-standard-flag-names` |
| operands | two or more, by position, after the options, in guideline 9 of POSIX | one kind at most, the rest as flags | `command-line-flags-over-arguments` |
| output | lines of text for `grep` and `awk` | JSON for a program | `command-line-machine-output-is-json` |
| exit statuses | a list by meaning, 64 to 78: sysexits | a few, each mapped to a failure the caller handles | `command-line-exit-status-says-what-happened` |
| a default action | usual: `grep pattern file` has no subcommand | a program with subcommands has no catch-all | `command-line-no-catch-all-subcommand` |
| a command over HTTP | `curl`, where the caller writes the method and each header | the method as the verb, and the reply printed unchanged: `gh api` | `command-line-mirrors-the-http-interface` |

The rules keep two conventions of the Unix tradition, since the modern guides keep them.

- `-` means standard input. POSIX says so in guideline 13, and clig.dev and `gh api` follow.
- `--` ends the flags. POSIX says so in guideline 10. Every flag parser in use gives this with
  no rule, and the spec adds none.

Long flag names come from the Unix side. The GNU standards asked for them first: "Please define
long-named options that are equivalent to the single-letter Unix-style options", and "All
programs should support two standard options: '--version' and '--help'." The modern guides
turned the order round: the long name comes first, and the letter becomes optional.

The GNU standards and clig.dev disagree on one point. Section 4.5 of the GNU standards says
"please don't make the behavior of a command-line program depend on the type of output device".
clig.dev asks a program to look for a terminal before a prompt, a color, or an animation. The
rules follow clig.dev for a prompt only (`command-line-no-prompt-without-a-terminal`), and a
command's result stays the same whether a terminal or a pipe reads it.

FreeBSD's page says of sysexits: "This interface has been deprecated and is retained only for
compatibility. Its use is discouraged." For that reason the rule names no list of statuses.

## Where the spec departs from a guide

- **A secret in an environment variable.** clig.dev says "Do not read secrets from environment
  variables", and asks for a credential file, a pipe, or a secret service. The spec's
  `runtime-config-from-environment` puts a key's location in a variable, and a threading in stol
  names the variable that holds its token. `command-line-no-secret-in-an-argument` takes
  clig.dev's rule for a flag and keeps the spec's for a variable. The spec has not yet written
  the general rule about where secrets live (README.md, "Named, not yet written").
- **The order of subcommands.** clig.dev says "Either `noun verb` or `verb noun` ordering works,
  but `noun verb` seems to be more common", and Heroku says "topics are plural nouns and
  commands are verbs". kubectl puts the verb first: `kubectl [command] [TYPE] [NAME] [flags]`, where
  the command "Specifies the operation that you want to perform on one or more resources". The
  rule asks only that one program keep one order, since programs in the org already have verbs
  alone.

## What the rules leave out

A guide says each of these and no rule does, since no program in the org has needed one yet.

- Color, animation, a pager, and tables for a person to read: clig.dev, "Output", and Heroku.
- Confirming a dangerous action. clig.dev sorts danger into mild, moderate and severe, and asks
  for a prompt or `--force` from moderate up, which includes "a remote change like deleting a
  resource". `gh api` deletes with no prompt. A program in the org that deletes says in its
  brief which of the two it does.
- The folder where a program keeps its settings file, which the XDG Base Directory Specification
  names.
- The program's name, and how a person installs and removes the program.
- "Print something to the user in <100ms": clig.dev, "Robustness".

## Questions for the owner

1. RESOLVED. Do the fifteen rules stand? The rules stand: the owner asked a session to add them
   and to merge them, Dec 12. The session should not have asked.
2. RESOLVED. stol breaks `command-line-no-catch-all-subcommand` today: `stol <weave>` serves a
   weave with no subcommand. stol writes no departure, so the spec decides (README.md, "How a
   repo follows the spec"): stol gains a subcommand that serves, and deprecates the bare form
   with a warning first (`compatibility-deprecation-lifecycle`). stol's plan holds the item.
