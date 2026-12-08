# Universal Core

Status: proposed in [RFC 0002](../../rfcs/0002-composed-twin.md). The exchange
shape is `0.2.0-draft.1`. The [accepted staging profile](../profiles/staging-exchange/README.md)
has its own wire contract and version.

## Entities and identity

A twin is an identified view of one or more systems of interest. A snapshot
contains records for a specific `twinId` and `revision`. An entity identifies
one asset or domain concept. Each entity has an absolute `id`, a declared
`kind` and provenance. A physical object, its geometry, a scheduled activity
and a report of its actual state can therefore have separate identifiers.
Keep the same entity ID across snapshots when it represents the same thing.
Scope and permanence of the URI are the publisher's responsibility. Compare
IRIs as exact strings for this draft. An identical display name or native ID
from another source does not establish identity.

| Identity | Scope and purpose |
| --- | --- |
| `twinId` and `revision` | Identify the immutable snapshot. A revision token is opaque and local to the twin. |
| `id` | Identifies a source record, entity or relationship. These IDs are unique within a snapshot, and the twin ID is distinct from record IDs. |
| `system`, source `revision`, `nativeId` | Identify a native record in the originating system. One source record represents each `(system, revision)` pair. Native IDs are case-sensitive and unique within that source revision in an exchange. |

The draft leaves ID minting and cross-authority alias governance to publishers.
Model changes that split or merge an entity require explicit lineage and new
identifiers for the new subjects. A consumer can inspect provenance offline.
The source `uri` identifies the origin, and dereferencing it is outside normal
validation.

## Relationships and provenance

A relationship has a distinct ID, type URI, source and target entity, and
provenance. Direction is source to target. An identical `(type, source,
target)` appears once. `urn:open-orbit:relationship:contains` denotes directed
containment and is acyclic. Multiple parents are permitted in this draft.
`urn:open-orbit:relationship:related-to` records an association without making
identity or symmetry inferences. Other types retain their URIs for consumers
that understand them. Module fields may carry typed links, such as an
activity belonging to its schedule, without duplicating the edge as a
separate Core relationship.

`provenance.source` refers to the originating source record, `nativeId` holds
its identifier, and `derivedFrom` can cite local inputs and source records.
Derivation is acyclic. Record an external artifact in a source record, then
cite that record when validating offline. Claims about origin or observation
quality still need independent evidence. The [semantic projection](../../semantics/README.md)
can represent the declared derivation links as PROV-O statements.

## Time, revision and state

An instant has a known UTC offset. The draft's RFC 3339 subset uses `T`, `Z`
or an explicit offset, seconds 00–59 and up to six fractional digits. A window
has inclusive `start` and exclusive `end`, compared as instants, with
`start < end`. Producers retain the originating schedule and lag basis.
Coordinate epoch, activity calendars, phenomenon time and assertion time are
separate concepts.

`createdAt` records snapshot publication time. `previousRevision` identifies
an earlier revision of the same twin; validation against a single snapshot
checks that the tokens differ. Revision identity and bytes from an emitted
snapshot remain immutable. Publish a new revision when records change.

[State](../modules/state/specification.md) separates planned, observed,
inferred and actual assertions. An actual assertion is a claim about a state
supported by evidence. [Observations](../modules/observations/specification.md)
carry phenomenon and recorded times and may be corrected without replacing the
original evidence. [Simulation results](../modules/simulation/specification.md)
remain tied to a scenario and model. The Execution module records proposals,
decisions and authorization as distinct records. A decision is evidence of a
choice and current authority must still be evaluated by the operating system.

## Contracts

- [Composition and extension rules](../composition.md)
- [Core record definitions](../../schemas/0.2.0-draft.1/core.schema.json)
- [Composed snapshot schema](../../schemas/0.2.0-draft.1/twin.schema.json)
- [Core-only fixture](../../examples/composed-twin/core-only.json)
- [Draft conformance](../../conformance/composed-twin-0.2.0-draft.1.md)
