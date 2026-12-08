# Independent comparison of staging exchange paths

## Research question

Which facts survive exchange in each representation for the same synthetic
staging scenario? We compare an IFC-native package, separate native files
with a project-scoped crosswalk, and the accepted
[Staging Exchange 0.1.0 profile](../specification/profiles/staging-exchange/README.md).

The eight fact groups are fixed from the pilot inputs before reading any
candidate output. They cover the element GUID, both source URIs and revisions,
CRS and ordered position, staging activity, and directed precedence including
the lag type and amount. Each path must preserve the exact values. Each
representation receives an explicit source mapping where required. The
[comparison result](exchange-comparison-results.json) records the measured groups.

## Method

1. **IFC-native.** The fixture uses standard IFC entities
   `IfcRelAssignsToProcess`, `IfcRelSequence`, `IfcLagTime`,
   `IfcDocumentInformation` and `IfcRelAssociatesDocument` for relationships
   and provenance. The generator adds the source information using the
   independently read native IFC and MSPDI inputs. IfcOpenShell schema-checks
   the file. web-ifc reads and rewrites it and IfcOpenShell reads the rewrite.
   Association scopes and directed edges are inspected after both reads.
   [Sequence](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcRelSequence.htm)
   · [Lag](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcLagTime.htm)
   · [Document association](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/HTML/lexical/IfcRelAssociatesDocument.htm).
2. **Native files with a crosswalk.** The source IFC and the MPXJ-rewritten
   elapsed MSPDI file remain separate. The pilot crosswalk supplies the
   project-scoped association and source information. Removing the crosswalk
   makes the join unresolved under the exact native-identifier rule used here.
3. **ORBIT profile.** The pilot exports the same normalized facts through both
   producers. Python and JavaScript validate both documents. The comparison
   reads the produced ORBIT document and checks the same eight facts.

## Results

| Path | Selected facts preserved | What the scenario shows |
| --- | ---: | --- |
| IFC4.3 native | 8/8 | One IFC exchange can carry the staging, source and schedule statements when the sender encodes them as native IFC entities. |
| IFC and MSPDI with explicit crosswalk | 8/8 | Native files retain the measured facts when the associated crosswalk travels with them. Removing it leaves the task join unresolved in this example. |
| Staging Exchange 0.1.0 | 8/8 | The profile carries a compact projected position, scoped identity, source provenance and a validated scheduling link in a single JSON document. |

The additional working-time case preserved the `WORKTIME` lag of 60 minutes
across the two IFC readers. The original MSPDI file retained its calendar
closure. The current ORBIT profile explicitly rejects a work-time lag.
The observed difference is the scope of the three exchange paths in this
scenario.

The study supplies direct evidence against a claim that ORBIT uniquely
represents these staging facts. Its contribution here is a narrowly scoped
cross-source contract with executable validation. The comparison does not
estimate mapper effort, runtime, adoption, field accuracy, general workflow
coverage, or five-domain interoperability. Published ontologies, operational
systems and other project contexts remain relevant follow-up baselines.

The [evidence review](gap-review/README.md) separately assesses 13 approaches
using reviewed primary sources. The executable result is limited to these
three tested paths.

## Reproduce

After the [pilot dependency setup](../tools/staging-pilot/README.md), run:

```sh
python tools/staging-pilot/compare_exchanges.py
```

The command generates and compares temporary artifacts. It exits nonzero on
schema failure, a missing expected distinction, or a changed measured value.
