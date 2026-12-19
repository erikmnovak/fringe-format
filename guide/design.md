# Design decisions and sources

## The object to exchange

A geometric fringe presentation gives a module as the image of a map from a sum of upset modules to a sum of downset modules. The specification follows the scalar convention in Ezra Miller’s [Data structures for real multiparameter persistence modules](https://arxiv.org/abs/1709.08155), especially Definitions 2.21, 5.1 and 5.4 of version 2. One entry acts by one scalar throughout an overlap, even when the overlap has several components. See also [Homological algebra of modules over posets](https://arxiv.org/abs/2008.00063) for the relation between tameness, encodings and presentations.

Each file specifies finitely many regions and a matrix of exact scalars. The [signature construction](maps.md) turns those data into a finite encoding.

A matrix with a single entry of 1 gives a line when we take its image and zero when we take its cokernel. The [SCC2020 examples](scc2020.md) show how to pass from a quotient to an image while preserving the module. Fringe records the parameter order, the two ordered lists with their repetitions, the region formulas and the matrix.

## What other formats contributed

| Source | Choice made here |
| --- | --- |
| [TOML 1.0](https://toml.io/en/v1.0.0) and [toml-test](https://github.com/toml-lang/toml-test) | A short text syntax with comments, a readable specification and portable examples with expected successes and failures |
| [XML grammar notation](https://www.w3.org/TR/REC-xml/#sec-notation) | A grammar with explicit repetition and grouping, complemented by rules that need arithmetic or name resolution |
| [glTF extensions](https://github.com/KhronosGroup/glTF/blob/main/extensions/README.md) | A reader can recognize a required capability before interpreting unfamiliar data |
| [GeoParquet](https://github.com/opengeospatial/geoparquet) and [JSON Schema 2020-12](https://json-schema.org/draft/2020-12) | A specification, examples and structural schema kept together. Semantic checks go beyond the schema. |
| [SCC2020 format](https://bitbucket.org/mkerber/chain_complex_format/src/master/) and [archived examples](https://doi.org/10.3217/rxedk-qyq77) | A recognizable first record and a compact matrix block. A separate header prevents readers from confusing images with cokernels. |

The [JSON companion](../spec/json.md) follows the data model of [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259.html) with stricter rules for numbers, keys and polynomial data.

## Analytic regions and tameness

[RestrictedAnalytic](../spec/languages/restricted-analytic-1.md) gives three restricted functions a precise meaning on and off the closed interval $[-1,1]$. It also includes real quantification. Each operation is definable in the real field expanded by restricted analytic functions. The definable sets of that structure are the globally subanalytic sets. See [Opris, slide 3](https://www.math.uni-konstanz.de/~krapp/RAGMT/RAGMT_Opris.pdf#page=3) for the restriction convention and the identification.

The [exponential band](subanalytic.md) has compact support. To encode it from the given presentation we record which columns are active and which rows are inactive. The same construction works for unbounded supports because the number of bits depends only on the number of rows and columns.

When does a tame module admit a finite fringe presentation? In [Ezra Miller’s treatment of modules over posets](https://arxiv.org/pdf/2008.00063), Definition 2.15 gives the closure conditions on the class of sets. The subanalytic assertion of Theorem 6.12 assumes compact support and excludes item 9.

## What a new language adds

The [registry](../spec/languages/README.md) specifies how to add another class of regions. A language defines the truth of a formula at every real grade. A reader lists its support for [parsing, membership and global verification](../spec/capabilities.md) separately.

A finite description places a limit on what a language can express. The intervals $[a,a+1]$ have distinct supports for every real $a$, so there are uncountably many of them. There are only countably many finite text files. Even this family of intervals contains modules with no finite description in a fixed file language.

For a proposed change, see [contributing](../CONTRIBUTING.md).
