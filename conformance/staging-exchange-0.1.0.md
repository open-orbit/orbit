# Staging Exchange 0.1.0 verification

The versioned suite tests the five structural clauses of
[Staging Exchange](../specification/profiles/staging-exchange/README.md).
The same schema constraints apply to historical draft.1 fixtures under their
own exact version marker.

| Evidence | Check |
| --- | --- |
| Canonical fixtures | Python jsonschema and the separate JavaScript Ajv implementation each accept the conforming file and reject seven intentionally invalid files for each version. |
| Strict input | Both validators reject duplicate JSON keys. The JavaScript suite also tests escaped duplicate names and unsupported version markers. |
| Independent production | Python uses IfcOpenShell and the MPXJ-rewritten MSPDI input. JavaScript uses web-ifc and parses the alternate elapsed MSPDI input independently. Both generate the same 0.1.0 document data. |
| Cross-validation | The Python and JavaScript readers validate both produced files. The JavaScript view returns the resolved source revisions, spatial axes, native activity identity, precedence direction and lag. |
| Spatial evidence | The [external benchmark](../research/external-benchmark.md) reproduces a published survey mark and validates the synthetic IFC placement in both IFC readers. |

```sh
python tools/check.py
npm ci --prefix tools/staging-pilot --ignore-scripts
node --test tools/staging-pilot/staging-conformance.test.mjs
python tools/staging-pilot/run.py
```

See [pilot setup](../tools/staging-pilot/README.md) for the Python dependencies,
Node and Java requirements and [recorded observations](staging-exchange-0.1.0-observations.json)
for the cross-tool output. The suite evaluates the specified fixtures and
cross-tool example. Working calendars, production workloads, arbitrary-precision
numbers across language runtimes and project-wide implementation certification
need their own evidence.
