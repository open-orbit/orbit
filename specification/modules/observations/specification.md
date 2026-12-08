# Observations module draft

Version `0.2.0-draft.1`. Dependencies: Core and State. An `observation`
links a scalar result to a specific property and a target asset, activity or
work package. Include the source and unit when the measured result has a unit.
`phenomenonTime` records when it occurred and `recordedAt` records when it
became available. Evidence may come from sensors, inspections or source
exports. A progress assertion may cite an observation through the State module.

A correcting observation points to the original using `supersedes` and keeps
its target and property. `recordedAt` must advance; it may never precede that
observation's phenomenon time. Consumers can reconstruct what evidence was
known by a cutoff without assuming that a later correction was known earlier.
The draft checks identity, record types and chronology. Calibration, data
quality assessment and streaming ingestion require additional contracts.

[Observations schema](../../../schemas/0.2.0-draft.1/observations.schema.json) ·
[Chronology failure](../../../examples/composed-twin/backdated-correction.json)
