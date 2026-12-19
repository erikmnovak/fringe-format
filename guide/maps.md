# Spaces, maps and finite encodings

## Does a vector persist from 0 to 1?

A grade in one real parameter is a number $t$. At each $t$, both [persistent.fringe](../examples/basic/persistent.fringe) and [replacement.fringe](../examples/basic/replacement.fringe) assign a vector space of dimension one over $\mathbb Q$. If we choose a nonzero vector at $t=0$, does it still have a nonzero image at $t=1$? The answer depends on the **structure map**, the linear map the module assigns to $0\le1$.

![The top interval covers the whole line. The two lower intervals are t less than 1 and t at least 1. Only the top interval contains both 0 and 1.](../diagrams/replacement.svg)

In the first file the single column and row use the entire real line, and the matrix is $[1]$. The map from 0 to 1 keeps the only coordinate, so it sends 1 to 1.

The second file uses the identity matrix of size two. We chose the region names `always` for the whole line, `early` for $t<1$ and `late` for $t\ge1$. The lines `columns always late` and `rows early always` assign those regions in matrix order.

A row or column is **active** when the grade belongs to its region. For $t<1$ only the first column is active and both rows are active. The space is the span of $(1,0)$ in $\mathbb Q^2$. For $t\ge1$ both columns are active and only the second row is active, so the matrix is $[0,1]$. Its columns span $\mathbb Q$.

The map from 0 to 1 keeps the second coordinate. It sends $(1,0)$ to 0. The second column accounts for the dimension at 1, but no vector at 0 maps to its value 1. Thus the map has rank zero even though both spaces have dimension one.

## Compute with the active submatrix

Let $A$ be the matrix in the file and $k$ its field. At a grade $p$ let $I_p$ list the indices of active columns and $J_p$ those of active rows. Write $A_p=A[J_p,I_p]$. The space $M_p$ is its column span, with coordinates indexed by $J_p$.

When $p\le q$ coordinatewise, the [order conditions](../spec/fringe.md#grades-and-regions) imply $I_p\subseteq I_q$ and $J_q\subseteq J_p$. The projection $P_{pq}:k^{J_p}\to k^{J_q}$ takes a tuple indexed by $J_p$ and keeps just the coordinates in $J_q$. It sends each column of $A_p$ to the column of $A_q$ with the same original index. Thus its restriction to $M_p$ takes values in $M_q$.

In [two-columns.fringe](../examples/semialgebraic/two-columns.fringe), the active matrices at $p=(-1/4,1/16)$ and $q=(0,1/4)$ are

```math
A_p=\begin{pmatrix}
1 & 1 \\ 1 & -1
\end{pmatrix},
\qquad
A_q=\begin{pmatrix}1&1\end{pmatrix}.
```

Over $\mathbb Q$ the columns of $A_p$ form a basis because its determinant is $-2$. The structure map has two useful descriptions. In the coordinates given by the rows it takes $(a,b)$ to $a$. In the basis given by the columns, a pair of coefficients $(u,v)$ represents

```math
u(1,1)+v(1,-1)=(u+v,u-v).
```

The map therefore sends $(u,v)$ to $u+v$ in this basis. For instance, $(1,-1)$ in column coefficients represents $(0,2)$ in row coordinates, which maps to zero. Over $\mathbb F_2$ both columns equal $(1,1)$, so they no longer form a basis.

For arbitrary bases, put the basis vectors of $M_p$ and $M_q$ into the columns of $B_p$ and $B_q$ in their respective row coordinates. To find the matrix $T$ of the structure map, solve

```math
B_q T=P_{pq} B_p.
```

Each column on the right belongs to $M_q$ and hence has unique coordinates in the basis $B_q$. Those coordinates form the corresponding column of $T$. If we need only the rank, the projected columns of $A_p$ span the image of the map, so its rank is the rank of $A[J_q,I_p]$ over $k$.

## Encode a continuum with finitely many labels

Which information about the grade did we actually use? The lists $I_p$ and $J_p$ determine both the submatrix at $p$ and the projections to other grades. We can record these lists as a **signature**, a string of bits. Write one bit per column (1 if active), then one per row (1 if inactive), setting all other bits to 0. The reversed convention for rows makes every bit nondecreasing as the grade increases.

For the curved example the only possible labels are the following.

| Bits | A grade with this label | Active columns | Active rows | Dimension over $\mathbb Q$ |
| --- | --- | --- | --- | --- |
| `0000` | $(0,-1)$ | none | 1, 2 | 0 |
| `0001` | $(-1,1/2)$ | none | 1 | 0 |
| `1100` | $(0,0)$ | 1, 2 | 1, 2 | 2 |
| `1101` | $(0,1/4)$ | 1, 2 | 1 | 1 |

The first two bits agree because the column regions coincide. The third is zero because the first row is active everywhere. The grades in the table realize all four remaining possibilities.

Order the signatures coordinatewise with $0<1$. For instance, `1100` is below `1101`, while `0001` and `1100` are incomparable. Assign the indicated column span to each signature. For every pair $\sigma\le\tau$ keep the row coordinates active at $\tau$. This defines a map even if no comparable pair of grades realizes the pair of signatures. The bits alone guarantee inclusion of the column lists and reverse inclusion of the row lists. Projections compose because each step deletes coordinates.

The finite ordered set, its spaces and maps, and the assignment of grades to signatures form a **finite encoding**. In our example $p$ has signature `1100` and $q$ has `1101`, so the encoding gives the projection $(a,b)\mapsto a$ computed above. Only pairs of grades with $p\le q$ have a structure map from $p$ to $q$, even if their signatures happen to be ordered.

For $r$ columns and $m$ rows there are at most $2^{r+m}$ possible signatures. To compute one map, evaluate the region formulas at the two grades and apply the resulting coordinate projection to the source column span. This calculation uses no other signatures.

[All guides and examples](../README.md#guides)
