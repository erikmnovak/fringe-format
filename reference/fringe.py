"""Read and write Fringe documents. Stalks and maps use exact field operations."""
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
import re
from math import isqrt

from .regions import (Invalid, Unsupported, Unresolved, Parser, evaluate, limit, name,
                      natural, render, require, scalar, support)


DEFAULT = "PolynomialQQ"
ANALYTIC = "RestrictedAnalytic"
ANALYTIC_ID = "fringe.restricted-analytic"


def check_prime(p):
    require(type(p) is int and p >= 2, "field order must be prime")
    limit(p < 2**31, "field order exceeds reference limit")
    require(all(p % i for i in range(2, isqrt(p)+1)), f"{p} is composite")
    return p


def records(text):
    require(not text.startswith("\ufeff"), "unexpected byte order mark")
    text = text.replace("\r\n", "\n")
    require("\r" not in text and "\x00" not in text, "unexpected CR or NUL")
    start, level, record = 0, 0, ""
    for line, part in enumerate(text.split("\n"), 1):
        part = part.split("#", 1)[0].strip(" \t")
        if not part:
            continue
        require(all(c == "\t" or 32 <= ord(c) < 127 for c in part),
                f"line {line}: non-ASCII token or unsupported whitespace")
        if not level:
            start = line
        record += (" " if record else "") + part
        if re.match(r"region[ \t]", record):
            level += part.count("(") - part.count(")")
            require(level >= 0, f"line {line}: unexpected closing parenthesis")
        if not level:
            yield start, record
            record = ""
    require(not level, f"line {start}: unterminated formula")


@dataclass
class Fringe:
    prime: int  # zero represents Q
    parameters: tuple
    regions: dict  # normalized polynomials or syntax-checked analytic formulas
    columns: tuple
    rows: tuple
    entries: dict  # one-based (row, column) -> nonzero coefficient
    language: str = DEFAULT

    def require_polynomial(self, operation):
        support(self.language == DEFAULT, f"{operation} unavailable for {self.language} 1")

    def mask(self, point):
        self.require_polynomial("evaluation")
        require(len(point) == len(self.parameters), "wrong number of coordinates")
        require(all(type(x) in (int, Fraction) for x in point), "use exact coordinates")
        active = {k for k, f in self.regions.items() if evaluate(f, point)}
        return tuple(i+1 for i, k in enumerate(self.columns) if k in active), \
            tuple(i+1 for i, k in enumerate(self.rows) if k in active)

    def submatrix(self, cols, rows):
        limit(len(rows)*len(cols) <= 1000000, "dense query limit")
        return [[self.entries.get((r, c), 0) for c in cols] for r in rows]

    def at(self, point):
        cols, rows = self.mask(point)
        m = self.submatrix(cols, rows)
        return {"columns": cols, "rows": rows, "dimension": rank(m, self.prime)}

    def between(self, p, q):
        cp, rp = self.mask(p)
        cq, rq = self.mask(q)
        require(all(x <= y for x, y in zip(p, q)), "points are not ordered p <= q")
        require(set(cp) <= set(cq) and set(rq) <= set(rp), "nonmonotone support at query")
        return {"source_rows": rp, "target_rows": rq,
                "projection": [rp.index(j)+1 for j in rq],
                "rank": rank(self.submatrix(cp, rq), self.prime)}

    def text(self, sparse=True):
        field = f"Fp {self.prime}" if self.prime else "Q"
        lines = ["fringe", "field " + field, "parameters " + " ".join(self.parameters)]
        support(self.language in (DEFAULT, ANALYTIC), "cannot write unknown region language")
        if self.language == ANALYTIC:
            lines.append(f"requires {ANALYTIC_ID} 1")
        for k, f in self.regions.items():
            formula = f if self.language == ANALYTIC else render(f, self.parameters)
            lines.append(f"region {k} = {formula}")
        lines.extend((" ".join(("columns", *self.columns)), " ".join(("rows", *self.rows))))
        if sparse or not self.columns:
            lines.append("matrix sparse")
            lines.extend(f"{r} {c} {v}" for (r, c), v in sorted(self.entries.items()))
        else:
            lines.append("matrix dense")
            for row in self.submatrix(range(1, len(self.columns)+1), range(1, len(self.rows)+1)):
                lines.append(" ".join(map(str, row)))
        return "\n".join(lines + ["end", ""])


def rank(matrix, prime):
    a = [list(row) if prime else list(map(Fraction, row)) for row in matrix]
    k = 0
    for j in range(len(a[0]) if a else 0):
        pivot = next((i for i in range(k, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[k], a[pivot] = a[pivot], a[k]
        inv = pow(a[k][j], -1, prime) if prime else 1/a[k][j]
        for i in range(k+1, len(a)):
            if not a[i][j]:
                continue
            scale = a[i][j]*inv
            for c in range(j, len(a[i])):
                val = a[i][c] - scale*a[k][c]
                a[i][c] = val % prime if prime else val
        k += 1
    return k


def read_text(text):
    line = 0
    stream = iter(records(text))

    def next_record():
        nonlocal line
        item = next(stream, None)
        require(item, "unexpected end of file")
        line, record = item
        return record.split()

    try:
        first = next_record()
        require(first[0] == "fringe" and len(first) <= 2, "expected fringe")
        if len(first) == 2:  # Earlier writers included the core version.
            require(re.fullmatch("[1-9][0-9]*", first[1]), "invalid format version")
            if first[1] != "1":
                raise Unsupported("unknown format version " + first[1])
        field = next_record()
        require(field == ["field", "Q"] or
                len(field) == 3 and field[:2] == ["field", "Fp"], "expected field Q or field Fp p")
        prime = check_prime(natural(field[2])) if len(field) == 3 else 0
        header = next_record()
        require(header[0] == "parameters" and len(header) >= 2, "expected parameters")
        params = tuple(map(name, header[1:]))
        require(len(params) == len(set(params)), "duplicate parameter")
        limit(len(params) <= 64, "more than 64 parameters")
        regions = {}
        row = next_record()
        language = DEFAULT
        while row[0] == "requires":
            require(len(row) == 3 and re.fullmatch(r"[a-z][a-z0-9-]*(\.[a-z][a-z0-9-]*)+", row[1])
                    and re.fullmatch("[1-9][0-9]*", row[2]), "malformed requires record")
            support(row[1:] == [ANALYTIC_ID, "1"],
                    f"unknown required extension {row[1]} version {row[2]}")
            require(language == DEFAULT, f"repeated requirement {row[1]}")
            language = ANALYTIC
            row = next_record()
        while row[0] == "region":
            match = re.fullmatch(r"region ([A-Za-z_][A-Za-z_0-9]*) *= *(.*)", " ".join(row))
            require(match, "expected region name = formula")
            key, source = match.groups()
            require(name(key) not in regions, f"duplicate region {key}")
            regions[key] = Parser(source, params, restricted=language == ANALYTIC).parse()
            row = next_record()

        def references(tokens, keyword):
            require(tokens[0] == keyword, f"expected {keyword}")
            for k in tokens[1:]:
                require(k in regions, f"undefined region {k}")
            return tuple(tokens[1:])

        cols = references(row, "columns")
        rows = references(next_record(), "rows")
        mode = next_record()
        entries = {}
        if mode == ["matrix", "dense"]:
            require(cols or not rows, "use sparse for m by 0 with m > 0")
            for r in range(1, len(rows)+1):
                data = next_record()
                require(len(data) == len(cols), "dense row has wrong width")
                for c, token in enumerate(data, 1):
                    value = scalar(token, prime)
                    if value:
                        entries[r, c] = value
            require(next_record() == ["end"], "expected end")
        elif mode == ["matrix", "sparse"]:
            while (data := next_record()) != ["end"]:
                require(len(data) == 3, "expected row column coefficient")
                r, c = map(natural, data[:2])
                require(1 <= r <= len(rows) and 1 <= c <= len(cols), "index out of bounds")
                require((r, c) not in entries, "duplicate sparse entry")
                value = scalar(data[2], prime)
                require(value, "explicit sparse zero")
                entries[r, c] = value
        else:
            raise Invalid("expected matrix dense or matrix sparse")
        extra = next(stream, None)
        if extra:
            raise Invalid(f"content after end at line {extra[0]}")
        return Fringe(prime, params, regions, cols, rows, entries, language)
    except (Invalid, Unsupported, Unresolved) as exc:
        raise type(exc)(f"line {line}: {exc}") from exc


def file_bytes(path):
    with Path(path).open("rb") as f:
        data = f.read(1048577)
    limit(len(data) <= 1048576, "input exceeds 1 MiB")
    return data


def read_bytes(data):
    try:
        return read_text(data.decode("utf-8"))
    except UnicodeDecodeError as e:
        raise Invalid("invalid UTF-8") from e


def read(path):
    return read_bytes(file_bytes(path))
