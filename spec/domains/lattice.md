# Integer lattice grading domain

With the header `fringe lattice`, the record `parameters x y` declares all of $\mathbb Z^2$. The grades include $(-3,0)$ and $(2,1000)$. The point $(1/2,0)$ is outside the domain. A [free coordinate](../languages/flange.md#2-syntax) can take any integer value.

The **[domain grammar (EBNF)](lattice.ebnf)** supplies `grades_and_regions` to the [core grammar](../fringe.ebnf). The [Flange language](../languages/flange.md) supplies `flange_set`.

## 1. Records

Here is the preamble of [strip.fringe](../../examples/lattice/strip.fringe).

```text
fringe lattice
field Q
parameters x y
```

Read the following [logical records](../fringe.md#numbers-lines-and-comments) in order.

| Record | Meaning |
| --- | --- |
| `fringe lattice` | Write both words in the first record. |
| `field Q` or `field Fp` *p* | Choose the rationals or the prime field of order $p$ for the matrix. |
| `parameters` *name …* | Give a [list](../fringe.md#lists-of-names) of one or more distinct [parameter names](../fringe.md#names-and-keywords) in coordinate order. |

The header selects Flange for every region definition. A [`requires` record](../../conformance/lattice-invalid/requirement.fringe) is invalid. After the parameters, write the region definitions, if any, then the [assignments and matrix](../fringe.md#records).

## 2. The order on grades

For $n$ parameters a grade is an ordered tuple of $n$ integers. Two grades are equal when all corresponding coordinates agree. In the **product order**, $p\le q$ means $p_i\le q_i$ for every $i$. Reflexivity and transitivity hold in each coordinate, and inequalities in both directions force equality in every coordinate.

For example, $(0,-1)\le(2,1)$, so the module has a map between these grades. The grades $(0,1)$ and $(2,-1)$ are incomparable. In either direction one coordinate would have to decrease.

The field declaration leaves these comparisons unchanged. Even with `field Fp 5`, the grades $-1$ and $4$ on the integer line are distinct and $-1<4$.

## 3. Coordinates and bounds

In each [Flange expression](../languages/flange.md#3-mathematical-meaning), position $i$ refers to parameter $i$. With `parameters x y` the expression `flat(0, *)` requires $x\ge0$ and leaves $y$ free. Its region contains $(0,-1)$. Replacing the expression by `flat(*, 0)` would exclude that grade because it requires $y\ge0$.

In [two-projections-multiline.fringe](../../examples/lattice/two-projections-multiline.fringe), `x` and `y` occur on separate lines inside the same parameter list. The second argument of `injective(*, 0)` still bounds `y`. Use whitespace between parameter names and a comma between the two arguments of `injective`.

The bounds include their endpoints. On the integer line the condition $t<2$ is equivalent to $t\le1$, so the row of [interval.fringe](../../examples/lattice/interval.fringe) uses `injective(1)`. See [how the same interval restricts to the lattice](../../guide/flange.md#why-declare-the-lattice).

## 4. Interchange

To write the [same presentation](../fringe.md#7-interchange-and-conformance), preserve the lattice header and the parameter names in order. Keep every named region, including those the matrix does not use. For instance, `flat(-02, *, +3)` and `flat(-2, *, 3)` specify the same subset of $\mathbb Z^3$. Replacing the star by `0` imposes a lower bound on the second coordinate and changes the set.

[Specification overview](../README.md) · [Flange](../languages/flange.md) · [Worked examples](../../guide/flange.md) · [Lattice examples](../../examples/README.md#integer-lattices)
