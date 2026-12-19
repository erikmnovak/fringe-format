# Spaces, maps and finite encodings

## Which classes survive?

Compare [persistent.fringe](../examples/basic/persistent.fringe) and [replacement.fringe](../examples/basic/replacement.fringe). They have dimension one at every real grade. Their structure maps differ.

![Above, a single class persists through time 1. Below, the first class ends just before 1 and a new one starts at 1. The map from 0 to 1 has rank zero in the second module.](../diagrams/replacement.svg)

The second file has an identity matrix of size two. At $t=0$ only column 1 is active. Its vector in the two row coordinates is $(1,0)$. At $t=1$ only row 2 survives. The old vector projects to zero. Column 2 becomes active at that same grade and supplies the new vector.

```sh
python3 -m reference map examples/basic/persistent.fringe 0 1
python3 -m reference map examples/basic/replacement.fringe 0 1
```

The first map has rank 1 and the second rank 0. Any reader that stores only the two dimensions has lost this distinction.

## Compute with the active submatrix

Write $I_p$ for the column positions at $p$ and $J_p$ for the row positions. If $p\le q$, then $I_p\subseteq I_q$ and $J_q\subseteq J_p$. The space at $p$ is the span of the columns of $\Phi[J_p,I_p]$ inside $k^{J_p}$. To move to $q$, delete coordinates outside $J_q$. Each surviving vector lies in the target span since all its source columns are still available.

In [two-columns.fringe](../examples/semialgebraic/two-columns.fringe), the active matrices at $p=(-1/4,1/16)$ and $q=(0,1/4)$ are

$$
A_p=\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\qquad
A_q=\begin{pmatrix}1&1\end{pmatrix}.
$$

In row coordinates the map is $(a,b)\mapsto a$. If we instead choose the two columns of $A_p$ as a basis at $p$, the map sends the coefficient vector $(u,v)$ to $u+v$. This basis choice works over the rationals. The same two columns cannot serve as a basis over $\mathbb F_2$.

For any bases arranged as columns $B_p,B_q$ of the two images, solve

$$
B_q T=P_{pq} B_p,
$$

where $P_{pq}$ deletes the inactive rows. Each right hand column lies in the image of $B_q$ and its coordinates are unique. The matrix $T$ represents the structure map in those bases. Its rank can also be read directly as the rank of $\Phi[J_q,I_p]$.

## Encode a continuum with finitely many labels

Append a bit for each column, then one for each row. A column bit is 1 when it is active. A row bit is 1 when it is **inactive**. Every bit is nondecreasing in the product order.

For the curved example the only possible labels are the following.

| Bits | A grade with this label | Active columns | Active rows | Dimension over $\mathbb Q$ |
| --- | --- | --- | --- | --- |
| `0000` | $(0,-1)$ | none | 1, 2 | 0 |
| `0001` | $(-1,1/2)$ | none | 1 | 0 |
| `1100` | $(0,0)$ | 1, 2 | 1, 2 | 2 |
| `1101` | $(0,1/4)$ | 1, 2 | 1 | 1 |

The first two bits always agree, since the columns use the same region. The third is always zero. The examples in the table realize all four remaining possibilities. Run `python3 -m reference patterns examples/semialgebraic/two-columns.fringe` to check this over the reals.

Order the feasible labels coordinatewise. Put the corresponding submatrix image at each label and use row projections on **every** ordered pair of labels. The same argument for inclusion of columns and deletion of rows works even if the pair has no comparable geometric representatives. The projections compose. Mapping each grade to its label recovers the original spaces and maps exactly.

With $r$ columns and $m$ rows we have $r+m$ bits, so this finite encoding has at most $2^{r+m}$ labels. In our example only four of the sixteen bit strings occur. To compute the map from $p$ to $q$ when $p\le q$, find the signatures at those two grades and project the source image onto the surviving rows. This avoids enumerating the other labels.
