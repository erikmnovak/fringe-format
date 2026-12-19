# What an importer must preserve

A useful first milestone is an implementation that reads a document, exposes its mathematical data and passes the conformance tests. Computing a finite encoding is a separate operation. No API in a downstream package is prescribed here.

## Decide what the reader supports

Follow the [capability rules](../spec/capabilities.md) separately for each [region language](../spec/languages/README.md). A parser can retain a formula with its binder scopes and language version before a solver exists for that language. An implementation should dispatch by the header, never by testing whether an expression resembles a supported subset.

For example, a future importer might parse [projected-arc.fringe](../examples/subanalytic/projected-arc.fringe) and retain the quantified predicate, but lack an evaluator for restricted analytic functions. It can return a parsed document and report unsupported when asked to compute a stalk. An importer supporting only the default grammar can stop at the requirement itself. Either behavior leaves the source intact.

## From source to queries

| Stage | Result | Failure that must remain visible |
| --- | --- | --- |
| Read the header | Format identifier, field, ordered parameters and requirements | Malformed header or unsupported requirement |
| Parse the body | Named Boolean formulas, ordered lists of region references, sparse or dense matrix | Syntax, scope, field, shape or index error |
| Validate geometry | Evidence for order closure and all required overlaps over the reals | Counterexample, empty required overlap or unresolved decision |
| Query a grade | Active positions and the image in active row coordinates | Wrong coordinate count or unavailable exact comparison |
| Query an ordered pair | Projection restricted to the source image, with basis information if needed | Incomparable pair or inconsistent support |
| Compile an encoding | Finite diagram **and** a classifier from grades to its labels | Incomplete enumeration or inability to classify a point |

Keep the original formulas available for exact membership and provenance. A geometry implementation can expose three separate operations.

1. Evaluate membership at a point with a declared exact coordinate representation.
2. Decide feasibility of Boolean combinations, including complements, substitutions and comparisons on two copies of the ambient space.
3. Produce or check evidence for those decisions. Return an unresolved result when the available method has no answer.

Membership by itself does not decide existence. In particular, sampling rational coordinates misses [this entire module](../examples/semialgebraic/irrational.fringe). Keep approximate point classification explicitly separate if offered. Never silently perturb an equality or close a strict face.

## Acceptance checks for a future TamerOp reader

[TamerOp.jl](https://github.com/erikmnovak/TamerOp.jl) currently has its own input types and serialization. The following are expectations for a future integration. No Julia installation is needed to use this repository.

| Input or operation | Observable result |
| --- | --- |
| Native text and its sparse rewrite | Same ordered regions, exact field elements, named coordinates, row and column multiplicities |
| A PL region | Match the exact PL semantics wherever the target backend supports the same boundaries and arithmetic. Otherwise retain the formula or report the limitation. |
| A curved region | Keep the original predicate and its language version. Offer a PL replacement only as a separate artifact with stated scope and evidence. |
| Finite fringe on a poset | Construct the finite masks and the same matrix on feasible labels. Retain the classifier back to the source space. |
| Gridded or lattice restriction | Compose the classifier with the specified map from sites to grades. Record the sites, axes and endpoint convention. |
| Restriction along a line | For $p(t)=a+tv$ with $v\ge0$, substitute in the predicates. Retain endpoint inclusion and exact algebraic breakpoints when present. |
| Structure maps and rank queries | Use [row projection](maps.md) before comparing numerical ranks. Test identities, compositions and both paths around a square. |
| Several modules on a common parameter space | For joint labels test simultaneous feasibility of all masks at a single grade. A product of individually feasible label sets can contain impossible pairs. |
| SCC2020 | Choose a degree or a presentation interpretation first. Compare spaces and maps using the [worked correspondence](scc2020.md). |

The format does not attempt to serialize arbitrary finite posets, point clouds, chain complexes, morphisms, selected bases, slice summaries or cache state. These can be inputs to other procedures or outputs computed from a module. Conflating them with the source presentation would make an exact interchange depend on a particular algorithm.

## A minimal test of a change in basis

At the grade $(1,1)$ in [merge.fringe](../examples/interop/merge.fringe) the two columns are independent. At $(2,1)$ each projects to the same nonzero vector. Test their images individually and test that their sum dies. A check of rank one alone also accepts a map that kills only the first column. Those maps disagree on the named classes.

When a reader chooses its own coordinate systems, compare its maps through an isomorphism at each grade. The same isomorphism must work for all incoming and outgoing arrows. Independently reducing each matrix to its rank loses that constraint.

## Separation of resources and meaning

Report work limits before expanding large products or materializing a dense matrix. A caller might accept membership queries on an input that is too large for complete enumeration. An implementation can use polyhedral methods on affine subsets, exact decision procedures on polynomial formulas, or a proof supplied separately. The same document must keep its boundary and map semantics on every path.

See [conformance](../conformance/README.md) for portable test data and the [reference reader](../reference/README.md) for a small implementation with explicit limits.
