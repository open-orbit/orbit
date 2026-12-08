# ORBIT-RFC-0001. Staging Exchange 0.1

Status: Under review

## Motivation and evidence

The synthetic pilot demonstrated selected preservation across IFC readers and
an MSPDI rewrite. A cross-source profile makes its explicit staging link and
coordinate order testable across independent implementations. See
[the gap assessment](../research/gap-review/README.md).

## Proposed change

Review the [normative draft](../specification/profiles/staging-exchange/README.md)
and [ADR](../decisions/ORBIT-ADR-0009.md) for identity, spatial and schedule
requirements ORBIT-REQ-0001 through ORBIT-REQ-0003, and ORBIT-REQ-0012.

## Alternatives

Compare an IFC-only exchange and an exchange backed by the reviewed
construction ontologies. The draft adds source-scoped identifiers and an
explicit placement-to-activity link. Confirm each added field has a clear
role in the pilot before accepting the profile.

## Compatibility and evidence

Existing draft and experimental documents keep their original profile and
version markers. No conversion is implied. The first draft has a schema,
semantic validator and positive and negative fixtures. Independent producers
and consumers, a surveyed control and real export evidence remain open.

## Review outcome

Pending recorded maintainer approval.
