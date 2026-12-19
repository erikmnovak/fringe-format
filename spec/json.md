# GeometricFringe 1 JSON companion

This optional representation exchanges normalized polynomial data. The [native grammar](fringe-1.ebnf) defines `.fringe` files. A program can support that grammar without implementing JSON. The JSON version described here is separate from any TamerOp serialization.

Compare [two-columns.fringe](../examples/semialgebraic/two-columns.fringe) with [two-columns.json](../examples/interop/two-columns.json). The [schema](geometric-fringe.schema.json) checks their companion's structure. A complete reader also enforces the constraints below and the [geometry rules](fringe-1.md#5-validity-and-exact-encoding).

## Region language boundary

This schema and its coefficient arrays are specific to [PolynomialQQ 1](languages/polynomial-qq-1.md). The native `requires` mechanism has no corresponding slot in GeometricFringe 1. An exporter must report unsupported for [RestrictedAnalytic 1](languages/restricted-analytic-1.md) or an unknown language. It cannot drop functions or quantifiers, omit a requirement or insert sampled polynomials. A separately justified conversion may first produce a new PolynomialQQ presentation.

## Document shape

Use UTF-8 JSON with one object, unique keys, no byte order mark and no extra members. Integer fields use integer literals without a decimal point or exponent. Treat arbitrary precision integers exactly or report a limit.

| Member | Meaning |
| --- | --- |
| `kind`, `schema_version` | `"GeometricFringe"` and integer `1` |
| `n`, `order` | Number of parameters, at least one, and `"product"` |
| `region_language` | `"PolynomialQQ"` |
| `coeff_field` | `{"kind":"qq"}` or `{"kind":"fp","p":5}` with any prime substituted for 5 |
| `regions` | Object mapping distinct valid names to formulas |
| `ups`, `downs` | Ordered arrays of region names for columns and rows. Preserve repetitions. |
| `phi.columns` | One sparse array per column, including empty arrays for zero columns |

A formula is a JSON Boolean or a single member object. The key `not` takes one formula. The keys `all` and `any` take nonempty arrays of formulas. The keys `lt`, `le`, `eq`, `ge` and `gt` compare a polynomial to zero using $<,\le,=,\ge,>$ respectively.

A polynomial is an array of distinct terms `[coefficient, exponents]`. Each coefficient is a nonzero reduced fraction string with positive denominator, including `"1/1"` for 1. Use no leading plus sign or leading zeros. Exponents are exactly `n` nonnegative integers in coordinate order. An exponent vector occurs at most once. The empty array represents zero. For instance `y >= x^2` in coordinates $(x,y)$ becomes the following atom.

```json
{"ge": [["1/1", [0, 1]], ["-1/1", [2, 0]]]}
```

The atom can occur inside a larger formula even when it is not an upset by itself.

## Matrix positions

A sparse column lists pairs `[row, value]` in strictly increasing **zero based** row order. Check each index against the size of `downs`. Over the rationals use the same fraction strings as for polynomials. Over a prime field use integer residues from 1 to $p-1$. Omit zeros. Thus the matrix of the rational example has this representation.

```json
{"columns": [[[0, "1/1"], [1, "1/1"]], [[0, "1/1"], [1, "-1/1"]]]}
```

Native sparse triples are ordered `row column coefficient` with both indices starting at 1. The second JSON column's final pair becomes `2 2 -1` in the text.

## What survives a conversion

Parameter **order** survives through the exponent positions. Parameter **names** have no slot in this companion. The reference importer generates `x1` through `xn`. Region names, multiplicities, matrix values, exact boundaries and the resulting module survive. Whitespace, comments, term order and factorization can change.

```sh
python3 -m reference to-json examples/semialgebraic/two-columns.fringe
python3 -m reference from-json examples/interop/two-columns.json
```

Neither conversion verifies closure or overlap. Validate any resulting file before relying on those properties. JSON Schema by itself cannot establish primality, exact rational reduction, exponent dimensions tied to `n`, row bounds tied to `downs`, monotonicity or feasibility of real predicates.
