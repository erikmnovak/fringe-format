# How to test a `.fringe` reader

The `.fringe` files in [examples/](../examples/README.md) are valid inputs for your reader. The JSON files in [answer-keys/](answer-keys/) give the expected dimensions, map ranks and images of columns for those examples. Use them to check the [operations your program supports](../spec/fringe.md#implementations).

The `.fringe` files under `conformance/` contain deliberate errors or name an unknown extension. [rejections.json](rejections.json) explains each case.

Select the checks for the [grading domain and region language](../spec/README.md#selecting-a-language) of the file. All domains use the [same matrix rules](../spec/fringe.md#matrices) and [coordinate projections](#checking-a-structure-map).

| Grading domain | Region language | Expected results |
| --- | --- | --- |
| [Real](../spec/domains/real.md) | [PolynomialQQ](../spec/languages/polynomial-qq.md) | [Dimensions and map ranks](answer-keys/queries.json) |
| [Real](../spec/domains/real.md) | [RestrictedAnalytic](../spec/languages/restricted-analytic.md) | [Dimensions and map ranks](answer-keys/restricted-analytic.json) |
| [Integer lattice](../spec/domains/lattice.md) | [Flange](../spec/languages/flange.md) | [Membership, dimensions, ranks and projections](answer-keys/lattice.json) |
| [Finite](../spec/domains/finite.md) | [Finite](../spec/languages/finite.md) | [Regions, dimensions, ranks and projections](answer-keys/finite.json) and [the two large chains](answer-keys/chains.json) |

## Try these four files

The first file describes the interval $[0,2)$. The numbered comments mark the [four parts of a file](../README.md#the-four-parts-of-a-fringe-file). Each of the other files differs from it by one line.

| File | What the file contains |
| --- | --- |
| [interval.fringe](../examples/basic/interval.fringe) | A valid interval. The space has dimension 1 at $t=0$ and dimension 0 at $t=2$. |
| [dense-missing-row.fringe](invalid/dense-missing-row.fringe) | An invalid matrix. The line `rows alive` requires one row, but the file stops at `matrix dense`. |
| [dense-extra-row.fringe](invalid/dense-extra-row.fringe) | An invalid matrix. There are two rows of data for a matrix with one row. |
| [required-extension.fringe](unsupported/required-extension.fringe) | A single declaration of `org.example.restricted`. The formulas look like those in the first file, but their meaning depends on this extension. |

## Checking multiline lists

Read each [pair of examples](../examples/README.md#split-a-list-across-lines) and compare the [presentation data](../spec/fringe.md#7-interchange-and-conformance). A writer can put the names back on one line. Check the names themselves as well as the sizes of the lists.

| File | Expected result |
| --- | --- |
| [three-births-multiline.fringe](../examples/algebra/three-births-multiline.fringe) | At $(2,2)$ the columns in file order are `[[1,0],[2,4],[3,4]]`. The line break before `C` leaves it at position 3. |
| [projected-arc-multiline.fringe](../examples/subanalytic/projected-arc-multiline.fringe) | The parameters are `x` and `y`, in that order. The next record selects RestrictedAnalytic. The space at $(0,1)$ has dimension one. |
| [two-projections-multiline.fringe](../examples/lattice/two-projections-multiline.fringe) | The two occurrences of `U` give two columns. The map from $(0,0)$ to $(1,0)$ keeps row 2 and gives `[[1],[4]]`. |
| [branches-multiline.fringe](../examples/finite/branches-multiline.fringe) | The vertex list ends before `relations 4`. There are five vertices and eight strict comparisons. The map from `b` to `e` has rank zero. |
| [empty-lists.fringe](../examples/finite/empty-lists.fringe) | Removing the parentheses and the comment leaves the three bare keywords `vertices`, `columns` and `rows`. Both forms give zero vertices and a $0\times0$ matrix. |

Check that a [comment containing the only closing parenthesis](invalid/list-unclosed.fringe) leaves the list open. Reject a [comma between names](invalid/list-comma.fringe), a [name after the closing parenthesis](invalid/list-after-close.fringe) and a [vertex count in parentheses](finite-invalid/list-number.fringe).

Check uniqueness across lines for [parameters](lattice-invalid/list-duplicate-parameter.fringe) and [vertices](finite-invalid/list-duplicate-vertex.fringe). In [list-short-row.fringe](invalid/list-short-row.fringe) the name `U` occurs twice in `columns`. Both occurrences are legal. The error is in the dense row, which gives only one entry for two columns.

## Checking compact presentations

Compare [grid.fringe](../examples/finite/grid.fringe), [grid-generators.fringe](../examples/finite/grid-generators.fringe) and [grid-expanded.fringe](../examples/finite/grid-expanded.fringe) after expanding the declarations. Each gives seven generating pairs and twelve strict comparisons. In the second file `relations 4` counts four records. In the first file the [numbering of tuples](../spec/domains/finite.md#chains-and-grids) makes vertices 3 and 4 incomparable.

Check all twelve names in [finite.json](answer-keys/finite.json). The columns use `U_1 U_2 U_4` and the rows use `D_2 D_3 D_6`. The other six definitions must survive a rewrite. All three matrices have diagonal $2,3,-1/2$ and zeros elsewhere. From vertex 2 to 3 the projected columns are `[[0,0],[3,0]]`. From 2 to 5 they are `[[0],[0]]`.

| File | Expected result |
| --- | --- |
| [cube.fringe](../examples/finite/cube.fringe) | The three coordinates give 19 strict comparisons. `V[3]` contains 2, 3, 4, 6, 7 and 8. The scalar `-1` gives 2 over $\mathbb F_3$. |
| [family-order.fringe](../examples/finite/family-order.fringe) | The five columns use `U_2 U_3 U_2 U_3 U_1`. At 2, column 3 gives $(7,0)$ and the other two active columns give zero. |
| [empty-chain.fringe](../examples/finite/empty-chain.fringe) | No vertices, no generated names and no assignments. The empty identity gives the same presentation as [empty-lists.fringe](../examples/finite/empty-lists.fringe). |
| [replacement-identity.fringe](../examples/basic/replacement-identity.fringe) | Compare every entry with [the sparse file](../examples/basic/replacement.fringe). The projected column from 0 to 1 is `[0]`. |
| [diagonal.fringe](../examples/algebra/diagonal.fringe) | Read three scalars over two lines. At 1 the dimension is two. At 2 only row 3 remains, and column 3 projects to `[4]`. |
| [constant-matrix.fringe](../examples/lattice/constant-matrix.fringe) | At $(0,0)$ all three columns equal $(-2/3,-2/3)$. The map to $(2,1)$ has rank one. |
| [constant-zero.fringe](../examples/algebra/constant-zero.fringe) | Reduce 6 modulo 3 before testing overlap. The two entries are zero. Changing the constant to 1 makes the file invalid. |

Reject a [name collision](finite-invalid/family-collision.fringe), [unequal ranges of endpoints](finite-invalid/pairs-unequal.fringe) and [a cycle across generators](finite-invalid/pairs-cycle.fringe). Check the [shape of an identity](invalid/identity-shape.fringe) after expanding both lists. Even with the right shape, [a diagonal 1 can lack an overlap](finite-invalid/identity-overlap.fringe).

### Checking the two large chains

For [chain-20000.fringe](../examples/finite/chain-20000.fringe) and [constant-20000.fringe](../examples/finite/constant-20000.fringe), [chains.json](answer-keys/chains.json) gives uniform results for all vertices and comparisons. Use this key in place of `finite.json` for these [two presentations](../guide/compact.md#one-column-and-one-row-per-vertex). Both orders are $1<2<\cdots<20000$, with $199{,}990{,}000$ strict comparisons.

| Key | What to compare |
| --- | --- |
| `vertices`, `strict_comparisons`, `regions` | Counts of vertices, pairs $p<q$ and distinct region names after expansion. |
| `identity_size` | The number of rows and columns. All diagonal entries are 1 and every other entry is zero. |
| `dimension` | The dimension at each vertex, also the rank of each identity map. |
| `strict_rank` | The rank for every $p<q$. |
| `active` | At each indicated vertex, `columns` and `rows` give the first and last active positions, inclusive. |

In the first file, region $U_i$ contains vertices $i$ through 20,000 and $D_i$ contains vertices 1 through $i$. For instance, the names at index 3 are `U_3` and `D_3`. At $p$ columns 1 through $p$ and rows $p$ through 20,000 remain. With an identity matrix the rank from $p$ to $q$ counts indices that occur both as a column at $p$ and as a row at $q$. Only $p$ qualifies for $p=q$ and none for $p<q$. In the second file `everywhere` names the whole chain and labels every position. All 20,000 indices qualify for every $p\le q$.

### Changing the order and the assignments

Keep `vertices 20000` in [chain-20000.fringe](../examples/finite/chain-20000.fringe) and change just the `relations` record. Count pairs before taking paths and strict comparisons afterwards.

| Order | Generated pairs | Strict comparisons |
| --- | ---: | ---: |
| `relations chain` | 19,999 | 199,990,000 |
| `relations grid 100 200` | 39,700 | 101,485,000 |
| `relations grid 20 20 50` | 57,600 | 56,207,500 |

For a coordinate of size $n$, there are $n(n+1)/2$ choices of two values in weakly increasing order. Multiply these counts over the coordinates and subtract the 20,000 equal pairs. At every vertex $p$ only diagonal entry $(p,p)$ survives, since $i\le p\le i$ forces $i=p$. Thus every strict map still has rank zero. Check incomparability separately. For example, in the first grid there is no map from 200 to 201.

To test multiplicities, define `U`, `V`, `W`, `D` and `E` as `true` in place of the two families. Write `columns U*5000 V*10000 W*5000` and `rows D*15000 E*5000`. The matrix still has 20,000 rows and columns. At position 15,000 the column uses `V` and the row uses `D`. At position 15,001 they use `W` and `E`.

To test a selection that skips a range, replace the last three records in the original chain file with `columns U[1..5000] U[10001..20000]`, `rows D[1..15000]` and `matrix sparse 0`. Both lists have length 15,000. Column 5,001 uses `U_10001` and row 5,001 uses `D_5001`. Keeping `matrix identity` would give a nonzero entry there, but the two regions are disjoint.

## Invalid files and unknown extensions

[rejections.json](rejections.json) groups the files in [invalid/](invalid/), [analytic-invalid/](analytic-invalid/), [lattice-invalid/](lattice-invalid/), [finite-invalid/](finite-invalid/) and [unsupported/](unsupported/) by what they illustrate. The names below are keys in that file. Paths start in this directory.

- `parse_invalid` covers errors in the structure of a file. For example, [reference.fringe](invalid/reference.fringe) uses a region called `missing` without defining it. [region-twice.fringe](invalid/region-twice.fringe) defines `born` twice.
- `geometry_invalid` and `analytic_geometry_invalid` cover legal formulas that violate the [conditions on the regions](../spec/fringe.md#4-validity-conditions) in their assigned roles. In [not-up.fringe](invalid/not-up.fringe), the column region `t^2 >= 1` contains $-1$ and omits $0$, so it fails upward closure. The [analytic example](analytic-invalid/not-up.fringe) violates the same condition using a restricted sine.
- `lattice_parse_invalid` covers errors in the preamble or the bounds. In [unused-arity.fringe](lattice-invalid/unused-arity.fringe), `parameters x y` requires two arguments even for the unused region `spare`.
- `lattice_order_invalid` covers a [column that fails upward closure](lattice-invalid/not-up.fringe), a [row that fails downward closure](lattice-invalid/not-down.fringe) and a [nonzero entry with no overlap](lattice-invalid/empty-overlap.fringe).
- `finite_parse_invalid` covers malformed records, undeclared names and indices outside the declared range. In [unknown-generator.fringe](finite-invalid/unknown-generator.fringe), `U` is a region name where a vertex name is required. In [generator-too-large.fringe](finite-invalid/generator-too-large.fringe) the unused definition `up(1, 3)` includes 3, but `vertices 2` declares only 1 and 2.
- `finite_order_invalid` covers [cycles](finite-invalid/cycle.fringe), [loops](finite-invalid/loop.fringe) and failures of [closure or overlap](../spec/languages/finite.md#4-validity-and-overlap).
- `unsupported` groups the files that require `org.example.restricted`. For example, in [unknown-formula.fringe](unsupported/unknown-formula.fringe) the extension determines what `positive(t)` means. The core alone cannot settle whether this formula is valid.

The [preamble](../spec/fringe.md#invalid-declarations-and-unknown-extensions) for real parameters permits at most one `requires` record. [One unfamiliar identifier](unsupported/required-extension.fringe) satisfies this rule. A second declaration makes the file invalid, whether it [names a different language](invalid/two-languages.fringe), [repeats the unfamiliar identifier](invalid/repeated-unknown.fringe) or [repeats RestrictedAnalytic](analytic-invalid/double-requirement.fringe).

## Checking a flange

Open [lattice.json](answer-keys/lattice.json) at `lattice/two-projections` for [two-projections.fringe](../examples/lattice/two-projections.fringe). Each quoted grade gives one integer per parameter, in order. For instance, `"1,0"` means $x=1$ and $y=0$. The key checks selected grades on the infinite lattice.

| Key | What to compare |
| --- | --- |
| `membership` | Each grade is paired with the names of all regions containing it, including unused ones. The order of these names does not matter. |
| `at` | Each grade is paired with the dimension of its space. |
| `maps` | Each triple gives the source, target and rank of a structure map. |
| `incomparable` | Neither direction between the two grades admits a structure map. |
| `projections` | Compare the images of the active columns in the [row coordinates of the file](#checking-a-structure-map). |

From $(0,0)$ to $(1,0)$ the projection keeps row 2, giving `[[1],[4]]`. From $(0,0)$ to $(0,1)$ it keeps row 1, giving `[[1],[1]]`. Both maps have rank one. Only the second kills the [difference of the columns](../guide/flange.md#which-coordinate-does-each-step-keep). There is no map between $(1,0)$ and $(0,1)$.

In [strip.fringe](../examples/lattice/strip.fringe), check the map from $(0,-1000000)$ to $(2,1000000)$. It keeps the only row. Replacing either star by 0 would remove the column at the source or the row at the target.

In [replacement.fringe](../examples/lattice/replacement.fringe), the first column and first row meet at $z=3$. Changing the upper bound to 2 [makes the file invalid](lattice-invalid/empty-overlap.fringe) because the entry $-2/3$ has no overlap. Delete the triple `1 1 -2/3` and change the count to `matrix sparse 1`. The file is now valid because the entry is zero.

## Checking a finite poset

For the [two large chains](#checking-the-two-large-chains) use `chains.json`. For the other files start with [branches.fringe](../examples/finite/branches.fringe) and the entry `finite/branches` in [finite.json](answer-keys/finite.json). The names of the entries are paths under `examples/` without the suffix. The key uses JSON strings for vertex names and integers for vertex indices.

| Key | What to compare |
| --- | --- |
| `regions` | The complete set of vertices in each named region, including unused definitions. The order within a set is immaterial. |
| `at` | The dimension at **every** vertex, including isolated ones. Each pair gives a vertex and its dimension. A [range of indices](#checking-vertex-indices) can share one dimension. |
| `maps` | A triple of source, target and rank for **every strict comparison**, including those obtained by following a path. The identity at each vertex has the rank given by `at`. |
| `projections` | Selected maps in the [row coordinates of the file](#checking-a-structure-map). The enclosing key identifies the file. |

There are four pairs in `branches.fringe` and eight strict comparisons. In particular, `["b","e",0]` is present because the path through `c` gives a map and it sends the only active column at `b` to zero. Neither direction between `d` and `e` appears because these vertices are incomparable. Recording a zero for that pair would introduce a map.

At `c` both columns are active. The projection to `d` keeps the first coordinate and gives `[[1],[1]]`. The projection to `e` keeps the second and gives `[[1],[0]]`. Both have rank one. Checking only their ranks would miss a reader that interchanged the rows.

In [diamond.fringe](../examples/finite/diamond.fringe), compare the direct map from `s` to `t` with the two composites through `left` and `right`. Each composite must send the first column to zero. In [isolated.fringe](../examples/finite/isolated.fringe) the vertex `r` occurs in no pair. Its identity keeps the values $4$ and $2$ of columns 2 and 3 over $\mathbb F_5$.

### Checking the same matrix on three domains

Compare [basic/interval.fringe](../examples/basic/interval.fringe) and [lattice/interval.fringe](../examples/lattice/interval.fringe) with [finite/interval.fringe](../examples/finite/interval.fringe). Use the [assignment to three vertices](../guide/finite.md#an-interval-and-three-vertices). On both lines the grades 0 and 1 correspond to `inside`, so the map between them must keep the column `[1]`. The grade 2 corresponds to `after`. The map from 1 to 2 must drop the only row, giving `[[]]` in `projected_columns`. The first projection tests the identity at `inside`. The second tests a strict comparison.

### Checking vertex indices

Compare [branches-indexed.fringe](../examples/finite/branches-indexed.fringe) with [branches.fringe](../examples/finite/branches.fringe). Under the [correspondence between names and indices](../guide/finite.md#which-vertices-do-the-numbers-identify), `["b","e",0]` becomes `[4,1,0]`. The two pairs `4 3` and `3 1` give the direction of the map. Reversing a pair to put the smaller number first changes the order.

In [indexed-20000.fringe](../examples/finite/indexed-20000.fringe), check that all 20,000 vertices are present. There are exactly three strict comparisons. The maps from 20000 to 7, from 7 to 1 and from 20000 to 1 all have rank one. Vertex 27 occurs in neither pair, yet its identity also has rank one. The remaining 19,996 vertices all carry the zero space.

In the `at` array of [finite.json](answer-keys/finite.json), `[[i,j],d]` gives dimension `d` at every integer index from `i` through `j`, inclusive. For example, `[[2,6],0]` stands for `[2,0]` through `[6,0]`. Expand these ranges when comparing the full set of vertices. This abbreviation belongs only to the answer key. It implies no comparisons in the poset.

### Variations on the finite examples

| Change | Expected result |
| --- | --- |
| In `branches.fringe` replace `c e` by `e c`. | Invalid. Column 1 still reaches `c`, but it never meets `down(e)`. Entry $(2,1)$ is nonzero. |
| In `branches.fringe` replace `relations 4` by `relations 5` without adding a pair. | Invalid. The next region definition cannot supply the missing pair. |
| In [antichain.fringe](../examples/finite/antichain.fringe) remove `relations 0`. | Invalid. A `relations` record is required even when there are no pairs. |
| In `branches-indexed.fringe` replace `vertices 5` by `vertices 05` and `up(4)` by `up(04)`. | The presentation stays the same. Leading zeros do not change an index or a count. |
| In the same file increase the count to `vertices 20000`. | Keep the five original spaces and maps. Each added vertex is isolated and carries the zero space. |
| In `indexed-20000.fringe` change `vertices 20000` to `vertices 19999`. | Invalid. The first pair and the definition of `U` both refer to 20000. |
| In [empty-indexed.fringe](../examples/finite/empty-indexed.fringe) add `region spare = up(1)` before `columns`. | Invalid. With `vertices 0` there is no index 1, even for an unused region. |
| In [empty.fringe](../examples/finite/empty.fringe) replace `matrix sparse 0` by `matrix sparse 1` and add `1 1 1`. | Invalid. No vertex witnesses the overlap. |

The header `fringe finite` admits [no language declaration](finite-invalid/requirement.fringe). A reader that handles only real parameters can report that it does not support finite posets. This is different from finding an error in a finite file.

## Checking the sparse entry count

In [replacement.fringe](../examples/basic/replacement.fringe), `matrix sparse 2` declares two nonzero entries. The two lines that follow put a 1 at each diagonal position. Deleting just the line `2 2 1` leaves [too few entries](invalid/sparse-missing-entry.fringe), so the file is invalid.

If you also change the header to `matrix sparse 1`, the file becomes valid again. At $t=1$ only row 2 is active. It now contains two zeros, so the dimension drops from 1 to 0.

The count is [required](invalid/sparse-missing-count.fringe). Changing only the count to 1 while keeping both triples gives [too many entries](invalid/sparse-extra-entry.fringe). A count of zero is valid. In [zero.fringe](../examples/basic/zero.fringe) the final record is `matrix sparse 0`. Comments and blank lines do not count as entries.

Row and column indices start at 1. For a matrix with one row and one column, the only position is $(1,1)$. Both [`0 1 1`](invalid/zero-row-index.fringe) and [`1 0 1`](invalid/zero-column-index.fringe) use an index outside the matrix.

## Checking dimensions and map ranks

Open [queries.json](answer-keys/queries.json) and find `basic/interval`. That name points to `examples/basic/interval.fringe`. Compare your program’s answers with these entries.

| Question | Expected answer | Where to find it |
| --- | --- | --- |
| What is the dimension at $t=3/2$? | 1, since $0\le 3/2<2$. | `at` contains `["3/2",1]` |
| What is the dimension at $t=2$? | 0, since `t < 2` fails. | `at` contains `["2",0]` |
| What is the rank of the map from $3/2$ to $2$? | 0, since every vector maps to zero. | `maps` contains `["3/2","2",0]` |

In this key each quoted grade gives one value per parameter in the order listed in the file. For `parameters x y`, `"-1/4,1/16"` means $x=-1/4$ and $y=1/16$. In `at`, the number after the grade is the [dimension of the space](../spec/fringe.md#the-vector-space-at-a-grade) there. In `maps`, the number after the two grades is the [rank of the structure map](../spec/fringe.md#the-structure-map-between-grades) from the first to the second, meaning the dimension of its image.

To check how your reader handles [names and keywords](../spec/fringe.md#names-and-keywords), replace `born` with `dense` in both `region born = t >= 0` and `columns born`. The answers stay the same. In `columns dense`, `dense` now names the region you defined. In `matrix dense`, it still specifies how the entries are written.

For examples that declare `requires fringe.restricted-analytic`, use [restricted-analytic.json](answer-keys/restricted-analytic.json). Both JSON files identify each example by its path under `examples/` without the `.fringe` suffix.

### A dimension that rational grades miss

In [irrational.fringe](../examples/semialgebraic/irrational.fringe), the answer key gives dimension zero at both $7/5$ and $3/2$. Every rational grade gives that answer. To distinguish this example from the zero module, check $x=\sqrt{2}$ exactly.

Since $x>0$ and $x^2=2$, both `x >= 0 and x^2 >= 2` and `x <= 0 or x^2 <= 2` hold. The active matrix is $[1]$, so the dimension is **one** and the map from $\sqrt{2}$ to itself has rank one. This is the [only grade in the overlap](../spec/languages/polynomial-qq.md#an-overlap-at-a-single-irrational-grade). The check uses the exact root because rounding in either direction misses it.

### Isolating the third column

Compare [three-births.fringe](../examples/algebra/three-births.fringe) with [three-births-dense.fringe](../examples/algebra/three-births-dense.fringe). At $(2,2)$ the first two columns already span $\mathbb F_5^2$, so losing the third column would leave the dimension unchanged. At the two grades below, only the third column is active. Each grade isolates one of its entries.

| Grade | Active row | Entry of column 3 | Dimension |
| --- | --- | --- | --- |
| $(-1,5)$ | 1 (region `L`) | 3 | 1 |
| $(5,-1)$ | 2 (region `R`) | 4 | 1 |

At $(-1,4)$ and $(4,-1)$ we have $x+y=3$. The strict inequality in `region C = x + y > 3` fails, so no column is active and the dimension is zero.

## Checking a structure map

Two maps can have the same rank and send different vectors to zero. For each pair of grades in [projections.json](answer-keys/projections.json), check which columns are active at the start, which rows are active at each grade and where the map sends each starting column.

In [merge.fringe](../examples/interop/merge.fringe) the columns at $(1,1)$ are $(1,1)$ and $(0,1)$ over the field with two elements. At $(2,1)$ only the second row is active. The [structure map](../guide/maps.md#compute-with-the-active-submatrix) keeps the second coordinate, so both columns map to $(1)$ and their sum maps to zero.

| Field | Meaning |
| --- | --- |
| `file`, `from`, `to` | Example name, starting grade and ending grade |
| `columns` | Original column numbers active at the start |
| `source_rows`, `target_rows` | Original row numbers active at the start and end, respectively |
| `projection` | Positions in `source_rows` that give `target_rows` in order |
| `projected_columns` | One vector per entry of `columns`, written in `target_rows` order. With no target rows, each vector is `[]`. |

In [lattice.json](answer-keys/lattice.json) and [finite.json](answer-keys/finite.json) the enclosing key supplies `file`. Number rows, columns and list positions from 1. For the next map in `merge.fringe`, from $(2,1)$ to $(5/2,1)$, both row lists are `[2]`. The projection is `[1]` because row 2 is first in the source list.

In [no-columns.fringe](../examples/algebra/no-columns.fringe) the column list is empty, so `projected_columns` is `[]`. In [no-rows.fringe](../examples/algebra/no-rows.fringe) the one active column at $t=0$ has no coordinates, giving `[[]]`. In [zero-matrix.fringe](../examples/algebra/zero-matrix.fringe) that column has one coordinate at $t=0$, and its value is zero, giving `[[0]]`.

If your program uses other bases, convert its results to the specified row coordinates. Use the same change of basis at a grade for every incoming and outgoing map.

### Following the two columns across the strip

In [diagonal.fringe](../examples/pl/diagonal.fringe), $(0,0)$ and $(1,-1)$ have the same coordinate sum, but neither is below the other. Check the two maps **to** $(1,0)$, one from each grade. Both send $1$ to $1$.

In [diagonal-two-columns.fringe](../examples/pl/diagonal-two-columns.fringe), follow the two columns along $p=(0,0)\le q=(1,0)\le r=(2,0)$. Both stay active throughout. Compare the [projected columns](answer-keys/projections.json) with the [ranks](answer-keys/queries.json).

| Map | `source_rows` | `target_rows` | `projected_columns` | Rank |
| --- | --- | --- | --- | --- |
| $p\to p$ | `[1,2]` | `[1,2]` | `[[1,1],[1,-1]]` | 2 |
| $p\to q$ | `[1,2]` | `[1]` | `[[1],[1]]` | 1 |
| $q\to r$ | `[1]` | `[]` | `[[],[]]` | 0 |
| $p\to r$ | `[1,2]` | `[]` | `[[],[]]` | 0 |

At $q$ the two images coincide. Keep both in the list. At $r$ neither row remains, so each column has zero coordinates. Projecting through $q$ and projecting directly to $r$ must both give `[[],[]]`. A result of `[[0],[0]]` would give the same rank but would retain a row.

### Checking a column when its row is inactive

In [projected-arc.fringe](../examples/subanalytic/projected-arc.fringe) and [exponential-band.fringe](../examples/subanalytic/exponential-band.fringe), the only row requires $x\le1$. At $x=2$ the space is therefore zero for every $y$. The column still has its own [membership condition](../guide/subanalytic.md#describe-the-birth-in-two-ways), $y\ge e^{-1}$.

Since $1/3<e^{-1}<1/2$, the two grades below distinguish the correct threshold from the value `rexp(-2)`, which is zero. For each grade, [projections.json](answer-keys/projections.json) checks the map from that grade to itself.

| Grade | `columns` | `source_rows` and `target_rows` | `projected_columns` |
| --- | --- | --- | --- |
| $(2,1/3)$ | `[]` | `[]` | `[]` |
| $(2,1/2)$ | `[1]` | `[]` | `[[]]` |

At the first grade the column is absent. At the second it is active and gives a vector with no coordinates. Comparing dimensions or ranks alone would miss the difference.

## Checking a file after writing it

Read a file, write it in another [matrix form](../spec/fringe.md#matrices) that represents the same entries, then read the result. Compare the [presentation data](../spec/fringe.md#7-interchange-and-conformance) with the original, including unused definitions and the order and repetitions in both lists. Check each matrix entry in its field. A writer can change `-1` to `4` over $\mathbb F_5$ because both represent the same element.

For lattice files, compare the parameter names in order and the bounds and free positions in each region. In [replacement-dense.fringe](../examples/lattice/replacement-dense.fringe), `-02` and `+3` give the same bounds as `-2` and `3` in [replacement.fringe](../examples/lattice/replacement.fringe). The star between them leaves the second coordinate free. In [constant.fringe](../examples/lattice/constant.fringe), preserve both names for the whole lattice even though the matrix uses only one.

For finite files, compare all vertex labels, the order after expanding the generators and taking paths, and the sets of vertices denoted by the regions. Replacing an index with a name such as `v1` changes the label. [branches.fringe](../examples/finite/branches.fringe) and [branches-sparse.fringe](../examples/finite/branches-sparse.fringe) should agree despite the differences in the order of declarations, pair counts, generator lists and storage. Both `vertices` alone and `vertices 0` give the same empty poset. In [empty.fringe](../examples/finite/empty.fringe), preserve the two region names and the $1\times1$ matrix even though there are no grades.

Use [projections.json](answer-keys/projections.json) to check the coefficients in the following files before and after writing. Integer coordinates appear as numbers, nonintegral rational coordinates as fraction strings, and elements of $\mathbb F_p$ as integers from $0$ to $p-1$.

| File | What to check |
| --- | --- |
| [three-births.fringe](../examples/algebra/three-births.fringe) | At $(2,2)$ all rows and columns are active. The map to the same grade is the identity, so `projected_columns` gives all three columns in order, `[[1,0],[2,4],[3,4]]`. |
| [split-overlap.fringe](../examples/pl/split-overlap.fringe) | The entry is $7$ on both triangles. Replacing it with $1$ preserves every dimension and map rank but changes the presentation. |
| [box3.fringe](../examples/pl/box3.fringe) | The projected column is `["-3/5"]`. In sparse form the single triple `1 1 -3/5` preserves the exact value. |
| [zero-matrix.fringe](../examples/algebra/zero-matrix.fringe) | Both entries reduce to zero. The sparse form ends with `matrix sparse 0`. Keep the two rows, the column and the unused definition `region origin = t == 0`. |

For [no-columns.fringe](../examples/algebra/no-columns.fringe), `matrix sparse 0`, `matrix constant 0` and `matrix diagonal` without further records all give the same matrix. Replacing `matrix sparse 0` with `matrix dense` produces [an invalid file](invalid/dense-no-columns.fringe) because a blank line cannot supply the required row.
