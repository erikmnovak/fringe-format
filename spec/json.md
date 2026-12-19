# GeometricFringe JSON companion

The JSON companion represents a [Fringe presentation](fringe-1.md#1-mathematical-meaning) with polynomial regions. It records parameter order through the positions of exponents in each monomial. For `parameters x y`, the vector `[2, 0]` denotes $x^2y^0=x^2$. The JSON file retains the two positions and omits the names `x` and `y`.

Compare [two-columns.fringe](../examples/semialgebraic/two-columns.fringe) with [two-columns.json](../examples/interop/two-columns.json). The [schema](geometric-fringe.schema.json) fixes the keys `regions`, `ups` and `downs`. Inside `regions`, the keys `U`, `everywhere` and `early` are the names chosen in the Fringe file. The arrays `ups` and `downs` refer to those names. A complete reader also enforces the constraints below and the [geometry rules](fringe-1.md#5-validity-and-exact-encoding).

## Region language boundary

This schema and its coefficient arrays are specific to [PolynomialQQ 1](languages/polynomial-qq-1.md). Version 1 of the JSON schema cannot express a `requires` record. An exporter must report unsupported for [RestrictedAnalytic 1](languages/restricted-analytic-1.md) or an unknown language. It cannot drop functions or quantifiers, omit a requirement or insert sampled polynomials. A separately justified conversion may first produce a new PolynomialQQ presentation.

## Document shape

Use [UTF-8 JSON](https://www.rfc-editor.org/rfc/rfc8259.html) with one object, unique keys, no byte order mark and no extra members. Integer fields use integer literals without a decimal point or exponent. Treat arbitrary precision integers exactly or report a limit.

| Member | Meaning |
| --- | --- |
| `kind`, `schema_version` | `"GeometricFringe"` and integer `1` |
| `n`, `order` | Number of parameters, at least one, and `"product"` |
| `region_language` | `"PolynomialQQ"` |
| `coeff_field` | `{"kind":"qq"}` or `{"kind":"fp","p":5}` with any prime substituted for 5 |
| `regions` | Object mapping distinct valid names to formulas |
| `ups`, `downs` | `ups` lists the region name for each matrix column. `downs` does the same for each row. Preserve order and repetitions. |
| `phi.columns` | One array per entry of `ups`, in the same order. Each array lists the nonzero entries of that column. A zero column is `[]`. |

A formula is a JSON Boolean or an object with exactly one member. The Booleans `true` and `false` denote the entire parameter space and the empty set. The key `not` negates one formula. The keys `all` and `any` take nonempty arrays of formulas and express conjunction and disjunction respectively. The keys `lt`, `le`, `eq`, `ge` and `gt` compare a polynomial to zero using $<,\le,=,\ge,>$ respectively.

A polynomial is an array of distinct terms `[coefficient, exponents]`. Each coefficient is a nonzero reduced fraction string with positive denominator, including `"1/1"` for 1. Use no leading plus sign or leading zeros. Exponents are exactly `n` nonnegative integers in coordinate order. An exponent vector occurs at most once. The empty array represents zero. For instance `y >= x^2` in coordinates $(x,y)$ becomes the following atom.

```json
{"ge": [["1/1", [0, 1]], ["-1/1", [2, 0]]]}
```

The polynomial here is $y-x^2$. The key `ge` requires $y-x^2\ge0$. A reader checks [order closure](fringe-1.md#5-validity-and-exact-encoding) on the entire region formula in which this comparison occurs.

## Matrix positions

Number rows and columns from **1** in both JSON and Fringe text. The first array in `phi.columns` describes column 1. Each array lists pairs `[row, value]` in strictly increasing order of row index. With $m$ entries in `downs` the allowed row indices are $1,\ldots,m$. Over the rationals use the same fraction strings as for polynomials. Over a prime field use integer residues from 1 to $p-1$. Omit zeros. The member `phi` of [two-columns.json](../examples/interop/two-columns.json) is

```json
{"columns": [[[1, "1/1"], [2, "1/1"]], [[1, "1/1"], [2, "-1/1"]]]}
```

To write [sparse Fringe text](fringe-1.md#4-matrices), add the lengths of the column arrays to get the number of nonzero entries. Here the two arrays have two pairs each, so part 4 begins with `matrix sparse 4`. The pair `[1, "1/1"]` in the second column becomes `1 2 1`. The first number gives the row, the second gives the column and the third gives the coefficient.

## What survives a conversion

Each exponent position refers to a coordinate in the original parameter order. The JSON file omits parameter names, so a conversion back to native text can use `x1` through `xn`. Region names, multiplicities, matrix values, exact boundaries and the resulting module survive. Whitespace, comments, term order and factorization can change.

After conversion, check closure and overlap over the reals. In addition to schema validation, check the field, reduced fractions, distinct exponent vectors of length `n`, all region references, the column count against `ups` and row indices against `downs`.
