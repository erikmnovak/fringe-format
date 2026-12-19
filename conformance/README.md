# How to test a `.fringe` reader

Run your reader on the valid `.fringe` files in [examples/](../examples/) and on the files here, which contain deliberate errors or require an unknown extension. Use the JSON files to check the [expected answers](expected/) and the [reasons to reject a file or report an unsupported extension](rejections.json). Your reader needs to interpret only the `.fringe` files.

## Try these four files

The first file describes the interval $[0,2)$. The numbered comments mark the [four parts of a file](../README.md#the-four-parts-of-a-fringe-file). Each of the other files differs from it by one line.

| File | What your program should do |
| --- | --- |
| [interval.fringe](../examples/basic/interval.fringe) | Accept the file. The vector space has dimension 1 at $t=0$ and dimension 0 at $t=2$. |
| [dense-missing-row.fringe](invalid/dense-missing-row.fringe) | Reject the file. The line `rows alive` requires one matrix row, but the file stops at `matrix dense`. |
| [dense-extra-row.fringe](invalid/dense-extra-row.fringe) | Reject the file. There is a second row of data even though the matrix has only one row. |
| [required-extension.fringe](unsupported/required-extension.fringe) | The preamble asks for a feature called `org.example.restricted`. If your program does not recognize it, report `unsupported` and stop. |

The first and last files use the same formulas and matrix. A reader that does not recognize `org.example.restricted` cannot tell whether those formulas still describe the same interval.

## Checking the sparse entry count

In [replacement.fringe](../examples/basic/replacement.fringe), `matrix sparse 2` tells the reader to expect two nonzero entries. The two lines that follow put a 1 at each diagonal position. Both entries matter. If a reader silently accepted just the first one, it would give dimension 0 at $t=1$ instead of 1.

Reject a [missing count](invalid/sparse-missing-count.fringe), [too few entries](invalid/sparse-missing-entry.fringe) and [too many entries](invalid/sparse-extra-entry.fringe). A count of zero is valid. In [zero.fringe](../examples/basic/zero.fringe) the final record is `matrix sparse 0`. Comments and blank lines do not count as entries.

Row and column indices start at 1. For a matrix with one row and one column, the only position is $(1,1)$. Reject both [`0 1 1`](invalid/zero-row-index.fringe) and [`1 0 1`](invalid/zero-column-index.fringe).

## Checking a valid file

Open [queries.json](expected/queries.json) and find `basic/interval`. That name points to `examples/basic/interval.fringe`. Compare your program’s answers with these entries.

| Question | Expected answer | Where to find it |
| --- | --- | --- |
| What is the dimension at $t=3/2$? | 1, since $0\le 3/2<2$. | `at` contains `["3/2",1]` |
| What is the dimension at $t=2$? | 0, since `t < 2` fails. | `at` contains `["2",0]` |
| What is the rank of the map from $3/2$ to $2$? | 0, since every vector maps to zero. | `maps` contains `["3/2","2",0]` |

Each quoted string gives a **grade**, one value per parameter in the order listed in the file. For `parameters x y`, `"-1/4,1/16"` means $x=-1/4$ and $y=1/16$. In `at`, the number after the grade is the dimension of the vector space there. In `maps`, the number after the two grades is the rank of the map from the first to the second, meaning the dimension of its image.

To check how your reader handles [names and keywords](../spec/fringe.md#names-and-keywords), replace `born` with `dense` in both `region born = t >= 0` and `columns born`. The answers must stay the same. In `columns dense`, `dense` now names the region you defined. In `matrix dense`, it still tells the reader to expect every entry by row.

For examples that declare `requires fringe.restricted-analytic`, use [restricted-analytic.json](expected/restricted-analytic.json). Both JSON files identify each example by its path under `examples/` without the `.fringe` suffix.

## Checking the third column

Compare [three-births.fringe](../examples/algebra/three-births.fringe) with [three-births-dense.fringe](../examples/algebra/three-births-dense.fringe). At $(2,2)$ the first two columns already span $\mathbb F_5^2$, so losing the third column would leave the dimension unchanged. At the two grades below, only the third column is active. Each grade isolates one of its entries.

| Grade | Active row | Entry of column 3 | Dimension |
| --- | --- | --- | --- |
| $(-1,5)$ | 1 (region `L`) | 3 | 1 |
| $(5,-1)$ | 2 (region `R`) | 4 | 1 |

At $(-1,4)$ and $(4,-1)$ we have $x+y=3$. The strict inequality in `region C = x + y > 3` fails, so no column is active and the dimension is zero.

## Checking error reports

[rejections.json](rejections.json) gives the reason for each file in [invalid/](invalid/), [analytic-invalid/](analytic-invalid/) and [unsupported/](unsupported/). Paths start in this directory. Your error messages can use different wording.

- `parse_invalid` covers mistakes your program can catch while reading the file, such as a repeated index or a dense row with too few entries.
- `geometry_invalid` and `analytic_geometry_invalid` contain files that follow the syntax but violate the [rules for regions](../spec/fringe.md#5-validity-and-exact-encoding). The second group uses [restricted functions](analytic-invalid/not-up.fringe). A program that checks the geometry must reject these files.
- `unsupported` covers an unrecognized requirement in a valid preamble. In [unknown-formula.fringe](unsupported/unknown-formula.fringe), stop before trying to interpret `positive(t)`.

[Check the complete preamble first](../spec/fringe.md#in-what-order-does-a-reader-check-a-file). Compare [one declaration](unsupported/required-extension.fringe) of `org.example.restricted` with [two declarations](invalid/repeated-unknown.fringe). A reader unfamiliar with the identifier reports `unsupported` for the first file. The second file is invalid because the identifier occurs twice. The same rule applies to [a repeated declaration of RestrictedAnalytic](analytic-invalid/double-requirement.fringe).

In [reference.fringe](invalid/reference.fringe) the line `columns missing` refers to a region the file never defines. In [region-twice.fringe](invalid/region-twice.fringe) the file defines `born` twice. A parser must catch both errors.

In [not-up.fringe](invalid/not-up.fringe) the column uses `t^2 >= 1`. The formula is legal. It holds at $t=-1$ and fails at $t=0$. Once a column is active, it must stay active as $t$ increases. That is why the geometry check fails.

Test the [operations your program supports](../spec/capabilities.md). If a check runs out of time, report `unresolved`. Count skipped and unresolved checks separately from passes.

## Checking which rows and columns are active

Some examples have a third list, `patterns`, alongside `at` and `maps`. Each [pattern](../guide/maps.md#encode-a-continuum-with-finitely-many-labels) records which columns and rows are active at a grade, meaning their regions contain it. Write one bit per column (1 if active), then one per row (1 if inactive). Use 0 otherwise. Repeated names get separate bits.

In the interval example the column requires `t >= 0` and the row requires `t < 2`. This gives `00` for $t<0$, `10` for $0\le t<2$ and `11` for $t\ge2$. Compare the complete set in any order. In [zero.fringe](../examples/basic/zero.fringe) there are no columns or rows, so the only pattern is the empty string.

## Checking a structure map

Two maps can have the same rank and send different vectors to zero. [projections.json](expected/projections.json) lets you check where each column goes.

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

## Checking a file after writing it

Read a file, write it in the other matrix storage form when [the dimensions permit it](../spec/fringe.md#4-matrices), then read the result. Compare the [presentation data](../spec/fringe.md#7-interchange-and-conformance) with the original, including unused definitions and the order and repetitions in both lists. Check each matrix entry in its field. A writer can change `-1` to `4` over $\mathbb F_5$ because both represent the same element.

Use [projections.json](expected/projections.json) to check the coefficients in the following files before and after writing. Integer coordinates appear as numbers, nonintegral rational coordinates as fraction strings, and elements of $\mathbb F_p$ as integers from $0$ to $p-1$.

| File | What to check |
| --- | --- |
| [three-births.fringe](../examples/algebra/three-births.fringe) | At $(2,2)$ all rows and columns are active. The map to the same grade is the identity, so `projected_columns` gives all three columns in order, `[[1,0],[2,4],[3,4]]`. |
| [split-overlap.fringe](../examples/pl/split-overlap.fringe) | The entry is $7$ on both triangles. Replacing it with $1$ preserves every dimension and map rank but changes the presentation. |
| [box3.fringe](../examples/pl/box3.fringe) | The projected column is `["-3/5"]`. In sparse form the single triple `1 1 -3/5` preserves the exact value. |
| [zero-matrix.fringe](../examples/algebra/zero-matrix.fringe) | Both entries reduce to zero. The sparse form ends with `matrix sparse 0`. Keep the two rows, the column and the unused definition `region origin = t == 0`. |

For [no-columns.fringe](../examples/algebra/no-columns.fringe) the only legal storage form is sparse. Replacing `matrix sparse 0` with `matrix dense` produces [an invalid file](invalid/dense-no-columns.fringe) because a blank line cannot supply the required row.
