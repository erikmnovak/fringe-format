# Example collection

Every `.fringe` file in this directory is a complete, valid presentation. Start with [interval.fringe](basic/interval.fringe), then try replacing its regions or adding a second column. The [polynomial expectations](../conformance/expected/queries.json) and [analytic expectations](../conformance/expected/restricted-analytic.json) give exact grades, dimensions and map ranks. Commands below run from the repository root.

## Read a space and a map

| File | What to check |
| --- | --- |
| [interval.fringe](basic/interval.fringe) | At $0$ the dimension is 1. At $2$ it is 0. |
| [constant.fringe](basic/constant.fringe) | Both regions are the whole plane. Every structure map is the identity. |
| [zero.fringe](basic/zero.fringe) | Empty ordered lists and an empty sparse matrix give zero everywhere. |
| [persistent.fringe](basic/persistent.fringe) | In one parameter, a single class survives from $0$ to $1$. |
| [replacement.fringe](basic/replacement.fringe) | The same dimensions occur, but the map from $0$ to $1$ is zero. |

```sh
python3 -m reference map examples/basic/replacement.fringe 0 1
```

## Build regions

| File | What to check |
| --- | --- |
| [staircase.fringe](pl/staircase.fringe) | Two minimal grades define one upset by a union. |
| [diagonal.fringe](pl/diagonal.fringe) | An entire line of minimal grades and a strict upper boundary. |
| [line.fringe](pl/line.fringe) | The two closed sets overlap exactly on $x+y=0$. |
| [box3.fringe](pl/box3.fringe) | Three parameters, mixed endpoints and scalar $-3/5$. |
| [split-overlap.fringe](pl/split-overlap.fringe) | The same scalar 7 applies on both disconnected triangles. |
| [parabola.fringe](semialgebraic/parabola.fringe) | The boundary follows $x^2$ up to $x=0$, then stays flat. |
| [hyperbola.fringe](semialgebraic/hyperbola.fringe) | A product inequality needs both sign conditions. |
| [irrational.fringe](semialgebraic/irrational.fringe) | The only nonzero space occurs at $\sqrt{2}$. |

```sh
python3 -m reference patterns examples/semialgebraic/irrational.fringe
```

The middle pattern `10` in the output records the single real point where both the column and row are active.

## Use restricted analytic functions

These files use [RestrictedAnalytic 1](../spec/languages/restricted-analytic-1.md). The [worked proof](../guide/subanalytic.md) explains the expected answers. The standalone reader checks their syntax and can rewrite them. Numerical and symbolic evaluation of these files are outside its capabilities.

| File | What to check |
| --- | --- |
| [projected-arc.fringe](subanalytic/projected-arc.fringe) | A real witness describes a birth along an exponential arc. The local variable leaves the grade dimension unchanged. |
| [exponential-band.fringe](subanalytic/exponential-band.fringe) | An equivalent formula uses two pieces and no auxiliary variable. |
| [cosine.fringe](subanalytic/cosine.fringe) | The cosine boundary includes its right endpoint. The matrix uses the field with two elements. |

```sh
python3 -m reference parse examples/subanalytic/projected-arc.fringe
python3 -m reference format examples/subanalytic/cosine.fringe --dense
```

## Vary the algebra

| File | What to check |
| --- | --- |
| [two-columns.fringe](semialgebraic/two-columns.fringe) | Repeated names, distinct columns and a disappearing row. |
| [sparse.fringe](algebra/sparse.fringe) | The same presentation with entries out of order and an unreduced fraction. |
| [two-columns-f2.fringe](algebra/two-columns-f2.fringe) | Identical geometry over a field where $-1=1$. |
| [three-births.fringe](algebra/three-births.fringe) | A rectangular sparse matrix over $\mathbb F_5$. One row survives at $(3,2)$. |

```sh
python3 -m reference format examples/algebra/sparse.fringe --dense
python3 -m reference map examples/algebra/three-births.fringe 1,1 3,2
```

## Compare or exchange presentations

| Files | What to check |
| --- | --- |
| [chords.fringe](comparison/chords.fringe) and [claim.json](comparison/claim.json) | The [global bound](../guide/approximation.md) is sharp for the parabola and two chords. |
| [clipped.fringe](comparison/clipped.fringe) and [grid.fringe](comparison/grid.fringe) | The grid approximation agrees on all 25 sites in the box. |
| [merge.fringe](interop/merge.fringe) and [merge.scc](interop/merge.scc) | Two descriptions of the same merge and death. |
| [identity.fringe](interop/identity.fringe) and [identity.scc](interop/identity.scc) | A single entry of 1 produces different modules under image and cokernel semantics. |
| [two-columns.json](interop/two-columns.json) | Positional polynomial data for the rational example. The first row has index 0 in this companion. |

See [SCC2020 and Fringe](../guide/scc2020.md) and the [JSON companion](../spec/json.md) for the conversion rules. For files that should fail, see the [conformance corpus](../conformance/README.md).
