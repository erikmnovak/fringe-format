# Region language registry

A **region language** specifies what can follow `=` in a `region` record and what the formula means. For each grade (a tuple of real parameter values), the formula is either true or false. Its region consists of the grades where it is true.

For example, in `region stop = x + y < 2`, the word `region` starts a definition and `stop` is a [name you choose](../fringe-1.md#names-and-keywords). With `parameters x y`, the formula `x + y < 2` includes $(0,1)$ and excludes $(1,1)$. The line `rows stop` assigns that region to the only row.

The selected language supplies the rule for `formula` in the [Fringe grammar](../fringe-1.ebnf). The [core](../fringe-1.md#grades-and-regions) requires a column region to be closed under increases in the parameters and a row region under decreases. The example above is a valid row region. It fails the column condition because $(0,1)\le(1,1)$.

## Selecting a language

| Language | Version | Record after `parameters` | Grammar | Expressive scope |
| --- | --- | --- | --- | --- |
| [PolynomialQQ](polynomial-qq-1.md) | 1 | No language requirement | [Rules](polynomial-qq-1.ebnf) | Boolean combinations of rational polynomial comparisons, including piecewise linear regions |
| [RestrictedAnalytic](restricted-analytic-1.md) | 1 | `requires fringe.restricted-analytic 1` | [Additional rules](restricted-analytic-1.ebnf) | PolynomialQQ plus three restricted analytic functions and real existential quantification |

The [preamble](../fringe-1.md#2-records) selects the language for the region definitions that follow. In `requires fringe.restricted-analytic 1`, the identifier `fringe.restricted-analytic` and the version `1` select RestrictedAnalytic. Use the same language for all region records, including unused definitions. RestrictedAnalytic includes the polynomial syntax, so affine and analytic regions can occur together. A reader must use the declared language even when every formula is polynomial.

Read the required identifiers and versions as a set. Ordering confers no precedence. Repeating an identifier or selecting two known region languages is invalid. An unknown identifier or version is unsupported. Additional extensions may coexist only if their specifications define the combination. No other extensions are assigned here. The [example with `org.example.restricted`](../../conformance/unsupported/required-extension.fringe) uses an unassigned identifier.

The `fringe.` prefix is reserved for specifications registered here. Independent publishers should use an identifier under a domain they control. Identifiers name specifications. They are never instructions to fetch a file or run code.

## Defining another language

A new region language must specify its syntax, its mathematical meaning and how a reader can check the results.

1. Give the `requires` identifier and positive integer version, the applicable core version and the compatible extensions.
2. Supply a grammar for `formula`, including tokenization, precedence, name binding and interactions with the core record rules.
3. Define exact values and truth conditions at **every** real grade, including domain boundaries, undefined arguments, constants and quantified variables. Either exclude undefined terms by a decidable syntax rule or assign them an unambiguous total meaning.
4. State which mathematical family is described, which assumptions justify that statement and any restrictions on representation. Preserve order closure and overlap as separate [validity conditions](../fringe-1.md#5-validity-and-exact-encoding).
5. Specify available decision methods or evidence for membership and global questions. Identify operations for which no decision method is supplied. Follow the [capability rules](../capabilities.md) for unsupported and unresolved cases.
6. Provide complete documents, boundary and structure map expectations, malformed inputs, and at least one well formed input that violates a geometric requirement. Declare which translations preserve the document or the module.

A new language may define its own formula grammar independently of PolynomialQQ. Changes to the matrix field, the ambient order, the image construction or the interpretation of existing core records require a new core version. Changing an existing language's interpretation requires a new language version.
