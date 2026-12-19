# Conformance data

Use these files to compare the spaces and maps computed by independent readers. The [specification](../spec/fringe-1.md) defines the expected behavior. If a result or fixture disagrees with it, report the discrepancy with a minimal example.

## Positive cases

Each [example](../examples/README.md) is a valid presentation. Compare your results with the expected values for [PolynomialQQ](expected/queries.json) and [RestrictedAnalytic](expected/restricted-analytic.json). The [worked proof](../guide/subanalytic.md) derives the analytic answers. Use the [capability rules](../spec/capabilities.md) to distinguish parsing a formula from evaluating or verifying it.

In either index append `.fringe` to each key and resolve it under `examples/`. A point is a string of comma separated rationals in parameter order.

| Array | Item | Interpretation |
| --- | --- | --- |
| `at` | `[p, d]` | The stalk at $p$ has dimension $d$. |
| `maps` | `[p, q, r]` | The map for $p\le q$ has rank $r$. |
| `patterns`, if present | A bit string | The array is the complete set of feasible column and complemented row signatures, including repetitions. Order is immaterial. |

For example, `["3/2","2",0]` in the interval's `maps` means the class at $3/2$ maps to zero at $2$. In the zero example the only feasible signature is the empty string.

## Checking a structure map

[projections.json](expected/projections.json) gives the images of individual columns. All positions start at 1. `columns` lists the columns active at `from`. `source_rows` and `target_rows` are positions in the original row list. `projection` indexes the source's **active** row list. `projected_columns` gives the projected vectors in that order, each in target row coordinates. An empty target contributes one empty vector for each source column. A reader using other bases should first transport to these ambient coordinates.

In [merge.fringe](../examples/interop/merge.fringe) the columns $(1,1)$ and $(0,1)$ are independent at grade $(1,1)$ over $\mathbb F_2$. At $(2,1)$ only the second row survives. Both columns therefore map to $(1)$ and their sum maps to zero. A map that sends the first column to zero and the second to $(1)$ also has rank one. Comparing both column images distinguishes these maps. When changing bases, use the same isomorphism at a grade for every incoming and outgoing map.

The [SCC2020 presentation](../guide/scc2020.md) describes this merge by a relation. The [comparison example](../guide/approximation.md) checks inclusions at $1/24$ and their failure at $1/25$. The [JSON example](../spec/json.md) shows how row indices and parameter names change on conversion.

## Negative cases

[rejections.json](rejections.json) names every input relative to this directory. Values explain the reason. Diagnostic strings and the precise stage at which an implementation detects a failure may differ.

| Group | Required outcome |
| --- | --- |
| `parse_invalid` | Reject for lexical, grammar, arithmetic, name or layout errors. |
| `geometry_invalid` | The text and data are well formed. A verifier must reject the geometry. |
| `analytic_geometry_invalid` | The syntax is valid. A verifier of RestrictedAnalytic must reject the geometry. |
| `unsupported` | The reader reports an unknown extension or an unsupported extension version and provides no interpreted module. |

The [analytic counterexample](analytic-invalid/not-up.fringe) fails because $-1/2$ is at least $-\sin(1)$, while `rsin(2)` is zero. The grade $(1,-1/2)$ belongs and the greater grade $(2,-1/2)$ does not. This exercises the restriction outside the closed interval.

Report an attempted check that reaches a resource limit as `unresolved`. Count skipped and unresolved checks separately from passes.
