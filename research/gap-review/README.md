# Construction execution planning interoperability gap

Rapid systematic evidence assessment v3, 2026-12-07.

## Question and decision rule

Does an existing approach specify a reusable, independently implementable
construction execution planning exchange that joins assets, spatial context,
schedule, resources and observations across independent implementations?
Can deployment evidence establish adoption outside its originating consortium?

We assessed these questions separately. A counterexample to the technical gap
would supply a versioned exchange contract covering all five domains, explicit
cross-source links, testable conformance rules and an independent round trip.
A documented integrated platform is evidence of overlap, including when it
does not publish that exchange contract. Adoption requires separate evidence
of independent deployments, with the population and time period stated.

## Search and screening

One reviewer searched the web and available literature index using the
[recorded queries and screening decisions](search-log.md). The baseline
introduced previously identified candidates first. Targeted searches then sought
independent counterexamples and alternate architectures. The reviewer checked
primary specifications, project reports, institution-hosted papers and project
repositories. Duplicate versions of the same work were grouped under the
approach they describe. Searches were run in English. The resulting corpus is
a purposive rapid sample. It does not reproduce a bibliographic database export
or a dual-reviewer systematic literature review.

The [evidence matrix](evidence.json) records 14 evidence rows across 13 approach families. The DTC ontology
row details the implementation evidence within the BIM2TWIN family. Each row
has primary sources, five domain ratings and separate exchange and adoption
assessments. The [requirements coverage matrix](../coverage.json) provides finer-grained
requirement-to-standard tracing for the staging-area scenario.

## Findings

- **Strong counterexamples to a broad novelty claim.** BIM2TWIN explicitly
  combines construction plans, observational evidence, status and semantic
  links. ASHVIN delivers construction twin tooling with monitoring and
  demonstrated applications. cSite and DiCon already provide construction
  production or workflow semantics. ORBIT should reuse or map those concepts
  where they meet requirements. The [DTC reference architecture and ConSLAM
  case study](https://doi.org/10.1016/j.autcon.2025.106111) add a substantial
  implementation comparison with [published graphs and geometry](https://github.com/jschlenger/DBTP).
  The reviewed material does not establish an identical five-domain
  preservation test across independently operated tools.
- **Existing exchange foundations.** IFC 4.3 exposes asset, process, spatial and
  resource constructs. The OGC pilot documents urban multi-component
  interoperability. ODTWS provides a workflow-oriented exchange approach.
  ISO 23247 addresses manufacturing twin architecture and exchange. These
  approaches provide baselines and candidate mappings.
- **Narrow gap remains unconfirmed.** This corpus did not establish a single
  construction execution planning profile with the five-domain contract,
  conformance suite and independent round trip defined above. It also did
  not measure adoption. Report this as a finding about reviewed evidence,
  with the narrow gap still a hypothesis.

## Reproduction and next evidence

Use the query log, then expand screening with archived Scopus, Web of Science
and engineering database exports, backward and forward citation searches,
and targeted practitioner sources. Record query dates, screening decisions,
editions and inaccessible material. Have a second reviewer independently
rate overlaps and reconcile disagreements. The [staging comparison](../exchange-comparison.md)
uses the same scenario and loss rules across IFC-native, native files with a
crosswalk and ORBIT. It shows equivalent preservation of the eight selected
facts. An independently operated platform or ontology baseline and broader
production scenarios remain follow-up research.

The first ORBIT [exchange profile](../../specification/profiles/staging-exchange/README.md)
restricts the claim to asset, spatial and scheduling links. Its fixture tests
do not establish the research gap or adoption.
