<p align="center"><img src="docs/brand/orbit-logo.png" width="420" alt="Open ORBIT logo"></p>

# ORBIT specification

[Documentation website](https://open-orbit.github.io/) ·
[Specification](specification/README.md) ·
[Modules](specification/modules/index.json) ·
[Roadmap](ROADMAP.md) ·
[Standards Registry](https://github.com/open-orbit/orbit-registry) ·
[Release 0.1.0](releases/0.1.0/README.md) ·
[Contribute](CONTRIBUTING.md)

ORBIT is an open, modular, JSON-first interoperability specification for the
built environment. The initial use case links model objects, locations and
schedules for construction execution planning. Existing formats remain
sources of truth for their domain data.

## Project progress

<!-- progress:start -->

![14 of 16 milestones complete](docs/figures/progress.svg)

**Completed**

- [Repository foundation, governance and licenses](LICENSE.md)
- [Three P0 repositories initialized](ecosystem.json)
- [Agent discovery and 16 module manifests](specification/modules/index.json)
- [Independent registry and pinned evidence snapshot](registry/snapshot.json)
- [Synthetic IFC, schedule and GIS exchange pilot](research/staging-area-results.md)
- [Staging Exchange 0.1 normative draft and validation fixtures](specification/profiles/staging-exchange/draft-1.md)
- [Ratify Staging Exchange 0.1.0](rfcs/0001-staging-exchange.md)
- [Round-trip representative Primavera XER and surveyed coordinates](research/external-benchmark.md)
- [Expand the evidence review and independent comparisons](research/exchange-comparison.md)
- [Release Staging Exchange 0.1.0 and the independently tested validator](releases/0.1.0/README.md)
- [Publish the composed-twin draft and conformance suite](specification/exchange/README.md)
- [Verify independent SDKs and the MCP prototype](conformance/reference-implementation.md)
- [Publish the Phase 7 evaluation and working manuscript](releases/0.2.0-draft.1/README.md)
- [Publish the English documentation site](docs/README.md)

**Remaining**

- [Ratify and release the broader specification](research/phase-seven/release-scope.md)
- [Run an independent replication or field case with partners](research/phase-seven/partnerships.md)

<!-- progress:end -->

## Architecture

[![ORBIT architecture from source systems through modules and profiles to applications](docs/figures/orbit-system-overview.svg)](docs/architecture.md)

[Module dependency graph](docs/figures/orbit-module-architecture.svg) ·
[Repository architecture](docs/organization.md) ·
[Architecture figures](docs/figures/README.md)

## Choose a starting point

| If you are… | Start here |
| --- | --- |
| Implementing an exchange | [Staging Exchange 0.1.0](specification/profiles/staging-exchange/README.md), [fixtures](examples/staging-exchange/0.1.0/staging-area.json) and the [installable validator](https://github.com/open-orbit/orbit-validator/releases/tag/v0.1.0) |
| Evaluating interoperability | [Pilot measurements](research/staging-area-results.md), [gap assessment](research/gap-review/README.md), [Phase 1 validation plan](research/gap-review/validation-plan.md) and [registry](https://github.com/open-orbit/orbit-registry) |
| Prototyping a composed twin | [Core draft](specification/core/universal-core.md), [module composition](specification/composition.md) and [technical contracts](specification/exchange/README.md) |
| Building or validating an implementation | [Reference implementations](docs/reference-implementations.md) and [verification report](conformance/reference-implementation.md) |
| Connecting an agent | [Agent guide](agent/README.md) and [machine-readable capabilities](agent/capabilities.json) |
| Reproducing the evidence | [Phase 7 results and manuscript](research/phase-seven/README.md) |
| Reviewing project requirements | [Phase 2 baseline](requirements/README.md) and [competency questions](requirements/competency-questions.json) |
| Working with a coding or research agent | [AGENTS.md](AGENTS.md), [orbit.json](orbit.json), [ecosystem.json](ecosystem.json) and [llms.txt](llms.txt) |

## Validate locally

Use Python 3.12 and a virtual environment.

```sh
python -m pip install -r tools/requirements.txt
python tools/check.py
```

See [validation](VALIDATION.md) for individual fixture diagnostics and
[diagram authoring](docs/figures/README.md) to regenerate the graphics.
Staging Exchange 0.1.0 is accepted. The broader ORBIT specification remains in development. See [license terms](LICENSE.md).
