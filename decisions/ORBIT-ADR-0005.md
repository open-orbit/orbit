# ORBIT-ADR-0005. Monorepository bootstrap

Status: Proposed

## Context

The initial specifications, registries and checks change together.

## Proposal

Keep foundation artifacts in one repository during bootstrap.

## Alternatives considered

Split specification, registry and tools into separate repositories.

## Consequences

One pull request can show compatible edits. Revisit boundaries when ownership or release needs diverge.

## Related requirements

ORBIT-REQ-0012 in the [requirements registry](../requirements/registry.json).

## References

[Related project documentation](../orbit.json).
