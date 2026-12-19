# Contributing to Fringe

For a question about meaning, start from the [specification](spec/fringe-1.md). For a problem with a file, include the smallest example that exhibits it, the rule involved and the expected result. State whether the disagreement concerns parsing, verification, a point, a map or a conversion.

## Checks before a change

From the repository root, use Python 3.10 or later.

```sh
python3 -m unittest discover -s tests -p test_core.py -v
```

For the complete suite, install [Z3 and jsonschema](reference/README.md#add-verification) and run

```sh
python3 -m unittest discover -s tests -v
python3 tools/draw.py
git diff --exit-code -- diagrams
```

The equivalent targets are `make core`, `make test` and `make diagrams`. Inspect changes to the generated SVGs alongside the formulas that define their geometry. Include the generator and the corresponding SVGs in the same commit.

## Changing the format

- Give a use case and a complete file. For a new rule, include two examples that differ at the point the rule tests. Explain why one passes and the other fails.
- Update the specification, grammar, [test data](conformance/README.md), examples and affected explanations together. Derive expected results independently of the reader. Include a boundary and a map test whenever the semantics change.
- Distinguish a clarification from an incompatible change. Existing valid core files must retain their meaning. An incompatible core requires a distinct identifier. Propose optional capabilities through the [extension mechanism](spec/fringe-1.md#6-versioning-and-extensions).
- Explain how an older reader behaves, what it can preserve and what requires explicit support. Record the decision in [CHANGELOG.md](CHANGELOG.md).

For a new region language, follow the [registry checklist](spec/languages/README.md#defining-another-language). Define the grammar and exact mathematical meaning. List the operations the reference reader supports in the [capability table](reference/README.md#supported-languages). Derive expected results independently of the implementation. Keep structural tests separate from tests of membership and geometry.

A change to an implementation alone does not change the format. Keep test fixtures deterministic and usable by readers written in other languages. Do not include private paths, credentials or data without redistribution rights. Contributions to this repository use the [MIT license](LICENSE).
