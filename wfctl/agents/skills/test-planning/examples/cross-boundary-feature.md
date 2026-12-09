This plan is for wfctl #877, the change that added this skill. It was written
with the skill on its own branch, before the walkthroughs it lists had run.

# Test plan: Test planning before implementation

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| spec.md | 229cb3c3def3c771fd0000df40f71ae5e3b4d4bf |
| design.md | 4cb5454bcc4a1aa825f5876b087933b6b776d6c2 |
| plan.md | adf1be2a6bfe5dbfacce1c8c4b9b64c2cb2abdca |
| research.md | 95b3b1b04b033e553bb50ba67a3760b228233028 |
| data-model.md | 41ca7fe7ef6314aa9b33ad99ed98aa03ac5061c6 |
| quickstart.md | d63bbd7e359530dc6f138de7767a1f3ac9f9adea |
| contracts/test-plan-contract.md | 56fe6419b2aeeb70659a208b58f8fa3c93e25eb1 |
| issue #877 | 381c353c60c9332de515a04b2edb328f1d610efa |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| docs/architecture/test-plan-in-spec-folder.md | 6fd37e86352a8bf651dc65441d9a9c334a89b975 |
| docs/architecture/design/877-plan-records-input-identity.md | f0569dc9b6ecf989ebe7da27481dc241d73837d2 |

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
| O5 | FR-005 | A case that shows two obligations is one row naming both | walkthrough | planned | C12 |
| O6 | FR-006 | Every plan gives P1 to P11 a row | unit, walkthrough | planned | C3, C12 |
| O7 | FR-007 | A gap no input states is listed under `Escalations` with who decides, and no obligation states it | walkthrough | planned | C12 |
| O8 | FR-008 | An exemption claim names the rule and the checks that still run, and a change under `wfctl/agents/` claims none | walkthrough | planned | C10 |
| O9 | FR-009 | Each input row holds the piped blob id, and the issue's id covers only its title and body | unit, walkthrough | planned | C13, C22, C23 |
| O10 | FR-010 | Brainstorm seeds the plan, and specify, clarify, and plan refine it | unit | planned | C5 |
| O11 | FR-011 | Tasks tags each test task with its obligation IDs | unit | planned | C5 |
| O12 | FR-012 | Analyze reports an uncovered obligation and a changed input, both HIGH | unit, walkthrough | planned | C5, C13, C18 |
| O13 | FR-013 | Decompose assigns each `planned` obligation once, gives a spanning one to the joining sub-feature named in both bodies, and stops on an unassigned one | unit, walkthrough | planned | C5, C14 |
| O14 | FR-014 | Implement recomputes the identities, stops on a mismatch, and hands each obligation on | unit, walkthrough | planned | C5, C6, C18 |
| O15 | FR-015 | The `/plan-review` command writes `Assessment`, and the review skill stays free of the test plan | unit, walkthrough | planned | C5, C7, C15 |
| O16 | FR-016 | Step 4 of the design passes runs `/test-planning` before the failing test | unit | planned | C5 |
| O17 | FR-017 | Each step that needs the plan and finds none runs `/test-planning` | walkthrough | planned | C16 |
| O18 | FR-018 | The two references and three examples ship and `SKILL.md` names them | unit | planned | C2 |
| O19 | FR-019 | No pipeline step, gate, command, or enforced schema is added, except the `content` tracker verb, and every existing check passes | unit | planned | C8 |
| O20 | FR-020 | No Spec Kit-derived `SKILL.md` is edited | unit | planned | C17 |
| O21 | 877-plan-records-input-identity, Decision | Every step that reads the plan can run the identity recompute | unit | planned | C6 |
| O22 | SC-004 | One edited input gives exactly one mismatch finding | walkthrough | planned | C13 |
| O23 | SC-005 | After decompose every `planned` obligation is assigned and each spanning one is in both bodies | walkthrough | planned | C14 |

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
      `test-plan.md`.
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
  recorded in the PR body's Validation section, or Test Details on an older
  template.
- E1 and E2 are answered, or the maintainer, who decides both, defers each
  to its own issue.

## Assessment

Pending: plan review hasn't assessed this plan yet.

## Open clarifications

- Q1 C15 needs a `/plan-review` run, and the branch has used the review cap's
  three rounds. Asked: in the PR body, for a sign-off or for C15 to run after
  merge. Decides: maintainer.
- E1 answered: maintainer deferred to #912 (comment on the issue)

## Implementation

This section is illustrative. It shows what the implementing agent records
for a full plan, with placeholder ids such as `<commit-1>` in place of real
ones. C4 is shown as a changed reused test and C24 as a supplemental case, which
neither was in #877, so the two examples together show every kind of row the
contract names. C24 appears only here, since the gap analysis records what it
adds below the part of the plan the testing review recorded. In #877,
`/plan-review` wrote `Assessment`, as O15 and C15 say. #878 moved the
`Assessment` write to the testing reviewer, and implement now stops on the
pending line above unless the branch recorded that it needs no plan review.

Coverage: branch, `uv run pytest --cov=wfctl --cov-branch tests/test_test_planning_skill.py tests/test_plan_review_reader.py tests/test_tracker.py`, read against the changed lines

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_test_planning_skill.py::test_the_skill_and_its_command_ship_with_their_frontmatter | failed at `<commit-1>`: `AssertionError: assert None == 'test-planning'`; passes at `<commit-9>` |
| C2 | tests/test_test_planning_skill.py::test_every_reference_and_example_the_skill_names_ships | failed at `<commit-1>`: `AssertionError: named by SKILL.md but not shipped`; passes at `<commit-9>` |
| C3 | tests/test_test_planning_skill.py::test_the_families_reference_defines_p1_to_p11 | failed at `<commit-1>`: `assert [] == ['P1', …]`; passes at `<commit-9>` |
| C4 | tests/test_test_planning_skill.py::test_the_contract_lists_the_ten_sections_in_order | reused, changed for O3: the pinned tuple gained `Open clarifications`; failed at `<commit-1>`; passes at `<commit-9>` |
| C5 | tests/test_test_planning_skill.py::test_each_step_that_uses_the_plan_names_the_skill | failed at `<commit-1>`: `assert '/test-planning' in …`; passes at `<commit-9>` |
| C6 | tests/test_test_planning_skill.py::test_each_wrapper_grants_what_the_identity_check_runs | failed at `<commit-1>`: `AssertionError: commands/speckit.tasks.md: Bash(cat *)`; passes at `<commit-9>` |
| C7 | tests/test_test_planning_skill.py::test_the_plan_review_method_stays_free_of_the_test_plan | can't fail before: the review method never named the plan, and the test keeps it that way; passes at `<commit-9>` |
| C8 | walkthrough: the diff of `wfctl/*.py` against the merge base | ran at `<commit-9>`: comments, help text, and the `content` verb only |
| C9 | walkthrough: `/test-planning` on the branch | ran at `<commit-5>`: wrote the plan in the spec folder |
| C10 | walkthrough: the #735 exemption claim | ran at `<commit-5>`: claimed it, and refused it with an input under `wfctl/agents/` |
| C11 | walkthrough: the #699 light plan | ran at `<commit-5>`: three obligations |
| C12 | walkthrough: rerun on this plan | ran at `<commit-6>`: ids, family rows, and escalations held |
| C13 | walkthrough: edit `spec.md`, run analyze | ran at `<commit-6>`: one HIGH finding, then reverted |
| C14 | walkthrough: two-sub-feature `delivery.md` | ran at `<commit-7>`: stopped on the dropped assignment |
| C15 | walkthrough: `/plan-review` writes `Assessment` | not run: the review cap's rounds were used, and the PR body asks for a sign-off. Decides: maintainer |
| C16 | review: each section sends a missing plan to `/test-planning` | read at `<commit-8>`: all ten do |
| C17 | new: the diff of Spec Kit-derived `SKILL.md` files | ran at `<commit-9>`: only `speckit-brainstorm` |
| C18 | review: the contract, analyze, and implement agree | read at `<commit-8>`: HIGH and the stop agree |
| C19 | walkthrough: `install-skills` twice, then `doctor` | ran at `<commit-9>`: no drift |
| C22 | tests/test_tracker.py::test_the_github_content_verb_reads_only_the_title_and_body | failed at `<commit-3>`: `AssertionError` showing the labels in the output; passes at `<commit-9>` |
| C23 | tests/test_test_planning_skill.py::test_the_issue_identity_hashes_the_title_and_body_alone | failed at `<commit-3>`: `assert 'wfctl issue content <n> \| git hash-object --stdin' in …`; passes at `<commit-9>` |
| C24 | walkthrough: a planning file with no row, for O14 | can't fail before: the gap analysis added it after the wrapper was committed; ran at `<commit-10>`: stopped on the file with no row |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | `/plan-review`'s input check, for a `test-plan.md` row that no longer matches after `/test-planning` refines the plan | escalated as E1 |
| G2 | the `content` verb's branch for a tracker that doesn't support it | no test: the tracker reports `unsupported` through the existing verb check, which `tests/test_tracker.py` already covers |
| G3 | `speckit.implement.md`'s identity recompute, for a planning file with no row in `Inputs`, read from the diff since coverage doesn't measure a command wrapper | supplemental case C24 |
