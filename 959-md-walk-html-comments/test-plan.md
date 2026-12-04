# Test plan: A heading inside an HTML comment ends a record section

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| issue #959 | d02e32ad52bc8947798c043f08c6813b9d043cc1 |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |

## Policy

`docs/architecture/testing-policy.md` applies. The change fixes a bug, so it
commits a failing test that reproduces the bug before the fix, and claims no
exemption.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #959, Shape 1 | The walk doesn't report any line from one opening with `<!--` to the line holding `-->` as prose | unit | planned | C1 |
| O2 | issue #959, What happens | The threat model in the issue's example reads one item, and the `# draft note` line inside the comment doesn't end the section | unit | planned | C2 |
| O3 | handoff | A fence inside a comment opens no block, so the lines after the comment are prose | unit | planned | C3 |
| O4 | handoff | A `<!--` inside a fence opens no comment, so the fence closes where it did before | unit | planned | C4 |
| O5 | handoff | A one-line `<!-- … -->` closes on its own line | unit | planned | C5 |
| O6 | `_shape._blocks` docstring | `_shape` doesn't group a comment as a fenced block | unit | planned | C6 |
| O7 | issue #959, Shape 2 | `_evidence`'s own comment handling still agrees with the walk | unit | reused | C7 |
| O8 | testing-policy.md | The test reproducing the bug fails before the fix | unit | planned | C1, C2 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new, tests/test_md.py: a multi-line comment's lines, delimiters included, are not prose | O1, O8 | yes |
| C2 | new, tests/test_arch_threat_codes.py: a heading inside a comment in the threat model doesn't end the section | O2, O8 | yes |
| C3 | new, tests/test_md.py: a fence inside a comment opens no block | O3 | yes |
| C4 | new, tests/test_md.py: a comment opener inside a fence is fenced text | O4 | |
| C5 | new, tests/test_md.py: a one-line comment ends on its own line | O5 | yes |
| C6 | new, tests/test_md.py: a comment line is marked as a comment, and a fenced line isn't | O6 | yes |
| C7 | the existing `quoted_out` tests | O7 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C1, C5: multi-line and one-line comments, and an opener indented up to three spaces |
| P2 silence reads as success | no: the walk reports every line |
| P3 presence stands in for the condition | no: nothing counts presence |
| P4 two components disagree | C3, C4, C7: the walk and `_evidence` resolve a fence inside a comment, and a comment inside a fence, the same way |
| P5 gate trusts an input the actor can change | no: `agent-accept` reads a threat model heading from every raw line, so a heading hidden in a comment still blocks it |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step changes |
| P8 second host behaves like the first | no: the change only parses text |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | C1: an unclosed comment takes the rest of the document, as an unclosed fence does |
| P11 instructions contradict the code | no: no skill names the walk's rule |

## Escalations

None.

## Assumptions

- A comment that opens partway through a line is inline HTML in CommonMark, so
  the walk leaves it as prose. The readers that care about those, `_evidence`
  and `_sections`, already strip them themselves.

## Completion criteria

- C1, C2, C3, C5, and C6 fail on the code before the fix and pass after it.
- C4 and C7 pass before and after.

## Assessment

Pending: no assessor runs before code on this route (#878).

## Open clarifications

None.
