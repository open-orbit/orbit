# ORBIT-ADR-0002. Licensing and publication

Status: Accepted

## Decision

On 2026-12-07 the project owner explicitly approved Apache License 2.0 for
software and SDKs, CC BY 4.0 for specification and documentation, CC0 for
appropriate original examples, and retention of applicable terms for external
materials. The approval applies to the private draft PR.

The [repository license policy](../LICENSE.md) records path scope,
attribution and exceptions. Documentation and machine-readable specification
materials are treated as specification or documentation. Executable validation
tools and build configuration are treated as software.

## Alternatives considered

A single repository license would simplify file classification. Separate
terms support reuse of software, normative text and synthetic examples under
the approved conditions.

## Consequences and open decisions

Include the published terms and check the provenance of contributions.
Keep applicable external notices and permissions. The supplied reference
images require rights verification before redistribution. Public release
and any additional contribution or inbound licensing agreement require
separate decisions.

## Related requirements

See the open development and reuse policy in [VISION.md](../VISION.md) and
the review process in [GOVERNANCE.md](../GOVERNANCE.md).

## Public bootstrap

The project owner subsequently authorized public release of the bootstrap
repository and confirmed permission for the six supplied reference figures
already present in its history. Their general downstream reuse terms remain
separate from the ORBIT project license.
