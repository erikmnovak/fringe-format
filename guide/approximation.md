# A certified piecewise linear approximation

What is the distance between the modules before and after we replace a parabolic arc by two line segments? In [parabola.fringe](../examples/semialgebraic/parabola.fringe) the column region $U$ consists of points $(x,y)$ with $-1\le x\le0$ and $y\ge x^2$, together with the quadrant $x,y\ge0$. In [chords.fringe](../examples/comparison/chords.fringe) the region $V$ replaces the curved boundary by the chords through $(-1,1)$, $(-1/2,1/4)$ and $(0,0)$.

The files use `columns U` and `columns V`, respectively. We chose different [region names](../spec/fringe-1.md#names-and-keywords) to keep track of the two sets. The comparison matches columns by position, so it would give the same result if both files called their column region `U`.

Both files have matrix $[1]$ over $\mathbb Q$ and one row whose region is the entire plane. Each grade $p=(x,y)$ in $U$ gives the first module $M$ the space $M_p=\mathbb Q$, since the column of $[1]$ spans $\mathbb Q$. Outside $U$ no column is active, so $M_p=0$. The second module $N$ follows the same rule on $V$. For $p\le q$ coordinatewise, write $M(p\le q)$ for the structure map from $M_p$ to $M_q$, and likewise for $N$. Within either region these maps are identities.

![The chords lie above the parabola. At x equals minus one quarter the vertical gap is one sixteenth. A diagonal translation of one twenty-fourth in each coordinate reaches the chord.](../diagrams/chords.svg)

## What a shift must preserve

In the left panel the chords lie above the parabola. At $p=(-1/4,1/16)$ we can reach the chord by moving straight up by $1/16$, or by moving right and up by $1/24$ each, as in the right panel. What makes $1/24$ the correct distance for the entire modules?

For $\varepsilon\ge0$, let $e=(\varepsilon,\ldots,\varepsilon)$ have one entry per parameter. An **interleaving** of size $\varepsilon$ consists of linear maps $f_p:M_p\to N_{p+e}$ and $g_p:N_p\to M_{p+e}$ for every grade $p$, subject to two conditions.

1. The maps commute with structure maps. For $p\le q$, going from $M_p$ to $M_q$ and then applying $f_q$ must agree with applying $f_p$ and then going from $N_{p+e}$ to $N_{q+e}$. The same condition holds for $g$ with $M,N$ exchanged.
2. Going to the other module and back must give the original structure map over the double shift, so $g_{p+e}f_p=M(p\le p+2e)$ and $f_{p+e}g_p=N(p\le p+2e)$.

The **diagonal interleaving distance** is the infimum of the $\varepsilon$ for which an interleaving exists, or infinity if there is none.

## Why matching regions suffices

Consider any two [fringe presentations](../spec/fringe-1.md#1-mathematical-meaning) on the same ordered parameter space with the same field and matrix. Match the columns by position and do the same for the rows. Write $U_i,D_j$ for the column and row regions of $M$, and $V_i,E_j$ for those of $N$. Write $S+e$ for the set of $p+e$ with $p\in S$, and likewise for $S-e$.

Check these inclusions for every column and row.

```math
U_i+e\subseteq V_i,\quad V_i+e\subseteq U_i,
\qquad
D_j-e\subseteq E_j,\quad E_j-e\subseteq D_j.
```

Suppose column $i$ is active at $p$ in $M$, meaning $p\in U_i$. The first inclusion makes it active at $p+e$ in $N$. If row $j$ is active at $p+e$ in $N$, the last inclusion puts $p$ in $D_j$. We can therefore project onto the target row coordinates. Since the matrix entries agree, this sends each source column to its counterpart and hence sends their span $M_p$ into $N_{p+e}$. Use this projection for $f_p$.

The other two inclusions give $g_p$ in the same way. In each of the two conditions above, both routes start with the same vector and keep exactly the coordinates indexed by the final rows. This proves the interleaving.

## Why the bound is sharp here

The four inequalities defining the region $V$ in the file are

```math
x\ge-1,\qquad y\ge0,\qquad x+2y\ge0,\qquad 3x+2y+1\ge0.
```

Convexity of the parabola puts both chords on or above the arc. Hence $V\subseteq U$ and $V+e\subseteq U$. On $U$, the minimum of $x+2y$ is $-1/8$ at $(-1/4,1/16)$. The minimum of $3x+2y+1$ is also $-1/8$, at $(-3/4,9/16)$. To see this, substitute $y=x^2$ on $[-1,0]$ and complete the squares. On the remaining part $x,y\ge0$ both expressions are nonnegative.

Translation adds $3\varepsilon$ and $5\varepsilon$, respectively. The constraint $x+2y\ge0$ therefore requires $\varepsilon\ge1/24$, while $3x+2y+1\ge0$ requires $\varepsilon\ge1/40$. At $1/24$ both hold, and the two row regions are the whole plane. This proves the upper bound.

For the lower bound, take the vector $1\in M_p$ at $p=(-1/4,1/16)$. At a shift of $1/25$, the value of $x+2y$ at $p+e$ is $-1/8+3/25=-1/200$. In fact it is negative for every $0\le\varepsilon<1/24$. Thus $N_{p+e}=0$, while $M(p\le p+2e)$ sends 1 to 1. Any composite through $N_{p+e}$ sends 1 to zero, contradicting the second condition. The distance is therefore exactly $1/24$.

On an interval $[a,b]$ the chord lies $(x-a)(b-x)$ above $x^2$. Both intervals have width $1/2$, so the largest vertical gap is $1/16$ at each midpoint. A diagonal shift also moves right, where the chord is lower.

## Recording the comparison

[claim.json](../examples/comparison/claim.json) records the comparison of [parabola.fringe](../examples/semialgebraic/parabola.fringe) with [chords.fringe](../examples/comparison/chords.fringe) at $1/24$. The source and target appear in that order.

| Required field | Meaning in this comparison convention |
| --- | --- |
| `kind`, `version` | `"FringeComparison"` and integer `1` |
| `source_sha256`, `target_sha256` | Lowercase hexadecimal SHA-256 of the exact file bytes in that order |
| `scope`, `shift` | `"global"` for the full real space, `"diagonal"` for equal translation in all coordinates |
| `epsilon` | Nonnegative rational in a string, using the Fringe rational scalar syntax |
| `rule` | `"matched_regions"` for the four families of inclusions above |

Use each key exactly once and omit all other keys. To verify the comparison, match the digests to the two files, verify both presentations and check the four families of inclusions. Recompute the digests after changing the file bytes.

## A general construction on a closed box

For a general presentation, choose a bounded box $B$ that is a product of closed intervals. Divide each interval into steps of length $h>0$ and let $G$ be the product grid including the endpoints. Use rational endpoints and step size to write the resulting piecewise linear (PL) regions in PolynomialQQ. We approximate the module restricted to $B$, with zero spaces outside $B$ and zero maps whenever an endpoint is outside. The composition law holds because every grade between two grades in $B$ also belongs to $B$.

Write $\uparrow S$ for the grades at or above some point of $S$ in the product order, and $\downarrow S$ for those at or below some point of $S$. Apply these operations to the original column regions $U_i$ and row regions $D_j$ after intersecting each with the box or the grid.

```math
A_i=\uparrow(U_i\cap B),\quad V_i=\uparrow(U_i\cap G),
\qquad
C_j=\downarrow(D_j\cap B),\quad E_j=\downarrow(D_j\cap G).
```

With the original matrix, $A_i,C_j$ give the clipped module. On the box their memberships agree with the original regions. Outside, a coordinate is either too small for any column or too large for any row. The regions $V_i,E_j$ form a PL approximation by finite unions of orthants.

Let $\mathbf{1}$ denote the vector of ones. For $p\in A_i$, choose $z\le p$ in $U_i\cap B$. Round $z$ upward to a grid point. This point remains in $U_i$ and lies at or below $p+h\mathbf{1}$. Thus $A_i+h\mathbf{1}\subseteq V_i$. The reverse shifted inclusion follows from $V_i\subseteq A_i$ and upward closure. Rounding a point of $D_j\cap B$ down gives $C_j-h\mathbf{1}\subseteq E_j$, and $E_j\subseteq C_j$ gives $E_j-h\mathbf{1}\subseteq C_j$. The diagonal interleaving distance between the clipped module and its grid approximation is therefore at most $h$. Both modules vanish outside $B$.

The proof uses the same matrix throughout. An entry whose regions no longer intersect occurs in no active submatrix, so setting it to zero has no effect on any space or map. The file format requires this zero when writing either presentation. If the two files consequently have different matrices, the argument above still proves the bound using the original matrix and the proofs of empty intersection. The `matched_regions` rule for files requires identical matrices.

In [clipped.fringe](../examples/comparison/clipped.fringe) the box is $[-1,1]\times[0,2]$. At spacing $1/2$ the grid has 25 points. The minimal elements of $U\cap G$ are $(-1,1)$, $(-1/2,1/2)$ and $(0,0)$. Their upward closures give [grid.fringe](../examples/comparison/grid.fringe). The row region in both files is `x <= 1 and y <= 2`.
