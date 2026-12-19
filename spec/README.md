# Fringe specifications and grammars

[File format manual](../FORMAT.md) · [Core](#core) · [Grading domains](#grading-domains) · [Large finite posets](#large-finite-posets) · [Region languages](#selecting-a-language) · [Extensions](#extension-identifiers)

Every file uses the Fringe core, one grading domain and one region language. The header selects the domain. For real grades, an optional `requires` record after `parameters` selects the language. The default is PolynomialQQ.

## Core

The [core specification](fringe.md) and [core grammar](fringe.ebnf) apply to all three headers.

| Look up | Rules |
| --- | --- |
| File layout | [Required records and their order](fringe.md#records) · [Numbers, lines and comments](fringe.md#numbers-lines-and-comments) |
| Names | [Identifiers and reserved words](fringe.md#names-and-keywords) · [Lists across several lines](fringe.md#lists-of-names) |
| `field` | [Rationals and prime fields](fringe.md#records) · [Permitted matrix entries](fringe.md#matrices) |
| `region` | [Ordinary definitions](fringe.md#region-expressions) · [Families and generated names](fringe.md#families-of-regions) |
| `columns` and `rows` | [Assignment order, repetitions and selectors](fringe.md#column-and-row-assignments) |
| `matrix` | [Dense, sparse, identity, diagonal and constant forms](fringe.md#matrices) · [Row and column orientation](fringe.md#matrix-orientation) |
| Validity | [Upsets, downsets and overlap for nonzero entries](fringe.md#4-validity-conditions) |
| Mathematical meaning | [Vector spaces](fringe.md#the-vector-space-at-a-grade) · [Support](fringe.md#support-of-the-module) · [Structure maps](fringe.md#the-structure-map-between-grades) · [Fringe presentation](fringe.md#the-fringe-presentation) |
| Reading and writing files | [Preserving a presentation](fringe.md#7-interchange-and-conformance) · [Unknown extensions](fringe.md#invalid-declarations-and-unknown-extensions) · [Conformance tests](../conformance/README.md) |

## Grading domains

The complete header determines which records follow the field declaration.

| Header | Domain | Preamble and order | Grammar |
| --- | --- | --- | --- |
| `fringe` | [Real](domains/real.md) | [Parameters and optional `requires`](domains/real.md#1-records) · [Order on real tuples](domains/real.md#2-the-order-on-grades) | [real.ebnf](domains/real.ebnf) |
| `fringe lattice` | [Integer lattice](domains/lattice.md) | [Parameters](domains/lattice.md#1-records) · [Order on integer tuples](domains/lattice.md#2-the-order-on-grades) · [Bounds](domains/lattice.md#3-coordinates-and-bounds) | [lattice.ebnf](domains/lattice.ebnf) |
| `fringe finite` | [Finite poset](domains/finite.md) | [Vertex names or a count](domains/finite.md#vertex-names-and-indices) · [Pairs, paths and cycles](domains/finite.md#2-the-order-on-the-vertices) | [finite.ebnf](domains/finite.ebnf) |

### Large finite posets

In [indexed-20000.fringe](../examples/finite/indexed-20000.fringe), `vertices 20000` declares 20,000 vertices and the matrix has one column and one row. The [chain example](../FORMAT.md#a-chain-of-20000-vertices) uses the same vertex count with 20,000 columns and 20,000 rows.

| Convention | Rule | Example |
| --- | --- | --- |
| Order all numbered vertices | [`relations chain` and `relations grid`](domains/finite.md#chains-and-grids) | [Product of chains](../examples/finite/grid.fringe) |
| Combine explicit pairs and ranges | [Count records before expanding `chain` and `pairs`](domains/finite.md#combining-chains-and-pairs) | [Four records giving seven pairs](../examples/finite/grid-generators.fringe) |
| Define one region per vertex | [Index set](domains/finite.md#indexing-regions-by-vertices) · [Local index in `up` or `down`](languages/finite.md#families-on-numbered-vertices) | [`region U[i in vertices] = up(i)`](../examples/finite/chain-20000.fringe) |
| Select or repeat family members | [Expand selectors before repetitions](fringe.md#column-and-row-assignments) | [`U[02..3]*2`](../examples/finite/family-order.fringe) |
| Repeat a single region | [Multiplicities on every domain](fringe.md#column-and-row-assignments) | [`everywhere*20000`](../examples/finite/constant-20000.fringe) |

## Selecting a language

One language governs every region definition in a file, including unused definitions. Only the real domain allows `requires`.

| Region language | Selection | Expression rules | Grammar |
| --- | --- | --- | --- |
| [PolynomialQQ](languages/polynomial-qq.md) | `fringe` without `requires` | [Rational coefficients, comparisons and precedence](languages/polynomial-qq.md#2-syntax) | [polynomial-qq.ebnf](languages/polynomial-qq.ebnf) |
| [RestrictedAnalytic](languages/restricted-analytic.md) | `fringe` with `requires fringe.restricted-analytic` immediately after `parameters` | [Restricted functions](languages/restricted-analytic.md#restricted-functions) · [`exists`](languages/restricted-analytic.md#real-quantification) · [Variable scope](languages/restricted-analytic.md#4-validity-conditions) | [restricted-analytic.ebnf](languages/restricted-analytic.ebnf) |
| [Flange](languages/flange.md) | `fringe lattice` | [`flat`, `injective` and free coordinates](languages/flange.md#2-syntax) · [Overlap of bounds](languages/flange.md#4-validity-and-overlap) | [flange.ebnf](languages/flange.ebnf) |
| [Finite](languages/finite.md) | `fringe finite` | [`up`, `down` and constants](languages/finite.md#3-mathematical-meaning) · [Overlap by paths](languages/finite.md#4-validity-and-overlap) | [finite.ebnf](languages/finite.ebnf) |

## Where the grammars meet

The grammars give the syntax in Extended Backus–Naur Form (EBNF). The specifications also give the conditions for validity. For example, the core grammar accepts a positive integer after `field Fp`. The specification requires a prime, so `field Fp 5` is valid and [`field Fp 15`](../conformance/invalid/composite.fringe) is invalid.

Start with `document` in [fringe.ebnf](fringe.ebnf). The domain grammar supplies `grades_and_regions` for the preamble and region definitions. It uses the core rules for `field`, names and the part of a definition up to `=`. The region language supplies the expression after `=`. The core finishes the file with `columns`, `rows` and `matrix`.

### Real parameters

The [real grammar](domains/real.ebnf) uses `definition formula EOL`. In [`region early = 4*y < 1`](../examples/semialgebraic/two-columns.fringe), PolynomialQQ supplies `formula`. For RestrictedAnalytic, start with [PolynomialQQ](languages/polynomial-qq.ebnf) and apply the [replacement rules](languages/restricted-analytic.ebnf) for `primary` and `condition`, with the additional rule `function`.

### Integer parameters

The [lattice grammar](domains/lattice.ebnf) uses `definition flange_set EOL`. In [`region E = injective(2, *)`](../examples/lattice/strip.fringe), the [Flange grammar](languages/flange.ebnf) supplies `flange_set`. The [parameter order](domains/lattice.md#3-coordinates-and-bounds) determines which coordinate has upper bound 2.

### Finite posets

The [finite domain grammar](domains/finite.ebnf) chooses one of three expression rules from the [finite language grammar](languages/finite.ebnf).

| Vertex declaration | Definition | Expression rule |
| --- | --- | --- |
| `vertices s left right t` | [`region early = down(left, right)`](../examples/finite/diamond.fringe) | `named_set` |
| `vertices 5` | [`region V = up(4)`](../examples/finite/branches-indexed.fringe) | `indexed_set` |
| `vertices 6` | [`region U[i in vertices] = up(i)`](../examples/finite/grid.fringe) | `family_set` |

For the last row, the core rule `family_definition` reads `region U[i in vertices] =` and the local index `i` occurs in `up(i)`. The assignment `columns U[1..2] U[4]` expands to `columns U_1 U_2 U_4`, as in the [explicit file](../examples/finite/grid-expanded.fringe).

### One region in two languages

In [irrational.fringe](../examples/semialgebraic/irrational.fringe), the parameter is `x` and we name the column region `right`. The following **PolynomialQQ** definition describes $[\sqrt{2},\infty)$ because $x\ge0$ selects the positive branch of $x^2\ge2$.

```text
region right = x >= 0 and x^2 >= 2
```

For the **RestrictedAnalytic** version, add `requires fringe.restricted-analytic` after `parameters x` and replace the definition of `right` with this one.

```text
region right = exists(t, t > 0 and t^2 == 2 and t <= x)
```

The only positive real number $t$ with $t^2=2$ is $\sqrt{2}$. Thus a value of `t` satisfying all three conditions exists exactly when $\sqrt{2}\le x$. The variable `t` is local to `exists`. The file still has just one parameter.

Both files use the same column assignment.

```text
columns right
```

The row and matrix entries stay the same. The two files describe the same module but differ in the [language recorded in the presentation](fringe.md#7-interchange-and-conformance).

## Extension identifiers

A `requires` record selects a region language by its [identifier](fringe.md#6-versioning-and-extensions). The `fringe.` prefix is reserved for specifications registered here. Independent publishers should use an identifier under a domain name they control. Identifiers name specifications. They are never instructions to fetch a file or run code.

## Defining another grading domain

1. Choose a distinct complete header. Specify the preamble records that describe the grades and which declarations identify the same domain data.
2. Define equality and comparison of grades. Show that the resulting order is reflexive, transitive and antisymmetric. State how the declarations determine the labels available to region expressions.
3. Specify a default region language and how any alternatives are selected. Supply a grammar for `grades_and_regions` using the shared `field` and `definition` rules. Identify the expression rules supplied by each language. If the domain uses `family_definition`, specify the name, size and indexing of each available finite index set and where a local index can occur.
4. Give complete files and checks for the order, region membership, spaces and maps. Include incomparable grades when the domain admits them and examples of invalid declarations.

## Defining another language

1. Specify the compatible grading domain and how the language is selected. Choose a distinct [extension identifier](#extension-identifiers) if the domain uses `requires`.
2. Supply the expression grammar expected by the domain. Include tokenization, precedence, name binding and interaction with the [record rules](fringe.md#numbers-lines-and-comments).
3. Define membership at every grade, including boundaries. Where the language uses functions, specify their values and domains. Either exclude undefined terms by a decidable syntax rule or give them an unambiguous total meaning.
4. State which sets the language describes and justify the claim. The [closure and overlap conditions](fringe.md#4-validity-conditions) apply to the resulting sets.
5. Give [examples](../examples/README.md) with expected membership and maps. Include a malformed expression and a legal expression whose use violates a validity condition. For translations, state whether they preserve the [presentation](fringe.md#7-interchange-and-conformance) or only the module.

A language can change how a set is written while keeping the grading domain fixed. Changes to the order on grades belong to the domain. Changes to the interpretation of the matrix or structure maps belong to the [core](fringe.md#changes-to-the-core-and-extensions).
