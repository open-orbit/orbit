# Proposed architecture

| Layer | Responsibility |
| --- | --- |
| Existing sources | BIM, CAD, GIS, schedules, IoT, reality capture, ERP and common data environments |
| Adapters | Translate and link source records while preserving identifiers and provenance |
| Universal Core | Investigate identity, entities, relationships, time, state, provenance, representations, versioning and composition |
| Domain modules | Add bounded semantics around shared concepts |
| Interoperability services | Explore validation, packaging, APIs and exchange |
| Applications | Apply profiles to planning, production control, infrastructure and operations |

The [module registry](../registry/modules.json) separates priority from maturity.
Its dependencies are hypotheses for review. See the
[profiles](../specification/profiles/README.md) for candidate compositions.

A physical system exists independently of its digital representations.
An observation records evidence with a source and time. An inference is derived
and should identify supporting evidence and method. Plans express intended
states. Simulations express hypothetical scenarios. A decision records a choice.
Authorization for actions belongs to the responsible system and its operator.
These distinctions are described in the [glossary](../GLOSSARY.md) and need
formal modeling before conformance can be defined.

External representations such as IFC, glTF, point clouds, images, rasters and
simulation files can be referenced without embedding large binaries in JSON.
Reference resolution, media types, integrity and access controls remain design topics.

## Architecture figures

![Radial view of the ORBIT module dependencies, with Core at the centre](figures/orbit-module-architecture.svg)

See the [figure index](figures/README.md) for the overall architecture,
composition, activity semantics and portable package sketches.
