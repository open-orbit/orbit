# Proposed architecture

| Layer | Responsibility |
| --- | --- |
| Existing sources | BIM, CAD, GIS, schedules, equipment, observations, source documents and common data environments |
| Adapters | Translate source records and preserve identifiers, versions and provenance |
| [Universal Core](../specification/core/universal-core.md) | Scoped identity, typed entities and relationships, effective and recorded times, provenance and immutable snapshot revisions |
| [Modules and profiles](../specification/composition.md) | Versioned domain records, explicit dependencies, scoped deployment profiles and controlled extensions |
| [Exchange](../specification/exchange/README.md) | Structural and semantic checks, portable packages, immutable reads and revision notifications |
| Consumers | Construction planning, production control, linked-data inspection and independently implemented tools |

A construction object can have separate geometry and geographic position
records. An activity can refer to a schedule and a workspace through its work
package. Resource availability, observations and simulated outcomes retain
their own timelines and evidence. State assertions keep plans, field evidence
and derived claims distinguishable. Proposed actions, review decisions and
permission records remain explicit. The [combined example](../examples/composed-twin/staging-site.json)
shows these records with model, schedule, inspection and planning sources.

The [module registry](../registry/modules.json) separates priority from
maturity. The [draft schema](../schemas/0.2.0-draft.1/twin.schema.json)
implements a proposed subset for conformance development. The
[accepted Staging Exchange profile](../specification/profiles/staging-exchange/README.md)
retains its narrower published scope. See [RFC 0002](../rfcs/0002-composed-twin.md)
for the proposed wider contract and open decisions.

## Architecture figures

![Hierarchical view of ORBIT module dependencies, with Core at the top](figures/orbit-module-architecture.svg)

See the [figure index](figures/README.md) for composition, activity semantics
and portable package illustrations.
