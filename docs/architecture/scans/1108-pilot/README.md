# Pilot for #1108

This folder holds the models, scripts, and results behind `../1108-evaluation.md`. Each example is modeled in at least one candidate tool, checked against wfctl's own rules and its code, and seeded with known errors to see which layer catches each one.

## The examples

1. `a-context-map/` and `a-structurizr/` model wfctl's Context Map and its stability view, once in LikeC4 and once in Structurizr. The import arrows come from the code, through `.github/scripts/check_imports.py`, and the flows come from the Context Map on `docs/architecture/domain/wfctl.md`.
2. `b-security/` models the data-flow view of `security-findings-filing-opt-in`, with each threat code attached to the flow it sits on. `model.c4` is the LikeC4 version and `tm.py` the pytm version.
3. `c-control/` models `record-drawing-can-be-svg`'s four-box drawing, the low-complexity control.

4. `d-layout/` is pilot A's LikeC4 model with commit counts and every import label, styled and laid out for reading. `hand-written.mmd` beside it is the Mermaid version of the same view. `npx likec4 export png d-layout` renders the model on a transparent background.

## The scripts

1. `code_facts.py` prints the imports between contexts, using the import check's own graph.
2. `check_model.py` reads a LikeC4 or Structurizr JSON export and checks ownership, cardinality, conformance to the code, labels, direction across the stability line, cycles, and the Context Map rule.
3. `check_threats.py` compares a data-flow model's threat codes with a record's three lists, read with `wfctl.arch._threat_codes`.
4. `gen_dot.py` and `gen_dot_flow.py` write DOT from a model's JSON. `render.mjs` renders it with Graphviz compiled to WebAssembly, and `postprocess.py` turns the result into an SVG that meets `drawing-style.md`.
5. `svg_report.py` reports how an SVG fares against wfctl's SVG reader.
6. `mutate_likec4.py`, `mutate_structurizr.py`, `build_a.py`, and `build_b.py` seed the errors and run every layer. `syntax_layer.mjs` asks Graphviz and Mermaid's parser about the same errors. `c_inventory.py` measures every drawing in the arch root.
7. `search_layouts.py` tries many layouts of the view in `d-layout/` and prints the starting view and the four best-scoring distinct layouts. `--ortho` draws right-angle arrows and asks for a wider gap between the groups. It needs only `npm install`.

`generated/` holds the two SVGs the pipeline produced and a LikeC4 render of the stability view on a white background. `results/` holds what each step printed:

1. `likec4-mutations.json` and `pilot-a-notes.md` for pilot A. The notes are the session's summary of every layer's result, including the two Structurizr `validate` runs.
2. `structurizr-inspect.txt`, Structurizr's inspection output on the unseeded model.
3. `syntax-layer.txt`, from `syntax_layer.mjs`.
4. `build-b.txt` for pilot B. `build_b.py` leaves out the trust-boundary lines but keeps them in each run's finding count, so the base run reads 4 findings beside an empty list. `check-threats-base.txt` holds `check_threats.py`'s full output on the unseeded model, with the four boundary lines.
5. `pytm.txt`, a summary of pytm's JSON export.
6. `inventory.txt`, from `c_inventory.py`.
7. `layout-search.txt`, from `search_layouts.py` with curved arrows, before the long label was split. `layout-search-ortho.txt`, from `search_layouts.py --ortho`. In both, `start` is the styled view before the search. `v145` in the second is the layout in `d-layout/`.

## Running it

Copy this folder outside the repository, so `node_modules` doesn't land in the working tree. Then install the tools at the versions `package.json` pins and build. There is no lockfile, and `docker pull` takes the latest image, so the evaluation records the digest it ran:

```bash
npm install
uv venv .venv && uv pip install --python .venv pytm==1.4.1
docker pull structurizr/structurizr
.venv/bin/python build_a.py <repo>
.venv/bin/python build_b.py <repo>
```

`build_a.py` needs the repository path, because `code_facts.py` imports the repository's import check.
