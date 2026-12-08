# ORBIT-ADR-0010. Hybrid organization architecture

Status: Accepted

## Decision

Keep Core and all information modules in the canonical specification
repository. Establish separate repositories for the organization profile
and standards evidence. Create additional implementation repositories as
their work begins. The project owner directed this structure during the
public bootstrap.

## Consequences

The [ecosystem manifest](../ecosystem.json) tracks proposed and established
repositories. Individual domain modules retain one coordinated specification
release. ORBIT pins a copy of registry evidence for offline and reproducible
validation. Registry changes do not redefine the specification. See the
[organization architecture](../docs/organization.md) for versioning and review.

## Alternatives considered

A single repository kept the original bootstrap simple. Separating research
evidence allows it to evolve independently. Separate repositories for each
domain module would increase context and version fragmentation.

## Related requirements

ORBIT-REQ-0012 in the [requirements registry](../requirements/registry.json).
