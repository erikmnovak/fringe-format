# From a picture to a file

In two parameters a grade is a point $(x,y)$. Increasing the grade means moving right, up, or both. Two points can be incomparable. For instance $(0,1)$ and $(1,0)$ lie in opposite directions along the two axes.

Start with a single column, a single row and entry 1. The column exists on an **upset** $U$. From any point in it you must be able to move up and right and stay in it. The row exists on a **downset** $D$. From any point in it you must be able to move down and left and stay in it. The module has dimension one precisely on their overlap.

![Three supports. A staircase cut off by a square, a diagonal strip with its upper edge excluded, and a region between a hyperbola and a line.](../diagrams/regions.svg)

| File | Column becomes available when | Row remains available while |
| --- | --- | --- |
| [staircase.fringe](../examples/pl/staircase.fringe) | `(x >= 0 and y >= 1) or (x >= 1 and y >= 0)` | `x < 3 and y < 3` |
| [diagonal.fringe](../examples/pl/diagonal.fringe) | `x + y >= 0` | `x + y < 2` |
| [hyperbola.fringe](../examples/semialgebraic/hyperbola.fringe) | `x > 0 and y > 0 and x*y >= 1` | `x + y <= 4` |

A solid edge belongs to the support. A dashed edge is excluded. A plot shows only a window. Neither the file nor the module ends at a plot border.

## Start with linear inequalities

An inequality $a x+b y\ge c$ with $a,b\ge0$ defines an upset. Reversing it gives a downset. Strict inequalities work too. Intersections and unions preserve upward closure, and likewise for downward closure. This gives a convenient way to build staircases. A column for a union supplies **one** column even where several clauses hold. Giving each clause its own column can change the module.

The diagonal strip has infinitely many minimal points along $x+y=0$. One affine inequality names that whole frontier. To keep only the frontier, change the row to `x + y <= 0`, as in [line.fringe](../examples/pl/line.fringe). The resulting support has no interior. Testing only points off the line would miss the entire module.

For a box, put all lower bounds in the column and all upper bounds in the row. The [three parameter example](../examples/pl/box3.fringe) includes the face $x=1$ and excludes the face $y=2$. The scalar $-3/5$ is nonzero, so the overlap still has dimension one.

## Check the whole polynomial condition

The inequality `x*y >= 1` holds at $(-1,-1)$ and fails at $(0,0)$. The positive quadrant in the hyperbola file removes this obstruction. Multiplication by a positive number preserves order, so increasing either positive coordinate preserves the inequality.

A similar issue occurs with `y >= x^2`. It contains $(0,0)$ and omits $(1,0)$. To follow the curve only where it decreases, use the region from [parabola.fringe](../examples/semialgebraic/parabola.fringe).

```text
region U = x >= -1 and y >= 0 and (
    x >= 0 or
    y >= x^2
)
```

On $[-1,0]$ the lower boundary is $x^2$. To its right the boundary continues horizontally at zero. There are no points to the left of $-1$. Increasing either coordinate therefore keeps a point in $U$.

The parameters range over the reals even when the matrix uses `field Fp 2`. In [irrational.fringe](../examples/semialgebraic/irrational.fringe) the column starts at $\sqrt{2}$ and the row ends there, both inclusive. All rational queries return dimension zero. A verifier must still find the overlap.

## Decide when a coefficient should be shared

In [split-overlap.fringe](../examples/pl/split-overlap.fringe) the column is the union of the two quadrants above $(0,2)$ and $(2,0)$. Intersecting it with $x+y\le3$ leaves two disjoint triangles. The single entry 7 acts on both. A fringe entry has one value on its entire overlap, even across disconnected pieces.

For multiple columns and rows, the image may have smaller dimension than either active list. Continue with [spaces and maps](maps.md).

## Beyond polynomials

The order tests above apply to any region language. [A birth along an exponential arc](subanalytic.md) uses a local real variable to describe an entire continuum of possible birth grades. The witness for a smaller grade also works at a larger one. This proves upward closure directly.
