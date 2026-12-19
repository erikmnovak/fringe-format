# Region language registry

A **region language** specifies what can follow `=` in a `region` record and what the formula means. For each grade (a tuple of real parameter values), the formula is either true or false. Its region consists of the grades where it is true.

For example, in `region stop = x + y < 2`, the word `region` starts a definition and `stop` is a [name you choose](../fringe.md#names-and-keywords). With `parameters x y`, the formula `x + y < 2` includes $(0,1)$ and excludes $(1,1)$. The line `rows stop` assigns that region to the only row.

The selected language supplies the rule for `formula` in the [Fringe grammar](../fringe.ebnf). The [core](../fringe.md#grades-and-regions) requires a column region to be closed under increases in the parameters and a row region under decreases. The example above is a valid row region. It fails the column condition because $(0,1)\le(1,1)$.

## Selecting a language

| Language | Record after `parameters` | Grammar | Expressive scope |
| --- | --- | --- | --- |
| [PolynomialQQ](polynomial-qq.md) | Omit the language declaration | [Rules](polynomial-qq.ebnf) | Boolean combinations of rational polynomial comparisons, including piecewise linear regions |
| [RestrictedAnalytic](restricted-analytic.md) | `requires fringe.restricted-analytic` | [Additional rules](restricted-analytic.ebnf) | PolynomialQQ plus three restricted analytic functions and real existential quantification |

The [preamble](../fringe.md#2-records) selects one language for every region definition, including unused definitions. In `requires fringe.restricted-analytic`, the first word is a keyword and the second is the registered identifier for RestrictedAnalytic. This language includes the polynomial syntax, so affine and analytic regions can occur together. A reader must use the declared language even when every formula is polynomial.

The order of `requires` records has no effect. [Check the entire preamble](../fringe.md#in-what-order-does-a-reader-check-a-file) before deciding whether the reader supports the language. Repeating an identifier, even an unknown one, or selecting two known region languages is invalid. If the preamble passes these checks, an unrecognized requirement gives [unsupported](../capabilities.md#outcomes). Additional extensions may coexist only if their specifications define the combination.

The `fringe.` prefix is reserved for specifications registered here. Independent publishers should use an identifier under a domain they control. Identifiers name specifications. They are never instructions to fetch a file or run code.

## Defining another language

A new region language must specify its syntax, its mathematical meaning and how a reader can check the results.

1. Choose a distinct [extension identifier](../fringe.md#6-versioning-and-extensions). State which core and which other extensions the language works with.
2. Supply a grammar for `formula`, including tokenization, precedence, name binding and interactions with the core record rules.
3. Define exact values and truth conditions at **every** real grade, including domain boundaries, undefined arguments, constants and quantified variables. Either exclude undefined terms by a decidable syntax rule or assign them an unambiguous total meaning.
4. State which mathematical family is described, which assumptions justify that statement and any restrictions on representation. Preserve order closure and overlap as separate [validity conditions](../fringe.md#5-validity-and-exact-encoding).
5. Specify available decision methods or evidence for membership and global questions. Identify operations for which no decision method is supplied. Follow the [capability rules](../capabilities.md) for unsupported and unresolved cases.
6. Provide complete documents, boundary and structure map expectations, malformed inputs, and at least one well formed input that violates a geometric requirement. Declare which translations preserve the document or the module.

A new language may define its own formula grammar independently of PolynomialQQ. A change to the interpretation of existing formulas requires a new language identifier. A change to the meaning of the matrix field, the ambient order, the image construction or any existing core record requires a new core header.
