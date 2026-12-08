# Staging-area interoperability pilot

Status: Synthetic trial executed

A site planner wants to locate a staging area and connect its model element to
a scheduled delivery activity. Scope covers IFC and geospatial integration,
asset-to-activity links and schedule import (ORBIT-UC-0001 through ORBIT-UC-0003).
The [coverage matrix](coverage.json) records source-level assessments for their
corresponding requirements. [Conformance planning](../conformance/traceability.json)
tracks the future implementation checks.

## Stakeholders and competency questions

| Stakeholder | Question | Acceptance evidence |
| --- | --- | --- |
| BIM coordinator | Which source model, revision and element identify the staging area? | Two readers recover the same source identifiers. A revised model is distinguishable from the baseline. |
| Survey or GIS lead | What map CRS, units and transform locate the staging area? | Both readers report the declared frame, axis order and units. A surveyed control point agrees within the fixture's stated tolerance. |
| Scheduler | Which activity uses the staging area, and which predecessor and calendar apply? | Both readers recover the same project-scoped activity IDs, edge direction, relationship type, lag and calendar exceptions. |
| Superintendent | Can an agent cite the sources and flag a missing or ambiguous link? | Both readers report a missing link explicitly. The agent cites the source revision for each resolved link. |

Proposed information requirements are source-scoped identifiers, a coordinate
operation with declared units, a calendar and dependency representation, and
source revision references. Proposed functional requirements are importing,
linking and reporting unresolved or lossy mappings. Proposed nonfunctional
requirements are reproducible results and auditable provenance across the two readers.

## Test design

1. Prepare a synthetic IFC model, one known control point and a small schedule
   with one precedence edge and one calendar exception. Pin the source editions
   and tool versions.
2. Use two independent readers. Compare an IFC-only exchange, where the selected
   tools support it, with an explicit IFC and schedule crosswalk. Record any
   undocumented or manually recreated assumptions.
3. Measure recovered identifiers, link cardinality, residual distance at the control
   point, and preserved precedence/calendar fields. Repeat with a duplicate
   activity ID in a second project and a missing spatial transform. Report
   unresolved fields, mapping effort and differences between the tools.
4. Record which losses come from source formats, selected views, tool behavior,
   or the exchange design. One scenario cannot establish adoption or validate the
   overall research hypothesis.

The [executed trial and results](staging-area-results.md) use synthetic IFC and
MSPDI fixtures. The 1 mm threshold is a numerical fixture tolerance. Field
validation requires a separate tolerance agreed with a survey lead.

## External input follow-up

The [external benchmark](external-benchmark.md) completed round-trip checks
for two published Primavera P6 schedules and reproduced an adjusted NOAA
survey control point with two projection engines and two IFC readers.
