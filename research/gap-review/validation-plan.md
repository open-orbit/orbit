# Phase 1 research gap validation plan

This protocol tests whether an existing, versioned exchange contract can
preserve construction execution information across independent tools. It also
examines adoption as a separate question. The [rapid assessment](README.md),
[search log](search-log.md) and [evidence matrix](evidence.json) are the starting
corpus. The protocol is proposed and the five-domain benchmark is pending.

## 1. Lock and screen the evidence corpus

1. Record the date range, languages, exact queries, database or index,
   export timestamps and hit counts before screening. Use one reproducibly
   exportable bibliographic index, an engineering database when accessible,
   and separate searches of standards bodies, public project deliverables and
   tool repositories. Start with the [recorded query families](search-log.md),
   then follow backward and forward citations from the strongest candidates.
2. Deduplicate by DOI, version and approach family. Keep distinct versions
   where the contract or implementation changes. A candidate must provide
   primary evidence of a construction execution exchange, implementation or
   deployment. Keep adjacent technologies as mapping baselines. Record reasons
   for full-text exclusions and list unavailable or restricted material.
3. Have two reviewers independently screen the retained candidates and assess
   the five domains, cross-source identifiers, testable exchange rules and
   independent implementation evidence. Preserve both initial assessments,
   record disagreements and publish the reconciled matrix with source URLs,
   versions and access limitations. Use the [PRISMA 2020 flow diagram](https://www.prisma-statement.org/prisma-2020)
   to report what was identified, screened and included.

## 2. Prepare one common benchmark

Use a redistributable synthetic delivery and staging scenario before attempting
an authorized field case. Include two model objects and revisions, a surveyed
control point and workspace, two schedule activities with a declared lag basis,
an equipment or crew assignment with a bounded availability window, and at
least two timestamped observations of work. Include a planned cutoff and one
revised or superseded observation so that a consumer must distinguish plan,
assertion and observation. Package the inputs, expected facts, evaluator and
checksums at a pinned revision. Agree the loss rules and tolerance before the
operators see the comparison results.

| Domain | Required preservation checks |
| --- | --- |
| Assets | Keep source system, revision and native ID as a scoped identity. Detect an ambiguous cross-source ID. |
| Spatial context | Preserve horizontal CRS, coordinate order and units, workspace binding and the point within the declared tolerance. Missing CRS is an explicit unresolved result. Set the tolerance from documented synthetic control or survey uncertainty before the run. |
| Schedule | Preserve activity source, baseline, direction and relation type, lag value and elapsed or working-time basis. Report an unsupported conversion instead of assuming equivalence. |
| Resources | Preserve the resource identity, activity assignment, quantity and unit, and the availability interval. Distinguish an unknown value from zero or unavailability. |
| Observations | Preserve target, observation time, result and source evidence. Keep a later correction linked to the original and distinguish the assertion selected at the cutoff from the plan. |
| Cross-domain links | Resolve the same asset, workspace, activity, assignment and observation across independent source revisions. Flag a missing or ambiguous endpoint. |

For each expected fact, record `preserved`, `lost`, `changed`, `ambiguous`,
`unsupported` or `not-run`, with a pointer to the source and output evidence.
Retain unresolved or unsupported rows in the denominator. Report preservation
by domain as exactly preserved mandatory facts divided by all mandatory facts
for each path. Report the coordinate residual separately. A full technical
counterexample requires every mandatory fact to pass on both directions and
all negative cases to be detected. A run limited to three domains can establish
a partial result and cannot provide a five-domain pass.

## 3. Run the same case on independent paths

- **IFC-native.** Use a pinned IFC 4.3 release and two implementations that can
  encode and consume the selected process, spatial, resource and observation
  constructs. Document the IFC subset and required mappings.
- **DTC ontology and platform.** Start with the [DTC reference architecture](https://doi.org/10.1016/j.autcon.2025.106111)
  and [published ConSLAM artifacts](https://github.com/jschlenger/DBTP). Run the
  benchmark through a documented DTC mapping and an independently operated
  reader. Record which elements have only been inspected in the source
  artifacts and which have actually been round-tripped.
- **Source files and crosswalk.** Include the existing native-file comparison
  as a baseline. Publish the crosswalk, source versions and every manual mapping
  step so that its results can be reproduced.
- **ORBIT.** Run the published staging suite as a control. Label its three-domain
  results as partial for this benchmark. A five-domain ORBIT run requires a
  reviewed experimental mapping or future profile for resource availability
  and observations.

Use two operators from different teams for the candidate exchange under test.
Record producer and consumer names, versions, commit IDs where available,
operator affiliations, source hashes, commands, raw outputs and per-fact
results. Run A-to-B and B-to-A with separately implemented exchange logic.
Disclose a shared parser or mapping where it can affect independence. Reproduce
any proposed counterexample from the archived run before accepting it.
Reuse the [three-path staging comparison](../exchange-comparison.md) as a
control for the already tested facts.

## 4. Assess adoption separately

Define the population, geography, time window and what qualifies as operational
use before collecting deployment evidence. Seek documented deployments or
consented confirmations outside the originating consortium, and record the
version, use case, operator independence and a production exchange artifact or
other verifiable evidence. Separate interoperability pilots, published research
and operational deployments. Keep a source and disposition for each candidate.
Report counts for the observed sample and its selection method. Estimate a
prevalence only if the sample has a defensible denominator. An unavailable
record is an evidence gap, and a demonstration alone supports only a pilot claim.

## 5. Record a closure decision

Publish the screening log, evidence matrix, redistributable benchmark inputs and
expected results, independent run records and adoption assessment. A maintainer
and an independent reviewer should confirm that the conclusion matches the
scoped corpus and tests. Record one disposition for technical evidence:

| Disposition | Evidence needed |
| --- | --- |
| Counterexample found | A traceable versioned contract, explicit cross-source links, testable rules and a reproducible independent pass across all five domains. Narrow or retire the original technical claim. |
| No qualifying counterexample in the assessed scope | A reproducible bounded search, two-reviewer screening and completed comparisons of the viable candidates. List all exclusions and limits. This conclusion applies to that corpus and those runs. |
| Inconclusive | A viable candidate, mandatory domain or independence claim could not be assessed. Keep the technical question open and name the missing evidence. |

Report adoption with its own scope and evidence strength. Do not mark the final
Phase 1 checklist item complete on the strength of a protocol or the released
Staging Exchange tests. Close it when the documented technical assessment and
separate adoption assessment have both been completed and independently reviewed.
