# Implementation capabilities

A reader is a program that interprets a `.fringe` file. For each [region language](languages/README.md) it supports, a reader states which operations it implements. For instance, parsing `exists(t, t^2 == 2 and t > 0 and t <= x)` checks the scope of `t`. Evaluating it at $x=1$ asks whether any positive real square root of 2 is at most 1. The answer is false even though the formula parses successfully.

## What a successful operation means

| Operation | A successful implementation establishes |
| --- | --- |
| Inspect header | Recognizes the `fringe` identifier and reports any declared requirements. |
| Parse | Understands the selected grammar. Checks names, binding, field, [matrix dimensions and entry counts](fringe-1.md#4-matrices) and all other structural rules. Preserves enough data to interpret the document. |
| Verify | Establishes every closure condition and required nonempty intersection in [§5](fringe-1.md#5-validity-and-exact-encoding) over the entire real domain. |
| Evaluate | At a grade $p$ (the supplied parameter values), determines which regions contain $p$. Returns the requested row and column indices or the [column span](fringe-1.md#the-vector-space-at-a-grade). States how the coordinates are represented. |
| Compute a map | For $p\le q$ coordinatewise, returns the [structure map](fringe-1.md#the-structure-map-between-grades) $M_p\to M_q$ or a requested quantity such as its rank. Incomparable grades have no structure map. |
| Encode | Supplies a [finite encoding](fringe-1.md#a-finite-encoding), including the assignment from each grade to a label. Its spaces and maps recover the module. |
| Compare | Decides the stated criterion on the specified domain and shift. Failure of the [region inclusions](../guide/approximation.md#why-matching-regions-suffices) alone does not rule out an interleaving. |
| Exchange | Preserves the data required by [§7](fringe-1.md#7-interchange-and-conformance), or declares the precise losses of a separate conversion. |

A reader may offer any subset of these operations. It must state the supported languages, operations and relevant limits. Report success only for operations performed. A local query on an unverified input assumes the presentation is valid. Verification requires checking the conditions over the entire real domain.

## Outcomes

| Outcome | When it applies | Example |
| --- | --- | --- |
| Parsed | The syntax and structural checks passed | A file has valid formulas, references and matrix dimensions, with geometry still unchecked |
| Verified | All structural and geometric conditions hold | After parsing, a verifier proves closure and every required overlap |
| Invalid | A definite violation has been established | An unbound variable, a repeated sparse index or a witnessed order violation |
| Unsupported | The reader cannot interpret a required extension or combination of extensions, or cannot perform the requested operation | A reader that supports only PolynomialQQ receives `requires fringe.restricted-analytic` |
| Unresolved | An attempted decision has no justified answer under the available resources | A solver times out or enclosures do not settle an equality |

Implementations choose their own diagnostic strings and exit codes. A reader may return the successful value of a query directly. It must distinguish an unanswered question from a negative answer. Never treat unknown membership as false or return a partial list of signatures as complete. A failed comparison leaves the validity of the two presentations unchanged.

For an unknown language, a reader may list the requirements or copy the original bytes. It must stop before interpreting the body. It cannot report a successful parse, drop a requirement, substitute a formula or return a module.

## One file, three readers

In [projected-arc.fringe](../examples/subanalytic/projected-arc.fringe) the value $t=0$ witnesses membership of $(0,1)$ in the column region. The row region also contains $(0,1)$, so the matrix $[1]$ gives dimension one there.

| Reader | Parse | Verify | Dimension at $(0,1)$ |
| --- | --- | --- | --- |
| Understands only PolynomialQQ | Unsupported | Unsupported | Unsupported |
| Parses both languages and evaluates only PolynomialQQ documents | Parsed | Unsupported | Unsupported |
| Verifies the arc by the [worked proof](../guide/subanalytic.md) and evaluates the predicates at the requested grade | Parsed | Verified | 1 |

If a verifier starts the check and runs out of time, it reports `unresolved`. The same file receives `unsupported` from a reader that lacks the operation.
