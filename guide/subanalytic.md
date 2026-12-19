# A birth along an exponential arc

Suppose a class can appear at any point $(t,e^{-t})$ with $0\le t\le1$. Increasing either parameter afterwards keeps the column available. A row remains available through $x=1$ and $y=1$, including both edges.

![The rising region above the decreasing exponential arc inside the unit square. A witness on the arc lies below the grade p. The row disappears to the right of x equal to one.](../diagrams/subanalytic.svg)

The two conditions describe one column and one row. Use the scalar 1. The result is a module of dimension one on

$$
S=\{(x,y):0\le x\le1,\ e^{-x}\le y\le1\}
$$

and zero elsewhere. The support is compact. The boundary arc is exact in the file, independently of how finely it is drawn.

## Describe the birth in two ways

[projected-arc.fringe](../examples/subanalytic/projected-arc.fringe) asks whether some point of the arc lies below the grade. The extra variable $t$ answers that question. It is local to the formula.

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

The regions agree on the **whole plane**, including beyond the cap. Both documents therefore have the same active columns and rows at every grade, and the same structure maps. The plateau matters. At $x=2$ a bare call to `rexp(-x)` returns zero by the [restriction rule](../spec/languages/restricted-analytic-1.md#restricted-functions).

## Check the answers by hand

| Grade | Dimension | Reason |
| --- | --- | --- |
| $(0,1)$ | 1 | The left endpoint of the arc is included. |
| $(0,1/2)$ | 0 | Only $t=0$ is possible and its height is 1. |
| $(1/2,2/3)$ | 1 | $e^{1/2}>1+1/2$ gives $e^{-1/2}<2/3$. |
| $(1,1/3)$ | 0 | $e<3$ gives $e^{-1}>1/3$. |
| $(1,1/2)$ | 1 | $e>2$ gives $e^{-1}<1/2$. |
| $(1,1)$ | 1 | The cap includes its corner. |
| $(2,1)$ | 0 | The column remains active and the row is gone. |

The map from $(1/2,2/3)$ to $(1,1)$ is the identity. Moving further right to $(4/3,1)$, as in the diagram, or to $(2,1)$ takes the class to zero. In column and complemented row order the four signatures `00`, `01`, `10` and `11` occur at $(-1,0)$, $(-1,2)$, $(0,1)$ and $(2,1)$ respectively. This argument finds a finite encoding without a general analytic solver.

## Could a larger polynomial matrix do the same job?

Every finite fringe has nonzero image precisely where at least one nonzero entry has both its row and its column active. Its support is therefore

$$
\bigcup_{\Phi_{ji}\ne0} U_i\cap D_j.
$$

For polynomial formulas this is semialgebraic. The exponential band cannot have such a description. Here is a direct argument.

For any finite Boolean combination of polynomial comparisons, a boundary point must lie on a zero set of some nonzero comparison polynomial. Otherwise the signs are constant in a neighborhood. Discard identically zero polynomials first. Multiplying all the remaining polynomials would thus give a nonzero polynomial $P$ with $P(x,e^{-x})=0$ on $0<x<1$.

The real analytic identity theorem extends the equality to all real $x$. Write $P(x,y)=\sum_j p_j(x)y^j$ and choose the smallest $j$ with $p_j\ne0$. Multiply by $e^{jx}$ and send $x$ to positive infinity. All the higher terms tend to zero, forcing the nonzero polynomial $p_j(x)$ to tend to zero. That is impossible. No change of basis or increase in the size of a polynomial fringe can fix the missing boundary.

## Check the document with the reference reader

```sh
python3 -m reference parse examples/subanalytic/projected-arc.fringe
```

This checks the syntax and binding and reports two parameters, one row and one column. The reference reader has no analytic evaluator. Requesting `check` or `at` reports unsupported. The mathematical answers above are [conformance expectations](../conformance/expected/restricted-analytic.json) for an implementation that can establish them.

A second [example using cosine](../examples/subanalytic/cosine.fringe) uses coefficients in $\mathbb F_2$. On $[0,1]$ the required height $\cos x$ decreases, and for $x>1$ every height is admitted. At $(1,0)$ the column is absent since $\cos 1>0$. At $(2,0)$ it is present. The field changes the algebra alone.
