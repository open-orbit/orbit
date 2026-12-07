# ORBIT-ADR-0007. Modular architecture

Status: Proposed

## Context

Domains have different lifecycles and implementation needs.

## Proposal

Investigate a small shared core and declared module and profile dependencies.

## Alternatives considered

Use a single domain model or independent modules with no core.

## Consequences

Dependency and version rules require review. Avoid enshrining the current dependency graph.

## Related requirements

ORBIT-REQ-0004 in the [requirements registry](../requirements/registry.json).

## References

[Related project documentation](../docs/architecture.md).
