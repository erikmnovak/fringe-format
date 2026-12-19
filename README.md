# Fringe 1

A `.fringe` file describes a multiparameter persistence module by saying where its columns appear, where its rows remain available and how a matrix connects them. At any grade, keep the active rows and columns and take the **image** of the remaining matrix.

The boundary of a region can be a staircase, a line or a polynomial curve. You can specify a whole parabola without choosing a sampling grid.

[Specification](spec/fringe-1.md) · [Grammar](spec/fringe-1.ebnf) · [Examples](examples/README.md) · [Conformance tests](conformance/README.md) · [MIT license](LICENSE)

## Start with an interval

Here is the entire file [interval.fringe](examples/basic/interval.fringe).

```text
fringe 1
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

From the repository root, Python 3.10 or later can answer point and map queries with its standard library.

```sh
python3 -m reference at examples/basic/interval.fringe 0
python3 -m reference map examples/basic/interval.fringe 1 2
```

The first command reports dimension 1. The second reports rank 0 because there is no row left at the target. To check the geometry at **all** real grades, [install Z3](reference/README.md) and run `python3 -m reference check examples/basic/interval.fringe`.

## A birth along a curve

In [two-columns.fringe](examples/semialgebraic/two-columns.fringe) the same region appears twice in the column list. Each occurrence supplies a distinct vector. One row disappears at $y=1/4$.

![The two columns span a plane at p. At q the early row has disappeared, so both columns project onto the same line.](diagrams/two-columns.svg)

```text
fringe 1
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

## Where to go next

| I want to | Start here |
| --- | --- |
| Write a region with the correct order and boundaries | [From a picture to a file](guide/regions.md) |
| Understand what survives from one grade to another | [Spaces, maps and finite encodings](guide/maps.md) |
| Move between a familiar presentation and a fringe | [SCC2020 and Fringe](guide/scc2020.md) |
| Bound the error of a piecewise linear approximation | [Two chords and a sharp bound](guide/approximation.md) |
| Build a reader in another language | [Importer contract](guide/implementation.md) and [test corpus](conformance/README.md) |
| Exchange polynomial data as JSON | [Positional JSON companion](spec/json.md) |
| Propose support for another class of regions | [Design and extensions](guide/design.md) and [contributing](CONTRIBUTING.md) |

## Scope and software

Fringe 1 uses the product order on real coordinates. Its regions are semialgebraic over the rationals, including piecewise linear (PL) regions with rational data. Matrix coefficients lie in the rationals or a prime field. The format records a presentation independently of how software stores or computes its module.

This repository defines the format and supplies a small [reference reader](reference/README.md) for checking examples. [TamerOp.jl](https://github.com/erikmnovak/TamerOp.jl) is an intended consumer. It does **not** currently read `.fringe` documents. The specification and test cases set expectations for a future importer.

The [MIT license](LICENSE) covers the specification, examples, figures, tests and code.
