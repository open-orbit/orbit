# Measuring construction digital twin interoperability with a versioned exchange and reviewable agent tools

Working manuscript for author and technical review.

## Abstract

Digital twin exchanges for construction must preserve both the data and the
context needed to interpret it, including source authority, coordinate order,
schedule time basis and observation lineage. We report a small evaluation of
ORBIT, an open, modular exchange specification under development. The study
uses a delivery staging handover, a synthetic beam-installation plan and
published survey and scheduling control data. Three representations of the
staging handover preserved all eight selected fact groups. In the wider
synthetic case, Python and TypeScript implementations preserved all 22
predefined groups in each direction. A local client and an MCP client each
passed 12 scripted interface tasks, and six simulation approval trials matched
their predefined outcomes. The results establish reproducible reference
behavior for these artifacts and support a broader independent comparison.

## 1. Problem and related work

Construction workflows link model objects, spatial work areas, schedules,
resources and progress evidence across multiple tools. A format can carry a
number without preserving the associated unit or time basis. It can also
retain an identifier while losing its source scope. Both failures can change a
decision derived from the exchanged records.

IFC 4.3 already provides shared asset, process, spatial and resource
constructs. Digital Twin Construction research demonstrates linked-data
integration for construction plans and captured progress. Earlier work
identified linked semantics as a way to address fragmented construction
information. These approaches supply comparators and reuse options for the
ORBIT effort. [IFC 4.3.2.0](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/) ·
[Schlenger et al.](https://doi.org/10.1016/j.autcon.2025.106111) ·
[Boje et al.](https://doi.org/10.1016/j.autcon.2020.103179)

## 2. Questions and method

1. Which scoped fact groups survive a staged cross-tool transfer?
2. Does the choice of integration transport change the result of a controlled
   set of agent tools?
3. What do the relevant standards already supply, and what comparisons still
   need independently operated implementations?

The [case index](cases.json) describes the three cases, wire versions and
artifacts. In the first case a staging asset is tied to a delivery activity
and a finish-to-start lag. IFC-native exchange, native files with an explicit
crosswalk and released Staging Exchange 0.1.0 are compared against the same
eight expected groups. The benchmark includes a working-time lag outside
that release's scope.

In the second case, a beam installation uses an overlapping workspace and
crane. The fixture retains two observation revisions, a planned state and
an evidence-backed actual assertion. Two SDK implementations load and
re-emit the draft `0.2.0-draft.1` snapshot. Each direction is scored against
[22 predefined groups](expected-facts.json) with equal group weights and
a fixed denominator. A group differs if any specified value differs. An
altered-input control checks that removal of the staging relation and a change
in the stored lag lower preservation. The [interface trial](agent-tasks.json)
uses scripted calls, exact expected results and expected rejection cases.

The third case checks a named NOAA/NGS control and two independently
published XER files. These data support narrow external checks on coordinate
transformation and scheduling exchange. They provide no integrated field
case across all five domains. [External benchmark](../external-benchmark.md)

## 3. Results

| Comparison | Outcome |
| --- | --- |
| Staging, three paths | All three preserved 8/8 groups. The native IFC working-time lag was preserved in the additional check, and the narrow ORBIT profile rejected conversion to elapsed lag. |
| Composed-twin draft | Python → TypeScript and TypeScript → Python each preserved 22/22 groups, including working-lag basis and correction lineage. The altered-input control detected the missing relation and changed lag. |
| Agent interface | The same 12/12 tasks passed in both carriers. The planner reported three baseline blockers and selected the eligible 11:00–13:00 UTC window in the synthetic test. Six approval conditions produced their expected simulation outcomes. |
| Published control inputs | The selected survey mark had an observed residual of about 0.55 mm. For each XER file, 45 activity records and the respective 84 or 65 dependencies were preserved by the measured rewrite. |

The [checked output](results.json) records the full denominators, tool outcomes
and exact implementation revisions. The [comparative evidence](standards-comparison.md)
identifies overlaps and avoids ranking candidates across incomparable cases.

## 4. Limits and replication

The SDKs use independently implemented validation code within the same
reference project. Their JSON handover can verify preservation of these
records, while heterogeneous project inputs and independent software teams
provide a stronger test. The curated examples limit statistical inference.
The 22 groups are correlated values within one case and support descriptive
counts. The scripted interfaces test discovery, results and permission
boundaries. Model-driven tool selection, practical usability, site operations
and adoption require separate study. Agreement on an expected proposal
supplies no measurement of its field suitability or authority to execute.

Future replication can reuse the [recorded five-domain protocol](../gap-review/validation-plan.md)
with an IFC-native, DTC and consented field comparator. The protocol records
unresolved cases in the denominator and separates capability, conformance and
operational adoption.

## 5. Data, software and publication status

Original synthetic cases and the names and hashes of the public inputs are
versioned. The public XER binaries are linked through their source rather
than redistributed with the manuscript. The [reproduction instructions](README.md)
identify commands, dependency pins and expected output. Consult the
[repository licenses](../../LICENSE.md) for data and software reuse and
[CITATION.cff](../../CITATION.cff) for software citation. Confirm the author list,
affiliations, target venue and publication approval before formal submission.
