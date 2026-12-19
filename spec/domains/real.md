# Real grading domain

With the header `fringe`, a grade is a tuple of real numbers. The `parameters` record names the coordinates and fixes their order. In [two-columns.fringe](../../examples/semialgebraic/two-columns.fringe), `parameters x y` makes $(2,3)$ the grade with $x=2$ and $y=3$.

The **[domain grammar (EBNF)](real.ebnf)** supplies `grades_and_regions` to the [core grammar](../fringe.ebnf). The [selected region language](#3-region-language) supplies `formula`. Both languages use the same grades and order.

## 1. Records

Here is the preamble of [two-columns.fringe](../../examples/semialgebraic/two-columns.fringe).

```text
fringe
field Q
parameters x y
```

Read the following [logical records](../fringe.md#numbers-lines-and-comments) in order.

| Record | Meaning |
| --- | --- |
| `fringe` | The complete header is one word. |
| `field Q` or `field Fp` *p* | Use the rationals or the prime field of order $p$ for the matrix. |
| `parameters` *name …* | Give a [list](../fringe.md#lists-of-names) of one or more distinct [parameter names](../fringe.md#names-and-keywords) in coordinate order. |
| `requires` *identifier* | Use this optional record at most once, immediately after `parameters`, to select a region language. |

With `parameters (x y)`, the first coordinate is still `x` and the second is `y`. You can put each name on its own line inside the parentheses. In [projected-arc-multiline.fringe](../../examples/subanalytic/projected-arc-multiline.fringe), the `requires` record starts on the line after the closing `)`.

The region definitions follow the preamble. Each has the form `region` *name* `=` *formula*. The [assignments and matrix](../fringe.md#records) follow the definitions.

## 2. The order on grades

For $n$ parameters the poset is $\mathbb R^n$ with the **product order**. We have $p\le q$ precisely when $p_\ell\le q_\ell$ for every coordinate $\ell$.

For example, $(2,3)\le(2,4)$, so the module has a map from the first grade to the second. The grades $(2,3)$ and $(3,2)$ are incomparable. Each has a coordinate larger than the corresponding coordinate of the other.

The field declaration affects the matrix and the vector spaces. Even with `field Fp 2`, the coordinates range over all real numbers. In [irrational.fringe](../../examples/semialgebraic/irrational.fringe) the only grade with nonzero space is $\sqrt{2}$, although every coefficient in the file is rational.

## 3. Region language

Without `requires`, use [PolynomialQQ](../languages/polynomial-qq.md). To select [RestrictedAnalytic](../languages/restricted-analytic.md), use the preamble of [projected-arc.fringe](../../examples/subanalytic/projected-arc.fringe).

```text
fringe
field Q
parameters x y
requires fringe.restricted-analytic
```

Use the selected language in every definition, including unused ones. Only the declared parameters may occur free in a formula. A variable bound inside a formula is local to it. At each grade the formula has an exact truth value. The region consists of the grades where the formula is true.

| Formula | Where it is legal | Set described |
| --- | --- | --- |
| `x + y < 2` | Both languages | Open half plane |
| `x > 0 and y > 0 and x*y >= 1` | Both languages | Positive quadrant on or above the hyperbola |
| `exists(t, 0 <= t and t <= 1 and t <= x and rexp(-t) <= y)` | RestrictedAnalytic | Upward closure of the arc $y=e^{-x}$ for $0\le x\le1$ |

The last formula defines the column region in [a complete subanalytic presentation](../../examples/subanalytic/projected-arc.fringe). It is an upset because any $t$ satisfying $t\le x$ and $e^{-t}\le y$ still satisfies those inequalities after either coordinate increases. The closure test applies to the region defined by the whole formula. Its individual clauses can fail that test.

A repeated `requires` record is invalid even when both identifiers are identical. A single unfamiliar identifier calls for the [unknown language rule](../fringe.md#invalid-declarations-and-unknown-extensions).

## 4. Interchange

Preserve the parameter names in order and the selected language when writing the [same presentation](../fringe.md#7-interchange-and-conformance). Replacing `4*y < 1` by `y < 1/4` leaves the region unchanged. Replacing `parameters x y` by `parameters y x` makes `y` the first coordinate. At $(0,1)$ the inequality now holds where it previously failed.

[Specification overview](../README.md) · [PolynomialQQ](../languages/polynomial-qq.md) · [RestrictedAnalytic](../languages/restricted-analytic.md) · [Worked examples](../../guide/regions.md)
