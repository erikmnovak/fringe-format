# What an importer must preserve

In [two-columns.fringe](../examples/semialgebraic/two-columns.fringe), `columns U U` assigns the same region to two different columns. At $(-1/4,1/16)$ both rows are active and the two columns span $\mathbb Q^2$. Keeping just one column gives a line. To preserve the presentation, keep the field, the ordered parameters, the named regions, both lists with their repetitions and every matrix entry.

## Decide what the reader supports

Use the `requires` records to select the [region language](../spec/languages/README.md) before parsing the formulas. Without a language requirement, use PolynomialQQ. Report the [operations](../spec/capabilities.md) you support for each language.

For example, [projected-arc.fringe](../examples/subanalytic/projected-arc.fringe) declares RestrictedAnalytic. The reference reader parses `exists(t, ...)`, checks the scope of `t` and preserves the formula when rewriting the file. A request for the dimension at a grade returns `unsupported`. A reader that knows only PolynomialQQ reports `unsupported` as soon as it reads the requirement.

## From source to queries

| Stage | Result | Failure that must remain visible |
| --- | --- | --- |
| Read the header | Format identifier, field, ordered parameters and requirements | Malformed header or unsupported requirement |
| Parse the body | Named Boolean formulas, ordered lists of region references, sparse or dense matrix | Syntax, scope, field, shape or index error |
| Validate geometry | Evidence for order closure and all required overlaps over the reals | Counterexample, empty required overlap or unresolved decision |
| Query a grade | Active positions and the image in active row coordinates | Wrong coordinate count or unavailable exact comparison |
| Query an ordered pair | Projection restricted to the source image, with basis information if needed | Incomparable pair or inconsistent support |
| Compile an encoding | Finite diagram **and** a classifier from grades to its labels | Incomplete enumeration or inability to classify a point |

Use the region formulas to answer three kinds of questions.

1. Does a particular grade belong to the region? Evaluate the predicate at the given coordinates using an exact representation.
2. Do any grades satisfy a set of conditions? For example, to find a violation of upward closure, look for $p\le q$ with $p$ inside the region and $q$ outside.
3. What establishes the answer? Produce or check a witness or proof. If the method reaches no decision, report `unresolved`.

In [irrational.fringe](../examples/semialgebraic/irrational.fringe), every rational point has dimension zero, yet the space at $\sqrt{2}$ has dimension one. To verify the overlap, test whether a real grade satisfies both predicates. Keep approximate queries separate from exact ones and preserve strict inequalities and equalities.

## Checking an importer

Use the [conformance cases](../conformance/README.md) to compare the original presentation with the imported data. For each operation, check what happens at a boundary and how the structure maps act across it.

| Input or operation | Observable result |
| --- | --- |
| Native text and its sparse rewrite | Same ordered regions, exact field elements, named coordinates, row and column multiplicities |
| A piecewise linear region | Preserve the exact region, including the boundary conventions. If the target cannot express a boundary, retain the formula or report the unsupported operation. |
| A curved region | Keep the predicate and its language version. Record a [piecewise linear approximation](approximation.md) separately with its domain and error bound. |
| Finite encoding | Use the active rows and columns at each feasible label. Retain the map from each grade to its label. |
| Gridded or lattice restriction | Compose the classifier with the specified map from sites to grades. Record the sites, axes and endpoint convention. |
| Restriction along a line | For $p(t)=a+tv$ with $v\ge0$, substitute in the predicates. Retain endpoint inclusion and exact algebraic breakpoints when present. |
| Structure maps and rank queries | Use [row projection](maps.md) before comparing numerical ranks. Test identities, compositions and both paths around a square. |
| Several modules on a common parameter space | For joint labels test simultaneous feasibility of all masks at a single grade. A product of individually feasible label sets can contain impossible pairs. |
| SCC2020 | Choose a degree or a presentation interpretation first. Compare spaces and maps using the [worked correspondence](scc2020.md). |

## A minimal test of a change in basis

At the grade $(1,1)$ in [merge.fringe](../examples/interop/merge.fringe) the two columns are independent. At $(2,1)$ each projects to the same nonzero vector. Test their images individually and test that their sum dies. A check of rank one alone also accepts a map that kills only the first column. Those maps disagree on the named classes.

When a reader chooses its own coordinate systems, compare its maps through an isomorphism at each grade. The same isomorphism must work for all incoming and outgoing arrows. Independently reducing each matrix to its rank loses that constraint.

## Resource limits

Checking membership at one grade uses a single assignment of the parameters. Enumerating all feasible signatures tests combinations of active regions, and their number can grow exponentially. Report the limits for each operation before expanding a product or building a dense matrix. If enumeration exceeds a limit, report `unresolved` for that operation. A query at one grade can still succeed.

The [reference reader](../reference/README.md#implementation-limits) lists separate limits for queries, matrix operations and enumeration.
