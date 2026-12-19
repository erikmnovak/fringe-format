# From a picture to a file

In the [real grading domain](../spec/domains/real.md) with two parameters, a **grade** is a point $(x,y)$ in the plane. We have $(x,y)\le(u,v)$ if $x\le u$ and $y\le v$. For instance, $(0,1)$ and $(1,0)$ are incomparable because each has a larger value in one coordinate. A persistence module has no prescribed map between these two grades.

The **support** of a module $M$ is the set of grades $p$ for which $M_p$ is nonzero. With the matrix $[1]$, we can draw the support directly from the two regions in the file.

- The column region $U$ is an **upset**. Increasing either coordinate of any point in $U$ keeps it in $U$.
- The row region $D$ is a **downset**. Decreasing either coordinate of any point in $D$ keeps it in $D$.

At $p\in U\cap D$ the matrix $[1]$ maps the coefficient field onto itself. Elsewhere either the column or the row is missing, so the [column span](../README.md#the-vector-space-at-a-grade) is zero. Thus $U\cap D$ is exactly the support. The structure map between any two comparable grades in this intersection is the identity.

![Three supports. A staircase cut off by a square, a diagonal strip with its upper edge excluded, and a region between a hyperbola and a line.](../diagrams/regions.svg)

We use $U$ and $D$ for the two regions in all three pictures. In a file you can [choose their names](../spec/fringe.md#names-and-keywords). The staircase file calls them `stair` and `cap`. The lines `columns stair` and `rows cap` assign them to the column and row.

| File | Column region $U$ | Row region $D$ |
| --- | --- | --- |
| [staircase.fringe](../examples/pl/staircase.fringe) | `region stair = (x >= 0 and y >= 1) or (x >= 1 and y >= 0)` | `region cap = x < 3 and y < 3` |
| [diagonal.fringe](../examples/pl/diagonal.fringe) | `region born = x + y >= 0` | `region alive = x + y < 2` |
| [hyperbola.fringe](../examples/semialgebraic/hyperbola.fringe) | `region U = x > 0 and y > 0 and x*y >= 1` | `region D = x + y <= 4` |

In each panel the horizontal coordinate is $x$ and the vertical coordinate is $y$. Solid edges belong to the support and dashed edges are excluded. The diagonal strip continues in both directions beyond the picture. A **minimal grade** of a set has no distinct grade of that set below it in the product order. The staircase has two, $(0,1)$ and $(1,0)$.

## Start with linear inequalities

An inequality $a x+b y\ge c$ with $a,b\ge0$ defines an upset. Reversing it gives a downset. Strict inequalities work too. Intersections and unions preserve upward closure, and likewise for downward closure. In the staircase example both clauses hold at $(1,1)$. Their union still gives a single column there. Writing a column for each clause gives two active columns there. If both entries are 1 in the same row, their span still has dimension one.

The [diagonal strip](../README.md#from-one-parameter-to-two) has infinitely many minimal grades along $x+y=0$. The inequality `x + y >= 0` gives a column at all of them. To keep only the frontier, change the row to `x + y <= 0`, as in [line.fringe](../examples/pl/line.fringe). The resulting support has no interior. Testing only points off the line would miss the entire module.

For a box, put all lower bounds in the column region and all upper bounds in the row region. The [box in three parameters](../examples/pl/box3.fringe) includes the face $x=1$ and excludes the face $y=2$. The scalar $-3/5$ is nonzero, so the module has dimension one at each grade in the box.

## Check the whole polynomial condition

The inequality `x*y >= 1` holds at $(-1,-1)$ and fails at $(0,0)$. In the hyperbola file, `x > 0 and y > 0` restricts the column region to the positive quadrant. Multiplication by a positive number preserves order, so increasing either positive coordinate preserves the inequality.

A similar issue occurs with `y >= x^2`. The inequality holds at $(0,0)$ and fails at $(1,0)$. To follow the curve only where it decreases, use the region from [parabola.fringe](../examples/semialgebraic/parabola.fringe).

```text
region U = x >= -1 and y >= 0 and (
    x >= 0 or
    y >= x^2
)
```

On $[-1,0]$ the lower boundary is $x^2$. To its right the boundary continues horizontally at zero. There are no points to the left of $-1$. Increasing either coordinate therefore keeps a point in $U$.

The parameters range over the reals even when the matrix uses `field Fp 2`. In [irrational.fringe](../examples/semialgebraic/irrational.fringe) the column region is $[\sqrt{2},\infty)$ and the row region is $(-\infty,\sqrt{2}]$. All rational queries return dimension zero. At $\sqrt{2}$ the dimension is one, so testing rational grades cannot decide whether the regions intersect.

## When do the regions have to overlap?

For each [nonzero entry](../spec/fringe.md#4-validity-conditions), some grade must belong to both its column region and its row region. Different entries can use different grades. A zero entry imposes no overlap condition.

In [interval.fringe](../examples/basic/interval.fringe), keep the column `born` with $t\ge0$ and change the row to `region alive = t < 0`. The column region is still an upset and the row region a downset. But no grade satisfies both inequalities, so the entry $1$ never occurs in any active matrix. This makes [the modified file](../conformance/invalid/empty-overlap.fringe) invalid. Replacing the entry by $0$ gives a valid presentation of the zero module.

## One coefficient on a disconnected overlap

In [split-overlap.fringe](../examples/pl/split-overlap.fringe) the column region is the union of the two quadrants above $(0,2)$ and $(2,0)$. Intersecting it with $x+y\le3$ leaves two disjoint triangles. At a grade in either triangle the map from the column coefficient to the row coordinate is $u\mapsto 7u$ over $\mathbb Q$. A fringe entry has one value on its entire overlap, even across disconnected pieces.

## Support with several rows and columns

For each nonzero entry, intersect its column region with its row region. The [support of the module](../spec/fringe.md#support-of-the-module) is the union of these intersections.

In [two-columns.fringe](../examples/semialgebraic/two-columns.fringe), `columns U U` assigns the [region above the parabola](#check-the-whole-polynomial-condition) to both columns. The first row is active everywhere, so each entry in that row contributes all of `U` to the support. The second row contributes only the part of `U` where $y<1/4$. The union is still `U`.

What does the second row change? Over $\mathbb Q$ the dimension is two in that part of `U` and one in the rest. In [spaces and maps](maps.md#two-columns-above-a-parabola) we follow the two independent columns as they project to the same vector.

## Beyond polynomials

The same order tests apply to every region language. In [the exponential example](subanalytic.md), the column region consists of all grades $(x,y)$ above some point $(t,e^{-t})$ with $0\le t\le1$. A value of $t$ satisfying both inequalities at one grade still satisfies them when either coordinate increases. This proves upward closure.

[Regions on a finite poset](finite.md#which-vertices-belong-to-each-region) · [All guides](../README.md#guides-and-specifications) · [Example collection](../examples/README.md)
