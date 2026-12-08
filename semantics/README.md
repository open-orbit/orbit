# Semantic projection

The [JSON-LD 1.1 context](context-0.2.0-draft.1.jsonld) defines stable draft
terms for inspection. The [projection tool](../tools/project_semantics.py)
produces an inline-context document validated from the JSON snapshot. Supply
an absolute graph IRI distinct from the twin and record IDs, and keep the same
IRI for the same immutable revision. The graph contains snapshot metadata, the
source records and entities, and explicit directed relationship nodes.

```sh
python tools/project_semantics.py examples/composed-twin/staging-site.json --graph-id urn:example:projection:site:r2
```

IRIs retain their reference roles, coordinate tuples expand as RDF lists,
and instants use `xsd:dateTime`. Source and explicit derivation references
expand as `prov:wasDerivedFrom`. This is a one-way inspection view; the
versioned JSON snapshot remains the input to the conformance checker. Module
names can be inspected while extension payloads remain in the exchange JSON.
The context provides draft term identifiers. It does not publish an OWL or
SHACL ontology, and expansion needs no network access.

[Projected example](../examples/composed-twin/staging-site.jsonld) ·
[Mappings and limitations](../mappings/README.md) ·
[JSON-LD 1.1](https://www.w3.org/TR/json-ld11/) ·
[PROV-O](https://www.w3.org/TR/prov-o/)
