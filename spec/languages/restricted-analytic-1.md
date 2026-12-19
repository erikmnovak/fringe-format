# RestrictedAnalytic

RestrictedAnalytic extends [PolynomialQQ](polynomial-qq-1.md) with restricted exponential, sine and cosine functions and with quantification over real variables. A **grade** gives one real value for each parameter in the file. A formula defines the region of grades that satisfy it, even when deciding membership involves other, bound variables. Version 1 describes a family of [globally subanalytic sets](#mathematical-scope).

Select it for the whole file by placing `requires fringe.restricted-analytic 1` immediately after `parameters`. Combine the [core grammar](../fringe-1.ebnf) with the [polynomial productions](polynomial-qq-1.ebnf) and the [additional productions](restricted-analytic-1.ebnf). Operators, exact rational literals and precedence retain their existing meaning. A call to a restricted function can occur wherever the base grammar allows a primary expression, including as the argument of another function. Division remains limited to positive integer literals.

## Restricted functions

The three calls take one real term. Arguments of trigonometric functions are in radians.

| Call | For $-1\le t\le 1$ | For $t<-1$ or $t>1$ |
| --- | --- | --- |
| `rexp(t)` | $e^t$ | $0$ |
| `rsin(t)` | $\sin(t)$ | $0$ |
| `rcos(t)` | $\cos(t)$ | $0$ |

Both endpoints are included. The restriction is applied **at each call** to the value of its argument. For instance, `rexp(-1)` is $e^{-1}$ while `rexp(-2)` is zero. Consequently `rcos(rexp(-2))` is 1. The comparisons are exact. Neither rounding nor an application tolerance is part of the language.

The names `rexp`, `rsin` and `rcos` denote function calls only when followed by an opening parenthesis, allowing intervening spaces or tabs. A bare `rexp` is an ordinary identifier and must be in scope. No other functions, implicit multiplication, user code or arbitrary series literals are permitted. The names `exp` and `sin` do not denote unrestricted functions here.

## Real quantification

`exists(t, F)` is a formula. It is true at a grade if and only if some **real** value of `t` makes the formula `F` true at that grade. The bounds on the restricted functions do not bound this quantifier. To quantify over an interval, conjoin its exact inequalities inside `F`. Universal quantification is expressible as `not exists(t, not (F))`.

The first argument must be a single identifier. It binds occurrences only inside the second argument. The binder cannot reuse a parameter or an enclosing binder. Disjoint scopes may reuse the same name. Nested quantifiers are allowed. Names are resolved to the parameters and enclosing binders only. A bound variable is never a new coordinate or a named region. The keyword `exists` is contextual before an opening parenthesis just like the function names.

For example, `exists(t, t^2 == 2 and t > 0 and t <= x)` is equivalent to `x >= 0 and x^2 >= 2`. The only possible witness is $\sqrt{2}$. For $x=2$ the formula is true even though no rational witness exists.

## A complete file

We chose `x` and `y` as parameter names, `birth` and `cap` as [region names](../fringe-1.md#names-and-keywords), and `t` as the local variable in `exists`. The language defines the meaning of `exists` and `rexp`. The core keyword `dense` specifies that the matrix lists every entry by row.

```text
# 1. Preamble
fringe
field Q
parameters x y
requires fringe.restricted-analytic 1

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
end
```

In [projected-arc.fringe](../../examples/subanalytic/projected-arc.fringe) the column is active at $(x,y)$ if some point $(t,e^{-t})$ of the arc with $0\le t\le1$ satisfies $t\le x$ and $e^{-t}\le y$. The row is active if $x\le1$ and $y\le1$. Where both conditions hold, the column of $[1]$ spans $\mathbb Q$. Elsewhere the space is zero. The [worked example](../../guide/subanalytic.md) derives the boundaries and eliminates the quantifier.

## Mathematical scope

All these expressions are definable in the real field with restricted analytic functions, commonly written $\mathbb R_{\mathrm{an}}$. Each of the three functions extends analytically from the closed interval to a neighborhood before restriction. Composition, Boolean combinations and real quantification preserve definability. Consequently the resulting regions are globally subanalytic. See [the mathematical references](../../guide/design.md#analytic-regions-and-tameness).

The full structure $\mathbb R_{\mathrm{an}}$ allows all restricted analytic functions. This language uses three of them and rational literals. For example, its finite formulas describe at most countably many singleton sets, whereas every real singleton is globally subanalytic.

## Verification and exchange

To prove that the column region is upward closed, observe that increasing $x$ or $y$ preserves both inequalities for the same witness $t$. The [worked example](../../guide/subanalytic.md) checks the row and overlap as well. These are the three [core conditions](../fringe-1.md#5-validity-and-exact-encoding).

Use exact arguments for verification. For example, a rigorous upper bound below zero proves that a difference is negative. A bound that includes both zero and nonzero values leaves equality undecided. Report `unsupported` for a missing capability and `unresolved` for an inconclusive attempt under the [capability rules](../capabilities.md).

A reader preserving the document must retain its language declaration. The [positional JSON companion](../json.md) represents PolynomialQQ. Replacing an analytic formula with a provably equivalent polynomial one and changing the language produces a separate document.
