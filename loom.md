# Loom specification

A loom is a mechanical gate: it consumes records, checks them against a
declared set of rules, and produces records that become input for other looms.
Several looms together form a weave — a directed graph with no central
orchestrator. The graph may have cycles.

## 1. Concepts

| term | definition |
|---|---|
| loom | one state machine instance with a transition table |
| weave | a directed graph of looms connected by record type matches |
| record | a typed payload with a state |
| envelope | a record wrapped for transport: id, type, producedBy, producedAt |
| transition | a row in a DFA table: from, event, guard, to, effects. The event is the row's name |
| entry state | a state a record may arrive in; the definition names them and the host binds each source and type to one |
| input | the arriving record, as read for one step by the record it names |
| guard | a pure predicate: `(record, input, params, now) → error string or pass` |
| step | the one call into the engine: `(arrivals, now) → (produced, an answer per arrival, next wake time)` |
| host | what calls `step`, does the IO and keeps the records: a binary, a Worker |
| effect | something a transition asks for, returned from `step` for the host to carry out |

## 2. Requirements

### 2.1 Engine

**`LOOM-walk`.** The `walk()` function MUST scan the DFA table in array
order, matching the first row whose `from` matches the record's state (exact
or `'*'`) and whose `event` matches the given event (exact or `'*'`).

**`LOOM-guard`.** A guard MUST be a pure function returning `Option<String>`.
`None` means pass; `Some(reason)` means an error. A transition with no guard
MUST always pass.

**`LOOM-guard-all`.** The `all(...guards)` combinator MUST pass only when
every guard passes, short-circuiting on the first error.

**`LOOM-guard-any`.** The `any(...guards)` combinator MUST pass when at least
one guard passes.

**`LOOM-guard-not`.** The `not(guard)` combinator MUST invert: pass becomes
an error, an error becomes pass.

**`LOOM-effects`.** A transition MAY name effects. The engine MUST NOT
perform an effect that reaches outside the loom; it MUST return it from `step`
as something produced, in declaration order, for the host to carry out.

### 2.2 Envelope

**`LOOM-envelope-fields`.** Every envelope MUST carry: `id`, `type`,
`schemaVersion`, `producedBy`, `producedAt`, `dependsOn`, `record`.

**`LOOM-envelope-poll`.** A loom MUST serve envelopes of a given type
produced after a given timestamp, computed from domain records.

### 2.3 Manifest

**`LOOM-manifest`.** Every loom MUST serve its manifest at
`/.well-known/loom.json` with: `name`, `id`, `consumes`, `produces`, `gate`,
`endpoint`.

### 2.4 HTTP

**`LOOM-http-manifest`.** `GET /.well-known/loom.json` MUST return the
manifest.

**`LOOM-http-poll`.** `GET /records/:type?since=<ts>` MUST return envelopes
produced after the timestamp.

**`LOOM-http-submit`.** `POST /records` MUST ingest an envelope. Duplicate
IDs MUST be idempotent.

### 2.5 Step

**`LOOM-step`.** The engine MUST offer one call, `step`: given the records
that arrived and the time now, it returns the records produced, an answer for
each arrival, and the time at which it next needs to be called. The engine
MUST NOT do IO and MUST NOT read a clock: polling upstreams, serving
requests, keeping time and storing records belong to the host
(`LOOM-host`).

**`LOOM-step-record`.** For one record, a step MUST depend only on the record,
the time it entered its state, the arrival about it if there is one, and the
time now. It MUST NOT depend on any other record. The engine MAY ask the
store for only two things: the record an arrival is about, and the records
whose wake time has passed.

**`LOOM-ladder`.** For each record it moves, a step MUST try the transitions
out of the record's state in the order they are written and take the first
whose guard passes. If none passes the record stays where it is, which is not
an error. A step MUST NOT fail because two guards pass for the same record.
The order in which states are written MUST NOT matter; only the order of the
transitions out of one state does. A step MUST take at most one transition
per record. A loom MUST NOT need any strategy beyond its table to choose which
transitions to try.

**`LOOM-timeout`.** A transition MAY be conditioned on how long the record has
been in its state. The engine MUST record the time a record entered its
state, and MUST include in the next wake time the earliest moment such a
transition can open. A state MAY have no such transition; a record MAY stay
in a state indefinitely. The engine MUST NOT treat any state differently
because of its name.

**`LOOM-arrival`.** An arrival MUST carry an identity. An arrival whose
identity is already held MUST change nothing: no step is taken and it is
shown to no record. A record is never changed by a later arrival of the same
identity.

**`LOOM-entry`.** A definition MUST name the states a record may arrive in.
The host MUST bind each source of records, and each record type from it, to
one of them. A definition MUST NOT name an upstream. A record from a source
with no binding MUST be refused. An arriving record is held under its own
identity in the state bound for it.

**`LOOM-input`.** A record MAY name one existing record; naming something a
record produced names that record. When a record arrives, the engine MUST try
its own ways out, and, if the record it names is held, MUST try that record's
ways out once with the arriving record as the input. A guard MAY read the
input. The engine MUST NOT copy any part of one record onto another, MUST NOT
replace a held record, and MUST NOT keep anything about an input on the
record it was shown to.

### 2.6 Host

**`LOOM-host`.** A host calls `step` when a record arrives and when the wake
time it was last given passes, and stores what `step` returns. A host MUST
NOT hold loom logic: it MUST NOT choose transitions, evaluate guards or name
states. A host MAY call `step` more often than needed, and MAY lose a call;
neither changes where records end up. After a crash a host MUST be able to
resume from its store alone.

**`LOOM-writer`.** At any moment at most one `step` MUST be writing a given
record. A loom MAY run in more than one place provided that holds.

### 2.7 Weave

**`LOOM-weave-no-orchestrator`.** Looms MUST discover each other through
manifests. No central orchestrator.

**`LOOM-weave-cycle`.** A weave MAY have a cycle: looms MAY consume each
other's records, directly or through others. A loom MUST start, and keep
running, while an upstream cannot be reached.

**`LOOM-weave-reverify`.** Every loom MUST re-verify every record it
receives. No loom MUST trust an upstream's gate.
