# Fringe

Ezra Miller introduced **fringe presentations** in [*Data structures for real multiparameter persistence modules*](https://arxiv.org/pdf/1709.08155#page=43). Fringe is a standalone file format for writing them down.

A `.fringe` file describes a persistence module using a matrix and a **region** of parameter space for each row and each column. To find the vector space at a point, we keep exactly the rows and columns whose regions contain that point. Each column of the resulting matrix is a vector. The space consists of all linear combinations of these vectors.

In ordinary persistence, the endpoints of a finite bar record a birth and a death. With two real parameters, a module can require [a generator at every point of a curve](guide/subanalytic.md). In that example, we use the matrix $[1]$ over $\mathbb Q$. Since both the row region and the column region contain the entire curve, the same column supplies the vector $1$ at every point along it.

The matrix and its regions determine [all the vector spaces and linear maps](guide/maps.md) of the module, even when the parameters vary continuously. We can therefore describe the module exactly without sampling it on a grid.

Let’s read one file twice. First we’ll look at its [structure](#the-four-parts-of-a-fringe-file) to see what goes in each of the four parts. Then we’ll use the [Fringe core, grading domain and region language](#how-to-interpret-a-fringe-file) to interpret those same lines and [recover the spaces and maps](#how-a-matrix-specifies-the-spaces).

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
| 1. Preamble | Specify [where the module is defined](#how-to-interpret-a-fringe-file) and choose a field for the matrix. Here the header `fringe` and `parameters t` give the real line, and `field Q` makes the entries rational. |
| 2. Region definitions | Name each region and give the condition for belonging to it. For example, `region born = t >= 0` gives the name `born` to the set of all $t\ge0$. |
| 3. Column and row assignments | Assign one region to each column and one to each row, in order. Number both lists from 1, even if a [list spans several lines](#writing-long-lists-of-names). Their lengths determine the size of $A$. |
| 4. Matrix entries | Use `matrix dense` to list every entry by row. For [sparse form](#how-to-read-a-sparse-matrix), write `matrix sparse` followed by the number of nonzero entries, then give the row, column and value of each. You can also specify [identity, diagonal and constant matrices](spec/fringe.md#matrices) directly. |

The words `region`, `columns` and `dense` have [fixed meanings in these positions](spec/fringe.md#names-and-keywords). We chose the name `born`. To rename it to `U`, change its definition in part 2 to `region U = t >= 0` and its assignment in part 3 to `columns U`. The column still uses the same region. Changing only the assignment would leave `U` undefined.

## How to interpret a Fringe file

Should we keep column 1 of `interval.fringe` at $t=3/2$? The four parts tell us where to find the relevant lines. Three sets of rules tell us how to read them.

The **[Fringe core](spec/fringe.md)** tells us how a matrix and its regions define a module on any partially ordered set (poset). For instance, `columns born` in part 3 assigns the region named `born` to column 1. We keep that column at exactly the points in `born`.

The **[grading domain](spec/README.md#grading-domains)** specifies the points of the poset, called **grades**, and their order. The header in part 1 selects the domain. Here `fringe` and `parameters t` give us the real line with its usual order, so $3/2$ is a grade. Even though `field Q` makes the matrix entries rational, $t$ ranges over all real numbers.

The **[region language](spec/README.md#selecting-a-language)** tells us how to read the expression after `=` in part 2. Each domain has a default language. Here we use [PolynomialQQ](spec/languages/polynomial-qq.md), the default for real parameters. In `region born = t >= 0`, the expression `t >= 0` describes the nonnegative real numbers. Since $3/2\ge0$, we keep column 1.

![Column 1 uses born in all four cases. On the real line the lower bound is 0 or exp(−1), on the integer line it is 0, and on the finite poset the region includes inside and every vertex above it.](diagrams/domains.svg)

Follow `columns born` across the diagram. Both languages on the real line accept `t >= 0`. With [RestrictedAnalytic](#changing-the-language-on-a-fixed-domain) we can also write `t >= rexp(-1)`, which moves the lower endpoint to $e^{-1}$. On the [other two domains](#grading-domains-and-region-languages) the grades themselves change. We test whether a point of the [integer lattice](#a-free-coordinate-on-the-integer-lattice) or a vertex of a [finite poset](#two-ways-out-of-a-vertex) belongs to `born`.

## How a matrix specifies the spaces

At $t=3/2$ in `interval.fringe`, we also keep the row because $3/2<2$. Part 4 gives us the entry $1$. Its rational multiples form $\mathbb Q$, exactly the space we wanted. What happens at $t=2$, where we keep the column but lose the row?

A **persistence module** assigns a vector space $M_p$ over the field in the preamble to each grade $p$ and a linear map $M_p\to M_q$ to each pair $p\le q$. These **structure maps** tell us what happens to a vector as we move up in the order. Staying at the same grade gives the identity map, and going through an intermediate grade gives the same map as going directly.

A column or row of $A$ is **active** at $p$ if its region contains $p$. Keep just the active rows and columns, in their original order, to obtain the matrix $A_p$. Read down each column to get a vector.

The product $A_pu$ is a linear combination of these columns, with coefficients given by the entries of $u$. As $u$ varies, the possible outputs form the **column span** of $A_p$, also called its **image**. This is the space $M_p$.

At $t=2$ the only column has no entries, so it represents the zero vector. At $t=-1$ we have a row but no column. The only linear combination of an empty set of vectors is the empty sum, which is zero.

| Grade | Column active? | Row active? | Space $M_t$ |
| --- | --- | --- | --- |
| $t<0$ | No | Yes | Zero, since the empty sum is zero |
| $0\le t<2$ | Yes | Yes | $\mathbb Q$, since multiplication by 1 gives every rational number |
| $t\ge2$ | Yes | No | Zero, since the output has no coordinates |

### Which regions can the matrix use?

In the interval, once the column appears it stays, and once the row disappears it never returns. The [Fringe core](spec/fringe.md#4-validity-conditions) makes these requirements precise for any poset and specifies when we may use a nonzero entry.

1. Each column region must be an **upset**. If a column is active at $p$, it stays active at every $q\ge p$. Once $t\ge0$, increasing $t$ keeps the column active.
2. Each row region must be a **downset**. If a row is active at $q$, it was active at every $p\le q$. Whenever $t<2$, decreasing $t$ keeps the row active.
3. For each **nonzero entry**, its row and column must be active together at some grade. The entry $1$ occurs in the active matrix throughout $[0,2)$.

What if we replace `region alive = t < 2` with `region alive = t < 0`? Both regions still satisfy their order conditions, but no grade satisfies both $t\ge0$ and $t<0$. The [resulting file](conformance/invalid/empty-overlap.fringe) is invalid because its entry $1$ never occurs in an active matrix. Replacing the entry by $0$ gives a valid presentation of the zero module.

### How the rows determine the maps

Take two grades $p\le q$. To [follow a vector](guide/maps.md) from $M_p$ to $M_q$, keep just the coordinates whose rows are active at $q$. For instance, if both rows of a matrix are active at $p$ and only the first is active at $q$, the map sends $(a,b)$ to $a$. Why does the result always belong to $M_q$?

By the [order conditions](guide/regions.md), every row active at $q$ was active at $p$, and every column active at $p$ stays active at $q$. Keeping the rows active at $q$ therefore sends each column of $A_p$ to the column of $A_q$ with the same index in the original matrix. This projection sends a linear combination of columns to the same combination of their images.

In the interval file, the map from $s$ to $t$ keeps the only coordinate when $0\le s\le t<2$, so it is the identity. The map from $3/2$ to $2$ deletes that coordinate and sends every vector to zero. Changing `t < 2` to `t <= 2` includes the right endpoint and makes this map the identity as well.

## Examples with one row and one column

Keep `field Q` and the matrix $[1]$. Wherever the two regions overlap, the space is $\mathbb Q$. At every other grade it is zero. How much can we change by varying just the preamble and the region definitions?

### Grading domains and region languages

Compare [the real interval](examples/basic/interval.fringe), [its restriction to the integers](examples/lattice/interval.fringe) and [a chain of three vertices](examples/finite/interval.fringe). Parts 3 and 4 are identical in all three files. Each uses `columns born`, `rows alive` and the matrix $[1]$.

| What does the file specify? | Real line | Integer line | Finite chain |
| --- | --- | --- | --- |
| Header | [`fringe`](spec/domains/real.md) | [`fringe lattice`](spec/domains/lattice.md) | [`fringe finite`](spec/domains/finite.md) |
| Grades | `parameters t` | `parameters t` | `vertices before inside after` |
| Order | Usual order on $\mathbb R$ | Usual order on $\mathbb Z$ | The pairs `before inside` and `inside after` |
| Default language | [PolynomialQQ](spec/languages/polynomial-qq.md) | [Flange](spec/languages/flange.md) | [Finite](spec/languages/finite.md) |
| Expression for `born` | `t >= 0` | `flat(0)` | `up(inside)` |
| Expression for `alive` | `t < 2` | `injective(1)` | `down(inside)` |
| Where is the space nonzero? | $0\le t<2$ | $t=0$ or $t=1$ | Only at `inside` |

Why [declare the lattice](guide/flange.md#why-declare-the-lattice) if we can already write `t >= 0` and `t < 2`? At $3/2$ the real interval gave us $\mathbb Q$. Changing the row condition to `t <= 1` would give us the zero space there. On the integer line there is no grade $3/2$ at all. The last integer below $2$ is $1$, so `injective(1)` gives exactly the row we need.

On the finite chain each pair puts its first vertex below its second. The region `up(inside)` contains `inside` and `after`, while `down(inside)` contains `before` and `inside`. Only `inside` belongs to both.

Send $t<0$ to `before`, $0\le t<2$ to `inside` and $t\ge2$ to `after`. This assignment preserves order on either line and matches the active columns and rows. The finite file gives the spaces and maps at the three vertices. To [recover them at the original grades](guide/finite.md#an-interval-and-three-vertices), we also need the assignment and its domain.

### How do we declare 20,000 vertices?

We named all three vertices of the chain. In [indexed-20000.fringe](examples/finite/indexed-20000.fringe) we write **`vertices 20000`** to declare 20,000 vertices at once, then refer to just four of them.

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

The [indices](spec/domains/finite.md#vertex-names-and-indices) run from 1 through 20,000. The pairs in the file put `20000` below `7` and `7` below `1`. All three vertices are at or above `20000` and at or below `1`, so they belong to both regions. Both definitions also include the isolated vertex `27`. Thus the space is $\mathbb Q$ at these four vertices and zero at the other 19,996. What if we want [a separate column and row for every vertex](#one-column-and-one-row-per-vertex)?

### A free coordinate on the integer lattice

The integer interval used a lower bound for the column and an upper bound for the row. What if we want the space to be $\mathbb Q$ at $x=0,1,2$ for **every** integer $y$ and zero everywhere else? In [strip.fringe](examples/lattice/strip.fringe) a star in the second position leaves $y$ free.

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

With `fringe lattice` and `parameters x y`, a grade is a pair of integers. We compare grades **coordinatewise**, so $p\le q$ means that each coordinate of $p$ is at most the corresponding coordinate of $q$.

We chose the names `F` and `E`. The [Flange language](spec/languages/flange.md) supplies `flat` and `injective`. Here `flat(0, *)` means $x\ge0$ and `injective(2, *)` means $x\le2$. A **flange presentation** uses a flat for each column and an injective for each row.

![Filled dots show the column region, the row region and their intersection. At every integer height the shared positions are 0, 1 and 2.](diagrams/strip.svg)

At $(0,-1)$ and $(2,1)$ the active matrix is $[1]$, and the map between them keeps the coordinate. One more step to $(3,1)$ removes the row and sends 1 to zero. Why use a star instead of a very small lower bound? For any integer bound on $y$ there is a lower grade in the strip that the column would miss.

### Changing the language on a fixed domain

How can we write the example from the introduction, with a birth at every point of a curve? Take the arc $(t,e^{-t})$ for $0\le t\le1$. The column region must contain every point of the arc and every point above it in the coordinatewise order.

On the [real plane](spec/domains/real.md) both languages use the same grades $(x,y)$ and the same order. [PolynomialQQ](spec/languages/polynomial-qq.md) uses polynomial comparisons with rational coefficients. These can describe a parabola, but [cannot describe this exponential boundary](guide/subanalytic.md#why-polynomial-regions-cannot-describe-the-band). [RestrictedAnalytic](spec/languages/restricted-analytic.md) adds restricted exponential, sine and cosine functions and quantification over real variables.

In [projected-arc.fringe](examples/subanalytic/projected-arc.fringe) the line `requires fringe.restricted-analytic` in part 1 lets us use `exists` and `rexp` in part 2.

```text
# 1. Preamble
fringe
field Q
parameters x y
requires fringe.restricted-analytic

# 2. Region definitions
region birth = exists(t, (
    0 <= t and t <= 1 and
    t <= x and rexp(-t) <= y
))
region cap = x <= 1 and y <= 1

# 3. Column and row assignments
columns birth   # We named the column region birth.
rows cap        # We named the row region cap.

# 4. Matrix entries
matrix dense
  1
```

Here `x` and `y` are the parameters. The variable `t` is local to `exists`. Since $0\le t\le1$, `rexp(-t)` equals $e^{-t}$. A grade $(x,y)$ belongs to `birth` exactly when some point $(t,e^{-t})$ on the arc satisfies both $t\le x$ and $e^{-t}\le y$.

Every point of the arc also belongs to `cap` because $t\le1$ and $e^{-t}\le1$. Thus the column gives $1$ at each point on the arc. As $t$ increases, the first coordinate increases and the second decreases, so no two distinct points of the arc are comparable. A grade strictly below a point of the arc therefore lies outside `birth` and carries the zero space. This is why [each point needs its own generator](guide/subanalytic.md#why-does-one-column-suffice-for-infinitely-many-births).

## Examples with several columns

In the interval example, losing the only row sent every vector to zero. With two rows, we can lose one coordinate and keep the other. What happens to two vectors that differ only in the coordinate we lose?

### How two vectors become equal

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

Here $p\le q$ and the map is $(a,b)\mapsto a$. It sends both $(1,1)$ and $(1,-1)$ to 1 and their difference $(0,2)$ to zero. Over [the field with two elements](examples/algebra/two-columns-f2.fringe), $-1=1$, so the columns already agree at $p$. The same regions then give dimension one at both grades.

#### Which columns contribute to the dimension?

At $q$ the active matrix is $[1,1]$. A linear combination of its columns with coefficients $u_1$ and $u_2$ gives $u_1+u_2$. For example, the coefficient pairs $(1,0)$ and $(0,1)$ both give $1$. In general, two lists of coefficients $u$ and $v$ represent the same vector precisely when $A_qu=A_qv$.

At a fixed grade, read the columns in file order. For each column ask three questions.

| Question | Test |
| --- | --- |
| Is it active? | Its region contains the grade. |
| Does the active column give a nonzero vector? | At least one entry in the active rows is nonzero in the field. |
| Does it increase the dimension of the span so far? | Its vector lies outside the span of the preceding active columns. |

In $[1,1]$ both columns are nonzero, but the second repeats the first. Compare [replacement.fringe](examples/basic/replacement.fringe) at $t=1$, where the active matrix is $[0,1]$. Both columns are active there too. The first [gives the zero vector](guide/maps.md#does-a-vector-persist-from-0-to-1), so only the second increases the dimension.

### Two ways out of a vertex

The [map between points in the plane](#how-two-vectors-become-equal) kept the first row. What if the row we keep depends on the destination? In [branches.fringe](examples/finite/branches.fringe), follow a nonzero vector from `b` through `c` to `d` or `e`. Both destinations have dimension one. Does the vector survive both trips?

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

This time we name the five vertices and the four regions. The words `vertices` and `relations` introduce the order. Each of the four pairs puts the smaller vertex first. For example, `b c` and `c e` give $b<c<e$, so there is a map from `b` to `e`. Neither `d` nor `e` lies above the other.

The column region `up(b)` contains `b` and everything above it. The row region `down(d)` contains `d` and everything below it. Thus row 1 survives at `d` and row 2 at `e`. At `c` both rows and both columns are active. We want the columns to agree at `d` and differ at `e`, so we give them the same first coordinate and different second coordinates.

![Arrows lead from a and b through c to d and e. Column 2 is the vector (1,0) at b and c. Keeping row 1 sends it to 1 at d. Keeping row 2 sends it to 0 at e.](diagrams/branches.svg)

At `b` only the second column is active. Its vector $(1,0)$ reaches `c` unchanged. The map to `d` keeps row 1 and sends it to 1. The map to `e` keeps row 2 and sends it to 0. **Which column accounts for the dimension at `e`?** The first column, $(1,1)$ at `c`, still gives 1 there.

The [finite poset guide](guide/finite.md#which-vertices-do-the-numbers-identify) follows the same vector after replacing the vertex names with indices.

### How to read a sparse matrix

Can we change how we write the matrix without changing any of the spaces or maps? The first three parts of [three-births-dense.fringe](examples/algebra/three-births-dense.fringe) and [three-births.fringe](examples/algebra/three-births.fringe) are identical. We named the column regions `A`, `B` and `C` and the row regions `L` and `R`. The dense file ends with the assignments and all six entries.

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

Both forms therefore give exactly the same matrix over $\mathbb F_5$, so every space and map agrees. The file ends after the required entries. Here the dense form needs two rows of three entries each and the sparse form needs five triples. Missing or extra data make the file invalid.

### Writing long lists of names

How do we write a long list of region names? Put parentheses around the list and start a new line wherever you would put a space between names. Here is part 3 of [the same sparse presentation](examples/algebra/three-births-multiline.fringe).

```text
columns (
  A B   # Columns 1 and 2
  C     # Column 3
)
rows (
  L
  R
)
```

Numbering continues across lines. Column 3 still uses `C` and row 1 uses `L`, so the triple `1 3 3` refers to the same entry.

The [same rule](spec/fringe.md#lists-of-names) applies to `parameters` and to a [list of vertex names](examples/finite/branches-multiline.fringe). If the vertices are numbered, write the count directly, as in `vertices 20000`.

### One column and one row per vertex

Suppose we want a copy of $\mathbb Q$ at each vertex of a chain. Every map from an earlier vertex to a later one should be zero. In [chain-20000.fringe](examples/finite/chain-20000.fringe) each vertex gets its own column and row.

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

The line `relations chain` orders the vertices from 1 through 20,000. For each vertex $i$, the [two families](spec/fringe.md#families-of-regions) give the column region $p\ge i$ and the row region $p\le i$. The star in `U[*]` selects all 20,000 column regions in index order. The same rule gives 20,000 rows, so `matrix identity` specifies the identity of size 20,000.

At vertex 3 we keep columns 1 through 3 and rows 3 through 20,000. The only 1 that remains is in position $(3,3)$ of the original matrix. Going to vertex 4 drops row 3, so the map sends that vector to zero. At any vertex $p$, only entry $(p,p)$ survives. Moving to any $q>p$ drops row $p$.

What if we keep the chain and the matrix but give **every** column and row the whole chain as its region? In [constant-20000.fringe](examples/finite/constant-20000.fringe) we replace parts 2 and 3 with

```text
region everywhere = true

columns everywhere*20000
rows everywhere*20000
```

The suffix `*20000` [repeats the assignment](spec/fringe.md#column-and-row-assignments) 20,000 times. Now the entire matrix remains at every vertex, so each space is $\mathbb Q^{20000}$ and every map is the identity. In both files the matrix is the identity. The assignments determine which of its entries survive at each vertex.

For a [product of chains](guide/finite.md#numbering-a-grid), the same family definitions use the coordinatewise order. We can also [select just a range of members](examples/finite/grid.fringe).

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
