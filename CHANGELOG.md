# Changes

## Shorter file header

New documents begin with `fringe` alone. The reference reader still accepts the earlier `fringe 1` header. The formatter always writes `fringe`. Readers released before this change expect the older spelling.

Only the header changes. The core semantics and the versions of region languages stay the same. The sample comparison record now identifies the updated example bytes.

## Region languages and capabilities

The core, [region languages](spec/languages/README.md) and [implementation capabilities](spec/capabilities.md) now have separate normative rules. Existing documents without a language requirement retain PolynomialQQ 1 semantics.

- The optional `requires fringe.restricted-analytic 1` declaration permits restricted exponential, sine, cosine and existential quantification over real variables.
- [Three presentations](examples/README.md#use-restricted-analytic-functions) exercise the new language. A worked example gives two exact descriptions of a compact exponential band.
- The independent reader parses and rewrites these documents. It reports unsupported for analytic computation and for conversion to the polynomial JSON companion. The CLI distinguishes unsupported operations and unresolved attempts in diagnostics while retaining status 3 for both.

## Core version 1

The first specification defines a native text document for a geometric fringe presentation over the product order on real space.

- Rational polynomial formulas include affine and piecewise linear regions, strict inequalities and equality.
- Ordered lists preserve multiplicities. Dense and sparse matrices support the rationals and prime fields.
- Geometry checks distinguish invalid inputs from unsupported semantics and unresolved decisions.
- An optional JSON representation exchanges positional polynomial data. Separate comparison records bind bounds to pairs of files.
- Worked examples, diagrams and conformance cases cover spaces, maps, finite encodings, SCC2020 correspondence and certified PL approximation.

Core and region language versions are independent of downstream package versions.
