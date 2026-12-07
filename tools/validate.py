"""Validate the repository paths, draft schemas, and indexed fixtures."""

import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError

ROOT = Path(__file__).resolve().parents[1]


def repository_file(relative_path):
    path = (ROOT / relative_path).resolve()
    if not path.is_relative_to(ROOT) or not path.is_file():
        raise ValueError(f"Invalid repository file: {relative_path}")
    return path


def read_json(relative_path):
    return json.loads(repository_file(relative_path).read_text(encoding="utf-8"))


def main():
    index = read_json("repository-index.json")
    for path in index["entryPoints"].values():
        repository_file(path)
    for decision in index["decisions"]:
        repository_file(decision["path"])
    for key in ("script", "requirements"):
        repository_file(index["validation"][key])

    for specification in index["specifications"]:
        repository_file(specification["document"])
        schema_path = specification["schema"]
        schema = read_json(schema_path)
        if schema.get("$schema") != Draft202012Validator.META_SCHEMA["$id"]:
            raise ValueError(f"{schema_path}: expected Draft 2020-12")
        try:
            Draft202012Validator.check_schema(schema)
        except SchemaError as error:
            raise ValueError(f"{schema_path}: {error.message}") from error
        validator = Draft202012Validator(schema)

        for fixture in specification["fixtures"]:
            path = fixture["path"]
            errors = list(validator.iter_errors(read_json(path)))
            expected = [] if fixture["valid"] else [fixture["expectedKeyword"]]
            actual = [error.validator for error in errors]
            if actual != expected:
                details = "; ".join(error.message for error in errors)
                raise ValueError(f"{path}: expected {expected}, got {actual}. {details}")
            print(f"PASS {path}")

    print("Repository validation passed.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as error:
        sys.exit(f"Validation failed: {error}")
