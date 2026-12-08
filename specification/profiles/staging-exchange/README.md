# Staging Exchange 0.1.0

Status: Accepted on 2026-12-07. Conformance claims identify the exact profile
version. The five rules retain the substance of [draft.1](draft-1.md).

## Scope

Exchange a staging asset's projected position, source revision, linked schedule
activity and finish-to-start precedence. This profile addresses a subset of
ORBIT-REQ-0001, ORBIT-REQ-0002, ORBIT-REQ-0003 and ORBIT-REQ-0012. It draws on the
[staging-area pilot](../../../research/staging-area-pilot.md). A normative
Universal Core, calendar rules, observations, resources, and production
conformance remain separate work.

## Normative clauses

**ORBIT-STG-001. Document contract.** A conforming document MUST satisfy the
[Staging Exchange JSON Schema](../../../schemas/staging-exchange-0.1.0.schema.json)
and carry the profile marker `ORBIT-PROFILE-STAGING` and version
`0.1.0`. JSON objects MUST have unique member names.
[MUST follows BCP 14](https://www.rfc-editor.org/rfc/rfc8174.html).

**ORBIT-STG-002. Identity and provenance.** Source IDs MUST be unique within the
source list. Asset IDs and activity IDs MUST be unique within their respective
lists. Each asset MUST refer to a model source and each activity MUST refer
to a schedule source. Within each object list, the pair of source ID and
native ID MUST uniquely identify a record. Native IDs are case-sensitive,
opaque strings. Source records carry the originating system, revision label
and an absolute URI. Source URIs are identifiers and provenance references.
A consumer can validate the document without retrieving them.

**ORBIT-STG-003. Position.** Asset positions MUST carry a declared horizontal
projected EPSG CRS code and the ordered pair `[easting, northing]` of finite values in metres.
The producer MUST perform any required local-to-map transformation before
exchange and preserve the originating model revision. A CRS code is an explicit
assertion by the producer. The schema checks its syntax. A positional
conformance claim additionally requires verifying the CRS definition and
checking positions against an independently established control point with a
stated tolerance. Height, coordinate epoch and transformation history are
outside this profile.

**ORBIT-STG-004. Staging links.** Each asset-to-activity pair MUST resolve to
one asset and one activity in the same document. The asset is the place used
by the linked activity. Each pair MUST occur at most once.

**ORBIT-STG-005. Precedence.** Each precedence pair MUST resolve to a
predecessor and successor from the same schedule source. Each ordered pair
MUST occur at most once. Precedence MUST be acyclic. The sole relation in
this profile is finish-to-start, with integer elapsed lag minutes greater than
or equal to zero. Elapsed lag is clock time. Producers MUST reject or report
a mapping loss before emitting an input calendar-based lag as elapsed minutes
unless the converted meaning is supported by the source and explicitly
confirmed. Cross-project predecessors, working calendars and date recalculation
are outside this profile.

## Conformance

A producer claiming **structural conformance** emits documents that meet the
schema and machine-checkable clauses. A consumer claiming structural
conformance accepts valid fixtures, rejects invalid fixtures, and preserves
reference scope, coordinate order and precedence direction in its output.
A conforming claim states the profile and exact version, tested implementation
version, fixture suite and any separately tested positional claims. The example
asserts a synthetic CRS and the tests do not certify field accuracy.

Run `python tools/check.py` or inspect a single case using the
[validator instructions](../../../VALIDATION.md). The [versioned conformance suite](../../../conformance/staging-exchange-0.1.0.md)
records the independent checks. See the [decision](../../../decisions/ORBIT-ADR-0009.md)
and [approved RFC](../../../rfcs/0001-staging-exchange.md).
