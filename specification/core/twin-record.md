# Twin record

Status: Draft for review

A twin record identifies and labels a digital twin. For construction
execution planning, a record could identify the twin for a staging area so
that a future planning document can refer to it consistently.

## Record shape

A record is a JSON object containing these two required members. Additional
members fail validation in this draft.

| Member | Type | Requirement |
| --- | --- | --- |
| `id` | string | At least one character. Treat the value as opaque. |
| `name` | string | At least one character. Use it as the display name. |

The [JSON Schema](../../schemas/twin-record.schema.json) expresses the structural
requirements. The [positive example](../../examples/staging-area.json) shows
a valid record. The [negative example](../../examples/missing-id.json) omits the
required identifier.

Validation checks individual records. Identifier uniqueness and resolution,
versioning, extension points, relationships, geometry, coordinate reference
systems, scheduling and mappings to existing standards are open design topics.
See [the draft model decision record](../../decisions/ORBIT-ADR-0001.md).
