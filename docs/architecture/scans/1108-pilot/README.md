# Pilot for #1108

This folder holds the models, scripts, and results behind `../1108-evaluation.md`. Each example is modeled in at least one candidate tool, checked against wfctl's own rules and its code, and seeded with known errors to see which layer catches each one.

## The three examples

1. `a-context-map/` and `a-structurizr/` model wfctl's Context Map and its stability view, once in LikeC4 and once in Structurizr. The import arrows come from the code, through `.github/scripts/check_imports.py`, and the flows come from the Context Map on `docs/architecture/domain/wfctl.md`.
2. `b-security/` models the data-flow view of `security-findings-filing-opt-in`, with each threat code attached to the flow it sits on. `model.c4` is the LikeC4 version and `tm.py` the pytm version.
3. `c-control/` models `record-drawing-can-be-svg`'s four-box drawing, the low-complexity control.

## The scripts

1. `code_facts.py` prints the imports between contexts, using the import check's own graph.
2. `check_model.py` reads a LikeC4 or Structurizr JSON export and checks ownership, cardinality, conformance to the code, labels, direction across the stability line, cycles, and the Context Map rule.
3. `check_threats.py` compares a data-flow model's threat codes with a record's three lists, read with `wfctl.arch._threat_codes`.
4. `gen_dot.py` and `gen_dot_flow.py` write DOT from a model's JSON. `render.mjs` renders it with Graphviz compiled to WebAssembly, and `postprocess.py` turns the result into an SVG that meets `drawing-style.md`.
5. `svg_report.py` reports how an SVG fares against wfctl's SVG reader.
6. `mutate_likec4.py`, `mutate_structurizr.py`, `build_a.py`, and `build_b.py` seed the errors and run every layer. `syntax_layer.mjs` asks Graphviz and Mermaid's parser about the same errors. `c_inventory.py` measures every drawing in the arch root.

`generated/` holds the two SVGs the pipeline produced, and `results/` holds the mutation results and Structurizr's inspection output.

## Running it

Copy this folder outside the repository, so `node_modules` doesn't land in the working tree. Then install the pinned tools and build:

```bash
npm install
uv venv .venv && uv pip install --python .venv pytm==1.4.1
docker pull structurizr/structurizr
.venv/bin/python build_a.py <repo>
.venv/bin/python build_b.py <repo>
```

`build_a.py` needs the repository path, because `code_facts.py` imports the repository's import check.
