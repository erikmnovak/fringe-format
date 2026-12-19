# Fringe

Ezra Miller introduced **fringe presentations** in [*Data structures for real multiparameter persistence modules*](https://arxiv.org/pdf/1709.08155#page=43). Fringe is a standalone file format for writing them down.

[File format manual](FORMAT.md) · [Specifications and grammars](spec/README.md) · [Examples](examples/README.md) · [Guides](#guides-and-specifications) · [Conformance](conformance/README.md)

A **persistence module** over a field assigns a vector space $M_p$ to each point $p$ of a partially ordered set (a **poset**) and a linear map $M_p\to M_q$ to each pair $p\le q$. We call the points **grades** and the maps **structure maps**. The map from a grade to itself is the identity. For $p\le q\le r$, going through $q$ gives the same map as going directly from $p$ to $r$.

A fringe presentation describes the module by a matrix over that field and a **region** for each column and each row. Each region specifies the grades where we keep its column or row. The matrix and its regions determine every space and map of the module. Even when the parameters vary continuously, we can describe the module exactly without sampling it on a grid.

Let’s read one file twice. First we’ll see [how the file is organized](#the-four-parts-of-a-fringe-file). Then we’ll [interpret the same lines](#how-to-interpret-a-fringe-file) and use them to [compute the spaces and maps](#how-a-presentation-determines-a-persistence-module).

## The four parts of a Fringe file

Our first `.fringe` file, [interval.fringe](examples/basic/interval.fringe), describes the interval module for $[0,2)$. We want the space to be $\mathbb Q$ throughout the interval and zero elsewhere. Between any two grades in the interval, the map from the smaller grade to the larger should send $1$ to $1$.

```text
# 1. Preamble
fringe
field Q
parameters t

# 2. Region definitions
region born = t >= 0
region alive = t < 2

# 3. Column and row assignments
columns born
rows alive

# 4. Matrix entries
matrix dense
  1
```

A `#` starts a comment that runs to the end of the line. We can omit the numbered headings and blank lines, keeping the four parts in order.

1. The **preamble** specifies the grades, their order and the field.
2. The **region definitions** give names to sets of grades. Here we chose the names `born` and `alive`.
3. The **[assignments](spec/fringe.md#column-and-row-assignments)** list the regions in column order and then in row order. Here each list has one name, so the matrix has one column and one row.
4. The **matrix entries** give the coefficients. Here `matrix dense` tells us to read all the entries one row at a time.

## How to interpret a Fringe file

At $t=3/2$, should we keep the column and the row of `interval.fringe`? The four parts tell us where to find the relevant lines. Three sets of rules tell us how to interpret them.

| Part of the specification | Question | In `interval.fringe` |
| --- | --- | --- |
| [Grading domain](spec/README.md#grading-domains) | What are the grades and how do we compare them? | `fringe` and `parameters t` give the real line with its usual order. The choice `field Q` makes the matrix entries rational. The parameter can take any real value. |
| [Region language](spec/README.md#selecting-a-language) | Which grades belong to each region? | [PolynomialQQ](spec/languages/polynomial-qq.md), the default for real parameters, reads `t >= 0` as $t\ge0$ and `t < 2` as $t<2$. Both hold at $3/2$. |
| [Fringe core](spec/fringe.md) | Which regions do we use for the column and the row? | `columns born` assigns `born` to the column. `rows alive` assigns `alive` to the row. |

The core tells us how to recover the spaces and maps on any poset. We start by keeping a column or row at a grade exactly when its region contains that grade. We say it is **active** there. Since $3/2$ belongs to both `born` and `alive`, we keep both the column and the row.

## How a presentation determines a persistence module

### The vector space at a grade

At a grade $p$, keep the active rows and columns of the matrix $A$ in their original order. Call the resulting matrix $A_p$. Read each column of $A_p$ as a vector. Its entries are its coordinates, indexed by the rows we kept. All linear combinations of these vectors form the **column span** of $A_p$. This is the space $M_p$, so its dimension is the rank of $A_p$.

At $t=3/2$ we get $A_{3/2}=[1]$. The rational multiples of $1$ give all of $\mathbb Q$. Why is the space zero on either side of the interval? Before $0$ we lack the column. At $2$ we lose the row.

| Grade | Column active? | Row active? | Space |
| --- | --- | --- | --- |
| $t<0$ | No | Yes | Zero. With no columns the only linear combination is the empty sum. |
| $0\le t<2$ | Yes | Yes | $\mathbb Q$. The vector $1$ spans the space. |
| $t\ge2$ | Yes | No | Zero. The column has no entries and represents the zero vector. |

Every nonzero entry in a Fringe file must occur in $A_p$ for at least one grade $p$. In this file the two regions [overlap](guide/regions.md#when-do-the-regions-have-to-overlap) throughout $[0,2)$.

### How the rows determine the maps

In the interval, the map from $s$ to $t$ keeps the only coordinate whenever $0\le s\le t<2$, so it is the identity. The map from $3/2$ to $2$ deletes that coordinate and sends every vector to zero.

In general, to send a vector from $M_p$ to $M_q$ for $p\le q$, **keep the coordinates whose rows are active at $q$**. Why does this projection give a vector in $M_q$? Two [conditions on the regions](spec/fringe.md#4-validity-conditions) make the rule work.

- Each column region is an **upset**. Every column active at $p$ stays active at $q$. For instance, increasing $t$ preserves $t\ge0$.
- Each row region is a **downset**. Every row active at $q$ was already active at $p$. Decreasing $t$ preserves $t<2$.

Thus deleting coordinates sends each column of $A_p$ to the column of $A_q$ with the same original index. It sends a linear combination of columns to the same combination of their images. At $p=q$ we delete nothing. For $p\le q\le r$, projecting twice keeps exactly the rows we would keep by projecting directly to $r$.

## From one parameter to two

What happens if we replace $t$ by $x+y$ in the interval? In [diagonal.fringe](examples/pl/diagonal.fringe) we change just three lines. The assignments and the matrix $[1]$ stay the same.

```text
parameters x y

region born = x + y >= 0
region alive = x + y < 2
```

A grade is now a point $(x,y)$ in the real plane. We compare grades **coordinatewise**. We have $(x,y)\le(u,v)$ when $x\le u$ and $y\le v$. Increasing either coordinate preserves $x+y\ge0$, and decreasing either preserves $x+y<2$.

![The column region includes the line x + y = 0. The row region excludes x + y = 2. Their intersection is the strip between the two lines, with three points marked on the included edge.](diagrams/diagonal-strip.svg)

The space is $\mathbb Q$ on the strip $0\le x+y<2$ and zero elsewhere. As in the interval, every map between comparable grades in the strip is the identity. The sum tells us whether a grade belongs to the strip. To decide whether the module assigns a map from one grade to another, we still need both coordinates.

### How many generators does the strip need?

On the real line, the vector $1$ at $t=0$ generates the whole interval module. Its image spans the space at every grade in the interval. On the strip, the three marked grades $(-1,1)$, $(0,0)$ and $(1,-1)$ all have sum zero. No two are comparable, so there is no structure map from one to another.

To **generate** a persistence module, we choose vectors at individual grades. At each grade $p$, the vectors chosen there and the images of those chosen below $p$ must together span $M_p$.

Take any $p$ on the line $x+y=0$. At any grade strictly below $p$, at least one coordinate is smaller and neither is larger. The sum is negative, so that grade lies outside the strip and its space is zero. This makes $p$ a **minimal grade** of the strip. To span $\mathbb Q$ at $p$ we need a generator at $p$ itself. This holds at every point of the line.

The single column in the file supplies the vector $1$ at all these points. These vectors generate the whole module. For any $(x,y)$ in the strip, we have $(x,-x)\le(x,y)$, and the map from $(x,-x)$ to $(x,y)$ sends $1$ to $1$.

## When two independent vectors have the same image

In the strip, the maps from $(0,0)$ and $(1,-1)$ to $(1,0)$ both send $1$ to $1$. Can two independent vectors **at the same grade** also have the same nonzero image?

In [diagonal-two-columns.fringe](examples/pl/diagonal-two-columns.fringe) we add a second column with the same region `born`. We want the two columns to agree once $x+y$ reaches $1$, so we add a second row that disappears there. We give the columns equal entries in the first row and different entries in the second.

```text
region born = x + y >= 0
region alive = x + y < 2
region early = x + y < 1

columns born born
rows alive early

matrix dense
  1  1
  1 -1
```

In `columns born born` each occurrence of `born` gives a separate column. For $0\le x+y<1$ both rows are active. The columns $(1,1)$ and $(1,-1)$ span $\mathbb Q^2$ because the determinant is $-2$. For $1\le x+y<2$ only the first row remains, so both columns give $1$ and their span is $\mathbb Q$. Outside the strip the space is zero.

![The dimension drops from two at p = (0, 0) to one at q = (1, 0) and zero at r = (2, 0). Projection sends the two independent vectors to 1 at q and then to zero at r.](diagrams/diagonal-maps.svg)

Follow the difference of the two vectors from $p=(0,0)$ to $q=(1,0)$. The map $(a,b)\mapsto a$ sends their difference $(0,2)$ to zero even though neither vector maps to zero. The next map, to $r=(2,0)$, deletes the last coordinate and sends their common image to zero.

## What can we change?

We used the real coordinates to compare grades and test membership in regions. Once we knew which rows and columns to keep, we computed spans and projections over the field in the file. We can use the same calculation on an integer lattice or a finite poset.

### Grading domains and region languages

Return to the column assignment `columns born`. It always assigns `born` to the first column. The header tells us where the grades come from, and the region language tells us which of them belong to `born`.

![The same column assignment on three domains. The real line admits two languages, the integer lattice uses Flange and a finite poset uses Finite.](diagrams/domains.svg)

On the real line, both PolynomialQQ and [RestrictedAnalytic](guide/subanalytic.md#describe-the-birth-in-two-ways) accept `t >= 0`. The latter also permits `t >= rexp(-1)`, which moves the lower endpoint to $e^{-1}$. The grades and their order stay the same.

Changing the domain changes which grades we can ask about. Keep `columns born`, `rows alive` and the matrix $[1]$ in all three files.

| Grades | `born` | `alive` | Where is the space nonzero? |
| --- | --- | --- | --- |
| [Real line](examples/basic/interval.fringe) | `t >= 0` | `t < 2` | $0\le t<2$ |
| [Integer line](examples/lattice/interval.fringe) | `flat(0)` | `injective(1)` | $t=0$ and $t=1$ |
| [Chain of three vertices](examples/finite/interval.fringe) | `up(inside)` | `down(inside)` | Only at `inside` |

The last integer below $2$ is $1$, so `injective(1)` describes all integers $t<2$. On the [integer lattice](guide/flange.md#why-declare-the-lattice) there is no grade $3/2$.

On the [chain](guide/finite.md#an-interval-and-three-vertices) the order is `before` $<$ `inside` $<$ `after`. To recover the original spaces and maps, send $t<0$ to `before`, $0\le t<2$ to `inside` and $t\ge2$ to `after`.

### How we write the matrix

We can also change how we write the file while preserving the entire presentation. In `interval.fringe` replace `matrix dense` and the following `1` with the single line `matrix identity`. The assignments already give the size, so the matrix is still $[1]$.

For a matrix with many zeros, [sparse form](guide/compact.md#how-to-read-a-sparse-matrix) lists just the nonzero entries. We can also write [diagonal and constant matrices](guide/compact.md#choosing-a-matrix-form) directly or use [patterns in the order and assignments](guide/compact.md) to describe large presentations.

## Guides and specifications

The [file format manual](FORMAT.md) describes the records in file order. The [specification index](spec/README.md) links each convention to its rules and grammar. The [example collection](examples/README.md) gives complete files and explains what to check in each one.

| Question | Guide |
| --- | --- |
| How do I compute a map in a chosen basis? | [Spaces and structure maps](guide/maps.md) |
| How do I write regions with straight or curved boundaries? | [From a picture to a file](guide/regions.md) |
| How do I use an exponential curve as a boundary? | [A birth along an exponential arc](guide/subanalytic.md) |
| How do I write a flange on the integer lattice? | [Free coordinates and projections](guide/flange.md) |
| How do I follow a vector along different paths in a finite poset? | [Vertices, regions and paths](guide/finite.md) |
| How can I specify many vertices, columns or rows at once? | [Writing large presentations](guide/compact.md) |
| How do SCC2020 and Fringe differ? | [A merge as a quotient and as an image](guide/scc2020.md) |

## Conformance

The [conformance guide](conformance/README.md) pairs valid files with expected results and explains which rules the invalid files break. For a [finite poset](conformance/README.md#checking-a-finite-poset), check every vertex and every comparison. Choose the checks that match [what your program supports](spec/fringe.md#implementations).

## Contributing

To propose a [grading domain](spec/README.md#defining-another-grading-domain), a [region language](spec/README.md#defining-another-language) or a change to the [Fringe core](spec/fringe.md), contact [Erik Novak](https://github.com/erikmnovak) by [opening an issue](https://github.com/erikmnovak/fringe-format/issues/new).

## License

The [MIT license](LICENSE) covers the entire repository.
