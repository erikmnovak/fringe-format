"""Syntax for both region languages and exact PolynomialQQ operations."""
from fractions import Fraction
import re


class Invalid(ValueError):
    """A definite violation of a document rule."""


class Unsupported(ValueError):
    """An unknown meaning or an operation that is not implemented."""


class Unresolved(ValueError):
    """The attempted operation exceeded a limit or could not reach a decision."""


def require(condition, message):
    if not condition:
        raise Invalid(message)


def limit(condition, message):
    if not condition:
        raise Unresolved(message)


def support(condition, message):
    if not condition:
        raise Unsupported(message)


IDENT = re.compile(r"[a-zA-Z_][a-zA-Z_0-9]*")
KEYWORDS = {"true", "false", "not", "and", "or"}
TOKEN = re.compile(r"[A-Za-z_][A-Za-z_0-9]*|[0-9]+|>=|<=|==|[(),*/+^<>-]")
COMPARISONS = {"<": "lt", "<=": "le", "==": "eq", ">=": "ge", ">": "gt"}
SIGNS = {v: k for k, v in COMPARISONS.items()}
OPS = {"or": 1, "and": 2, **dict.fromkeys(COMPARISONS, 4),
       "+": 5, "-": 5, "*": 6, "/": 6, "^": 8}


def name(s):
    require(isinstance(s, str) and IDENT.fullmatch(s) and s not in KEYWORDS,
            f"invalid identifier {s!r}")
    return s


def natural(token):
    require(re.fullmatch(r"[0-9]+", token), f"expected unsigned integer, got {token!r}")
    limit(len(token) <= 256, "integer literal exceeds 256 digits")
    return int(token)


def scalar(token, prime=0):
    require(re.fullmatch(r"[+-]?[0-9]+" + (r"(/[0-9]+)?" if not prime else ""), token),
            f"invalid scalar {token!r}")
    num, _, den = token.partition("/")
    d = natural(den or "1")
    require(d, "zero denominator")
    v = natural(num.lstrip("+-")) * (-1 if num.startswith("-") else 1)
    return v % prime if prime else Fraction(v, d)


# A polynomial maps exponent tuples to nonzero rational coefficients.
def clean(poly):
    limit(len(poly) <= 4096, "polynomial expansion exceeds 4096 monomials")
    limit(all(sum(k) <= 128 and max(v.numerator.bit_length(), v.denominator.bit_length()) <= 4096
              for k, v in poly.items()), "degree or coefficient size limit")
    return {k: v for k, v in poly.items() if v}


def add(a, b, factor=1):
    out = a.copy()
    for k, v in b.items():
        out[k] = out.get(k, 0) + factor * v
    return clean(out)


def mul(a, b):
    limit(len(a) * len(b) <= 65536, "polynomial product too large")
    out = {}
    for i, v in a.items():
        for j, w in b.items():
            k = tuple(x+y for x, y in zip(i, j))
            out[k] = out.get(k, 0) + v*w
    return clean(out)


# In syntax mode retain the source formula and check only the two sorts.
# These markers never enter the polynomial representation or an evaluator.
REAL, BOOLEAN = object(), object()


def term(obj):
    require(obj is REAL or isinstance(obj, dict), "expected a real term")
    return obj


def predicate(obj):
    require(obj is BOOLEAN or isinstance(obj, (tuple, bool)), "expected a Boolean formula")
    return obj


class Parser:
    def __init__(self, source, parameters, *, restricted=False):
        self.parameters = parameters
        self.restricted = restricted
        self.source = source
        self.bound = set()
        self.zero = (0,) * len(parameters)
        self.tokens = []
        pos = 0
        while pos < len(source):
            if source[pos] in " \t":
                pos += 1
                continue
            match = TOKEN.match(source, pos)
            require(match, f"unrecognized formula near {source[pos:pos+16]!r}")
            self.tokens.append(match.group())
            pos = match.end()
        limit(len(self.tokens) <= 4096, "formula exceeds 4096 tokens")
        self.tokens.append("")
        self.index = 0

    def take(self):
        token = self.tokens[self.index]
        require(token, "unexpected end of formula")
        self.index += 1
        return token

    def parse(self):
        obj = self.expr(1, 0)
        require(not self.tokens[self.index], f"unexpected token {self.tokens[self.index]!r}")
        predicate(obj)
        return self.source if self.restricted else obj

    def call(self, token, depth):
        self.take()  # opening parenthesis
        if token == "exists":
            variable = name(self.take())
            require(variable not in self.parameters and variable not in self.bound,
                    f"cannot shadow {variable}")
            require(self.take() == ",", "expected comma after bound name")
            self.bound.add(variable)
            predicate(self.expr(1, depth+1))
            self.bound.remove(variable)
            result = BOOLEAN
        else:
            require(token in ("rexp", "rsin", "rcos"), f"unknown function {token!r}")
            term(self.expr(1, depth+1))
            result = REAL
        require(self.take() == ")", "expected closing parenthesis")
        return result

    def expr(self, minimum, depth):
        limit(depth <= 96, "expression nesting limit")
        token = self.take()
        if token == "(":
            left = self.expr(1, depth+1)
            require(self.take() == ")", "missing closing parenthesis")
        elif token in ("true", "false"):
            left = BOOLEAN if self.restricted else token == "true"
        elif token == "not":
            child = predicate(self.expr(3, depth+1))
            left = BOOLEAN if self.restricted else ("not", child)
        elif token in ("+", "-"):
            a = term(self.expr(7, depth+1))
            left = a if token == "+" or self.restricted else add({}, a, -1)
        elif token.isdigit():
            n = natural(token)
            left = REAL if self.restricted else clean({self.zero: Fraction(n)})
        elif self.restricted and self.tokens[self.index] == "(":
            left = self.call(token, depth)
        else:
            require(token in self.parameters or token in self.bound, f"unknown parameter {token!r}")
            left = REAL if self.restricted else {
                tuple(int(p == token) for p in self.parameters): Fraction(1)}

        while OPS.get(self.tokens[self.index], 0) >= minimum:
            op = self.take()
            if op in ("/", "^"):
                term(left)
                n = natural(self.take())
                if op == "/":
                    require(n > 0, "division by zero")
                    require(self.tokens[self.index] != "^", "parenthesize a quotient before raising to a power")
                    if not self.restricted:
                        left = clean({i: x/n for i, x in left.items()})
                else:
                    limit(n <= 128, "power exceeds 128")
                    if not self.restricted:
                        base, left = left, {self.zero: Fraction(1)}
                        for _ in range(n):
                            left = mul(left, base)
                    require(self.tokens[self.index] != "^", "parenthesize nested powers")
                continue
            right = self.expr(OPS[op]+1, depth+1)
            if op in ("and", "or"):
                predicate(left)
                predicate(right)
                if self.restricted:
                    left = BOOLEAN
                    continue
                # Flatten runs to keep iterative conjunctions shallow.
                parts = left[1:] if isinstance(left, tuple) and left[0] == op else (left,)
                left = (op, *parts, right)
                continue
            term(left)
            term(right)
            if self.restricted:
                left = BOOLEAN if op in COMPARISONS else REAL
            elif op in COMPARISONS:
                left = (COMPARISONS[op], add(left, right, -1))
            elif op == "*":
                left = mul(left, right)
            else:
                left = add(left, right, 1 if op == "+" else -1)
        return left


def evaluate(form, point):
    if isinstance(form, bool):
        return form
    op, *args = form
    if op == "not":
        return not evaluate(args[0], point)
    if op in ("and", "or"):
        return (all if op == "and" else any)(evaluate(a, point) for a in args)
    value = 0
    for exp, coefficient in args[0].items():
        for x, n in zip(point, exp):
            coefficient *= x**n
        value += coefficient
    return {"eq": value == 0, "lt": value < 0, "le": value <= 0,
            "gt": value > 0, "ge": value >= 0}[op]


def render(form, params):
    if isinstance(form, bool):
        return str(form).lower()
    op, *args = form
    if op == "not":
        return "not (" + render(args[0], params) + ")"
    if op in ("and", "or"):
        return "(" + (" " + op + " ").join(render(a, params) for a in args) + ")"
    terms = []
    for exp, coeff in sorted(args[0].items()):
        factors = [v if n == 1 else f"{v}^{n}" for v, n in zip(params, exp) if n]
        if abs(coeff) != 1 or not factors:
            factors.insert(0, str(abs(coeff)))
        sign = (" - " if terms else "-") if coeff < 0 else (" + " if terms else "")
        terms.append(sign + "*".join(factors))
    return ("".join(terms) or "0") + " " + SIGNS[op] + " 0"
