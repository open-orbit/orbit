# Module composition and extensions

Status: proposed. This document accompanies the
[Universal Core](core/universal-core.md) and [RFC 0002](../rfcs/0002-composed-twin.md).

A draft snapshot lists module IDs and exact versions in `modules`.
`ORBIT-MOD-CORE` is present even in a Core-only snapshot. Other module records
can appear only if their owning module is declared. `dependentRequired` in the
[snapshot schema](../schemas/0.2.0-draft.1/twin.schema.json) checks each direct
dependency for the implemented subset. Applying that rule to all declared
modules yields the transitive closure. A module may be declared with no
records, and all document-local references still have to resolve to the
specified kinds.

The [module index](modules/index.json) and [registry](../registry/modules.json)
identify all sixteen planned scopes and dependencies. This draft contains the
Core and eight module contracts listed in the schema. IoT, Documents,
Logistics, Cost, Safety, Operations and Sustainability remain catalogued
scopes for future contracts. A profile may later constrain the composition
and add conformance rules for a particular use case. The
[construction execution profile proposal](profiles/construction-execution/README.md)
shows how the draft concepts contribute to one workflow.

| Compose | What the receiver uses |
| --- | --- |
| Core | Scoped sources, asset entities, and typed directed relationships |
| Core, Geometry, Spatial | External geometry and projected site positions |
| Add Scheduling and Execution | Activities, lag basis, workspace slots and constraints |
| Add State, Resources, Observations and Simulation | Capacity, time-scoped evidence and alternative modeled outcomes |

## Extension contract

One entry per absolute `namespace` carries a `version`, `required` flag and
JSON object `payload`. Use a namespace controlled by its publisher. Extensions
carry governed additions and have no authority to redefine a Core or module
field. Their identifiers, handling expectations and payload schema belong to
the extension owner. The draft checker detects duplicate namespaces and
rejects any required extension because it has no registered extension handlers.
A consumer can inspect a valid document with unknown optional extensions and
preserves those values when re-emitting an unchanged document. Core records
and typed module edges resolve entirely within the declared snapshot.

The wire version and module versions are pinned to `0.2.0-draft.1` here. Mixed
versions and implicit upgrade are outside this proposal. Converting a document
from [Staging Exchange 0.1.0](profiles/staging-exchange/README.md) requires an
explicit mapping. Retain its source revision, CRS, link direction and elapsed
basis and report features outside either contract. Keep an agreed version per
exchange rather than interpreting a missing or newer marker automatically.
