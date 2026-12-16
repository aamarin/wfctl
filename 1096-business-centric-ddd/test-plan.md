# Test plan: Finish the domain-modeling skill comparison

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 4ab987e2e923e88a6ac9f773ae57b7bdfa0774bf |
| spec.md | 0d116cd48dd25788f74e4a594d4ae30c845596e1 |
| plan.md | b80bc0d758e4ba059d722a16af07bc604086bcf5 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| issue #1096 | cd08704f06d8e3adcc29b0b38b693dedca6b709d |

## Policy

`docs/architecture/testing-policy.md`. The change edits `wfctl/agents/`, so it's agent-facing and claims no exemption. It also needs a walkthrough on the installed tree. The record edit alone would qualify, but it ships with the skill text.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001, FR-002, FR-003, FR-004 | `process.md` §4 says a fact nothing reacts to needs no event. It lists the past-tense name, identity, time, facts, and consumer. It asks about late, repeated, out-of-order, and lost events. It makes a crossing event a Context Map contract, and requires no broker or Event Sourcing | unit | planned | C1 |
| O2 | FR-005, User Story 2 scenarios 1 - 2 | The table pairs the consistency question with the Aggregate sketch, pairs every other sketch with its question, and has a row for drawing nothing. The round's own sketch step is conditional | unit | planned | C2 |
| O3 | FR-006 | `evidence.md` lists `State`, `Contexts`, and `Outside parties`, and only those. wfctl returns names for `accepted` and none for `reflects accepted records` | unit | planned | C3 |
| O4 | FR-007, spec edge case 1 | `evidence.md` says a decided change of meaning updates the page in the same PR, a context change needs the person first, and nothing is updated when no term changed or no page exists | unit | planned | C4 |
| O5 | FR-008 | The shipped template offers the `Amended` line, and a filled template that uses it gives wfctl the same names as one without | unit | planned | C5 |
| O6 | FR-009 | The source map's Domain Events row names `process.md` §4, and its Distillation row names what's still open | unit | planned | C6 |
| O7 | SC-004 | The routing record passes wfctl's acceptance checks | integration | planned | C7 |
| O8 | User Story 1 scenarios 1 - 3, User Story 2 scenario 2, SC-002 | An agent following the installed skill names the event, its facts, its consumer, and the late, repeated, and out-of-order handling, and puts it on the Context Map. For the control, it models the rule with no event and no new sketch | walkthrough | planned | C8 |
| O9 | User Story 3 scenarios 1 - 3, spec edge case 1 | The agent updates the term and `Last checked against the code`, asks before the rename and then writes the `Amended` line, leaves the page alone for the label, and creates no page where none exists | walkthrough | planned | C9 |
| O10 | FR-011, SC-003 | The branch adds no reference file, pipeline step, gate, or required output, and growth stays within the limit | walkthrough | planned | C10 |
| O11 | FR-010, User Story 4 scenario 2 | The routing record's Decision matches `main`, its `governs` field names `design-method`, every factual claim in it matches the code, and each part #464 gave up is listed with its owner | walkthrough | planned | C11 |
| O12 | SC-001, User Story 4 scenario 1 | Each of the five topics has the home SC-001 names, and every other mention points to it | walkthrough | planned | C12 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: the tactical section covers every part of O1 | O1 | yes |
| C2 | new: the sketch table pairs each question with its sketch, and the round sketches only where one answers a question | O2 | yes |
| C3 | new: the evidence reference lists the header lines, and the context reader's results match what it says about `State` | O3 | yes |
| C4 | new: the evidence reference covers every part of O4 | O4 | yes |
| C5 | new: the template's own `Amended` line, filled in, leaves the context names unchanged | O5 | yes |
| C6 | new: the source map names where domain events are carried and what distillation leaves open | O6 | yes |
| C7 | command: `wfctl arch check-accept level-2-routes-by-what-is-contested` | O7 | |
| C8 | walkthrough: a fresh agent models the booking event and the control in the same capability | O8 | |
| C9 | walkthrough: a fresh agent handles a term change, a rename the person approves, a label change, and a repository with no page | O9 | |
| C10 | review of `git diff main...HEAD` for new files, steps, gates, and required outputs, with the line counts | O10 | |
| C11 | walkthrough: a fresh agent checks the record's `governs` field, and its text against `main`, the code, and #464 | O11 | |
| C12 | walkthrough: the same agent looks up each of the five topics in the skill | O12 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C1, C4: tests look for the terms inside the right section, not for exact sentences |
| P2 silence reads as success | C5: the test asserts the names are returned, since a page wfctl ignores gives none |
| P3 presence stands in for the condition | C8, C9: a passage being present doesn't show that an agent follows it |
| P4 two components compute the same fact and disagree | C3: what the text says about `State` is compared with what the code returns |
| P5 gate trusts an input the gated actor can change | no: the change adds no gate |
| P6 fallback inherits foreign state | no: the change adds no fallback |
| P7 a shipped step can't be invoked | C8: the walkthrough runs on the installed skill |
| P8 second host behaves like the first | no: the text names no host command |
| P9 install leaves state behind | no: no file is added, renamed, or removed |
| P10 hand-edited value crashes code | no: the header reader isn't changed |
| P11 instructions contradict the code | C3, C9, C11 |

## Escalations

None.

## Assumptions

- A walkthrough with one agent per case shows that the text can be followed. It doesn't measure how often agents follow it.

## Completion criteria

Every planned case passes, C1 - C6 were seen failing before the text was written, `wfctl verify` and `uv run wfctl doctor` pass, and the maintainer has accepted the routing record.

## Assessment

Verdict: adequate

Reviewed: test-plan.md (planned part) c12cec7bf4648b838e8c017205ae1d323067d7c0 on 2026-12-15T04:10Z

## Open clarifications

None.

## Implementation

Coverage: not measured, since the change edits no code under `wfctl/` outside the skill text

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_model_the_domain_skill.py::test_tactical_design_says_when_a_fact_earns_a_domain_event | failed at e475dd4: the terms were missing from §4; passes at f383c596 |
| C2 | tests/test_model_the_domain_skill.py::test_the_sketch_table_pairs_each_question_with_its_sketch | failed at e475dd4: no question table; passes at f383c596 |
| C3 | tests/test_model_the_domain_skill.py::test_the_evidence_reference_lists_the_lines_wfctl_reads | failed at e475dd4: no such section; passes at f383c596 |
| C4 | tests/test_model_the_domain_skill.py::test_the_evidence_reference_says_how_an_accepted_page_stays_current | failed at e475dd4: no such section; passes at f383c596 |
| C5 | tests/test_model_the_domain_skill.py::test_the_templates_amended_line_leaves_the_context_names_alone | failed at e475dd4: `assert 0 == 1`, since the template had no such line; passes at f383c596 |
| C6 | tests/test_model_the_domain_skill.py::test_the_source_map_says_where_events_are_and_what_distillation_leaves_open | failed at e475dd4: `process.md` §4 and out-of-order were missing; passes at f383c596 |
| C7 | `wfctl arch check-accept level-2-routes-by-what-is-contested` | passes at f383c596 |
| C8 | walkthrough, one fresh Opus agent on the installed skill at f5c2823 | it wrote one event, `Booking confirmed`, with its facts, consumer, and delivery questions, and put it on the Context Map. The note edit got an invariant, no event, and no sketch |
| C9 | walkthrough, one fresh Opus agent on the installed skill at f5c2823 | it updated the term and the `Last checked` line, asked about the rename and wrote the `Amended` line, listed the record with the old name for the PR body, left the page alone for the button label, and created no page in the repository without one |
| C10 | `git diff main...HEAD` read for new files, steps, gates, and outputs | no new file under the skill, step, gate, or required output. The skill grew by 89 lines and lost 11, and `SKILL.md` grew by 1 |
| C11 | walkthrough, one fresh Opus agent | it found four false or incomplete claims. All are fixed, and its recheck at b0827db found nothing false |
| C12 | walkthrough, the same agent | each topic has the home SC-001 names. It found no pointer to the upkeep section and one contradiction about stated assertions, both fixed at b0c3bc4 |
| C13 | tests/test_model_the_domain_skill.py::test_the_skill_and_template_lead_to_the_upkeep_rules, for O4 | supplemental, from C12; failed at 1979a35, passes at f383c596 |
| C14 | tests/test_model_the_domain_skill.py::test_the_heuristics_claim_only_what_clean_code_carries, for O12 | supplemental, from C12; failed at 1979a35, passes at f383c596 |
| C15 | tests/test_model_the_domain_skill.py::test_the_event_rules_reach_each_place_an_event_is_written, for O1 | supplemental, from the code review; failed at b6358f7 on the missing Strategic pointer, passes at eaadeee. Its template check fails on the version before f383c59 |
| C16 | tests/test_model_the_domain_skill.py::test_a_renamed_context_says_what_else_has_to_change, for O4 | supplemental, from the code review; failed at b6358f7, passes at eaadeee |
| C17 | tests/test_model_the_domain_skill.py::test_a_settled_change_still_leads_to_the_upkeep_rules, for O4 | supplemental, from the code review; failed at b6358f7, passes at eaadeee |
| C18 | C8 and C9 rerun, two fresh Opus agents on the installed skill at eaadeee | C8 gave the same result, with the event's facts and consumer written down. For C9, the agent started from `design-passes`, reached the upkeep rules, and updated the term without a round. For the rename, it updated the page and the record's `governs` field, and left the acceptance to a person |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | C8 and C9 first ran before later skill edits | closed by C18 |
