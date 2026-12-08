# Architecture figures

## Current ORBIT draft

![ORBIT module architecture with Core at the top and arrows from prerequisites to dependent modules](orbit-module-architecture.svg)

The hierarchical diagram shows the 16 candidate modules and all 20 direct
dependencies in the [module registry](../../registry/modules.json). Each arrow
runs from a prerequisite to the module that depends on it. P0 through P3 show
implementation priority. See the [module register guide](../../specification/modules/README.md)
and [profiles](../../specification/profiles/README.md) for proposed compositions.

## Early design references

These supplied figures record earlier conceptual work under the OCDT working
name. The current draft uses the ORBIT registry for module names and priorities.
The portable package is a research concept. Its illustrated file extension
and contents are provisional. The supplied SVGs have a dark backdrop for
readability. The screenshots preserve their original wording.

| Figure | Subject |
| --- | --- |
| [Overall architecture](references/overall-architecture.svg) | Source systems, adapters, core, services and applications |
| [Modularity](references/modularity.svg) | Early core-and-modules concept |
| [Composition](references/composition.svg) | Project twin composed of asset, process and site twins |
| [Activity semantics](references/cdt-semantics.svg) | Example links among activities, workspaces, assets and observations |
| [Early module priorities](references/module-priorities.png) | Working list of modules and proposed priorities |
| [Portable twin package](references/portable-twin-package.png) | Illustrative manifest and arrangement of exchange files |

See the [license policy](../../LICENSE.md) for the status of supplied figures.
