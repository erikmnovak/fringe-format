# Writing large presentations

Does a file with 20,000 vertices need 20,000 columns? In [one presentation](../examples/finite/indexed-20000.fringe) we use just one column. In [another](../examples/finite/chain-20000.fringe) we give each vertex its own.

Both files use `vertices 20000` to declare every vertex at once. The same idea applies throughout the [four parts of a Fringe file](../README.md#the-four-parts-of-a-fringe-file). For example, once we know the size of an identity matrix, we know every entry. Why list them all?

## What does the vertex count tell us?

Suppose we want a copy of $\mathbb Q$ at just four vertices. Three form a chain, with the identity map between successive vertices. The fourth is isolated. We still want the remaining 19,996 vertices in the poset even though each carries the zero space.

```text
fringe finite
field Q
vertices 20000
relations 2
  20000 7
  7 1

region U = up(20000, 27)
region D = down(1, 27)

columns U
rows D

matrix dense
  1
```

The [indices](../spec/domains/finite.md#vertex-names-and-indices) run from 1 through 20,000. The two pairs put vertex `20000` below `7` and `7` below `1`. The numbers alone tell us nothing about the order.

The column region `U` contains `20000`, `27` and every vertex above either of them. The row region `D` contains `1`, `27` and every vertex below either of them. Here both regions consist of the same four vertices. At each one we keep the entry 1, so the space is $\mathbb Q$. Along the chain we keep the only row, so the maps are identities.

Why mention `27` in both definitions? Since no pair involves it, following the chain in either direction will never reach it. Omitting `27` from either definition would leave it in the poset but give it the zero space.

## One column and one row per vertex

Now order all 20,000 vertices by increasing index. We want a copy of $\mathbb Q$ at every vertex, with every map from an earlier vertex to a later one equal to zero.

For each vertex $i$, let column $i$ begin at $i$ and row $i$ end at $i$. The column is present at $p$ when $i\le p$, and the row is present when $p\le i$. The two conditions hold together only at $p=i$. This suggests placing a 1 in each diagonal position and zeros everywhere else.

In [chain-20000.fringe](../examples/finite/chain-20000.fringe), `up(i)` gives the column region and `down(i)` gives the row region.

```text
fringe finite
field Q
vertices 20000
relations chain

region U[i in vertices] = up(i)
region D[i in vertices] = down(i)

columns U[*]
rows D[*]

matrix identity
```

Compare each part with what we would write using explicit lists.

| Part | What the file says | What we would otherwise write |
| --- | --- | --- |
| Preamble | `relations chain` orders the vertices by increasing index. | 19,999 consecutive pairs, starting with `1 2` and `2 3`. |
| Region definitions | In each [family](../spec/fringe.md#families-of-regions), substitute each vertex index for `i`. | 40,000 definitions, including `region U_3 = up(3)` and `region D_3 = down(3)`. |
| Assignments | `U[*]` and `D[*]` select all members in increasing index order. | Two lists of 20,000 names each. |
| Matrix entries | `matrix identity` takes its size from the two lists. | 20,000 nonzero entries in sparse form or 400 million entries in dense form. |

At vertex 3 we keep columns 1 through 3 and rows 3 through 20,000. The only nonzero entry is the 1 in the original position $(3,3)$. Its column spans a line. Moving to vertex 4 drops row 3, so the [structure map](maps.md#compute-with-the-active-submatrix) sends that entire line to zero. Column 4 supplies a new line at vertex 4. The same calculation works for any $p<q$ because moving to $q$ drops row $p$.

## When should we repeat a name?

Suppose instead that we want all 20,000 columns and rows at **every** vertex. Keep the chain and the identity matrix. In [constant-20000.fringe](../examples/finite/constant-20000.fringe) only the definitions and assignments change.

```text
region everywhere = true

columns everywhere*20000
rows everywhere*20000
```

The star in `U[*]` selected a different family member for each column. The suffix in `everywhere*20000` repeats **one region name** 20,000 times. Each occurrence still gives a separate matrix position. Now the entire identity matrix remains at every vertex. The space is $\mathbb Q^{20000}$ and every map is the identity.

What if we also replace `matrix identity` by `matrix constant 1`? Every column is now the same vector $(1,\ldots,1)$. Their span has dimension one. Repeating a region fixes where the columns occur. Their entries determine which vectors they give us there.

[Multiplicities](../spec/fringe.md#column-and-row-assignments) work on every grading domain. Families indexed by `vertices` require a finite poset with numbered vertices.

## Selecting part of a family

A family is also useful when we need only some of its members. In [grid.fringe](../examples/finite/grid.fringe), the vertices form a grid with two possible values for the first coordinate and three for the second.

```text
vertices 6
relations grid 2 3

region U[i in vertices] = up(i)
region D[i in vertices] = down(i)

columns U[1..2] U[4]
rows D[2..3] D[6]

matrix diagonal
  2 3 -1/2
```

In the [grid numbering](finite.md#numbering-a-grid) the last coordinate changes fastest. Thus vertex 3 is $(1,3)$ and vertex 4 is $(2,1)$. We compare coordinates separately. The first increases and the second decreases, so these vertices are incomparable.

The range `U[1..2]` includes both endpoints, so it contributes two columns. Expanding both lists shows which regions meet at each diagonal entry.

| Matrix position | Column region | Row region | Diagonal entry |
| --- | --- | --- | --- |
| 1 | `U_1` | `D_2` | $2$ |
| 2 | `U_2` | `D_3` | $3$ |
| 3 | `U_4` | `D_6` | $-1/2$ |

Thus the third column begins at vertex 4. The third diagonal entry pairs that column with the row ending at vertex 6. Why use `U[1..2]` for the first two columns? A definition such as `region both = up(1, 2)` gives a single region. Writing `columns both U[4]` would leave us with only two columns for the three diagonal entries.

In [family-order.fringe](../examples/finite/family-order.fringe) we combine a range with a multiplicity. In `U[02..3]*2`, `02` means 2. The suffix repeats the whole selection, giving `U_2 U_3 U_2 U_3`.

### When only part of the order follows a pattern

We can also build the grid one chain at a time. In [grid-generators.fringe](../examples/finite/grid-generators.fringe), the 4 in `relations 4` counts the records that follow it.

```text
vertices 6
relations 4
  chain 1..3
  chain 4..6
  pairs 1..2 4..5
  3 6
```

The first two records give the two chains. The third matches the ranges in order, giving `1 4` and `2 5`. The last adds `3 6`. These four records generate the [same seven pairs](../examples/finite/grid-expanded.fringe) as `relations grid 2 3`.

Why write the longer form? Suppose we want to omit just the comparison from 3 to 6. Remove the last pair and change `relations 4` to `relations 3`. Now no path leads from 3 to 6, and the other six generating pairs remain. In general, [check for another path](../spec/domains/finite.md#2-the-order-on-the-vertices) before concluding that removing a pair removes a comparison.

## Choosing a matrix form

Once the assignments give us the shape, the entries determine which [matrix forms](../spec/fringe.md#matrices) we can use. The same choices apply on every grading domain.

| Pattern in the entries | What to write |
| --- | --- |
| Every entry is the same scalar | [`matrix constant -2/3`](../examples/lattice/constant-matrix.fringe) sets every entry to $-2/3$. |
| The matrix is square with ones on the diagonal and zeros elsewhere | [`matrix identity`](../examples/basic/replacement-identity.fringe) needs no further entries. |
| Only diagonal entries can be nonzero | [`matrix diagonal`](../examples/algebra/diagonal.fringe) takes the diagonal in order, including zeros. A matrix with three rows and four columns needs three scalars. |
| Few entries are nonzero | [`matrix sparse`](#how-to-read-a-sparse-matrix) takes their count, then one triple per nonzero entry. |
| We want to list every entry | [`matrix dense`](../examples/algebra/three-births-dense.fringe) takes one record per row, including the zeros. |

Replacing `matrix identity` by `matrix constant 1` worked when every region was the whole chain. It would be invalid in [the file with two families](../examples/finite/chain-20000.fringe). Entry $(1,2)$ would be 1, but row 1 ends before column 2 begins. Every nonzero entry needs [a grade in both regions](../spec/fringe.md#4-validity-conditions).

### How to read a sparse matrix

To compare the two ways of listing entries, take a matrix with two rows and three columns. The first three parts of [three-births-dense.fringe](../examples/algebra/three-births-dense.fringe) and [three-births.fringe](../examples/algebra/three-births.fringe) are identical. We named the column regions `A`, `B` and `C` and the row regions `L` and `R`. The dense file ends with the assignments and all six entries.

```text
columns A B C
rows L R

matrix dense
  1 2 3
  0 4 4
```

In the sparse file only part 4 changes. The `5` counts the nonzero entries, so exactly five records must follow. Each gives the **row, column and value**, with both indices starting at 1.

```text
matrix sparse 5
  1 1 1
  1 2 2
  1 3 3
  2 2 -1
  2 3 4
```

The line `1 3 3` puts 3 in row 1, column 3. Reversing the indices would ask for row 3 in a matrix with only two rows. No line lists row 2, column 1, so its entry is zero. Both files declare `field Fp 5`, so the $-1$ in row 2, column 2 equals $4$ in the dense file.

The two files give the same matrix over $\mathbb F_5$ and hence the same spaces and maps. For the [identity matrix of size 20,000](#one-column-and-one-row-per-vertex), sparse form would still need 20,000 triples. The line `matrix identity` specifies all of them at once.

## Writing long lists of names

Some lists have no pattern to abbreviate. We can still break a long list across lines without changing its order. In [three-births-multiline.fringe](../examples/algebra/three-births-multiline.fringe), parentheses tell us that the list continues on the next line.

```text
columns (
  A B   # Columns 1 and 2
  C     # Column 3
)
rows (
  L
  R
)
```

Numbering continues across lines. Column 3 still uses `C` and row 1 uses `L`, so the sparse triple `1 3 3` puts 3 in the same position as in [the file with each list on one line](../examples/algebra/three-births.fringe). The [same convention](../spec/fringe.md#lists-of-names) applies to `parameters` and to a list of vertex names.

[Example collection](../examples/README.md#write-repeated-assignments-and-structured-matrices) · [Check an expansion](../conformance/README.md#checking-compact-presentations) · [All guides](../README.md#guides-and-specifications)
