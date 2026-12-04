# Test plan: doctor and accept report a testing policy that isn't shaped like one

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 71c48b4959d3a8259253892f439a430734deca63 |
| spec.md | 471339f76144c6be49a20be8976ad2f5ab03100a |
| plan.md | d68f933c13ede9c88472fd88c5c6cf5f2f3e1712 |
| research.md | 230b3a71f8da2009957a2124e8bebcc385eacd7f |
| data-model.md | c9a066aa073a0257bb643e0eeb78f515c38865ec |
| quickstart.md | 256341f5ed57768e24e2e05743a3a52e7fe24d7d |
| contracts/cli.md | 0274c967cf7a54b302f58a2dc8db34f3486df487 |
| issue #890 | 37c5ee977c6c0bb19e2da1701c1d3820137afef7 |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| docs/architecture/records-hold-testing-policy.md | 6ba1d02ce4b0464ca34d6211769f565cc96872f7 |
| docs/architecture/a-rule-is-expressed-as-a-check.md | 81e9a7d67301935f73a6e3b97c9b06284310879f |
| wfctl/agents/skills/testing-strategy/SKILL.md | d1e742c9bb6f44264af60b7fac3bfef0e77c8b7e |

## Policy

docs/architecture/testing-policy.md applies. This change alters behavior, so the
failing-test-first rule applies and the exemption doesn't.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-002; issue #890 rule 1 | A policy record with a frontmatter key outside `status`, `diagram`, `governs`, `supersedes` gets one problem naming that key | unit | planned | C1 |
| O2 | FR-003; issue #890 rule 2 | A policy record with no `governs` line and no `## Rules`, or no `## Exemptions`, gets a problem naming each missing section | unit | planned | C2 |
| O3 | FR-004; issue #890 rule 3 | A policy record with a `governs` line gets a problem for a missing `## Adds` or `## Relaxes`, and for a `## Rules` or `## Exemptions` it carries | unit | planned | C3 |
| O4 | FR-001 | A record whose name doesn't start with `testing-policy` gets no shape problem, whatever its shape | unit | planned | C4 |
| O5 | FR-001 | Only `proposed` and `accepted` policy records are checked; `superseded`, `rejected`, `retired`, and unrecognised statuses get no shape problem | unit | planned | C5 |
| O6 | FR-006, FR-007 | `wfctl doctor` reports a malformed proposed policy as a warning and exits 0, and a malformed accepted policy as an error and exits 1 | integration | planned | C6, C7 |
| O7 | FR-008 | `wfctl arch accept` refuses a malformed proposed policy, names each problem, and writes nothing | integration | planned | C8 |
| O8 | FR-008, FR-009 | `wfctl arch check-accept` refuses the same record, and the promotable listing leaves it out | integration | planned | C8, C9 |
| O9 | FR-010, SC-003 | The skill's template skeletons and wfctl's committed policies have no shape problem under wfctl's check | unit | planned | C10 |
| O10 | FR-004 | A `governs` line with any value, empty included, makes the record an area policy | unit | planned | C11 |
| O11 | FR-005 | A heading inside a fenced block doesn't count as the section, and a heading in another case does | unit | planned | C12, C20 |
| O13 | Clarifications Q2, FR-008 | `wfctl arch accept --dry-run` refuses an accepted malformed policy that is amended since its last accept, naming each problem. The redraw path reads the same `accept_blockers` call after the same status branch, so C15 stands for both | integration | planned | C15 |
| O14 | Clarifications Q1 | A well-shaped policy with no `## Open decisions` section gets no shape problem | unit | planned | C16 |
| O15 | FR-012 | `accept_problems`, the only list the design gate reads for a proposed record, includes each shape problem | unit | planned | C17 |
| O16 | FR-007; data-model.md; contracts/cli.md | Each problem reads as the data model words it, with the fix for the record's status | unit | planned | C1, C2, C3, C6, C7 |
| O12 | US1 scenario 3 | A well-shaped policy, and a healthy record set, still give no doctor output and accept as before | integration | reused | C13, C14 |
| O17 | FR-011 | `wfctl arch check` on a malformed committed policy gives the same answer as on a well-shaped one | integration | planned | C19 |
| O18 | SC-001; issue #890 rule 4 | Doctor reports a `testing-policy*` record for each of the four rules in the issue | integration | planned | C21 |
| O19 | FR-013, FR-010 | The suite's policy-shape assertions call wfctl's check, and section 10 of the skill names exactly `POLICY_KEYS` and the four section names the code checks | unit | planned | C10, C18 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: a repo-wide policy with an `owner` key gets one problem naming `owner` | O1, O16 | yes |
| C2 | new: a repo-wide policy missing `## Exemptions` gets one problem naming it; missing both gets two | O2, O16 | yes |
| C3 | new: an area policy missing `## Relaxes` and carrying `## Rules` gets a problem for each | O3, O16 | yes |
| C4 | new: `policy-notes` with an `owner` key and no sections gets no shape problem | O4 | |
| C5 | new: a malformed `testing-policy-x` gets problems at `proposed` and `accepted` and none at each other status | O5 | yes |
| C6 | new: doctor warns on a malformed proposed policy and exits 0 | O6, O16 | yes |
| C7 | new: doctor errors on a malformed accepted policy and exits 1 | O6, O16 | yes |
| C8 | new: `arch accept --dry-run` and `check-accept` on a malformed proposed policy exit 1 and print each problem, and the file is unchanged | O7, O8 | yes |
| C9 | new: the promotable listing from `arch accept` with no slug omits a malformed proposed policy and lists a well-shaped one | O8 | yes |
| C10 | changed: `_assert_policy_keys` and `_assert_scope_sections` in tests/test_testing_strategy_skill.py assert `policy_shape_problems` is empty, so the template skeletons and the committed policies are judged by wfctl's check. The helper fixes the slug to `testing-policy` and the status to `proposed`, so the check always runs, and `_assert_policy_keys` still asserts the text has frontmatter | O9, O19 | |
| C11 | new: a policy with an empty `governs` line, `## Adds` and `## Relaxes` gets no problem | O10 | |
| C12 | new: a repo-wide policy whose only `## Exemptions` is inside a fenced block gets the missing-section problem | O11 | yes |
| C15 | new: an accepted `testing-policy-x` missing `## Rules`, amended since its accept, is refused by `arch accept --dry-run` | O13 | yes |
| C16 | new: a repo-wide policy with `## Rules` and `## Exemptions` and no `## Open decisions` gets no problem | O14 | |
| C17 | new, tests/test_arch_records.py: `accept_problems` on a malformed proposed policy lists its shape problems | O15 | yes |
| C18 | new, tests/test_testing_strategy_skill.py: section 10 names each key in `POLICY_KEYS`, read from the clause between "frontmatter holds only" and "and either", and each of the four section names; and the helper C10 uses reports the four sections across an empty repo-wide record and an area record carrying `## Rules`, so C10 can't pass by checking nothing | O19 | yes |
| C19 | new: `wfctl arch check` on a committed malformed `testing-policy-x` exits as it does for a well-shaped one, and prints no shape problem | O17 | |
| C20 | new: a repo-wide policy with `## rules` and `## EXEMPTIONS` gets no problem | O11 | |
| C21 | new: doctor over four `testing-policy*` records, one breaking each rule in the issue, prints a line for each | O18 | yes |
| C13 | tests/test_remaining_commands.py::test_doctor_says_nothing_about_a_healthy_record_set | O12 | |
| C14 | tests/test_arch_accept_dry_run.py::test_a_dry_run_of_a_passing_record_exits_0_without_a_citation | O12 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C12, C20, C11 |
| P2 silence reads as success | C10 fails on an empty set, since `test_wfctl_commits_its_own_policy_and_notes_page` asserts the committed policy exists |
| P3 presence stands in for the condition | C2; a heading's presence is the condition the skill states, so no deeper check applies |
| P4 two components compute the same fact | C10, C18, C8; doctor, accept, and the suite read one function, and C18 holds the skill's prose to it |
| P5 gate trusts an input the gated actor changes | no: the agent's accept already refuses every `testing-policy*` record by name |
| P6 fallback inherits other state | no: no fallback path |
| P7 shipped step can't be invoked | no: no new command or skill step |
| P8 second host behaves like the first | no: pure file read, no host behavior |
| P9 install leaves state behind | no: installs nothing |
| P10 hand-edited value crashes | C5 covers an unrecognised status; an unreadable file parses with an empty status and is skipped |
| P11 instructions contradict the code | C18 |

## Escalations

None.

## Assumptions

- `_section_bounds` stays the one way record sections are found, so #959's change to HTML comments reaches this check without an edit here.

## Completion criteria

Every planned case passes, each `Fails before` case was seen failing before the code, and `uv run pytest -q`, `ruff`, and `mypy` are green.

## Assessment

Verdict: gaps

- PR-010: C18 describes its non-vacuity check as one empty record reporting all four sections, which no record can do

Reviewed: plan.md d68f933c13ede9c88472fd88c5c6cf5f2f3e1712 on 2026-12-04T21:21Z

## Open clarifications

None.
