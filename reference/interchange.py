"""Non-normative GeometricFringe JSON bridge. Coordinates are positional."""
import json
import re
from fractions import Fraction

from .fringe import Fringe, check_prime
from .regions import SIGNS, Invalid, clean, limit, name, require, scalar, support


def unique(items):
    out = {}
    for key, value in items:
        require(key not in out, f"duplicate JSON key {key}")
        out[key] = value
    return out


def load_json(path):
    with open(path, "rb") as stream:
        raw = stream.read(1048577)
    limit(len(raw) <= 1048576, "JSON input exceeds 1 MiB")
    try:
        return json.loads(raw.decode("utf-8"), object_pairs_hook=unique,
                          parse_constant=lambda x: fail(f"invalid JSON number {x}"))
    except (ValueError, RecursionError) as e:
        raise Invalid(f"invalid JSON: {e}") from e


def fail(message):
    raise Invalid(message)


def keys(obj, *expected):
    require(isinstance(obj, dict) and obj.keys() == set(expected),
            f"expected exactly these keys: {', '.join(expected)}")


def array(value):
    require(isinstance(value, list), "expected a JSON array")
    return value


def rational(q):
    return f"{q.numerator}/{q.denominator}"


def reduced(s):
    require(isinstance(s, str) and re.fullmatch(r"-?[1-9][0-9]*/[1-9][0-9]*", s),
            "expected a nonzero fraction string")
    q = scalar(s)
    require(rational(q) == s, "fraction is not reduced")
    return q


def encode_formula(f):
    if isinstance(f, bool):
        return f
    op, *args = f
    if op == "not":
        return {"not": encode_formula(args[0])}
    if op in ("and", "or"):
        return {"all" if op == "and" else "any": [encode_formula(a) for a in args]}
    return {op: [[rational(v), list(k)] for k, v in sorted(args[0].items())]}


def decode_formula(obj, n, depth=0):
    limit(depth <= 96, "formula nesting limit")
    if isinstance(obj, bool):
        return obj
    require(isinstance(obj, dict) and len(obj) == 1, "expected one formula operator")
    op, value = next(iter(obj.items()))
    if op == "not":
        return ("not", decode_formula(value, n, depth+1))
    if op in ("all", "any"):
        require(array(value), "empty conjunction or disjunction")
        args = [decode_formula(item, n, depth+1) for item in value]
        if len(args) == 1:
            return args[0]
        return ("and" if op == "all" else "or", *args)
    require(op in SIGNS, f"unknown operator {op}")
    poly = {}
    for pair in array(value):
        require(len(array(pair)) == 2, "invalid polynomial term")
        coeff, indices = pair
        exp = tuple(array(indices))
        require(len(exp) == n and all(type(i) is int and i >= 0 for i in exp),
                "invalid exponent vector")
        require(exp not in poly, "repeated monomial")
        poly[exp] = reduced(coeff)
    return op, clean(poly)


def to_json(doc):
    doc.require_polynomial("JSON export")
    cols = [[] for _ in doc.columns]
    for (r, c), value in sorted(doc.entries.items()):
        cols[c-1].append([r-1, value if doc.prime else rational(value)])
    return {"kind": "GeometricFringe", "schema_version": 1, "n": len(doc.parameters),
            "order": "product", "region_language": "PolynomialQQ",
            "coeff_field": {"kind": "fp", "p": doc.prime} if doc.prime else {"kind": "qq"},
            "regions": {k: encode_formula(f) for k, f in doc.regions.items()},
            "ups": list(doc.columns), "downs": list(doc.rows), "phi": {"columns": cols}}


def from_json(obj):
    keys(obj, "kind", "schema_version", "n", "order", "region_language",
         "coeff_field", "regions", "ups", "downs", "phi")
    require(obj["kind"] == "GeometricFringe" and obj["order"] == "product", "wrong kind or order")
    support(type(obj["schema_version"]) is int and obj["schema_version"] == 1
            and obj["region_language"] == "PolynomialQQ", "unknown version or language")
    n = obj["n"]
    require(type(n) is int and n >= 1, "invalid dimension")
    limit(n <= 64, "more than 64 parameters")
    field = obj["coeff_field"]
    if field == {"kind": "qq"}:
        prime = 0
    else:
        keys(field, "kind", "p")
        require(field["kind"] == "fp", "invalid field")
        prime = check_prime(field["p"])
    require(isinstance(obj["regions"], dict), "expected region table")
    regions = {name(k): decode_formula(f, n) for k, f in obj["regions"].items()}
    ups, downs = (tuple(map(name, array(obj[k]))) for k in ("ups", "downs"))
    require(all(k in regions for k in ups+downs), "undefined region")
    keys(obj["phi"], "columns")
    cols = array(obj["phi"]["columns"])
    require(len(cols) == len(ups), "wrong number of columns")
    entries = {}
    for c, col in enumerate(cols, 1):
        last = -1
        for pair in array(col):
            require(len(array(pair)) == 2, "invalid sparse pair")
            r, v = pair
            require(type(r) is int and last < r < len(downs), "invalid sparse row or order")
            if prime:
                require(type(v) is int and 0 < v < prime, "invalid residue")
            entries[r+1, c] = v if prime else reduced(v)
            last = r
    return Fringe(prime, tuple(f"x{i+1}" for i in range(n)), regions, ups, downs, entries)
