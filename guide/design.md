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

## Analytic regions and tameness

[RestrictedAnalytic 1](../spec/languages/restricted-analytic-1.md) gives three restricted functions a precise meaning on and off the closed interval $[-1,1]$. It also includes real quantification. Each operation is definable in the real field expanded by restricted analytic functions. The definable sets of that structure are the globally subanalytic sets. See [Opris, slide 3](https://www.math.uni-konstanz.de/~krapp/RAGMT/RAGMT_Opris.pdf#page=3) for the restriction convention and the identification.

The [exponential band](subanalytic.md) is a compact example. It has a particular finite fringe presentation. Once an author supplies a finite list of upsets, downsets and coefficients, the signature construction needs no compactness hypothesis. Existence of a suitable presentation starting from a differently specified module is a separate mathematical question.

In [Miller, Definition 2.15 and Theorem 6.12](https://arxiv.org/pdf/2008.00063), the general class of sets has closure hypotheses for the relevant finiteness results. The subanalytic assertion of the theorem assumes compact support and excludes item 9. A format for writing a particular presentation need not settle those hypotheses for an entire class of modules.

## What a new language adds

The [registry](../spec/languages/README.md) specifies how to add another class of regions without changing the core. A fixed vocabulary can express an exact set without supplying an algorithm for every question about it. This is why [parsing, membership and global verification](../spec/capabilities.md) are separate capabilities.

There are only countably many finite text files. Even the intervals $[a,a+1]$ give uncountably many distinct supports as $a$ varies over the reals. A general framework can admit additional languages while each file still needs a finite, unambiguous description. Arbitrary callbacks and plots do not give independent readers that guarantee.

For a proposed change, see [contributing](../CONTRIBUTING.md).
