# PolynomialQQ

Version 1 of PolynomialQQ is the default region language for [Fringe](../fringe-1.md). It requires no declaration. Use the [formula grammar](polynomial-qq-1.ebnf) together with the [core grammar](../fringe-1.ebnf). Every name in a term must be a declared parameter. A complete formula has a truth value at every real grade.

## Terms and formulas

The language consists of Boolean combinations of polynomial comparisons with rational coefficients. It describes semialgebraic sets over the reals defined over $\mathbb Q$. No program text is executed.

| Expression | Meaning |
| --- | --- |
| `true`, `false` | All space and the empty set |
| `x*y >= 1` | A weak polynomial inequality |
| `4*y < 1` | An open boundary |
| `x^2 == 2` | Polynomial equality. The single `=` introduces a definition. |
| `not (x < 0 or y < 0)` | Complement of a union |
| `(x+y)^2 >= 1/3` | A polynomial comparison with an exact rational constant |

Use `*` for multiplication. Division is permitted only by a positive integer literal. For example, `x/2` and `1/2*x` are equivalent. Use `x*y >= 1` together with the sign hypotheses you need when replacing a reciprocal inequality. The syntax `y >= 1/x` is outside the language. Decimals, function calls, chained comparisons and implicit multiplication are excluded. Write `0 <= x and x <= 1`.

Read identifiers and digit strings as maximal tokens. Numeric literals follow the core integer rules. From strongest to weakest the operators are power, unary signs, multiplication and division by an integer, addition and subtraction, comparison, `not`, `and`, `or`. Division is exact rational division. Exponents are nonnegative integer literals. Exponent zero gives the constant polynomial 1. Thus `-x^2` means `-(x^2)`, and `(-x)^2` has a different meaning. Parenthesize nested powers and quotients used as bases, as in `(x/2)^2`. Products and sums associate to the left. Whitespace can separate tokens, but a comparison such as `>=` is a single token.

The monotonicity requirement concerns the entire region. For example `y >= x^2` alone fails the upset test on the whole plane. The complete region `U` in [two-columns.fringe](../../examples/semialgebraic/two-columns.fringe) passes it. On the interval from $-1$ to $0$ the required lower bound on $y$ decreases to zero. It stays zero for all larger $x$.

## Scope

A comparison means the sign test of the difference between its two sides. Use ordinary two valued Boolean logic. A comparison of affine polynomials is a linear constraint. Boolean combinations of these constraints give the rational piecewise linear case, including lower dimensional and open pieces. No separate PL marker is needed.

Geometry always uses the reals. A prime field affects the matrix only. For instance, `2*x >= 1` still means $x\ge 1/2$ in a file with `field Fp 2`.

On exact rational points membership reduces to rational arithmetic. The global checks in [§5](../fringe-1.md#5-validity-and-exact-encoding) are feasibility questions over real polynomial constraints. A reader may implement membership without global verification. See the [capability rules](../capabilities.md).

[Examples](../../examples/README.md) include a diagonal strip, disconnected overlap, an isolated irrational grade and two columns with a curved birth. The [JSON companion](../json.md) covers this language only.
