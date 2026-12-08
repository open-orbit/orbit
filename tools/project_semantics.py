"""Project a validated composed twin into a local JSON-LD inspection graph."""

import argparse
import json
from pathlib import Path

if __package__:
    from .validate import FORMAT_CHECKER, ROOT, load_composed_snapshot, read_json_file
else:
    from validate import FORMAT_CHECKER, ROOT, load_composed_snapshot, read_json_file


CONTEXT = ROOT / "semantics/context-0.2.0-draft.1.jsonld"


def project(document, graph_id, context):
    snapshot = {
        "@id": graph_id, "@type": "orbit:Snapshot", "twin": document["twinId"],
        "revision": document["revision"], "specificationVersion": document["specificationVersion"],
        "createdAt": document["createdAt"], "module": sorted(document["modules"]),
    }
    if "previousRevision" in document:
        snapshot["previousRevision"] = document["previousRevision"]

    nodes = [snapshot]
    for source in document["sources"]:
        nodes.append({"@id": source["id"], "@type": "prov:Entity",
                      **{name: source[name] for name in ("system", "revision", "uri")}})
    for collection in ("entities", "relationships"):
        for record in document[collection]:
            fields = {key: value for key, value in record.items() if key not in {"id", "kind", "provenance"}}
            if collection == "relationships":
                fields["predicate"] = fields.pop("type")
                fields["from"] = fields.pop("source")
                fields["to"] = fields.pop("target")
            provenance = record["provenance"]
            references = [provenance["source"], *provenance.get("derivedFrom", [])]
            nodes.append({"@id": record["id"], "@type": f"orbit:{record.get('kind', 'Relationship')}",
                          "nativeId": provenance["nativeId"], "wasDerivedFrom": list(dict.fromkeys(references)), **fields})
    return {"@context": context, "@id": graph_id, "@graph": nodes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--graph-id", required=True, help="Absolute IRI dedicated to the snapshot revision graph.")
    args = parser.parse_args()
    if not FORMAT_CHECKER.conforms(args.graph_id, "uri"):
        parser.error("--graph-id must be an absolute URI")
    document, errors = load_composed_snapshot(args.snapshot)
    if errors:
        error = errors[0]
        parser.error(f"{error.code} at {error.file}{error.pointer}: {error.message}")
    existing_ids = {item["id"] for key in ("sources", "entities", "relationships") for item in document[key]}
    if args.graph_id == document["twinId"] or args.graph_id in existing_ids:
        parser.error("--graph-id must be distinct from identifiers in the snapshot")
    print(json.dumps(project(document, args.graph_id, read_json_file(CONTEXT)["@context"]), indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
