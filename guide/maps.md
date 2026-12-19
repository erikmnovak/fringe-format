# Spaces and structure maps

## Does a vector persist from 0 to 1?

A grade in one real parameter is a number $t$. At each $t$, both [persistent.fringe](../examples/basic/persistent.fringe) and [replacement.fringe](../examples/basic/replacement.fringe) assign a vector space of dimension one over $\mathbb Q$. If we choose a nonzero vector at $t=0$, does it still have a nonzero image at $t=1$? The answer depends on the **structure map**, the linear map the module assigns to $0\le1$.

![The top interval covers the whole line. The two lower intervals are t less than 1 and t at least 1. Only the top interval contains both 0 and 1.](../diagrams/replacement.svg)

In the first file the single column and row use the entire real line, and the matrix is $[1]$. The map from 0 to 1 keeps the only coordinate, so it sends 1 to 1.

The second file uses the identity matrix of size two. We chose the region names `always` for the whole line, `early` for $t<1$ and `late` for $t\ge1$. The lines `columns always late` and `rows early always` assign those regions in matrix order.

A row or column is **active** when the grade belongs to its region. For $t<1$ only the first column is active and both rows are active. The space is the span of $(1,0)$ in $\mathbb Q^2$. For $t\ge1$ both columns are active and only the second row is active, so the matrix is $[0,1]$. Column 1 stays active because its region is `always`. Its vector becomes zero because its only nonzero entry was in the deleted row.

The map from 0 to 1 keeps the second coordinate. It sends $(1,0)$ to 0. The second column accounts for the dimension at 1, but no vector at 0 maps to its value 1. Thus the map has rank zero even though both spaces have dimension one.

## Compute with the active submatrix

Let $A$ be the matrix in the file and $k$ its field. At a grade $p$ let $I_p$ list the indices of active columns and $J_p$ those of active rows. Write $A_p=A[J_p,I_p]$. The space $M_p$ is its column span, with coordinates indexed by $J_p$.

On the [real](../spec/domains/real.md) and [integer](../spec/domains/lattice.md) domains, $p\le q$ means comparison in every coordinate. In the [finite domain](../spec/domains/finite.md), it means that $p=q$ or a path leads from $p$ to $q$. On any poset the [order conditions](../spec/fringe.md#grades-and-regions) imply $I_p\subseteq I_q$ and $J_q\subseteq J_p$. The projection $P_{pq}:k^{J_p}\to k^{J_q}$ takes a tuple indexed by $J_p$ and keeps just the coordinates in $J_q$. It sends each column of $A_p$ to the column of $A_q$ with the same original index. Thus its restriction to $M_p$ takes values in $M_q$.

### Two columns above a parabola

In [two-columns.fringe](../examples/semialgebraic/two-columns.fringe) we use the same matrix as in the [diagonal strip with two columns](../README.md#when-two-independent-vectors-have-the-same-image). This time the lower boundary of the column region follows [a parabola](regions.md#check-the-whole-polynomial-condition) for $-1\le x\le0$. The first row stays active everywhere.

```text
region U = x >= -1 and y >= 0 and (x >= 0 or y >= x^2)
region everywhere = true
region early = 4*y < 1

columns U U
rows everywhere early

matrix dense
  1  1
  1 -1
```

At $p=(-1/4,1/16)$ we have $y=x^2$ and $4y<1$. Both columns and both rows are active. At $q=(0,1/4)$ we still have both columns, but $4y=1$ excludes the second row. Since $p\le q$, we can follow the two columns from $p$ to $q$.

![The columns span the plane over the rationals at p. The map to q deletes the second coordinate, so the two columns have the same image and span a line there.](../diagrams/two-columns.svg)

The map sends $(a,b)$ to $a$. The columns $(1,1)$ and $(1,-1)$ have the same image $1$ at $q$.

### Which columns contribute to the dimension?

Compare the active matrix $[1,1]$ at $q$ with $[0,1]$ at $t=1$ in the [replacement example](#does-a-vector-persist-from-0-to-1). Each has two active columns and rank one. Which column accounts for that rank? Read the columns in file order.

| Question | Test |
| --- | --- |
| Is the column active? | Its region contains the grade. |
| Does it give a nonzero vector? | At least one of its entries in the active rows is nonzero in the field. |
| Does it increase the dimension of the span so far? | Its vector lies outside the span of the preceding active columns. |

In $[0,1]$ the first column gives zero, so only the second increases the dimension. In $[1,1]$ the first already spans the space. The second repeats the same nonzero vector.

The coefficients $(1,0)$ and $(0,1)$ both give $1$ at $q$. In general, two lists of coefficients $u$ and $v$ represent the same vector at $q$ precisely when $A_qu=A_qv$.

### What changes with the field?

At $p$ both rows of the parabola example are active. Over $\mathbb Q$ the determinant is $-2$, so the two columns form a basis. Change just `field Q` to `field Fp 2`, as in [two-columns-f2.fringe](../examples/algebra/two-columns-f2.fringe). Now $-1=1$, so both columns already equal $(1,1)$ at $p$. The space has dimension one at both $p$ and $q$, and the map sends the basis vector $(1,1)$ to $1$.

## How do we write the map in a chosen basis?

Return to $\mathbb Q$. Use the two columns of $A_p$ as an ordered basis at $p$ and the vector $1$ as a basis at $q$. In the basis at $p$, the coefficients $(u,v)$ represent the vector

```math
u(1,1)+v(1,-1)=(u+v,u-v).
```

The projection keeps the first coordinate, $u+v$. In these bases the map therefore has matrix $[1,1]$. For instance, the coefficients $(1,-1)$ represent the vector $(0,2)$ in row coordinates, which maps to zero.

For arbitrary bases, put the basis vectors of $M_p$ and $M_q$ into the columns of $B_p$ and $B_q$ in their respective row coordinates. To find the matrix $T$ of the structure map, solve

```math
B_q T=P_{pq} B_p.
```

Each column on the right belongs to $M_q$ and hence has unique coordinates in the basis $B_q$. Those coordinates form the corresponding column of $T$. If we need only the rank, the projected columns of $A_p$ span the image of the map, so its rank is the rank of $A[J_q,I_p]$ over $k$.

[All guides](../README.md#guides-and-specifications) · [Example collection](../examples/README.md)
