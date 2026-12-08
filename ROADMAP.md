# Roadmap

The [structured roadmap](docs/roadmap.json) records deliverables, dependencies,
maturity and open questions. Phases can overlap as evidence becomes available.

| Phase | Deliverable | Status |
| --- | --- | --- |
| 0. Project Foundation | Scaffold, registries, experimental exchange and automated repository checks. | under review |
| 1. Standards Landscape and Registry | Verified source records and requirement coverage matrix. | in progress |
| 2. Requirements Engineering | Stakeholders, scenarios and a traceable requirements baseline. | under review |
| 3. Conceptual Architecture | Reviewed concept model, boundaries, profiles and dependencies. | planned |
| 4. Technical Specification | Versioned normative language, schemas and conformance suites. | in progress |
| 5. Reference Implementation | Validator, interop demonstrators and candidate adapters. | in progress |
| 6. Agentic AI Integration | Agent discovery, planning scenarios and reviewed decision support. | planned |
| 7. Scientific Validation and Publication | Reproducible evaluation, review and publication materials. | planned |

## Delivery checklist

A checked item has a repository artifact available for review. Partial items
stay open and link to the work in progress. Phase maturity and dependencies live
in the structured roadmap linked above.

### Phase 0 — Project Foundation

- [x] Create the GitHub organization
- [x] Create the central repository
- [x] Set up the repository structure
- [x] Write the README and project vision
- [x] Create AGENTS.md
- [x] Create llms.txt
- [x] Create the machine-readable repository index
- [x] Prepare contribution guidelines and governance for review
- [x] Define licensing. See the [approved decision](decisions/ORBIT-ADR-0002.md).
- [x] Configure GitHub Actions and automated validation

### Phase 1 — Standards Landscape & Registry

The [Phase 1 baseline](research/phase-one.md) links the assessed sources and
records the scope of completed work.

- [x] Develop the [initial standards registry](registry/standards.json)
- [x] Catalog and assess BIM and geometry standards
- [x] Catalog and assess geospatial standards
- [x] Catalog and assess construction ontologies
- [x] Catalog and assess scheduling and execution planning standards
- [x] Catalog and assess manufacturing digital twin standards
- [x] Catalog and assess digital twin platforms and open-source projects
- [x] Catalog and assess US standards
- [x] Catalog scientific publications. See the [source-checked bibliography](research/bibliography.json).
- [x] Develop the interoperability coverage matrix for all 12 initial requirements. See the [coverage matrix](research/coverage.json).
- [ ] Systematically validate the research gap. Follow the [validation plan](research/gap-review/validation-plan.md) for independent review, exchange testing, adoption evidence and the closure decision.

### Phase 2 — Requirements Engineering

The [Phase 2 baseline](requirements/README.md) is complete for review.
Requirement approval and normative changes use the established review process.

- [x] Define [stakeholders and audiences](requirements/stakeholders.json)
- [x] Define [construction digital twin use cases](use-cases/registry.json)
- [x] Derive information requirements
- [x] Define functional requirements
- [x] Define nonfunctional requirements
- [x] Develop [competency questions](requirements/competency-questions.json)
- [x] Compare requirements with existing standards through the [pinned evidence](research/coverage.json)
- [x] Assign stable IDs to all [32 proposed requirements](requirements/registry.json)

### Phase 3 — Conceptual Architecture

- [ ] Develop the ORBIT Universal Core
- [ ] Define entity and identity models
- [ ] Define the relationship model
- [ ] Define the temporal model
- [ ] Define the dynamic state model
- [ ] Define provenance and versioning
- [ ] Define the module architecture
- [ ] Define digital twin composition
- [ ] Develop the extension mechanism
- [x] Document [initial architecture decision records](decisions/README.md) for review

### Phase 4 — Technical Specification

- [ ] Develop the JSON Schema architecture
- [ ] Develop JSON-LD contexts and semantic mappings
- [ ] Specify the Geometry module
- [ ] Specify the Geospatial module
- [ ] Specify the Scheduling module
- [ ] Specify the Execution Planning module
- [ ] Specify the Resources module
- [ ] Specify the Observations module
- [ ] Specify the Simulation module
- [ ] Investigate portable digital twin packages
- [ ] Develop API and event specifications
- [ ] Define conformance requirements. See the [accepted Staging Exchange 0.1.0 profile](specification/profiles/staging-exchange/README.md).

### Phase 5 — Reference Implementation

- [ ] Develop the Python SDK
- [ ] Develop the TypeScript SDK
- [x] Release the [ORBIT conformance validator](https://github.com/open-orbit/orbit-validator/releases/tag/v0.1.0) for Staging Exchange 0.1.0
- [ ] Develop the IFC adapter
- [ ] Develop the Primavera P6 adapter
- [ ] Develop the GIS adapter
- [ ] Develop the Cesium integration
- [ ] Create example projects and test datasets
- [x] Test independent implementations for [Staging Exchange 0.1.0](releases/0.1.0/README.md)

### Phase 6 — Agentic AI Integration

- [ ] Develop a machine-discoverable capability model
- [ ] Create agent-readable entity documentation
- [ ] Develop agent tool specifications
- [ ] Investigate MCP integration
- [ ] Enable semantic search
- [ ] Demonstrate automated constraint analysis
- [ ] Demonstrate agent-based execution planning
- [ ] Develop agent interoperability tests
- [ ] Define permissions and human approvals

### Phase 7 — Scientific Validation & Publication

- [ ] Develop construction case studies
- [ ] Evaluate interoperability quantitatively
- [ ] Evaluate agentic AI compatibility
- [ ] Compare with existing standards
- [ ] Prepare scientific publications
- [ ] Publish the public documentation website
- [ ] Publish the first stable release
- [ ] Engage industry and research partners
