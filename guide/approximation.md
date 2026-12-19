# A certified piecewise linear approximation

Take the single curved birth in [parabola.fringe](../examples/semialgebraic/parabola.fringe). Replace the arc by its chords through $(-1,1)$, $(-1/2,1/4)$ and $(0,0)$. The new presentation is [chords.fringe](../examples/comparison/chords.fringe). Both use the whole plane as their only row and the scalar 1. We will prove that their diagonal interleaving distance is exactly $1/24$.

![The chords lie above the parabola. At x equals minus one quarter the vertical gap is one sixteenth. A diagonal translation of one twenty-fourth in each coordinate reaches the chord.](../diagrams/chords.svg)

## How to verify the claim

Run these commands at the repository root with [Z3 available](../reference/README.md).

```sh
python3 -m reference claim examples/comparison/claim.json examples/semialgebraic/parabola.fringe examples/comparison/chords.fringe
python3 -m reference compare examples/semialgebraic/parabola.fringe examples/comparison/chords.fringe 1/25
```

The first command reports `true`. The second reports `false` and exits with status 1. Each checks a sufficient condition. A failure by itself does not prove that the distance exceeds the requested shift. The lower bound below supplies the extra argument for this pair.

## Why matching regions suffices

The argument below only uses orders, inclusions and the common matrix. It also applies across region languages. The current [reference verifier](../reference/README.md#supported-languages) checks this criterion for pairs of PolynomialQQ documents. A comparison involving restricted analytic functions needs separate evidence for the inclusions.

Let $M$ and $N$ have the same parameter order, field, shape and matrix. Match their columns and rows by position. Write $U_i,D_j$ for the column and row regions of $M$, and $V_i,E_j$ for those of $N$. For $\varepsilon\ge0$ put $e=\varepsilon\mathbf{1}$. Translating $S$ by $e$ gives the set of $p+e$ for $p\in S$.

Check these inclusions for every column and row.

$$
U_i+e\subseteq V_i,\quad V_i+e\subseteq U_i,
\qquad
D_j-e\subseteq E_j,\quad E_j-e\subseteq D_j.
$$

If column $i$ is active at $p$ in $M$, it is active at $p+e$ in $N$. If row $j$ is active at $p+e$ in $N$, the last inclusion puts it at $p$ in $M$. Projection onto those target rows sends each source column to its counterpart since the entries agree. This defines a linear map $M_p\to N_{p+e}$.

All these projections commute with the structure maps. Reverse the roles to get $N_p\to M_{p+e}$. Composing the two projections in either order gives the corresponding structure map from $p$ to $p+2e$. These are precisely the conditions for an $\varepsilon$-interleaving.

## Why the bound is sharp here

Write $U$ for the curved upset and $V$ for the chord upset. The latter is given by

$$
x\ge-1,\qquad y\ge0,\qquad x+2y\ge0,\qquad 3x+2y+1\ge0.
$$

Convexity of the parabola puts both chords on or above the arc. Hence $V\subseteq U$ and $V+e\subseteq U$. On $U$, the minimum of $x+2y$ is $-1/8$ at $(-1/4,1/16)$. The minimum of $3x+2y+1$ is also $-1/8$, at $(-3/4,9/16)$. To see this, substitute $y=x^2$ on $[-1,0]$ and complete the squares. On the remaining part $x,y\ge0$ both expressions are nonnegative.

Translation adds $3\varepsilon$ and $5\varepsilon$, respectively. Both inequalities hold after a shift of $1/24$. The row conditions hold automatically. This proves the upper bound.

Now fix $p=(-1/4,1/16)$. For any smaller nonnegative shift, $x+2y$ is still negative at $p+e$, so $N_{p+e}=0$. An interleaving would factor the identity from $M_p$ to $M_{p+2e}$ through that zero space. This is impossible, proving the lower bound.

The largest **vertical** interpolation error is $1/16$, the square of half the chord width. A diagonal shift also moves to the right. The two errors measure different things.

## Recording the comparison

[claim.json](../examples/comparison/claim.json) is an optional companion. It is a statement to verify. It adds no syntax to Fringe 1. The checker takes both paths from the caller, never from the record.

| Required field | Meaning in this comparison convention |
| --- | --- |
| `kind`, `version` | `"FringeComparison"` and integer `1` |
| `source_sha256`, `target_sha256` | Lowercase hexadecimal SHA-256 of the exact file bytes in that order |
| `scope`, `shift` | `"global"` for the full real space, `"diagonal"` for equal translation in all coordinates |
| `epsilon` | Nonnegative rational in a string, using the Fringe rational scalar syntax |
| `rule` | `"matched_regions"` for the four families of inclusions above |

Use exactly these keys once each. Reformatting either file changes its digest. An identical digest binds the claim to the intended bytes. Mathematical verification still requires the inclusions and valid input presentations.

## A general construction on a closed box

Let $B$ be a product of closed intervals divided into steps of length $h>0$, with both endpoints included. Let $G$ be its product grid. Use rational endpoints and step for PL output in Fringe 1. Restrict the original module to $B$ and extend by zero elsewhere. This is a module since $B$ is order convex.

Write upward and downward arrows for closure in the product order. Use four regions per matched pair of column or row positions as appropriate.

$$
A_i=\uparrow(U_i\cap B),\quad V_i=\uparrow(U_i\cap G),
\qquad
C_j=\downarrow(D_j\cap B),\quad E_j=\downarrow(D_j\cap G).
$$

With the original matrix, $A_i,C_j$ give the clipped module. On the box their memberships agree with the original regions. Outside, a coordinate is either too small for any column or too large for any row. The regions $V_i,E_j$ form a PL approximation by finite unions of orthants.

For $p\in A_i$, choose $z\le p$ in $U_i\cap B$. Round $z$ upward to a grid point. This point remains in $U_i$ and lies below $p+h\mathbf{1}$. Thus $A_i+h\mathbf{1}\subseteq V_i$. The reverse shifted inclusion follows from $V_i\subseteq A_i$ and upward closure. Rounding down proves the row inclusions. The bound is $h$ for the **clipped module**. It gives no guarantee for the original module outside $B$.

In this argument a matrix entry whose overlap becomes empty can be retained formally since it acts as zero everywhere on that side. Set it to zero before writing a valid file. If this produces different matrices, the simple `compare` command no longer applies directly. A verifier would need evidence for the common matrix used in the proof.

In [clipped.fringe](../examples/comparison/clipped.fringe) the box is $[-1,1]\times[0,2]$. At spacing $1/2$ its 25 sites give three minimal active points, $(-1,1)$, $(-1/2,1/2)$ and $(0,0)$. Their upward closures give [grid.fringe](../examples/comparison/grid.fringe). The row stays unchanged.

```sh
python3 -m reference compare examples/comparison/clipped.fringe examples/comparison/grid.fringe 1/2
```
