# Fringe 1 specification

A `.fringe` file describes one geometric fringe presentation over a real parameter space. Its meaning is independent of the choice of a finite encoding or a particular program. The [grammar](fringe-1.ebnf) and sections 1 through 7 are normative. Worked examples illustrate the rules.

## A complete file

```text
fringe 1
field Q
parameters x y

region U = x >= -1 and y >= 0 and (x >= 0 or y >= x^2)
region everywhere = true
region early = 4*y < 1

columns U U
rows everywhere early
matrix dense
  1  1
  1 -1
end
```

The [complete file](../examples/semialgebraic/two-columns.fringe) is also available as plain text. The two occurrences of `U` give two columns. At $p=(-1/4,1/16)$, both columns and both rows are active. Their matrix over $\mathbb Q$ has rank two. At $q=(0,1/4)$ the strict inequality in `early` fails. The first row survives, and the structure map from $p$ to $q$ projects onto its coordinate.

Changing `field Q` to `field Fp 2` makes the rank at $p$ equal to one because the columns now agree. The real inequalities still have their original meaning. Changing only `<` to `<=` in the original file would keep both rows at $q$. The distinction between these two boundary conventions is part of the module.

## 1. Mathematical meaning

Let $k$ be the field and let the ordered parameters give the coordinates of $\mathbb R^n$ with product order. Suppose the columns name upsets $U_1,\ldots,U_r$ and the rows name downsets $D_1,\ldots,D_m$. An upset contains every grade above each of its members. A downset contains every grade below each of its members.

The document denotes

$$
M=\operatorname{im}\left(
\bigoplus_{i=1}^r k[U_i]\xrightarrow{\Phi}
\bigoplus_{j=1}^m k[D_j]\right).
$$

Here $k[S]$ has value $k$ on $S$, zero elsewhere, and identity maps between comparable members of $S$. The entry $\Phi_{ji}$ acts by the same scalar at every point of $U_i\cap D_j$. Its component is zero elsewhere. A nonzero entry requires this intersection to be nonempty. Different components of an overlap share that scalar.

At grade $p$, retain precisely the columns and rows whose named regions contain $p$. The image of the resulting submatrix is $M_p$. If $p\le q$, every column active at $p$ is still active at $q$, and every row active at $q$ was active at $p$. Projecting onto the surviving row coordinates therefore sends $M_p$ into $M_q$. Indeed, the projection sends each retained column to the same column restricted to the new row list. The restrictions of these projections are the structure maps. They compose since deleting coordinates in two stages gives the same result as deleting them at once.

This interpretation determines what an importer must reconstruct. In particular, a single entry of 1 with both regions equal to `true` gives the constant module of dimension one. Interpreting this matrix as generators and relations for a cokernel would give zero.

## 2. Records

Read the following records in order. The first nonblank record after removing comments identifies the format and version. Return **unsupported** for an unknown version before interpreting any subsequent records. Apply the [grammar](fringe-1.ebnf) to logical records. This specification supplies the constraints on their values and interpretation.

| Record | Meaning |
| --- | --- |
| `fringe 1` | One geometric fringe presentation in version 1 |
| `field Q` or `field Fp p` | Rationals or the prime field of order $p$. Supply the prime as an integer. |
| `parameters x y ...` | One or more distinct names in coordinate order. Dimension is the number of names. |
| `requires id version` | Zero or more required extensions. See §6 before reading their payloads. |
| `region name = formula` | A named subset of the ambient space. Declare zero or more of these records. |
| `columns U ...` | Ordered list of birth regions. Each must be upward closed. |
| `rows D ...` | Ordered list of regions where row coordinates remain available. Each must be downward closed. |
| `matrix dense` or `matrix sparse` | Matrix entries in one of the forms in §4 |
| `end` | Required terminator. Only whitespace and comments may follow. |

Names and keywords are case sensitive. Use ASCII letters, digits and underscores, starting with a letter or underscore. The words `true`, `false`, `and`, `or` and `not` are reserved. Parameter names and region names have separate scopes. Each region is defined once. Region formulas use parameters, and the two ordered lists use declared region names. Regions have no evaluation order or references to other regions in version 1. Unused definitions are allowed. A name may occur any number of times in either list. Never merge equal columns or rows.

Use UTF-8 without a byte order mark or NUL. Outside comments only printable ASCII, tabs and the stated line endings are allowed. Ignore leading and trailing tabs and spaces. Separate fields within a header, a list or a matrix row by one or more spaces or tabs. A `#` begins a comment through the end of the physical line. Blank lines are ignored. LF and CRLF are supported. A region formula continues onto subsequent physical lines while parentheses remain open. Write one logical record per line otherwise. Join continued lines with a space. A final newline is optional. A lone carriage return is invalid.

## 3. Exact formulas

The language consists of Boolean combinations of polynomial comparisons with rational coefficients. It describes semialgebraic sets over the reals defined over $\mathbb Q$. No program text is executed.

| Expression | Meaning |
| --- | --- |
| `true`, `false` | All space and the empty set |
| `x*y >= 1` | A weak polynomial inequality |
| `4*y < 1` | An open boundary |
| `x^2 == 2` | Polynomial equality. The single `=` introduces a definition. |
| `not (x < 0 or y < 0)` | Complement of a union |
| `(x+y)^2 >= 1/3` | A polynomial comparison with an exact rational constant |

Use `*` for multiplication. Division is permitted only by a positive integer literal. For example, `x/2` and `1/2*x` are equivalent. Use `x*y >= 1` together with the sign hypotheses you need when replacing a reciprocal inequality. The syntax `y >= 1/x` is outside the language. Decimals, function calls, chained comparisons and implicit multiplication are excluded. Write `0 <= x and x <= 1`.

Read identifiers and digit strings as maximal tokens. Integers use ASCII decimal digits. Leading zeros are allowed except in version numbers. From strongest to weakest the operators are power, unary signs, multiplication and division by an integer, addition and subtraction, comparison, `not`, `and`, `or`. Division is exact rational division. Exponents are nonnegative integer literals. Exponent zero gives the constant polynomial 1. Thus `-x^2` means `-(x^2)`, and `(-x)^2` has a different meaning. Parenthesize nested powers and quotients used as bases, as in `(x/2)^2`. Products and sums associate to the left. Whitespace can separate tokens, but a comparison such as `>=` is a single token.

The monotonicity requirement concerns the entire region. For example `y >= x^2` alone fails the upset test on the whole plane. The complete region `U` in the example passes it. On the interval from $-1$ to $0$ the required lower bound on $y$ decreases to zero. It stays zero for all larger $x$.

## 4. Matrices

The row and column lists determine the shape. In dense form give one line per row and one scalar per column. In sparse form give one line per nonzero entry, in any order.

```text
matrix sparse
  # row   column   coefficient
    1       1         1
    1       2         1
    2       1         1
    2       2        -1
end
```

This replaces the entire matrix block in the opening file. Both indices start at **1**. Each index refers to a position in a list, so two occurrences of `U` remain distinguishable. Reject out-of-range indices, repeated positions and explicit zeros in sparse form. Unlisted positions are zero. An empty list consists of its keyword alone. Use sparse form when a nonempty row list has no columns. With zero rows, dense form has no data lines. The zero matrix can always be written as `matrix sparse` followed immediately by `end`.

Over $\mathbb Q$, write signed integers or fractions with a positive denominator, without internal whitespace. Over a prime field, use signed integers and reduce them modulo $p$. For example `-1` is 1 over $\mathbb F_2$. Check the prohibition of explicit sparse zeros after reduction.

## 5. Validity and exact encoding

Both empty and universal sets satisfy both closure tests. An unused definition need not be monotone. Referencing the same name on both sides imposes both tests. A zero entry imposes no overlap test.

A parser checks the grammar, arithmetic, version, field, names, references and matrix layout. It may read an expression without being able to prove that it is an upset. A reader reporting a **verified presentation** must also establish the following conditions.

1. For each column there is no $p\le q$ with $p\in U_i$ and $q\notin U_i$.
2. For each row there is no $p\le q$ with $q\in D_j$ and $p\notin D_j$.
3. For each nonzero entry some real $p$ belongs to both corresponding regions.

A violation of any rule makes the document invalid. A reader that cannot decide a condition must report an unresolved result if asked to verify it. A solver timeout or an unsupported operation leaves the decision unresolved. Finding no rational sample is insufficient. For example, the two regions below meet only at $\sqrt 2$.

```text
fringe 1
field Q
parameters x

region right = x >= 0 and x^2 >= 2
region left = x <= 0 or x^2 <= 2

columns right
rows left
matrix dense
  1
end
```

One exact encoding takes the feasible signatures

$$
\pi(p)=\big((1_{p\in U_i})_i,(1_{p\notin D_j})_j\big)
$$

in coordinatewise order. Write column bits first, then **complements** of row bits, in list order. Every bit is monotone. Use the same matrix with the induced masks on this finite poset. Pulling back the resulting images and row projections recovers the module in §1. A reader may choose a different encoding as long as it preserves the represented module, including its maps.

In implementations, let $I_p$ be the ordered active column positions and $J_p$ the ordered active row positions. Two useful identities follow immediately.

$$
\dim M_p=\operatorname{rank}_k \Phi[J_p,I_p],
\qquad
\operatorname{rank} M(p\le q)=\operatorname{rank}_k \Phi[J_q,I_p].
$$

The second identity uses the source columns and **target** rows. Matching these numbers alone does not establish that an importer preserved the maps.

## 6. Versioning and extensions

The integer in `fringe 1` identifies the core semantics. Ordinary version 1 documents need no `requires` record. This specification assigns no extensions. Each future extension must use an identifier with at least two lowercase labels separated by dots, preferably under a domain controlled by its publisher, and a positive version number. A label begins with a letter and may continue with letters, digits and hyphens. Each identifier may appear at most once. A reader must understand all the listed identifier and version pairs before interpreting the body.

For example, the following header fragment illustrates the reserved mechanism.

```text
fringe 1
field Q
parameters x y
requires org.example.restricted 1
```

A core reader stops here with **unsupported**. No rule permits replacing an unfamiliar predicate with `false` or silently passing over a record. An unrecognized record without a declared extension is invalid. A required extension may introduce new body syntax with a published interpretation. A change to the ambient order, image construction or meaning of any existing core document requires a new core version. Corrections to examples and clarifications that leave validity and meaning unchanged use the same header.

An extension specification must define its grammar, mathematical domain, validity conditions, interactions with other extensions and expected outcomes for examples. It must say which operations can be decided exactly and how to report missing evidence. No file author can require a reader to run supplied code or fetch external resources to interpret a core document. See the [design notes](../guide/design.md) for the case of restricted analytic functions.

## 7. Interchange and conformance

A document specifies a single source presentation. A writer that claims to preserve it must retain the ordered parameter names, region names and sets, both ordered lists including repetitions, the field and every matrix value. It may change comments, whitespace, arithmetic expressions, fraction reduction and matrix storage. No particular byte serialization is canonical. A transformation that changes these data while preserving the module is a different presentation.

The optional [JSON representation](json.md) is positional and loses parameter names. A computed encoding, a request for samples, an observation window, a proposed approximation error and a proof of that error are separate objects. None changes the interpretation of the source file.

Implementations should identify what they do. A syntax reader can return parsed data. A verifier must meet §5 before reporting success. An evaluator working with verified inputs must implement §1, including maps and exact boundary behavior. Limits must be explicit. Treating an incomplete list of signatures as complete is an error. The [conformance corpus](../conformance/README.md) includes inputs with distinct expected outcomes for these operations.
