# Fringe

A `.fringe` file describes a multiparameter persistence module. It gives a **fringe presentation** consisting of a matrix over a field and, for each row and column of that matrix, a set of parameter values called a **region**.

The **[Fringe specification](spec/fringe.md)** defines what makes a file valid and how to recover the vector spaces and linear maps it describes.

## The four parts of a Fringe file

Each file contains one unnamed matrix, which we call $A$ in equations. The first three parts tell us the size of $A$ and when to use each row and column. The fourth gives the entries.

| Part | What you write |
| --- | --- |
| 1. Preamble | Begin with `fringe`. Choose the field for the matrix entries and name the real parameters in order. List any required extensions after `parameters`. |
| 2. Region definitions | Give each region a name and a formula in the parameters. |
| 3. Column and row assignments | After `columns`, give one region name per column. After `rows`, give one per row. Number both lists from 1. Their lengths determine the size of $A$. |
| 4. Matrix entries | Use `matrix dense` to list every entry by row. For sparse form, write `matrix sparse` followed by the number of nonzero entries, then give the row, column and value of each. |

In [interval.fringe](examples/basic/interval.fringe), **`born` and `alive` are names we chose for the two regions**. We also chose `t` as the parameter name. The other words, including `dense`, have [fixed meanings in these positions](spec/fringe.md#names-and-keywords).

A `#` starts a comment. You can omit the numbered headings and blank lines. Keep the four parts in order.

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

To rename `born` to `U`, change its definition in part 2 to `region U = t >= 0` and its assignment in part 3 to `columns U`. The column still uses the same region. Changing only the assignment would leave `U` undefined.

## How a matrix specifies the spaces

A **grade** is a point in parameter space, with one real coordinate for each parameter in the preamble. With `parameters t` a grade is a single number $t$. With `parameters x y` a grade is a point $p=(x,y)$ in the plane. We write $p\le q$ when each coordinate of $p$ is at most the corresponding coordinate of $q$.

A **persistence module** assigns a vector space $M_p$ over the field in the preamble to each grade $p$ and a linear map $M_p\to M_q$ to each pair $p\le q$. These **structure maps** tell us what happens to a vector as the parameters increase. Staying at the same grade gives the identity map, and going through an intermediate grade gives the same map as going directly.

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

The interval illustrates the [three conditions on the regions](spec/fringe.md#5-validity-and-exact-encoding).

1. Each column region must be an **upset**. If a column is active at $p$, it stays active at every $q\ge p$. Once $t\ge0$, increasing $t$ keeps the column active.
2. Each row region must be a **downset**. If a row is active at $q$, it was active at every $p\le q$. Whenever $t<2$, decreasing $t$ keeps the row active.
3. For each **nonzero entry**, its row and column must be active together at some grade. The entry $1$ occurs in the active matrix throughout $[0,2)$.

What if we replace `region alive = t < 2` with `region alive = t < 0`? Both regions still satisfy their order conditions, but no grade satisfies both $t\ge0$ and $t<0$. The [resulting file](conformance/invalid/empty-overlap.fringe) is invalid because its entry $1$ never occurs in an active matrix. Replacing the entry by $0$ gives a valid presentation of the zero module.

## How two vectors become equal

In [two-columns.fringe](examples/semialgebraic/two-columns.fringe), we choose `x` and `y` as parameter names and `U`, `everywhere` and `early` as [region names](examples/README.md#which-words-can-i-change). The keyword `true` makes the region named `everywhere` the entire plane.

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

The [sparse file](examples/algebra/sparse.fringe) keeps the first three parts and replaces part 4 with these lines.

```text
matrix sparse 4         # Four nonzero entries follow.
  2 2 -2/2
  1 1 1
  2 1 1
  1 2 1
```

The `4` counts nonzero entries. Each line gives the row, column and value of one entry. **Row and column indices start at 1.** For example, `2 1 1` puts 1 in row 2, column 1, and `2 2 -2/2` puts $-1$ in row 2, column 2. Both files describe the same matrix and the same module.

The file finishes after the last expected entry. The dense example needs two rows of two entries each. The sparse example needs four triples. A missing or extra line of data makes either file invalid.

At $p=(-1/4,1/16)$ we have $x\ge-1$, $y=x^2\ge0$ and $4y<1$, so both columns and both rows are active. The two columns $(1,1)$ and $(1,-1)$ span $\mathbb Q^2$ because the determinant is $-2$. At $q=(0,1/4)$ both columns are still active, but $4y=1$ excludes the second row. Each column now consists of the single entry 1, so $M_q=\mathbb Q$.

![The left panel gives the dimension at each point. The matrices on the right show how deleting the second coordinate sends both columns at p to 1 at q.](diagrams/two-columns.svg)

The [order conditions](guide/regions.md) explain how to follow a vector from $p$ to $q$ when $p\le q$. Every column active at $p$ stays active at $q$, and every row active at $q$ was active at $p$. Keeping just the row coordinates active at $q$ sends each column at $p$ to its counterpart at $q$. This projection therefore sends their span into $M_q$.

Here $p\le q$ and the map is $(a,b)\mapsto a$. It sends both $(1,1)$ and $(1,-1)$ to 1 and their difference $(0,2)$ to zero. Over [the field with two elements](examples/algebra/two-columns-f2.fringe), $-1=1$, so the columns already agree at $p$. The same regions then give dimension one at both grades.

## Language specifications

Every file uses the [Fringe core](spec/fringe.md) and one **region language**. The core determines how the matrix and regions define the module. The [core grammar](spec/fringe.ebnf) specifies which records appear in the file and in what order. The region language determines which formulas can follow `=` in a `region` record and which grades satisfy each formula.

In `region early = 4*y < 1`, the core identifies `early` as the name of the region. The default language, [PolynomialQQ](spec/languages/polynomial-qq.md), interprets `4*y < 1` as the set of points $(x,y)$ with $y<1/4$. Its formulas describe semialgebraic regions over the rationals, including piecewise linear regions.

A [language extension](spec/fringe.md#6-versioning-and-extensions) can introduce new formulas without changing how the core defines spaces and maps. For example, [RestrictedAnalytic](spec/languages/restricted-analytic.md) adds restricted exponential, sine and cosine functions and allows formulas to quantify over real variables. The `requires` line at the end of the preamble selects this language for every region definition. The excerpt below shows where the first part ends and the second begins.

```text
parameters x y
requires fringe.restricted-analytic

region birth = exists(t, 0 <= t and t <= 1 and t <= x and rexp(-t) <= y)
```

We chose `birth` as the name of the region and `t` as the variable local to `exists`. The language supplies `exists` and `rexp`. Only `x` and `y` are parameters.

A grade $(x,y)$ belongs to `birth` exactly when some point $(t,e^{-t})$ on the arc with $0\le t\le1$ satisfies both $t\le x$ and $e^{-t}\le y$. See the [complete file](examples/subanalytic/projected-arc.fringe) and the [derivation of its support](guide/subanalytic.md).

The [region language registry](spec/languages/README.md) lists the grammars and explains how to [define another language](spec/languages/README.md#defining-another-language).

## Guides

| Question | Guide or example |
| --- | --- |
| Where can I find complete `.fringe` files? | [Examples and what to check in each file](examples/README.md) |
| How do I write an upset or a downset? | [Staircases, strips and curved boundaries](guide/regions.md) |
| How do I use an exponential curve as a boundary? | [A birth along an exponential arc](guide/subanalytic.md) |
| How do I compute a structure map? | [Spaces, maps and finite encodings](guide/maps.md) |
| Why does Fringe use the image of a matrix? | [When two combinations of columns give the same vector](guide/design.md) |
| When can I translate a presentation from SCC2020? | [A merge as a quotient and as an image](guide/scc2020.md) |
| How much does a piecewise linear approximation change the module? | [Two chords and a sharp bound](guide/approximation.md) |

## Conformance

The [conformance guide](conformance/README.md) pairs valid files with expected results and explains which rules the invalid files break. Choose the checks that match [what your program supports](spec/fringe.md#implementations).

## Contributing

To propose a new [region language](spec/languages/README.md#defining-another-language) for inclusion in the specification or a change to the [Fringe core](spec/fringe.md), contact [Erik Novak](https://github.com/erikmnovak) by [opening an issue](https://github.com/erikmnovak/fringe-format/issues/new).

## License

The [MIT license](LICENSE) covers the entire repository.
