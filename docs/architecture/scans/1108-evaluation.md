# Evaluation scan for #1108

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. It asks how wfctl could generate architecture diagrams from a checked structured model, and how that work relates to #743. Three wfctl examples are modeled in the candidate tools, checked against wfctl's rules and its code, and seeded with known errors to see which layer catches each one. The coverage rows below are the issue's acceptance criteria, which were fixed before this evaluation started, plus the handoff's requirement that the examples are modeled and not only compared on paper.

Nothing here changes a skill, a record, `wfctl.json`, the SVG conventions, or #743's scope. The follow-ups at the end are proposals, and the issue says none of them is filed until the maintainer reviews these findings.

## Session 2026-12-09

- Verdict: inconclusive
- Scope: Structurizr, LikeC4, Graphviz, and Mermaid, plus pytm and Threagile, checked against their primary sources on 2026-12-09. wfctl's Context Map and stability drawing, the container view, the data-flow drawing of `security-findings-filing-opt-in`, the drawing of `record-drawing-can-be-svg`, `wfctl/arch/_drawing.py`, `wfctl/arch/_threat_codes.py`, `.github/scripts/check_imports.py`, and `tests/test_architecture_view.py`, all at `main` c45d4750.
- Ran against: LikeC4 1.61.1 from npm. Structurizr 2026.10.26 with library 6.2.4, from the `structurizr/structurizr` Docker image (digest `sha256:8aebde645a7c`, Java 21.0.13 Temurin). `@hpcc-js/wasm-graphviz` 1.32.1, which reports Graphviz 16.1.2. `@mermaid-js/parser` 2.0.1. pytm 1.4.1 on Python 3.12.3. Threagile wasn't run.
- Detail: `docs/architecture/scans/1108-pilot/`, holding the models, the check, generation, and layout scripts, the two generated SVGs, one LikeC4 render, and the results.

The verdict is `inconclusive` because the maintainer hasn't decided how to draw the stability view. On 2026-12-10 they looked at renders of it and approved a styled LikeC4 one with right-angle arrows, but LikeC4 can't write the SVG wfctl commits (finding 11). The generated Graphviz SVG they judged had a bug that smeared its text, and they haven't seen the fixed one (finding 5).

**The checks that matter came from short rule scripts over a model's JSON, not from the modeling tools. LikeC4 and Structurizr only reject syntax errors, such as an arrow to an element that doesn't exist, while Graphviz and Mermaid accept both syntax errors tried here.** A 146-line script found every structural error seeded into the LikeC4 dependency model, and it reported the same findings on both tools' exports of the unseeded model. The errors were a missing or invented import, a reversed arrow, a stable context importing a volatile one, two contexts claiming one package, and an import with no Context Map arrow. A second, 60-line script found a threat drawn with the wrong response in the LikeC4 data-flow model. No layer found a threat marker moved to the wrong flow. That one stays with a person. wfctl already keeps three of the models this needs as parseable blocks in its own docs, so the recommendation is to extend those rather than adopt a tool.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| A | Structurizr, LikeC4, Graphviz, and Mermaid against the same criteria: version, license, maintenance, local and CI needs, model constructs, validation, and output | Resolved (finding 1) |
| B | pytm and Threagile, and whether their models can feed the same source | Resolved (finding 2) |
| C | Static modeling and graph checks set apart from behavioral formal methods, with decision tables and TLA+ placed | Resolved (finding 8) |
| D | Multiple views from one model, and checks for dependency direction, cycles, ownership, cardinality, trust boundaries, and threat-marker consistency | Resolved (findings 3, 4 and 5), with trust boundaries marked unsupported as a mechanical check |
| E | Model-to-code conformance for #743's component and container views | Resolved for the component view (finding 3). Outstanding for the container view: its arrows don't say whether a process reads or writes a store, so the single-writer check had nothing to read (finding 6) |
| F | A component-dependency example, a security example, and a low-complexity control, with the errors each candidate catches and what stays with a person | Resolved (findings 3, 4 and 7) |
| G | Maintenance cost against the current SVG guidance: agent effort, review, setup, and drift | Resolved (finding 9), with the session's token use not observable from inside it |
| H | Deterministic, readable SVGs that keep the drawing conventions and can't drift from the model | Outstanding (findings 5 and 11): output is deterministic and passes wfctl's SVG reader after post-processing, and nobody has judged the stability view since its text was fixed |
| I | How #743 should relate, and any change to #739 or #947 that needs approval | Resolved (finding 10) |
| J | One bounded pilot, or why the evidence doesn't justify one | Resolved (finding 10) |
| K | The maintainer reviews the findings before any issue is filed | Outstanding: proposed follow-ups are listed at the end and none is filed |

### Findings

#### 1. Structurizr and LikeC4 are models, Graphviz and Mermaid are drawing languages, and only Structurizr and LikeC4 reject an undefined reference

The table states what each project's own pages said on 2026-12-09. The sources are listed at the end.

| | Structurizr | LikeC4 | Graphviz | Mermaid |
| --- | --- | --- | --- | --- |
| Latest | application 2026.10.26, library 6.2.4 (both 2026-10-26) | 1.61.1 (2026-11-23) | 16.1.3 (2026-12-06) | 12.4.1 (2026-12-01), mermaid-cli 12.2.0 (2026-11-02) |
| License | Apache-2.0. The `server` command needs a paid license when run from the prebuilt binaries, while `validate`, `inspect`, `export`, and `local` are free | MIT | EPL-2.0 | MIT |
| Maintenance | One consolidated repository, last pushed 2026-12-07. The old `structurizr/cli` and `structurizr/lite` repositories were archived in February 2026. One contributor is visible | Last pushed 2026-12-09, about 12 releases from April to November 2026. One maintainer has about 71% of the top contributors' commits | Last commit 2026-12-09, six releases from August to December 2026 | Last commit 2026-12-09, mermaid-cli roughly monthly |
| Runs on | Java 21, or Docker. The image is 280 MB | Node 22.23.3 or later. The install pulls in Playwright and comes to 217 MB here | A system package, or the 1.32.1 WebAssembly build in Node with no browser | Node 22.13 or later, and headless Chromium through Puppeteer for any rendering |
| Model | People, systems, containers, components, custom elements, deployment, groups, tags, and properties | User-defined element and relationship kinds, tags, metadata, nesting, and deployment | Nodes, edges, clusters, and attributes, with no meaning attached | A diagram, not a model. The C4 diagram has no automatic layout, and `architecture-beta` is beta |
| Views from one model | Yes, with include and exclude expressions | Yes, with include predicates | No | No |
| Rejects an undefined reference | Yes, with the line number | Yes | No, it creates the node | No, the `architecture-beta` parser accepts it, and a flowchart creates the node by design (not run) |
| Rejects a duplicate id | Yes, with the line number | Yes | No, it merges the two | No, the `architecture-beta` parser accepts it |
| Other built-in checks | `inspect` flags missing descriptions, missing technology, disconnected elements, and elements in no view. Custom inspectors are Java plugins | `validate` covers syntax, semantics, and layout drift. Custom rules are tests over its TypeScript model API | The `acyclic`, `tred`, `sccmap`, and `gvpr` tools | `mermaid.parse()` checks syntax only |
| Machine-readable model | `export -format json` | `export json`, and a TypeScript API | `-Tjson` and `-Tdot_json` | No documented export of the parse tree |
| SVG | Through Playwright and headless Chromium. The export page says the feature isn't in the Docker image, while the changelog says it shipped in 2026.04.19, and this evaluation didn't resolve the conflict | No SVG export. It generates DOT, D2, Mermaid, and PlantUML, and renders PNG through Playwright | Native, with no browser | Through mermaid-cli and Chromium |
| Dependency direction, cycles, layering | None built in | None built in | `acyclic` reports cycles | None |

None of the four checks dependency direction or layering out of the box. Structurizr's 49 inspection results on the pilot model were all missing descriptions, missing technology, and one workspace scope warning (`1108-pilot/results/structurizr-inspect.txt`), so they add review noise rather than structural checks.

#### 2. pytm and Threagile model threats, not architecture, and neither carries wfctl's threat codes

pytm 1.4.1 (2026-11-01, MIT plus MITRE's CAPEC data license) builds its model in Python and was last committed to on 2026-12-09. Threagile's last tagged release is 0.9.1 from 2024-07-30, its own release notes list 1.0.0 as unreleased, and its last commit was 2026-04-08. Its diagrams come out as PNG only.

The pilot modeled the `security-findings-filing-opt-in` data flow in pytm (`b-security/tm.py`), with its three sides as boundaries:

1. pytm drew the data-flow diagram as DOT and reported 81 findings from its threat library (`1108-pilot/results/pytm.txt`), such as buffer overflow, CSRF, and argument injection. The 81 come from 41 distinct threats, listed in that file. Read beside the record's threat model, none of them matches an item, since the control is about whether wfctl files a finding, not about an attack on a network service.
2. pytm accepted the wfctl codes attached to each flow as an extra attribute, then dropped them from its `--json` export. A check that reads the export can't see them.
3. pytm's threat library has no STRIDE category, while wfctl's codes start with one (`threat-model.md`). Threagile 0.9.1 does give each risk category one (`model/types.go`), but a category isn't a wfctl code.

As a result, neither tool can be the source for wfctl's threat markers. We didn't choose to map pytm's library onto wfctl's codes, because the mapping would be written by hand for every record and the library's threats don't describe wfctl's controls. Threagile wasn't run, since its last release is two years old and it can't produce an SVG.

#### 3. In the component-dependency example, the rule script caught every structural error, and the tools caught only the two syntax errors

Pilot A models wfctl's seven contexts, the two shared packages, and the six outside parties in LikeC4 (`a-context-map/model.c4`, 106 lines) and in Structurizr (`a-structurizr/workspace.dsl`, 156 lines). The 11 imports between contexts come from the code through the import check's own graph (`code_facts.py`), and the 18 flows come from the Context Map. Two views come from the one model: the Context Map and the stability view.

On the faithful model, `check_model.py` reported the same seven findings from both tools' exports:

1. The `core` and `tracker` packages import each other. This cycle is known and tracked in #901.
2. Six import labels, such as `_io, _md, _paths`, name private modules that the code reaches through the package's re-exports. The import graph sees an import of `wfctl.core`, so it can't confirm these labels. The hand-drawn stability SVG carries the same six labels, plus four more that pilot A's model leaves out. The generated SVG also leaves out the hand-drawn one's commit counts.

The table shows which layer caught each seeded error, from `1108-pilot/results/likec4-mutations.json`, `results/pilot-a-notes.md`, and `results/syntax-layer.txt`. Only M1 and M2 were seeded into the Structurizr model. Its `validate` checks syntax only, so M3 to M8 would likely pass it too, but that wasn't run:

| Seeded error | LikeC4 `validate` | Structurizr `validate` | Graphviz | Mermaid parser | Rule script |
| --- | --- | --- | --- | --- | --- |
| M1: an arrow to an element that doesn't exist | Caught | Caught, with the line | Missed | Missed | Caught as a missing import |
| M2: a duplicate element id | Caught | Caught, with the line | Missed | Missed | Missed |
| M3: an import left out of the model | Missed | Not run | n/a | n/a | Caught |
| M4: an invented import from a stable context to a volatile one | Missed | Not run | n/a | n/a | Caught three ways: no such import, wrong direction, no map arrow |
| M5: a shared package moved below the stability line | Missed | Not run | n/a | n/a | Caught, only because it makes an existing import point the wrong way |
| M6: two contexts claiming one package | Missed | Not run | n/a | n/a | Caught |
| M7: an import with no Context Map arrow behind it | Missed | Not run | n/a | n/a | Caught |
| M8: an arrow drawn the wrong way round | Missed | Not run | n/a | n/a | Caught |

`likec4 export json` still wrote a model after `validate` failed on M1, leaving out the broken arrow. A pipeline built on it has to stop on a failed `validate` before it exports.

A person still decides which band a context belongs in. M5 was caught only because the move created a wrong-way import. A context placed in the wrong band with no import crossing the line passes every check, since the bands come from commit counts that the model doesn't hold.

The hand-drawn stability SVG matches the code today: its 11 arrows are the 11 imports. That was confirmed only by matching each line's end coordinates to a box, since nothing in the file says which boxes an arrow joins. No check reads it, as `drawing-style.md` says of every view's drawing.

#### 4. In the security example, the model adds one check wfctl doesn't have, and a misplaced marker still needs a person

Pilot B models the same data flow in LikeC4 (`b-security/model.c4`), with each threat code attached to its flow as metadata naming the control's response. `check_threats.py` reads the record's three lists with wfctl's own reader and compares them with the model. The rule script's column comes from `results/build-b.txt`. The middle column comes from reading `wfctl/arch/_threat_codes.py`, since no mutation was run against the hand-drawn SVG:

| Seeded error | wfctl's check today, on the hand-drawn SVG (from the code) | Rule script on the model |
| --- | --- | --- |
| B1: an accepted threat drawn as caught | Missed, since `_threat_codes` compares the set of codes and not each marker's shape | Caught |
| B2: a threat left off every flow | Caught | Caught |
| B3: a marker for a code the record doesn't have | Caught | Caught |
| B4: a threat moved to a different flow | Missed | Missed |

B4 is what `drawing-style.md` already leaves to the person looking at the drawing. A model makes the flow a threat sits on explicit, but nothing in the record says which flow each item targets, so no check has an answer to compare it with.

A rule written from general threat-modeling practice, that a caught or accepted threat sits on a flow crossing a trust boundary, flagged I1, I2, I3, and I5 on the faithful model (`results/check-threats-base.txt`). The rule is wrong for wfctl, since the record draws a marker where the control responds, inside wfctl, and not where the request enters. A model check is only as right as the convention it encodes, so its rules have to come from wfctl's conventions (#947) rather than from a tool's defaults. That's why trust boundaries are marked unsupported as a mechanical check in row D. The model can say which zone each element is in, while whether a threat belongs on a crossing is a convention a person sets.

#### 5. Graphviz output is deterministic, and it passes wfctl's SVG reader only after a post-processing step

Each generated view was rendered twice with the WebAssembly Graphviz build, and both renders were byte-identical. Raw Graphviz SVG fails wfctl's reader and the drawing style in four ways:

1. It declares a DOCTYPE, which `read_svg` refuses.
2. Its root group carries a `transform`, and the style asks for absolute coordinates, since wfctl measures each label at its written `x`.
3. It has no `<style>` block and no dark-mode colors.
4. It can't put a class on a `<text>` element, so it can't mark a label as a `threat-code`.

`postprocess.py` (115 lines) fixes all four. It folds the transform into the `viewBox`, adds the style block with GitHub's light and dark colors, and puts a class on each text from the group around it. After it runs, `read_svg` reports no problem, reads 19 labels from the stability view, and reads all 11 threat markers from the security view (`1108-pilot/generated/`, with the reader's output in `results/pilot-a-notes.md` and `results/build-b.txt`).

Two drawing conventions don't survive generation. Graphviz places boxes by rank with curved edges, while the style asks for boxes on a grid at coordinates the author chooses. And the generated files are larger: 12.6 KB for the stability view, against 6.9 KB for the hand-drawn one. Generation removes drift, since the SVG is rebuilt from the model on every change. Passing wfctl's reader doesn't show that a file renders well. The first committed SVGs passed it while their text inherited each box's stroke and smeared, ordinary arrows stayed black in dark mode, and the security view's markers were unreadable there. A code reviewer found this by rendering them, and `postprocess.py` now fixes it. The maintainer judged the stability view "not looking great" before the fix, so that judgement isn't a fair test of Graphviz, though the layout is the same since. Row H stays Outstanding.

This bears on #1090 only in one way. A generated SVG passes the same reader as a hand-drawn one, so publishing it to an issue or a PR needs no separate path.

#### 6. wfctl already keeps three structured models in its docs, and only two are checked

The pilot's models repeat facts wfctl already holds in parseable form:

1. The Context Map's Mermaid block on the domain page. `check_imports.py` parses it in CI, refuses an arrow to an undeclared node or an unknown context, and checks every import against it. It doesn't refuse a duplicate node id.
2. The fenced blocks at the foot of `views/current-state.md`, which `tests/test_architecture_view.py` compares with an import graph derived from the source.
3. The container view's Mermaid block, with its stores and processes in `stable` and `volatile` subgraphs. Nothing reads it. Its arrows say "calls", not whether the process reads or writes the store, so the single-writer check #743 proposes has nothing to read until each arrow says which it is.

The stability bands are the fact missing from all three. Today they exist only as box positions in the hand-drawn SVG and as two lists in the prose on the domain page.

#### 7. The low-complexity control gains nothing from a model

`record-drawing-can-be-svg`'s drawing has four boxes, five edges, no threat model, and no box backed by code. Its LikeC4 model (`c-control/model.c4`) is 28 lines and validates. The only checks it makes possible are syntax checks. While the record is proposed, `wfctl doctor` already checks that every label shares a word with the record's prose, which covers the rest. As a result, the model is a second copy of the drawing to keep in step, with no check gained.

This isn't a rare case. Of the 38 SVGs in the arch root, 14 have six boxes or fewer, six edges or fewer, and no threat markers (`c_inventory.py`, output in `results/inventory.txt`). Only 3 carry threat markers, while 13 records have a threat model, since records accepted before the marker convention aren't required to draw them.

#### 8. Decision tables and TLA+ check behavior, and the static model checks structure, so neither stands in for the other

A static model and its graph checks answer which parts exist, which depend on which, and who owns what. They can't say anything about order, such as whether a sign-off can be reused after the spec changes. That's what #1079's TLA+ model found and its decision table couldn't (`1079-evaluation.md`, findings 4 and 7).

TLA+ and decision tables answer what sequences of steps can happen. They can't say whether a module imports another or whether a drawing matches the code. The two kinds of model meet only where a record names both, such as a record whose decision changes who may continue past a BLOCKER and also moves a dependency. That's traceability by the record's name, not a shared model, and the same holds for the domain page's invariants.

Neither kind establishes that the model represents the intended design. A model can validate, match the code, and still encode a wrong decision, as the trust-boundary rule in finding 4 shows. That judgment stays with the maintainer reviewing the record.

#### 9. A model costs more to keep than the drawing it replaces, unless a check reads it

Authoring cost in this session, as an agent-stated estimate: about 20 minutes per example model, and about 90 minutes for the scripts, most of it on post-processing and mutations. The session's own token use isn't visible from inside it. The three research subagents reported 62,762, 69,968, and 80,255 tokens.

| Cost | Hand-drawn SVG today | Model plus generated SVG |
| --- | --- | --- |
| Author | One SVG per record, written against `drawing-style.md` | A model, then a generation step. Layout is no longer the author's choice |
| Review | The maintainer reads the drawing and checks it against the prose | The maintainer reads the model's diff and the generated drawing |
| Setup | None | Node and 217 MB of packages for LikeC4, or Java 21 or a 280 MB image for Structurizr, plus Graphviz. wfctl has no runtime dependencies today |
| Drift | Nothing catches a stale drawing except the label-word check and, for threat codes, the marker check | None for the drawing, since it is regenerated. The model can still drift from the code unless a check reads both |
| Checks gained | Threat-code sets, label words | Conformance, direction, cycles, ownership, and marker response, but only through a script wfctl writes and maintains |

Installing the tools took a person's approval in this session. The host refused the first install until the maintainer added allow rules for the scratch folder, and one `npm init` wrote into the repository's own `package.json` and had to be restored. A CI job that installs Node packages or pulls an image from a third party is a new supply-chain surface for wfctl.

#### 10. Recommendation

We don't recommend adopting Structurizr or LikeC4. The rule scripts caught every seeded error the modeling tools missed, except a threat marker moved to the wrong flow, which no layer caught. The dependency script also reported the same findings on both tools' exports of the unseeded model. What the tools added over wfctl's existing Mermaid parser is one syntax check, a duplicate id. Against that, they bring a Node or Java dependency, image export through a headless browser, no SVG export at all in LikeC4, and a tool history that changed in 2026 when Structurizr archived its CLI. Mermaid and Graphviz alone can't be the model, since both accept an undefined reference.

The maintainer approved the styled LikeC4 view in finding 11. That is a reason to consider it for pictures people read, not for the checks.

The model wfctl needs is the one it already parses. #743 should keep its scope and its goal. One part of its approach should change before implementation: the checks read the facts from a parseable block beside each view, as `check_imports.py` and `test_architecture_view.py` already do, and not from where boxes and arrows sit in an SVG. Point 4 of #743 reads the stability line from the drawing alone. Finding 3 shows that matching arrows to boxes by coordinates works only by hand, so the bands belong in the block, and the SVG is either generated from it or checked against it. The container view's arrows need to say read or write before its single-writer check can run (finding 6).

The smallest useful pilot generates one view from the model wfctl already checks:

1. **What it builds.** A dev-only test generates the Context Map stability SVG from the domain page's Context Map, the import graph, and a bands table added to the domain page. It uses Graphviz and the post-processing step from this pilot, then fails when the committed SVG differs from the generated one or when an import crosses the line the wrong way.
2. **Expected outcome.** The stability drawing can't drift from the imports. A wrong-way import fails CI without anyone noticing a red arrow.
3. **How it's verified.** The eight mutations from finding 3 run as tests against the domain page's model. The maintainer compares the generated SVG with the hand-drawn one and decides whether it reads well enough to replace it.
4. **Effort.** About a day of agent work. The generator and post-processor exist here, and the import graph and map parser exist in `check_imports.py`.
5. **Limits.** It covers one view, and Graphviz becomes a dev dependency. It decides nothing about record drawings, which finding 7 shows mostly don't benefit. Whether the generated layout is readable is the open question the pilot answers, since the one render the maintainer judged had the text bug from finding 5. Its three inputs also hold neither the commit counts nor the private-module labels, so replacing the hand-drawn SVG would drop them or need a hand-typed source that can drift.

If the maintainer finds the generated layout unreadable, the alternative is to keep hand-drawn SVGs and give each edge and marker data attributes naming the elements it joins, so a test can compare the SVG with the model without reading coordinates. We didn't choose this as the pilot, because it leaves the author keeping two copies in step and the check only reports drift after it happens.

Two changes would need separate approval. Generated views don't keep the grid layout that `drawing-style.md` asks for, which is a change to the #770 and #783 conventions. And a check that a threat sits on the right flow needs each threat model item to name its flow, which is a change to #947's record format. #739's set of required views doesn't change.

#### 11. The maintainer approved a styled LikeC4 view, and a script can shortlist its layouts

This finding came from rendering the stability view in more tools after the findings above, with the maintainer judging each render on 2026-12-10:

1. The pilot's generated Graphviz SVG was "not looking great", with the text bug from finding 5.
2. A hand-written Mermaid flowchart (`d-layout/hand-written.mmd`) was "much better", though its light arrows were hard to read. The saved source has the darker arrows, and its viewer wasn't recorded.
3. LikeC4 with both groups, the commit counts, and every import label was "not horrible".
4. The same LikeC4 view with larger text, grey shared packages, and dashed boxes for the two contexts with no code package was "significantly better".
5. The same view with right-angle arrows was "much better", and the maintainer asked for more space between the two groups.
6. The layout the search picked for that view, with the longest label set one module per line, is the one the maintainer approved.

LikeC4 lets the model set color, shape, size, text size, border, and spacing, but its automatic layout still decides where the boxes and lines go. `search_layouts.py` tries 600 layouts by changing the direction, the spacing, and the order of the boxes and groups. It then ranks them using the positions in LikeC4's JSON export, penalizing crossed lines, lines through boxes, overlapping labels, long lines, and an awkward page shape (`results/layout-search.txt`).

The first search used LikeC4's default curved arrows. Against the styled view it started from, its pick had one crossing instead of three and lines about 13% shorter. The maintainer never judged it.

LikeC4 also draws right-angle arrows (`autoLayout TopBottom 250 100 ortho`), and `search_layouts.py --ortho` searches with them. That mode also widens the spacing it tries and penalizes a gap under 150 pixels between the two groups (`results/layout-search-ortho.txt`). Its pick, now in `d-layout/model.c4` and rendered in `generated/context-map-stability-likec4.png`, has no crossings and no label overlapping a box, a line, or another label, and puts 149 pixels between the groups. The view it started from had one crossing, two label overlaps, and 8 pixels between the groups. With right-angle arrows, LikeC4 places each label beside its line rather than on it, so the longest label is set one module per line to keep it clear of the next line. The agent picked the layout from the top two by eye, because the score can't tell a crowded layout from a clear one. The renders in items 3 and 4 weren't saved, and item 4 was rebuilt from the search's starting settings for items 5 and 6.

Three limits keep this from changing the recommendation:

1. LikeC4 has no SVG export, so the render is a PNG and can't replace the committed drawing, which wfctl's SVG reader checks.
2. The commit counts and import labels in the model are typed by hand, so nothing stops them drifting from the code.
3. The score's weights are the agent's choice and were tried on this one view.

### Assumptions and limits

1. Tool facts are what each project's pages and APIs said on 2026-12-09, gathered by subagents with web fetches. Each fact carries its source below. A fetch tool that summarizes pages read them, so a quoted figure is a summary rather than a verbatim quote.
2. The import facts come from `check_imports.py`, so they inherit its rules, such as which modules count as wiring.
3. The seeded errors are ones this evaluation chose. A real agent's mistakes may fall where no check looks, such as B4.
4. Structurizr's SVG export wasn't run, since its documentation disagrees about whether the Docker image includes it.
5. Mermaid was tested through `@mermaid-js/parser`'s `architecture-beta` grammar only. wfctl's Context Map is a flowchart, which creates a node for an undefined reference by design, the same as Graphviz. Whether the full renderer rejects M1 or M2 wasn't tested.
6. Authoring times are the agent's estimates.

### Sources

Each page or API response was read on 2026-12-09.

- Structurizr: https://api.github.com/repos/structurizr/structurizr, https://api.github.com/repos/structurizr/structurizr/releases, https://github.com/structurizr/cli, https://api.github.com/repos/structurizr/lite, https://raw.githubusercontent.com/structurizr/structurizr/main/LICENSE, https://docs.structurizr.com/binaries, https://docs.structurizr.com/commands, https://docs.structurizr.com/export, https://docs.structurizr.com/export/png-and-svg, https://docs.structurizr.com/inspect, https://docs.structurizr.com/workspaces/inspections, https://docs.structurizr.com/dsl/language, https://docs.structurizr.com/dsl/identifiers, https://github.com/structurizr/structurizr/blob/main/changelog-application.md
- LikeC4: https://api.github.com/repos/likec4/likec4, https://api.github.com/repos/likec4/likec4/releases, https://registry.npmjs.org/likec4/latest, https://likec4.dev/tooling/cli/, https://likec4.dev/guides/validate-your-model/, https://likec4.dev/tooling/model-api/, https://likec4.dev/dsl/model/, https://likec4.dev/dsl/relationships/, https://likec4.dev/dsl/views/, https://likec4.dev/dsl/views/layout/
- Graphviz: https://gitlab.com/api/v4/projects/graphviz%2Fgraphviz/releases, https://gitlab.com/api/v4/projects/graphviz%2Fgraphviz/repository/commits, https://graphviz.org/license/, https://graphviz.org/download/, https://graphviz.org/docs/outputs/json/, https://graphviz.org/docs/cli/acyclic/, https://graphviz.org/documentation/, https://registry.npmjs.org/@hpcc-js/wasm-graphviz/latest
- Mermaid: https://api.github.com/repos/mermaid-js/mermaid/releases, https://api.github.com/repos/mermaid-js/mermaid-cli/releases, https://registry.npmjs.org/mermaid/latest, https://registry.npmjs.org/@mermaid-js/mermaid-cli/latest, https://raw.githubusercontent.com/mermaid-js/mermaid-cli/master/src/index.js, https://mermaid.js.org/syntax/c4.html, https://mermaid.js.org/syntax/architecture.html, https://mermaid.js.org/config/usage.html, https://mermaid.js.org/config/schema-docs/config.html
- pytm: https://pypi.org/pypi/pytm/json, https://api.github.com/repos/OWASP/pytm/releases, https://raw.githubusercontent.com/OWASP/pytm/master/LICENSE, https://github.com/OWASP/pytm, https://raw.githubusercontent.com/OWASP/pytm/master/pytm/threatlib/threats.json
- Threagile: https://api.github.com/repos/Threagile/threagile/releases, https://raw.githubusercontent.com/Threagile/threagile/master/docs/releases.md, https://hub.docker.com/v2/repositories/threagile/threagile/tags, https://raw.githubusercontent.com/Threagile/threagile/master/pkg/report/graphviz.go, https://raw.githubusercontent.com/Threagile/threagile/master/docs/risk-rules.md, https://raw.githubusercontent.com/Threagile/threagile/master/docs/model.md

### What waits on the maintainer

1. Whether to fund the stability-view pilot in finding 10, after looking at the fixed `1108-pilot/generated/context-map-stability.svg` beside the hand-drawn one.
2. Whether #743 takes the revision in finding 10: facts from a parseable block beside each view, bands in that block, and read or write on each container arrow.
3. Which of these proposed follow-ups to file:
   1. Revise #743's approach as finding 10 describes.
   2. Add the stability bands to the domain page as a table the import check reads.
   3. The stability-view generation pilot.
   4. Make `check_imports.py` refuse a duplicate node id in the Context Map.
   5. Add read or write to the container view's arrows, and a check that reads them.
   6. A check that a threat marker's shape matches the list its item is in (B1), which wfctl's marker check could add without any model.
   7. Consider LikeC4, with the layout search from finding 11, for rendered pictures of a view that sit beside the committed SVG. Mermaid, which the Context Map is already written in, is the other candidate from finding 11.
