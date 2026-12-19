# PolynomialQQ

PolynomialQQ is the default [region language](README.md) for Fringe. Build formulas from `true`, `false` and polynomial comparisons with rational coefficients, using `not`, `and` and `or` to combine them. Each formula describes the set of **grades** (tuples of real parameter values) at which it is true. Such sets are semialgebraic over $\mathbb Q$.

Omit the `requires` record to use PolynomialQQ. The [formula grammar](polynomial-qq.ebnf) supplies the rules for formulas in the [core grammar](../fringe.ebnf). Every name in a polynomial term must be a declared parameter.

## Terms and formulas

In `region early = 4*y < 1`, you choose the [region name](../fringe.md#names-and-keywords) `early`. The variable `y` comes from `parameters x y`. The [example with two columns](../../README.md#how-two-vectors-become-equal) uses `early` in its `rows` list. You cannot use it to stand for `4*y < 1` in another formula.

For `parameters x y` each of the following expressions defines a subset of the plane.

| Expression | Meaning |
| --- | --- |
| `true`, `false` | The whole plane and the empty set, respectively |
| `x*y >= 1` | The points with $xy\ge1$, including the branch with both coordinates negative |
| `4*y < 1` | The half plane $y<1/4$, excluding the line $y=1/4$ |
| `x^2 == 2` | The lines $x=\pm\sqrt{2}$. A single `=` introduces a region definition. |
| `not (x < 0 or y < 0)` | The closed quadrant $x\ge0$, $y\ge0$ |
| `(x+y)^2 >= 1/3` | The two closed half planes $x+y\le-1/\sqrt{3}$ or $x+y\ge1/\sqrt{3}$ |

Use `*` for multiplication. Division is permitted only by a positive integer literal. For example, `x/2` and `1/2*x` are equivalent. For $x>0$, the inequality $y\ge1/x$ is equivalent to `x*y >= 1`. For $x<0$ the comparison reverses. The syntax `y >= 1/x` is outside the language. Decimals, function calls, chained comparisons and implicit multiplication are excluded. Write `0 <= x and x <= 1`.

Read identifiers and digit strings as maximal tokens. Numeric literals follow the core integer rules. From strongest to weakest the operators are power, unary signs, multiplication and division by an integer, addition and subtraction, comparison, `not`, `and`, `or`. Division is exact rational division. Exponents are nonnegative integer literals. Exponent zero gives the constant polynomial 1. Thus `-x^2` means `-(x^2)`, and `(-x)^2` has a different meaning. Parenthesize nested powers and quotients used as bases, as in `(x/2)^2`. Products and sums associate to the left. Whitespace can separate tokens, but a comparison such as `>=` is a single token.

A column region must be [upward closed](../fringe.md#grades-and-regions). The formula `y >= x^2` includes $(0,0)$ but excludes the greater grade $(1,0)$, so it fails this test by itself. The complete region `U` in [two-columns.fringe](../../examples/semialgebraic/two-columns.fringe) passes it. On the interval from $-1$ to $0$ the required lower bound on $y$ decreases to zero. It stays zero for all larger $x$.

## Scope

A comparison means the sign test of the difference between its two sides. Use ordinary two valued Boolean logic. A comparison of affine polynomials is a linear constraint. Boolean combinations of these constraints give the rational piecewise linear case, including lower dimensional and open pieces. No separate PL marker is needed.

Geometry always uses the reals. A prime field affects the matrix only. For instance, `2*x >= 1` still means $x\ge 1/2$ in a file with `field Fp 2`.

At a rational grade, rational arithmetic suffices to decide membership. The [conditions for validity](../fringe.md#5-validity-and-exact-encoding) range over all real grades. For example, the regions in [irrational.fringe](../../examples/semialgebraic/irrational.fringe) intersect only at $\sqrt{2}$. The space there has dimension one even though its dimension at every rational grade is zero.

[Examples](../../examples/README.md#build-regions) include a diagonal strip, a disconnected overlap and an isolated irrational grade.
