# Fringe

Ezra Miller introduced **fringe presentations** in [*Data structures for real multiparameter persistence modules*](https://arxiv.org/pdf/1709.08155#page=43). Fringe is a standalone file format for writing them down.

A `.fringe` file describes a persistence module using a matrix and a **region** of parameter space for each row and each column. To find the vector space at a point, we keep exactly the rows and columns whose regions contain that point. Each remaining column gives a vector with one coordinate per remaining row. The space consists of all linear combinations of these vectors.

In ordinary persistence, the endpoints of a finite bar record a birth and a death. With two real parameters, a module can require [a generator at every point of a curve](guide/subanalytic.md). In that example, we use the matrix $[1]$ over $\mathbb Q$. Since both the row region and the column region contain the entire curve, the same column supplies the vector $1$ at every point along it.

The matrix and its regions determine [all the vector spaces and linear maps](guide/maps.md) of the module, even when the parameters vary continuously. We can therefore describe the module exactly without sampling it on a grid.

## The four parts of a Fringe file

The file [interval.fringe](examples/basic/interval.fringe) describes a single bar $[0,2)$. We want a copy of $\mathbb Q$ at each point of the interval and the zero space elsewhere. Within the interval, every map should send $1$ to $1$.

Our [fringe presentation](spec/fringe.md#1-mathematical-scope) uses the same matrix $[1]$ as in the example with the curve. Here we call the real parameter `t`. We assign the region **`born`** ($t\ge0$) to the column and **`alive`** ($t<2$) to the row. We keep the entry $1$ exactly where the two regions overlap, on $[0,2)$.

```text
# 1. Preamble
fringe
field Q                # Q selects the rational numbers.
parameters t           # Name the parameter t.

# 2. Region definitions
region born = t >= 0   # Name this region born.
region alive = t < 2   # Name this region alive.

# 3. Column and row assignments
columns born           # Use born for the column.
rows alive             # Use alive for the row.

# 4. Matrix entries
matrix dense           # dense is a keyword. List every entry by row.
  1
```

A `#` starts a comment. You can omit the numbered headings and blank lines as long as you keep the four parts in order. We write $A$ for the matrix, which has no name in the file.

| Part | What you write |
| --- | --- |
| 1. Preamble | Specify [where the module is defined](#grading-domains-and-region-languages) and choose a field for the matrix. Here the header `fringe` and `parameters t` give the real line, and `field Q` makes the entries rational. |
| 2. Region definitions | Name each region and give the condition for belonging to it. For example, `region born = t >= 0` gives the name `born` to the set of all $t\ge0$. |
| 3. Column and row assignments | After `columns`, give one region name per column. After `rows`, give one per row. Number both lists from 1. Their lengths determine the size of $A$. |
| 4. Matrix entries | Use `matrix dense` to list every entry by row. For [sparse form](#how-to-read-a-sparse-matrix), write `matrix sparse` followed by the number of nonzero entries, then give the row, column and value of each. |

The words `region`, `columns` and `dense` have [fixed meanings in these positions](spec/fringe.md#names-and-keywords). We chose the name `born`. To rename it to `U`, change its definition in part 2 to `region U = t >= 0` and its assignment in part 3 to `columns U`. The column still uses the same region. Changing only the assignment would leave `U` undefined.

## How a matrix specifies the spaces

In the interval file, each real value of $t$ is a **grade**. For example, $1$ and $2$ are both grades, even though only $1$ belongs to the interval. With two real parameters `x` and `y`, a grade is a point $p=(x,y)$ in the plane. We write $p\le q$ when each coordinate of $p$ is at most the corresponding coordinate of $q$.

A **persistence module** assigns a vector space $M_p$ over the field in the preamble to each grade $p$ and a linear map $M_p\to M_q$ to each pair $p\le q$. These **structure maps** tell us what happens to a vector as we move up in the order. Staying at the same grade gives the identity map, and going through an intermediate grade gives the same map as going directly.

A column or row of $A$ is **active** at $p$ if its region contains $p$. Keep just the active rows and columns, in their original order, to obtain the matrix $A_p$.

Read down a column of $A_p$ to obtain a vector. Row $j$ lists coordinate $j$ of all these vectors. For example, if the columns are $(1,1)$ and $(1,-1)$, the first row contains two ones, while the second contains 1 and $-1$.

Fringe defines $M_p$ to consist of all linear combinations of these column vectors. With two columns $v_1,v_2$, we obtain the vectors $u_1v_1+u_2v_2$ as $u_1,u_2$ range over the field. In general these combinations are exactly the outputs $A_pu$ as the tuple of coefficients $u$ varies. Their set is the **image** of $A_p$, also called its **column span**. Two choices of coefficients represent the same vector in $M_p$ whenever they give the same output.

In the interval example, $A=[1]$ over the field $\mathbb Q$ of rational numbers. The column is active when $t\ge0$ and the row when $t<2$. At $t=-1$ the row named `alive` is active, but the column is absent, so the space is zero.

| Grade | Column active? | Row active? | Space $M_t$ |
| --- | --- | --- | --- |
| $t<0$ | No | Yes | Zero, since the empty sum is zero |
| $0\le t<2$ | Yes | Yes | $\mathbb Q$, since multiplication by 1 gives every rational number |
| $t\ge2$ | Yes | No | Zero, since the output has no coordinates |

The structure map from $s$ to $t$ keeps the coordinate when $0\le s\le t<2$, so it is the identity. The map from $1$ to $2$ deletes the only coordinate and sends every vector to zero. Changing `t < 2` to `t <= 2` includes the right endpoint.

## Which regions can the matrix use?

The interval illustrates the [three conditions on the regions](spec/fringe.md#4-validity-conditions).

1. Each column region must be an **upset**. If a column is active at $p$, it stays active at every $q\ge p$. Once $t\ge0$, increasing $t$ keeps the column active.
2. Each row region must be a **downset**. If a row is active at $q$, it was active at every $p\le q$. Whenever $t<2$, decreasing $t$ keeps the row active.
3. For each **nonzero entry**, its row and column must be active together at some grade. The entry $1$ occurs in the active matrix throughout $[0,2)$.

What if we replace `region alive = t < 2` with `region alive = t < 0`? Both regions still satisfy their order conditions, but no grade satisfies both $t\ge0$ and $t<0$. The [resulting file](conformance/invalid/empty-overlap.fringe) is invalid because its entry $1$ never occurs in an active matrix. Replacing the entry by $0$ gives a valid presentation of the zero module.

## A free coordinate on the integer lattice

How can we give the space dimension one at $x=0,1,2$ for **every** integer $y$ and dimension zero everywhere else? In [strip.fringe](examples/lattice/strip.fringe), we give the column a lower bound on $x$ and the row an upper bound on $x$. A star in the second position leaves $y$ free.

```text
# 1. Preamble
fringe lattice
field Q
parameters x y

# 2. Region definitions
region F = flat(0, *)
region E = injective(2, *)

# 3. Column and row assignments
columns F
rows E

# 4. Matrix entries
matrix dense
  1
```

The header `fringe lattice` gives us integer coordinates, which we still compare coordinatewise. We chose the names `F` and `E`. The [Flange language](spec/languages/flange.md) supplies `flat` and `injective`. Here `flat(0, *)` means $x\ge0$ and `injective(2, *)` means $x\le2$. A **flange presentation** uses a flat for each column and an injective for each row.

![Filled dots show the column region, the row region and their intersection. At every integer height the shared positions are 0, 1 and 2.](diagrams/strip.svg)

At $(0,-1)$ and $(2,1)$ the active matrix is $[1]$, and the map between them keeps the coordinate. One more step to $(3,1)$ removes the row and sends 1 to zero. Why use a star instead of a very small lower bound? For any integer bound on $y$ there is a lower grade in the strip that the column would miss.

## Two ways out of a vertex

In [branches.fringe](examples/finite/branches.fringe) a vector at `b` can travel through `c` to either `d` or `e`. Both destinations have dimension one. Does the vector survive both trips?

```text
# 1. Preamble
fringe finite
field Q
vertices a b c d e
relations 4
  a c
  b c
  c d
  c e

# 2. Region definitions
region U = up(a)
region V = up(b)
region D = down(d)
region E = down(e)

# 3. Column and row assignments
columns U V
rows D E

# 4. Matrix entries
matrix dense
  1 1
  1 0
```

With `fringe finite` the grades are the vertices of a finite partially ordered set (poset). We chose the five vertex names and the four region names. The words `vertices` and `relations` introduce the order. Each of the four pairs puts the smaller vertex first. For example, `b c` and `c e` give $b<c<e$, so there is a map from `b` to `e`. Neither `d` nor `e` lies above the other.

The column region `up(b)` contains `b` and everything above it. The row region `down(d)` contains `d` and everything below it. Thus row 1 survives at `d` and row 2 at `e`. At `c` both rows and both columns are active. We want the columns to agree at `d` and differ at `e`, so we give them the same first coordinate and different second coordinates.

![Arrows lead from a and b through c to d and e. Column 2 is the vector (1,0) at b and c. Keeping row 1 sends it to 1 at d. Keeping row 2 sends it to 0 at e.](diagrams/branches.svg)

At `b` only the second column is active. Its vector $(1,0)$ reaches `c` unchanged. The map to `d` keeps row 1 and sends it to 1. The map to `e` keeps row 2 and sends it to 0. **Which column accounts for the dimension at `e`?** The first column, $(1,1)$ at `c`, still gives 1 there.

### How do we declare 20,000 vertices?

Write **`vertices 20000`** to declare all the vertices from 1 through 20,000. Here is the complete file [indexed-20000.fringe](examples/finite/indexed-20000.fringe).

```text
fringe finite
field Q
vertices 20000
relations 2
  20000 7
  7 1

region U = up(20000, 27)
region D = down(1, 27)

columns U
rows D

matrix dense
  1
```

The pairs put vertex `20000` below `7` and `7` below `1`. Only the paths determine which distinct vertices are comparable. Vertex `27` occurs in neither pair, so it is isolated. Yet both regions include it as a generator. The matrix entry 1 therefore contributes at all four vertices, and the remaining 19,996 carry the zero space.

The [finite poset guide](guide/finite.md#which-vertices-do-the-numbers-identify) follows the vector from `b` again after numbering the five vertices. The [finite grading domain](spec/domains/finite.md#vertex-names-and-indices) gives the rules for choosing names or indices.

## How two vectors become equal

In [two-columns.fringe](examples/semialgebraic/two-columns.fringe), we choose `x` and `y` as parameter names and `U`, `everywhere` and `early` as [region names](spec/fringe.md#names-and-keywords). The keyword `true` makes the region named `everywhere` the entire plane.

```text
# 1. Preamble
fringe
field Q
parameters x y

# 2. Region definitions
region U = x >= -1 and y >= 0 and (x >= 0 or y >= x^2)
region everywhere = true   # We chose everywhere for the whole plane.
region early = 4*y < 1     # We chose early for the region y < 1/4.

# 3. Column and row assignments
columns U U                # Both columns use the region named U.
rows everywhere early

# 4. Matrix entries
matrix dense
  1  1
  1 -1
```

How large is $A$? Part 2 defines three regions. In part 3, `columns U U` gives **two columns** because each occurrence of `U` counts separately. The two names in `rows everywhere early` give two rows. Thus $A$ is a $2\times 2$ matrix whose columns differ in the second row.

Why these entries? We want the two columns to agree and remain nonzero when only the first row is active. We therefore put $1$ in both entries of that row. With this choice, the columns of $A$ are linearly independent exactly when their second coordinates differ. Over $\mathbb Q$ we choose $1$ and $-1$.

At $p=(-1/4,1/16)$ we have $x\ge-1$, $y=x^2\ge0$ and $4y<1$, so both columns and both rows are active. The two columns $(1,1)$ and $(1,-1)$ span $\mathbb Q^2$ because the determinant is $-2$. At $q=(0,1/4)$ both columns are still active, but $4y=1$ excludes the second row. Each column now consists of the single entry 1, so $M_q=\mathbb Q$.

![The left panel gives the dimension at each point. The matrices on the right show how deleting the second coordinate sends both columns at p to 1 at q.](diagrams/two-columns.svg)

The [order conditions](guide/regions.md) explain how to follow a vector from $p$ to $q$ when $p\le q$. Every column active at $p$ stays active at $q$, and every row active at $q$ was active at $p$. Keeping just the row coordinates active at $q$ sends each column at $p$ to its counterpart at $q$. This projection therefore sends their span into $M_q$.

Here $p\le q$ and the map is $(a,b)\mapsto a$. It sends both $(1,1)$ and $(1,-1)$ to 1 and their difference $(0,2)$ to zero. Over [the field with two elements](examples/algebra/two-columns-f2.fringe), $-1=1$, so the columns already agree at $p$. The same regions then give dimension one at both grades.

### Which columns contribute to the dimension?

At a fixed grade, read the columns in file order. For each column ask three questions.

| Question | Test |
| --- | --- |
| Is it active? | Its region contains the grade. |
| Does the active column give a nonzero vector? | At least one entry in the active rows is nonzero in the field. |
| Does it increase the dimension of the span so far? | Its vector lies outside the span of the preceding active columns. |

At $q$ the active matrix is $[1,1]$. Both columns are nonzero, but the second repeats the first. Compare [replacement.fringe](examples/basic/replacement.fringe) at $t=1$, where the active matrix is $[0,1]$. Both columns are active there too. The first [gives the zero vector](guide/maps.md#does-a-vector-persist-from-0-to-1), so only the second increases the dimension.

## How to read a sparse matrix

The first three parts of [three-births-dense.fringe](examples/algebra/three-births-dense.fringe) and [three-births.fringe](examples/algebra/three-births.fringe) are identical. We named the column regions `A`, `B` and `C` and the row regions `L` and `R`. The dense file ends with the assignments and all six entries.

```text
columns A B C
rows L R

matrix dense
  1 2 3
  0 4 4
```

In the sparse file only part 4 changes. The `5` counts the nonzero entries. Each line that follows gives the **row, column and value**, with both indices starting at 1.

```text
matrix sparse 5
  1 1 1
  1 2 2
  1 3 3
  2 2 -1
  2 3 4
```

The line `1 3 3` puts 3 in row 1, column 3. Reversing the indices would ask for row 3 in a matrix with only two rows. No line lists row 2, column 1, so its entry is zero. Both files declare `field Fp 5`, so the $-1$ in row 2, column 2 equals $4$ in the dense file.

The file finishes after the required entries. Here the dense form needs two rows of three entries each and the sparse form needs five triples. Missing or extra data make the file invalid.

## Grading domains and region languages

The [interval](#the-four-parts-of-a-fringe-file), the [strip](#a-free-coordinate-on-the-integer-lattice) and the [finite poset](#two-ways-out-of-a-vertex) all use the same rules to compute spaces and maps from a matrix and its regions. The **[Fringe core](spec/fringe.md)** gives these rules for any partially ordered set.

What can we tell from the line `columns born` alone? We know that column 1 uses the region named `born`. To decide where it is active, we need the preamble and the definition of `born`.

The header selects the **[grading domain](spec/README.md#grading-domains)**, which specifies the grades and their order. Each domain has a default **[region language](spec/README.md#selecting-a-language)**, which tells us how to read the expression after `=` in the definition of `born`.

![The same assignment columns born uses a real formula in PolynomialQQ or RestrictedAnalytic, a flat on the integer lattice or an upset generated by a vertex on the finite poset.](diagrams/domains.svg)

The two real expressions assume `parameters t`. The column becomes active at $0$ in the PolynomialQQ example and at $e^{-1}$ in the RestrictedAnalytic example. On the integer line `flat(0)` contains the integers starting at 0. In the finite example the column becomes active at the vertex `inside`.

Compare [the real interval](examples/basic/interval.fringe), [its restriction to the integers](examples/lattice/interval.fringe) and [a chain of three vertices](examples/finite/interval.fringe). All three files use `field Q`, `columns born`, `rows alive` and the matrix $[1]$.

| What does the file specify? | Real line | Integer line | Finite chain |
| --- | --- | --- | --- |
| Header | [`fringe`](spec/domains/real.md) | [`fringe lattice`](spec/domains/lattice.md) | [`fringe finite`](spec/domains/finite.md) |
| Grades | `parameters t` | `parameters t` | `vertices before inside after` |
| Order | Usual order on $\mathbb R$ | Usual order on $\mathbb Z$ | The pairs `before inside` and `inside after` |
| Default language | [PolynomialQQ](spec/languages/polynomial-qq.md) | [Flange](spec/languages/flange.md) | [Finite](spec/languages/finite.md) |
| Expression for `born` | `t >= 0` | `flat(0)` | `up(inside)` |
| Expression for `alive` | `t < 2` | `injective(1)` | `down(inside)` |
| Where is the space nonzero? | $0\le t<2$ | $t=0$ or $t=1$ | Only at `inside` |

Why [declare the lattice](guide/flange.md#why-declare-the-lattice) if we can already write `t >= 0` and `t < 2`? Both real languages give a space at $3/2$. On the integer line $3/2$ is not a grade, and 1 is the last grade below 2.

Send $t<0$ to `before`, $0\le t<2$ to `inside` and $t\ge2$ to `after`. This assignment preserves order on either line and matches the active columns and rows. The finite file gives the spaces and maps at the three vertices. To [recover them at the original grades](guide/finite.md#an-interval-and-three-vertices), we also need the assignment and its domain.

### Changing the language on a fixed domain

The [real grading domain](spec/domains/real.md) admits two region languages. [PolynomialQQ](spec/languages/polynomial-qq.md) describes semialgebraic regions over the rationals, including piecewise linear regions. [RestrictedAnalytic](spec/languages/restricted-analytic.md) also allows restricted exponential, sine and cosine functions and quantification over real variables. Both use the same order on $\mathbb R^n$.

To select RestrictedAnalytic, add one `requires` record after `parameters`. In the next example the language lets us describe the points above an exponential arc.

```text
parameters x y
requires fringe.restricted-analytic

region birth = exists(t, 0 <= t and t <= 1 and t <= x and rexp(-t) <= y)
```

We chose `birth` as the name of the region and `t` as the variable local to `exists`. The language supplies `exists` and `rexp`. Only `x` and `y` are parameters.

A grade $(x,y)$ belongs to `birth` exactly when some point $(t,e^{-t})$ on the arc with $0\le t\le1$ satisfies both $t\le x$ and $e^{-t}\le y$. See the [complete file](examples/subanalytic/projected-arc.fringe) and the [derivation of its support](guide/subanalytic.md).

## Guides

The [specification overview](spec/README.md) pairs each specification with its grammar. The [example collection](examples/README.md) gives complete files and explains what to check in each one.

| Question | Guide |
| --- | --- |
| How do a real interval and a chain of three vertices correspond? | [An interval and three vertices](guide/finite.md#an-interval-and-three-vertices) |
| How do I write a flange and follow a vector on the integer lattice? | [Free coordinates and projections](guide/flange.md) |
| How do I write a presentation on a finite poset? | [Vertices, regions and paths](guide/finite.md) |
| How do I write an upset or a downset in the plane? | [Staircases, strips and curved boundaries](guide/regions.md) |
| How do I use an exponential curve as a boundary? | [A birth along an exponential arc](guide/subanalytic.md) |
| How do I compute a structure map? | [Spaces and structure maps](guide/maps.md) |
| How do SCC2020 and Fringe differ? | [A merge as a quotient and as an image](guide/scc2020.md) |

## Conformance

The [conformance guide](conformance/README.md) pairs valid files with expected results and explains which rules the invalid files break. For a [finite poset](conformance/README.md#checking-a-finite-poset), check every vertex and every comparison. Choose the checks that match [what your program supports](spec/fringe.md#implementations).

## Contributing

To propose a [grading domain](spec/README.md#defining-another-grading-domain), a [region language](spec/README.md#defining-another-language) or a change to the [Fringe core](spec/fringe.md), contact [Erik Novak](https://github.com/erikmnovak) by [opening an issue](https://github.com/erikmnovak/fringe-format/issues/new).

## License

The [MIT license](LICENSE) covers the entire repository.
