# Fringe on a finite poset

The header `fringe finite` declares that the grades are the vertices of a finite partially ordered set (poset). Each vertex has a name. The file gives the order by listing pairs of names. For example, the pairs `a c` and `c d` give a map from `a` to `d` as well as the maps from `a` to `c` and from `c` to `d`.

The **[finite grammar (EBNF)](finite.ebnf)** supplies the `finite` rule in the [core grammar](fringe.ebnf). It specifies how to write the order and the regions. Both headers use the same [fields, names, record boundaries and matrices](fringe.md#2-syntax) and the same [spaces and structure maps](fringe.md#3-mathematical-meaning).

## 1. Records

In [branches.fringe](../examples/finite/branches.fringe), two vertices lie below `c` and two lie above it. Part 1 declares all five vertices. Part 2 uses them to specify the regions.

```text
# 1. Preamble
fringe finite
field Q
vertices a b c d e
relations 4
  a c
  b c
  c d
  c e

# 2. Region definitions
region U = up(a)
region V = up(b)
region D = down(d)
region E = down(e)

# 3. Column and row assignments
columns U V
rows D E

# 4. Matrix entries
matrix dense
  1 1
  1 0
```

Read the following records in order. The counts refer to logical records after [removing comments and joining continued lines](fringe.md#numbers-lines-and-comments).

| Record | Meaning |
| --- | --- |
| `fringe finite` | Both words are required on the first record. |
| `field Q` or `field Fp` *p* | Use the rationals or the prime field of order $p$ for the matrix. |
| `vertices` *name …* | List every vertex once, including isolated vertices. The list can be empty. |
| `relations` *N* | Supply a nonnegative integer, followed by exactly $N$ pairs, one per record. |
| *lower* *upper* | Declare a strict comparison between two named vertices, smaller first. |
| `region` *name* `=` *set* | Define a region by one of the [four expressions](#3-regions) below. There may be zero or more definitions. |
| `columns`, then `rows` | Give the region names in matrix order, one list per record. |
| `matrix dense` or `matrix sparse` *N* | Follow the [matrix rules](fringe.md#matrices). The sparse count refers only to nonzero matrix entries. |

The finite header admits neither `parameters` nor `requires`. The [name rules](fringe.md#names-and-keywords) apply to vertices and regions. Each has its own scope. In the [antichain example](../examples/finite/antichain.fringe), `region up = up(up, down)` defines a region named `up`. The word `up` immediately before the parentheses is an operation. Both arguments are vertex names.

## 2. The order on the vertices

Each pair `a c` gives a directed edge from `a` to `c`. Both endpoints must be declared. The directed graph must be acyclic, so even a [single loop](../conformance/finite-invalid/loop.fringe) is invalid.

For vertices $p,q$, define $p\le q$ if $p=q$ or a directed path leads from $p$ to $q$. Equality supplies reflexivity, concatenating paths gives transitivity and acyclicity gives antisymmetry. If neither vertex can reach the other, the vertices are incomparable. The order in which the names appear after `vertices` has no effect on these comparisons.

A pair may appear more than once or follow from a longer path. Count each written pair once in `relations`. In the example above, adding `b e` and increasing the count to 5 leaves the order unchanged because `b c` and `c e` already imply it. A [cycle](../conformance/finite-invalid/cycle.fringe) is invalid even if its vertices have the same active columns and rows.

Use `relations 0` when all distinct vertices are incomparable. For the [empty poset](../examples/finite/empty.fringe), write `vertices` alone followed by `relations 0`. An [isolated vertex](../examples/finite/isolated.fringe) has a space and an identity map even though it occurs in no pair.

## 3. Regions

A finite region definition uses exactly one of the following expressions. Write vertex names separated by commas inside the parentheses. Every name there must denote a declared vertex, including in unused definitions. Horizontal space is optional around the commas and parentheses. Let $S$ be the set of vertices listed.

| Expression | Vertices in the region |
| --- | --- |
| `up(a,b)` | All $p$ with $s\le p$ for some $s\in S$. Here $S$ consists of `a` and `b`. |
| `down(d,e)` | All $p$ with $p\le s$ for some $s\in S$. Here $S$ consists of `d` and `e`. |
| `true` | All vertices |
| `false` | No vertices |

Both closures include the listed vertices. The lists may have any length, including zero. Both `up()` and `down()` are empty. Repeating or reordering arguments leaves the set unchanged. In the first example, `up(b,c,b)` and `up(b)` agree because $b\le c$. Each occurrence of a name in `columns` or `rows` specifies a separate matrix position.

Every upset in a finite poset is the upward closure of its minimal vertices. Indeed, starting at any vertex of the upset and descending within it must eventually reach a minimal vertex. Conversely, upward closure keeps everything above that vertex in the upset. The dual argument gives every downset from its maximal vertices. Thus these expressions suffice for all column and row regions, including regions with several [incomparable generators](../examples/finite/diamond.fringe).

## 4. Validity and overlap

The [three validity conditions](fringe.md#4-validity-conditions) apply to the sets the expressions denote. To check a column, verify for every listed pair that membership of the lower vertex implies membership of the upper vertex. For a row, check the reverse implication. The implications then hold along every path.

In [isolated.fringe](../examples/finite/isolated.fringe), `down(q)` contains exactly `p` and `q`. The only comparison between distinct vertices is $p<q$, so this set is also an upset. It can label both a row and a column. In [not-up.fringe](../conformance/finite-invalid/not-up.fringe), `down(b)` contains `b` but omits the larger vertex `c`, so it cannot label a column.

For every nonzero entry, some vertex must belong to both its column region and its row region. If the column is generated upward by $S$ and the row downward by $T$, then

```math
(\uparrow S)\cap(\downarrow T)\ne\varnothing
\quad\Longleftrightarrow\quad
\text{some }s\in S,\ t\in T\text{ satisfy }s\le t.
```

A common vertex $p$ gives $s\le p\le t$. Conversely, when $s\le t$, the vertex $s$ lies in both regions. This includes $s=t$. With no vertices, every region is empty and all entries must be zero.

## 5. Interchange

Two finite files describe the same [presentation](fringe.md#7-interchange-and-conformance) when they have the same field, the same vertex names and order relation, the same named subsets, the same ordered column and row lists and the same matrix over the field. Keep isolated vertices and unused region definitions. Vertex names identify grades, so renaming a vertex changes the named presentation even if the two posets are isomorphic.

Compare [branches.fringe](../examples/finite/branches.fringe) and [branches-sparse.fringe](../examples/finite/branches-sparse.fringe). The second file lists the vertices in reverse order, includes a repeated pair and an implied pair, and writes the matrix in sparse form. Both give the same comparisons and the same subsets at all five vertices. The [finite answer key](../conformance/answer-keys/finite.json) gives every dimension and the rank for every strict comparison.

[Specification overview](README.md) · [Worked example](../guide/finite.md) · [Finite examples](../examples/README.md#finite-posets)
