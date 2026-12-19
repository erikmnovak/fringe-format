# Design decisions and sources

## The object to exchange

A geometric fringe presentation gives a module as the image of a map from a sum of upset modules to a sum of downset modules. The specification follows the scalar convention in Ezra Miller’s [Data structures for real multiparameter persistence modules](https://arxiv.org/abs/1709.08155), especially Definitions 2.21, 5.1 and 5.4 of version 2. One entry acts by one scalar throughout an overlap, even when the overlap has several components. See also [Homological algebra of modules over posets](https://arxiv.org/abs/2008.00063) for the relation between tameness, encodings and presentations.

The mathematical theory is broader than the file language. In Fringe 1 both the formulas and the scalars have finite exact descriptions. The [signature construction](maps.md) proves finite encodability directly for every valid file. It does not imply that every tame module can be written in this language.

A single sparse matrix is easy to exchange. Its interpretation is easy to lose. The fixed image convention, parameter order, ordered lists with repetitions and full boundary formulas specify what to do with it. A reader can choose an encoding later. The [SCC2020 examples](scc2020.md) show what changes when the same numbers describe a presentation by relations.

## What other formats contributed

| Source | Choice made here |
| --- | --- |
| [TOML 1.0](https://toml.io/en/v1.0.0) and [toml-test](https://github.com/toml-lang/toml-test) | A short text syntax with comments, a readable specification and portable examples with expected successes and failures |
| [XML grammar notation](https://www.w3.org/TR/REC-xml/#sec-notation) | A grammar with explicit repetition and grouping, complemented by rules that need arithmetic or name resolution |
| [glTF extensions](https://github.com/KhronosGroup/glTF/blob/main/extensions/README.md) | A reader can recognize a required capability before interpreting unfamiliar data |
| [GeoParquet](https://github.com/opengeospatial/geoparquet) and [JSON Schema 2020-12](https://json-schema.org/draft/2020-12) | A specification, examples and structural schema kept together. Semantic checks go beyond the schema. |
| [SCC2020 format](https://bitbucket.org/mkerber/chain_complex_format/src/master/) and [archived examples](https://doi.org/10.3217/rxedk-qyq77) | A recognizable first record and a compact matrix block. A separate header prevents readers from confusing images with cokernels. |

These are design precedents. Each language has its own grammar. The [JSON companion](../spec/json.md) follows the data model of [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259.html) with stricter rules for numbers, keys and polynomial data.

## A possible extension for subanalytic regions

The extension point is the region language. The algebra of active positions only needs order closure and membership. Exact global validation and enumeration also need logical decisions. Keeping these operations separate allows an implementation to state precisely which claims it can establish.

For example, a future proposal could study a fixed collection of restricted analytic functions on specified compact boxes, with an exact interpretation outside each box. The proposal would have to settle at least the following questions.

- Which functions, coefficients and domains can a finite file name? How are values at box boundaries defined?
- What is the meaning of equality, comparison and Boolean combinations? Which sets result after substitution and translation?
- How can a reader check order closure, nonempty overlap, and the feasibility of a signature or a proposed approximation bound?
- What evidence may a reader accept if it cannot decide such a question directly? What must remain unresolved?
- Which examples expose a disagreement between exact arithmetic and numerical evaluation near a boundary?

A mathematical description of a class of sets alone supplies no algorithm for those tasks. A generic function callback, a plot or an instruction to evaluate code would leave independent readers without a common semantics. The [required extension rule](../spec/fringe-1.md#6-versioning-and-extensions) lets a core reader stop before that happens. Fringe 1 assigns no subanalytic extension and makes no assumption that one will be adopted.

For a proposed change, see [contributing](../CONTRIBUTING.md).
