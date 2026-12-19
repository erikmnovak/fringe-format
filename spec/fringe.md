# Fringe specification

A `.fringe` file specifies a persistence module $M$ by a finite **fringe presentation**. The file gives a field $k$, an ordered list of real parameters, a matrix $A$ over $k$ and one region in parameter space for each column and each row of $A$. At each point in parameter space the regions select a submatrix. Its column span is the vector space assigned to that point. The rules in §1 determine how vectors map between these spaces.

| Layer | Normative rules | What it determines |
| --- | --- | --- |
| Fringe core | This page and the [core grammar](fringe.ebnf) | How the field, order, regions and matrix determine the spaces and maps |
| Region language | [Registry](languages/README.md), selected grammar and its semantics | Which formulas are legal and the exact sets they denote |
| Implementation capabilities | [Conformance rules](capabilities.md) | What a reader can parse, evaluate, verify, encode or exchange and how to report a limitation |

The default language describes semialgebraic regions defined over the rationals, including piecewise linear (PL) regions. An optional language describes a family of globally subanalytic regions. The core imposes order and overlap conditions on the regions (§5). The selected language determines which of those regions have finite descriptions (§3).

Sections 1 through 7 and the rules linked in the table are normative. Worked examples illustrate the rules.

## A complete file

The numbered comments in [two-columns.fringe](../examples/semialgebraic/two-columns.fringe) mark the [four parts of the file](#2-records). The preamble names the parameters `x` and `y`, so each **grade** is a point $(x,y)$ of $\mathbb R^2$. We choose the region names `U`, `everywhere` and `early`. The keyword `true` makes `everywhere` the entire plane.

```text
# 1. Preamble
fringe
field Q
parameters x y

# 2. Region definitions
region U = x >= -1 and y >= 0 and (x >= 0 or y >= x^2)
region everywhere = true   # We chose everywhere for the whole plane.
region early = 4*y < 1     # We chose early for the region y < 1/4.

# 3. Column and row assignments
columns U U                # Both columns use the region named U.
rows everywhere early

# 4. Matrix entries
matrix dense
  1  1
  1 -1
```

The assignments give the shape of $A$ before we read its entries. Each occurrence of `U` in `columns U U` specifies a column. The first row uses `everywhere` and the second uses `early`. The keyword `dense` therefore tells us to read two rows of two entries each.

At $p=(-1/4,1/16)$ both columns and both rows are active because their regions contain $p$. The columns $(1,1)$ and $(1,-1)$ span $\mathbb Q^2$. At $q=(0,1/4)$ the second row is inactive because $4y=1$, so the submatrix is the single row $[1,1]$. Its columns span $\mathbb Q$. The structure map from $p$ to $q$ is $(a,b)\mapsto a$.

Changing `field Q` to `field Fp 2` makes the columns equal at $p$ because $-1=1$ in $\mathbb F_2$. The dimension there drops to one. The inequalities still use real arithmetic. Changing only `4*y < 1` to `4*y <= 1` in the original file keeps both rows at $q$, so the map becomes the identity on $\mathbb Q^2$.

## 1. Mathematical meaning

### Grades and regions

For $n$ parameters a **grade** $p$ is an element of $\mathbb R^n$ in the declared coordinate order. Write $p\le q$ if $p_\ell\le q_\ell$ for every coordinate $\ell$. A **region** is a subset of this parameter space. All vector spaces and linear maps use the field $k$ declared in the file.

Fringe numbers positions in every ordered list from **1**, including parameters, rows and columns. Let $A$ be the matrix in the file, with $m$ rows and $r$ columns. The file lists the following regions in matrix order.

- Column $i$ has an **upset** $U_i$. If $p\in U_i$ and $p\le q$, then $q\in U_i$.
- Row $j$ has a **downset** $D_j$. If $q\in D_j$ and $p\le q$, then $p\in D_j$.

A column or row is **active** at $p$ if its region contains $p$. Let $I_p$ be the ordered list of active column indices and $J_p$ the ordered list of active row indices. Distinct positions remain distinct even when they refer to the same region.

### The vector space at a grade

For a list $I$ of indices, $k^I$ denotes the space of tuples with one coordinate in $k$ per index. Restrict $A$ to the rows in $J_p$ and the columns in $I_p$. The resulting matrix defines a linear map

```math
A_p=A[J_p,I_p]:k^{I_p}\longrightarrow k^{J_p}.
```

The input $u$ gives a coefficient for each active column. The output coordinate for row $j\in J_p$ is $\sum_{i\in I_p} A_{ji}u_i$. The space of the module at $p$, also called its **stalk**, consists of all possible outputs.

```math
M_p=\mathrm{im}(A_p)=\{A_p u:u\in k^{I_p}\}.
```

Equivalently, $M_p$ is the span of the columns of $A_p$ in the ambient space $k^{J_p}$. Two coefficient tuples $u,v$ give the same vector precisely when $A_p(u-v)=0$. Thus the number of active columns counts input coefficients, and the number of active rows counts output coordinates. The dimension of $M_p$ is the rank of $A_p$. If either list is empty, $M_p$ is zero.

### The structure map between grades

For $p\le q$ the two closure conditions give $I_p\subseteq I_q$ and $J_q\subseteq J_p$. Let $P_{pq}:k^{J_p}\to k^{J_q}$ be the coordinate projection that keeps the entries indexed by $J_q$. The **structure map** of $M$ is

```math
M(p\le q):M_p\longrightarrow M_q,\qquad v\longmapsto P_{pq}v.
```

Indeed, projecting column $i$ of $A_p$ gives column $i$ of $A_q$, with $i$ here denoting its original position in $A$. Hence the projected vector lies in $M_q$ and depends only on $v$, even if several inputs produce $v$. For $p=q$ the projection is the identity. For $p\le q\le s$, projecting first to $J_q$ and then to $J_s$ keeps exactly the coordinates in $J_s$. These two laws make the spaces and maps a **persistence module**. Incomparable grades have no prescribed structure map in either direction.

### The fringe presentation

For an upset or downset $S$, its **indicator module** $k[S]$ has space $k$ at grades in $S$ and zero elsewhere. Its maps are identities between comparable grades in $S$ and zero otherwise. Each column indexes one summand of the source below, and each row indexes one summand of the target.

```math
\Phi:\bigoplus_{i=1}^r k[U_i]\longrightarrow\bigoplus_{j=1}^m k[D_j],
\qquad M=\mathrm{im}(\Phi).
```

The component from summand $i$ to summand $j$ multiplies by $A_{ji}$ on the whole intersection $U_i\cap D_j$, including every component of a disconnected intersection. It is zero elsewhere. A nonzero entry requires a nonempty intersection.

At $p$ the map $\Phi$ is represented by $A_p$. For $p\le q$, the source extends input tuples by zero on new columns, and the target projects onto the rows in $J_q$. Multiplying after extension gives the same result as projecting after multiplication, since both use exactly $A[J_q,I_p]$. Thus $\Phi$ commutes with the structure maps. Its image as a map of modules has exactly the spaces and maps above.

## 2. Records

A file contains one presentation with one unnamed matrix. We use $A$ for the matrix in equations. The records fall into four parts and must appear in the order below. The numbered comments and blank lines in the [example](#a-complete-file) are optional. After removing comments and blank lines, the first record must be the single word `fringe`. Apply the [grammar](fringe.ebnf) to logical records.

In the Record column, words and symbols in monospace, such as `region` and `=`, appear literally in the file. Italics mark what you supply, such as a *name* or a *formula*. An ellipsis indicates that a list can continue.

| Part | Record | Meaning |
| --- | --- | --- |
| 1. Preamble | `fringe` | Identifies the format. |
| | `field Q` or `field Fp` *p* | Rationals or the prime field of order $p$. Supply the prime as an integer. |
| | `parameters` *name …* | Choose one or more distinct parameter names in coordinate order. Their number is the dimension of the parameter space. |
| | `requires` *identifier* | Give one record per required extension. Use its [published identifier](languages/README.md#selecting-a-language). Omit this record if no extension is required. See [§6](#6-versioning-and-extensions). |
| 2. Region definitions | `region` *name* `=` *formula* | Name the set of grades satisfying the formula. Give one record per definition. This part can be empty. |
| 3. Column and row assignments | `columns` *name …* | Use a declared region name for each column. The name at position $i$ specifies the upset $U_i$. |
| | `rows` *name …* | Use a declared region name for each row. The name at position $j$ specifies the downset $D_j$. |
| 4. Matrix entries | `matrix dense` or `matrix sparse` *N* | List all entries by row, or supply the count *N* followed by exactly *N* nonzero entries. See [§4](#4-matrices). |

The [zero example](../examples/basic/zero.fringe) has no region definitions. The records `columns` and `rows` are still required. Both lists are empty, so the matrix has zero rows and zero columns. Its final record is `matrix sparse 0`.

### Names and keywords

In `region early = 4*y < 1`, the keyword `region` starts a definition. The author chooses `early` as a name for the set and uses the parameter `y` declared by `parameters x y`. In `rows everywhere early`, the second name refers back to that definition. Renaming `early` in the definition and all its references leaves the module unchanged. A writer preserving the original [presentation](#7-interchange-and-conformance) must retain the names.

Some words are **keywords** only in particular positions. After `matrix` the only choices are `dense` and `sparse`. Where the grammar calls for a name, either word is legal. For example, after `region dense = true`, the line `rows dense` uses the region named `dense` while `matrix dense` still specifies how to read the entries.

The five **reserved words** (`true`, `false`, `and`, `or`, `not`) cannot name a parameter, a region or a bound variable. Names and keywords are case sensitive. A name starts with an ASCII letter or underscore and continues with zero or more ASCII letters, digits or underscores.

Parameter names and region names have separate scopes. The only free variables in a region formula are declared parameters. A language may bind auxiliary variables within a formula. Region definitions cannot refer to other regions, so their order does not matter.

The file may contain zero or more region definitions. Define each region name exactly once. A name may occur any number of times in either list or go unused. Each occurrence specifies a separate column or row, even when the entries agree.

### Numbers, lines and comments

Unsigned integers use ASCII decimal digits. Leading zeros are allowed.

Use UTF-8 without a byte order mark or NUL. Outside comments only printable ASCII, tabs and the stated line endings are allowed. Ignore leading and trailing tabs and spaces. Separate fields within a header, a list or a matrix row by one or more spaces or tabs. A `#` begins a comment through the end of the physical line. Blank lines are ignored. LF and CRLF are supported. A region formula continues onto subsequent physical lines while parentheses remain open. Write one logical record per line otherwise. Join continued lines with a space. A final newline is optional. A lone carriage return is invalid.

## 3. Exact formulas

A region consists of all grades where its formula is true. The language must give each well formed formula a definite truth value at every real grade. This requirement concerns the meaning of a formula, even when a particular reader cannot compute that value. Variables bound inside the formula are local to it. Only the declared parameters give coordinates of a grade.

The [region language registry](languages/README.md) determines the grammar of `formula` in the [core grammar](fringe.ebnf). Select one language for the entire document. No declaration means [PolynomialQQ](languages/polynomial-qq.md). For [RestrictedAnalytic](languages/restricted-analytic.md), insert `requires fringe.restricted-analytic` after the parameters. See §6 for unknown or conflicting requirements.

| Formula | Where it is legal | Set described |
| --- | --- | --- |
| `x + y < 2` | Both languages | Open half plane |
| `x > 0 and y > 0 and x*y >= 1` | Both languages | Positive quadrant on or above the hyperbola |
| `exists(t, 0 <= t and t <= 1 and t <= x and rexp(-t) <= y)` | RestrictedAnalytic | Upward closure of the arc $y=e^{-x}$ for $0\le x\le1$ |

The last formula defines the column region in [a complete subanalytic presentation](../examples/subanalytic/projected-arc.fringe). It is an upset because any $t$ satisfying $t\le x$ and $e^{-t}\le y$ still satisfies those inequalities after either coordinate increases. The closure test applies to the region defined by the whole formula. Its individual clauses can fail that test.

## 4. Matrices

Part 3 fixes the matrix dimensions. With $m$ names after `rows` and $r$ after `columns` the matrix has shape $m\times r$. The keyword after `matrix` in part 4 specifies how the entries are written.

- After `matrix dense`, write exactly $m$ rows of $r$ scalars each, including zeros. List the rows and the entries within each row in the order given in part 3.
- After `matrix sparse`, write the number $N$ of nonzero entries on the same line. Use an unsigned decimal integer with $0\le N\le mr$. Follow it with exactly $N$ records, in any order. Each record gives the row number, column number and value of one nonzero entry.

The file finishes after the required matrix records. Ignore comments and blank lines when counting. Reject missing records, extra records and dense rows of the wrong length. Only whitespace and comments may follow the last record.

For example, the [opening file](#a-complete-file) has four nonzero entries. We can replace part 4 with the following lines.

```text
matrix sparse 4
  # row   column   coefficient
    1       1         1
    1       2         1
    2       1         1
    2       2        -1
```

In a sparse triple $(j,i,a)$, the row index $j$ must satisfy $1\le j\le m$ and the column index $i$ must satisfy $1\le i\le r$. The value $a$ goes in $A_{ji}$. For example, `1 2 1` puts 1 in the first row of the column corresponding to the second occurrence of `U` in `columns U U`.

Reject indices outside these ranges, repeated positions and explicit zeros in sparse form. Unlisted positions are zero.

Write just `columns` or `rows` for an empty list. With zero rows, dense form has no data lines. If there are rows but no columns, use `matrix sparse 0` because blank lines cannot represent rows. For any matrix dimensions, `matrix sparse 0` specifies the zero matrix with no data lines.

Over $\mathbb Q$, write signed integers or fractions with a positive denominator, without internal whitespace. Over a prime field, use signed integers and reduce them modulo $p$. For example `-1` is 1 over $\mathbb F_2$. Check the prohibition of explicit sparse zeros after reduction.

## 5. Validity and exact encoding

Both empty and universal sets satisfy both closure tests. An unused definition need not be monotone. Referencing the same name on both sides imposes both tests. A zero entry imposes no overlap test.

A parser checks the grammar, extension declarations, arithmetic, field, names, references and matrix layout. To report a **verified presentation**, a reader must also establish the following conditions.

1. For each column there is no $p\le q$ with $p\in U_i$ and $q\notin U_i$.
2. For each row there is no $p\le q$ with $q\in D_j$ and $p\notin D_j$.
3. For each nonzero entry some real $p$ belongs to both corresponding regions.

A violation makes the document invalid. Report **unsupported** for a missing operation and **unresolved** for an attempted check that reaches no decision. These [outcomes](capabilities.md) leave validity open.

The overlap test ranges over the reals. Here we call the two regions `right` and `left`. They meet only at $\sqrt{2}$, so every rational sample misses the overlap.

```text
fringe
field Q
parameters x

region right = x >= 0 and x^2 >= 2
region left = x <= 0 or x^2 <= 2

columns right
rows left

matrix dense
  1
```

### Computing dimensions and ranks

To compute $\dim M_p$, use all columns active at $p$. For $p\le q$, restrict those same columns to the rows active at $q$. They span the image of the structure map. A column active at $q$ but inactive at $p$ can enlarge $M_q$ without contributing to that image.

```math
\dim M_p=\mathrm{rank}_k(A[J_p,I_p]).
```

```math
\mathrm{rank}_k(M(p\le q))=\mathrm{rank}_k(A[J_q,I_p]).
```

Maps of the same rank can send different vectors to zero. The [merge example](../conformance/README.md#checking-a-structure-map) distinguishes them by following two columns.

### A finite encoding

A **finite encoding** consists of a finite partially ordered set of labels, a persistence module on these labels and an assignment $\pi$ of grades to labels with $\pi(p)\le\pi(q)$ whenever $p\le q$. Use the space at $\pi(p)$ for $M_p$ and the map for $\pi(p)\le\pi(q)$ for $M(p\le q)$. These choices must recover the original spaces and maps up to a consistent change of basis at each grade.

For any region language, we can take $\pi(p)$ to be the **signature** of $p$. Write one bit for each column in order (1 if active, 0 otherwise), then one for each row in order (1 if inactive, 0 otherwise). In the formula, $1_C$ equals 1 when condition $C$ holds and 0 otherwise.

```math
\pi(p)=\big((1_{p\in U_i})_i,(1_{p\notin D_j})_j\big).
```

A signature is **feasible** if some real grade realizes it. Order the feasible signatures coordinatewise with $0<1$. Every bit is nondecreasing because an active column stays active and an inactive row stays inactive as the grade increases. Hence $\pi$ preserves order. Use §1 to form a space from each signature and a projection for every pair $\sigma\le\tau$ of signatures. The bits determine exactly which indices to use, so this recovers all spaces and maps at the original grades.

There are at most $2^{r+m}$ signatures. To list exactly those that occur, one must determine which combinations of region memberships have a real solution. Computing a space or a map at specified grades only requires the signatures there. See the [example with four signatures](../guide/maps.md#encode-a-continuum-with-finitely-many-labels).

## 6. Versioning and extensions

The header `fringe` identifies the core defined here. Each `requires` record names one extension by its identifier. For example, `requires fringe.restricted-analytic` selects the [RestrictedAnalytic language](languages/restricted-analytic.md). Version numbers belong to the specifications and do not appear in either record.

An extension identifier consists of at least two labels separated by dots. Each label begins with a lowercase ASCII letter and may continue with lowercase ASCII letters, digits and hyphens. The [registry](languages/README.md) lists the available region languages and their selection rules.

### In what order does a reader check a file?

A reader may inspect the header or retain the original bytes without interpreting the body. To parse or verify a document, apply the following checks in order.

1. **Check the whole preamble.** Read all consecutive `requires` records after `parameters`, even after encountering an unfamiliar identifier. Check the syntax, field, parameter names and extension declarations. Any violation makes the file **invalid**. This includes repeating any identifier, known or unknown, or selecting two known region languages. The order of the declarations has no effect.
2. **Check support.** If any requirement is unknown or the reader cannot use the declared combination for the requested operation, report **unsupported** and stop before interpreting the body. Never skip a requirement or replace an unfamiliar predicate with `false`.
3. **Parse the body.** Use the selected language for all region definitions and check the assignments and matrix. A record outside the core and the declared extensions is invalid. A successful parse establishes that the file satisfies the structural rules.
4. **For verification, check the geometry.** Establish the [closure and overlap conditions](#5-validity-and-exact-encoding) over the reals before reporting **verified**. Follow the [outcome rules](capabilities.md#outcomes) if a check cannot be completed.

For example, suppose a reader does not recognize `org.example.restricted` in the following preamble.

```text
fringe
field Q
parameters t
requires org.example.restricted
```

With [one declaration](../conformance/unsupported/required-extension.fringe) the preamble passes step 1 and the reader reports **unsupported** at step 2. With [the same declaration twice](../conformance/invalid/repeated-unknown.fringe) the reader reports **invalid** at step 1. Neither case requires interpreting a formula.

### Changes to the core and extensions

An incompatible change to the core requires a new header. An incompatible change to an extension requires a new identifier. This lets a reader determine which rules apply from the preamble alone. Corrections to examples and clarifications that preserve validity and meaning keep the same identifiers.

An extension specification must define its grammar, mathematical domain, validity conditions, interactions with other extensions and expected outcomes for examples. It must say which operations can be decided exactly and how to report missing evidence. No file author can require a reader to run supplied code or fetch external resources to interpret a core document. A language may change how membership is expressed. It cannot redefine the meaning of a column, a row, a field element or a structure map.

## 7. Interchange and conformance

A document specifies a single source presentation. To preserve it, a writer must retain the selected language, all required extension identifiers, ordered parameter names, region names and sets, both ordered lists including repetitions, the field and every matrix value. It may change comments, whitespace, arithmetic expressions, fraction reduction and matrix storage. There is no canonical byte serialization. Changing the presentation data can give a different presentation of the same module.

Readers must state their supported languages, operations and limits under the [capability rules](capabilities.md). A parser can return structural data. A verifier must meet §5 before reporting success. An evaluator working with verified inputs must implement §1, including maps and exact boundary behavior. Report a partial list of signatures as incomplete. The [conformance corpus](../conformance/README.md) pairs test files with expected outcomes.
