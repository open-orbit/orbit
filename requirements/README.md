# Phase 2 requirements engineering

The baseline covers construction execution planning and production control,
from model and schedule handover through workspace planning, progress evidence
and reviewed changes. The requirements and scenarios have `proposed` status.
The [accepted Staging Exchange 0.1.0 profile](../specification/profiles/staging-exchange/README.md)
is the normative reference for its narrower exchange scope.

| Start here | What the artifact records |
| --- | --- |
| [Stakeholder registry](stakeholders.json) | Ten audiences, their information needs and roles in review or operation |
| [Use-case registry](../use-cases/registry.json) | Twelve scenarios with actors, trigger, prerequisites, flow, outcome and exception |
| [Requirements registry](registry.json) | 32 stable requirements, each with success and failure cases and a standards comparison |
| [Competency questions](competency-questions.json) | Twelve questions with parameters, expected answers and insufficient-evidence behavior |
| [Conformance trace](../conformance/traceability.json) | Test IDs and status, with fixture links for existing cases |

## Categories

- **Information** requirements identify the facts and provenance to retain.
  The baseline has 12 information requirements, one for each use case.
- **Functional** requirements define how a consumer, producer or planning tool
  uses that information or reports a failure. The baseline has 12 functional
  requirements, one for each use case.
- **Nonfunctional** requirements define observable quality and assurance:
  compatibility, reproducibility, offline behavior, accuracy, recoverability,
  approval integrity, data minimization and machine readability. Eight such
  requirements apply across the linked use cases.

The original `ORBIT-REQ-0001` through `ORBIT-REQ-0012` identifiers and
`ORBIT-UC-0001` through `ORBIT-UC-0012` identifiers remain valid. Use
`ORBIT-SH` identifiers for stakeholders and `ORBIT-CQ` for competency questions.
Keep identifiers stable when refining a description. Do not reuse retired
identifiers for a different requirement or question.

## Trace one scenario

In `ORBIT-UC-0003`, the scheduler hands over a baseline. `ORBIT-REQ-0015`
identifies the activity, baseline and lag basis. `ORBIT-REQ-0003` defines how
the consumer imports them and reports a working-time conversion it cannot
support. `ORBIT-CQ-0003` asks which dependency controls the successor and why
its lag is elapsed or calendar-based. `ORBIT-TEST-0003` tracks full schedule
import, while the versioned staging tests cover the separately accepted
elapsed finish-to-start subset. The [external benchmark](../research/external-benchmark.md)
provides additional schedule evidence for this distinction.

For agents, start at [orbit.json](../orbit.json). Resolve a question's
`useCase` and `requirements`, then each use case's `actors`. Use the
requirement's `acceptance.positiveCase` and `acceptance.negativeCase` as test
oracles. Match `standardComparison.evidenceRequirement` and
`standardComparison.standard` to the corresponding row of the [Phase 1
coverage matrix](../research/coverage.json). Read `standardComparison.finding`
for how that reviewed capability applies to the individual requirement. The
Phase 1 outcome applies to its original assessed pair. The interpretation here
does not establish coverage in a specific product or a new round-trip result.

## Accepting changes

Repository validation checks schemas, references, coverage links, competency
question alignment and conformance traces. It does not execute the proposed
acceptance cases. The existing [staging pilot](../research/staging-area-results.md)
and [accepted profile conformance suite](../conformance/staging-exchange-0.1.0.md)
provide evidence only at their documented scope. The `0.001 m` tolerance and
half-open interval examples are proposed fixture values or conventions. Survey
precision, working calendars and time-interval contracts for other scenarios
need review. Before promotion, collect practitioner review, record priorities
and justify scenario thresholds, then adopt normative changes through an
[RFC](../rfcs/README.md).
