"""Full checks. Requires jsonschema and the Z3 executable or system library."""
from fractions import Fraction
from pathlib import Path
from unittest.mock import patch
import tempfile
import unittest

from jsonschema import Draft202012Validator
from reference.claim import check_claim
from reference.fringe import read, read_text
from reference.interchange import load_json, to_json
from reference.regions import Invalid, Unsupported, Unresolved
from reference.verify import compare, patterns, validate

ROOT = Path(__file__).resolve().parents[1]
EX = ROOT / "examples"
CONF = ROOT / "conformance"
EXPECTED = load_json(CONF / "expected/queries.json")
REJECT = load_json(CONF / "rejections.json")


class Verification(unittest.TestCase):
    def test_verified_examples_and_patterns(self):
        for key, case in EXPECTED.items():
            with self.subTest(file=key):
                d = read(EX / (key+".fringe"))
                if "patterns" in case:
                    self.assertEqual(patterns(d), case["patterns"])
                else:
                    validate(d)

    def test_geometry_invalid(self):
        for key in REJECT["geometry_invalid"]:
            with self.subTest(file=key), self.assertRaises(Invalid):
                validate(read(CONF / key))

    def test_false_and_empty(self):
        base = ("fringe 1\nfield Q\nparameters t\nregion A=false\n"
                "region B=t^2==1\ncolumns A\nrows A\nmatrix sparse\nend\n")
        # B is an unused, nonmonotone definition. There are no nonzero entries.
        self.assertEqual(patterns(read_text(base)), ["01"])
        with self.assertRaises(Invalid):
            validate(read_text(base.replace("sparse", "sparse\n1 1 1")))

    def test_no_conclusion_on_solver_failure(self):
        d = read(EX / "basic/interval.fringe")
        with patch("reference.verify.shutil.which", return_value=None):
            with patch("reference.verify.find_library", return_value=None):
                with self.assertRaises(Unresolved):
                    validate(d)
            with patch("reference.verify._library", return_value="unknown unknown unknown"):
                with self.assertRaises(Unresolved):
                    validate(d)

    def test_chord_bound_and_file_binding(self):
        a = EX / "semialgebraic/parabola.fringe"
        b = EX / "comparison/chords.fringe"
        record = load_json(EX / "comparison/claim.json")
        self.assertEqual(record["epsilon"], "1/24")
        self.assertTrue(check_claim(record, a, b))
        self.assertFalse(check_claim({**record, "epsilon": "1/25"}, a, b))
        with tempfile.TemporaryDirectory() as tmp:
            altered = Path(tmp) / "altered.fringe"
            altered.write_bytes(a.read_bytes() + b"\n")
            self.assertEqual(read(a), read(altered))
            with self.assertRaisesRegex(Invalid, "sha256 mismatch"):
                check_claim(record, altered, b)
        with self.assertRaises(Unsupported):
            check_claim({**record, "scope": "window"}, a, b)
        with self.assertRaises(Invalid):
            check_claim({**record, "epsilon": "-1"}, a, b)

    def test_box_and_row_shift(self):
        a, b = (read(EX / "comparison" / (f+".fringe")) for f in ["clipped", "grid"])
        self.assertTrue(compare(a, b, Fraction(1, 2)))
        for x in range(-2, 3):
            for y in range(5):
                p = (Fraction(x, 2), Fraction(y, 2))
                self.assertEqual(a.at(p), b.at(p))
        text = (EX / "basic/interval.fringe").read_text()
        a, b = read_text(text), read_text(text.replace("t < 2", "t < 3"))
        self.assertTrue(compare(a, b, 1))
        self.assertFalse(compare(b, a, Fraction(99, 100)))
        with self.assertRaises(Invalid):
            compare(a, read_text(text.replace("field Q", "field Fp 2")), 1)

    def test_schema(self):
        schema = load_json(ROOT / "spec/geometric-fringe.schema.json")
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema)
        for key in EXPECTED:
            validator.validate(to_json(read(EX / (key+".fringe"))))
        data = load_json(EX / "interop/two-columns.json")
        validator.validate(data)
        self.assertFalse(validator.is_valid({**data, "extra": 0}))
        self.assertFalse(validator.is_valid({**data, "phi": {"columns": [0]}}))
        self.assertFalse(validator.is_valid({**data, "regions": {"u": {"sin": []}}}))


if __name__ == "__main__":
    unittest.main()
