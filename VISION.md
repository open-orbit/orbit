# Vision

ORBIT aims to reduce information fragmentation across architecture, engineering,
construction and operations. Models, data, assets, processes, resources,
observations and simulations should participate in interoperable digital twin
ecosystems. IFC, BIM, GIS, existing ontologies and commercial platforms are
integration targets, with their domain semantics retained.

## Design principles

- Develop open software and specifications, with terms settled before publication.
- Work specification-first and keep normative artifacts separate from implementations.
- Prefer JSON for exchange and allow other representations through explicit references.
- Reuse established standards and keep the core modular and extensible.
- Make semantics explicit, readable by people, and discoverable and checkable by agents.
- Preserve provenance, traceability and reproducibility. Maintain compatibility where feasible.
- Keep authoritative observations, inferred states, plans and simulated scenarios distinct.
- Keep the specification independent of vendors, databases, clouds, languages, LLMs
  and agent orchestration frameworks.
- Require human oversight for consequential decisions and physical-world actions.

Repository agents use [AGENTS.md](AGENTS.md) to develop and research the project.
Agents consuming twin data need machine-readable semantics, provenance and
conformance evidence to support analysis and planning. An agent may propose a plan
or identify a constraint using twin data. Authorized people or systems decide
whether to act within their own approval processes.

See the [proposed architecture](docs/architecture.md) and
[research agenda](research/README.md).

See [the repository license policy](LICENSE.md) for approved terms.
