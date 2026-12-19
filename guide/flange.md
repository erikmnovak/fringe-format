# Free coordinates and projections

## A free coordinate on the integer lattice

Suppose we want the space to be $\mathbb Q$ at $x=0,1,2$ for **every** integer $y$ and zero elsewhere. In [strip.fringe](../examples/lattice/strip.fringe) the header `fringe lattice` and `parameters x y` give the integer lattice $\mathbb Z^2$. We compare grades coordinatewise. A step to the right increases $x$, and a step up increases $y$.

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

In a **flange presentation**, each column uses a flat and each row an injective. The [Flange language](../spec/languages/flange.md) lets us specify a lower bound in each position of `flat` and an upper bound in each position of `injective`. A star leaves that coordinate free. Here `flat(0, *)` requires $x\ge0$ and `injective(2, *)` requires $x\le2$.

![The column contains all lattice points at or to the right of x = 0. The row contains all points at or to the left of x = 2. Their intersection has three points at every integer height.](../diagrams/strip.svg)

Why leave $y$ free in both regions? Any integer lower bound would exclude part of the strip below it. Any upper bound would exclude part of the strip above it.

At $(0,-1)$ and $(2,1)$ the active matrix is $[1]$. The map between these grades sends $1$ to $1$. One more step to $(3,1)$ removes the row and sends $1$ to zero.

## Which coordinate does each step keep?

Now use two rows and leave a different coordinate free in each. Start at $(0,0)$ in [two-projections.fringe](../examples/lattice/two-projections.fringe). One step to the right and one step up each give a map of rank one. Can a vector survive one step and vanish on the other?

```text
fringe lattice
field Fp 5
parameters x y

region U = flat(-1, -1)
region left = injective(0, *)
region below = injective(*, 0)

columns U U
rows left below

matrix dense
  1  1
  1 -1
```

The grades are still pairs of integers. The field $\mathbb F_5$ governs the matrix entries. Thus $-1$ in the matrix equals $4$, while $-1$ in the region definition lies strictly below $0$.

We chose `U` for the region where $x\ge-1$ and $y\ge-1$. Writing `columns U U` gives two columns that become active together. We chose `left` for the row where $x\le0$ and `below` for the row where $y\le0$. Each row ignores the coordinate marked `*`.

The step up leaves only the first row, so we gave the columns equal entries there. Their difference will vanish. The step right leaves only the second row, where we chose distinct entries $1$ and $-1$ so that the difference survives.

At the origin both rows and both columns are active. The determinant is $-2$, which is nonzero in $\mathbb F_5$. The columns therefore span the entire plane over this field.

```math
A_{(0,0)}=\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\qquad
A_{(1,0)}=\begin{pmatrix}1&-1\end{pmatrix},
\qquad
A_{(0,1)}=\begin{pmatrix}1&1\end{pmatrix}.
```

Subtract the second column from the first at the origin. The difference is $(0,2)$.

| Step | Row that remains | Image of $(u,v)$ | Image of the difference |
| --- | --- | --- | --- |
| Right to $(1,0)$ | `below` | $v$ | $2$ |
| Up to $(0,1)$ | `left` | $u$ | $0$ |

The two destinations are incomparable. From either one we can continue to $(1,1)$, where neither row remains. Both paths send every vector to zero.

## When do a flat and an injective meet?

In [replacement.fringe](../examples/lattice/replacement.fringe), the first column uses `flat(-2, *, 3)` and the first row uses `injective(*, 1, 3)`. Only the last coordinate has bounds on both sides. The column requires $z\ge3$ and the row requires $z\le3$, so the entry $-2/3$ occurs precisely at grades with $x\ge-2$, $y\le1$ and $z=3$.

Increase $y$ from 1 to 2 while keeping $x=-1$ and $z=3$. The first row drops out and the second column, with region `flat(*, 2, *)`, becomes active. The second row uses `injective(0, *, *)`, so it stays active at $x=-1$.

```math
A_{(-1,1,3)}=\begin{pmatrix}-2/3\\0\end{pmatrix},
\qquad
A_{(-1,2,3)}=\begin{pmatrix}0&1\end{pmatrix}.
```

Both spaces have dimension one. The map keeps the second coordinate of the original column, which is zero. The new column spans the target. The image of the map is zero.

## Why declare the lattice?

The [real interval](../examples/basic/interval.fringe) uses `t >= 0` and `t < 2`. We can restrict it to the integers by keeping the spaces at integer grades and the maps between them. On those grades `t < 2` and `t <= 1` agree. At $3/2$ they give different answers.

Both [PolynomialQQ](../spec/languages/polynomial-qq.md) and [RestrictedAnalytic](../spec/languages/restricted-analytic.md) interpret their formulas over the reals. With `t <= 1` the space at $3/2$ would be zero. In the [integer interval](../examples/lattice/interval.fringe) there is no such grade. The header `fringe lattice` and `parameters t` specify the whole integer line, and `injective(1)` includes its last grade below 2.

The [finite language](../spec/languages/finite.md) describes subsets of the declared vertices. The [chain of three vertices](../examples/finite/interval.fringe) can encode either interval once we give an [order preserving assignment](finite.md#an-interval-and-three-vertices) from the chosen line to the chain. The chain alone cannot tell us whether the grade $3/2$ exists, or even which integers go to `inside`.

What does Flange add beyond the choice of grades? Each expression describes the support of one indecomposable summand. To see the restriction this imposes, consider the upset given by $x\ge0$ or $y\ge0$ on the lattice. It contains $(-1,0)$ and $(0,-1)$ but omits $(-1,-1)$. Every lower bound shared by the first two grades also holds at their coordinatewise minimum $(-1,-1)$. So [a union of this form](../conformance/lattice-invalid/union.fringe) cannot be a single `flat`. Assigning `flat(0, *)` and `flat(*, 0)` to separate columns would give two active columns at the origin.

[Integer lattice](../spec/domains/lattice.md) · [Flange region language](../spec/languages/flange.md) · [Lattice examples](../examples/README.md#integer-lattices) · [All guides](../README.md#guides-and-specifications)
