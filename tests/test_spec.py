import json
import pathlib
import unittest

from src.minicad_ai.spec import validate

EXAMPLES = pathlib.Path(__file__).resolve().parent.parent / "examples"


class TestValidate(unittest.TestCase):
    def test_examples_are_valid(self):
        for path in sorted(EXAMPLES.glob("*.spec.json")):
            with self.subTest(path=path.name):
                spec = json.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(validate(spec), [])

    def test_rejects_bad_units_and_sizes(self):
        spec = {"name": "x", "units": "parsec",
                "features": [{"type": "box", "size": [1, -2]}]}
        errors = validate(spec)
        self.assertTrue(any("units" in e for e in errors))
        self.assertTrue(any("positive" in e for e in errors))

    def test_hole_needs_diameter(self):
        spec = {"name": "x", "units": "mm",
                "features": [{"type": "hole", "position": [0, 0]}]}
        self.assertTrue(any("diameter" in e for e in validate(spec)))


if __name__ == "__main__":
    unittest.main()
