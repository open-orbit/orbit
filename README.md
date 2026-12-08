![ORBIT — a common language for digital twins in the built environment](docs/figures/orbit-hero.svg)

# ORBIT specification

[Specification](specification/README.md) ·
[Modules](specification/modules/index.json) ·
[Roadmap](ROADMAP.md) ·
[Standards Registry](https://github.com/open-orbit/orbit-registry) ·
[Contribute](CONTRIBUTING.md)

ORBIT is an open, modular, JSON-first interoperability specification for the
built environment. The initial use case links model objects, locations and
schedules for construction execution planning. Existing formats remain
sources of truth for their domain data.

## Implementation progress

<!-- progress:start -->

![9 of 10 milestones complete](docs/figures/progress.svg)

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

**Remaining**

- [Ship a versioned specification and independently tested reference tools](ROADMAP.md)

<!-- progress:end -->

## Architecture

[![ORBIT architecture from source systems through modules and profiles to applications](docs/figures/orbit-system-overview.svg)](docs/architecture.md)

[Module dependency graph](docs/figures/orbit-module-architecture.svg) ·
[Repository architecture](docs/organization.md) ·
[Architecture figures](docs/figures/README.md)

## Choose a starting point

| If you are… | Start here |
| --- | --- |
| Implementing an exchange | [Staging Exchange 0.1.0](specification/profiles/staging-exchange/README.md) and [fixtures](examples/staging-exchange/0.1.0/staging-area.json) |
| Evaluating interoperability | [Pilot measurements](research/staging-area-results.md), [gap assessment](research/gap-review/README.md) and [registry](https://github.com/open-orbit/orbit-registry) |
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
