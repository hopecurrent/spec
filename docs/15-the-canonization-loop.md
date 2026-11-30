# Report, Nov 30, 2026: the canonization loop, the proof bar, and the tasks to get there

**Status.** Proposal. This records a conversation and a proposed process. It changes no rule and
no code.

**Reader.** The owner, deciding the bar; a session that writes a task or a check; a worker that
must prove a change; a reviewer who must reproduce the evidence.

## What the owner asked

The owner asked for a process that makes a proof bar the normal bar for new code, starting now but
not finishing today, and for tasks to bring the existing code up to it.

The conversation started from a dispatch model and a broker's role. It ended at a smaller and
clearer model:

> A broker hands out custody for producing candidates. A canonizer makes one candidate canonical
> at the target's expected version, after a gate. The proof bar is the evidence that the custody
> and canonization rules hold.

## The loop

```text
intent ──spin──▶ thread ──offer/claim──▶ runner ──candidate──▶ gate ──canonize──▶ canon
```

- **fiber**: an issue, request, email, or idea. It is not ready to work.
- **thread**: one spun task: target, base, input, scope, acceptance.
- **runner**: a sandbox, an agent, a person, or an external service.
- **candidate**: what the runner produces.
- **gate**: the procedure that decides whether a candidate is admissible.
- **canon**: the current authoritative state of the target.
- **canonize**: apply a candidate to the canon at the expected version, after the gate.

Production can be parallel. Canonization is serial per target.

The feedback points are:

| feedback | signal | decision |
|---|---|---|
| intent | the issue or request changes | respin, supersede, cancel |
| value | expected add is too low | do not enqueue or claim |
| budget | estimate exceeded | stop, park, ask |
| liveness | no heartbeat | expire, reassign, escalate |
| runner | question, refusal, blocked | wait, respin, fail |
| gate | checks fail | fix, retest, reject |
| evidence | weak or missing | reject, require more |
| canon | target moved or conflict | rebase, reapply, retest |
| owner | “I do not want this” | reject or supersede; keep the record |
| cost | actual vs estimate | update the next decision |

## What this asks of a broker

A broker needs a job with an opaque target, base, input, runner, and gate; a result that names a
candidate and a fence; offers and claims; cancel and supersede; a target lock and version separate
from the job fence; an append-only canonization record; and a wait that is a durable request, not a
lease.

The repo, branch, and land model is one git-shaped adapter. A registry, offers, claims,
assignments, and waits is another case. The broker is neither.

## The proof bar

A change meets the bar when a fresh session, with the code, can reproduce the evidence that the
change holds.

The stack is Rust and Node only. No Java.

| layer | tool | language | what it proves | what it does not prove |
|---|---|---|---|---|
| protocol model | Stateright | Rust | safety invariants over interleavings | liveness, unbounded state, the TypeScript code |
| Rust functions | Kani | Rust | assertions, panics, overflow, some undefined behaviour within bounds | the protocol, the TypeScript code |
| undefined behaviour | Miri | Rust | undefined behaviour in the exercised paths | protocol invariants, completeness |
| TypeScript store | fast-check | Node | properties over generated inputs | concurrency, the Rust core |
| test quality | cargo-mutants | Rust | the Rust tests notice changed code | protocol design, TypeScript |
| test quality | StrykerJS | Node | the TypeScript tests notice changed code | protocol design, Rust |
| deep proof | Coq or Lean | OCaml or Lean | unbounded theorems about a model or extracted code | the TypeScript implementation by itself |

Coq and Lean are deferred. They earn their place when a bug would lose money or legal standing and
bounded checking cannot reach it, when a customer or regulator asks for a machine-checked proof, or
when the core is small enough to extract or verify as a kernel. Before them, Verus, Creusot, or
Prusti can prove contracts on the Rust core.

### What bounded checking reaches

Bounded checking reaches every state and interleaving inside the bound: two claims for one job, a
stale result after one reap, a heartbeat at `until`, an expired offer accepted, a target moving
between test and apply.

It does not reach one more worker, one more attempt, one more version, an unbounded counter, a
longer time sequence, or the TypeScript store. The honest claim is:

> No bug of this shape, within these limits.

Not “never.”

## What is reproducible

| item | anyone with the code? | why |
|---|---|---|
| model | yes | it is in the repository |
| bounded configuration | yes | bounds, seeds, and parameters are committed |
| proof obligations or model-check output | mostly | rerun the pinned tools; store digests and logs |
| implementation mapping | only if written | code does not say which model action maps to which function |
| tests and mutation results | mostly | same toolchain, seeds, and timeouts |
| production controls and records | no | runtime artifacts and human actions |
| independent reviewer | no | independence is social and legal |

The strongest technical claim is a reproduction bundle: model, configuration, mapping, one command,
pinned tool versions, and expected output digests. The operational evidence is auditable, not
reproducible. The legal evidence is attested.

## The bar for new code

A change that holds money, legal standing, or custody of work must carry:

1. the property it must hold, in plain words;
2. the model or code contract that holds it;
3. the tool, version, bound, and seed;
4. the implementation mapping;
5. the reproduction command;
6. what it does not cover;
7. a reviewer who can run it.

The check is not “the tests pass.” The check is “a fresh session can reproduce the evidence.”

This is not a rule yet. The proposal is to pilot it on the custody protocol and on a dispatch
registry before it becomes a gate.

## Tasks to bring the existing code up

These are proposed tasks. They are not in a queue yet.

| task | first evidence |
|---|---|
| model the custody protocol | Stateright: one lease, fence monotonic, expiry inclusive, stale write refused, attempts capped |
| map the model to the TypeScript store | fast-check properties and a model-action to store-method table |
| prove the small Rust functions | Kani: `next_fence`, `expired`, `fence_ok`, `pick`, `reapable`, `next_step` |
| model offers and claims | Stateright: many offers, one claim, loser is refused, expired offer changes nothing |
| model canonization | Stateright or TLA+ model: one canonizer per target, apply at the expected version, tested state equals canonized state |
| record evidence | append-only canonization record with digest and tested version |
| model registry and matching | a model of capabilities, needs, and offers |
| map dispatch to the service | conformance tests from the model to the service |
| record waits | a durable request with expiry and escalation |
| write the reproduction bundle | one command and a manifest for every later proof |
| pilot and review | one independent reviewer runs the bundle on the custody protocol |

## What is not done

- No rule is changed.
- No task is queued.
- No model is written.
- No reviewer is named.
- The pilot and the merge gate are not chosen.

## Questions for the owner

1. Which is the pilot: the custody protocol, or a dispatch registry?
2. Is the evidence bundle required for every new change, or only for money, legal standing, and
   custody?
3. Who is the independent reviewer for the pilot?
4. Where does the evidence live, and for how long?
5. Which existing part is first after the pilot?
