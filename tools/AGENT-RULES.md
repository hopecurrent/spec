# Running slow commands

Paste this into a task file, or reference it from one.

## Never background, never sleep

Do not end a command with `&`, do not `nohup`, and do not follow one with
`sleep N; grep`. A sleep produces nothing and the loop cannot start until it
ends. Measured across the last seven sessions: 281 background-and-poll
commands, 921 minutes of `sleep`.

If a command is slow, run it in the foreground with a timeout that fits it:

```sh
tools/run-long.sh /tmp/<name>.log <command...>
```

It prints `EXIT`, `elapsed`, the log path, and the last 40 lines. One wait
instead of ten.

**Sizing the timeout.** Do not guess. If you do not know how long a command
takes, run it once with `timeout: 1800`. Read `elapsed`. Use that number from
then on, plus a margin.

## Two tiers, and do not mix them

**Inner loop — seconds.** After an edit, answer "does this compile, does this
crate's test pass":

```sh
cargo check -p <the crate you touched>
cargo nextest run -p <the crate you touched>
```

Scoped to the crate. Never `--workspace`, never `--all`, never `cargo fmt --all`.

A worktree builds into its own `target/`. Never share a target dir between
worktrees: cargo's fingerprint database is keyed by package, not by tree, so a
shared dir can call one tree's build fresh against another's source — a stale
artifact, or two writers on one. Warmth across worktrees comes from sccache,
which keys on content and already runs on every build: a crate compiled in one
worktree hits in another, so only the workspace's own crates recompile. The
first build in a worktree is cold; the dependencies are not.

**Pre-merge — minutes, once, in its own lane.** The full bar:

```sh
tools/run-long.sh /tmp/check.log cargo xtask check
```

This runs lint, every test, coverage, and the mutation check. On a large
repository it is ten to twenty minutes. It is not an inner-loop command. Do not
run it to answer "did my edit work".

**Per branch — `cargo xtask check --fast`.** It runs lint and every test and
skips coverage and mutation. A work branch merges on this. The full check is a
separate scheduled run, not part of the batch.

## Answer in a third

Owners read for the claim, the evidence, and the price. Default to one third the
length you first write, and one tenth when the question was short. No preamble,
no restating the question, no summary of what you did, no closing offer unless
the next move is genuinely open. If a report needs four sections to be true, cut
it to the one section that changed the decision.

## Cheap habits that compound

- `cargo check` before `cargo build` — you rarely need a linked binary.
- Touch one crate, check one crate.
- `git add <paths>`, never `git add -A`. On a big tree `-A` walks everything:
  28 s a call in the last measurement.
- `rustfmt <file>`, never `cargo fmt --all` — 38 s a call, 65 calls.
- Search with `rg`, not `find`/`grep -r`. The `.ignore` at the root already
  skips `target/`, `node_modules/` and `.git/`.
