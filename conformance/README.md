# Conformance data

These files give expected results for readers of `.fringe` documents. At a **grade** $p$ (a tuple of real parameter values), a matrix row or column is active if its region contains $p$. The [specification](../spec/fringe-1.md#1-mathematical-meaning) defines $M_p$ as the span of the active columns restricted to the active rows. For $p\le q$ coordinatewise, the structure map keeps the row coordinates active at $q$.

## Positive cases

Each [example](../examples/README.md) is a valid presentation. Compare your results with the expected values for [PolynomialQQ](expected/queries.json) and [RestrictedAnalytic](expected/restricted-analytic.json). The [worked proof](../guide/subanalytic.md) derives the analytic answers. Use the [capability rules](../spec/capabilities.md) to distinguish parsing a formula from evaluating or verifying it.

Append `.fringe` to each key in either index and resolve the path under `examples/`. A grade is a string of rational coordinates in parameter order, separated by commas. For instance, `"-1/4,1/16"` denotes $(-1/4,1/16)$ for `parameters x y`.

| Array | Item | Interpretation |
| --- | --- | --- |
| `at` | `[p, d]` | The dimension of $M_p$ is $d$. |
| `maps` | `[p, q, r]` | The image of $M_p\to M_q$ has dimension $r$. |
| `patterns`, if present | A bit string | The array lists all [signatures](../guide/maps.md#encode-a-continuum-with-finitely-many-labels) realized by real grades, in any order. Use one bit per column (1 if active), then one per row (1 if inactive). Repeated region names have separate bits. |

For example, `["3/2","2",0]` in the interval's `maps` means the map from $3/2$ to $2$ has rank zero because the only row is inactive at $2$. In [zero.fringe](../examples/basic/zero.fringe) both index lists are empty, so the only signature is the empty string.

## Checking a structure map

[projections.json](expected/projections.json) records how the structure map acts on the columns that span the source space. Index positions start at 1.

| Field | Interpretation |
| --- | --- |
| `file`, `from`, `to` | Example key, source grade $p$ and target grade $q$ |
| `columns` | Indices of the columns active at $p$, in the original matrix |
| `source_rows`, `target_rows` | Indices of the rows active at $p$ and $q$, respectively, in the original matrix |
| `projection` | Positions in `source_rows` that give `target_rows`, in target order |
| `projected_columns` | One vector per entry of `columns`, in that order. Each vector lists coordinates in `target_rows` order. With no target rows, each vector is `[]`. |

For example, in the map from $(2,1)$ to $(5/2,1)$ in [merge.fringe](../examples/interop/merge.fringe), both row lists are `[2]`. The projection is `[1]` because row 2 occupies the first position in the source list.

At the earlier grade $(1,1)$ the columns $(1,1)$ and $(0,1)$ are independent over $\mathbb F_2$. At $(2,1)$ only the second row is active. Both columns therefore map to $(1)$ and their sum maps to zero. A map that sends the first column to zero and the second to $(1)$ also has rank one. Comparing both column images distinguishes these maps. If a reader uses other bases, express the results in the specified row coordinates. Use the same change of basis at a grade for every incoming and outgoing map.

The [SCC2020 presentation](../guide/scc2020.md) describes this merge by a relation. The [comparison example](../guide/approximation.md) checks inclusions at $1/24$ and their failure at $1/25$. The [JSON example](../spec/json.md) shows how row indices and parameter names change on conversion.

## Negative cases

[rejections.json](rejections.json) names every input relative to this directory. Values explain the reason. Diagnostic strings and the precise stage at which an implementation detects a failure may differ.

| Group | Required outcome |
| --- | --- |
| `parse_invalid` | Reject for lexical, grammar, arithmetic, name or layout errors. |
| `geometry_invalid` | The text and data are well formed. A verifier must reject the geometry. |
| `analytic_geometry_invalid` | The syntax is valid. A verifier of RestrictedAnalytic must reject the geometry. |
| `unsupported` | The reader reports an unknown extension or an unsupported extension version and provides no interpreted module. |

In the [analytic counterexample](analytic-invalid/not-up.fringe) the column requires `y >= -rsin(x)`. The grade $(1,-1/2)$ satisfies it because $-\sin(1)<-1/2$. At the greater grade $(2,-1/2)$, `rsin(2)` is zero by the [restriction rule](../spec/languages/restricted-analytic-1.md#restricted-functions). The inequality fails there, violating upward closure.

Report an attempted check that reaches a resource limit as `unresolved`. Count skipped and unresolved checks separately from passes.
