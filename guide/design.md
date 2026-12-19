# Mathematical background

## The object to exchange

Why does the [definition of a fringe presentation](../spec/fringe.md#the-fringe-presentation) use an image? A column gives a vector at each grade in its region. A row gives one coordinate of those vectors at the grades in its own region. At a grade $p$ (a tuple of parameter values), select the columns and rows whose regions contain $p$. Two linear combinations of these columns give the same vector precisely when they agree in all the selected coordinates.

If $A_p$ is the matrix restricted to these rows and columns, the coefficient tuples that represent zero form its kernel. Passing from a coefficient tuple $u$ to $A_pu$ therefore identifies the quotient of the coefficient space by this kernel with the column span of $A_p$. This explains which relations the image enforces. In the [merge example](scc2020.md#a-merge-expressed-twice) two independent vectors become equal when we delete the only coordinate in which they differ.

Ezra Miller defines a fringe presentation in [Data structures for real multiparameter persistence modules](https://arxiv.org/abs/1709.08155), version 2, Definitions 2.21, 5.1 and 5.4. The component from a column region $U_i$ to a row region $D_j$ acts by a single scalar throughout $U_i\cap D_j$, even on [disconnected pieces](regions.md#one-coefficient-on-a-disconnected-overlap). In the file that scalar occupies row $j$, column $i$.

## Which way does the matrix go?

Fringe writes the output as $Au$ for a column vector $u$ of input coefficients. Each input coefficient has a column labeled by an upset, and each output coordinate has a row labeled by a downset. This agrees with the text of [Definition 5.4](https://arxiv.org/pdf/1709.08155#page=44). The display on page 44 puts the upsets down the left and the downsets across the top. To copy that display into a file, transpose the array. Its entry $\varphi_{ij}$ from $U_i$ to $D_j$ goes in $A_{ji}$.

For example, in [three-births.fringe](../examples/algebra/three-births.fringe) we named the column regions `A`, `B` and `C` and the row regions `L` and `R`. At $(2,2)$ all three columns and both rows are active. The array on the left follows the display in the paper. The matrix on the right gives the same coefficients over $\mathbb F_5$ in file order.

```math
\begin{array}{c|cc}
 & \mathrm{L} & \mathrm{R} \\ \hline
\mathrm{A} & 1 & 0 \\
\mathrm{B} & 2 & 4 \\
\mathrm{C} & 3 & 4
\end{array}
\qquad\longrightarrow\qquad
\begin{pmatrix}
1 & 2 & 3 \\
0 & 4 & 4
\end{pmatrix}.
```

On the left, read across the row labeled `C`. On the right, the same pair $(3,4)$ is the third column. The [dense file](../examples/algebra/three-births-dense.fringe) lists the two rows of the matrix on the right. In the sparse file, `1 3 3` and `2 3 4` give the two entries of that third column.

## Analytic regions and tameness

[RestrictedAnalytic](../spec/languages/restricted-analytic.md) gives three restricted functions a precise meaning on and off the closed interval $[-1,1]$. It also includes real quantification. Each operation is definable in the real field expanded by restricted analytic functions. The definable sets of that structure are the globally subanalytic sets. See [Opris, slide 3](https://www.math.uni-konstanz.de/~krapp/RAGMT/RAGMT_Opris.pdf#page=3) for the restriction convention and the identification.

A [finite encoding](maps.md#encode-a-continuum-with-finitely-many-labels) assigns a label to every grade so that finitely many spaces and maps recover the module. For the [exponential band](subanalytic.md) we record membership in the column region and nonmembership in the row region. These two bits suffice. For any finite presentation with $r$ columns and $m$ rows the same construction uses $r+m$ bits, even when the support is unbounded.

In [Homological algebra of modules over posets](https://arxiv.org/pdf/2008.00063), Ezra Miller’s Theorem 6.12 identifies tameness with the existence of a finite encoding and with the existence of a finite fringe presentation. Requiring the regions to belong to a specified geometric class is a further condition. Definition 2.15 gives the hypotheses on that class. For subanalytic modules the theorem assumes compact support and excludes item 9, which asks for a finite encoding that also respects prescribed data such as a particular subdivision, presentation or resolution. The direct construction above starts with a particular finite presentation and uses only the order conditions on its regions.

## What a new language adds

A language assigns each formula a truth value at every real grade. For instance, the exponential band has a finite description in RestrictedAnalytic, but [no finite family of polynomial regions can represent its support](subanalytic.md#why-polynomial-regions-cannot-describe-the-band). The [registry](../spec/languages/README.md) specifies how to add a language. A reader lists its [operations](../spec/capabilities.md) separately, since parsing a formula, testing membership and verifying order conditions are different problems.

A finite description places a limit on what a language can express. The interval modules supported on $[a,a+1]$ have distinct supports as $a$ ranges over the reals, so there are uncountably many of them. There are only countably many finite text files. Even this family of intervals contains modules with no finite description in a fixed file language.
