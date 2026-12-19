# Region language registry

Each language supplies the production `formula` in the [Fringe grammar](../fringe-1.ebnf). Its meaning is a function from the ordered real parameters to a truth value. The [core](../fringe-1.md) uses the resulting sets in the same way for every language.

## Selecting a language

| Language | Version | Record after `parameters` | Grammar | Expressive scope |
| --- | --- | --- | --- | --- |
| [PolynomialQQ](polynomial-qq-1.md) | 1 | No language requirement | [Rules](polynomial-qq-1.ebnf) | Boolean combinations of rational polynomial comparisons, including PL geometry |
| [RestrictedAnalytic](restricted-analytic-1.md) | 1 | `requires fringe.restricted-analytic 1` | [Additional rules](restricted-analytic-1.ebnf) | PolynomialQQ plus three restricted analytic functions and real existential quantification |

Use a single language for all region records, including unused definitions. RestrictedAnalytic includes the polynomial syntax, so affine and analytic regions can occur together. A reader must use the declared language even when all formulas happen to be polynomials. Guessing from the body could cause different readers to assign different meanings to the same bytes.

Read the required identifiers and versions as a set. Ordering confers no precedence. Repeating an identifier or selecting two known region languages is invalid. An unknown identifier or version is unsupported. Additional extensions may coexist only if their specifications define the combination. No other extensions are assigned here. The identifier `org.example.restricted` in the negative tests is deliberately unassigned.

The `fringe.` prefix is reserved for specifications registered here. Independent publishers should use an identifier under a domain they control. Identifiers name specifications. They are never instructions to fetch a file or run code.

## Defining another language

A specification must give independent readers enough information to agree on each of the following.

1. Give the required identifier and integer version, its applicable core version, compatible extensions and how to select it.
2. Supply a grammar for `formula`, including tokenization, precedence, name binding and interactions with the core record rules.
3. Define exact values and truth conditions at **every** real grade, including domain boundaries, undefined arguments, constants and quantified variables. Either exclude undefined terms by a decidable syntax rule or assign them an unambiguous total meaning.
4. State which mathematical family is described, which assumptions justify that statement and any restrictions on representation. Preserve order closure and overlap as separate [validity conditions](../fringe-1.md#5-validity-and-exact-encoding).
5. Specify available decision methods or evidence for membership and global questions. Identify operations for which no decision method is supplied. Follow the [capability rules](../capabilities.md) for unsupported and unresolved cases.
6. Provide complete documents, boundary and structure map expectations, malformed inputs, and at least one well formed input that violates a geometric requirement. Declare which translations preserve the document or the module.

A new language can use its own formula grammar. It need not reduce to polynomials or extend the polynomial grammar. It cannot enlarge the matrix field, alter the ambient order, change the image construction or reinterpret existing files. Those require a new core version. Changing an existing language's interpretation requires a new language version.
