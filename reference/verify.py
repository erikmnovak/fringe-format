"""Optional exact real checks via Z3. Only the normalized data enter SMT."""
import ctypes as ct
from ctypes.util import find_library
from fractions import Fraction
from itertools import product
import shutil
import subprocess

from .regions import SIGNS, Unresolved, limit, require


def number(q):
    if q < 0:
        return f"(- {number(-q)})"
    return str(q) if q.denominator == 1 else f"(/ {q.numerator} {q.denominator})"


def combine(op, args):
    if len(args) == 1:
        return args[0]
    return f"({op} {' '.join(args)})"


def formula(f, variables):
    if isinstance(f, bool):
        return str(f).lower()
    op, *args = f
    if op == "not":
        return f"(not {formula(args[0], variables)})"
    if op in ("and", "or"):
        return combine(op, [formula(a, variables) for a in args])
    terms = []
    for powers, coeff in args[0].items():
        terms.append(combine("*", [number(coeff)] +
                             [x for x, n in zip(variables, powers) for _ in range(n)]))
    return f"({'=' if op == 'eq' else SIGNS[op]} {combine('+', terms or ['0'])} 0)"


def _library(script):
    try:
        path = find_library("z3")
        if not path:
            raise Unresolved("install Z3 to decide real feasibility")
        z3 = ct.CDLL(path)
    except OSError as e:
        raise Unresolved("cannot load libz3") from e

    def fn(name, result, *args):
        f = getattr(z3, "Z3_" + name)
        f.argtypes, f.restype = list(args), result
        return f

    ptr, string = ct.c_void_p, ct.c_char_p
    cfg = fn("mk_config", ptr)()
    ctx = fn("mk_context", ptr, ptr)(cfg)
    fn("del_config", None, ptr)(cfg)
    try:
        fn("set_error_handler", None, ptr, ptr)(ctx, None)
        result = fn("eval_smtlib2_string", string, ptr, string)(ctx, script.encode())
        return result.decode() if result else ""
    finally:
        fn("del_context", None, ptr)(ctx)


class Batch(list):
    """Enforce resource limits as we go, before materializing an entire batch."""
    size = 0

    def append(self, item):
        limit(len(self) < 1024, "more than 1024 real feasibility checks")
        self.size += len(item)
        limit(self.size < 8000000, "solver input size limit")
        super().append(item)


def solve(variables, questions):
    if not questions:
        return []
    text = ["(set-logic QF_NRA)", "(set-option :timeout 5000)"]
    text.extend(f"(declare-const {x} Real)" for x in variables)
    for q in questions:
        text.append(f"(push) (assert {q}) (check-sat-using qfnra-nlsat) (pop)")
    script = "\n".join(text) + "\n"
    exe = shutil.which("z3")
    if exe:
        try:
            result = subprocess.run([exe, "-in"], input=script, capture_output=True,
                                    text=True, timeout=60, check=True).stdout
        except (OSError, subprocess.SubprocessError) as e:
            raise Unresolved("solver failed or timed out") from e
    else:
        result = _library(script)
    answers = result.split()
    limit(len(answers) == len(questions) and all(a in ("sat", "unsat") for a in answers),
          "solver error or unresolved question")
    return [a == "sat" for a in answers]


def variables(doc, prefix):
    return [f"{prefix}{i}" for i in range(len(doc.parameters))]


def validate(doc):
    doc.require_polynomial("geometric verification")
    x, y = variables(doc, "x"), variables(doc, "y")
    le = combine("and", [f"(<= {a} {b})" for a, b in zip(x, y)])
    checks = Batch()
    outcomes = []
    for names, kind, p, q in [(doc.columns, "upset", x, y), (doc.rows, "downset", y, x)]:
        for k in dict.fromkeys(names):
            f = doc.regions[k]
            checks.append(f"(and {le} {formula(f, p)} (not {formula(f, q)}))")
            article = "an" if kind == "upset" else "a"
            outcomes.append((False, f"{k} is not {article} {kind}"))
    pairs = {(doc.columns[c-1], doc.rows[r-1]) for r, c in doc.entries}
    for u, d in sorted(pairs):
        checks.append(f"(and {formula(doc.regions[u], x)} {formula(doc.regions[d], x)})")
        outcomes.append((True, f"empty overlap of {u} and {d}"))
    answers = solve(x+y, checks)
    for (expected, label), answer in zip(outcomes, answers):
        require(expected == answer, label)


def patterns(doc):
    validate(doc)
    x = variables(doc, "x")
    keys = list(dict.fromkeys(doc.columns + doc.rows))
    limit(len(keys) <= 10, "signature enumeration is limited to ten distinct regions")
    cases = list(product((False, True), repeat=len(keys)))
    questions = Batch()
    tests = [formula(doc.regions[k], x) for k in keys]
    for bits in cases:
        questions.append(combine("and", [t if b else f"(not {t})"
                                         for b, t in zip(bits, tests)] or ["true"]))
    out = []
    for bits, feasible in zip(cases, solve(x, questions)):
        if feasible:
            active = dict(zip(keys, bits))
            out.append("".join(str(int(active[k])) for k in doc.columns) +
                       "".join(str(int(not active[k])) for k in doc.rows))
    return sorted(out)


def compare(source, target, epsilon):
    """Check the matched-regions criterion. False does not refute other interleavings."""
    require(isinstance(epsilon, (int, Fraction)) and epsilon >= 0, "invalid shift")
    # Check both capabilities before starting a potentially expensive proof.
    source.require_polynomial("comparison")
    target.require_polynomial("comparison")
    validate(source)
    validate(target)
    require(source.parameters == target.parameters and source.prime == target.prime
            and source.entries == target.entries and len(source.rows) == len(target.rows)
            and len(source.columns) == len(target.columns), "incompatible presentations")
    x = variables(source, "x")
    checks = Batch()
    for left, right in ((source, target), (target, source)):
        for a, b, sign in [(left.columns, right.columns, "+"), (left.rows, right.rows, "-")]:
            shifted = [f"({sign} {v} {number(epsilon)})" for v in x]
            for u, v in dict.fromkeys(zip(a, b)):
                p = formula(left.regions[u], x)
                q = formula(right.regions[v], shifted)
                checks.append(f"(and {p} (not {q}))")
    return not any(solve(x, checks))
