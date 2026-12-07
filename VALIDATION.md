# Validation

From the repository root, use Python 3.10 or later and a virtual environment.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r tools/requirements.txt
python tools/validate.py
```

The command checks indexed paths, validates each draft schema against its
metaschema, and runs every registered fixture. A positive fixture must produce
zero schema errors. A negative fixture must produce exactly one error with its
declared `expectedKeyword`. Failures exit nonzero. Once dependencies are
installed, validation runs locally without fetching ORBIT artifacts.

These checks cover record structure. Project-level semantics such as
identifier uniqueness require future rules.
