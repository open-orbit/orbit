# Composed-twin draft conformance

Version `0.2.0-draft.1`. This suite evaluates the proposed Core and module
composition, revision notification shape and portable directory experiment.
The [accepted Staging Exchange 0.1.0 suite](staging-exchange-0.1.0.md)
defines the released profile separately. Passing draft fixtures is evidence
for only the checks and versions reported here.

| Layer | Evidence required |
| --- | --- |
| Structure | A strict JSON reader and the exact declared Draft 2020-12 schemas, including module versions, record kinds and dependencies. Test both an accepted and a rejected input. |
| Local semantics | Resolve source and entity references, check scoped identity, cardinality of directed edges, graph cycles, time/geometry order, and correct typed module relationships. Run the semantic checks after structure passes. |
| Portability | Verify the manifest paths, bytes, media type declarations, snapshot identity and SHA-256. An example payload mismatch produces a stable diagnostic. |
| API, event and semantic views | Validate document contracts, reproduce the JSON-LD example and record verified behaviors. Independent transport and service tests require running deployments. |
| Domain evidence | Report independent positional control, calendar interpretation, field accuracy and cross-tool preservation separately, with versions, tolerance and evidence. |

Report the exact artifact version, declared modules, checker version or commit,
producer or consumer role, fixture set, outcomes and limits. A producer emits
valid snapshots and reports any unsupported mappings. A consumer accepts valid
records for its supported modules, rejects violations, resolves references and
retains declared values it claims to support. Independent conformance requires
a separately implemented producer or consumer and an exchange run with
preservation evidence. This draft provides a repository checker and synthetic
tests for local structure and semantics. Survey accuracy, schedule recalculation,
permissions, operation execution and independent interoperability have their
own evidence requirements.

Use the [machine-readable fixture definitions](../orbit.json) and the
[conformance trace](traceability.json). For example:

```sh
python tools/check.py
python tools/validate.py --example examples/composed-twin/staging-site.json
python tools/validate.py --example examples/portable-package/manifest.json
python tools/validate.py --example examples/revision-event/published.json
```
