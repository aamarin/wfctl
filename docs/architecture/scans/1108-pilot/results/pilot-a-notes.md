# Pilot A results (2026-12-09, repo at c45d4750)

Versions: likec4 1.61.1; structurizr app 2026.10.26 / lib 6.2.4 (docker structurizr/structurizr digest sha256:8aebde645a7c..., Java 21.0.13 Temurin); @hpcc-js/wasm-graphviz 1.32.1 reporting graphviz 16.1.2; @mermaid-js/parser (npm latest 2026-12-09); python 3.12.3.

Code facts: 11 context-level imports, from .github/scripts/check_imports.py's own graph (code_facts.py). Hand-drawn stability SVG has 11 edges matching them, confirmed only by endpoint coordinates (no semantic edges in the file).

Faithful model, both LikeC4 and Structurizr exports, same check_model.py: 0 conformance, 0 direction, 0 map, 0 ownership findings; 1 cycle core<->tracker (known, #901); 6 label findings: labels name private modules (_io, _md, _paths, _tracker) that the code reaches through the package re-export, so the import graph can't confirm them.

| Mutation | likec4 validate | structurizr validate | graphviz | mermaid arch-beta parser | check_model.py |
|---|---|---|---|---|---|
| M1 arrow to undefined element | exit 1 | exit 1 "destination element does not exist" line 118 | accepted, creates node | accepted | conformance (import missing) |
| M2 duplicate id | exit 1 | exit 1 "identifier already in use" line 86 | accepted, merged | accepted | none |
| M3 import left out | pass | not run | - | - | conformance |
| M4 fake import stable->volatile | pass | | | | conformance + direction + map |
| M5 element in wrong band | pass | | | | direction (only because it creates a wrong-way arrow) |
| M6 two contexts own one package | pass | | | | cardinality + domain page |
| M7 map arrow missing | pass | | | | map |
| M8 arrow reversed | pass | | | | conformance x2 + map |

Notes:
- likec4 export json still writes a model when validate fails (M1 export succeeded, dropped the bad relation). Gate on validate first.
- Structurizr inspect: 49 violations on the faithful model, all completeness (29 relationship.technology, 15 softwaresystem.description, 4 relationship.description, 1 workspace.scope); none structural. inspect exited 1 (not the count).
- wfctl's own Mermaid Context Map parser (check_imports._read_map) already refuses an undeclared node id and an unknown context label; it does not refuse a duplicate node id (dict overwrite).
- SVG: wasm Graphviz output byte-identical across two renders. Raw output refused by wfctl read_svg ("declares a DOCTYPE"); also root transform translate(4 477.8), no <style>, no dark mode, Graphviz adds its own classes ("node box"). postprocess.py (~110 lines) fixes all: read_svg problem None, 19 labels read, 0 transforms. Graphviz can't put a class on <text>; post-processing does it.
- LikeC4 has no SVG export (gen dot/d2/mermaid/plantuml); PNG via Playwright.
- Generated SVG 12.5 KB vs hand 6.9 KB. Layout: Graphviz splines and ranks, not the grid the convention asks for; bands are clusters.
- Model size: model.c4 ~120 lines (contexts+imports+flows+2 views); DSL ~170 lines.
