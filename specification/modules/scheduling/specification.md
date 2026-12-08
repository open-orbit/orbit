# Scheduling module draft

Version `0.2.0-draft.1`. Dependency: Core. A `schedule` owns `activity` and
`calendar` records through explicit links. Its source identifies the baseline.
An activity can carry a planned work window. A calendar identifies a named
IANA time zone and a source definition URI. In this draft the definition stays
external and the checker verifies schedule scope.

`precedence` joins a predecessor to a successor in the same schedule. It retains
finish-to-start, finish-to-finish, start-to-start or start-to-finish, signed
`lagMinutes` and `lagBasis`. Positive lag is a delay from the controlling point
and negative lag is a lead. Elapsed values use clock time; working values need
a calendar in the same schedule. A repeated direction and relation is invalid.
The directed dependency graph is acyclic. Report unsupported source conversion
before emitting a link and preserve the original semantics when available.
The draft makes no schedule recalculation or calendar exception claim.

[Scheduling schema](../../../schemas/0.2.0-draft.1/scheduling.schema.json) ·
[Working lag without calendar](../../../examples/composed-twin/working-lag-without-calendar.json)
