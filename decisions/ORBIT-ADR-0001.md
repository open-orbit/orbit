# ORBIT-ADR-0001. Draft twin record and validation

Status: Proposed

## Context

ORBIT needs a small artifact reviewers can read, edit and validate while
designing interoperability for construction execution planning.

## Proposal

Start with one opaque identifier and one display name. Use JSON Schema Draft
2020-12 to check shape and index one passing and one failing fixture. Reject
unknown members in the prototype so accidental fields are visible during
review. Keep the schema and fixtures alongside the prose while iterating.

## Consequences and open questions

Reviewers can test changes to the record independently of a service or SDK.
A proposal for extensions must revisit the treatment of unknown members.
Identity scope, schema identifiers, versioning, compatibility rules, domain
boundaries and standards mappings require their own decisions.

## Alternatives considered

Start with prose only, or start with a richer domain model. The two-field record
gave reviewers a small shape to check. The newer exchange experiment is tracked
separately and adds linked entities without retiring this fixture.

## Related requirements

See [the requirements registry](../requirements/registry.json) for ORBIT-REQ-0012.

## References

See [the draft record](../specification/core/twin-record.md).
