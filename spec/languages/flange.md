# Flange region language

In [strip.fringe](../../examples/lattice/strip.fringe), `flat(0, *)` makes the column active when $x\ge0$ and `injective(2, *)` makes the row active when $x\le2$. The second coordinate is free in both regions. At any integer height the entry 1 therefore occurs at exactly three horizontal positions, $0$, $1$ and $2$.

The **[Flange grammar (EBNF)](flange.ebnf)** supplies `flange_set` to the [integer lattice grammar](../domains/lattice.ebnf). The header `fringe lattice` selects this language.

## 1. Mathematical scope

A **flange presentation** expresses a module as the image of a map from a flat module to an injective module. A file lists finitely many summands on each side. Each column specifies one indecomposable flat by its support, and each row specifies one indecomposable injective by its support. These supports are upsets and downsets, respectively, so the [Fringe core](../fringe.md#the-fringe-presentation) gives the spaces and maps.

In Ezra Miller’s [*Homological algebra of modules over posets*](https://arxiv.org/abs/2008.00063) (version 2), [Definitions 5.12 and 5.14](https://arxiv.org/pdf/2008.00063#page=34) describe the presentation and its matrix. The file uses the [matrix orientation](../fringe.md#matrix-orientation) in the text of Definition 5.14. To copy the displayed array, which puts the flats down the left, transpose it. The scalar from flat $i$ to injective $j$ goes in row $j$, column $i$.

## 2. Syntax

After `region` *name* `=`, write a single expression, either `flat(…)` or `injective(…)`. Give exactly one argument per parameter in the [declared order](../domains/lattice.md#3-coordinates-and-bounds), even in an [unused definition](../../conformance/lattice-invalid/unused-arity.fringe). Separate arguments with commas. The parameters determine positions. Their [names cannot stand for bounds](../../conformance/lattice-invalid/variable.fringe).

- An integer gives an inclusive bound. Write decimal digits with an optional leading `+` or `-`. Leading zeros are allowed. The sign must touch the digits.
- A star `*` leaves that coordinate **free**. It can take any integer value, independently of the others.

Spaces and tabs may separate tokens. A definition can [continue onto another line](../fringe.md#numbers-lines-and-comments) while the parentheses are open. The words `flat` and `injective` identify operations in the expression. They are also legal names. For instance, [constant.fringe](../../examples/lattice/constant.fringe) uses `region flat = flat(*, *)`.

## 3. Mathematical meaning

To decide whether $p=(p_1,\ldots,p_n)$ belongs to a region, check every position that contains an integer. All the bounds must hold.

| Expression | Membership test | Example with `parameters x y` |
| --- | --- | --- |
| `flat(…)` | Each integer $a_i$ requires $p_i\ge a_i$. | `flat(-1, 2)` means $x\ge-1$ and $y\ge2$. |
| `injective(…)` | Each integer $b_i$ requires $p_i\le b_i$. | `injective(*, 2)` means $y\le2$. |

Let $\tau$ be the set of positions marked `*` and write $\mathbb Z^\tau$ for the integer vectors that vanish outside those positions. Form the vector $a$ of lower bounds or $b$ of upper bounds by filling the free positions with zeros. With $\mathbb N=\lbrace 0,1,\ldots\rbrace$ the supports are

```math
U=a+\mathbb Z^\tau+\mathbb N^n,
\qquad
D=b+\mathbb Z^\tau-\mathbb N^n.
```

Each expression has its own choice of $\tau$. Adding $\mathbb Z^\tau$ allows every integer in each free position. Elsewhere, adding nonnegative integers to $a_i$ gives all values at or above the lower bound. Subtracting them from $b_i$ gives all values at or below the upper bound. Conversely, write a star in each free position and the corresponding translation in every other position to recover the expression.

## 4. Validity and overlap

Increasing coordinates preserves every lower bound, so a flat gives an upset. Decreasing coordinates preserves every upper bound, so an injective gives a downset. A bound in even one position prevents the opposite use. For example, [`injective(2, *)` cannot label a column](../../conformance/lattice-invalid/not-up.fringe) because it contains $(2,0)$ and omits $(3,0)$. With every coordinate free, both expressions denote the whole lattice and either can label a column, a row or both.

For a column with lower bounds $a_i$ and a row with upper bounds $b_i$, compare only the coordinates bounded by **both**. The regions overlap exactly when $a_i\le b_i$ in every such coordinate.

Indeed, a common grade has to satisfy both bounds. Conversely, choose the lower bound wherever there is one. In each remaining position choose the upper bound if present and zero otherwise. This gives a common grade, including when a lower and upper bound coincide.

[Lemma 5.15](https://arxiv.org/pdf/2008.00063#page=34) gives one scalar for a map between the two summands when their supports overlap. With no overlap the only map is zero.

In [replacement.fringe](../../examples/lattice/replacement.fringe), `flat(-2, *, 3)` and `injective(*, 1, 3)` share just one bounded coordinate. Its value must be 3, and $(-2,1,3)$ lies in both regions. Changing the upper bound to 2 makes the intersection empty. The [nonzero entry then makes the file invalid](../../conformance/lattice-invalid/empty-overlap.fringe). A zero entry imposes no overlap condition.

[Specification overview](../README.md) · [Integer lattice](../domains/lattice.md) · [Worked examples](../../guide/flange.md) · [Lattice examples](../../examples/README.md#integer-lattices)
