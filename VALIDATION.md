# Validation

Use Python 3.10 or newer from the repository root. The CI runtime is Python 3.12.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r tools/requirements.txt
python tools/check.py
```

Run just repository validation with `python tools/validate.py`. For automation,
use `python tools/validate.py --format json`. The JSON response contains an
`ok` boolean and an `errors` array with repository-relative `file`, JSON
`pointer` (or `/line/N` for links), diagnostic `code` and readable `message`.
The command exits nonzero for an unexpected validation result.

The validator checks strict JSON, Draft 2020-12 schemas, registries, trace IDs,
module and profile dependencies, repository-relative paths and Markdown file
links. Fixture expectations are recorded in [the manifest](orbit.json).
Expected failures count as passing checks for negative fixtures. The experimental
validator also checks entity IDs and links within the exchange.

After dependencies are installed, checks run offline. Schemas and their references
load from repository files. External representation URIs and bibliography URLs are
never fetched. External links, Markdown fragment anchors, and scientific claims
require review. See [tests](tests/README.md) for the regression suite.

Run an individual fixture against its indexed specification to observe its raw
result. The first command exits 0. The second exits 1 with `schema.required`.

```sh
python tools/validate.py --example examples/experimental-staging-area.json
python tools/validate.py --example examples/experimental-missing-version.json --format json
```

The full check also validates ecosystem and module discovery, verifies the
registry snapshot hashes and detects stale README milestone graphics.

Validate an externally generated Staging Exchange document with the
same schema and semantic rules as the registered fixtures.

```sh
python tools/validate.py --staging-exchange /path/to/staging-exchange.json --format json
```

The [composed-twin draft suite](conformance/composed-twin-0.2.0-draft.1.md)
checks the proposed snapshot, event and package directory. Validate an
externally generated draft snapshot by its own marker:

```sh
python tools/validate.py --composed-twin /path/to/snapshot.json --format json
python tools/validate.py --example examples/portable-package/manifest.json
```

Repository tests expand the JSON-LD graph and validate the OpenAPI contract
with resolvers restricted to local schema resources. The fixture tree uses
synthetic data. Field accuracy and receiving-system behavior need independent
evidence.
