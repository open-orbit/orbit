# Staging-area pilot results

Status: Experimental, synthetic case

On 2026-12-07, the [pilot runner](../tools/staging-pilot/README.md) exercised
the [synthetic inputs](../examples/staging-pilot/README.md). The machine-readable
[observations](staging-area-observations.json) record versions, source SHA-256
digests, recovered fields and failure-case results.

| Check | Result |
| --- | --- |
| IFC identity and assignment | IfcOpenShell 0.9.0.post1 and web-ifc 0.0.81 recovered the project GUID, staging element GUID and IFC task assignment from the source. Each reader also recovered them from the other tool's rewritten file. |
| Georeferencing | Both readers retained the CRS label, metre units, local point and six map conversion parameters. Applying one shared transform calculation to each reading gave the expected point with 0 m residual in all four reads, within the fixture's 0.001 m tolerance. |
| Missing transform | Both readers preserved the distinction between a local placement and an unresolved map position. |
| Schedule interchange | The fixture-specific Python XML reader recovered the same task UID, calendar UID, finish-to-start link, one-hour lag and nonworking exception before and after the MPXJ 16.10.0 rewrite. The exception still covered the same date. MPXJ changed the end time from 23:59:00 to 23:59:59. |
| Cross-source identity | The explicit project key and activity UID resolved one link. With the project key omitted, the same UID in a second synthetic schedule was ambiguous. An unknown project key returned a missing result. |

IfcOpenShell's schema validator reported zero issues for the source and both
rewritten IFC files. The checks compare selected semantics, so byte-level
differences and unrelated schedule fields are outside the measurement.

## Interpretation

The IFC-only path retains the internal element-to-task assignment. The
external schedule path uses a separate project-scoped crosswalk in the fixture.
Source labels and revisions also come from the fixture manifest. Therefore
the experiment provides no evidence that either exchange format independently
carries a cross-system identifier or the manifest's revision.

The spatial calculation reads transform parameters from the IFC tools and uses
one shared calculation. This does not compare independent GIS engines, vertical
datums or surveyed control points. The schedule path covers MSPDI XML. It does
not assess XER, Primavera P6, Microsoft Project execution, full calendaring,
or scheduling recalculation. The XML reader checks the specific fixture fields.
The pilot provides an implementation observation for one case. The broader
coverage and adoption hypothesis remains open.

For a follow-on trial, use representative data from two authoring systems with
documented versions and compare CRS interpretation, mapping labor, and information
loss against this synthetic baseline.
