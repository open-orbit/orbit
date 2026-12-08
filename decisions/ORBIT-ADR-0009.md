# ORBIT-ADR-0009. Staging Exchange normative draft

Status: Proposed

## Context

The synthetic staging-area experiment demonstrated selected IFC, MSPDI and
horizontal GIS behaviors. Independent exchanges need explicit terms for
identity scope, coordinate order and precedence.

## Proposal

Draft a narrow Staging Exchange profile with machine-checked identity,
provenance, position syntax and precedence rules. Keep the original
experimental exchange as a separate compatibility fixture.

## Alternatives considered

Define a universal model and broad profile first, or use one source format as
the entire exchange. The narrow profile lets reviewers test a bounded
cross-source workflow before selecting wider architecture.

## Consequences

Review changes to the schema, normative clauses and fixtures together.
Verified positions and tool-to-tool conformance require additional evidence.
Existing record and experimental exchange inputs retain their validation paths.

## Related requirements

ORBIT-REQ-0001, ORBIT-REQ-0002, ORBIT-REQ-0003 and ORBIT-REQ-0012 in the
[requirements registry](../requirements/registry.json).

## References

[Staging Exchange 0.1](../specification/profiles/staging-exchange/README.md),
[Gap assessment](../research/gap-review/README.md).
