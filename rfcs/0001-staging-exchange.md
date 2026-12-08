# ORBIT-RFC-0001. Staging Exchange 0.1

Status: Accepted

## Motivation and evidence

The synthetic pilot demonstrated selected preservation across IFC readers and
an MSPDI rewrite. A cross-source profile makes its explicit staging link and
coordinate order testable across independent implementations. See
[the gap assessment](../research/gap-review/README.md).

## Proposed change

Review the [normative profile](../specification/profiles/staging-exchange/README.md)
and [ADR](../decisions/ORBIT-ADR-0009.md) for identity, spatial and schedule
requirements ORBIT-REQ-0001 through ORBIT-REQ-0003, and ORBIT-REQ-0012.

## Alternatives

Compare an IFC-only exchange and an exchange backed by the reviewed
construction ontologies. The draft adds source-scoped identifiers and an
explicit placement-to-activity link. Confirm each added field has a clear
role in the pilot before accepting the profile.

## Compatibility and evidence

Existing draft and experimental documents keep their original profile and
version markers. No conversion is implied. The accepted profile adds the exact `0.1.0` version marker and keeps the
five draft rules. Both versions have dedicated fixtures. The
[verification suite](../conformance/staging-exchange-0.1.0.md) records the
independent producers, validators and surveyed control. The
[external benchmark](../research/external-benchmark.md) records public XER
export evidence separately.

## Review outcome

On 2026-12-07 the project owner authorized adoption of the five existing
rules upon successful independent validation. Both fixture sets and the
cross-tool pilot passed. Adoption is limited to the Staging Exchange profile.
See the [accepted architecture decision](../decisions/ORBIT-ADR-0009.md).
