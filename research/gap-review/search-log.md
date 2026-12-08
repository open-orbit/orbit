# Gap assessment search log

Search date: 2026-12-07. Search surfaces: web index and literature index.
Queries below are representative reproducible strings from this pass. No
stable total-hit counts were retained. Screening labels describe decisions
on the named records.

| Search | Primary focus |
| --- | --- |
| `BIM2TWIN construction production digital building twin site planning progress IFC schedule semantic platform architecture project results ASHVIN construction digital twin validation` | Counterexamples in construction projects |
| `cSite ontology production control construction sites DiCon digital construction ontologies construction process resource monitoring IFC` | Construction workflow semantics |
| `construction digital twin interoperability execution planning systematic review standards asset spatial schedule resources observations` | Search terminology and existing reviews |
| `site:cordis.europa.eu BIM2TWIN reporting ASHVIN results 958398 958161 digital twin production control interoperability` | Public project results |
| `site:docs.ogc.org 24-067r1 Urban Digital Twin Interoperability Pilot BIM GIS data exchange observations` | Geospatial interoperability baseline |
| `site:iso.org 75066 ISO 23247 construction digital twin manufacturing interoperability` | Manufacturing comparison |
| `Open Digital Twin Workflow Standard ODTWS 1.0 specification open workflows exchange ETH odtp` | Cross-domain workflow exchange |
| `site:buildingsmart.org IFC 4.3 IfcTask IfcWorkCalendar IfcRelSequence IfcMapConversion IfcPerformanceHistory observations` | IFC domain coverage |
| `BIM2TWIN digital twin construction ontology production planning process CDP execution site interoperability BIM2TWIN project deliverable primary publication` | Closest architecture and ontology |

## Selection

Include identifiable public primary evidence that can answer at least one of
the five domain questions or the exchange question. Include adjacent
manufacturing, urban twin and scheduling baselines for comparison. Prefer
versioned specifications, project reports and author or institution-hosted
research artifacts. Full articles or standards were sometimes inaccessible.
The matrix limits those assessments to the accessible scope, documentation or
abstract.

- **Included and consolidated:** IFC 4.3, BIM2TWIN, ASHVIN, DiCon, cSite,
  ODTWS, OGC Urban Digital Twin Pilot, ISO 23247 and Oracle Primavera XER.
  The associated DTC architecture article (DOI 10.1016/j.autcon.2025.106111)
  is assessed with the BIM2TWIN evidence to avoid double counting the overlap.
  This is an analytical grouping, not a claim that all authors or outputs
  belong to the same organization.
- **Background only:** the building lifecycle review (DOI
  10.3390/buildings16061151) and the review of sustainable and smart construction
  twin practices (DOI 10.1080/27525783.2026.2654843) inform search terms.
  Their broad syntheses are outside the primary exchange-contract corpus.
- **Outside scope:** predictive maintenance roadmaps without construction
  execution evidence, general network security work, and generic product
  descriptions without usable technical evidence.

## Targeted second pass

The second pass retained the same inclusion rules and domains. It sought
specific competing semantics and separately tested what survives exchange
across implementations.

| Search or source query | Use in the update |
| --- | --- |
| `NIST Digital Twin Core conceptual models services reference architecture` | Architectural comparison using the NIST catalog record |
| `site:docs.ogc.org OGC API Features part 1 core standard feature access geojson scope` | Reusable spatial feature exchange |
| `site:ogc.org SensorThings API Part 1 sensing 1.1 datastream observations standard` | Reusable observation exchange |
| `site:github.com buildingSMART documents API OpenCDE versions official buildingSMART documents API` | Document version and discovery API |
| `IFC 4.3 IfcTaskTime IfcRelSequence IfcLagTime IfcWorkCalendar calendar and work time official buildingSMART 4.3` | IFC-native comparison and working versus elapsed scope |
| `ISO 23247 part 6 digital twin composition` | Expand the existing ISO family assessment |

Four approaches were added. The additional IFC and ISO documents update
their existing rows. Source checks establish the documented scope of the
reviewed material. They do not establish implementation or market adoption.
The [executable comparison](../exchange-comparison.md) addresses only the
measured staging facts and is a separate evidence category.
