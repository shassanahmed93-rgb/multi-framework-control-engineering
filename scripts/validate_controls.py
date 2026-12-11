"""Validate the control catalogue against its JSON Schema and cross-record rules."""
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "control.schema.json"
CONTROLS_PATH = ROOT / "controls" / "controls.json"

def main() -> int:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    controls = json.loads(CONTROLS_PATH.read_text(encoding="utf-8"))
    errors = sorted(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(controls),
                    key=lambda e: (list(e.path), e.message))
    if not isinstance(controls, list):
        print("ERROR: controls.json must contain a JSON array.")
        return 1
    ids = [item.get("id") for item in controls if isinstance(item, dict)]
    if len(ids) != len(set(ids)):
        errors.append(type("DuplicateError", (), {"absolute_path": [], "message": "Control IDs must be unique."})())
    if len(controls) != 25:
        errors.append(type("CountError", (), {"absolute_path": [], "message": f"Expected 25 controls, found {len(controls)}."})())
    if errors:
        for error in errors:
            path = ".".join(str(part) for part in getattr(error, "absolute_path", [])) or "<root>"
            print(f"ERROR at {path}: {error.message}")
        return 1
    print(f"Validated {len(controls)} controls against JSON Schema.")
    print(f"Unique control IDs: {len(set(ids))}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
