# Scientific validation and publication

This package provides three construction cases, a reproducible exchange and
agent-interface evaluation, a standards comparison and a working manuscript.
The [case index](cases.json) links inputs, use cases and results. The evaluation
scope is limited to the pinned artifacts and scenarios.

## Cases

| Case | Workflow and evidence | Result |
| --- | --- | --- |
| ORBIT-CASE-0001 | A delivery planner links an IFC staging area, projected position and finish-to-start predecessor. The same expected facts are compared in native IFC, native files with an explicit crosswalk, and Staging Exchange 0.1.0. | All three paths preserved 8 of 8 measured groups. Native IFC stored a working-time lag that the released elapsed-time profile rejected. [Comparison](../exchange-comparison.md) |
| ORBIT-CASE-0002 | A planner moves a beam installation around a blocked workspace and a crane availability window. The synthetic twin preserves scheduled, observed and corrected records. | Python and TypeScript each preserved 22 of 22 predefined fact groups across five domains. Both carriers passed 12 of 12 scripted interface tasks. The local review gate matched all six expected decisions. [Machine-readable results](results.json) |
| ORBIT-CASE-0003 | A geographic control from NOAA/NGS and two published XER schedules test a subset of external data semantics. | The survey residual was about 0.55 mm at the selected mark, within 10 mm. The XER samples each retained 45 activities and held 84 and 65 dependency links through the tested round trip. [External benchmark](../external-benchmark.md) |

## Metrics and controls

The [interoperability oracle](expected-facts.json) names record IDs and exact
expected values. The evaluator serializes a validated copy with one SDK,
loads the output through the other, then repeats in the opposite direction.
The denominator includes all 22 groups even if a record or field disappears.
A group counts as preserved only when all selected values match. Missing and
changed groups are counted separately. A controlled alteration removes the
asset-activity relationship and changes the working-time lag. The evaluator
must detect both. Fact groups measure descriptive preservation for this case.
They do not estimate project-wide coverage or performance.

The [agent tasks](agent-tasks.json) run once through the local interface and
once through MCP stdio. They cover discovery, semantic search, provenance,
known blockers, unknown capacity, proposal, permissions and invalid requests.
Expected denials count as passes only for the task that requests a denial.
The six separate approval trials cover valid, expired, baseline-mismatch,
tampered, unauthorized and rejected decisions. The reviewer identity is bound
by a test host and approvals are evaluated for simulation. The experiment uses
scripted clients and does not measure language-model task performance, latency,
field adoption or production safety.

## Reproduce

Use Python 3.12 and Node.js 22 or newer. Start with an empty checkout directory
for the [pinned implementation repositories](../../agent/implementation-lock.json).

```sh
python tools/fetch_reference_repos.py /tmp/orbit-research
python -m pip install /tmp/orbit-research/orbit-python /tmp/orbit-research/orbit-planner /tmp/orbit-research/orbit-mcp
npm --prefix /tmp/orbit-research/orbit-typescript ci --ignore-scripts
npm --prefix /tmp/orbit-research/orbit-typescript run build
python tools/evaluate_phase_seven.py /tmp/orbit-research > /tmp/phase-seven-results.json
diff -u research/phase-seven/results.json /tmp/phase-seven-results.json
```

[Standards comparison](standards-comparison.md) · [Working manuscript](manuscript.md) ·
[Replication and participation](partnerships.md) · [Release scope](release-scope.md)
