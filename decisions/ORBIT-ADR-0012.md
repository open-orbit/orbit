# ORBIT-ADR-0012. Explicit module composition and extension boundary

Status: Proposed

## Context

Consumers need to discover the versions and capabilities a snapshot expects.
Construction exchanges vary in geometry, execution, evidence and simulation
scope. Adopters may require domain-specific data without redefining shared
records.

## Proposal

Require exact known module versions and dependencies with typed document-local
references. Use a separately identified optional or required extension payload
and reject unsupported required extensions. Provide a derived JSON-LD view, a
read-only revision retrieval contract and a manifest-based portable directory
experiment. Use the [composition rules](../specification/composition.md) and
[exchange contracts](../specification/exchange/README.md) for review.

## Alternatives and consequences

A monolithic schema simplifies package selection, with larger contracts for
small exchanges. Free-form extension fields reduce coordination initially and
make validation and preservation harder. Exact module version matching limits
draft ambiguity. Cross-version compositions and independent verification still
need design and evidence. See [RFC 0002](../rfcs/0002-composed-twin.md).
