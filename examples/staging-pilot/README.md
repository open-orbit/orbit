# Staging-area pilot fixtures

ORBIT contributors maintain these original, synthetic files for
ORBIT-REQ-0001 through ORBIT-REQ-0003.

- [site.ifc](site.ifc) contains one placed staging element, a metre-based map
  conversion and an IFC task assignment.
- [schedule.xml](schedule.xml) contains two activities, one finish-to-start
  relationship with a one-hour lag, and a calendar with a nonworking exception.
- [pilot.json](pilot.json) declares source revisions, the project-scoped link,
  the expected measurements and the pilot tolerance.

The projected point is calculated from intentionally simple synthetic coordinates
and checked to 1 mm. The chosen EPSG identifier supplies the horizontal CRS
reference. The fixture's height offset is synthetic and does not establish a
survey datum. The IFC element is represented by its placement without geometry.

See [the pilot procedure](../../tools/staging-pilot/README.md) and
[experiment results](../../research/staging-area-results.md).
