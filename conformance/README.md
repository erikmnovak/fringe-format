# Conformance corpus

Use these files to compare the spaces and maps computed by independent readers. The [specification](../spec/fringe-1.md) defines the expected behavior. If a result or fixture disagrees with it, report the discrepancy with a minimal example.

## Positive cases

Every `.fringe` file under [examples](../examples/README.md) is valid in its declared language. Use the [capability rules](../spec/capabilities.md) to select the checks for each operation your reader supports.

| Expected data | Language | What the bundled tests establish |
| --- | --- | --- |
| [queries.json](expected/queries.json) | PolynomialQQ 1 | The reference reader verifies the geometry and computes the requested answers. |
| [restricted-analytic.json](expected/restricted-analytic.json) | RestrictedAnalytic 1 | The tests check parsing and rewriting, verify the reader's diagnostics and compare dimensions and ranks with the [worked proofs](../guide/subanalytic.md). |

In either index append `.fringe` to each key and resolve it under `examples/`. A point is a string of comma separated rationals in parameter order.

| Array | Item | Interpretation |
| --- | --- | --- |
| `at` | `[p, d]` | The stalk at $p$ has dimension $d$. |
| `maps` | `[p, q, r]` | The map for $p\le q$ has rank $r$. |
| `patterns`, if present | A bit string | The array is the complete set of feasible column and complemented row signatures, including repetitions. Order is immaterial. |

For example, `["3/2","2",0]` in the interval's `maps` means the class at $3/2$ maps to zero at $2$. In the zero example the only feasible signature is the empty string.

[projections.json](expected/projections.json) checks selected maps on actual columns. All positions start at 1. `columns` lists the columns active at `from`. `source_rows` and `target_rows` are positions in the original row list. `projection` indexes the source's **active** row list. `projected_columns` gives the projected vectors in that order, each in target row coordinates. An empty target contributes one empty vector for each source column. A reader using other bases should first transport to these ambient coordinates.

[The SCC2020 pair](../guide/scc2020.md) checks a natural correspondence of modules and a case where naive copying fails. The [comparison pair](../guide/approximation.md) checks the inclusions at $1/24$ and their failure at $1/25$. The [JSON companion](../spec/json.md) checks a change in index origin and loss of parameter names.

## Negative cases

[rejections.json](rejections.json) names every input relative to this directory. Values explain the reason. Diagnostic strings and the precise stage at which an implementation detects a failure may differ.

| Group | Required outcome |
| --- | --- |
| `parse_invalid` | Reject for lexical, grammar, arithmetic, name or layout errors. |
| `geometry_invalid` | The text and data are well formed. A verifier must reject the geometry. |
| `analytic_geometry_invalid` | A verifier of RestrictedAnalytic 1 must reject this geometry. The reference reader parses the formula and reports unsupported for verification. |
| `unsupported` | The reader reports an unknown extension or an unsupported extension version and provides no interpreted module. |

The [analytic counterexample](analytic-invalid/not-up.fringe) fails because $-1/2$ is at least $-\sin(1)$, while `rsin(2)` is zero. The grade $(1,-1/2)$ belongs and the greater grade $(2,-1/2)$ does not. This exercises the restriction outside the closed interval.

Report an attempted check that reaches a resource limit as `unresolved`. Count skipped and unresolved checks separately from passes.

## Running the checks

From the repository root, `make core` needs Python 3.10 or later. For all checks, [install the verification dependencies](../reference/README.md) and run `make test`. The full run covers all examples, invalid inputs, required extensions, schema validation, exact shifts and documentation links. The commands also work directly with Python, as described in the [contribution guide](../CONTRIBUTING.md).
