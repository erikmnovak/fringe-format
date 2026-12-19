# Fringe core specification

The **[core grammar (EBNF)](fringe.ebnf)** defines the records in a `.fringe` file and their order. The header determines how to specify grades and regions. The [specification overview](README.md) pairs the rules for each header with their grammars.

## 1. Mathematical scope

A `.fringe` file specifies a persistence module $M$ by a finite **fringe presentation**. The file gives a field $k$, a partially ordered set $P$ of grades, a matrix $A$ over $k$ and one region in $P$ for each column and each row of $A$. At each grade the regions select a submatrix. Its column span is the vector space assigned to that grade. The [structure maps](#the-structure-map-between-grades) describe how vectors pass between these spaces.

### Grades and regions

A **grade** is an element of $P$. A **region** is a subset of $P$. The first record selects one of two orders.

| Header | Grades | When does $p\le q$ hold? |
| --- | --- | --- |
| `fringe` | Points of $\mathbb R^n$ in the declared parameter order | $p_\ell\le q_\ell$ for every coordinate $\ell$ |
| `fringe finite` | Vertices of a [finite poset](finite.md#2-the-order-on-the-vertices) | $p=q$ or a directed path leads from $p$ to $q$ |

All vector spaces and linear maps use the field $k$ declared in the file.

Fringe numbers positions in every ordered list from **1**, including parameters, rows and columns. Let $A$ be the matrix in the file, with $m$ rows and $r$ columns. The file lists the following regions in matrix order.

- Column $i$ has an **upset** $U_i$. If $p\in U_i$ and $p\le q$, then $q\in U_i$.
- Row $j$ has a **downset** $D_j$. If $q\in D_j$ and $p\le q$, then $p\in D_j$.

A column or row is **active** at $p$ if its region contains $p$. Let $I_p$ be the ordered list of active column indices and $J_p$ the ordered list of active row indices. Distinct positions remain distinct even when they refer to the same region.

## 2. Syntax

### Records

A file contains one presentation with one unnamed matrix. We use $A$ for the matrix in equations. The [four parts of the file](../README.md#the-four-parts-of-a-fringe-file) must appear in the order below. The numbered comments and blank lines in the [example](#a-complete-file) are optional. The [core grammar](fringe.ebnf) applies to the logical records obtained after [removing comments and blank lines and joining continued lines](#numbers-lines-and-comments).

In the Record column, words and symbols in monospace, such as `region` and `=`, appear literally in the file. Italics mark what you supply, such as a *name* or an *expression*. An ellipsis indicates that a list can continue.

| Part | Record | Meaning |
| --- | --- | --- |
| 1. Preamble | `fringe` or `fringe finite` | Choose real parameters or a finite poset. |
| | `field Q` or `field Fp` *p* | Rationals or the prime field of order $p$. Supply the prime as an integer. |
| | `parameters` *name …* | For `fringe`, choose one or more distinct real parameter names in coordinate order. |
| | `requires` *identifier* | Optional after `parameters`. Choose a [region language](README.md#selecting-a-language). Omit for PolynomialQQ. See [§6](#6-versioning-and-extensions). |
| | `vertices` *name …* or `vertices` *N* | For `fringe finite`, list each vertex once by name or give the [count of vertices](finite.md#vertex-names-and-indices) numbered from 1 through $N$. |
| | `relations` *M* | After `vertices`, give exactly *M* [strict pairs](finite.md#2-the-order-on-the-vertices), lower vertex first, one pair per record. |
| 2. Region definitions | `region` *name* `=` *expression* | Use a [formula in real parameters](#exact-formulas) or a [set of vertices](finite.md#3-regions), according to the header. Give one record per definition. This part can be empty. |
| 3. Column and row assignments | `columns` *name …* | Use a declared region name for each column. The name at position $i$ specifies the upset $U_i$. |
| | `rows` *name …* | Use a declared region name for each row. The name at position $j$ specifies the downset $D_j$. |
| 4. Matrix entries | `matrix dense` or `matrix sparse` *K* | List all entries by row, or supply the count *K* followed by exactly *K* nonzero entries. See [Matrices](#matrices). |

After the field, `fringe` takes `parameters` and optionally `requires`. The header `fringe finite` takes `vertices` and `relations` instead. See the [complete finite file](finite.md#1-records) for the count and pair records.

The [zero example](../examples/basic/zero.fringe) has no region definitions. The records `columns` and `rows` are still required. Both lists are empty, so the matrix has zero rows and zero columns. Its final record is `matrix sparse 0`.

### Names and keywords

In `region early = 4*y < 1`, the keyword `region` starts a definition. The author chooses `early` as a name for the set and uses the parameter `y` declared by `parameters x y`. In `rows everywhere early`, the second name refers back to that definition. Renaming `early` in the definition and all its references changes the [presentation](#7-interchange-and-conformance) while leaving the module unchanged.

Some words are **keywords** only in particular positions. After `matrix` the only choices are `dense` and `sparse`. Where the grammar calls for a name, either word is legal. For example, after `region dense = true`, the line `rows dense` uses the region named `dense` while `matrix dense` still specifies how to read the entries.

The five **reserved words** (`true`, `false`, `and`, `or`, `not`) cannot name a parameter, a vertex, a region or a bound variable. Names and keywords are case sensitive. A name starts with an ASCII letter or underscore and continues with zero or more ASCII letters, digits or underscores.

Region names have a separate scope from parameter or vertex names. A [vertex index](finite.md#vertex-names-and-indices) can occur in relation pairs and in `up` or `down`. The `columns` and `rows` records always take region names. In a real formula the only free variables are declared parameters. A language may bind auxiliary variables within a formula. Region definitions cannot refer to other regions, so their order does not matter.

The file may contain zero or more region definitions. Define each region name exactly once. A name may occur any number of times in either list or go unused. Each occurrence specifies a separate column or row, even when the entries agree.

### Numbers, lines and comments

Unsigned integers use ASCII decimal digits. Leading zeros are allowed.

Use UTF-8 without a byte order mark or NUL. Outside comments only printable ASCII, tabs and the stated line endings are allowed. Ignore leading and trailing tabs and spaces. Separate fields within a header, a list or a matrix row by one or more spaces or tabs. A `#` begins a comment through the end of the physical line. Blank lines are ignored. LF and CRLF are supported. A region definition continues onto subsequent physical lines while parentheses remain open, including inside `up(` and `down(`. Write one logical record per line otherwise. Join continued lines with a space. A final newline is optional. A lone carriage return is invalid.

### Exact formulas

With the header `fringe`, a region consists of all real grades where its formula is true. The language must give each well formed formula a definite truth value at every real grade. Variables bound inside the formula are local to it. Only the declared parameters give coordinates of a grade.

In the [core grammar](fringe.ebnf), the `region` rule takes a name followed by `=` and a `formula`. The [selected language](README.md#where-the-grammars-meet) supplies the `formula` rule for the entire document. The default is [PolynomialQQ](languages/polynomial-qq.md). To select [RestrictedAnalytic](languages/restricted-analytic.md), add `requires fringe.restricted-analytic` after the parameters. See [§6](#invalid-declarations-and-unknown-extensions) for unknown languages and repeated declarations.

| Formula | Where it is legal | Set described |
| --- | --- | --- |
| `x + y < 2` | Both languages | Open half plane |
| `x > 0 and y > 0 and x*y >= 1` | Both languages | Positive quadrant on or above the hyperbola |
| `exists(t, 0 <= t and t <= 1 and t <= x and rexp(-t) <= y)` | RestrictedAnalytic | Upward closure of the arc $y=e^{-x}$ for $0\le x\le1$ |

The last formula defines the column region in [a complete subanalytic presentation](../examples/subanalytic/projected-arc.fringe). It is an upset because any $t$ satisfying $t\le x$ and $e^{-t}\le y$ still satisfies those inequalities after either coordinate increases. The closure test applies to the region defined by the whole formula. Its individual clauses can fail that test.

### Matrices

Part 3 fixes the matrix dimensions. With $m$ names after `rows` and $r$ after `columns` the matrix has shape $m\times r$. The keyword after `matrix` in part 4 specifies how the entries are written.

- After `matrix dense`, write exactly $m$ rows of $r$ scalars each, including zeros. List the rows and the entries within each row in the order given in part 3.
- After `matrix sparse`, write the number $K$ of nonzero entries on the same line. Use an unsigned decimal integer with $0\le K\le mr$. Follow it with exactly $K$ records, in any order. Each record gives the row number, column number and value of one nonzero entry.

The file finishes after the required matrix records. Comments and blank lines do not count as records. Missing records, extra records and dense rows of the wrong length make the file invalid. Only whitespace and comments may follow the last record.

In a sparse triple $(j,i,a)$, the row index $j$ must satisfy $1\le j\le m$ and the column index $i$ must satisfy $1\le i\le r$. The value $a$ goes in $A_{ji}$. In the [rectangular example](#a-rectangular-matrix-in-sparse-form), `1 3 3` puts 3 in row 1, column 3.

In sparse form each listed position must be in range, occur only once and have a nonzero value in the field. Unlisted positions are zero.

Write just `columns` or `rows` for an empty list. With zero rows, dense form has no data lines. If there are rows but no columns, use `matrix sparse 0` because blank lines cannot represent rows. For any matrix dimensions, `matrix sparse 0` specifies the zero matrix with no data lines.

Over $\mathbb Q$, write signed integers or fractions with a positive denominator, without internal whitespace. Over a prime field, use signed integers interpreted modulo $p$. For example, `-1` is 1 over $\mathbb F_2$. Over $\mathbb F_3$, `6` represents zero, so it is valid in a [dense row](../examples/algebra/zero-matrix.fringe) and invalid in a [sparse triple](../conformance/invalid/sparse-zero.fringe).

#### Matrix orientation

In a `.fringe` file, upsets label columns and downsets label rows, as in the text of Ezra Miller’s [Definition 5.4](https://arxiv.org/pdf/1709.08155#page=44). The displayed array on page 44 puts the upsets down the left and the downsets across the top. To write that array in a file, **transpose it**. Its entry $\varphi_{ij}$ from $U_i$ to $D_j$ goes in row $j$, column $i$ of $A$.

In [three-births.fringe](../examples/algebra/three-births.fringe), we chose `A`, `B` and `C` as names for the column regions and `L` and `R` for the row regions. The array on the left follows the display in the paper. On the right, `columns A B C` and `rows L R` determine the order of the columns and rows.

```math
\begin{array}{c|cc}
 & \mathrm{L} & \mathrm{R} \\ \hline
\mathrm{A} & 1 & 0 \\
\mathrm{B} & 2 & 4 \\
\mathrm{C} & 3 & 4
\end{array}
\qquad\longrightarrow\qquad
\begin{pmatrix}
1 & 2 & 3 \\
0 & 4 & 4
\end{pmatrix}.
```

Read across the row labeled `C` on the left. The pair $(3,4)$ becomes column 3 on the right. The [dense file](../examples/algebra/three-births-dense.fringe) lists the two rows of this matrix over $\mathbb F_5$. The sparse file gives the same third column with the triples `1 3 3` and `2 3 4`.

## 3. Mathematical meaning

### The vector space at a grade

For a list $I$ of indices, $k^I$ denotes the space of tuples with one coordinate in $k$ per index. Restrict $A$ to the rows in $J_p$ and the columns in $I_p$. The resulting matrix defines a linear map

```math
A_p=A[J_p,I_p]:k^{I_p}\longrightarrow k^{J_p}.
```

The input $u$ gives a coefficient for each active column. The output coordinate for row $j\in J_p$ is $\sum_{i\in I_p} A_{ji}u_i$. The vector space $M_p$ consists of all possible outputs.

```math
M_p=\mathrm{im}(A_p)=\{A_p u:u\in k^{I_p}\}.
```

Equivalently, $M_p$ is the span of the columns of $A_p$ in the ambient space $k^{J_p}$. Two coefficient tuples $u,v$ give the same vector precisely when $A_p(u-v)=0$. Thus the number of active columns counts input coefficients, and the number of active rows counts output coordinates. The dimension of the column span is the rank of the active matrix over the declared field.

```math
\dim M_p=\mathrm{rank}_k(A[J_p,I_p]).
```

If either list is empty, $M_p$ is the zero space. An active column gives the zero vector exactly when all its entries in $J_p$ vanish. Reading $A_p$ in file order, each column increases the rank by one exactly when its vector lies outside the span of the preceding columns. See the [two examples of rank one](../README.md#which-columns-contribute-to-the-dimension).

### Support of the module

The **support** of $M$ is the set of grades $p$ where $M_p$ is nonzero. For both headers,

```math
\mathrm{supp}(M)=\bigcup_{A_{ji}\ne 0}(U_i\cap D_j).
```

Indeed, the column span of $A_p$ is nonzero exactly when $A_p$ has a nonzero entry. Entry $A_{ji}$ occurs in $A_p$ exactly when $p$ belongs to both its column region $U_i$ and its row region $D_j$. Take the union of these intersections over the entries that are nonzero in the declared field. If all entries vanish, the union is empty.

### The structure map between grades

For $p\le q$ the two closure conditions give $I_p\subseteq I_q$ and $J_q\subseteq J_p$. Let $P_{pq}:k^{J_p}\to k^{J_q}$ be the coordinate projection that keeps the entries indexed by $J_q$. The **structure map** of $M$ is

```math
M(p\le q):M_p\longrightarrow M_q,\qquad v\longmapsto P_{pq}v.
```

Indeed, projecting column $i$ of $A_p$ gives column $i$ of $A_q$, with $i$ here denoting its original position in $A$. Hence the projected vector lies in $M_q$ and depends only on $v$, even if several inputs produce $v$. For $p=q$ the projection is the identity. For $p\le q\le s$, projecting first to $J_q$ and then to $J_s$ keeps exactly the coordinates in $J_s$. These two laws make the spaces and maps a **persistence module**. Incomparable grades have no prescribed structure map in either direction.

The projected columns of $A_p$ span the image of the structure map. To compute its rank, keep the columns active at $p$ and the rows active at $q$.

```math
\mathrm{rank}_k(M(p\le q))=\mathrm{rank}_k(A[J_q,I_p]).
```

In [replacement.fringe](../examples/basic/replacement.fringe), only column 1 is active at $0$ and only row 2 is active at $1$. Their entry is zero, so $A[J_1,I_0]=[0]$. Column 2 spans $M_1$ but is inactive at $0$. Thus [the map from 0 to 1](../guide/maps.md#does-a-vector-persist-from-0-to-1) has rank zero even though both spaces have dimension one.

### The fringe presentation

For an upset or downset $S$, its **indicator module** $k[S]$ has space $k$ at grades in $S$ and zero elsewhere. Its maps are identities between comparable grades in $S$ and zero otherwise. Each column indexes one summand of the source below, and each row indexes one summand of the target.

```math
\Phi:\bigoplus_{i=1}^r k[U_i]\longrightarrow\bigoplus_{j=1}^m k[D_j],
\qquad M=\mathrm{im}(\Phi).
```

The component from summand $i$ to summand $j$ multiplies by $A_{ji}$ on the whole intersection $U_i\cap D_j$, including every component of a [disconnected intersection](../guide/regions.md#one-coefficient-on-a-disconnected-overlap). It is zero elsewhere. A nonzero entry requires a nonempty intersection.

At $p$ the map $\Phi$ is represented by $A_p$. For $p\le q$, the source extends input tuples by zero on new columns, and the target projects onto the rows in $J_q$. Multiplying after extension gives the same result as projecting after multiplication, since both use exactly $A[J_q,I_p]$. Thus $\Phi$ commutes with the structure maps. Its image as a map of modules has exactly the spaces and maps above.

In Ezra Miller’s [Data structures for real multiparameter persistence modules](https://arxiv.org/abs/1709.08155) (version 2), [Definition 5.1](https://arxiv.org/pdf/1709.08155#page=43) gives the fringe presentation, [Definition 2.21](https://arxiv.org/pdf/1709.08155#page=26) specifies the action on each overlap and [Definition 5.4](https://arxiv.org/pdf/1709.08155#page=44) describes the matrix. The [matrix orientation example](#matrix-orientation) shows how to write the entries in file order.

## 4. Validity conditions

A document is valid if and only if it follows the [record](#records) and [matrix](#matrices) rules, satisfies the rules for its header and meets all three conditions below. The header `fringe` uses [real formulas](#exact-formulas) and the [language declaration rules](#6-versioning-and-extensions). The header `fringe finite` uses the [finite poset specification](finite.md).

1. **Columns are active on upsets.** For each column $i$, if $p\le q$ and $p\in U_i$, then $q\in U_i$.
2. **Rows are active on downsets.** For each row $j$, if $p\le q$ and $q\in D_j$, then $p\in D_j$.
3. **Every nonzero entry has an overlap.** If $A_{ji}\ne0$, some grade belongs to both $U_i$ and $D_j$.

These conditions apply to the regions used by the matrix. An unused definition must still follow the syntax for its header, but the column and row conditions do not apply to it. A region used for both a row and a column must be both an upset and a downset. The empty set and the whole poset have both properties. A zero entry imposes no overlap condition.

The formula `t^2 >= 1` is legal, but [using it for a column](../conformance/invalid/not-up.fringe) violates the first condition. Its region contains $-1$ and omits $0$.

For `fringe finite`, a [path between generators](finite.md#4-validity-and-overlap) can witness an overlap. For `fringe`, the third condition ranges over the reals. In [irrational.fringe](../examples/semialgebraic/irrational.fringe) the regions named `right` and `left` [meet at a single grade](languages/polynomial-qq.md#an-overlap-at-a-single-irrational-grade), $\sqrt{2}$. Every rational sample misses the overlap, yet the presentation is valid.

## 5. Examples

### A complete file

The numbered comments in [two-columns.fringe](../examples/semialgebraic/two-columns.fringe) mark the [four parts of the file](#records). The preamble names the parameters `x` and `y`, so each **grade** is a point $(x,y)$ of $\mathbb R^2$. We choose the region names `U`, `everywhere` and `early`. The keyword `true` makes `everywhere` the entire plane.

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

### A rectangular matrix in sparse form

In [three-births.fringe](../examples/algebra/three-births.fringe), `columns A B C` and `rows L R` give the $2\times3$ matrix in the [orientation example](#matrix-orientation). Its five nonzero entries appear in part 4.

```text
matrix sparse 5
  1 1 1
  1 2 2
  1 3 3
  2 2 -1
  2 3 4
```

The omitted entry $A_{21}$ is zero. Over $\mathbb F_5$ the second row is $(0,4,4)$, as in the [dense file](../examples/algebra/three-births-dense.fringe). Reordering the five triples leaves the matrix unchanged.

## 6. Versioning and extensions

The complete headers `fringe` and `fringe finite` select different records for the domain and regions. Both keep the same column and row assignments, matrix rules and interpretation by images. Write `fringe finite` on one line. A separate line containing `finite` cannot select the finite domain.

**Only the header `fringe` allows a choice of region language.** A language supplies the formula after `=` in each `region` record. The finite grammar fixes the expressions for vertex sets.

The real preamble permits **at most one** `requires` record, immediately after `parameters`. Omitting it selects [PolynomialQQ](languages/polynomial-qq.md). For example, `requires fringe.restricted-analytic` selects [RestrictedAnalytic](languages/restricted-analytic.md) for the entire file. Version numbers belong to the specifications and do not appear in either the header or the identifier.

An extension identifier consists of at least two labels separated by dots. Each label begins with a lowercase ASCII letter and may continue with lowercase ASCII letters, digits and hyphens. The [specification overview](README.md) lists the available languages and their [identifiers](README.md#extension-identifiers).

### Invalid declarations and unknown extensions

After `parameters`, an unfamiliar identifier alone gives no reason to reject a file as invalid. For example, [one occurrence](../conformance/unsupported/required-extension.fringe) of `requires org.example.restricted` satisfies the core declaration rule. A program unfamiliar with this language cannot determine the meaning of its formulas by assuming PolynomialQQ.

The preamble rules apply even when the language is unknown. With `fringe finite`, even one [language declaration](../conformance/finite-invalid/requirement.fringe) is invalid. With `fringe`, a second `requires` record makes the file invalid whether the identifiers [match](../conformance/invalid/repeated-unknown.fringe) or [differ](../conformance/invalid/two-languages.fringe).

### Changes to the core and extensions

A [new region language](README.md#defining-another-language) can change how membership is expressed. An incompatible change to a language requires a new identifier. Adding a record type, changing the structure of the file or changing the meaning of a core record requires a new core header. The core also determines how to interpret field elements, compare grades and recover spaces and maps from the matrix.

The two forms of `vertices` share the same header. Both declare the vertices in a single record, and the forms are unambiguous because a name cannot begin with a digit.

Corrections to examples and clarifications that preserve validity and meaning keep the same identifiers. Interpreting a core document requires no external resources or code supplied by the file author.

## 7. Interchange and conformance

Two files specify the same **presentation** if and only if they agree on the following data.

1. The field and header. For `fringe`, also the ordered parameter names and selected region language. For `fringe finite`, also the [vertex labels and order relation](finite.md#5-interchange), including all comparisons implied by paths.
2. Every region name and the set it denotes, including unused definitions.
3. The column and row lists, including their order and repetitions.
4. Every matrix entry as an element of the field.

Comments, spacing, equivalent formulas, fraction reduction and the choice of dense or sparse storage can vary. For example, [three-births-dense.fringe](../examples/algebra/three-births-dense.fringe) gives $4$ in row 2, column 2, where [three-births.fringe](../examples/algebra/three-births.fringe) gives $-1$. These are the same element of $\mathbb F_5$, so the presentations agree.

In [split-overlap.fringe](../examples/pl/split-overlap.fringe), replacing $7$ with $1$ changes the presentation. Both scalars span $\mathbb Q$ wherever the entry is active, so the module stays the same.

### Implementations

An implementation may support either or both headers and any subset of the region languages and operations described here. For every document it interprets, the meaning of the supported records and formulas is determined by this specification. A reader that does not support a header, a required extension or a particular mathematical check cannot infer that the file is invalid from that limitation alone.

The [conformance guide](../conformance/README.md) gives examples for checking individual operations, including [whether writing a file preserves the presentation](../conformance/README.md#checking-a-file-after-writing-it).
