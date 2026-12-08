# ORBIT-ADR-0011. Source-scoped identity and time-stamped assertions

Status: Proposed

## Context

Phase 2 separates site identity, schedule origin and evidence available at a
cutoff. A shared identifier between BIM and a scheduler would discard the
source scope. Overwriting an observation would erase what a planner knew
before a later correction.

## Proposal

Use a stable entity URI and a separate source system, revision and native
identifier. Use immutable twin snapshots and explicit links to provenance.
Keep both effective or phenomenon time and recorded time where they differ.
A superseding record leaves the prior record inspectable. See the
[Universal Core](../specification/core/universal-core.md).

## Alternatives and consequences

A single identifier namespace simplifies lookup but needs central allocation.
Latest-state-only documents are smaller but cannot reconstruct earlier
knowledge. Split and merged records, URI governance, and conflict resolution
remain review questions. This proposal addresses ORBIT-REQ-0001, 0002, 0007,
0008, 0012, 0019 and 0020 in the [requirements registry](../requirements/registry.json).
