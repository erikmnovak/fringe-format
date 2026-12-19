# A birth along an exponential arc

Which grades lie on or above a point of the arc $(t,e^{-t})$ for $0\le t\le1$? A grade is a point $(x,y)$, and the order compares both coordinates. We need a value of $t$ for which $t\le x$ and $e^{-t}\le y$. Such a value is a **witness** to membership in the column region.

In [projected-arc.fringe](../examples/subanalytic/projected-arc.fringe) we name this region `birth` and the row region `cap`. We define `cap` by $x\le1$ and $y\le1$. The matrix is $[1]$ over $\mathbb Q$. At a grade in both regions the column spans $\mathbb Q$. Elsewhere there is no active column or no active row, so the space is zero.

![The shaded band includes the arc and the top and right edges. The grades p and q lie inside the band. The grade r is beyond its right edge.](../diagrams/subanalytic.svg)

Inside `cap` a witness requires $0\le x\le1$. The smallest possible height $e^{-t}$ occurs at the largest allowed $t$, namely $t=x$. Thus the **support**, the set of grades with nonzero space, is the compact region

```math
S=\{(x,y):0\le x\le1,\ e^{-x}\le y\le1\}.
```

## Describe the birth in two ways

The [RestrictedAnalytic language](../spec/languages/restricted-analytic.md#restricted-functions) supplies `exists` and `rexp`. We choose `t` as the name of the variable bound by `exists`. It refers to the witness only inside this formula. The parameters of the file are `x` and `y`. Throughout $0\le t\le1$, `rexp(-t)` equals $e^{-t}$.

```text
region birth = exists(t, (
    0 <= t and t <= 1 and
    t <= x and rexp(-t) <= y
))
```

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

For a [finite encoding](maps.md#encode-a-continuum-with-finitely-many-labels), use two bits. The first is 1 exactly when the column is active, and the second is 1 exactly when the row is inactive. The grades $(-1,0)$, $(-1,2)$, $(0,1)$ and $(2,1)$ realize all four signatures `00`, `01`, `10` and `11` respectively.

The [conformance guide](../conformance/README.md#checking-dimensions-and-map-ranks) explains how to compare the [expected dimensions and map ranks](../conformance/expected/restricted-analytic.json) for both descriptions of the band.

## Why polynomial regions cannot describe the band

Let $A$ be the matrix of any finite presentation with column regions $U_i$ and row regions $D_j$. A submatrix has nonzero column span exactly when it contains a nonzero entry. Entry $A_{ji}$ occurs at the grades in $U_i\cap D_j$. The support is therefore

```math
\bigcup_{A_{ji}\ne0}(U_i\cap D_j).
```

For polynomial formulas this finite union is **semialgebraic**, meaning it can be described by a finite Boolean combination of polynomial equalities and inequalities. Suppose such a combination described $S$.

For any finite Boolean combination of polynomial comparisons, a boundary point must lie on a zero set of some nonzero comparison polynomial. Otherwise the signs are constant in a neighborhood. Discard identically zero polynomials first. Multiplying all the remaining polynomials would thus give a nonzero polynomial $P$ with $P(x,e^{-x})=0$ on $0<x<1$.

The real analytic identity theorem extends the equality to all real $x$. Write $P(x,y)=\sum_j p_j(x)y^j$ and choose the smallest $j$ with $p_j\ne0$. Multiply by $e^{jx}$ and send $x$ to positive infinity. All the higher terms tend to zero, forcing the nonzero polynomial $p_j(x)$ to tend to zero. That is impossible. Thus no finite presentation with polynomial regions has support $S$.

## Another restricted function

In [cosine.fringe](../examples/subanalytic/cosine.fringe) the column region is empty for $x<0$, requires $y\ge\cos x$ for $0\le x\le1$ and accepts every $y$ for $x>1$. The last case follows from the clause `x > 1`. At $(1,0)$ the column is inactive since $\cos 1>0$, whereas at $(2,0)$ it is active. The matrix acts over $\mathbb F_2$ and the region conditions use real numbers.

[All guides and examples](../README.md#guides)
