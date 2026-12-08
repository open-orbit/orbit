# Primavera XER and surveyed control benchmark

Status: Executed. This closes the scoped external-data benchmark milestone.

## Inputs and acceptance

The [input manifest](../examples/external-benchmark/sources.json) pins two
publicly distributed construction schedule samples by SHA-256 and records
the NGS survey data and datum. The schedule publisher describes the samples as
summaries cut from construction baselines and identifies Primavera P6 19.12 as
the export version. The test retrieves them from the publisher. Original XER
files and rewrites stay out of the repository. [Publisher's sample catalog](https://softedemy.com/free-primavera-p6-sample-xer-files/).

Both schedules must survive MPXJ import, XER export and re-import. An
independent Python table reader compares the original and rewritten files.
It checks project IDs, project-scoped activity IDs and codes, calendar
assignments, directed precedence links, relationship type, numeric lag and
nonworking calendar exception dates. Comparison uses exact record keys and
values, independent of table ordering.

For the spatial check, NOAA NGS control FX4859 provides an adjusted
NAD83(2011) geographic position at coordinate epoch 2010.00 and published
easting and northing in UTM zone 18N. PROJ and Proj4js must reproduce the
forward and inverse results within 0.01 m. This threshold allows for published
coordinate rounding and detects axis and unit mistakes. It is an experimental
comparison threshold. The synthetic IFC staging element is anchored to the
survey-derived position and read with both IfcOpenShell and web-ifc.
[NOAA NGS datasheet publication](https://geodesy.noaa.gov/DATASHEET/Datasheet_Changes.pdf#page=253).

## Observations

| Schedule | Activities | Precedence links | Calendars | Closures | Changes in measured fields |
| --- | ---: | ---: | ---: | ---: | ---: |
| Healthcare clinic | 45 | 84 | 5 | 144 | 0 |
| Logistics warehouse | 45 | 65 | 2 | 0 | 0 |

A closure is a calendar-date pair. The clinic has the same set of 48 dates
on three different calendars. MPXJ wrote XER 20.12 in both cases.
The sample lags are all zero. Nonzero working-time lag and schedule
recalculation remain outside this external sample result.

Both GIS engines and both IFC readers agreed with the published horizontal
control to within **0.55 mm**. The check uses the surveyed geographic position
and published projected values in the same datum realization. It covers the
horizontal projection. Vertical datum conversion and construction-site survey
certification remain outside scope.

The survey mark and schedule samples are independent references. The IFC
placement is synthetic and has no real-project link to either schedule.
This test supplies external-input evidence for the exchange path. It does
not establish ratification, general P6 compatibility, or a project-wide
digital twin export.

See [machine-readable results](external-benchmark-results.json) and
[reproduction commands](../tools/staging-pilot/README.md).
