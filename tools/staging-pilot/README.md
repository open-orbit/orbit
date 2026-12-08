# Run the staging-area pilot

Repository contributors maintain this script for the fixed, synthetic
[staging-area fixtures](../../examples/staging-pilot/README.md).
Use Python 3.12, Node.js 22 or later, and a full JDK 21 with `JAVA_HOME`
set. The Java distribution must include the extended character set module.

From the repository root:

```sh
python3.12 -m venv .venv-pilot
. .venv-pilot/bin/activate
python -m pip install -r tools/staging-pilot/requirements.txt -r tools/requirements.txt
npm ci --prefix tools/staging-pilot --ignore-scripts
python tools/staging-pilot/run.py
```

The command emits JSON and exits nonzero when a measurement or expected
diagnostic differs. Pass `--output <new-directory>` to keep the rewritten IFC
and schedule files. The source files remain the inputs for each run.

For the horizontal GIS check, PROJ and Proj4js compare the IFC-derived UTM
point in longitude/latitude and round-trip it in projected metres. The
runner also checks a known point on the UTM zone's central meridian.

The pilot has its own [CI workflow](../../.github/workflows/staging-pilot.yml).
The standard repository checks in [VALIDATION.md](../../VALIDATION.md) require
neither a Node installation nor a Java runtime. See the
[results and scope](../../research/staging-area-results.md).

## Staging Exchange producer and consumer

Run the pilot with `--output <new-directory>` to retain
`staging-exchange.json`. The pilot exports source-scoped IDs, source revisions,
the projected staging point, the activity link and elapsed precedence.
The Python validator checks the output against the draft. A separate
JavaScript reader resolves the links and compares source fields.

The original MSPDI fixture uses working-time lag. The producer explicitly
rejects that lag. A separately identified synthetic variant declares elapsed
hours at the source, is rewritten by MPXJ, and is then eligible for export.
This design exercises both outcomes without substituting clock time for a
work calendar. See the [results](../../research/staging-area-results.md).

## External XER and survey benchmark

After the same dependency setup, run:

```sh
python tools/staging-pilot/external_benchmark.py --fetch
```

This uses `curl` to fetch the two public XER samples into temporary storage and checks their
SHA-256 before reading them. Use `--xer-dir <directory>` to supply unchanged
local copies with the names in the [input manifest](../../examples/external-benchmark/sources.json).
Use `--survey-only` for the offline control check. The pilot workflow runs
the survey check on changes. Its manual `external_xer` option runs the complete
benchmark. See [measured results](../../research/external-benchmark.md).

## Accepted profile checks

The pilot includes two independent producers and writes `staging-exchange.json`
and `staging-exchange-node.json` with version `0.1.0`. The Python and Ajv
validators check both outputs. Both producers reject the original
working-time input. Run the independent fixture suite with
`node --test tools/staging-pilot/staging-conformance.test.mjs`.

## Same-scenario format comparison

Run `python tools/staging-pilot/compare_exchanges.py` after setup to check the
IFC-native, native-files with a crosswalk, and ORBIT paths against a shared
set of fixture facts. See the [comparison](../../research/exchange-comparison.md).
