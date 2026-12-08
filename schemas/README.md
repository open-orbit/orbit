# Schema architecture

The [manifest](../orbit.json) binds each specification version to its schema
and positive and negative fixtures. The accepted Staging Exchange 0.1.0
retains its own schema. [The composed-twin draft directory](0.2.0-draft.1)
contains twelve JSON Schema Draft 2020-12 resources:

- `twin.schema.json` checks the snapshot envelope, record union and module
  dependencies and versions.
- `core.schema.json` defines shared types, source scope, provenance, entities,
  relationships, timestamps, intervals and extension envelopes.
- Eight module resources isolate the supported domain definitions.
- `package.schema.json` and `revision-published.schema.json` reuse Core types
  in the package and event contracts.

Register the resources by their absolute `urn:open-orbit:schema:0.2.0-draft.1:*`
`$id` values in a local Draft 2020-12 schema registry. Bundle the referenced
files with implementations and disable external schema retrieval. The
repository fails on duplicate declared schema IDs. Structure defines allowed
members and module versions; the [semantic checker](../tools/composed_twin.py)
handles identity scope, reference kinds, chronological and graph rules which
span records. [Validation instructions](../VALIDATION.md) cover both layers.
