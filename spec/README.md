# Fringe specifications and grammars

Which grades have a map between them? The **grading domain** gives their order. Which columns and rows are active at a grade? Their regions answer that question, and the **region language** tells us how to read each expression. The **Fringe core** uses those answers to compute the spaces and maps.

Each specification explains the meaning and validity of the records it covers. Its grammar gives their syntax in **Extended Backus–Naur Form (EBNF)**. For example, the core grammar accepts a positive integer after `field Fp`. The core specification requires a prime, so `field Fp 5` is valid and [`field Fp 15`](../conformance/invalid/composite.fringe) is invalid.

## Core

Every file uses the [core specification](fringe.md) and [core grammar](fringe.ebnf). For any poset $P$, the core assigns an upset to each column and a downset to each row. At a grade $p$ the [active submatrix](fringe.md#the-vector-space-at-a-grade) gives the space. For $p\le q$ the [structure map](fringe.md#the-structure-map-between-grades) keeps the coordinates whose rows are active at $q$.

## Grading domains

Read the **entire first record**. It determines which preamble records follow the field and how they specify the poset.

| Header | Grading domain | Grades and order | Grammar |
| --- | --- | --- | --- |
| `fringe` | [Real](domains/real.md) | Real tuples in the declared coordinate order, compared coordinatewise | [domains/real.ebnf](domains/real.ebnf) |
| `fringe lattice` | [Integer lattice](domains/lattice.md) | Integer tuples in the declared coordinate order, compared coordinatewise | [domains/lattice.ebnf](domains/lattice.ebnf) |
| `fringe finite` | [Finite](domains/finite.md) | Vertices with names or indices, compared by equality and directed paths | [domains/finite.ebnf](domains/finite.ebnf) |

## Selecting a language

Each domain has a default region language. The selection applies to all definitions in the file, even unused ones.

| Domain | Region language | How to select it | Grammar |
| --- | --- | --- | --- |
| Real | [PolynomialQQ](languages/polynomial-qq.md) | Omit `requires`. | [languages/polynomial-qq.ebnf](languages/polynomial-qq.ebnf) |
| Real | [RestrictedAnalytic](languages/restricted-analytic.md) | Write `requires fringe.restricted-analytic` immediately after `parameters`. | [languages/restricted-analytic.ebnf](languages/restricted-analytic.ebnf) |
| Integer lattice | [Flange](languages/flange.md) | The header `fringe lattice` selects it. A `requires` record is invalid. | [languages/flange.ebnf](languages/flange.ebnf) |
| Finite | [Finite](languages/finite.md) | The header `fringe finite` selects it. A `requires` record is invalid. | [languages/finite.ebnf](languages/finite.ebnf) |

RestrictedAnalytic accepts every PolynomialQQ formula and adds three restricted functions and real quantification. Its grammar specifies the rules to replace in the PolynomialQQ grammar.

## Where the grammars meet

Start with `document` in [fringe.ebnf](fringe.ebnf). The domain grammar selected by the header supplies `grades_and_regions`, which covers the preamble and all region definitions. Use exactly one domain grammar. The core supplies `field` and the prefix `region` *name* `=` through the rule `definition`. A domain with a finite index set can also use `family_definition`. The region language supplies the expression that follows. The core then reads `columns`, `rows` and the [matrix](fringe.md#matrices).

All three domains use the core rules for [lists of names](fringe.md#lists-of-names). The finite domain uses `name_list` for named vertices. The real and lattice domains use `nonempty_list` for parameters. The core uses `assignments` for `columns` and `rows`. All three lists allow parentheses so they can span several lines. Only assignments allow [repetitions and family selections](fringe.md#column-and-row-assignments).

### Real parameters

In [two-columns.fringe](../examples/semialgebraic/two-columns.fringe), the real domain declares `parameters x y`. The [real grammar](domains/real.ebnf) uses `definition formula EOL` for each region record. With no `requires` record, PolynomialQQ supplies `formula`.

```text
region early = 4*y < 1
```

The region contains exactly the points $(x,y)$ with $y<1/4$. Decreasing either coordinate preserves that inequality, as [a row requires](fringe.md#4-validity-conditions). Using `early` for a column would be invalid because $(0,0)$ belongs to the region and the greater point $(0,1/4)$ does not.

### Integer parameters

In [strip.fringe](../examples/lattice/strip.fringe), `parameters x y` again names the two coordinates. The header `fringe lattice` makes them integers. The [lattice grammar](domains/lattice.ebnf) uses `definition flange_set EOL`, and the [Flange grammar](languages/flange.ebnf) supplies `flange_set`.

```text
region E = injective(2, *)
```

The first position gives the upper bound $x\le2$. The second leaves $y$ free. Both $(2,-1)$ and $(2,1)$ belong to the region. Decreasing either coordinate keeps a grade in the region, so `E` can label a row.

### Finite posets

In [diamond.fringe](../examples/finite/diamond.fringe), the finite domain declares `vertices s left right t` and gives the pairs that generate the order. The [finite domain grammar](domains/finite.ebnf) uses `definition named_set EOL` because the vertices have names. With a count such as `vertices 5` it uses `definition indexed_set EOL` for an ordinary definition. The [finite language grammar](languages/finite.ebnf) supplies both expressions.

```text
region early = down(left, right)
```

The region contains the two incomparable vertices `left` and `right` and the vertex `s` below them. It excludes `t`, which lies above both. Here following an arrow backward keeps a vertex in the region. This gives the same downward closure that we checked by decreasing coordinates in the other two examples.

In [grid.fringe](../examples/finite/grid.fringe), `vertices 6` also makes the index set `vertices` available. The domain supplies the [order](domains/finite.md#chains-and-grids) and the six indices. The core rule `family_definition` reads `region U[i in vertices] =`. The language rule `family_set` reads `up(i)`, using `i` as a [local vertex index](languages/finite.md#families-on-numbered-vertices). The core expands `columns U[1..2] U[4]` to `columns U_1 U_2 U_4`. This is the same list as in [the explicit file](../examples/finite/grid-expanded.fringe).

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
