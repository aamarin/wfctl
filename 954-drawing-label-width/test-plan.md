# Test plan: The drawing label check stops warning on captions that fit

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| issue #954 | d02e32ad52bc8947798c043f08c6813b9d043cc1 |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| docs/architecture/design/740-one-drawing-reader.md | cad19ec9ca90d06b9bb33c5a73b5bcb6903a5085 |
| docs/reference.md | e3b37f44bb6846c19fbd98e727f13d617a4b97fd |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters when a warning
fires and what it says, so it commits a failing test before the fix, and no
exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #954, criteria 1 and 2 | A 118-character caption at 13px, starting at x=20 in an 800px drawing, is not reported past the edge | unit | planned | C1 |
| O2 | issue #954, criterion 3; 740-one-drawing-reader.md, Verification | A caption that runs off the edge when rendered is still reported | unit | planned | C2 |
| O3 | issue #954, criterion 4 | The warning tells the reader to open the drawing and check it before changing it | unit | planned | C3 |
| O4 | issue #954, criterion 2 | The three captions the issue names, in the repository's drawings, are no longer reported | manual | planned | C4 |
| O5 | testing-policy.md | The test reproducing the false warning fails before the fix | unit | planned | C1, C3 |
| O6 | issue #954, criterion 1 | The estimate still errs toward a warning, so it reads wider than the text renders | manual | planned | C4 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: a 118-character caption at x=20 and 13px in an 800px drawing is not past the edge | O1, O5 | yes |
| C2 | new: the same caption in a 600px drawing, where it renders to about x=665, is past the edge | O2 | |
| C3 | tests/test_arch_drawing_svg.py::test_doctor_warns_about_a_label_past_the_edge_on_a_proposed_record and ::test_a_multi_kind_record_gets_the_edge_check_on_each_kinds_svg, expecting the new message | O3, O5 | yes |
| C4 | manual: run the SVG reader over `docs/architecture/drawings/*.svg`, confirm none of the three drawings reports a label, and compare the new estimate against Helvetica's published character widths for every long label | O4, O6 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: the change alters a width factor, not a text match |
| P2 silence reads as success | no: no step or file is read for success |
| P3 presence stands in for the condition | no: nothing counts presence |
| P4 two components disagree | C3: the message `_records.py` emits is the one the tests and `docs/reference.md` describe |
| P5 gate trusts an input the actor can change | no: the check warns and gates nothing |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step changes |
| P8 second host behaves like the first | no: the estimate runs in Python, and rendering differences across fonts are covered by O6's margin |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: the parsing of sizes and edges is unchanged |
| P11 instructions contradict the code | no: the drawing-style reference names no width factor |

## Escalations

None.

## Assumptions

- Helvetica's published advance widths stand in for a render. The issue
  suggests `qlmanage -t`, which needs macOS, and this machine has no SVG
  rasterizer or the fonts the drawings name. The issue's own measurement, about
  0.42 of the font size per character, sits below Helvetica's estimate for the
  same caption (0.44), so Helvetica errs in the same direction as the check.
- Bold labels render about 5% wider than regular ones. The new factor leaves
  room for that on every long label in the repository's drawings.

## Completion criteria

- C1 and C3 fail on the code before the fix and pass after it.
- C2 passes before and after the fix.
- C4 shows no label reported in the three drawings, and the new factor above
  the widest long label's Helvetica estimate.

## Assessment

Pending: no assessor runs before code on this route (#878).

## Open clarifications

None.
