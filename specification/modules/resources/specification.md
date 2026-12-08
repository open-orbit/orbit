# Resources module draft

Version `0.2.0-draft.1`. Dependency: Core. A `resource` identifies labor,
equipment or material. A `resource-assignment` binds a resource to an
activity or work package with the module present for that target and an
explicit time window, nonnegative amount and unit. An `availability` record
covers part of a timeline. `known` carries an amount and unit, including a
stated zero. `unknown` has neither. Multiple sources retain their independent
evidence and scope.

Compare quantities only when the target window and units are compatible.
Missing, incomparable and known insufficient availability are distinct
outcomes for planners. Allocation, unit conversion and resource leveling
remain work for implementing profiles and tools.

[Resources schema](../../../schemas/0.2.0-draft.1/resources.schema.json) ·
[Combined example](../../../examples/composed-twin/staging-site.json)
