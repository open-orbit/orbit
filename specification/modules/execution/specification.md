# Execution Planning module draft

Version `0.2.0-draft.1`. Dependencies: Scheduling and Spatial, with Core required
transitively. A `work-package` ties a workspace to activity references and a
half-open time window. A `constraint` names its type URI, target (package,
workspace or activity), validity window and evidence references. A checker can
identify unresolved scope and evidence without claiming that a particular work
package is ready or that it is permitted to proceed.

The draft carries an agent or human `proposal` for a window on a target. An
immutable proposal record identifies the originating baseline. A separate
`decision` points to the proposal and gives reviewer, decision time and
outcome. An `authorization` points to the decision, states the issuer,
permission, allowed operation and validity window. A rejected decision cannot
support `allow`. A later proposal revision has a new record ID. The operation
handler independently verifies the current baseline, human actor, exact proposal
record, authority and permission. The exchange checker only tests record
structure and local relationships. Receiving a record has no execution effect.

[Execution schema](../../../schemas/0.2.0-draft.1/execution.schema.json) ·
[Combined example](../../../examples/composed-twin/staging-site.json) ·
[Missing dependencies](../../../examples/composed-twin/unsatisfied-module-dependency.json)
