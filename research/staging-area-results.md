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
| Independent horizontal projection | PROJ and Proj4js independently converted the point recovered from the web-ifc export via EPSG:32618 to WGS 84 longitude and latitude. They agreed within (10^{-8}) m in the recorded run. Both reproduced the known central-meridian control and returned to the input easting and northing within 1 mm. |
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

The IFC local-to-map step uses one shared calculation. The GIS engines
independently test the next step, from map coordinates to geographic coordinates.
This trial does not assess vertical datums or surveyed control points.
The schedule path covers MSPDI XML. It does
not assess XER, Primavera P6, Microsoft Project execution, full calendaring,
or scheduling recalculation. The XML reader checks the specific fixture fields.
The pilot provides an implementation observation for one case. The broader
coverage and adoption hypothesis remains open.

For a follow-on trial, use representative data from two authoring systems with
documented versions and compare CRS interpretation, mapping labor, and information
loss against this synthetic baseline.

The UTM control point uses the zone 18N central meridian at the equator.
The projection parameters and ordered axes are listed in the
[EPSG:32618 definition](https://epsg.io/32618).

## Staging Exchange producer and consumer

The Python pilot produces a draft Staging Exchange document from the
cross-read IFC model and MPXJ-rewritten synthetic schedule. A separate
JavaScript consumer resolves the staging link and confirms the project
revisions, IFC GUID, projected position, MSPDI task UID, predecessor
direction and 60 elapsed minutes. The repository validator accepts the file.

The original synthetic schedule uses format 5. The exporter reports a mapping
loss because the draft only supports elapsed time. The separately declared
elapsed variant uses format 6, survives the MPXJ rewrite, and supplies the
positive export case. The original schedule and its calendar exception
remain the baseline for the raw format round trip. Calendar exceptions
are outside the draft profile. This experiment uses one fixture and a
partial consumer. Complete independent conformance remains open.
[Microsoft MSPDI task schema](https://learn.microsoft.com/en-us/office-project/xml-data-interchange/xml-schema-for-the-tasks-element?view=project-client-odc).

See [the runner](../tools/staging-pilot/README.md) and the
[machine-readable observations](staging-area-observations.json).

The later [0.1.0 verification](../conformance/staging-exchange-0.1.0.md)
adds a second producer and cross-validation with both implementations.
