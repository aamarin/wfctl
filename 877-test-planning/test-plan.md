# Test plan: Test planning before implementation

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| spec.md | 61e04d20f231616892dd1ccf217b9d5d55edfc36 |
| design.md | 22022b016469baecf629bfbf67a48baee0f97dd5 |
| plan.md | 340d91e9c0da3e3eaa1465e28815542ee69bd47b |
| research.md | 402ccab67dc93c46e317d0ace1779f4ccc7f680f |
| data-model.md | 2137046ad7a274d118e0869e54216b685787a99e |
| quickstart.md | d63bbd7e359530dc6f138de7767a1f3ac9f9adea |
| contracts/test-plan-contract.md | 038df5f16bc65e41d49b2e4ca92dc729777e7a8e |
| issue #877 | 381c353c60c9332de515a04b2edb328f1d610efa |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |

## Policy

`docs/architecture/testing-policy.md` applies. The change is under
`wfctl/agents/`, so it claims no exemption. Its rules add a walkthrough after
`install-skills` for each skill changed, since the suite checks only that
skills ship and cross-reference.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001 | The skill and `/test-planning` ship, and a run writes `test-plan.md` in the folder `wfctl feature-paths` names | unit, walkthrough | planned | C1, C9, C19 |
| O2 | FR-002 | The depth is an exemption claim only under the policy's exemption, otherwise full on the spec route and light on the no-spec route | walkthrough | planned | C10, C11 |
| O3 | FR-003 | The contract lists the ten sections in order | unit | planned | C4 |
| O4 | FR-004 | Each obligation has the six fields, and a rerun reuses no ID and renumbers none | walkthrough | planned | C12 |
| O5 | FR-005, SC-002 | A case that shows two obligations is one row naming both | walkthrough | planned | C12 |
| O6 | FR-006 | Every plan gives P1 to P11 a row | unit, walkthrough | planned | C3, C12 |
| O7 | FR-007, SC-003 | A gap no input states is listed under `Escalations` with who decides, and no obligation states it | walkthrough | planned | C12 |
| O8 | FR-008 | An exemption claim names the rule and the checks that still run, and a change under `wfctl/agents/` claims none | walkthrough | planned | C10 |
| O9 | FR-009 | Each input row holds the piped blob id, and the issue's id covers only its title and body | unit, walkthrough | planned | C13, C22, C23 |
| O10 | FR-010 | Brainstorm seeds the plan, and specify, clarify, and plan refine it | unit | planned | C5 |
| O11 | FR-011 | Tasks tags each test task with its obligation IDs | unit | planned | C5 |
| O12 | FR-012 | Analyze reports an uncovered obligation and a changed input, both HIGH | unit, walkthrough | planned | C5, C13, C18 |
| O13 | FR-013 | Decompose assigns each `planned` obligation once, gives a spanning one to the joining sub-feature named in both bodies, and stops on an unassigned one | unit, walkthrough | planned | C5, C14 |
| O14 | FR-014 | Implement recomputes the identities, stops on a mismatch, and hands each obligation on | unit | planned | C5, C6, C18 |
| O15 | FR-015 | The `/plan-review` command writes `Assessment`, and the review skill stays free of the test plan | unit, walkthrough | planned | C5, C7, C15 |
| O16 | FR-016 | Step 4 of the design passes runs `/test-planning` before the failing test | unit | planned | C5 |
| O17 | FR-017 | Each step that needs the plan and finds none runs `/test-planning` | walkthrough | planned | C16 |
| O18 | FR-018 | The two references and three examples ship and `SKILL.md` names them | unit | planned | C2 |
| O19 | FR-019, SC-006 | No pipeline step, gate, command, or enforced schema is added, except the `content` tracker verb, and every existing check passes | unit | planned | C8 |
| O20 | FR-020 | No Spec Kit-derived `SKILL.md` is edited | unit | planned | C17 |
| O21 | 877-plan-records-input-identity, Decision | Every step that reads the plan can run the identity recompute | unit | planned | C6 |
| O22 | SC-004 | One edited input gives exactly one mismatch finding | walkthrough | planned | C13 |
| O23 | SC-005 | After decompose every `planned` obligation is assigned and each spanning one is in both bodies | walkthrough | planned | C14 |
| O24 | SC-001 | The exemption example has no obligations, the localized bug example has one to three, and the cross-boundary example has an obligation for each of FR-001 to FR-020 | unit | planned | C20 |
| O25 | User Story 2, scenario 5 | A no-spec plan's `Assessment` reads as pending | unit | planned | C21 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | tests/test_test_planning_skill.py::test_the_skill_and_its_command_ship_with_their_frontmatter | O1 | yes |
| C2 | tests/test_test_planning_skill.py::test_every_reference_and_example_the_skill_names_ships | O18 | yes |
| C3 | tests/test_test_planning_skill.py::test_the_families_reference_defines_p1_to_p11 | O6 | yes |
| C4 | tests/test_test_planning_skill.py::test_the_contract_lists_the_ten_sections_in_order | O3 | yes |
| C5 | tests/test_test_planning_skill.py::test_each_step_that_uses_the_plan_names_the_skill | O10, O11, O12, O13, O14, O15, O16 | yes |
| C6 | tests/test_test_planning_skill.py::test_each_wrapper_grants_what_the_identity_check_runs | O14, O21 | yes |
| C7 | tests/test_test_planning_skill.py::test_the_plan_review_method_stays_free_of_the_test_plan | O15 | |
| C8 | new: the definition of done passes, and `git diff $(git merge-base origin/main HEAD) -- 'wfctl/*.py'` changes only comments, docstrings, help text, and the `content` entry in `_tracker.py`'s verb allowlist | O19 | |
| C9 | walkthrough: `/test-planning` on this branch writes this file in the spec folder | O1 | |
| C10 | walkthrough: the #735 example claims the exemption, and with an input under `wfctl/agents/` it doesn't | O2, O8 | |
| C11 | walkthrough: the #699 example is light, with one to three obligations | O2 | |
| C12 | walkthrough: rerun `/test-planning` on this plan and confirm the IDs, the family rows, and the escalations hold | O4, O5, O6, O7 | |
| C13 | walkthrough: edit one line of `spec.md`, see its id differ, run `/speckit.analyze` for one HIGH finding, then revert | O9, O12, O22 | |
| C14 | walkthrough: draft a two-sub-feature `delivery.md` from this plan, apply decompose's section, then drop one assignment and see it stop | O13, O23 | |
| C15 | walkthrough: `/plan-review` on this feature writes `Assessment` | O15 | |
| C16 | review: each of the ten steps' sections sends a missing plan to `/test-planning` | O17 | |
| C17 | new: `git diff $(git merge-base origin/main HEAD) --name-only -- 'wfctl/agents/skills/speckit-*/SKILL.md'` lists only `speckit-brainstorm`, which wfctl owns | O20 | |
| C18 | review: the contract's step table, the analyze section, and the implement section agree on HIGH and on the stop | O12, O14 | |
| C19 | walkthrough: `install-skills` twice, then `doctor` reports no drift | O1 | |
| C20 | tests/test_test_planning_skill.py::test_the_three_examples_differ_in_depth_as_their_risk_calls_for | O24 | |
| C21 | tests/test_test_planning_skill.py::test_a_no_spec_example_leaves_its_assessment_pending | O25 | |
| C22 | tests/test_tracker.py::test_the_github_content_verb_reads_only_the_title_and_body | O9 | yes |
| C23 | tests/test_test_planning_skill.py::test_the_issue_identity_hashes_the_title_and_body_alone | O9 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C5: the check reads `/test-planning`, and a sentence naming it without sending the agent would pass. C16 reads each section for that |
| P2 silence reads as success | C16: a missing plan sends the agent to `/test-planning` rather than reading as nothing to test |
| P3 presence stands in for the condition | C13: a plan that exists but is stale is caught by its identities, not its presence |
| P4 two components disagree | C18: the contract and the wrappers state the same severity and the same stop |
| P5 gate trusts an input the actor can change | no: FR-019 adds no gate, and the agent's own recompute is the known gap the design record names |
| P6 fallback inherits another's state | no: a sub-feature resolving to its parent's folder is wfctl's existing resolution, and the plan is the parent's by design |
| P7 shipped step can't be invoked | C5, C6: each step names `/test-planning` and grants what the recompute runs |
| P8 second host behaves like the first | no: the recompute is `cat` piped to `git hash-object --stdin`, with no expansion that differs between bash and zsh |
| P9 install leaves state behind | C19 |
| P10 hand-edited value crashes | no: wfctl's code doesn't parse the plan |
| P11 instructions contradict the code | C9, C12: the installed skill is followed end to end, and each command it names runs |

## Escalations

- E1  No input says what happens to `Assessment` once `/test-planning` refines
      the plan after a review. Decides: maintainer. Held: `Assessment` keeps
      its `Reviewed` line, and the `/plan-review` input check skips
      `test-plan.md`. Tracked in #912.
- E2  FR-012 reports "an obligation with no task or reused test" without
      saying whether that includes one marked `escalated` or `accepted risk`,
      which by definition has neither. Decides: maintainer. Held: analyze
      reports only `planned` obligations.

## Assumptions

- A Claude Code command's `allowed-tools` apply while the command it invokes,
  `/test-planning`, runs its own grants. C6 checks the wrappers carry the
  grants either way.
- `wfctl issue content 877` prints only the title and body, so a new label,
  link, or comment leaves its id the same.

## Completion criteria

- Every case marked as a test passes in `uv run pytest -q`, and C8 and C17
  hold.
- Every walkthrough case has been run on the installed skill and its result
  recorded in the PR body's Test Details.
- E1 and E2 are answered or tracked as issues.

## Assessment

gaps

- PR-022: The refined test plan dropped the rows for the records it draws on
- PR-023: The record's failed-lookup stop has no obligation in the test plan

Reviewed: plan.md 340d91e9c0da3e3eaa1465e28815542ee69bd47b on 2026-12-02T13:59Z

## Open clarifications

None. C15 ran on 2026-12-01, and the maintainer chose to fold the two gaps it
found, PR-018 and PR-019, into this branch.
