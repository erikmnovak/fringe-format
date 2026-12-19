# Example collection

Each `.fringe` file here is a complete presentation. The numbered comments in [interval.fringe](basic/interval.fringe) mark the [four parts of a file](../README.md#the-four-parts-of-a-fringe-file). The preamble names the parameter `t`, and the region definitions name the sets $t\ge0$ and $t<2$. Assigning the first set to one column and the second to one row leaves just one matrix entry to fill in.

Compare [three-births-dense.fringe](algebra/three-births-dense.fringe) with [three-births.fringe](algebra/three-births.fringe). Only part 4 changes. The [sparse form](../guide/compact.md#how-to-read-a-sparse-matrix) lists five entries of the same $2\times3$ matrix. The omitted entry in row 2, column 1 is zero.

## Split a list across lines

In each pair below, the two files describe the same presentation. The second file uses [parentheses](../spec/fringe.md#lists-of-names) to split a list across lines. Compare the [expected results](../conformance/README.md#checking-multiline-lists) after reading each file.

| On one line | Across several lines | What to check |
| --- | --- | --- |
| [three-births.fringe](algebra/three-births.fringe) | [three-births-multiline.fringe](algebra/three-births-multiline.fringe) | `C` still labels column 3 and `R` labels row 2. |
| [projected-arc.fringe](subanalytic/projected-arc.fringe) | [projected-arc-multiline.fringe](subanalytic/projected-arc-multiline.fringe) | The parameter list closes before `requires`. The formula for `birth` has its own parentheses. |
| [two-projections.fringe](lattice/two-projections.fringe) | [two-projections-multiline.fringe](lattice/two-projections-multiline.fringe) | Each occurrence of `U` gives a column, even on a separate line. |
| [branches.fringe](finite/branches.fringe) | [branches-multiline.fringe](finite/branches-multiline.fringe) | The five vertices have the same order. The blank line between `D` and `E` adds no row. |

In [empty-lists.fringe](finite/empty-lists.fringe) all three lists are empty. The poset has no vertices and the matrix has no rows or columns.

## Write repeated assignments and structured matrices

Compare the [two chains](../guide/compact.md#one-column-and-one-row-per-vertex) first. They use the same field, order and identity matrix of size 20,000. Which diagonal entries remain at vertex 3?

| File | What to check |
| --- | --- |
| [chain-20000.fringe](finite/chain-20000.fringe) | The two [families](../spec/fringe.md#families-of-regions) give one column and one row per vertex. Only entry $(3,3)$ survives at 3. |
| [constant-20000.fringe](finite/constant-20000.fringe) | Both lists repeat `everywhere` 20,000 times. All diagonal entries survive at every vertex. |
| [family-order.fringe](finite/family-order.fringe) | The selection `U[02..3]*2` repeats the two members together. At vertex 2 columns 1, 3 and 5 are active. |
| [empty-chain.fringe](finite/empty-chain.fringe) | Both families are empty. As in [empty-lists.fringe](finite/empty-lists.fringe), the matrix has size $0\times0$. |

The [guide to choosing a matrix form](../guide/compact.md#choosing-a-matrix-form) applies to every grading domain. Compare the entries in the declared field, including any zeros.

| File | What to check |
| --- | --- |
| [replacement-identity.fringe](basic/replacement-identity.fringe) | The same presentation as [replacement.fringe](basic/replacement.fringe). The matrix is the identity, but the map from 0 to 1 is zero. |
| [diagonal.fringe](algebra/diagonal.fringe) | The diagonal of this $3\times4$ matrix is $2,0,4$ over $\mathbb F_5$. Column 4 is zero. |
| [constant-matrix.fringe](lattice/constant-matrix.fringe) | All six entries equal $-2/3$. Where both regions contain the grade, the three equal columns span a line. |
| [constant-zero.fringe](algebra/constant-zero.fringe) | The constant 6 represents zero over $\mathbb F_3$, so the row and column regions may be disjoint. |

## Write a product of chains

In the [grid calculation](../guide/finite.md#numbering-a-grid), moving from 2 to 3 preserves a vector that moving from 2 to 5 kills. The first three files give the same presentation. Compare their [regions and maps](../conformance/README.md#checking-compact-presentations).

| File | How it specifies the order and matrix |
| --- | --- |
| [grid.fringe](finite/grid.fringe) | `relations grid 2 3` numbers six tuples. Three scalars give the diagonal. |
| [grid-generators.fringe](finite/grid-generators.fringe) | Two chains, a pair of matching ranges and one explicit pair generate the order. Sparse triples give the entries. |
| [grid-expanded.fringe](finite/grid-expanded.fringe) | Seven pairs, twelve ordinary definitions and a dense matrix give the full expansion. |
| [cube.fringe](finite/cube.fringe) | Three chains of length two give eight vertices. The single column uses `V[3]`, whose two generators are 3 and 2. |

## Read a space and a map

A **grade** $p$ is an element of the poset specified by the [grading domain](../spec/README.md#grading-domains). In these examples it is a point with real or integer coordinates or a vertex of a finite poset. Keep the matrix rows and columns whose regions contain $p$. The span of those columns in the retained row coordinates is the space $M_p$. If $p\le q$ in the declared order, the map to $M_q$ keeps just the coordinates whose rows are active at $q$.

Follow the [interval calculation](../README.md#how-a-presentation-determines-a-persistence-module) or compare your results with the [expected dimensions and map ranks](../conformance/README.md#checking-dimensions-and-map-ranks).

| File | What to check |
| --- | --- |
| [interval.fringe](basic/interval.fringe) | $M_t=\mathbb Q$ for $0\le t<2$ and zero elsewhere. |
| [diagonal.fringe](pl/diagonal.fringe) | Replacing $t$ by $x+y$ gives the strip $0\le x+y<2$. The vectors $1$ at $(0,0)$ and $(1,-1)$ have the same image at $(1,0)$. |
| [diagonal-two-columns.fringe](pl/diagonal-two-columns.fringe) | On the same strip, [follow both columns](../conformance/README.md#following-the-two-columns-across-the-strip) from $(0,0)$ through $(1,0)$ to $(2,0)$. The dimensions are $2,1,0$. |
| [constant.fringe](basic/constant.fringe) | Both regions are the whole plane. Every structure map is the identity. |
| [zero.fringe](basic/zero.fringe) | The empty lists `columns` and `rows` give a $0\times 0$ matrix. The file finishes with `matrix sparse 0` because there are no entries to list. |
| [persistent.fringe](basic/persistent.fringe) | Each space is $\mathbb Q$. The map from $0$ to $1$ sends 1 to 1. |
| [replacement.fringe](basic/replacement.fringe) | The $2\times 2$ identity matrix has two nonzero entries, so part 4 begins with `matrix sparse 2`. Each space has dimension one. The [map from 0 to 1](../guide/maps.md) sends every vector to zero. |

## Integer lattices

The header `fringe lattice` selects the [integer lattice](../spec/domains/lattice.md) and the [Flange language](../spec/languages/flange.md). Read the arguments in parameter order. Each integer in `flat` is a lower bound, each integer in `injective` an upper bound. A star leaves a coordinate free. [Follow a vector through two projections](../guide/flange.md) or [check the active regions and maps](../conformance/README.md#checking-a-flange).

| File | What to check |
| --- | --- |
| [interval.fringe](lattice/interval.fringe) | Restrict the [real interval](basic/interval.fringe) to integer grades. The last integer below 2 is 1, so `injective(1)` includes both 0 and 1. |
| [strip.fringe](lattice/strip.fringe) | The space has dimension one for $0\le x\le2$ at every integer $y$. The step from $(2,1)$ to $(3,1)$ drops the only row. |
| [two-projections.fringe](lattice/two-projections.fringe) | Both columns use `U`. From $(0,0)$ their difference maps to 2 at $(1,0)$ and to 0 at $(0,1)$ over $\mathbb F_5$. |
| [replacement.fringe](lattice/replacement.fringe) and [replacement-dense.fringe](lattice/replacement-dense.fringe) | The same presentation in sparse and dense form. At $(-1,1,3)$ and $(-1,2,3)$ the spaces have dimension one. The map between them has rank zero. |
| [constant.fringe](lattice/constant.fringe) | Both definitions give the whole lattice. The region named `flat` serves as both column and row. The region named `spare` goes unused. |

## Finite posets

Each of these files uses the header `fringe finite` and the [finite region language](../spec/languages/finite.md). The [vertex declaration](../spec/domains/finite.md#vertex-names-and-indices) gives a list of names or a count. Read each pair from the lower vertex to the upper one, even when the indices decrease. See also [the two chains](#write-repeated-assignments-and-structured-matrices) and [the grids](#write-a-product-of-chains). Follow [two paths through a diamond](../guide/finite.md#two-paths-with-the-same-endpoints) or check [all the comparisons](../conformance/README.md#checking-a-finite-poset) in a file.

| File | What to check |
| --- | --- |
| [interval.fringe](finite/interval.fringe) | Use [three vertices](../guide/finite.md#an-interval-and-three-vertices) to describe the active rows and columns of the [real interval](basic/interval.fringe). Only `inside` has dimension one. |
| [branches.fringe](finite/branches.fringe) | Both maps out of `c` have rank one. From `b`, the map to `d` has rank one and the map to `e` has rank zero. |
| [branches-sparse.fringe](finite/branches-sparse.fringe) | The same presentation. Six pair records give the same order as the four in the dense file. The extra arguments of `up(b,c,b)` leave the set unchanged. |
| [branches-indexed.fringe](finite/branches-indexed.fringe) | [Number the five vertices in reverse order](../guide/finite.md#which-vertices-do-the-numbers-identify). The map from 4 to 2 has rank one and the map from 4 to 1 has rank zero. |
| [indexed-20000.fringe](finite/indexed-20000.fringe) | `vertices 20000` declares all 20,000 vertices. Only 20000, 7, 1 and 27 carry a nonzero space. Vertex 27 is isolated. |
| [diamond.fringe](finite/diamond.fringe) | `up(left, right)` assigns both minimal vertices to one column. Each arrow has rank one. The map from `s` to `t` has rank zero along both paths. |
| [isolated.fringe](finite/isolated.fringe) | The vertex `r` occurs in no pair. Its two active columns have values $4$ and $2$ in $\mathbb F_5$, so their span has dimension one. |
| [antichain.fringe](finite/antichain.fringe) | The two vertices are incomparable. The entry $-3/5$ occurs at both. The empty regions leave column 2 and row 2 inactive everywhere. |
| [empty.fringe](finite/empty.fringe) and [empty-indexed.fringe](finite/empty-indexed.fringe) | There are no vertices. The two named regions coincide, and the sole matrix entry is zero. |

## Build regions

In these examples the matrix has a single nonzero entry. The [support](../spec/fringe.md#support-of-the-module), the set of grades with nonzero space, is the intersection of the column and row regions. The [regions guide](../guide/regions.md) draws three such intersections.

| File | What to check |
| --- | --- |
| [staircase.fringe](pl/staircase.fringe) | The minimal grades of the support are $(0,1)$ and $(1,0)$. |
| [diagonal.fringe](pl/diagonal.fringe) | The support is $0\le x+y<2$. Every point of $x+y=0$ is minimal. |
| [line.fringe](pl/line.fringe) | The two closed sets overlap exactly on $x+y=0$. |
| [box3.fringe](pl/box3.fringe) | The scalar $-3/5$ gives dimension one on $[-2,1]\times[0,2)\times[1/2,3]$. |
| [split-overlap.fringe](pl/split-overlap.fringe) | The entry 7 acts on both triangles, one containing $(0,2)$ and one containing $(2,0)$. |
| [parabola.fringe](semialgebraic/parabola.fringe) | The least allowed $y$ is $x^2$ on $[-1,0]$ and 0 for $x\ge0$. No grade with $x<-1$ belongs. |
| [hyperbola.fringe](semialgebraic/hyperbola.fringe) | The product bound $xy\ge1$ holds at $(-1,-1)$, but the column region requires positive coordinates. |
| [irrational.fringe](semialgebraic/irrational.fringe) | The column requires $x\ge\sqrt{2}$ and the row requires $x\le\sqrt{2}$. Their [only overlap](../spec/languages/polynomial-qq.md#an-overlap-at-a-single-irrational-grade) occurs at $\sqrt{2}$. |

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
| [three-births.fringe](algebra/three-births.fringe) and [three-births-dense.fringe](algebra/three-births-dense.fringe) | Both give the same [two rows and three columns](../spec/fringe.md#matrix-orientation) over $\mathbb F_5$. The map from $(1,1)$ to $(3,2)$ sends the first two columns to $0$ and $4$. At $(-1,5)$ and $(5,-1)$ only the third column is active. |
| [no-columns.fringe](algebra/no-columns.fringe) | One row and no columns give a $1\times0$ matrix. The file uses `matrix sparse 0` because a blank line cannot supply a dense row. |
| [no-rows.fringe](algebra/no-rows.fringe) | One column and no rows give a $0\times1$ matrix. The file finishes at `matrix dense`. |
| [zero-matrix.fringe](algebra/zero-matrix.fringe) | Both entries of this $2\times1$ matrix are zero over $\mathbb F_3$ because $6$ reduces to $0$. The unused region named `origin` needs no order condition. |

The last three files and [zero.fringe](basic/zero.fringe) give dimension zero at every grade. [Check the original lists and entries](../conformance/README.md#checking-a-file-after-writing-it) to distinguish the presentations.

## Compare or exchange presentations

| Files | What to check |
| --- | --- |
| [parabola.fringe](semialgebraic/parabola.fringe) and [chords.fringe](comparison/chords.fringe) | At $(-1/4,1/16)$, the first file gives dimension 1 because $y=x^2$. The second gives dimension 0 because $x+2y=-1/8$ violates `x + 2*y >= 0`. |
| [clipped.fringe](comparison/clipped.fringe) and [grid.fringe](comparison/grid.fringe) | At $x=-1/2$, the column becomes active at $y=1/4$ in the first file and at $y=1/2$ in the second. Both files keep the row active through $y=2$. |
| [identity.fringe](interop/identity.fringe) and [identity.scc](interop/identity.scc) | At $x=0$ [the same matrix gives different spaces](../guide/scc2020.md#how-the-same-matrix-gives-different-spaces). The Fringe image has dimension one and the SCC2020 quotient has dimension zero. |
| [merge.fringe](interop/merge.fringe) and [merge.scc](interop/merge.scc) | [Different matrices describe the same merge](../guide/scc2020.md#how-different-matrices-describe-the-same-merge). Along $y=1$, the classes become equal at $x=2$ and both map to zero at $x=3$. |
