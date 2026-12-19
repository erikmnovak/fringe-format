"""Checks that need only the Python standard library."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import tempfile
import unittest

from reference.fringe import read, read_text, read_bytes, rank
from reference.interchange import from_json, load_json, to_json
from reference.regions import Invalid, Unsupported

ROOT = Path(__file__).resolve().parents[1]
EX = ROOT / "examples"
CONF = ROOT / "conformance"
EXPECTED = load_json(CONF / "expected/queries.json")
REJECT = load_json(CONF / "rejections.json")


def point(s):
    return tuple(map(F, s.split(",")))


def example(name):
    return read(EX / (name + ".fringe"))


class Corpus(unittest.TestCase):
    def test_examples_and_rejections_are_indexed(self):
        files = {f.relative_to(EX).with_suffix("").as_posix() for f in EX.rglob("*.fringe")}
        self.assertEqual(files, set(EXPECTED))
        paths = {f.relative_to(CONF).as_posix() for f in CONF.rglob("*.fringe")}
        self.assertEqual(paths, set().union(*REJECT.values()))
        self.assertEqual(len(paths), sum(map(len, REJECT.values())))

    def test_known_dimensions_and_map_ranks(self):
        for key, expected in EXPECTED.items():
            d = example(key)
            for p, dim in expected["at"]:
                with self.subTest(file=key, at=p):
                    self.assertEqual(d.at(point(p))["dimension"], dim)
            for p, q, r in expected["maps"]:
                with self.subTest(file=key, source=p, target=q):
                    self.assertEqual(d.between(point(p), point(q))["rank"], r)

    def test_maps_in_row_coordinates(self):
        for case in load_json(CONF / "expected/projections.json"):
            d = example(case["file"])
            p, q = point(case["from"]), point(case["to"])
            cp, rp = d.mask(p)
            self.assertEqual(list(cp), case["columns"])
            m = d.between(p, q)
            for k in ("source_rows", "target_rows", "projection"):
                self.assertEqual(list(m[k]), case[k])
            vectors = [[d.entries.get((rp[i-1], col), 0) for i in m["projection"]]
                       for col in cp]
            self.assertEqual(vectors, case["projected_columns"])

    def test_round_trips(self):
        for key in EXPECTED:
            with self.subTest(file=key):
                original = example(key)
                for sparse in (False, True):
                    self.assertEqual(read_text(original.text(sparse)), original)
                obj = to_json(original)
                translated = from_json(obj)
                self.assertEqual(to_json(translated), obj)
                self.assertEqual(read_text(translated.text()), translated)
        companion = load_json(EX / "interop/two-columns.json")
        self.assertEqual(to_json(example("semialgebraic/two-columns")), companion)
        self.assertEqual(from_json(companion).parameters, ("x1", "x2"))
        self.assertEqual(companion["phi"]["columns"][1][1], [1, "-1/1"])

    def test_parser_outcomes(self):
        for stage, error in [("parse_invalid", Invalid), ("unsupported", Unsupported)]:
            for key in REJECT[stage]:
                with self.subTest(file=key), self.assertRaises(error):
                    read(CONF / key)
        for key in REJECT["geometry_invalid"]:
            read(CONF / key)

    def test_geometry_and_field_are_independent(self):
        a = example("semialgebraic/two-columns")
        b = example("algebra/two-columns-f2")
        self.assertEqual(example("algebra/sparse"), a)
        self.assertEqual(a.columns, ("U", "U"))
        self.assertEqual(a.regions, b.regions)
        self.assertEqual(b.entries[2, 2], 1)
        p, q = point("-1/4,1/16"), point("0,1/4")
        self.assertEqual(a.mask(p), b.mask(p))
        self.assertEqual(a.at(p)["dimension"], 2)
        self.assertEqual(b.at(p)["dimension"], 1)
        weak = read_text((EX / "semialgebraic/two-columns.fringe").read_text()
                         .replace("4*y < 1", "4*y <= 1"))
        self.assertEqual(weak.between(p, q)["rank"], 2)
        self.assertEqual(a.between(p, q)["rank"], 1)

    def test_composition_and_square(self):
        d = example("algebra/three-births")
        a, b, c, z = (1, 1), (3, 1), (1, 2), (3, 2)
        for middle in (b, c):
            first = d.between(a, middle)["projection"]
            second = d.between(middle, z)["projection"]
            self.assertEqual([first[i-1] for i in second], d.between(a, z)["projection"])
        for p in (a, b, c, z):
            self.assertEqual(d.between(p, p)["rank"], d.at(p)["dimension"])
        with self.assertRaises(Invalid):
            d.between(b, c)
        for bad in [(1,), (0.0, 0)]:
            with self.assertRaises(Invalid):
                d.at(bad)


class Syntax(unittest.TestCase):
    def test_physical_records(self):
        data = ("# π\nfringe 1\nfield Q\nparameters\tt\nregion t=(\n"
                "   t >= 0 # comment with stray )\n\n)\nregion D=true\n"
                "columns t\nrows D\nmatrix sparse\n01 1 +4/6\nend")
        a = read_text(data)
        self.assertEqual(a, read_bytes(data.replace("\n", "\r\n").encode()))
        self.assertEqual(a.entries, {(1, 1): F(2, 3)})
        for broken in (data.replace("\n", "\r"), data+"\x00", "\ufeff"+data,
                       data.replace("parameters\t", "parameters\u00a0"),
                       data.replace("D=true", "D=t"),
                       data.replace("region t=(", "region t=")):
            with self.assertRaises(Invalid):
                read_text(broken)
        with self.assertRaises(Invalid):
            read_bytes(b"\xff")

    def test_exact_expressions(self):
        template = (EX / "basic/interval.fringe").read_text()
        def test(formula):
            return read_text(template.replace("t >= 0", formula))
        for expr in ["not -t^2 >= 0 or false", "(-t)^2 == 4 and 0^0 == 1",
                     "t/2*3 == 3", "(t/2)^2 == 1", "(t^2)^0 == 1",
                     "(t+1)*(t-1) == 3 and 1/3+2/3 == 1", "t - -t == 4",
                     "true or false and false", "not false and t^0 >= 1"]:
            self.assertEqual(test(expr).mask((2,))[0], (1,), expr)
        for expr in ["t^2^3 > 0", "t/2^2 > 0", "t == 1/0", "2t >= 0",
                     "1e2 > t", "true + 1", "1 and false", "t == (t >= 1)",
                     "t >= (1", "t +", "true == true", "not 2", "t = 1"]:
            with self.subTest(expr=expr), self.assertRaises(Invalid):
                test(expr)
        with self.assertRaises(Unsupported):
            test("t^129 > 0")

    def test_empty_shapes_and_false_support(self):
        template = "fringe 1\nfield Q\nparameters t\nregion F=false\n"
        for mode in ["dense", "sparse"]:
            d = read_text(template + f"columns F\nrows\nmatrix {mode}\nend")
            self.assertEqual(d.at((3,))["dimension"], 0)
        d = read_text(template+"columns\nrows F\nmatrix sparse\nend")
        self.assertEqual(d, read_text(d.text(sparse=False)))
        with self.assertRaises(Invalid):
            read_text(template+"columns\nrows F\nmatrix dense\nend")

    def test_linear_algebra(self):
        self.assertEqual(rank([[F(1, 3), 2], [1, 6]], 0), 1)
        self.assertEqual(rank([[0, 1, 4], [0, 3, 2]], 5), 1)
        self.assertEqual(rank([[0, 1, 4], [0, 3, 2]], 0), 2)
        self.assertEqual(rank([[], []], 0), 0)

    def test_json_boundaries(self):
        def obj():
            return to_json(example("semialgebraic/two-columns"))
        for col in ([[0, "2/2"]], [[0, 1]], [[True, "1/1"]], [[2, "1/1"]],
                    [[1, "1/1"], [0, "1/1"]], [[0, "1/1"], [0, "1/1"]]):
            data = obj()
            data["phi"]["columns"][0] = col
            with self.assertRaises(Invalid):
                from_json(data)
        for polynomial in ([["1/1", [0]]], [["1/1", [1, 0]]]*2,
                           [["1/1", [True, 0]]], [["1/1", [-1, 0]]]):
            data = obj()
            data["regions"]["U"] = {"ge": polynomial}
            with self.assertRaises(Invalid):
                from_json(data)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.json"
            for raw in ('{"n": 1, "n": 2}', '{"n": NaN}', '{"n": 1.}'):
                path.write_text(raw)
                with self.assertRaises(Invalid):
                    load_json(path)


def presentation(name):
    """Only the two r g 0 fixtures with integer grades and coefficients in F2."""
    header, n, sizes, *records = (EX / "interop" / (name+".scc")).read_text().splitlines()
    r, g, z = map(int, sizes.split())
    assert header == "scc2020" and len(records) == r + g and z == 0
    data = []
    for line in records:
        x, indices = line.split(";")
        grade = tuple(map(int, x.split()))
        assert len(grade) == int(n)
        data.append((grade, sum(1 << int(i) for i in indices.split())))
    return data[:r], [grade for grade, _ in data[r:]]


class Correspondence(unittest.TestCase):
    def test_merge_quotient_and_image(self):
        relations, generators = presentation("merge")
        d = example("interop/merge")
        # Distinct regions are exhausted by the cuts and one lower sentinel.
        grades = list(product([-1, 0, 1, 2, 3], [-1, 0, 1]))
        def below(a, b):
            return all(i <= j for i, j in zip(a, b))
        for p in grades:
            cols, rows = d.mask(p)
            self.assertEqual(cols, tuple(i+1 for i, g in enumerate(generators) if below(g, p)))
            span = {0}
            for grade, v in relations:
                if below(grade, p):
                    span |= {x ^ v for x in span}
            def image(v, rows):
                return [sum(d.entries.get((j, i), 0) for i in cols
                            if v & (1 << (i-1))) % 2 for j in rows]
            vectors = [v for v in range(4) if v & sum(1 << (i-1) for i in cols) == v]
            self.assertEqual({v for v in vectors if not any(image(v, rows))}, span)
            for q in grades:
                if below(p, q):
                    m = d.between(p, q)
                    for v in vectors:
                        mapped = [image(v, rows)[i-1] for i in m["projection"]]
                        self.assertEqual(mapped, image(v, d.mask(q)[1]))

    def test_identity_is_a_counterexample(self):
        relations, generators = presentation("identity")
        self.assertEqual(relations, [((0,), 1)])
        self.assertEqual(generators, [(0,)])
        self.assertEqual(example("interop/identity").at((0,))["dimension"], 1)


if __name__ == "__main__":
    unittest.main()
