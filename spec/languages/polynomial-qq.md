# PolynomialQQ

The **[PolynomialQQ grammar (EBNF)](polynomial-qq.ebnf)** supplies the `formula` rule in the [Fringe core grammar](../fringe.ebnf). PolynomialQQ is the [default region language](../README.md#selecting-a-language) for the header `fringe`. It needs no language declaration.

## 1. Mathematical scope

PolynomialQQ describes semialgebraic regions over the rationals. A **grade** is a tuple of real values, one for each parameter. A region consists of all grades satisfying a finite combination of polynomial comparisons with rational coefficients.

Comparisons of affine polynomials give linear constraints. Combining them with `and`, `or` and `not` gives the rational piecewise linear case, including open pieces and sets of lower dimension. No separate PL marker is needed.

## 2. Syntax

In `region early = 4*y < 1`, the author chooses `early` as the [region name](../fringe.md#names-and-keywords). The formula `4*y < 1` uses the parameter `y` declared by `parameters x y`. The line `rows everywhere early` assigns this region to row 2 in the [example with two columns](../../README.md#how-two-vectors-become-equal).

Build formulas from `true`, `false` and comparisons using `<`, `<=`, `==`, `>=` or `>`. Combine them with `not`, `and` and `or`. Each comparison has exactly one comparison symbol. To express the closed interval $[0,1]$, write `0 <= x and x <= 1`.

Use `*` for multiplication. Division is permitted only by a positive integer literal. Thus `x/2` and `1/2*x` are equivalent. Exponents are nonnegative integer literals. Parenthesize nested powers and quotients used as bases, as in `(x/2)^2`. Decimals, function calls and implicit multiplication are excluded.

Read each identifier or digit string as one maximal token. Numeric literals follow the [core integer rules](../fringe.md#numbers-lines-and-comments). Whitespace can separate tokens, but a comparison such as `>=` is a single token.

From strongest to weakest, the operators are power, unary signs, multiplication and division by an integer, addition and subtraction, comparison, `not`, `and`, `or`. Products and sums associate to the left. Thus `-x^2` means `-(x^2)`, whereas `(-x)^2` squares the negative of `x`.

## 3. Mathematical meaning

Evaluate the terms over the reals, with exact rational division. Exponent zero gives the constant 1, including at a zero base. A comparison tests the sign of the difference between the two sides. The Boolean operators have their usual truth values. The field in the preamble applies to the matrix, so `2*x >= 1` still means $x\ge1/2$ in a file with `field Fp 2`.

For `parameters x y` each of the following expressions defines a subset of the plane.

| Expression | Meaning |
| --- | --- |
| `true`, `false` | The whole plane and the empty set, respectively |
| `x*y >= 1` | The points with $xy\ge1$, including the branch with both coordinates negative |
| `4*y < 1` | The half plane $y<1/4$, excluding the line $y=1/4$ |
| `x^2 == 2` | The lines $x=\pm\sqrt{2}$. A single `=` introduces a region definition. |
| `not (x < 0 or y < 0)` | The closed quadrant $x\ge0$, $y\ge0$ |
| `(x+y)^2 >= 1/3` | The two closed half planes $x+y\le-1/\sqrt{3}$ or $x+y\ge1/\sqrt{3}$ |

## 4. Validity conditions

Every variable in a term must be a declared parameter. A region name such as `early` cannot stand for its defining formula inside another definition.

Division by a parameter is invalid, as in [`1/t >= 0`](../../conformance/invalid/division.fringe). To express $y\ge 1/x$ for $x>0$, write `x > 0 and x*y >= 1`. For $x<0$, write `x < 0 and x*y <= 1` because multiplying by a negative number reverses the comparison.

A legal formula still has to satisfy the [core conditions](../fringe.md#4-validity-conditions) for its use in the matrix. For example, `y >= x^2` includes $(0,0)$ and excludes the greater grade $(1,0)$, so its region cannot serve as a column. In [two-columns.fringe](../../examples/semialgebraic/two-columns.fringe), the full formula for `U` follows the parabola on $[-1,0]$ and continues horizontally at height zero for $x\ge0$. This makes the column region upward closed.

## 5. Examples

### An overlap at a single irrational grade

At a rational grade, rational arithmetic suffices to decide membership. The overlap condition ranges over all real grades. In [irrational.fringe](../../examples/semialgebraic/irrational.fringe), the column and row meet at a point that every rational query misses.

```text
fringe
field Q
parameters x

region right = x >= 0 and x^2 >= 2
region left = x <= 0 or x^2 <= 2

columns right
rows left

matrix dense
  1
```

The region named `right` is $[\sqrt{2},\infty)$. The region named `left` contains all nonpositive numbers and all positive numbers whose square is at most 2, so it is $(-\infty,\sqrt{2}]$. The entry 1 occurs in the active matrix only at $\sqrt{2}$. The dimension there is one and everywhere else it is zero. The [conformance check](../../conformance/README.md#a-dimension-that-rational-grades-miss) uses that exact grade.

The [same column region in RestrictedAnalytic](../README.md#one-region-in-two-languages) uses an existential quantifier. The [example collection](../../examples/README.md#build-regions) also includes a diagonal strip and a disconnected overlap.
