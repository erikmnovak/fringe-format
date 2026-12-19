# A birth along an exponential arc

In the [diagonal strip](../README.md#from-one-parameter-to-two), the minimal grades lie on a straight line. What if we want a birth at every point of the exponential arc $(t,e^{-t})$ for $0\le t\le1$?

The column must include each grade $(x,y)$ on or above some point of the arc. Since the order compares both coordinates, we need a value of $t$ for which $t\le x$ and $e^{-t}\le y$. Such a value is a **witness** to membership in the column region.

In [projected-arc.fringe](../examples/subanalytic/projected-arc.fringe) we name this region `birth` and the row region `cap`. We define `cap` by $x\le1$ and $y\le1$. The matrix is $[1]$ over $\mathbb Q$. At a grade in both regions the column spans $\mathbb Q$. Elsewhere there is no active column or no active row, so the space is zero.

![The shaded band includes the arc and the top and right edges. The grades p and q lie inside the band. The grade r is beyond its right edge.](../diagrams/subanalytic.svg)

Inside `cap` a witness requires $0\le x\le1$. The smallest possible height $e^{-t}$ occurs at the largest allowed $t$, namely $t=x$. Thus the **support**, the set of grades with nonzero space, is the compact region

```math
S=\{(x,y):0\le x\le1,\ e^{-x}\le y\le1\}.
```

## Why does one column suffice for infinitely many births?

To generate a persistence module, we choose vectors at individual grades. At each grade $p$, the vectors chosen at $p$ and the images of those chosen below $p$ must together span the space at $p$.

Fix a point $p=(t,e^{-t})$ on the arc. If $(x,y)\in S$ lies at or below $p$, then $x\le t$ and

```math
e^{-t}\le e^{-x}\le y\le e^{-t}.
```

Equality throughout forces $x=t$ and $y=e^{-t}$. Every grade strictly below $p$ therefore lies outside $S$ and carries the zero space. To span $\mathbb Q$ at $p$, we must choose a generator at $p$ itself. This holds at every point of the arc.

The region `birth` contains the entire arc, so the single column in the file supplies the vector $1$ at each of its points. Every $(x,y)\in S$ lies at or above $(x,e^{-x})$ on the arc. The map between these points sends $1$ to $1$ because the only row stays active. Thus the vectors on the arc generate the whole module. At the corner $(1,1)$ all their images coincide.

## Describe the birth in two ways

On the [real grading domain](../spec/domains/real.md), the line `requires fringe.restricted-analytic` selects [RestrictedAnalytic](../spec/languages/restricted-analytic.md#restricted-functions). This language lets us express the condition on the witness directly.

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

The parameters are `x` and `y`. The variable `t` refers to the witness only inside `exists`. Since $0\le t\le1$, the argument $-t$ lies in $[-1,1]$ and `rexp(-t)` equals $e^{-t}$.

If a witness works at $(x,y)$, it also works at any greater grade. This proves upward closure. The cap `x <= 1 and y <= 1` is downward closed. The two regions overlap at $(0,1)$, witnessed by $t=0$. This proves every geometric requirement for the presentation.

[exponential-band.fringe](../examples/subanalytic/exponential-band.fringe) removes the quantifier by hand. There is no possible witness for $x<0$. For $x\ge0$, the largest allowed $t$ is $\min(x,1)$. Since $e^{-t}$ decreases, this choice gives the smallest required height.

```text
region birth = x >= 0 and (
    (x <= 1 and y >= rexp(-x)) or
    (x >= 1 and y >= rexp(-1))
)
```

The regions agree on the **whole plane**, including beyond the cap. Both documents therefore have the same active columns and rows at every grade, and the same structure maps. For example, at $x=2$ the column requires $y\ge e^{-1}$. Using `rexp(-x)` there would give the incorrect threshold 0 because the argument lies outside $[-1,1]$.

## Check the answers by hand

| Grade | Dimension | Reason |
| --- | --- | --- |
| $(0,1)$ | 1 | The left endpoint of the arc is included. |
| $(0,1/2)$ | 0 | Only $t=0$ is possible and its height is 1. |
| $(1/2,2/3)$ | 1 | $e^{1/2}>1+1/2$ gives $e^{-1/2}<2/3$. |
| $(1,1/3)$ | 0 | $e<3$ gives $e^{-1}>1/3$. |
| $(1,1/2)$ | 1 | $e>2$ gives $e^{-1}<1/2$. |
| $(1,1)$ | 1 | The cap includes its corner. |
| $(2,1)$ | 0 | The column is active, but $x>1$ excludes the row. |

The arrow from $p=(1/2,2/3)$ to $q=(1,1)$ in the diagram represents the identity on $\mathbb Q$ because the only row stays active. At $r=(4/3,1)$ the row is inactive. The map from $q$ to $r$ deletes the only coordinate, so its rank is zero.

Compare the [expected dimensions and map ranks](../conformance/answer-keys/restricted-analytic.json) for both descriptions of the band. At $x=2$ the space is zero for every $y$, so [check the column itself](../conformance/README.md#checking-a-column-when-its-row-is-inactive) to tell whether the two definitions still agree there.

## Why polynomial regions cannot describe the band

By the [support formula](../spec/fringe.md#support-of-the-module), the support of any finite fringe presentation is a finite union of intersections of column and row regions. For polynomial regions this makes the support **semialgebraic**, meaning it can be described by a finite Boolean combination of polynomial equalities and inequalities. Suppose such a combination described $S$.

For any finite Boolean combination of polynomial comparisons, a boundary point must lie on a zero set of some nonzero comparison polynomial. Otherwise the signs are constant in a neighborhood. Discard identically zero polynomials first. Multiplying all the remaining polynomials would thus give a nonzero polynomial $P$ with $P(x,e^{-x})=0$ on $0<x<1$.

The real analytic identity theorem extends the equality to all real $x$. Write $P(x,y)=\sum_j p_j(x)y^j$ and choose the smallest $j$ with $p_j\ne0$. Multiply by $e^{jx}$ and send $x$ to positive infinity. All the higher terms tend to zero, forcing the nonzero polynomial $p_j(x)$ to tend to zero. That is impossible. Thus no finite presentation with polynomial regions has support $S$.

## Another restricted function

In [cosine.fringe](../examples/subanalytic/cosine.fringe) the column region is empty for $x<0$, requires $y\ge\cos x$ for $0\le x\le1$ and accepts every $y$ for $x>1$. The last case follows from the clause `x > 1`. At $(1,0)$ the column is inactive since $\cos 1>0$, whereas at $(2,0)$ it is active. The matrix acts over $\mathbb F_2$ and the region conditions use real numbers.

[All guides](../README.md#guides-and-specifications) · [Example collection](../examples/README.md)
