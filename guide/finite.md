# Vertices, regions and paths

In [branches.fringe](../examples/finite/branches.fringe) the space at `b` has dimension one. Follow a nonzero vector from `b` to `c`. It can continue to either `d` or `e`. What decides which maps send it to zero?

## Read the order

```text
fringe finite
field Q
vertices a b c d e
relations 4
  a c
  b c
  c d
  c e
```

The **grades** are the five named vertices. Each pair is an arrow from the smaller vertex to the larger one. We have $b\le e$ because the arrows `b c` and `c e` give a path. We also have $b\le b$, even without an arrow. No path goes from `d` to `e` or back. They are **incomparable**, so there is no structure map between them.

The order depends on the paths. Moving `e` to the front of the vertex list or adding `b e` as a fifth pair would leave every comparison unchanged. Adding `e b` would [create a cycle](../spec/domains/finite.md#2-the-order-on-the-vertices).

## Which vertices belong to each region?

The [finite region language](../spec/languages/finite.md) uses the order given by the [finite grading domain](../spec/domains/finite.md). Start at the vertex in parentheses. For `up` follow arrows forward. For `down` follow them backward. Keep the starting vertex in both cases.

| Definition | Vertices | Matrix position |
| --- | --- | --- |
| `region U = up(a)` | `a c d e` | Column 1 |
| `region V = up(b)` | `b c d e` | Column 2 |
| `region D = down(d)` | `a b c d` | Row 1 |
| `region E = down(e)` | `a b c e` | Row 2 |

In the [diagonal strip with two columns](../README.md#when-two-independent-vectors-have-the-same-image), the map from $(0,0)$ to $(1,0)$ kept the first row. Here the row we keep depends on the destination. Of the two row regions, only `D` contains `d` and only `E` contains `e`. To make the columns agree at `d` and differ at `e`, give them the same first coordinate and different second coordinates.

Assign `U` to column 1 and `V` to column 2. The vertex `b` belongs to `V` and lies outside `U`, so only column 2 is active there.

```text
columns U V
rows D E

matrix dense
  1 1
  1 0
```

## Follow the second column

At `b` the first column is absent and both rows are present. Thus the space is the line spanned by $(1,0)$ in $\mathbb Q^2$. At `c` both columns are present. The vector from `b` keeps both coordinates. The other column $(1,1)$ lies outside its span, so the two columns span $\mathbb Q^2$.

```math
A_b=\begin{pmatrix}1\\0\end{pmatrix},
\qquad
A_c=\begin{pmatrix}1&1\\1&0\end{pmatrix},
\qquad
A_d=\begin{pmatrix}1&1\end{pmatrix},
\qquad
A_e=\begin{pmatrix}1&0\end{pmatrix}.
```

![Five vertices with arrows from a and b to c and from c to d and e. Row 1 at d retains both column values. Row 2 at e loses the contribution from b.](../diagrams/branches.svg)

Both maps out of `c` have rank one. The map to `d` takes $(x,y)$ to $x$ and the map to `e` takes it to $y$. Their kernels are different. The second column $(1,0)$ from `b` maps to $1$ at `d` and to $0$ at `e`. The first column $(1,1)$ accounts for the dimension at `e`.

We can also go directly from `b` to each destination. Keep the column active at the start and the row active at the end. The two entries are $A_{12}=1$ for `d` and $A_{22}=0$ for `e`. This gives the same maps as going through `c`. The [rank formula](../spec/fringe.md#the-structure-map-between-grades) works for any comparable pair, including a pair omitted from `relations`.

## Which vertices do the numbers identify?

In [branches-indexed.fringe](../examples/finite/branches-indexed.fringe) we number the five vertices in reverse order.

| Name in the diagram | `a` | `b` | `c` | `d` | `e` |
| --- | --- | --- | --- | --- | --- |
| Index in the file | 5 | 4 | 3 | 2 | 1 |

```text
vertices 5
relations 4
  5 3
  4 3
  3 2
  3 1

region U = up(5)
region V = up(4)
region D = down(2)
region E = down(1)
```

Follow the second column again. It starts at vertex 4, reaches 3 and survives at 2. It maps to zero at 1. The assignment `columns U V` still puts region `V` in the second position. The 4 in `up(4)` identifies the vertex that generates the region. The matrix still has just two columns.

Changing `vertices 5` to `vertices 20000` adds 19,995 isolated vertices. None belongs to any of the four regions, so each carries the zero space. The [guide to writing large presentations](compact.md#what-does-the-vertex-count-tell-us) shows how to give an isolated vertex a nonzero space.

## Numbering a grid

What changes if each vertex has two coordinates? In [grid.fringe](../examples/finite/grid.fringe) the first coordinate runs from 1 to 2 and the second from 1 to 3. We order the six tuples coordinatewise.

```text
fringe finite
field Q
vertices 6
relations grid 2 3

region U[i in vertices] = up(i)
region D[i in vertices] = down(i)

columns U[1..2] U[4]
rows D[2..3] D[6]

matrix diagonal
  2 3 -1/2
```

The [last coordinate changes fastest](../spec/domains/finite.md#chains-and-grids). Move to the right to increase the second coordinate and down the table to increase the first.

| First coordinate | Second coordinate 1 | Second coordinate 2 | Second coordinate 3 |
| --- | --- | --- | --- |
| 1 | Vertex 1 | Vertex 2 | Vertex 3 |
| 2 | Vertex 4 | Vertex 5 | Vertex 6 |

Each [family](../spec/fringe.md#families-of-regions) defines six regions. We use three from each. The first two columns begin at vertices 1 and 2, and the third begins at vertex 4. The rows end at vertices 2, 3 and 6. The three diagonal entries therefore contribute on the following sets.

| Matrix position | Column | Row | Vertices in both regions | Entry |
| --- | --- | --- | --- | --- |
| $(1,1)$ | `U[1]` | `D[2]` | 1, 2 | $2$ |
| $(2,2)$ | `U[2]` | `D[3]` | 2, 3 | $3$ |
| $(3,3)$ | `U[4]` | `D[6]` | 4, 5, 6 | $-1/2$ |

At vertex 2 the first two columns are active and all three rows remain. The columns are $(2,0,0)$ and $(0,3,0)$. Moving to 3 drops row 1 but keeps rows 2 and 3, so the second vector maps to $(3,0)$. Moving to 5 keeps only row 3, so both vectors map to zero. The space at 5 still has dimension one because column 3 supplies $-1/2$ there. There is no map from 2 to 4 since the second coordinate would decrease.

Compare the file above with [the same order written using two chains](compact.md#when-only-part-of-the-order-follows-a-pattern) and [the seven generating pairs and twelve regions](../examples/finite/grid-expanded.fringe). All three files assign the same regions to the same matrix positions, including `U_4` at column 3. The [answer key](../conformance/README.md#checking-compact-presentations) also checks the six regions that no column or row uses.

## Two paths with the same endpoints

In [diamond.fringe](../examples/finite/diamond.fringe), the vertex `s` lies below both `left` and `right`, which in turn lie below `t`. Neither middle vertex lies below the other. How do we specify a column that first appears at both of them?

```text
region all = true
region early = down(left, right)
region late = up(left,
                 right)

columns all late
rows early all

matrix sparse 2
  1 1 1
  2 2 1
```

The parentheses let the definition of `late` continue onto the next line. The two arguments generate **one region**. It contains everything above either middle vertex, including the middle vertices themselves. The second column therefore occurs just once at `t` even though both paths reach it.

![A diamond with a path from s through left to t and another through right. Each first map sends 1 to (1,0). Each second map keeps the second coordinate. Both composites send 1 to 0.](../diagrams/diamond.svg)

The matrix is the identity over $\mathbb F_2$. At `s` only column 1 is active. Both rows are active, so the column gives the vector $(1,0)$. At either middle vertex both columns are active, and the first vector still has coordinates $(1,0)$. At `t` only row 2 remains. The vector from `s` maps to zero, while column 2 gives 1.

Each arrow has rank one, yet the composite along either path has rank zero. Knowing the ranks of the arrows alone would not tell us this. The [answer key](../conformance/README.md#checking-a-finite-poset) includes the direct comparison from `s` to `t`.

## An interval and three vertices

On the real line, [interval.fringe](../examples/basic/interval.fringe) has one column on $t\ge0$ and one row on $t<2$. We can describe the three possible combinations of active rows and columns by three vertices. Here is the complete [finite file](../examples/finite/interval.fringe).

```text
# 1. Preamble
fringe finite
field Q
vertices before inside after
relations 2
  before inside
  inside after

# 2. Region definitions
region born = up(inside)
region alive = down(inside)

# 3. Column and row assignments
columns born
rows alive

# 4. Matrix entries
matrix dense
  1
```

The preamble makes `before` less than `inside` and `inside` less than `after`. The column is active at `inside` and `after`, and the row at `before` and `inside`. Both are active only at `inside`.

| Real grade $t$ | Vertex $\pi(t)$ | Active column | Active row | Space |
| --- | --- | --- | --- | --- |
| $t<0$ | `before` | None | `alive` | Zero |
| $0\le t<2$ | `inside` | `born` | `alive` | $\mathbb Q$ |
| $t\ge2$ | `after` | `born` | None | Zero |

Let $M$ denote the module on the real line and $N$ the module on the three vertices. The table defines an order-preserving map $\pi$ from the line to this chain. At $t$ and $\pi(t)$ the active submatrices agree. For $s\le t$ the same row coordinates survive both projections, so the maps agree as well.

```math
M_t=N_{\pi(t)},\qquad
M(s\le t)=N(\pi(s)\le\pi(t)).
```

For instance, 0 and 1 both go to `inside`. The map from 0 to 1 is the identity at that vertex. The map from 1 to 2 uses the comparison from `inside` to `after` and sends the vector 1 to zero.

This construction is the **pullback** of $N$ along $\pi$. The finite file specifies $N$. The assignment $\pi$ supplies the cut points and decides which side includes each endpoint. Sending $t=2$ to `inside` instead would give the closed interval $[0,2]$ with the very same finite file.

## Which modules can a finite file describe?

Let $M$ be a persistence module on a finite poset $P$ over a field $k$ allowed by Fringe. If every space $M_x$ has finite dimension, we can write a presentation for $M$. Choose a basis in each space.

- For each vertex $x$, use one column for each basis vector of $M_x$. Assign all these columns to the region `up(x)`.
- For each vertex $y$, use one row for each basis vector of $M_y$. Assign all these rows to the region `down(y)`.
- In the block of rows for $y$ and columns for $x$, write the matrix of $M(x\le y)$ if $x\le y$. Otherwise write zero.

Here `x` and `y` stand for the vertex names or indices in the file. A nonzero block has an overlap because $x$ itself lies in both regions. At a vertex $p$, the active columns come from $x\le p$ and the active rows from $y\ge p$. Each active block factors through $M_p$. Thus the active matrix represents the composite

```math
\bigoplus_{x\le p}M_x
\xrightarrow{\alpha_p} M_p
\xrightarrow{\beta_p} \bigoplus_{y\ge p}M_y.
```

The first map adds the contributions arriving at $p$. The second sends the resulting vector to each vertex above $p$, including $p$ itself.

```math
\alpha_p((u_x)_x)=\sum_{x\le p}M(x\le p)u_x,
\qquad
\beta_p(v)=(M(p\le y)v)_{y\ge p}.
```

The summand for $x=p$ contributes the identity, so $\alpha_p$ is surjective. The coordinate for $y=p$ returns $v$ itself, so $\beta_p$ is injective. The image of the active matrix is therefore a copy of $M_p$.

For $p\le q$, keeping just the coordinates for $y\ge q$ sends $\beta_p(v)$ to $\beta_q(M(p\le q)v)$ by composition of the original maps. These copies therefore give back the original module up to isomorphism. The construction can use more rows and columns than necessary. The five spaces in [branches.fringe](../examples/finite/branches.fringe) have dimensions $1,1,2,1,1$, so this procedure uses six rows and six columns where the example needs only two of each.

[Finite domain](../spec/domains/finite.md) · [Finite region language](../spec/languages/finite.md) · [Finite examples](../examples/README.md#finite-posets) · [All guides](../README.md#guides-and-specifications)
