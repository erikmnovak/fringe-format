# Implementation capabilities

A file selects a region language. A reader states which operations it supports for that language. For example, a parser can check the scope of a bound variable without deciding whether a real value satisfies the formula.

## What a successful operation means

| Operation | A successful implementation establishes |
| --- | --- |
| Inspect header | Recognizes the `fringe` identifier and reports any declared requirements. |
| Parse | Understands the selected grammar. Checks names, binding, field, matrix layout and all other structural rules. Preserves enough data to interpret the document. |
| Verify | Establishes every closure condition and required nonempty intersection in [§5](fringe-1.md#5-validity-and-exact-encoding) over the entire real domain. |
| Evaluate | Determines exact membership at the requested grade for a stated representation of coordinates. Reports the requested active positions or image. |
| Compute a map | For comparable grades, returns the actual restriction of the row projection, or its requested invariant such as rank. |
| Encode | Supplies a finite diagram and a classifier that recover all spaces and structure maps at every grade. |
| Compare | Decides the stated criterion for the specified scope and shift. A sufficient condition can fail even when an interleaving exists. |
| Exchange | Preserves the data required by [§7](fringe-1.md#7-interchange-and-conformance), or declares the precise losses of a separate conversion. |

A reader may offer any subset of these operations. It must state the supported languages, operations and relevant limits. Report success only for operations performed. A local query on an unverified input assumes the presentation is valid. Verification requires checking the conditions over the entire real domain.

## Outcomes

| Outcome | When it applies | Example |
| --- | --- | --- |
| Parsed | The syntax and structural checks passed | A column formula uses only declared parameters and has Boolean type |
| Verified | The presentation is known to satisfy all validity conditions | A proof of closure and every required overlap |
| Invalid | A definite violation has been established | An unbound variable, a repeated sparse index or a witnessed order violation |
| Unsupported | The requested language, version, combination or operation is unavailable | A polynomial reader receives `requires fringe.restricted-analytic 1` |
| Unresolved | An attempted decision has no justified answer under the available resources | A solver times out or enclosures do not settle an equality |

Implementations choose their own diagnostic strings and exit codes. A reader may return the successful value of a query directly. It must distinguish an unanswered question from a negative answer. Never treat unknown membership as false or return a partial list of signatures as complete. A failed comparison leaves the validity of the two presentations unchanged.

For an unknown language, a reader may list the requirements or copy the original bytes. It must stop before interpreting the body. It cannot report a successful parse, drop a requirement, substitute a formula or return a module.

## One file, three readers

Consider [projected-arc.fringe](../examples/subanalytic/projected-arc.fringe).

| Reader | Parse | Verify | Dimension at $(0,1)$ |
| --- | --- | --- | --- |
| Understands only PolynomialQQ 1 | Unsupported | Unsupported | Unsupported |
| [Reference reader](../reference/README.md), which parses both languages and computes with polynomials | Parsed | Unsupported | Unsupported |
| Verifies the arc by the [worked proof](../guide/subanalytic.md) and evaluates the predicates at the requested grade | Parsed | Verified | 1 |

If a verifier starts the check and runs out of time, it reports `unresolved`. The same file receives `unsupported` from a reader that lacks the operation.
