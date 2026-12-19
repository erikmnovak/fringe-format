# Implementation capabilities

A file chooses its region language. A program describes its capabilities **per language and operation**. These are independent of the truth of a mathematical statement about the file. A solver installation, a time budget and the choice of encoding never change the module.

## What a successful operation means

| Operation | A successful implementation establishes |
| --- | --- |
| Inspect header | Recognizes the `fringe` identifier and any declared requirements. This alone makes no claim about the body. |
| Parse | Understands the selected grammar. Checks names, binding, field, matrix layout and all other structural rules. Preserves enough data to interpret the document. |
| Verify | Establishes every closure condition and required nonempty intersection in [§5](fringe-1.md#5-validity-and-exact-encoding) over the entire real domain. |
| Evaluate | Determines exact membership at the requested grade for a stated representation of coordinates. Reports the requested active positions or image. |
| Compute a map | For comparable grades, returns the actual restriction of the row projection, or its requested invariant such as rank. |
| Encode | Supplies a finite diagram and a classifier that recover all spaces and structure maps. Enumerating some sample labels is insufficient. |
| Compare | Establishes the stated criterion, with the specified scope and shift, or establishes its failure. Failure of one sufficient criterion need not exclude an interleaving. |
| Exchange | Preserves the data required by [§7](fringe-1.md#7-interchange-and-conformance), or declares the precise losses of a separate conversion. |

A reader may offer any subset of these operations. It must state the supported languages, operations and relevant limits. Success at one stage cannot be used as evidence for an unperformed stage. Local evaluation on an unverified input is conditional on the presentation being valid. A program must not advertise such a query as verification.

## Outcomes

| Outcome | When it applies | Example |
| --- | --- | --- |
| Parsed | The syntax and structural checks passed | A well formed column whose order closure has yet to be tested |
| Verified | The presentation is known to satisfy all validity conditions | A proof of closure and every required overlap |
| Invalid | A definite violation has been established | An unbound variable, a repeated sparse index or a witnessed order violation |
| Unsupported | The requested language, version, combination or operation is unavailable | A polynomial reader receives `requires fringe.restricted-analytic 1` |
| Unresolved | An attempted decision has no justified answer under the available resources | A solver times out or enclosures do not settle an equality |

These are meanings, not mandatory spellings or exit codes. A reader may return the successful value of a query directly. It must distinguish inability to answer from a negative answer. In particular, unknown membership cannot be treated as false, and an incomplete set of feasible signatures cannot be returned as complete. A false comparison does not invalidate the source files.

Reading a known language without implementing its evaluation is legitimate. Reading only the header of an unknown language permits reporting requirements or copying uninterpreted bytes. It does not permit claiming a successful parse, deleting a requirement, evaluating a surrogate formula or returning a module.

## One file, three readers

Consider [projected-arc.fringe](../examples/subanalytic/projected-arc.fringe).

| Reader | Parse | Verify | Dimension at $(0,1)$ |
| --- | --- | --- | --- |
| Understands only PolynomialQQ 1 | Unsupported | Unsupported | Unsupported |
| Understands both grammars but computes only with polynomials | Parsed | Unsupported | Unsupported |
| Understands the grammar and establishes the [worked proof](../guide/subanalytic.md) | Parsed | Verified | 1 if it also implements this evaluation |

If an implementation attempts verification but cannot complete it, the result is unresolved even for this valid example. The [reference reader](../reference/README.md) illustrates the second row. No requirement in this specification depends on installing it or any particular solver.
