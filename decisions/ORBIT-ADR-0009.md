# ORBIT-ADR-0009. Staging Exchange 0.1.0

Status: Accepted

## Context

The synthetic staging-area experiment demonstrated selected IFC, MSPDI and
horizontal GIS behaviors. Independent exchanges need explicit terms for
identity scope, coordinate order and precedence.

## Decision

Ratify Staging Exchange 0.1.0 with the same five semantic rules tested in
draft.1. The project owner approved the profile on 2026-12-07 conditional on
independent checks. Two producers built equivalent documents and both
validators passed. Retain separate historical validation paths for draft and
experimental documents.

## Alternatives considered

Define a universal model and broad profile first, or use one source format as
the entire exchange. The narrow profile lets reviewers test a bounded
cross-source workflow before selecting wider architecture.

## Consequences

Review changes to the schema, normative clauses and fixtures together.
Production positional conformance remains deployment-specific. The
[verification suite](../conformance/staging-exchange-0.1.0.md) records the
interchange evidence and its scope.
Existing record and experimental exchange inputs retain their validation paths.

## Related requirements

ORBIT-REQ-0001, ORBIT-REQ-0002, ORBIT-REQ-0003 and ORBIT-REQ-0012 in the
[requirements registry](../requirements/registry.json).

## References

[Staging Exchange 0.1](../specification/profiles/staging-exchange/README.md),
[Gap assessment](../research/gap-review/README.md).
