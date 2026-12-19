# RestrictedAnalytic

The **[RestrictedAnalytic grammar (EBNF)](restricted-analytic.ebnf)** extends [PolynomialQQ](polynomial-qq.md) on the [real grading domain](../domains/real.md). In a file with the header `fringe`, [select it](../README.md#selecting-a-language) by writing `requires fringe.restricted-analytic` after `parameters`. The declaration belongs to the [presentation](../fringe.md#7-interchange-and-conformance) even when every formula is polynomial.

## 1. Mathematical scope

RestrictedAnalytic adds restricted exponential, sine and cosine functions and quantification over real variables. Each formula describes a globally subanalytic region. Its members are the **grades** (tuples of real parameter values) at which the formula is true.

The exponential, sine and cosine functions are analytic on a neighborhood of $[-1,1]$. Their restrictions to this interval, extended by zero outside it, are definable in the real field with restricted analytic functions, written $\mathbb R_{\mathrm{an}}$. Composition, Boolean combinations and real quantification preserve definability. The sets definable in $\mathbb R_{\mathrm{an}}$ are exactly the globally subanalytic sets. See [Andre Opris, slide 3](https://www.math.uni-konstanz.de/~krapp/RAGMT/RAGMT_Opris.pdf#page=3) for this characterization and the restriction convention.

The full structure $\mathbb R_{\mathrm{an}}$ allows all restricted analytic functions. This language uses three of them and rational literals. For example, its finite formulas describe at most countably many singleton sets, whereas every real singleton is globally subanalytic.

## 2. Syntax

Start with the [PolynomialQQ grammar](polynomial-qq.ebnf). RestrictedAnalytic extends the rule `primary` to admit a function call wherever a number, variable or parenthesized term can occur. It extends `condition` to admit `exists` and adds the rule `function` for the three function names. The resulting `formula` rule supplies the expression in the [real domain grammar](../domains/real.ebnf), just as in PolynomialQQ.

The calls `rexp(t)`, `rsin(t)` and `rcos(t)` each take one term. Calls can be nested. The [polynomial syntax](polynomial-qq.md#2-syntax) for operators, exact rational literals and precedence still applies. Division remains limited to positive integer literals.

In `exists(t, F)` the first argument is a single variable name and the second is a formula. The names `rexp`, `rsin`, `rcos` and `exists` have these special meanings only before an opening parenthesis, allowing intervening spaces or tabs. A bare `rexp` is an ordinary identifier and must be in scope. The language excludes other function calls, implicit multiplication, user code and arbitrary series literals.

## 3. Mathematical meaning

### Restricted functions

The three calls take one real term. Arguments of trigonometric functions are in radians.

| Call | For $-1\le t\le 1$ | For $t<-1$ or $t>1$ |
| --- | --- | --- |
| `rexp(t)` | $e^t$ | $0$ |
| `rsin(t)` | $\sin(t)$ | $0$ |
| `rcos(t)` | $\cos(t)$ | $0$ |

Both endpoints are included. The restriction is applied **at each call** to the value of its argument. For instance, `rexp(-1)` is $e^{-1}$ while `rexp(-2)` is zero. Consequently `rcos(rexp(-2))` is 1. The comparisons are exact. Neither rounding nor an application tolerance is part of the language.

### Real quantification

`exists(t, F)` is true at a grade if and only if some **real** value of `t` makes `F` true there. The bounds on the restricted functions do not bound this quantifier. To quantify over an interval, include its inequalities inside `F`. Universal quantification is expressible as `not exists(t, not (F))`.

## 4. Validity conditions

The variable introduced by `exists` is local to its second argument. It cannot have the name of a parameter or a variable bound by an enclosing `exists`. Nested quantifiers are allowed, and disjoint scopes can use the same name. Each variable in a term must refer to a parameter or an enclosing quantifier. A bound variable adds no coordinate to the grade.

For example, with `parameters x y`, [`exists(x, x <= y)`](../../conformance/analytic-invalid/shadow.fringe) would bind the parameter `x`. In [`exists(t, t <= x) and t <= y`](../../conformance/analytic-invalid/escaped-variable.fringe), the final `t` lies outside the quantifier. Both formulas are invalid.

The [core conditions](../fringe.md#4-validity-conditions) apply to the entire region, including points where the restricted functions vanish. For example, the legal formula [`y >= -rsin(x)`](../../conformance/analytic-invalid/not-up.fringe) includes $(1,-1/2)$ but excludes $(2,-1/2)$ because `rsin(2)` is zero. Its region cannot serve as a column.

## 5. Examples

### A real witness

In the [comparison with PolynomialQQ](../README.md#one-region-in-two-languages), the formula `exists(t, t > 0 and t^2 == 2 and t <= x)` can only use $t=\sqrt{2}$. At $x=2$ it is true even though no rational witness exists.

### A complete file

The comments mark the [four parts of the file](../../README.md#the-four-parts-of-a-fringe-file). We chose `x` and `y` as parameter names, `birth` and `cap` as [region names](../fringe.md#names-and-keywords), and `t` as the local variable in `exists`. The language defines the meaning of `exists` and `rexp`. The core keyword `dense` specifies that the matrix lists every entry by row.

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

In [projected-arc.fringe](../../examples/subanalytic/projected-arc.fringe) the column is active at $(x,y)$ if some point $(t,e^{-t})$ of the arc with $0\le t\le1$ satisfies $t\le x$ and $e^{-t}\le y$. The row is active if $x\le1$ and $y\le1$. Where both conditions hold, the column of $[1]$ spans $\mathbb Q$. Elsewhere the space is zero.

The regions satisfy all [three conditions for validity](../fringe.md#4-validity-conditions). Increasing $x$ or $y$ preserves the column inequalities for the same witness $t$. Decreasing either coordinate preserves the row inequalities. At $(0,1)$ both regions contain the grade, since $t=0$ gives $e^{-t}=1$. The [worked example](../../guide/subanalytic.md) derives the boundaries and eliminates the quantifier.
