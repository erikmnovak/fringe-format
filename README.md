# Fringe

A `.fringe` file describes a multiparameter persistence module by saying where its columns appear, where its rows remain available and how a matrix connects them. At any grade, keep the active rows and columns and take the **image** of the remaining matrix.

[Specification](spec/fringe-1.md) · [Grammar](spec/fringe-1.ebnf) · [Region languages](spec/languages/README.md) · [Examples](examples/README.md) · [Conformance data](conformance/README.md) · [MIT license](LICENSE)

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

## Describing a region

The default language, [PolynomialQQ](spec/languages/polynomial-qq-1.md), describes piecewise linear and semialgebraic regions using rational coefficients. To describe a birth along the arc $(t,e^{-t})$ for $0\le t\le1$, use [RestrictedAnalytic](spec/languages/restricted-analytic-1.md).

```text
parameters x y
requires fringe.restricted-analytic 1

region birth = exists(t, 0 <= t and t <= 1 and t <= x and rexp(-t) <= y)
```

A grade $(x,y)$ belongs to this region when some point on the arc lies at or below it. The variable `t` names a point on the arc. The grade still has two coordinates. See the [complete file](examples/subanalytic/projected-arc.fringe) and the [proof](guide/subanalytic.md).

## Guides

| Question | Example |
| --- | --- |
| How do I write an upset or a downset? | [Staircases, strips and curved boundaries](guide/regions.md) |
| Which classes survive from one grade to another? | [Spaces, maps and finite encodings](guide/maps.md) |
| How do I translate a presentation from SCC2020? | [A merge as a quotient and as an image](guide/scc2020.md) |
| How much does a piecewise linear approximation change the module? | [Two chords and a sharp bound](guide/approximation.md) |
| What survives conversion to JSON? | [Polynomial data in positional coordinates](spec/json.md) |
| How do I check a reader? | [Supported operations](spec/capabilities.md) and [expected results](conformance/README.md) |
| What determines which regions a file can describe? | [Mathematical background](guide/design.md) and [defining a language](spec/languages/README.md#defining-another-language) |

## Contributing

To propose a new [region language](spec/languages/README.md#defining-another-language) for inclusion in the specification or a change to the [Fringe core](spec/fringe-1.md), contact [Erik Novak](https://github.com/erikmnovak) by [opening an issue](https://github.com/erikmnovak/fringe-format/issues/new).
