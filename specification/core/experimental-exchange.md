# Experimental twin exchange

Status is experimental. The version marker `0.0.1-experimental` names this
prototype shape. It does not indicate a release of ORBIT or a final Core design.

An exchange has twin metadata, a specification version, typed entities, typed
relationships with source and target entity IDs, and references connecting
entities to external files. IDs and type labels are opaque strings within this
example. The repository validator also checks entity ID uniqueness within the
document and resolves relationship endpoints and representation owners locally.
External file locations are illustrative and are never fetched during validation.

The [schema](../../schemas/experimental-twin.schema.json) defines the structural
checks. [Valid](../../examples/experimental-staging-area.json),
[structurally invalid](../../examples/experimental-missing-version.json), and
[unresolved entity](../../examples/experimental-unresolved-entity.json) examples
capture the current behavior. The [original draft record](twin-record.md) is
retained separately. How to evolve versions, identify types and establish
global identity remains open.
