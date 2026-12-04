# Test plan: Threat markers on architecture drawings

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 17c479aea625f7e02112b115205cca89bf9d75cc |
| spec.md | ca3b9d0086e2ec2327b78820971139ff611d033a |
| issue #947 | c687a6e76b2e53f392e90148026a136be4845aeb |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| plan.md | 0a6f23f364474b08060ebc7e570253eb46c9a6a8 |
| research.md | 884d542237684cc7f1dcfed0cb3b2542de1a5ab1 |
| data-model.md | 0640c6acbeef0c679276e2e42fe45b514ddaaa35 |
| quickstart.md | 597607ed09bb0e604a29c874d693345543e6d05b |
| contracts/doctor-and-accept.md | bd21360650059fcf046e1c1cd721f0ec376405f9 |

## Policy

`docs/architecture/testing-policy.md` applies. Every change passes the five commands `wfctl verify` runs, and a change that alters behavior commits a failing test before the code that makes it pass. This change alters behavior, since `wfctl doctor` gains a warning and `wfctl arch accept` gains a refusal, so no exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-010, US2 scenario 1 | A proposed record with a marker whose code has no item in its threat model gets a warning naming the record and the marker | unit | planned | C1 |
| O2 | FR-011, US2 scenario 2 | A proposed record with an item whose code has no marker on its SVG drawing gets a warning naming the record and the item | unit | planned | C2 |
| O3 | US2 scenario 3 | A proposed record where every code has both a marker and an item gets no marker warning | unit | planned | C3 |
| O4 | FR-012, US3 scenario 1 | A record with no `## Threat model` section gets no marker warning, whatever its drawing holds | unit | planned | C4 |
| O5 | FR-012, US3 scenario 2 | An accepted record gets no marker warning, with or without codes in its lists, and with or without a mismatch | unit | planned | C5 |
| O6 | FR-012, US3 scenario 4 | A proposed record whose drawing is a fence and not an SVG gets no marker warning, with or without codes. The uncoded proposed record with an SVG moved to O27 after the plan walkthrough, since it now warns | unit | planned | C6 |
| O7 | FR-013 | A list item or a code shown inside a fenced example in the threat model section is not counted | unit | planned | C7 |
| O8 | FR-002, FR-009, spec Edge Cases (code forms and heading forms) | `L` codes and the six STRIDE codes are read, a code with another letter such as `X1` is not, and a label holding a code plus other words is not a marker | unit | planned | C8 |
| O9 | FR-015 | A marker label such as `I1` doesn't trigger the existing "label appears nowhere else in the record" warning | unit | planned | C9 |
| O10 | spec Edge Cases | The same code on two flows of one drawing counts once, and a repeated marker never produces a second warning. A repeated item code is O23's, since clarify made it a finding | unit | planned | C10 |
| O11 | FR-016, spec Edge Cases | A malformed SVG, a missing SVG file, or a threat model section with an unclosed fence never stops `wfctl doctor`, and the existing drawing warning still prints | unit | planned | C11 |
| O12 | SC-003 | Every record under `docs/architecture/` gets no marker warning or blocker, and the reader finds the items in every existing threat model | integration | planned | C12 |
| O13 | FR-006, FR-007, FR-008, US1 scenario 2 | `drawing-style.md`'s skeleton `<style>` block holds the three marker classes, each with a light rule and a dark rule, and the page describes the code, the shape and color per response, and where a marker sits on a flow | unit | planned | C13 |
| O14 | FR-001 to FR-005, US1 scenarios 1 and 4 | `threat-model.md` says each list item starts with its code in parentheses, defines the code, gives the bare-code and file-naming rules, says where a marker goes, and says accepted records aren't backfilled | unit | planned | C14 |
| O15 | SC-004 | The example item and example marker the two pages show pass the check with no warning | unit | planned | C15 |
| O16 | US1 scenario 3, SC-001 | A sample record with one marker of each response renders readably in light and dark mode, with each response told apart by shape as well as color | walkthrough | planned | C16 |
| O17 | Validation Strategy | `wfctl install-skills` ships both edited pages, and the installed copies carry the new text | integration | planned | C17 |
| O18 | FR-014, US2 scenario 4 | A marker warning leaves `wfctl doctor`'s exit code what it would be without it | unit | planned | C18 |
| O19 | FR-017, US2 scenario 5, clarify Q1 | `wfctl arch accept` and `wfctl arch check-accept` refuse a proposed record with a marker that has no item or an item that has no marker, leave it proposed, and name each mismatched code | unit | planned | C19 |
| O20 | FR-017, US2 scenario 6, US3 scenario 3 | The marker check doesn't refuse a matching record, a record with no threat model, a record with no SVG drawing, or an accepted record with no codes and no markers | unit | planned | C20 |
| O21 | FR-018, clarify Q2 | An `L` code in `Must keep catching` or `Accepts`, or a STRIDE code in `Must let through`, gets a `doctor` warning and an accept refusal naming the code and its list | unit | planned | C21 |
| O22 | FR-019, clarify Q2 | A marker drawn with the wrong color or shape for its item's list gets no warning and no refusal | unit | planned | C22 |
| O23 | FR-020, clarify Q3 | Two items carrying the same code get a `doctor` warning and an accept refusal naming the code | unit | planned | C23 |
| O24 | spec Edge Cases, clarify Q4 | For a record with several SVG drawings, a code has a marker when any one drawing carries it | unit | planned | C24 |
| O25 | FR-017, US2 scenario 7, clarify Q5 | `wfctl arch accept` refuses an accepted record with a mismatch when it takes a redraw sign-off or a re-accept, names each mismatched code, and leaves the record accepted with no new `Log` line | unit | planned | C25 |
| O26 | FR-021, clarify Q6 | In a record where some items carry codes, an item with none gets a `doctor` warning and an accept refusal naming its list and number. An indented numbered line inside an item isn't counted | unit | planned | C26 |
| O27 | FR-022, US2 scenario 8, plan walkthrough W1 | A proposed record with a threat model and an SVG drawing whose items carry no codes gets a `doctor` warning and an accept refusal saying the items have no codes. An accepted record with no codes is refused only for markers on its drawing that have no item | unit | planned | C27 |
| O28 | FR-023, US2 scenario 9, plan walkthrough W2 | Accept, its `--dry-run`, and `check-accept` print a note naming each SVG drawing and saying placement isn't checked, for a record with markers that passes the check. The note doesn't change the exit code, and `doctor` doesn't print it | unit | planned | C28 |
| O29 | FR-024, plan walkthrough W2 | `threat-model.md` tells the author to render the drawing, show it to the user, and say placement isn't checked when asking for an accept | unit | planned | C29 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: proposed record whose SVG has marker `I2` and whose lists have no `I2` warns "marker 'I2' has no item" | O1 | yes |
| C2 | new: proposed record whose list has item `(I1)` and whose SVG has no `I1` marker warns "item 'I1' has no marker" | O2 | yes |
| C3 | new: proposed record with `I1`, `T1`, `L1` each on the drawing and in a list gets no marker warning | O3 | |
| C4 | new: proposed record with an SVG marker and no threat model section gets no marker warning | O4 | |
| C5 | new: accepted record with a mismatch, and one with no codes, each get no marker warning | O5 | |
| C6 | new: proposed records with a fence drawing, one with uncoded items and one with coded items, each get no marker warning | O6 | |
| C7 | new: a fenced example of a coded item inside the threat model section, with no real coded item, is not counted | O7 | |
| C8 | new: items coded `S1`, `T1`, `R1`, `I1`, `D1`, `E1`, `L1`, and `I10` are read; items coded `X1`, `I0`, `I01`, and `I` with no number are not; a label `I1 token` is not a marker. A record headed `## Threat Model` with `### Must Keep Catching` is read the same as the lowercase form, and so is one headed `## Threat model for the token`, so each one's mismatch warns. The same mismatch under a setext `Threat model` heading, or under `### Threat model`, gets no warning | O8 | |
| C9 | new, beside the tests in tests/test_arch_labels.py: a drawing whose labels are `I1` and `I10` gets no "appears nowhere else" warning. `I10` is three characters, so the length rule alone doesn't skip it (research R-005) | O9 | yes |
| C10 | new: marker `I1` drawn on two flows with one `I1` item gets no warning; the same with no item gets one warning, not two | O10 | |
| C11 | new: malformed SVG, a broken SVG link, and a threat model section with an unclosed fence each leave `doctor` running, with the existing drawing warning still printed. A record with two SVG drawings, the second broken and holding the only `T1` marker, gets no "has no marker" warning for `T1`, and a repeated code in its lists is still reported. A record whose only SVG is broken, with a repeated code and an uncoded item in its lists, gets both list warnings and no marker warning | O11 | yes |
| C12 | new: run `validate` and `accept_blockers` over every record in `docs/architecture/`, each with its real status, and assert no marker problem. Then, for each of the seven records with a threat model, assert the reader finds at least one item in its lists, so a reader that misread their numbering would fail here rather than pass silently | O12 | |
| C13 | tests/test_drawing_style_links.py plus new: parse the skeleton's `<style>` block and assert the three marker classes each appear in the base rules and in the `prefers-color-scheme: dark` rules, and the page mentions the code, shape, color, and placement | O13 | yes |
| C14 | tests/test_threat_model_skills.py plus new: assert the page states the code at the start of an item (FR-001), the code's letter and counter rules (FR-002), the bare-code and file-naming rules (FR-003), that a record with an SVG puts a marker on the item's flow (FR-004), and that accepted records aren't backfilled (FR-005) | O14 | yes |
| C15 | new: extract the example item from `threat-model.md` and the example marker from `drawing-style.md`, build a record from them, and assert no marker warning | O15 | |
| C16 | walkthrough: draw a sample record and SVG with one caught, one accepted, and one let-through marker, render both modes in headless Chrome, and look at both PNGs | O16 | |
| C17 | walkthrough: run `uv run wfctl install-skills`, then read the installed `drawing-style.md` and `threat-model.md` and confirm the new text is there | O17 | |
| C18 | new: run `wfctl doctor` on a tree whose only finding is a marker warning, and assert the exit code matches the same tree with the marker fixed | O18 | |
| C19 | new, beside the `accept_blockers` tests in tests/test_arch_records.py: the records from C1 and C2 each get a blocker naming the code, and `wfctl arch check-accept` exits non-zero with the record left proposed | O19 | yes |
| C20 | new: the records from C3, C4, and C6, and C5's accepted record with no codes and no markers, get no marker blocker from `accept_blockers`. C5's accepted record with a mismatch is C25's, since it does get a blocker | O20 | |
| C21 | new: an item `(L1)` under `Must keep catching` and an item `(I1)` under `Must let through` each get a warning and a blocker naming the code and the list | O21 | yes |
| C22 | new: a matching record whose `I1` marker sits on a blue square gets no warning and no blocker | O22 | |
| C23 | new: two items coded `I1` with one `I1` marker get one warning and one blocker naming `I1` | O23 | yes |
| C24 | new: a record with two SVG drawings, `I1` on the first and `T1` on the second, and items `I1` and `T1`, gets no warning; removing `T1` from the second drawing gives one warning | O24 | |
| C25 | new, beside the redraw and re-accept tests for `wfctl arch accept`: an accepted record whose SVG was redrawn without its `I1` marker, and an accepted record amended to add item `(T1)` with no marker, each get a refusal naming the code, stay accepted, and gain no `Log` line. The same records with no codes are accepted as before | O25 | yes |
| C26 | new: a proposed record with items `(I1)` and `(T1)` under `Must keep catching` and an uncoded item 1 under `Accepts` gets one warning and one blocker naming item 1 under `Accepts`. An indented `1.` line inside item `(I1)` adds nothing | O26 | yes |
| C27 | new: a proposed record with three uncoded items and an SVG with no markers gets one warning and one blocker, "threat model items have no codes". An accepted record with the same text and drawing gets no blocker on its redraw path, and the same accepted record with an `I1` marker on its drawing gets "drawing marker 'I1' has no item". A proposed record whose lists use `-` bullets with no codes gets the same "items have no codes" warning and blocker as the numbered one | O27 | yes |
| C28 | new, beside the `wfctl arch accept` tests: a matching proposed record with markers prints the placement note naming its SVG path on `check-accept` and on `accept --dry-run`, exits 0, and a real accept prints it too. A record with no markers prints no note, a record with markers and a failing step prints its blockers and no note, and so does a record with markers that `kind_refusals` refuses, and `wfctl doctor` on the matching record prints no note | O28 | yes |
| C29 | tests/test_threat_model_skills.py plus new: assert the page tells the author to render the drawing, show it to the user, and say placement isn't checked, when asking for an accept | O29 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C8, C10, C26. The cases cover each STRIDE letter, `L`, a near-miss letter, a code with no number, a code on two flows, and headings in another case. C7 covers a code inside a fence, and C26 covers an indented numbered line that isn't an item |
| P2 silence reads as success | C11, C26. A broken SVG link or a malformed file must keep the existing drawing warning, so a drawing the check couldn't read isn't reported as a clean match. An uncoded item among coded ones is reported, so it can't pass as an item with nothing to mark |
| P3 presence or a count stands in for the condition | no: the check compares the set of codes on each side, never how many items or labels there are |
| P4 two components compute the same fact and disagree | C15. The docs' examples and the check must agree on what a code is |
| P5 a gate trusts an input the gated actor can change | C20, C25, C27, C28. C25 pins that a redraw or amendment of an accepted record can't drop a marker past accept. C27 pins that deleting every code from a proposed record doesn't get past accept. C28 puts placement, which the check can't read, in front of the user. `arch accept` now refuses, and the author writes both the lists and the drawing. Fixing either side is the intended way through. One way remains: an amendment that removes both the codes and the markers from an accepted record passes, and the user re-accepts it in person (research R-007) |
| P6 a fallback inherits state that belongs to something else | no: the check has no fallback and keeps no state |
| P7 a shipped step can't be invoked by the agent told to run it | C16, C17. The walkthrough follows the shipped drawing instructions the way an agent would |
| P8 a second host or shell behaves like the first | no: the check is plain Python over files, with no shell or host involved |
| P9 an install leaves state behind across versions or repeat runs | C17 covers the install. A repeat install and an upgrade are covered by the existing install tests, since this change adds no installed path |
| P10 a malformed value crashes code that promises not to | C11 |
| P11 a skill's instructions contradict the environment or the code | C13, C14, C15, C16, C29 |

## Escalations

- E1  Answered at clarify (spec.md FR-020): a repeated item code gets a warning and an accept refusal. O23 states it, and O10 no longer does.
- E2  Answered by spec.md FR-001: the code goes in parentheses at the start of the item. C1 to C8 use that form.
- E3  Answered by spec.md FR-012 and Assumptions: an accepted record stays quiet in `wfctl doctor` with or without a mismatch. O5 states it. Clarify added FR-017, so `arch accept` refuses a mismatch before a record can become accepted, and again when an accepted record takes a redraw sign-off or a re-accept (O25).

## Assumptions

- Unless a case names another file, its test goes in a new `tests/test_arch_threat_codes.py`. The C19 to C23 refusals go beside the `accept_blockers` tests in `tests/test_arch_records.py`.
- C11's broken SVG relies on `_svg_drawings` leaving out a drawing with a problem (research R-002), so the existing drawing warning is the only line printed.

- A marker is an SVG `<text>` whose whole content is the code. A marker with extra words in the same `<text>` is not read as one.
- The sample records in the tests can be written as small files in a temporary folder, the way the existing drawing tests build records.
- Headless Chrome is installed at the macOS path `drawing-style.md` gives.

## Completion criteria

Every `planned` case passes, and every `Fails before` case was seen to fail before the code was written. `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` are green, and the branch commits its release note.

## Assessment

Verdict: gaps

- PR-014: C28's blocked case uses a failing step, an `accept_blockers` result, so nothing pins that the placement note is also withheld when accept refuses through `kind_refusals` or the predecessor check, which FR-023 requires and the data model's `accept_blockers` wording leaves open.

Reviewed: plan.md 0a6f23f364474b08060ebc7e570253eb46c9a6a8 on 2026-12-04T00:17Z

## Open clarifications

- Does the doctor warning get its own accepted record? Asked in design.md, Open Questions.
- What does worktree removal do with the spec folder? Tracked in #948.
