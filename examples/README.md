# Example collection

Each `.fringe` file here is a complete presentation. The numbered comments in [interval.fringe](basic/interval.fringe) mark the [four parts of a file](../README.md#the-four-parts-of-a-fringe-file). The preamble names the parameter `t`, and the region definitions name the sets $t\ge0$ and $t<2$. Assigning the first set to one column and the second to one row leaves just one matrix entry to fill in.

Compare [two-columns.fringe](semialgebraic/two-columns.fringe) with [sparse.fringe](algebra/sparse.fringe). Only part 4 changes, and both files give the same entries. In [two-columns-f2.fringe](algebra/two-columns-f2.fringe) we change only the preamble of the original. Changing `field Q` to `field Fp 2` makes the two columns equal because $-1=1$ in the new field.

## Which words can I change?

You choose the [names](../spec/fringe.md#names-and-keywords) after `parameters` and `region`. To rename a parameter or region, change its declaration and every reference to it in that file.

| Line from an example | Names you choose or reuse | Words with fixed meanings here |
| --- | --- | --- |
| `fringe` | None | Begins the presentation. |
| `field Q` | None | `field` selects the matrix field. `Q` means the rational numbers. |
| `parameters t` | Choose `t` for the parameter. | `parameters` declares the coordinates. |
| `requires fringe.restricted-analytic` | None | `requires` introduces the identifier for [RestrictedAnalytic](../spec/languages/restricted-analytic.md). |
| `region born = t >= 0` | Choose `born` and reuse `t`. | `region` starts a definition. |
| `region everywhere = true` | Choose `everywhere`. | `true` includes every grade. |
| `columns born` | Refer to `born`. | `columns` assigns regions to columns in order. |
| `rows everywhere early` | Refer to `everywhere` and `early`. | `rows` assigns regions to rows in order. |
| `matrix dense` | None | `dense` means to list every entry by row. |
| `matrix sparse 4` | None | `sparse` requires a count. Here four lines follow, each giving a row, a column and a nonzero value. |

## Read a space and a map

A **grade** $p$ gives one real value per parameter in the order listed in the file. Keep the matrix rows and columns whose regions contain $p$. The span of those columns in the retained row coordinates is the space $M_p$. If $p\le q$ coordinatewise, the map to $M_q$ keeps just the coordinates whose rows are active at $q$.

See the [interval calculation](../README.md#how-a-matrix-specifies-the-spaces). The [conformance guide](../conformance/README.md#checking-a-valid-file) explains how to check dimensions and map ranks at selected grades.

| File | What to check |
| --- | --- |
| [interval.fringe](basic/interval.fringe) | $M_t=\mathbb Q$ for $0\le t<2$ and zero elsewhere. |
| [constant.fringe](basic/constant.fringe) | Both regions are the whole plane. Every structure map is the identity. |
| [zero.fringe](basic/zero.fringe) | The empty lists `columns` and `rows` give a $0\times 0$ matrix. The file finishes with `matrix sparse 0` because there are no entries to list. |
| [persistent.fringe](basic/persistent.fringe) | Each space is $\mathbb Q$. The map from $0$ to $1$ sends 1 to 1. |
| [replacement.fringe](basic/replacement.fringe) | The $2\times 2$ identity matrix has two nonzero entries, so part 4 begins with `matrix sparse 2`. Each space has dimension one. The [map from 0 to 1](../guide/maps.md) sends every vector to zero. |

## Build regions

In these examples the matrix has a single nonzero entry. The [support](../guide/regions.md), the set of grades with nonzero space, is the intersection of the column and row regions.

| File | What to check |
| --- | --- |
| [staircase.fringe](pl/staircase.fringe) | The minimal grades of the support are $(0,1)$ and $(1,0)$. |
| [diagonal.fringe](pl/diagonal.fringe) | The support is $0\le x+y<2$. Every point of $x+y=0$ is minimal. |
| [line.fringe](pl/line.fringe) | The two closed sets overlap exactly on $x+y=0$. |
| [box3.fringe](pl/box3.fringe) | The scalar $-3/5$ gives dimension one on $[-2,1]\times[0,2)\times[1/2,3]$. |
| [split-overlap.fringe](pl/split-overlap.fringe) | The entry 7 acts on both triangles, one containing $(0,2)$ and one containing $(2,0)$. |
| [parabola.fringe](semialgebraic/parabola.fringe) | The least allowed $y$ is $x^2$ on $[-1,0]$ and 0 for $x\ge0$. No grade with $x<-1$ belongs. |
| [hyperbola.fringe](semialgebraic/hyperbola.fringe) | The product bound $xy\ge1$ holds at $(-1,-1)$, but the column region requires positive coordinates. |
| [irrational.fringe](semialgebraic/irrational.fringe) | The only nonzero space occurs at $\sqrt{2}$. |

For the irrational example, write a first bit equal to 1 when the column is active and a second bit equal to 1 when the row is inactive. These [signatures](../guide/maps.md#encode-a-continuum-with-finitely-many-labels) are `00` below $\sqrt{2}$, `10` at $\sqrt{2}$ and `11` above it. Only `10` gives a nonzero space.

## Use restricted analytic functions

The [worked example](../guide/subanalytic.md) derives the dimensions and map ranks for these [RestrictedAnalytic](../spec/languages/restricted-analytic.md) regions.

| File | What to check |
| --- | --- |
| [projected-arc.fringe](subanalytic/projected-arc.fringe) | At $(x,y)$ the column is active if some $t\in[0,1]$ satisfies $t\le x$ and $e^{-t}\le y$. |
| [exponential-band.fringe](subanalytic/exponential-band.fringe) | The same column region requires $x\ge0$ and $y\ge e^{-\min(x,1)}$. |
| [cosine.fringe](subanalytic/cosine.fringe) | At $x=1$ the column requires $y\ge\cos 1$. At $x>1$ every $y$ qualifies. |

## Vary the algebra

| File | What to check |
| --- | --- |
| [two-columns.fringe](semialgebraic/two-columns.fringe) | Both columns use the region named `U`. Their span has dimension two at $(0,0)$ and one at $(0,1/4)$. |
| [sparse.fringe](algebra/sparse.fringe) | The same matrix in sparse form. The line `2 2 -2/2` puts $-1$ in row 2, column 2. |
| [two-columns-f2.fringe](algebra/two-columns-f2.fringe) | Over $\mathbb F_2$ the columns agree even at $(0,0)$ because $-1=1$. |
| [three-births.fringe](algebra/three-births.fringe) and [three-births-dense.fringe](algebra/three-births-dense.fringe) | Both give the same [two rows and three columns](../guide/design.md#which-way-does-the-matrix-go) over $\mathbb F_5$. The map from $(1,1)$ to $(3,2)$ sends the first two columns to $0$ and $4$. At $(-1,5)$ and $(5,-1)$ only the third column is active. |
| [no-columns.fringe](algebra/no-columns.fringe) | One row and no columns give a $1\times0$ matrix. Write `matrix sparse 0` because the reader ignores blank lines. |
| [no-rows.fringe](algebra/no-rows.fringe) | One column and no rows give a $0\times1$ matrix. The file finishes at `matrix dense`. |
| [zero-matrix.fringe](algebra/zero-matrix.fringe) | Both entries of this $2\times1$ matrix are zero over $\mathbb F_3$ because $6$ reduces to $0$. The unused region named `origin` needs no order condition. |

The last three files and [zero.fringe](basic/zero.fringe) give dimension zero at every grade. [Check the original lists and entries](../conformance/README.md#checking-a-file-after-writing-it) to distinguish the presentations.

## Compare or exchange presentations

| Files | What to check |
| --- | --- |
| [parabola.fringe](semialgebraic/parabola.fringe) and [chords.fringe](comparison/chords.fringe) | Replacing the parabolic arc by two chords changes the module by exactly $1/24$ in [diagonal interleaving distance](../guide/approximation.md). |
| [clipped.fringe](comparison/clipped.fringe) and [grid.fringe](comparison/grid.fringe) | The two modules agree at all 25 grid points and differ at $(-1/2,1/4)$, where the dimensions are 1 and 0. |
| [merge.fringe](interop/merge.fringe) and [merge.scc](interop/merge.scc) | Along $y=1$, the generators become equal at $x=2$ and both map to zero at $x=3$. |
| [identity.fringe](interop/identity.fringe) and [identity.scc](interop/identity.scc) | At $x=0$ the Fringe image has dimension one and the SCC2020 quotient has dimension zero. |

The [SCC2020 guide](../guide/scc2020.md) explains why the two merge files describe the same module and why copying the identity matrix gives different modules.
