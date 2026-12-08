# Reference implementations

The [ecosystem](../ecosystem.json) and [implementation pins](../agent/implementation-lock.json)
locate each independently versioned reference artifact. The draft tools use
`0.2.0-draft.1`; the SDKs also support released Staging Exchange `0.1.0`.

| Artifact | Available workflow |
| --- | --- |
| [Python SDK](https://github.com/open-orbit/orbit-python) | Offline load, schema and record checks, ID resolution and JSON inspection |
| [TypeScript SDK](https://github.com/open-orbit/orbit-typescript) | Independently implemented Node.js client and CLI with the same fixture outcomes |
| [Standalone validator](https://github.com/open-orbit/orbit-validator/releases/tag/v0.1.0) | Accepted Staging Exchange `0.1.0`; the SDKs and canonical checker validate the composed-twin draft |
| [Adapters](https://github.com/open-orbit/orbit-adapters) | Read IFC placement and explicit CRS, P6 XER activity and dependency evidence, or RFC 7946 horizontal controls. Export spatial records for the viewer. |
| [Cesium viewer](https://github.com/open-orbit/orbit-viewer) | Inspect asset points, workspace footprints, CRS, record IDs and revisions in a local browser |
| [Synthetic example projects](https://github.com/open-orbit/orbit-examples) | Staging, source interchange and agent planning, with file hashes and expected observations |
| [Planner](https://github.com/open-orbit/orbit-planner) and [MCP transport](https://github.com/open-orbit/orbit-mcp) | Structured read, local semantic search, constraint findings and work-window proposals for a reviewed simulation |

For Phase 5 use the [source interchange example](https://github.com/open-orbit/orbit-examples/tree/main/cases/source-interchange).
The IFC adapter requires an explicit mapped projected CRS in metres. The P6
adapter retains raw dependency evidence and needs a confirmed time-basis policy
before producing a lag record. GIS uses longitude and latitude for RFC 7946
and an explicit target CRS on import. The viewer displays that mapped layer.

For Phase 6 use the [agent guide](../agent/README.md). It describes discovery,
permissions and the local planning case. See the [verification report](../conformance/reference-implementation.md)
for reproduction commands and run scope.
