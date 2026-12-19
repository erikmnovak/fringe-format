# How to test a `.fringe` reader

The `.fringe` files in [examples/](../examples/README.md) are valid inputs for your reader. The JSON files in [answer-keys/](answer-keys/) give the expected dimensions, map ranks and images of columns for those examples. Use them to check the [operations your program supports](../spec/fringe.md#implementations).

The `.fringe` files under `conformance/` contain deliberate errors or name an unknown extension. [rejections.json](rejections.json) explains each case.

## Try these four files

The first file describes the interval $[0,2)$. The numbered comments mark the [four parts of a file](../README.md#the-four-parts-of-a-fringe-file). Each of the other files differs from it by one line.

| File | What the file contains |
| --- | --- |
| [interval.fringe](../examples/basic/interval.fringe) | A valid interval. The space has dimension 1 at $t=0$ and dimension 0 at $t=2$. |
| [dense-missing-row.fringe](invalid/dense-missing-row.fringe) | An invalid matrix. The line `rows alive` requires one row, but the file stops at `matrix dense`. |
| [dense-extra-row.fringe](invalid/dense-extra-row.fringe) | An invalid matrix. There are two rows of data for a matrix with one row. |
| [required-extension.fringe](unsupported/required-extension.fringe) | A single declaration of `org.example.restricted`. The formulas look like those in the first file, but their meaning depends on this extension. |

## Invalid files and unknown extensions

[rejections.json](rejections.json) groups the files in [invalid/](invalid/), [analytic-invalid/](analytic-invalid/) and [unsupported/](unsupported/) by what they illustrate. The names below are keys in that file. Paths start in this directory.

- `parse_invalid` covers errors in the structure of a file. For example, [reference.fringe](invalid/reference.fringe) uses a region called `missing` without defining it. [region-twice.fringe](invalid/region-twice.fringe) defines `born` twice.
- `geometry_invalid` and `analytic_geometry_invalid` cover legal formulas that violate the [conditions on the regions](../spec/fringe.md#4-validity-conditions) in their assigned roles. In [not-up.fringe](invalid/not-up.fringe), the column region `t^2 >= 1` contains $-1$ and omits $0$, so it fails upward closure. The [analytic example](analytic-invalid/not-up.fringe) violates the same condition using a restricted sine.
- `unsupported` groups the files that require `org.example.restricted`. For example, in [unknown-formula.fringe](unsupported/unknown-formula.fringe) the extension determines what `positive(t)` means. The core alone cannot settle whether this formula is valid.

The [preamble](../spec/fringe.md#invalid-declarations-and-unknown-extensions) permits at most one `requires` record. [One unfamiliar identifier](unsupported/required-extension.fringe) satisfies this rule. A second declaration makes the file invalid, whether it [names a different language](invalid/two-languages.fringe), [repeats the unfamiliar identifier](invalid/repeated-unknown.fringe) or [repeats RestrictedAnalytic](analytic-invalid/double-requirement.fringe).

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

Each quoted string gives a **grade**, one value per parameter in the order listed in the file. For `parameters x y`, `"-1/4,1/16"` means $x=-1/4$ and $y=1/16$. In `at`, the number after the grade is the [dimension of the space](../spec/fringe.md#the-vector-space-at-a-grade) there. In `maps`, the number after the two grades is the [rank of the structure map](../spec/fringe.md#the-structure-map-between-grades) from the first to the second, meaning the dimension of its image.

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

Number rows, columns and list positions from 1. For the next map, from $(2,1)$ to $(5/2,1)$, both row lists are `[2]`. The projection is `[1]` because row 2 is first in the source list.

In [no-columns.fringe](../examples/algebra/no-columns.fringe) the column list is empty, so `projected_columns` is `[]`. In [no-rows.fringe](../examples/algebra/no-rows.fringe) the one active column at $t=0$ has no coordinates, giving `[[]]`. In [zero-matrix.fringe](../examples/algebra/zero-matrix.fringe) that column has one coordinate at $t=0$, and its value is zero, giving `[[0]]`.

If your program uses other bases, convert its results to the specified row coordinates. Use the same change of basis at a grade for every incoming and outgoing map.

### Checking a column when its row is inactive

In [projected-arc.fringe](../examples/subanalytic/projected-arc.fringe) and [exponential-band.fringe](../examples/subanalytic/exponential-band.fringe), the only row requires $x\le1$. At $x=2$ the space is therefore zero for every $y$. The column still has its own [membership condition](../guide/subanalytic.md#describe-the-birth-in-two-ways), $y\ge e^{-1}$.

Since $1/3<e^{-1}<1/2$, the two grades below distinguish the correct threshold from the value `rexp(-2)`, which is zero. For each grade, [projections.json](answer-keys/projections.json) checks the map from that grade to itself.

| Grade | `columns` | `source_rows` and `target_rows` | `projected_columns` |
| --- | --- | --- | --- |
| $(2,1/3)$ | `[]` | `[]` | `[]` |
| $(2,1/2)$ | `[1]` | `[]` | `[[]]` |

At the first grade the column is absent. At the second it is active and gives a vector with no coordinates. Comparing dimensions or ranks alone would miss the difference.

## Checking a file after writing it

Read a file, write it in the other matrix storage form when [the dimensions permit it](../spec/fringe.md#matrices), then read the result. Compare the [presentation data](../spec/fringe.md#7-interchange-and-conformance) with the original, including unused definitions and the order and repetitions in both lists. Check each matrix entry in its field. A writer can change `-1` to `4` over $\mathbb F_5$ because both represent the same element.

Use [projections.json](answer-keys/projections.json) to check the coefficients in the following files before and after writing. Integer coordinates appear as numbers, nonintegral rational coordinates as fraction strings, and elements of $\mathbb F_p$ as integers from $0$ to $p-1$.

| File | What to check |
| --- | --- |
| [three-births.fringe](../examples/algebra/three-births.fringe) | At $(2,2)$ all rows and columns are active. The map to the same grade is the identity, so `projected_columns` gives all three columns in order, `[[1,0],[2,4],[3,4]]`. |
| [split-overlap.fringe](../examples/pl/split-overlap.fringe) | The entry is $7$ on both triangles. Replacing it with $1$ preserves every dimension and map rank but changes the presentation. |
| [box3.fringe](../examples/pl/box3.fringe) | The projected column is `["-3/5"]`. In sparse form the single triple `1 1 -3/5` preserves the exact value. |
| [zero-matrix.fringe](../examples/algebra/zero-matrix.fringe) | Both entries reduce to zero. The sparse form ends with `matrix sparse 0`. Keep the two rows, the column and the unused definition `region origin = t == 0`. |

For [no-columns.fringe](../examples/algebra/no-columns.fringe) the only legal storage form is sparse. Replacing `matrix sparse 0` with `matrix dense` produces [an invalid file](invalid/dense-no-columns.fringe) because a blank line cannot supply the required row.
