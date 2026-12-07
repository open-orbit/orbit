# Tests

Repository contributors maintain regression tests for the validator. The tests use
Python's standard library and isolated repository copies to exercise failure paths.
Run `python tools/check.py` or `python -m unittest discover -s tests -v` from the root.
See [VALIDATION.md](../VALIDATION.md).
