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
| entry state | the state an arriving record is placed in, chosen by the upstream that sent it and its type |
| guard | a pure predicate: `(record, params, now) → error string or pass` |
| adapter | IO boundary: `apply(effect, params)` |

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

**`LOOM-effects`.** After a successful transition, the engine MUST call the
adapter's `apply()` for each named effect in declaration order.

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

### 2.5 Main loop

**`LOOM-loop`.** One pass MUST: poll upstreams and place each arrived record
(`LOOM-entry`); then, for each record, try the transitions out of its state in
the order they are written and take the first whose guard passes, applying
its effects. If none passes the record stays where it is, which is not an
error. A pass MUST NOT fail because two guards pass for the same record. The
order in which states are written MUST NOT matter; only the order of the
transitions out of one state does. A
pass MUST take at most one transition per record. A loom MUST NOT need any
strategy beyond its table to choose which transitions to try.

**`LOOM-entry`.** A loom MUST declare a default entry state, and MAY map an
upstream, or an upstream and a record type, to another. An arriving record is
placed in its entry state. If the loom already holds a record with the same
identity, the arriving record replaces it.

### 2.6 Weave

**`LOOM-weave-no-orchestrator`.** Looms MUST discover each other through
manifests. No central orchestrator.

**`LOOM-weave-cycle`.** A weave MAY have a cycle: looms MAY consume each
other's records, directly or through others. A loom MUST start, and keep
running, while an upstream cannot be reached.

**`LOOM-weave-reverify`.** Every loom MUST re-verify every record it
receives. No loom MUST trust an upstream's gate.
