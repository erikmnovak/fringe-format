# The Fringe file format

A `.fringe` file specifies a fringe presentation over a field and a partially ordered set of grades. It gives a matrix and assigns a region (a set of grades) to each column and row.

[Conventions](#file-conventions) · [Preamble](#preamble) · [Regions](#region-definitions) · [Columns and rows](#columns-and-rows) · [20,000 vertices](#a-chain-of-20000-vertices) · [Matrices](#matrix-entries) · [Validity](#validity-conditions) · [Spaces and maps](#spaces-and-maps)

## A complete file

[three-births-dense.fringe](examples/algebra/three-births-dense.fringe) uses two real parameters and a matrix over the field of five elements.

```text
fringe
field Fp 5
parameters x y

region A = x >= 0 and y >= 1
region B = x >= 1 and y >= 0
region C = x + y > 3
region L = x < 3
region R = y <= 2

columns A B C
rows L R

matrix dense
  1 2 3
  0 4 4
```

The [Fringe core](spec/fringe.md#records) fixes the order of the four parts. The preamble names the coordinates `x` and `y`. The next five records define regions. The assignments `columns A B C` and `rows L R` give three columns and two rows. The final block lists the entries by row.

The entry in row 2, column 3 is $4$. Its row uses `R` and its column uses `C`. The entry occurs exactly where the two conditions $y\le2$ and $x+y>3$ hold together.

## File conventions

- Use [UTF-8](spec/fringe.md#numbers-lines-and-comments) without a byte order mark or NUL. Outside comments, use printable ASCII, tabs and LF or CRLF line endings. A `#` starts a comment that runs to the end of the line. Blank lines and indentation are optional.
- Write one record per line. Separate items with spaces or tabs. A region expression can continue across lines while parentheses are open.
- [Names](spec/fringe.md#names-and-keywords) are case sensitive. Start with a letter or underscore, then use letters, digits or underscores. The words `true`, `false`, `not`, `and` and `or` are reserved.
- Indices for vertices, rows, columns and list positions start at 1.

To split a [list of names](spec/fringe.md#lists-of-names) across lines, open a parenthesis on the same line as `parameters`, `vertices`, `columns` or `rows`. The [following assignment](examples/algebra/three-births-multiline.fringe) is equivalent to `columns A B C`.

```text
columns (
  A B   # Columns 1 and 2
  C     # Column 3
)
```

## Preamble

The header selects the **grading domain**, which determines the grades and their order. Write the header on one line, then give the field on the next record.

| Header | After the field | Grades and order |
| --- | --- | --- |
| [`fringe`](spec/domains/real.md) | `parameters` and an optional `requires` record | Real tuples, compared coordinatewise |
| [`fringe lattice`](spec/domains/lattice.md) | `parameters` | Integer tuples, compared coordinatewise |
| [`fringe finite`](spec/domains/finite.md) | `vertices` followed by `relations` and any order records it requires | Vertices, compared by equality and directed paths |

The field governs the matrix and the vector spaces. In the opening file, `x` and `y` still range over all real numbers.

- `field Q` selects the rationals. Write matrix entries as integers or fractions with a positive denominator, such as `-2/3`.
- `field Fp` followed by a prime selects the field of that order. Write integer entries. With `field Fp 5`, for instance, reduce them modulo 5.

After `parameters`, give one or more distinct names in coordinate order. With `parameters x y`, the grade $(2,3)$ has $x=2$ and $y=3$.

### Vertices and relations

For a finite poset, list distinct [vertex names](examples/finite/branches.fringe) as in `vertices a b c d e`, or give a count as in [`vertices 20000`](examples/finite/indexed-20000.fringe). The count declares every index from 1 through 20,000, including isolated vertices. It imposes no order between distinct vertices.

With a count, as in `relations 4`, give exactly that many records to generate the order. Each pair gives the lower vertex first, so `a c` puts `a` below `c`. Paths supply all implied comparisons. Cycles, including loops, are invalid. Use `relations 0` when all distinct vertices are incomparable.

For named vertices, list the pairs explicitly. For numbered vertices, you can also use the following forms.

| Form | Meaning |
| --- | --- |
| [`relations chain`](spec/domains/finite.md#chains-and-grids) | Order all indices from smallest to largest. No further order records follow. |
| [`relations grid 2 3`](examples/finite/grid.fringe) | Order six vertices coordinatewise on a grid. The last coordinate changes fastest. The positive lengths must multiply to the vertex count. No further order records follow. |
| [`chain 1..3`](spec/domains/finite.md#combining-chains-and-pairs) | One record in a counted block. It gives `1 2` and `2 3`. |
| [`pairs 1..2 4..5`](examples/finite/grid-generators.fringe) | One record in a counted block. Match ranges of equal length in order, giving `1 4` and `2 5`. |

## Region definitions

Write `region` followed by a name, `=` and an expression. Define each region name once. A definition cannot refer to another region. All definitions use the same [region language](spec/README.md#selecting-a-language). Only the real domain allows `requires`.

### PolynomialQQ

The default for `fringe` is [PolynomialQQ](spec/languages/polynomial-qq.md#2-syntax). Compare polynomials with rational coefficients using `<`, `<=`, `==`, `>=` or `>`. Combine comparisons with `not`, `and` and `or`, in decreasing order of precedence. The constants `true` and `false` denote the whole domain and the empty set.

Write products explicitly (`2*x`) and fractions exactly (`1/2`). Decimal literals are invalid. After `^` give a nonnegative integer and after `/` a positive integer. To give two bounds, write two comparisons joined by `and`, as in `0 <= x and x <= 1`. A single `=` introduces a definition. Use `==` to test equality.

### RestrictedAnalytic

For real grades, write `requires fringe.restricted-analytic` immediately after `parameters` to extend PolynomialQQ with [restricted functions and real quantification](spec/languages/restricted-analytic.md#3-mathematical-meaning).

The functions `rexp`, `rsin` and `rcos` give the exponential, sine and cosine on $[-1,1]$ and return zero elsewhere. Angles are in radians. In [projected-arc.fringe](examples/subanalytic/projected-arc.fringe), `exists` asks whether any real value of `t` satisfies all four inequalities.

```text
region birth = exists(t, (
    0 <= t and t <= 1 and
    t <= x and rexp(-t) <= y
))
```

The first two inequalities restrict `t` to $[0,1]$. The variable is local to `exists`. Its name must differ from those of the parameters and any variables bound by an enclosing `exists`.

### Flange

The header `fringe lattice` selects [Flange](spec/languages/flange.md). Give one integer or `*` per parameter, in order, separated by commas. Each integer gives an inclusive lower bound in `flat` or an inclusive upper bound in `injective`. A star leaves that coordinate free.

With `parameters x y`, the following [column and row regions](examples/lattice/strip.fringe) intersect at $x=0,1,2$ for every integer $y$.

```text
region F = flat(0, *)
region E = injective(2, *)
```

### Finite

The header `fringe finite` selects the [Finite language](spec/languages/finite.md). Use the names or indices declared by `vertices`. In [diamond.fringe](examples/finite/diamond.fringe), `up(left, right)` contains both listed vertices and everything above either of them. The expression `down(left, right)` contains both vertices and everything below either. Each expression defines one region.

The constants `true` and `false` denote all vertices and no vertices, respectively. Both `up()` and `down()` are empty.

## Columns and rows

Write `columns` first and `rows` second. Use only defined regions. Both records are required, even for [empty lists](examples/basic/zero.fringe). Read the names from left to right. Each occurrence assigns a separate position. On any domain, `columns A*2 B` expands to `columns A A B`. The repetition count must be positive.

### A chain of 20,000 vertices

In [chain-20000.fringe](examples/finite/chain-20000.fringe), each vertex determines one column region and one row region.

```text
fringe finite
field Q
vertices 20000
relations chain

region U[i in vertices] = up(i)
region D[i in vertices] = down(i)

columns U[*]
rows D[*]

matrix identity
```

Only a numeric vertex count supplies the index set `vertices` for [families of regions](spec/fringe.md#families-of-regions). The first family defines `U_1` through `U_20000`, the second `D_1` through `D_20000`. For instance, column 3 uses `up(3)` and row 3 uses `down(3)`. Generated names must be distinct from all other region and family names.

To use a $100\times200$ grid on the same vertices, replace `relations chain` with `relations grid 100 200`. The family definitions, assignments and identity matrix stay the same.

| Assignment item | Expansion |
| --- | --- |
| `U[3]` | `U_3` |
| `U[2..4]` | `U_2 U_3 U_4` |
| `U[2..4]*2` | `U_2 U_3 U_4 U_2 U_3 U_4` |
| `U[*]` | Every member in increasing index order |

Keep each selector together without spaces. Ranges include both endpoints and follow index order, even when vertices are incomparable. To assign the same region to every column, define `region everywhere = true` and write [`columns everywhere*20000`](examples/finite/constant-20000.fringe).

## Matrix entries

Count the assignments after expansion. With $m$ rows and $n$ columns the matrix has size $m\times n$. Choose one of the [five forms](spec/fringe.md#matrices). The file ends after the required entries.

| Record | Entries |
| --- | --- |
| `matrix dense` | Write $m$ lines of $n$ entries each, including zeros. If there are rows but no columns, use another form. |
| `matrix sparse K` | Replace `K` by the number of nonzero entries. Write that many lines, each giving the row index, column index and value. |
| `matrix identity` | Requires $m=n$. The diagonal entries are 1 and the rest are zero. No entries follow. |
| `matrix diagonal` | Write $\min(m,n)$ scalars in diagonal order starting at $(1,1)$, including zeros. They may span several lines. All other entries are zero. |
| `matrix constant a` | Replace `a` by the scalar shared by all entries. No entries follow. |

In [sparse form](examples/algebra/three-births.fringe), the opening file ends with the following records.

```text
matrix sparse 5
  1 1 1
  1 2 2
  1 3 3
  2 2 -1
  2 3 4
```

List positions in any order, at most once each. Every listed value must be nonzero in the field. Omitted entries are zero. The record `2 2 -1` gives the same entry as the dense file because $-1=4$ in $\mathbb F_5$. Use `matrix sparse 0` for a zero matrix of any shape.

## Validity conditions

In addition to the syntax rules, check the [three conditions on the assigned regions](spec/fringe.md#4-validity-conditions).

1. Each column region is an **upset**. If it contains $p$, it contains every $q\ge p$.
2. Each row region is a **downset**. If it contains $q$, it contains every $p\le q$.
3. For each entry that is nonzero in the field, its column region and row region must have at least one grade in common. This includes entries supplied by `matrix identity`, `matrix diagonal` and `matrix constant`.

## Spaces and maps

At a grade $p$, keep the rows and columns whose regions contain $p$, in their original order. The [vector space](spec/fringe.md#the-vector-space-at-a-grade) at $p$ is the span of the resulting columns. Its dimension is the rank over the declared field. The space is zero if either list of retained indices is empty.

For $p\le q$, the [structure map](spec/fringe.md#the-structure-map-between-grades) keeps the coordinates indexed by rows that remain at $q$. In the [opening file](#a-complete-file), both rows occur at $(1,1)$. Only row `R` remains at $(3,2)$, so the map sends $(u,v)$ to $v$.

[Specifications and grammars](spec/README.md) · [Example files](examples/README.md) · [Writing large presentations](guide/compact.md) · [Conformance](conformance/README.md)
