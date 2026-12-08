# ORBIT agent integration

The experimental agent session works with one operator-selected
`0.2.0-draft.1` snapshot. Use [capabilities.json](capabilities.json) for
capability IDs, required permission, transport and contract paths. Use the
[entity index](entities.json) for record kinds, required fields, local reference
kinds, governing schema and an example. The capabilities link to the
[JSON Schema tool contracts](tools.json) for arguments and results. Those
contracts match the version installed by the reference planner.

## Inspect and plan a construction window

1. Discover the tools allowed by the session. Start with `search_entities`
   for concepts such as “hoist”. The matches provide record IDs, matching
   terms, related records and source references.
2. Use `inspect_entity` to trace evidence to a specific snapshot revision.
   Use `analyze_work_package` to see overlapping workspaces, applicable
   restrictions and resource shortfalls, as well as unresolved evidence.
3. An operator can enable `propose_work_window`. Supply up to eight candidate
   windows. The reference planner evaluates transitions of equal duration,
   preserves each result, and selects the earliest candidate within the tested
   constraints. A result tied to a proposal digest requires separate review.
4. A trusted host may evaluate a human review outside the tool interface. The
   simulation binds the human identity, exact proposal, exact snapshot,
   requested action and validity window and recomputes constraints. The
   review returns a simulation disposition and audit data.

| Permission | How it is granted | Scope |
| --- | --- | --- |
| `read` | Default for the local session | Search, inspect and analyze the selected snapshot |
| `propose` | Operator opts in when starting the session | Produce a reviewable window proposal |
| `approve-proposals` | The host independently authenticates and authorizes a human reviewer | Evaluate a separate approval for simulation |

The [permission model](permissions.json) enumerates the actions and decision
checks. The transport has no execution action. The local review fixture uses a
trusted host identity supplied by its test harness. Production authentication,
authority delegation, audit retention and transactional mutation need separate
contracts and review.

## Try the transport

Use the [Planner](https://github.com/open-orbit/orbit-planner), or configure a
local [MCP server](https://github.com/open-orbit/orbit-mcp) with the snapshot
path and the optional `--allow-proposals` flag. The server uses stdio and
advertises the supported input and output schemas. An official Python client
and independent Node JSON-RPC client exercise discovery, structured results,
proposal and denied calls. The [recorded run](../conformance/reference-implementation.md)
includes the synthetic expected outcomes and the exact implementation pins.
