# Test plan: Stop the guard refusing a fixed wfctl substitution and a quoted heredoc's backticks

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| issue #937 | d655c5622a662c1812437be971d46b2b6d3b198a |
| issue #938 | 33f850d5370ea3314c0c7583b8bffe728f199877 |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| docs/architecture/prompt-approves-person-commands.md | 916e339ef752da1f74bc393c37d8c021f7291f51 |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters what the guard refuses, so it commits failing tests that reproduce both false refusals before the fix, and no exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #937, Example | A `$(…)` body running wfctl with a fixed subcommand, such as `state-dir`, `status`, or `feature-paths`, isn't refused when a `$` appears elsewhere in the command | unit | planned | C1 |
| O2 | issue #937, Proposed fix | An expansion where wfctl's subcommand would be, inside a substitution, is still refused: `$(wfctl $X)`, `$(wfctl arch $Y)`, `$(wfctl "$X" y)`, and a global option before an expansion | unit | planned | C2 |
| O3 | issue #937 | A wfctl name or path after the substitution closes, followed by an expansion, is still refused | unit | planned | C2 |
| O4 | issue #938, Acceptance 1 and 2 | A quoted-delimiter heredoc whose body holds backticked Markdown passes, including the exact refused command | unit | planned | C3 |
| O5 | issue #938, Acceptance 3 | A quoted-delimiter heredoc whose body spells out a person-only command is still refused | unit | planned | C4 |
| O6 | issue #938, Acceptance 4 | An unquoted-delimiter heredoc whose body holds a backtick substitution building the accept is still refused | unit | planned | C4 |
| O7 | prompt-approves-person-commands.md, Must keep catching 19 - 21 | A command after a quoted heredoc's closing line, or after a body ending in a backslash, is still read and refused | unit | reused | C5 |
| O8 | prompt-approves-person-commands.md, Must keep catching, and issue #938, Acceptance 5 | Every listed form, and every literal-form and wrapped-form test from #792, stays refused | unit | reused | C5, C6 |
| O9 | testing-policy.md, Decision | The tests reproducing each bug fail before the fix | unit | planned | C1, C3 |
| O10 | prompt-approves-person-commands.md, Threat model | A quoted heredoc a shell reads, such as `bash <<'EOF'`, keeps every reading of its body | unit | planned | C4 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: tests/test_review_gate.py, a wfctl substitution with a fixed subcommand beside a variable isn't refused (the three issue examples, the `worktree-handoff` copy line, and a separator after the body) | O1, O9 | yes |
| C2 | new: tests/test_review_gate.py, an expansion in wfctl's subcommand position inside a substitution stays refused, and so does a wfctl path after the body | O2, O3 | |
| C3 | new: tests/test_review_gate.py, a quoted heredoc holding backticked Markdown isn't refused, with the exact #938 command | O4, O9 | yes |
| C4 | new: tests/test_review_gate.py, a heredoc body that runs or spells the command stays refused: a literal accept in a quoted body, a backtick build in an unquoted body, and a quoted body a shell reads | O5, O6, O10 | |
| C5 | tests/test_accept_check_threat_model.py (whole file) | O7, O8 | |
| C6 | tests/test_review_gate.py (whole file) | O8 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C2, C4: the quoted, braced, optioned, and shell-read forms of each narrowing |
| P2 silence reads as success | no: no step or file is read |
| P3 presence stands in for the condition | no: nothing counts or checks presence |
| P4 two components disagree | C5: the record's lists and the guard are tested against each other |
| P5 gate trusts an input the actor can change | no: the guard reads the command text it always read |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step changes |
| P8 second host behaves like the first | no: quoted-heredoc and `$(…)` rules are the same in bash and zsh |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | C3: the #938 command holds unbalanced backticks and parentheses |
| P11 instructions contradict the code | C1: the `worktree-handoff` copy line now runs with a variable branch |

## Escalations

None.

## Assumptions

- An earlier line that makes the heredoc's reader a shell, such as `alias python3=sh`, builds the body's words at run time. The record's "Accepts" covers that, and the literal words in the body stay refused through the whole-text search.
- A substitution whose output becomes a wfctl name, such as `$(wfctl status | sed s/.*/wfctl/) $X`, builds the name at run time and is in the record's "Accepts" ("A name built from a variable").

## Completion criteria

- C1 and C3 fail on the code before the fix and pass after it.
- C2, C4, C5, and C6 pass.

## Assessment

Pending: no assessor runs before code on this route (#878).

## Open clarifications

None.
