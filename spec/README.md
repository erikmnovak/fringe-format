# Fringe specifications and grammars

**Every `.fringe` file uses the Fringe core and one region language.** The core defines the [four parts of the file](../README.md#the-four-parts-of-a-fringe-file) and how the matrix and regions determine a persistence module. The region language defines the formulas that describe those regions.

Each component has a **specification** and a **grammar**. The specification explains what the text means and which conditions make it valid. The grammar uses **Extended Backus–Naur Form (EBNF)** to describe how words and symbols fit together. For example, the core grammar allows a positive integer after `field Fp`. The specification requires a prime, so `field Fp 5` is valid and [`field Fp 15`](../conformance/invalid/composite.fringe) is invalid.

| Component | When it applies | Specification | Grammar (EBNF) |
| --- | --- | --- | --- |
| Fringe core | Every file | [fringe.md](fringe.md) | [fringe.ebnf](fringe.ebnf) |
| PolynomialQQ | Default region language | [polynomial-qq.md](languages/polynomial-qq.md) | [polynomial-qq.ebnf](languages/polynomial-qq.ebnf) |
| RestrictedAnalytic | Selected by `requires fringe.restricted-analytic` | [restricted-analytic.md](languages/restricted-analytic.md) | [restricted-analytic.ebnf](languages/restricted-analytic.ebnf) |

## Where the grammars meet

In [two-columns.fringe](../examples/semialgebraic/two-columns.fringe), the preamble declares `parameters x y`. The file then defines a region with the following line.

```text
region early = 4*y < 1
```

| Text | Which grammar applies? | Meaning |
| --- | --- | --- |
| `region` | Core | Begins a region definition. |
| `early` | Core | The author gives the region this name. |
| `=` | Core | Separates the name from the formula. |
| `4*y < 1` | PolynomialQQ in this file | The region consists of all points $(x,y)$ with $y<1/4$. |

The `region` rule in [fringe.ebnf](fringe.ebnf) leaves the rule for `formula` to the selected language. This file uses [PolynomialQQ](languages/polynomial-qq.md), which allows comparisons of polynomials with rational coefficients.

The core determines how the file can use the resulting set. In `rows everywhere early`, the second row is active exactly when $y<1/4$. Decreasing either coordinate preserves that inequality, as [a row requires](fringe.md#4-validity-conditions). Using `early` for a column would be invalid because $(0,0)$ belongs to the set and the greater point $(0,1/4)$ does not.

## Selecting a language

The [preamble](fringe.md#records) selects one language for every region definition, including unused definitions. It allows at most one `requires` record. Without it the file uses PolynomialQQ. To select RestrictedAnalytic, write `requires fringe.restricted-analytic` immediately after `parameters`. The word `requires` is a core keyword and `fringe.restricted-analytic` is the registered identifier.

RestrictedAnalytic extends the polynomial grammar with three restricted functions and quantification over real variables. It accepts every PolynomialQQ formula. A file that declares RestrictedAnalytic uses that language even if every formula is polynomial.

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

Each identifier selects a region language. A second `requires` record [violates the core grammar](fringe.md#invalid-declarations-and-unknown-extensions), even if it names a different language.

The `fringe.` prefix is reserved for specifications registered here. Independent publishers should use an identifier under a domain they control. Identifiers name specifications. They are never instructions to fetch a file or run code.

## Defining another language

1. Choose a distinct [extension identifier](fringe.md#6-versioning-and-extensions). State which core the language uses.
2. Supply a grammar for `formula`, including tokenization, precedence, name binding and interactions with the core record rules.
3. Define exact values and truth conditions at **every** real grade, including domain boundaries, undefined arguments, constants and quantified variables. Either exclude undefined terms by a decidable syntax rule or assign them an unambiguous total meaning.
4. State which mathematical family is described, which assumptions justify that statement and any restrictions on representation. Preserve order closure and overlap as separate [validity conditions](fringe.md#4-validity-conditions).
5. Give [examples](../examples/README.md) with the expected values at boundaries and the maps between grades. Include a malformed formula and a legal formula whose use violates a geometric condition. For any translations, state whether they preserve the [presentation](fringe.md#7-interchange-and-conformance) or only the module.

A language can define its formula grammar independently of PolynomialQQ. The `formula` rule is the only place where a language extends the core. Changing the interpretation of existing formulas requires a new language identifier. Introducing a new record type or changing the structure or meaning of the core requires a [new core header](fringe.md#changes-to-the-core-and-extensions).
