# Reference implementation and agent exchange evidence

The [recorded run](phase-five-six-results.json) pins the wire specification.
The [implementation lock](../agent/implementation-lock.json) pins each SDK,
adapter, example, viewer and agent transport. CI fetches those exact public
commits before reproducing the report.

| Check | Observed result |
| --- | --- |
| Staging Exchange `0.1.0` | Python and TypeScript agreed on one accepted and seven rejected fixtures. The passing inspection values matched. |
| Composed twin `0.2.0-draft.1` | Python and TypeScript agreed on two accepted and seven rejected fixtures. Their passing inspections matched, including CRS references, precedence and observation evidence. |
| Synthetic source exchange | The IFC and GIS paths agreed within 1 mm. The P6 synthetic mapping retained 60 working minutes when its lag policy was provided. The SDKs inspected the same combined three-source snapshot and cross-source link. The viewer consumed a point and a polygon. |
| Two published P6 exports | The separately hash-checked originals each retained 45 native activities. The clinic export exposed 84 dependency records and the warehouse exposed 65. The new adapter preserved their raw lag fields and left the lag basis unconfirmed. See the [previous benchmark source pins](../examples/external-benchmark/sources.json). |
| Agent discovery and transport | The reference planner and independent Node MCP client agreed on the selected candidate. The official Python MCP client checked the default permissions and structured results. |
| Review policy | The candidate at `11:00–13:00 UTC` passed the supported test constraints. The valid human decision produced a simulation disposition and the expired decision was denied. The snapshot remained unmodified. |

The experiment demonstrates implementation behavior on the named fixtures and
published XER evidence. Production survey accuracy, full working calendars,
independent deployments and cross-organization conformance require their own
runs. The [Phase 1 validation plan](../research/gap-review/validation-plan.md)
defines the broader five-domain research comparison.

```sh
python tools/fetch_reference_repos.py /tmp/orbit-reference
python -m pip install /tmp/orbit-reference/orbit-python /tmp/orbit-reference/orbit-adapters /tmp/orbit-reference/orbit-planner /tmp/orbit-reference/orbit-mcp
npm --prefix /tmp/orbit-reference/orbit-typescript ci --ignore-scripts
npm --prefix /tmp/orbit-reference/orbit-typescript run build
python tools/run_reference_demo.py /tmp/orbit-reference
```
