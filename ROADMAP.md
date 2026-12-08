# Roadmap

The [structured roadmap](docs/roadmap.json) records deliverables, dependencies,
maturity and open questions. Phases can overlap as evidence becomes available.

| Phase | Deliverable | Status |
| --- | --- | --- |
| 0. Project Foundation | Scaffold, registries, experimental exchange and automated repository checks. | under review |
| 1. Standards Landscape and Registry | Verified source records and requirement coverage matrix. | in progress |
| 2. Requirements Engineering | Stakeholders, scenarios and a traceable requirements baseline. | under review |
| 3. Conceptual Architecture | Universal Core, versioned composition and proposed architecture decisions. | under review |
| 4. Technical Specification | Versioned composed-twin draft, module schemas, exchange interfaces and conformance suite. | under review |
| 5. Reference Implementation | Independently tested SDKs, validator, input adapters, viewer and example datasets. | under review |
| 6. Agentic AI Integration | Discoverable agent tools, a local MCP prototype, constraint evidence and reviewable proposals. | under review |
| 7. Scientific Validation and Publication | Three cases, quantitative evidence, manuscript and public documentation. | under review |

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

The [architecture baseline](docs/architecture.md) is complete for review in
[RFC 0002](rfcs/0002-composed-twin.md).

- [x] Develop the [ORBIT Universal Core](specification/core/universal-core.md)
- [x] Define entity and identity models
- [x] Define the relationship model
- [x] Define the temporal model
- [x] Define the [dynamic state model](specification/modules/state/specification.md)
- [x] Define provenance and versioning
- [x] Define the [module architecture](specification/modules/README.md)
- [x] Define [digital twin composition](specification/composition.md)
- [x] Develop the extension mechanism
- [x] Document proposed [identity and time](decisions/ORBIT-ADR-0011.md) and [composition and extensions](decisions/ORBIT-ADR-0012.md) decisions

### Phase 4 — Technical Specification

The [technical baseline](specification/exchange/README.md) is `0.2.0-draft.1`.
The proposed contracts have executable checks and await normative review.

- [x] Develop the [JSON Schema architecture](schemas/README.md)
- [x] Develop [JSON-LD contexts and semantic mappings](semantics/README.md)
- [x] Specify [Geometry](specification/modules/geometry/specification.md)
- [x] Specify [Geospatial](specification/modules/spatial/specification.md)
- [x] Specify [Scheduling](specification/modules/scheduling/specification.md)
- [x] Specify [Execution Planning](specification/modules/execution/specification.md)
- [x] Specify [Resources](specification/modules/resources/specification.md)
- [x] Specify [Observations](specification/modules/observations/specification.md)
- [x] Specify [Simulation](specification/modules/simulation/specification.md)
- [x] Investigate [portable digital twin packages](specification/exchange/portable-package.md)
- [x] Develop [API and event specifications](specification/exchange/api-events.md)
- [x] Define [draft conformance requirements](conformance/composed-twin-0.2.0-draft.1.md). The [accepted Staging Exchange 0.1.0 profile](specification/profiles/staging-exchange/README.md) has its own suite.

### Phase 5 — Reference Implementation

The [reference baseline](docs/reference-implementations.md) is implemented.
The [verification report](conformance/reference-implementation.md) records tested versions and scope.

- [x] Develop the [Python SDK](https://github.com/open-orbit/orbit-python)
- [x] Develop the [TypeScript SDK](https://github.com/open-orbit/orbit-typescript)
- [x] Release the [ORBIT conformance validator](https://github.com/open-orbit/orbit-validator/releases/tag/v0.1.0) for Staging Exchange 0.1.0
- [x] Develop the [IFC placement adapter](https://github.com/open-orbit/orbit-adapters)
- [x] Develop the [Primavera P6 XER adapter](https://github.com/open-orbit/orbit-adapters)
- [x] Develop the [GIS adapter](https://github.com/open-orbit/orbit-adapters)
- [x] Develop the [Cesium integration](https://github.com/open-orbit/orbit-viewer)
- [x] Create [example projects and test datasets](https://github.com/open-orbit/orbit-examples)
- [x] Test [independent implementations](conformance/reference-implementation.md) for Staging Exchange 0.1.0 and composed-twin 0.2.0-draft.1

### Phase 6 — Agentic AI Integration

The [agent prototype](agent/README.md) demonstrates read and proposal capabilities with separate human review.

- [x] Develop the [capability model](agent/capabilities.json)
- [x] Create [agent-readable entity documentation](agent/entities.json)
- [x] Define [agent tool inputs and outputs](agent/tools.json)
- [x] Investigate [MCP integration](https://github.com/open-orbit/orbit-mcp) over local stdio
- [x] Enable [local semantic search](https://github.com/open-orbit/orbit-planner)
- [x] Demonstrate [automated constraint analysis](conformance/reference-implementation.md)
- [x] Demonstrate [agent-based execution planning proposals](conformance/reference-implementation.md)
- [x] Exercise [agent interoperability](https://github.com/open-orbit/orbit-mcp/tree/main/tests) with independent clients
- [x] Define [permissions and human approvals](agent/permissions.json)

### Phase 7 — Scientific Validation & Publication

- [x] Develop and document three [construction cases](research/phase-seven/README.md#cases)
- [x] Quantify preservation in the [pinned interoperability evaluation](research/phase-seven/results.json)
- [x] Evaluate agent-interface compatibility with [scripted tasks and approval controls](research/phase-seven/README.md#metrics-and-controls)
- [x] Compare existing [standards and research baselines](research/phase-seven/standards-comparison.md)
- [x] Prepare a [working manuscript](research/phase-seven/manuscript.md) and [reproduction instructions](research/phase-seven/README.md#reproduce)
- [x] Publish the [public documentation website](https://open-orbit.github.io/)
- [ ] Publish the first broader stable release after the [scope and approval decision](research/phase-seven/release-scope.md).
- [ ] Engage industry and research partners. The [replication invitation and candidate channels](research/phase-seven/partnerships.md) are public and participation is open.
