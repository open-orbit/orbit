# Organization architecture

The [ecosystem manifest](../ecosystem.json) records the repositories, scope,
priority, dependency direction and agent entry points. Each domain module
lives in the canonical spec repository. The [module manifest index](../specification/modules/index.json)
locates each module and links to its centralized schemas and requirements.

The initial P0 setup consists of the organization profile, the ORBIT
specification and the independent standards registry. See the [reference
implementation guide](reference-implementations.md) for downstream repositories
with code and verified artifact versions.

## Source ownership and versions

The canonical ORBIT repository owns specification prose, terminology, schemas,
profiles and conformance. The standards registry owns research evidence.
ORBIT keeps a [pinned offline snapshot](../registry/snapshot.json) to preserve
identifiers and reproducible checks. Changes to evidence do not amend normative
rules.

Releases coordinate the specification version across modules. Planned
implementations must declare the version or range they support and use
versioned release references or immutable commit identifiers. A downstream
validator can report conformance against a named fixture suite.
A coordinated compatibility matrix should record each implementation release,
supported specification versions, fixture suite and verified outcomes.

Run `python tools/check.py` in this repository to check schemas, references,
module and repository dependencies, and the versioned evidence snapshot. Review
changes to normative semantics and compatibility through the existing RFC
and ADR process. The specification has no dependency on an SDK or API.

## Repository map

![Repository map showing the canonical specification, independent standards registry and planned downstream repositories](figures/orbit-repository-overview.svg)
