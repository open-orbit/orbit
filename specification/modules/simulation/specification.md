# Simulation module draft

Version `0.2.0-draft.1`. Dependencies: Execution and State. A `scenario`
identifies the twin baseline revision, model URI, assumptions and referenced
inputs. A `simulation-result` links to a scenario and supplies metric identity,
finite numeric value, unit and computation time. Publish changed inputs or
assumptions under a separately identified scenario. Keep an external model
version stable or trace it through the source record.

Clients compare outputs only under the declared baseline, metric and units
and can inspect what assumptions differ. A result is hypothetical and remains
distinct from a field observation or supported actual-state assertion. The
checker verifies identities and shape and leaves execution of the simulation,
verification of historical baselines and accuracy of results to the operator.

[Simulation schema](../../../schemas/0.2.0-draft.1/simulation.schema.json) ·
[Combined example](../../../examples/composed-twin/staging-site.json)
