# RestrictedAnalytic

RestrictedAnalytic is an optional [Fringe](../fringe-1.md) region language. Version 1 describes a family of **globally subanalytic** regions. It includes the entire [PolynomialQQ 1 language](polynomial-qq-1.md), restricted exponential, sine and cosine, and projection by quantification over a real variable. It permits compositions, strict boundaries, equality and arbitrary finite Boolean combinations.

Select it for the whole file by placing `requires fringe.restricted-analytic 1` immediately after `parameters`. Combine the [core grammar](../fringe-1.ebnf) with the [polynomial productions](polynomial-qq-1.ebnf) and the [additional productions](restricted-analytic-1.ebnf). Operators, exact rational literals and precedence retain their existing meaning. Terms may now contain analytic calls wherever the base grammar allows a primary expression. Division remains limited to positive integer literals.

## Restricted functions

The three calls take one real term. Arguments of trigonometric functions are in radians.

| Call | For $-1\le t\le 1$ | For $t<-1$ or $t>1$ |
| --- | --- | --- |
| `rexp(t)` | $e^t$ | $0$ |
| `rsin(t)` | $\sin(t)$ | $0$ |
| `rcos(t)` | $\cos(t)$ | $0$ |

Both endpoints are included. The restriction is applied **at each call** to the value of its argument. For instance, `rexp(-1)` is $e^{-1}$ while `rexp(-2)` is zero. Consequently `rcos(rexp(-2))` is 1. The comparisons are exact. Neither rounding nor an application tolerance is part of the language.

These names are contextual when followed by an opening parenthesis, with optional spaces or tabs. A bare `rexp` is an ordinary identifier and must be in scope. No other functions, implicit multiplication, user code or arbitrary series literals are permitted. The names `exp` and `sin` do not denote unrestricted functions here.

## Real quantification

`exists(t, F)` is a formula. It is true at a grade if and only if some **real** value of `t` makes the formula `F` true at that grade. The bounds on the restricted functions do not bound this quantifier. To quantify over an interval, conjoin its exact inequalities inside `F`. Universal quantification is expressible as `not exists(t, not (F))`.

The first argument must be a single identifier. It binds occurrences only inside the second argument. The binder cannot reuse a parameter or an enclosing binder. Disjoint scopes may reuse the same name. Nested quantifiers are allowed. Names are resolved to the parameters and enclosing binders only. A bound variable is never a new coordinate or a named region. The keyword `exists` is contextual before an opening parenthesis just like the function names.

For example, `exists(t, t^2 == 2 and t > 0 and t <= x)` is equivalent to `x >= 0 and x^2 >= 2`. Searching over rational witnesses would give the wrong answer.

## A complete file

```text
fringe 1
field Q
parameters x y
requires fringe.restricted-analytic 1

region birth = exists(t, (
    0 <= t and t <= 1 and
    t <= x and rexp(-t) <= y
))
region cap = x <= 1 and y <= 1

columns birth
rows cap
matrix dense
  1
end
```

In [projected-arc.fringe](../../examples/subanalytic/projected-arc.fringe) the quantified variable traces an arc. The grade itself still has two coordinates. The row cuts off the upper and right portions of the upset. The [worked example](../../guide/subanalytic.md) proves validity, determines the support and gives an equivalent presentation without quantifiers.

## Mathematical scope

All these expressions are definable in the real field with restricted analytic functions, commonly written $\mathbb R_{\mathrm{an}}$. Each of the three functions extends analytically from the closed interval to a neighborhood before restriction. Composition, Boolean combinations and real quantification preserve definability. Consequently the resulting regions are globally subanalytic. See [the mathematical references](../../guide/design.md#analytic-regions-and-tameness).

The implication is one way. The full structure allows more analytic functions and parameters than this finite vocabulary supplies. In particular, this language makes no completeness claim for globally subanalytic sets, locally subanalytic sets, or modules defined using such sets.

## Verification and exchange

The [core conditions](../fringe-1.md#5-validity-and-exact-encoding) apply without change. One can prove an inclusion by reusing a witness at a larger grade, or prove a comparison by identities, monotonicity or rigorous bounds. A numerical interval meeting zero need not settle equality. This specification supplies no general decision procedure for truth, feasibility or elimination of quantifiers in this language.

An implementation may establish a claim by an exact argument, report unsupported for a missing capability or report unresolved for an inconclusive attempt. Follow the [capability rules](../capabilities.md). A reader must retain the language declaration when preserving the document. The [positional JSON companion](../json.md) does not represent these additional operations. Even a proven reduction to polynomial predicates is a separate conversion when it changes the declared language.
