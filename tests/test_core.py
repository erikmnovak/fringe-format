"""Checks that need only the Python standard library."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import tempfile
import unittest

from reference.fringe import read, read_text, read_bytes, rank
from reference.interchange import from_json, load_json, to_json
from reference.verify import compare, patterns, validate
from reference.regions import Invalid, Unsupported, Unresolved

ROOT = Path(__file__).resolve().parents[1]
EX = ROOT / "examples"
CONF = ROOT / "conformance"
EXPECTED = load_json(CONF / "expected/queries.json")
ANALYTIC = load_json(CONF / "expected/restricted-analytic.json")
REJECT = load_json(CONF / "rejections.json")


def point(s):
    return tuple(map(F, s.split(",")))


def example(name):
    return read(EX / (name + ".fringe"))


class Corpus(unittest.TestCase):
    def test_examples_and_rejections_are_indexed(self):
        files = {f.relative_to(EX).with_suffix("").as_posix() for f in EX.rglob("*.fringe")}
        self.assertTrue(set(EXPECTED).isdisjoint(ANALYTIC))
        self.assertEqual(files, set(EXPECTED) | set(ANALYTIC))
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


class RegionLanguages(unittest.TestCase):
    def test_native_round_trip_preserves_language_and_scopes(self):
        for key in ANALYTIC:
            d = example(key)
            self.assertEqual(d.language, "RestrictedAnalytic")
            self.assertEqual(d.entries, {(1, 1): 1})
            self.assertEqual(d.columns, ("birth",))
            self.assertEqual(d.rows, ("all",) if key.endswith("/cosine") else ("cap",))
            self.assertEqual(d.parameters, ("x", "y"))
            for sparse in [True, False]:
                text = d.text(sparse)
                self.assertEqual(text.count("requires fringe.restricted-analytic 1"), 1)
                self.assertEqual(read_text(text), d)
        self.assertIn("exists(t,", example("subanalytic/projected-arc").regions["birth"])
        for key in EXPECTED:
            self.assertEqual(example(key).language, "PolynomialQQ")
            self.assertNotIn("requires fringe.", example(key).text())

    def test_no_accidental_computation_or_lossy_exchange(self):
        for key in ANALYTIC:
            d = example(key)
            for operation in [lambda: d.at((0, 1)), lambda: d.between((0, 1), (1, 1)),
                              lambda: validate(d), lambda: patterns(d), lambda: to_json(d),
                              lambda: compare(d, d, 0)]:
                with self.subTest(file=key), self.assertRaisesRegex(Unsupported, "RestrictedAnalytic"):
                    operation()
        polynomial = example("basic/interval")
        with self.assertRaisesRegex(Unsupported, "RestrictedAnalytic"):
            compare(polynomial, example("subanalytic/cosine"), 0)
        data = to_json(polynomial)
        with self.assertRaises(Unsupported):
            from_json({**data, "region_language": "RestrictedAnalytic"})
        for key in REJECT["analytic_geometry_invalid"]:
            d = read(CONF / key)
            with self.assertRaises(Unsupported):
                validate(d)

    def test_binders_functions_and_sorts(self):
        def parse(form):
            return read_text("fringe\nfield Q\nparameters x rexp exists\n"
                             "requires fringe.restricted-analytic 1\n"
                             f"region R = {form}\ncolumns R\nrows\nmatrix sparse\nend")
        for formula in [
            "exists(t, exists(s, s == t and x >= rcos(s)))",
            "exists(t, t > 1) and not exists(t, t < t)",
            "rexp + exists > rexp(-x) + rsin(x/2)",
            "rcos(rexp(-2))^2 == 1",
            "not (rsin(-x) < 0 or exists(t, t^2 == 2 and t <= x))",
        ]:
            self.assertEqual(parse(formula).regions["R"], formula)
        for formula in [
            "exists(t, exists(t, t > x))", "exists(t, t^2)", "exists(x, true)",
            "exists(t, t > x) == 1", "exists(t x > 1)", "rcos(true) == 0",
            "rexp(x) and true", "y > 0", "rsin()", "exp(0) == 1", "rexp(x)/0 < 0",
            "exists(t, t >= 0) or t < 0", "x < rsin(x) < 1", "true(x)",
        ]:
            with self.subTest(formula=formula), self.assertRaises(Invalid):
                parse(formula)
        # The declared language takes precedence even for a purely polynomial formula.
        with self.assertRaises(Unsupported):
            validate(parse("x >= 0"))

    def test_analytic_expectations_against_proved_boundary_values(self):
        # These rational cuts follow from the inequalities proved in the guide.
        # No general evaluation of analytic expressions is performed here.
        band = ANALYTIC["subanalytic/projected-arc"]
        self.assertEqual(band, ANALYTIC["subanalytic/exponential-band"])
        def dimension(name, s):
            x, y = point(s)
            if name == "subanalytic/cosine":
                if x < 0 or x > 1:
                    return int(x > 1)
                self.assertIn(y, (0, 1))
                return int(y == 1)  # 0 < cos x <= 1
            if not 0 <= x <= 1 or y > 1:
                return 0
            if x == 0:
                return int(y == 1)
            if x == 1:
                self.assertTrue(y <= F(1, 3) or y >= F(1, 2))
                return int(y >= F(1, 2))  # 2 < e < 3
            self.assertEqual((x, y), (F(1, 2), F(2, 3)))
            return 1  # exp(1/2) > 3/2
        for key, case in ANALYTIC.items():
            for p, dim in case["at"]:
                self.assertEqual(dimension(key, p), dim)
            for p, q, rank in case["maps"]:
                self.assertTrue(all(a <= b for a, b in zip(point(p), point(q))))
                self.assertEqual(dimension(key, p)*dimension(key, q), rank)
            expected = ["00", "10"] if key.endswith("cosine") else ["00", "01", "10", "11"]
            self.assertEqual(case["patterns"], expected)


class Syntax(unittest.TestCase):
    def test_single_word_header_and_legacy_input(self):
        for path in EX.rglob("*.fringe"):
            with self.subTest(file=path):
                text = path.read_text(encoding="utf-8")
                header, body = text.split("\n", 1)
                self.assertEqual(header, "fringe")
                doc = read_text(text)
                legacy = read_text("# legacy file\nfringe\t1 # old spelling\n" + body)
                self.assertEqual(legacy, doc)
                for sparse in (True, False):
                    rewritten = legacy.text(sparse)
                    self.assertEqual(rewritten.splitlines()[0], "fringe")
                    self.assertEqual(read_text(rewritten), doc)

    def test_header_is_not_a_prefix_match(self):
        body = "\nfield Q\nparameters t\ncolumns\nrows\nmatrix sparse\nend"
        for header in ["Fringe", "fringe1", "fringe 0", "fringe 01", "fringe 1 extra",
                       "fringe field Q", "fringe v1", "fringe 1.0", ""]:
            with self.subTest(header=header), self.assertRaises(Invalid):
                read_text(header + body)
        with self.assertRaises(Unsupported):
            read_text("fringe 2\nfuture syntax")
        self.assertEqual(read_text("  # comment\nfringe  # start" + body),
                         read_text("fringe" + body))

    def test_physical_records(self):
        data = ("# π\nfringe\nfield Q\nparameters\tt\nregion t=(\n"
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
        with self.assertRaises(Unresolved):
            test("t^129 > 0")

    def test_empty_shapes_and_false_support(self):
        template = "fringe\nfield Q\nparameters t\nregion F=false\n"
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
