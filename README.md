# Fringe

A `.fringe` file describes a multiparameter persistence module by saying where its columns appear, where its rows remain available and how a matrix connects them. At any grade, keep the active rows and columns and take the **image** of the remaining matrix.

The boundary of a region can be a staircase, a line, a parabola or an exponential arc. The same rule for spaces and maps works in each case. The **core** defines the algebra, the **region language** defines membership and a **reader** states which operations it can perform.

[Specification](spec/fringe-1.md) · [Region languages](spec/languages/README.md) · [Grammar](spec/fringe-1.ebnf) · [Examples](examples/README.md) · [Conformance tests](conformance/README.md) · [MIT license](LICENSE)

## Start with an interval

The file [interval.fringe](examples/basic/interval.fringe) begins with `fringe` on its own line.

```text
fringe
field Q
parameters t

region born = t >= 0
region alive = t < 2

columns born
rows alive
matrix dense
  1
end
```

At $t=0$ the column appears. At $t=2$ the row disappears. Between them the matrix has one independent column, so the module is the interval $[0,2)$ over the rationals. Changing `<` to `<=` includes the right endpoint.

Use the [reference reader](reference/README.md) to compute a dimension and a map rank. Run these commands from the repository root with Python 3.10 or later.

```sh
python3 -m reference at examples/basic/interval.fringe 0
python3 -m reference map examples/basic/interval.fringe 1 2
```

The first command reports dimension 1. The second reports rank 0 because there is no row left at the target. To check the geometry at **all** real grades, [install Z3](reference/README.md) and run `python3 -m reference check examples/basic/interval.fringe`.

## A birth along a curve

In [two-columns.fringe](examples/semialgebraic/two-columns.fringe) the same region appears twice in the column list. Each occurrence supplies a distinct vector. One row disappears at $y=1/4$.

![The two columns span a plane at p. At q the early row has disappeared, so both columns project onto the same line.](diagrams/two-columns.svg)

```text
fringe
field Q
parameters x y

region U = x >= -1 and y >= 0 and (x >= 0 or y >= x^2)
region everywhere = true
region early = 4*y < 1

columns U U
rows everywhere early
matrix dense
  1  1
  1 -1
end
```

At $p=(-1/4,1/16)$ the determinant is $-2$. At $q=(0,1/4)$ only the first row survives. The map takes $(a,b)$ to $a$ in row coordinates. Over the field with two elements, the two columns already agree at $p$. The curve stays fixed in real space.

```sh
python3 -m reference at examples/semialgebraic/two-columns.fringe -- -1/4,1/16
python3 -m reference map examples/semialgebraic/two-columns.fringe -- -1/4,1/16 0,1/4
python3 -m reference at examples/algebra/two-columns-f2.fringe -- -1/4,1/16
```

## Beyond polynomial boundaries

Suppose a class can be born at any point of the arc $(t,e^{-t})$ with $0\le t\le1$. A grade $(x,y)$ belongs to the upset if at least one point on the arc lies at or below that grade. In [projected-arc.fringe](examples/subanalytic/projected-arc.fringe), the region language makes this condition explicit.

```text
parameters x y
requires fringe.restricted-analytic 1

region birth = exists(t, 0 <= t and t <= 1 and t <= x and rexp(-t) <= y)
```

Here `t` is local to the formula. The grade still has two coordinates. The [worked example](guide/subanalytic.md) proves the same region can be written without the quantifier and explains why no polynomial fringe can represent this module exactly.

## Where to go next

| I want to | Start here |
| --- | --- |
| Write a region with the correct order and boundaries | [From a picture to a file](guide/regions.md) |
| Understand what survives from one grade to another | [Spaces, maps and finite encodings](guide/maps.md) |
| Move between a familiar presentation and a fringe | [SCC2020 and Fringe](guide/scc2020.md) |
| Bound the error of a piecewise linear approximation | [Two chords and a sharp bound](guide/approximation.md) |
| Build a reader in another language | [Importer contract](guide/implementation.md) and [test corpus](conformance/README.md) |
| Exchange polynomial data as JSON | [Positional JSON companion](spec/json.md) |
| Check what a particular reader can do | [Implementation capabilities](spec/capabilities.md) |
| Specify a globally subanalytic example | [RestrictedAnalytic](spec/languages/restricted-analytic-1.md) |
| Propose support for another class of regions | [Design and extensions](guide/design.md) and [contributing](CONTRIBUTING.md) |

## Region languages

The core uses the product order on real coordinates and matrices over the rationals or a prime field. The [region language](spec/languages/README.md) determines which sets you can describe as column and row regions.

| Language | Geometry | [Reference reader](reference/README.md#supported-languages) |
| --- | --- | --- |
| PolynomialQQ, the default | Semialgebraic regions defined over the rationals, including piecewise linear regions | Parses, rewrites and evaluates formulas. Uses Z3 to verify geometry. |
| RestrictedAnalytic, optional | A family of globally subanalytic regions, including projections | Parses formulas, checks variable binding and rewrites native text. |

The [MIT license](LICENSE) covers the specification, examples, figures, tests and code.
