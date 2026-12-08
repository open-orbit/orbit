<img src="docs/brand/orbit-logo.png" width="96" alt="Open ORBIT logo">

# Open ORBIT

ORBIT is an open specification for exchanging construction digital twin data.
Its first profile links a model object, its location and the schedule activity
that uses it. In the [staging-area example](examples/staging-exchange/0.1.0/staging-area.json),
those links tell a planner where a delivery goes and when it can start.

[Documentation website](https://open-orbit.github.io/) ·
[Specification](specification/README.md) ·
[Research and replication](research/phase-seven/README.md) ·
[Standards Registry](https://github.com/open-orbit/orbit-registry)

| Version | Scope and status |
| --- | --- |
| [Staging Exchange 0.1.0](releases/0.1.0/README.md) | Accepted profile for a staging location and its delivery schedule. |
| [Composed Twin 0.2.0-draft.1](releases/0.2.0-draft.1/README.md) | Draft for review, with a wider set of modules and reproducible research results. |

## Project progress

<!-- progress:start -->

![14 of 16 milestones complete](docs/figures/progress.svg)

**Remaining**

- [Ratify and release the broader specification](research/phase-seven/release-scope.md)
- [Run an independent replication or field case with partners](research/phase-seven/partnerships.md)

<details>
<summary>Completed milestones</summary>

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

</details>

<!-- progress:end -->

See the [roadmap](ROADMAP.md) for the full delivery checklist.

## Work with ORBIT

| Task | Starting point |
| --- | --- |
| Check an exchange file | [Staging profile](specification/profiles/staging-exchange/README.md), [JSON Schema](schemas/staging-exchange-0.1.0.schema.json) and [validator](https://github.com/open-orbit/orbit-validator/releases/tag/v0.1.0) |
| Build an integration | [Reference implementations](docs/reference-implementations.md), [module index](specification/modules/index.json) and [draft exchange contracts](specification/exchange/README.md) |
| Reproduce the results | [Construction cases and methods](research/phase-seven/README.md), [working manuscript](research/phase-seven/manuscript.md) and [research gap assessment](research/gap-review/README.md) |

<details>
<summary>Architecture diagram</summary>

[![ORBIT architecture from source systems through modules and profiles to applications](docs/figures/orbit-system-overview.svg)](docs/architecture.md)

[Module dependencies](docs/figures/orbit-module-architecture.svg) ·
[Repository structure](docs/organization.md) ·
[Other figures](docs/figures/README.md)

</details>

## Contribute

Start with the [contribution guide](CONTRIBUTING.md) and [validation guide](VALIDATION.md).
Use Python 3.12 and a virtual environment for the repository checks.

```sh
python -m pip install -r tools/requirements.txt
python tools/check.py
```

[Repository manifest](orbit.json) · [Agent guide](AGENTS.md) ·
[Reading list](llms.txt) · [Licenses](LICENSE.md)
