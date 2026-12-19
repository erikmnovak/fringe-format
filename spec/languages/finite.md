# Finite region language

In the [finite grading domain](../domains/finite.md), `up(b)` contains `b` and everything above it. Which vertices these are depends on the order in the preamble. In [branches.fringe](../../examples/finite/branches.fringe) we can go from `b` to `c` and from there to `d` or `e`. Thus `up(b)` contains exactly `b`, `c`, `d` and `e`.

The **[language grammar (EBNF)](finite.ebnf)** supplies `named_set` and `indexed_set` to the [finite domain grammar](../domains/finite.ebnf). The vertex declaration determines which rule applies. Both describe regions by the same operations.

## 1. Mathematical scope

Every upset in a finite poset is the upward closure of its minimal vertices. Indeed, starting at any vertex of the upset and descending within it must eventually reach a minimal vertex. Conversely, upward closure keeps everything above that vertex in the upset. The dual argument gives every downset from its maximal vertices. Thus `up` and `down` suffice for all column and row regions, including regions with several [incomparable generators](../../examples/finite/diamond.fringe).

## 2. Syntax

Write a single expression after `=` in each `region` record. The alternatives are `true`, `false`, `up(…)` and `down(…)`. Separate [vertex names or indices](../domains/finite.md#vertex-names-and-indices) with commas inside the parentheses. Each argument must denote a declared vertex, even in [unused definitions](../../conformance/finite-invalid/generator-too-large.fringe). Spaces and tabs may separate tokens. Open parentheses allow a definition to [continue onto another line](../fringe.md#numbers-lines-and-comments).

| Vertex declaration | Column region | Row region |
| --- | --- | --- |
| [`vertices a b c d e`](../../examples/finite/branches.fringe) | `region V = up(b)` | `region D = down(d)` |
| [`vertices 5`](../../examples/finite/branches-indexed.fringe) | `region V = up(4)` | `region D = down(2)` |

Region names follow the same rules in both forms. In the [antichain example](../../examples/finite/antichain.fringe), `region up = up(up, down)` defines a region named `up`. The word `up` immediately before the parentheses is an operation. Both arguments are vertex names. With `vertices 2` we could write `region up = up(1, 2)`. We would still write `up` in the column list.

## 3. Mathematical meaning

Let $S$ be the set of arguments. For each vertex $p$, use the [order given by paths](../domains/finite.md#2-the-order-on-the-vertices) to test membership.

| Expression | Vertices in the region |
| --- | --- |
| `up(a,b)` | All $p$ with $s\le p$ for some $s\in S$. Here $S$ consists of `a` and `b`. |
| `down(d,e)` | All $p$ with $p\le s$ for some $s\in S$. Here $S$ consists of `d` and `e`. |
| `true` | All vertices |
| `false` | No vertices |

Both closures include the listed vertices. The lists may have any length, including zero. Both `up()` and `down()` are empty. Repeating or reordering arguments leaves the set unchanged. In [branches.fringe](../../examples/finite/branches.fringe), `up(b,c,b)` and `up(b)` agree because $b\le c$. Each occurrence of a name in `columns` or `rows` specifies a separate matrix position.

In [diamond.fringe](../../examples/finite/diamond.fringe) the vertices `left` and `right` are incomparable. The expression `up(left, right)` describes one region. It contains both middle vertices and their common successor `t`. A column assigned to that region occurs [once at `t`](../../guide/finite.md#two-paths-with-the-same-endpoints), even though both arguments reach it.

## 4. Validity and overlap

The [three validity conditions](../fringe.md#4-validity-conditions) apply to the sets the expressions denote. To check a column, verify for every listed pair that membership of the lower vertex implies membership of the upper vertex. For a row, check the reverse implication. The implications then hold along every path.

In [isolated.fringe](../../examples/finite/isolated.fringe), `down(q)` contains exactly `p` and `q`. The only comparison between distinct vertices is $p<q$, so this set is also an upset. It can label both a row and a column. In [not-up.fringe](../../conformance/finite-invalid/not-up.fringe), `down(b)` contains `b` but omits the larger vertex `c`, so it cannot label a column.

For every nonzero entry, some vertex must belong to both its column region and its row region. If the column is generated upward by $S$ and the row downward by $T$, then

```math
(\uparrow S)\cap(\downarrow T)\ne\varnothing
\quad\Longleftrightarrow\quad
\text{some }s\in S,\ t\in T\text{ satisfy }s\le t.
```

A common vertex $p$ gives $s\le p\le t$. Conversely, when $s\le t$, the vertex $s$ lies in both regions. This includes $s=t$. With no vertices, every region is empty and all entries must be zero.

[Specification overview](../README.md) · [Finite grading domain](../domains/finite.md) · [Finite examples](../../examples/README.md#finite-posets)
