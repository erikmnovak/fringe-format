# Independent reference reader

Use Python 3.10 or later and run the commands from the repository root. The reader parses region formulas as data and works offline.

## Supported languages

The [capability rules](../spec/capabilities.md) distinguish knowing the grammar from being able to compute with the resulting sets.

| Operation | [PolynomialQQ 1](../spec/languages/polynomial-qq-1.md) | [RestrictedAnalytic 1](../spec/languages/restricted-analytic-1.md) |
| --- | --- | --- |
| `parse` and native `format` | Yes | Yes, including scope checks and preservation of the language requirement |
| `at` and `map` at rational grades | Yes | Unsupported |
| `check`, `patterns`, `compare` and `claim` | Yes, with Z3 | Unsupported |
| Positional JSON exchange | Yes | Unsupported |

The first record is `fringe`. Because `format` can change whitespace and matrix layout, preserve the original bytes of files bound to a [comparison record](../guide/approximation.md#recording-the-comparison) or recompute their digests after rewriting.

`parse` reports the core version, region language and language version. For RestrictedAnalytic it checks term and formula types, function arity and the scope of bound names. It preserves the expressions with normalized whitespace. For either language, `doc.language` identifies the language and `doc.rows` and `doc.columns` retain the order and repetitions in the file.

## Start without dependencies

```sh
python3 -m reference parse examples/basic/interval.fringe
python3 -m reference at examples/pl/box3.fringe 0,1,1/2
python3 -m reference map examples/interop/merge.fringe 1,1 2,1
```

The last result is

```json
{"source_rows": [1, 2], "target_rows": [2], "projection": [2], "rank": 1}
```

The projection takes coordinate 2 of the active source rows. In the ambient source coordinates it sends $(a,b)$ to $b$. The rank is computed on the source image. See [spaces and maps](../guide/maps.md) for obtaining a matrix in other bases.

## Add verification

Install the [Z3 command line tool](https://github.com/Z3Prover/z3/releases) and put `z3` on your search path. For example, on Ubuntu the system package is `z3`. When the executable is absent, the reader can use a system `libz3` discoverable through `ctypes.util.find_library`. No Python bindings to Z3 are required.

```sh
python3 -m reference check examples/semialgebraic/irrational.fringe
python3 -m reference patterns examples/interop/merge.fringe
```

For PolynomialQQ, `check` asks Z3 to search for violations of order closure and for witnesses of the required overlaps. The variables range over the reals. In [irrational.fringe](../examples/semialgebraic/irrational.fringe) the regions meet exactly at $\sqrt{2}$. Every rational point misses the overlap, but `patterns` finds the signature `10` because it tests which combinations of regions occur at real grades.

For the full test suite, install `jsonschema` in a virtual environment. The schema is used in tests only.

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install 'jsonschema>=4.18,<5'
make test
```

## Command reference

Every command starts with `python3 -m reference`. Points use comma separated rational literals in parameter order. Put `--` before a negative point, as in `at examples/semialgebraic/two-columns.fringe -- -1/4,1/16`.

| Command and arguments | Result | Uses Z3 |
| --- | --- | --- |
| `parse FILE` | Read the grammar and check field, expressions, references and shape | No |
| `check FILE` | Verify the presentation over all real grades | For geometric obligations |
| `at FILE POINT` | Active positions and dimension | No |
| `map FILE FROM TO` | Ambient projection and rank on the image | No |
| `patterns FILE` | All feasible signatures in lexicographic order | Yes |
| `format FILE [--dense]` | Write a normalized native file to standard output. Sparse by default. | No |
| `to-json FILE` | Export the [JSON companion](../spec/json.md) | No |
| `from-json JSON` | Import the positional companion and write native text | No |
| `compare SOURCE TARGET EPSILON` | Verify both files and test the [matched regions condition](../guide/approximation.md) | Yes |
| `claim JSON SOURCE TARGET` | Check byte digests and the stated comparison | Yes |

Use `check` to verify order closure and overlaps over all real grades. The commands `at` and `map` evaluate just the requested grades. Save rewritten files to a new path because `format` expands polynomial expressions and omits comments. It uses sparse form when a nonempty row list has zero columns.

Exit status 0 indicates success for the requested operation. Status 1 means invalid input, an incompatible comparison, or a false matched regions test. The latter prints `{"matched_regions": false}`. Status 2 indicates command usage errors. Status 3 means no result is available. The diagnostic prefix `unsupported:` identifies an unknown language, version or missing operation. The prefix `unresolved:` identifies an unavailable input, exceeded resource limit or inconclusive check. The Python exceptions `Unsupported` and `Unresolved` distinguish these cases. Diagnostics go to standard error.

## Small Python example

```python
from fractions import Fraction as F
from reference.fringe import read
from reference.verify import validate

doc = read("examples/semialgebraic/two-columns.fringe")
validate(doc)
p = (F(-1, 4), F(1, 16))
q = (0, F(1, 4))
assert doc.at(p)["dimension"] == 2
assert doc.between(p, q)["projection"] == [1]
assert doc.between(p, q)["rank"] == 1
```

## Implementation limits

| Resource | Reference limit |
| --- | --- |
| File input | 1 MiB per file |
| Parameters and field | At most 64 coordinates and primes below $2^{31}$ |
| Native integer literals | 256 decimal digits |
| Formula | 4,096 tokens and parser recursion depth 96 |
| Expanded polynomial | 4,096 monomials, degree and exponent at most 128, at most 4,096 bits per numerator or denominator |
| Polynomial products | 65,536 term pairs per multiplication |
| Dense query or rewrite | 1,000,000 matrix positions |
| Enumeration | 10 distinct referenced names, including both column and row regions |
| One solver batch | At most 1,024 queries and fewer than 8,000,000 characters of constraints |
| Time | 5 seconds requested per solver query, plus a 60 second timeout per executable invocation |

The reader applies limits during polynomial expansion as well as to the input file. Expansion can produce a file larger than 1 MiB, which exceeds the input limit on a second pass. Run untrusted files under separate resource controls.

Point queries accept integers and fractions. Use `check` and `patterns` for questions about the entire real domain, including irrational grades.
