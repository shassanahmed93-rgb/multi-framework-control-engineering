import json
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]

class ControlSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads((ROOT / "schemas/control.schema.json").read_text(encoding="utf-8"))
        cls.controls = json.loads((ROOT / "controls/controls.json").read_text(encoding="utf-8"))
        cls.validator = Draft202012Validator(cls.schema['items'])

    def test_catalogue_has_25_valid_controls(self):
        self.assertEqual(len(self.controls), 25)
        for control in self.controls:
            with self.subTest(control=control.get("id")):
                self.assertEqual(list(self.validator.iter_errors(control)), [])

    def test_missing_owner_is_rejected(self):
        control = dict(self.controls[0])
        control.pop("owner")
        self.assertTrue(list(self.validator.iter_errors(control)))

    def test_invalid_identifier_is_rejected(self):
        control = dict(self.controls[0], id="iam-1")
        self.assertTrue(list(self.validator.iter_errors(control)))

    def test_unknown_property_is_rejected(self):
        control = dict(self.controls[0], undocumented_field="not allowed")
        self.assertTrue(list(self.validator.iter_errors(control)))

    def test_control_ids_are_unique(self):
        ids = [control["id"] for control in self.controls]
        self.assertEqual(len(ids), len(set(ids)))

if __name__ == "__main__":
    unittest.main()
