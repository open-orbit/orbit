# ORBIT-RFC-0002. Versioned composed-twin draft

Status: Proposed

## Scope

Review the [Universal Core](../specification/core/universal-core.md), the
[composition rules](../specification/composition.md) and the draft contracts
for Geometry, Spatial, Scheduling, Execution, State, Resources, Observations
and Simulation. The [exchange contracts](../specification/exchange/README.md)
cover the package investigation, read API, revision events and JSON-LD view.
The proposed wire version identifies a coordinated review baseline.

## Alternatives and evidence

[ADR 0011](../decisions/ORBIT-ADR-0011.md) compares identity and time options.
[ADR 0012](../decisions/ORBIT-ADR-0012.md) records composition and extension
alternatives. The [Phase 2 baseline](../requirements/README.md) defines the
scenarios and acceptance cases. The [draft conformance suite](../conformance/composed-twin-0.2.0-draft.1.md)
executes selected rules on synthetic examples. See the [Phase 1 validation
plan](../research/gap-review/validation-plan.md) for the pending independent
research comparison.

## Compatibility and migration

[Staging Exchange 0.1.0](../specification/profiles/staging-exchange/README.md)
retains its own released shape and rules. The composed-twin draft uses a new
format marker. A migration must create explicit source and domain bindings,
preserve proven semantics and report unavailable or ambiguous facts. The draft
permits additional scheduling relationships and working-time lag, which cannot
be sent through the released profile by silently converting them. Neither
compatibility direction has an automatic migration claim.

## Questions for review

- Check cross-source identity across split and merged records and evaluate the
  loss from a representation that uses immutable snapshots.
- Confirm cutoff, conflict and supersession rules with construction planners.
- Choose whether to adopt an existing package standard and how to govern
  extension schemas and URI authorities.
- Commission a second producer or consumer for the selected normative scope.

Versioning, adoption and normative promotion require a recorded decision.
