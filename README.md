# Fringe

A `.fringe` file describes a multiparameter persistence module. It records a matrix over a field and, for each row and column of that matrix, a set of parameter values called a **region**.

A **grade** is a point in parameter space, with one real coordinate for each parameter in the file. With `parameters x y`, for example, a grade is a point $p=(x,y)$ in the plane. We write $p\le q$ when each coordinate of $p$ is at most the corresponding coordinate of $q$.

A **persistence module** assigns a vector space $M_p$ over that field to each grade $p$ and a linear map $M_p\to M_q$ to each pair $p\le q$. These **structure maps** tell us what happens to a vector as the parameters increase. Staying at the same grade gives the identity map, and going through an intermediate grade gives the same map as going directly.

## How a matrix specifies the spaces

A column or row is **active** at $p$ if its region contains $p$. Keep just the active rows and columns, in their original order, to obtain the matrix $A_p$.

Read down a column of $A_p$ to obtain a vector. Row $j$ lists coordinate $j$ of all these vectors. For example, if the columns are $(1,1)$ and $(1,-1)$, the first row contains two ones, while the second contains 1 and $-1$.

Fringe defines $M_p$ to consist of all linear combinations of these column vectors. With two columns $v_1,v_2$, we obtain the vectors $u_1v_1+u_2v_2$ as $u_1,u_2$ range over the field. In general these combinations are exactly the outputs $A_pu$ as the tuple of coefficients $u$ varies. Their set is the **image** of $A_p$, also called its **column span**. Two choices of coefficients represent the same vector in $M_p$ whenever they give the same output.

Consider [interval.fringe](examples/basic/interval.fringe), with one real parameter $t$ and matrix entries in the field $\mathbb Q$ of rational numbers.

```text
fringe
field Q
parameters t

region born = t >= 0
region alive = t < 2

columns born
rows alive
matrix dense
  1
end
```

The matrix is $[1]$. The line `columns born` assigns $t\ge0$ to its only column. The line `rows alive` assigns $t<2$ to its only row.

| Grade | Column active? | Row active? | Space $M_t$ |
| --- | --- | --- | --- |
| $t<0$ | No | Yes | Zero, since the empty sum is zero |
| $0\le t<2$ | Yes | Yes | $\mathbb Q$, since multiplication by 1 gives every rational number |
| $t\ge2$ | Yes | No | Zero, since the output has no coordinates |

The structure map from $s$ to $t$ keeps the coordinate when $0\le s\le t<2$, so it is the identity. The map from $1$ to $2$ deletes the only coordinate and sends every vector to zero. Changing `t < 2` to `t <= 2` includes the right endpoint.

## How two vectors become equal

In [two-columns.fringe](examples/semialgebraic/two-columns.fringe), both columns use the same region `U`. They have different entries in the second row.

```text
fringe
field Q
parameters x y

region U = x >= -1 and y >= 0 and (x >= 0 or y >= x^2)
region everywhere = true
region early = 4*y < 1

columns U U
rows everywhere early
matrix dense
  1  1
  1 -1
end
```

At $p=(-1/4,1/16)$ we have $x\ge-1$, $y=x^2\ge0$ and $4y<1$, so both columns and both rows are active. The two columns $(1,1)$ and $(1,-1)$ span $\mathbb Q^2$ because the determinant is $-2$. At $q=(0,1/4)$ both columns are still active, but $4y=1$ excludes the second row. Each column now consists of the single entry 1, so $M_q=\mathbb Q$.

![The left panel gives the dimension at each point. The matrices on the right show how deleting the second coordinate sends both columns at p to 1 at q.](diagrams/two-columns.svg)

Fringe requires two [order conditions](guide/regions.md). For $p\le q$, every column active at $p$ stays active at $q$ (its region is an **upset**), and each row active at $q$ was active at $p$ (its region is a **downset**). The structure map keeps precisely the coordinates indexed by the rows active at $q$. It sends each column at $p$ to the corresponding column at $q$, so it sends their span into $M_q$.

Here $p\le q$ and the map is $(a,b)\mapsto a$. It sends both $(1,1)$ and $(1,-1)$ to 1 and their difference $(0,2)$ to zero. Over [the field with two elements](examples/algebra/two-columns-f2.fringe), $-1=1$, so the columns already agree at $p$. The same regions then give dimension one at both grades.

## Describing a region

The default language, [PolynomialQQ](spec/languages/polynomial-qq-1.md), describes regions by polynomial comparisons with rational coefficients. This includes piecewise linear regions. For the set of grades at or above some point of the exponential arc $(t,e^{-t})$ with $0\le t\le1$, [RestrictedAnalytic](spec/languages/restricted-analytic-1.md) lets us write

```text
parameters x y
requires fringe.restricted-analytic 1

region birth = exists(t, 0 <= t and t <= 1 and t <= x and rexp(-t) <= y)
```

The grade $(x,y)$ belongs to `birth` exactly when some point on the arc satisfies both $t\le x$ and $e^{-t}\le y$. Only $x$ and $y$ are parameters. The formula uses $t$ to choose a point on the arc. See the [complete file](examples/subanalytic/projected-arc.fringe) and the [derivation of its support](guide/subanalytic.md).

## Guides

| Question | Guide or reference |
| --- | --- |
| Where can I find complete `.fringe` files? | [Examples and what to check in each file](examples/README.md) |
| What makes a `.fringe` file valid? | [Fringe specification](spec/fringe-1.md) |
| Which records go in a file, and in what order? | [Formal grammar of a Fringe file](spec/fringe-1.ebnf) |
| Which formulas can I use to define a region? | [Region languages and how to select one](spec/languages/README.md) |
| How do I write an upset or a downset? | [Staircases, strips and curved boundaries](guide/regions.md) |
| How do I use an exponential curve as a boundary? | [A birth along an exponential arc](guide/subanalytic.md) |
| How do I compute a structure map? | [Spaces, maps and finite encodings](guide/maps.md) |
| Why does Fringe use the image of a matrix? | [When two combinations of columns give the same vector](guide/design.md) |
| When can I translate a presentation from SCC2020? | [A merge as a quotient and as an image](guide/scc2020.md) |
| How much does a piecewise linear approximation change the module? | [Two chords and a sharp bound](guide/approximation.md) |
| What does conversion to JSON preserve? | [Polynomial formulas, matrix entries and parameter order](spec/json.md) |
| How do I test my `.fringe` reader? | [Conformance checks with valid files and deliberate errors](conformance/README.md) |
| How does reading a file differ from verifying it? | [What each operation checks and how to report the result](spec/capabilities.md) |
| How do I define a new region language? | [Requirements for a new language](spec/languages/README.md#defining-another-language) |
| May I reuse the specification and examples? | [MIT license](LICENSE) |

## Contributing

To propose a new [region language](spec/languages/README.md#defining-another-language) for inclusion in the specification or a change to the [Fringe core](spec/fringe-1.md), contact [Erik Novak](https://github.com/erikmnovak) by [opening an issue](https://github.com/erikmnovak/fringe-format/issues/new).
