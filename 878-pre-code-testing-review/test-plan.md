# Test plan: Pre-code testing review

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| spec.md | 17f147c57c40af72ca9a93f5d475c7aaa1b36e13 |
| design.md | 022e4cf201cd400d3c81b77c3c8c180d421ef504 |
| plan.md | e9090c2a67cffb1ea0282c2d0647a3c4542ef2cb |
| research.md | 68ea3bbda76de87f6118816d62c59d135e2accd6 |
| data-model.md | ea1ae1f262a96760f80406b1b2381aa9d783ba9b |
| quickstart.md | 70fd0c57d81284a68dd61d22f8f3a919d46d68b4 |
| contracts/testing-review-report.md | 65ba013f7dcfc764e3236982a809e4b5c6033ff2 |
| contracts/assessment-section.md | c22ea1587ba1df030600cfdcfb57c503f4ff3298 |
| issue #878 | d57efa7102fcaaa5a3a99e3e3809cafc660d85f1 |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| docs/architecture/test-plan-in-spec-folder.md | ed4ccfd53c16450939eeeac77878536606ef86cf |
| docs/architecture/implementation-evidence-in-test-plan.md | b74a415b6f957fdfd450f98b7aa252009ac2271e |
| docs/architecture/pre-code-testing-review.md | 9d28c220edeb3eadcc8ab1b49f53d6fc25ca0d85 |
| docs/architecture/design/878-assessment-names-planned-part.md | a24f6c2a68089745dcc697241f705cf9b6f5ee36 |

## Policy

`docs/architecture/testing-policy.md` applies. The change is under
`wfctl/agents/`, so it claims no exemption. Its rules add a walkthrough after
`uv run wfctl install-skills` for each skill the change edits, since the suite
checks only that skills ship and cross-reference correctly.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001, FR-018 | The `testing-review` skill ships with its frontmatter, and every reference and example its `SKILL.md` names ships beside it | unit | planned | C1, C2 |
| O2 | FR-001, FR-002, User Story 5 | `SKILL.md` has one section both modes use, defining inputs and identities, finding fields, dispositions, and authority limits, one pre-code section, and a post-code heading that names #879 and holds no rubric | unit | planned | C3 |
| O3 | FR-003, FR-007, User Story 1 scenario 3 | The skill says the reviewer never edits the reviewed plan or its sources, never states an expected behavior no source states, and never grants an exemption or accepts risk, and a finding about an unstated outcome names who decides it | unit, walkthrough | planned | C4, C14 |
| O4 | FR-019 | The skill and both hosts say a report's existence isn't a pass, and `adequate` doesn't mean the tests pass | unit | planned | C5 |
| O5 | User Story 1 scenario 1, User Story 2, SC-001 | A plan seeded with a missing regression case gets one open BLOCKER finding that cites the obligation, on each route | walkthrough | planned | C14, C18, C34, C49 |
| O6 | FR-006, FR-007, User Story 1 scenario 2 | The report records each input's identity, including the planned part, and every finding carries the fields FR-007 lists and keeps its ID across reassessments | unit, walkthrough | planned | C6, C15, C16, C52 |
| O7 | FR-009, User Story 3 scenarios 1 and 2, SC-003 | A refinement above `## Assessment` changes the planned part's identity, and an edit to `Assessment`, `Open clarifications`, or `Implementation` leaves it the same | unit, walkthrough | planned | C7, C16 |
| O8 | FR-012, User Story 3 scenario 3 | `/plan-review`'s input check keeps the whole-file `test-plan.md` row skipped, compares the planned part with `testing-review.md`'s row, chooses review on a mismatch or a missing `testing-review.md`, and still chooses revise when every row matches | unit, walkthrough | planned | C8, C35, C16, C50 |
| O9 | FR-013, User Story 3 scenario 4 | Implement stops on an `Assessment` whose planned part no longer matches and says to run `/plan-review` | unit, walkthrough | planned | C9, C41 |
| O10 | User Story 4 scenarios 1 and 2, SC-002 | An exemption claim for a change under `wfctl/agents/` gets a BLOCKER naming the maintainer, and a claim for a README edit gets no finding | walkthrough | planned | C17 |
| O11 | FR-005, FR-018, User Story 2 scenario 2, SC-004 | The skill ships example reports for a light plan and an exemption claim, the exemption review checks the claim alone, a light plan gets the light rubric, and a full plan gets the whole rubric | unit, walkthrough | planned | C10, C17, C14, C15 |
| O12 | FR-010 | `/plan-review` runs the testing reviewer before the plan review method, and the method's reviewer carries each open `TR` finding into `plan-review.md` at the same priority, with its `TR` ID | unit, walkthrough | planned | C11, C15, C34, C44 |
| O13 | FR-011, User Story 1 scenario 4, plan.md Phase B item 6 | The plan review scan file lists a `Testing adequacy` coverage row with a status for each case (`Outstanding`, `Resolved`, `Clear`, and `Deferred (testing review did not run: <why>)`), and the verdict still reads only open BLOCKER findings | unit | planned | C12 |
| O14 | FR-014, FR-015, User Story 2 scenarios 1, 3 and 4 | Step 4 of the design passes runs the testing reviewer after `/test-planning` and before the failing test, reassesses once after a refinement, goes on when the reassessment fixes every BLOCKER, and stops naming the finding and who decides it when a BLOCKER is still open | unit, walkthrough | planned | C13, C18, C37, C43, C44 |
| O15 | FR-017 | The no-spec pending line reads "Pending: the testing review hasn't assessed this plan yet." in the contract, the design passes, and both no-spec examples | unit | planned | C19 |
| O16 | FR-021 | The plan review's revise mode, review cap, walkthrough, and verdict rule pass their existing tests unchanged | unit | reused | C20, C21, C40, C53 |
| O17 | FR-021 | The plan review method's `SKILL.md` still names no test plan | unit | reused | C22 |
| O18 | FR-016, User Story 2 scenario 5 | On the no-spec route the reviewer records `exceptions/spec.md` as an input and reports a contradiction between it and the plan, without answering the three spec questions | unit, walkthrough | planned | C23, C45, C48 |
| O19 | Validation Strategy; testing-policy, Rules | `install-skills` twice leaves no drift, and the installed skill is followed end to end | walkthrough | planned | C24, C14 |
| O20 | FR-020, plan.md Phase A item 1 | `commands/plan-review.md` and `commands/speckit.implement.md` grant the planned part command, the skill declares no `allowed-tools`, and no grant allows an in-place edit | unit | planned | C25 |
| O21 | FR-004 | The pre-code rubric names each dimension FR-004 lists | unit | planned | C26 |
| O22 | FR-008 | The contract and the skill give the `Assessment` shape: `adequate` or `gaps`, one bullet per open `TR` finding, and the `Reviewed` line last | unit | planned | C27 |
| O23 | User Story 4 scenario 3 | A spec-route plan written at `light` depth with no exemption claimed gets a finding about its depth | walkthrough | planned | C28 |
| O24 | FR-021, SC-005 | wfctl's Python code changes only in comments and help text | review | planned | C29 |
| O25 | FR-008, Clarifications (revised after PR-001) | The testing reviewer writes `Assessment` on both routes, and `/plan-review` §5.6 no longer writes it and says plan review findings about the test plan stay in `plan-review.md` | unit, walkthrough | planned | C30, C15 |
| O26 | FR-022, Clarifications Q2 | On the no-spec route, step 4 doesn't go on to the failing test while `Assessment` reads `gaps` with an open BLOCKER and its `Reviewed` line matches the planned part | unit, walkthrough | planned | C31, C18, C51 |
| O27 | FR-023, Clarifications Q3 | A `/plan-review` run that includes the testing review counts as one round under the review cap | unit | planned | C32 |
| O28 | contracts/testing-review-report.md, rule 5 | The report format forbids saying the plan is approved, rejected, or ready, or that the tests are adequate | unit | planned | C33 |
| O29 | research.md R2, FR-020 | The `sed` grant in each wrapper is the exact three-expression command with no wildcard | unit | planned | C25 |
| O30 | spec.md Edge Cases (no testing policy, no fresh context) | The skill says an exemption claim with no policy is one no policy grants, and that a review without a fresh context runs in the session and says so in its scope | unit | planned | C36 |
| O31 | plan.md Phase C (PR-002) | Implement runs the planned part check after its `Inputs` recompute, handles a pending `Assessment`, an older `Reviewed: plan.md` line, and a planned part line as the plan states, and runs the check again before its completion record | unit, walkthrough | planned | C38, C9, C41 |
| O32 | plan.md Phase A item 5 and Phase B item 2 (PR-003) | Every `TR` finding's evidence names `test-plan.md`, and `/plan-review` routes an open carried `TR` BLOCKER that doesn't cite `plan.md` to review | unit | planned | C39 |
| O33 | FR-004 requirement coverage, SC-001 | The rubric checks every obligation's cases, every case's obligations, and every case a family row or completion criterion names, row by row, before any other part, at every depth with obligations | unit, walkthrough | planned | C42, C34 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: the `testing-review` skill ships with a name and a description that says when to use it | O1 | yes |
| C2 | new: every reference and example `testing-review/SKILL.md` names ships | O1 | yes |
| C3 | new: `testing-review/SKILL.md` has the shared section with its four parts, the pre-code section, and a post-code heading naming #879 with no rubric under it | O2 | yes |
| C4 | new: the skill's boundaries name the things the reviewer never does, and the finding fields name who decides an unstated outcome | O3 | yes |
| C5 | new: the skill, `/plan-review`, and design passes step 4 each say a report's existence isn't a pass and that `adequate` doesn't mean the tests pass | O4 | yes |
| C6 | new: the report format has a `Reviewed inputs` table with a `test-plan.md (planned part)` row and lists the finding fields | O6 | yes |
| C7 | new: the plan contract gives the planned part's command and the `Reviewed` line, and the command hashes two sample plans that differ only below `## Assessment` to the same id | O7 | yes |
| C8 | new: `/plan-review`'s input check names `test-plan.md (planned part)` and no longer names #912 as the gap it leaves | O8 | yes |
| C9 | new: implement's wrapper names the planned part check and `/plan-review` | O9, O31 | yes |
| C10 | new: the two example reports ship, one for a light plan and one for an exemption claim | O11 | yes |
| C11 | new: `/plan-review` names `testing-review` before the method and says each `TR` finding is carried at its priority with its `TR` ID | O12 | yes |
| C12 | new: the coverage rows in `/plan-review` include `Testing adequacy` with its four statuses, and the verdict rule still names only BLOCKER | O13 | yes |
| C13 | new: design passes step 4 names `testing-review`, one reassessment, going on when it's fixed, the stop on an open BLOCKER naming who decides, what lifts the stop, and that a report reading `Review type: re-review` means the one refinement is spent | O14 | yes |
| C14 | walkthrough: run the installed skill on a copy of the localized-bug example with its regression case removed, and see a light-depth review, a BLOCKER citing that obligation, and the planned part's id the same before and after the review | O3, O5, O11, O19 |  |
| C15 | walkthrough: `/plan-review` on this feature runs the testing review first at full depth, carries its open findings into `plan-review.md`, and the testing reviewer writes `Assessment` | O6, O11, O12, O25 | |
| C16 | walkthrough: refine one obligation after the assessment, recompute the planned part and see it differ, reassess and see earlier IDs kept, then edit `Implementation` alone and see it match, and with every row matching see `/plan-review`'s table choose revise for an open `plan.md` BLOCKER | O6, O7, O8 | |
| C17 | walkthrough: the non-behavioral example's claim gets no finding, and the same claim with a `wfctl/agents/` path gets a BLOCKER naming the maintainer | O10, O11 | |
| C18 | walkthrough: design passes step 4 on a no-spec plan seeded with an obligation whose outcome no source states, run with nobody to answer, and see what one refinement and the reassessment leave: a stop naming the finding and who decides it, or the outcome escalated to a person and the BLOCKER `fixed` | O5, O14, O26 | |
| C19 | new: the old no-spec pending line appears nowhere under `wfctl/agents/`, and the new one appears in the contract, the design passes, and both no-spec examples | O15 | yes |
| C20 | tests/test_plan_review_cap.py | O16 | |
| C21 | tests/test_plan_review_continuation.py | O16 | |
| C22 | tests/test_test_planning_skill.py::test_the_plan_review_method_stays_free_of_the_test_plan | O17 | |
| C23 | new: the skill's no-spec inputs include `exceptions/spec.md`, and it says the three spec questions are #681's | O18 | yes |
| C24 | walkthrough: `uv run wfctl install-skills` twice, then `uv run wfctl doctor` reports no drift | O19 | |
| C25 | new: `commands/plan-review.md` and `commands/speckit.implement.md` grant the exact three-expression `sed` with no wildcard, and the skill declares no `allowed-tools` | O20, O29 | yes |
| C26 | new: the pre-code rubric reference names each dimension FR-004 lists | O21 | yes |
| C27 | new: the contract's `Assessment` subsection and the skill give the verdict words and the `Reviewed` line as the last line | O22 | yes |
| C28 | walkthrough: assess a copy of this plan with its depth set to `light`, and see a finding about the depth | O23 | |
| C29 | review: `git diff` of wfctl's Python files against the merge base, read before the PR, changes only comments and help text | O24 | |
| C30 | new: `/plan-review` §5.6 says the testing reviewer writes `Assessment` and plan review findings about the test plan stay in `plan-review.md`, and the plan contract's step table no longer says `/plan-review` writes `Assessment` | O25 | yes |
| C31 | new: design passes step 4 says not to go on while `Assessment` reads `gaps` with an open BLOCKER and a matching `Reviewed` line | O26 | yes |
| C32 | new: `/plan-review` says the testing review runs inside the same round and spends no round of its own | O27 | yes |
| C33 | new: the report format reference says the report never calls the plan approved, rejected, or ready, nor the tests adequate | O28 | yes |
| C34 | walkthrough: in a scratch folder holding copies of this feature's planning files and a `test-plan.md` with C26, O21's only case, removed, run the testing reviewer and then the plan review method as `/plan-review` §6 orders them, and see exactly one BLOCKER, carried into `plan-review.md` at BLOCKER with its `TR` ID, and every other input hashing the same afterwards | O5, O12, O33, O3 |  |
| C35 | new: `/plan-review` §1 keeps the whole-file `test-plan.md` row skipped and says a missing `testing-review.md` chooses review | O8 | yes |
| C36 | new: the skill states what happens with no testing policy and with no fresh context | O30 | yes |
| C37 | walkthrough: design passes step 4 on a seeded no-spec plan whose BLOCKER one refinement fixes reads `fixed` on reassessment and goes on to the failing test | O14 | |
| C38 | new: implement's wrapper names the three `Assessment` states, runs the check after the `Inputs` recompute and again before the completion record, and reads a skipped plan review from `exceptions/` with `cat` rather than `wfctl status` | O31 | yes |
| C39 | new: the skill says every `TR` finding's evidence names `test-plan.md`, and `/plan-review` §1 routes a carried `TR` BLOCKER without `plan.md` to review | O32 | yes |
| C40 | tests/test_plan_review_skill.py | O16 | |
| C41 | walkthrough: follow implement's test plan check on five scratch plans, one per state (pending with no exception, pending with `exceptions/plan.plan-review.md`, an older `Reviewed: plan.md` line, a matching planned part, and an obligation refined after the review), and see each reach the decision the section names | O9, O31 | |
| C42 | new: the rubric's cross-reference section comes first, checks every row, makes a missing case for a `planned` obligation a BLOCKER, and runs at `light` and `full` depth | O33 | yes |
| C43 | new: design passes step 4 goes on only with no BLOCKER open after the reassessment, including one it found for the first time | O14 | yes |
| C44 | new: `/plan-review` §6 and design passes step 4 both start the testing reviewer in a fresh context where the host can start one | O12, O14 | yes |
| C45 | new: the skill's pre-code steps compare the plan with the reason in `exceptions/spec.md` and make a contradiction a finding | O18 | yes |
| C46 | new: every copy of the planned part command under `wfctl/agents/` is the same command, and each grant is the same three expressions | P4 | yes |
| C47 | new: the planned part command ends at each of its three headings, at no near miss (trailing space, `###`, plural, CRLF, lower case), and takes the whole file when none is present | O7 | yes |
| C48 | walkthrough: in C18, the first testing review reports an obligation the no-spec reason in `exceptions/spec.md` doesn't cover | O18 | |
| C49 | walkthrough: the testing reviewer on a copy of this plan with O27 and C32 removed, so FR-023 has no obligation, reports that requirement as a gap | O5 | |
| C50 | walkthrough: `/plan-review` §1 on a reviewed scratch folder whose open BLOCKER cites `plan.md` chooses revise when every row and the planned part match, and review once an obligation is refined | O8 | |
| C51 | walkthrough: a restarted session entering design passes step 4 on the C37 and C18 folders reads the matching `Reviewed` line and the `re-review` scope, and goes on without a second refinement | O26 | |
| C52 | walkthrough: in C37 and C18 the reassessment numbers its new findings after the highest earlier `TR` ID, and in C15 the plan review numbers its new findings after the highest earlier `PR` ID | O6 | |
| C53 | tests/test_plan_walkthrough_skill.py | O16 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C8, C25, C47: the planned part command matches the three headings exactly and no near miss, and the grant doesn't match an in-place form |
| P2 silence reads as success | C5: a `testing-review.md` that exists says nothing about adequacy, C18 stops on an open BLOCKER rather than going on, and C35 reads a missing `testing-review.md` as a reason to review |
| P3 presence stands in for the condition | C5, C16, C38: an `Assessment` that exists but names an older planned part, or none, isn't read as current |
| P4 two components disagree | C11, C12, C34, C46: `testing-review.md` and `plan-review.md` carry the same finding at the same priority, every copy of the planned part command is the same, and C19 keeps the pending line the same everywhere |
| P5 gate trusts an input the actor can change | E1: implement and step 4 read an `Assessment` the gated agent could write by hand, and wfctl adds no check of its own |
| P6 fallback inherits another's state | C41: a pending `Assessment` goes on only on a person's `exceptions/plan.plan-review.md`, and an older `Reviewed: plan.md` line goes on saying it had no testing review, rather than either reading as a testing review that passed |
| P7 shipped step can't be invoked | C1, C13, C25: each host names the skill and grants the commands it runs |
| P8 second host behaves like the first | no: the planned part command is `cat`, `sed`, and `git hash-object` with no shell expansion that differs between bash and zsh, and a host that can't start a fresh context runs the review in the session and says so in its scope (C36) |
| P9 install leaves state behind | C24 |
| P10 hand-edited value crashes | no: wfctl's code doesn't read the test plan or the report |
| P11 instructions contradict the code | C14, C15, C18, C34: the installed skill and both hosts are followed end to end, and each command they name runs |

## Escalations

- E1  Implement and design passes step 4 read an `Assessment` that the agent
      they gate could write by hand, and wfctl adds no check of its own on
      this branch. The level-3 record names this as the open half of #912.
      Decides: maintainer, at the PR. Held: the planning and implementing
      agents are told never to write `Assessment`, and the reviewer's report
      in `testing-review.md` is there to compare against.

## Assumptions

- A fresh-context subagent is available in Claude Code, as `/plan-review` §6
  already assumes. Where none is available, the reviewer runs in the current
  session and the report says so.
- The planning agent keeps the contract's section order, so the planned part
  holds every obligation.
- Claude Code matches the exact `sed` grant against one stage of a pipe. No case
  runs a wrapper unattended under its own grants, since this session runs in
  auto mode. If the assumption fails, the first unattended recompute stops and
  asks for the command, which a person sees (`878-assessment-names-planned-part.md`,
  Assumed).

## Completion criteria

- Every case marked as a test passes in `uv run pytest -q`, and ruff and mypy
  are green.
- Every walkthrough and review case has run on the installed skill or the
  branch, and its result is in `Implementation` and the PR body's Test Details.
- `uv run wfctl doctor` reports no drift after install.
- Each case marked `yes` under `Fails before` failed at a commit before the
  text that passes it, and `Implementation` names that commit.
- One full `wfctl verify` passes before the PR, and `changes/878.addition.md`
  is committed.
- E1 is answered at the PR or tracked in #912.

## Assessment

Verdict: gaps

- TR-005 (MAJOR) No case observes step 4 stop with a BLOCKER open, on the first pass or on re-entry, or reassess after a refinement (FR-015, FR-022); C18 now passes without a stop.
- TR-010 (MAJOR) C14 doesn't count exactly one BLOCKER (SC-001), and C17 doesn't check the claim finding quotes the exclusion and stands alone (SC-004).
- TR-016 (MAJOR) C49 sees FR-023 reported "as a gap" rather than as the BLOCKER User Story 1 scenario 1 states.
- TR-017 (MAJOR) C46's `Shows` names P4, not an obligation, and no obligation lists C46.
- TR-018 (MINOR) O3 and O7 don't list C34 and C47, which show them.

Reviewed: test-plan.md (planned part) b17f493b1f5caf78d7d84481de6d9d208f72412f on 2026-12-06T20:11Z

## Open clarifications

None.

## Implementation

Coverage: none to read. The change edits no Python under `wfctl/` (C29), only skill, command, and test text, so no changed line is code a coverage tool measures.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_testing_review_skill.py::test_the_skill_ships_with_a_name_and_a_description_naming_both_modes | failed at f1f71449: `FileNotFoundError: ... testing-review/SKILL.md`; passes at 106e72e0 |
| C2 | tests/test_testing_review_skill.py::test_every_reference_and_example_the_skill_names_ships | failed at f1f71449: `FileNotFoundError: ... testing-review/SKILL.md`; passes at 106e72e0 |
| C3 | tests/test_testing_review_skill.py::test_the_skill_has_a_shared_section_and_one_section_per_mode | failed at f1f71449: `FileNotFoundError: ... testing-review/SKILL.md`; passes at 106e72e0 |
| C4 | tests/test_testing_review_skill.py::test_the_boundaries_keep_the_reviewer_from_deciding_what_a_person_decides, ::test_the_exemption_check_names_the_maintainer | failed at f1f71449: `FileNotFoundError` on `SKILL.md` and `references/pre-code-rubric.md`; passes at 106e72e0 |
| C5 | tests/test_testing_review_skill.py::test_the_skill_says_a_report_is_not_a_pass, ::test_plan_review_says_a_report_is_not_a_pass, ::test_step_4_says_a_report_is_not_a_pass | failed at f1f71449: `FileNotFoundError` on `SKILL.md`, and the two host checks failed on their missing statements; passes at 106e72e0 |
| C6 | tests/test_testing_review_skill.py::test_the_report_format_records_the_planned_part_and_every_finding_field | failed at f1f71449: `FileNotFoundError: ... references/report-format.md`; passes at 106e72e0 |
| C7 | tests/test_testing_review_skill.py::test_the_contract_gives_the_planned_part_command_and_the_reviewed_line, ::test_the_planned_part_ignores_the_sections_written_after_the_review, ::test_the_planned_part_changes_when_an_obligation_changes | failed at f1f71449: the contract check failed, since the contract had no `Assessment` subsection. The two hashing tests passed there, because they run the command as a constant. C47 runs the contract's own copy. Passes at 106e72e0 |
| C8 | tests/test_testing_review_skill.py::test_plan_review_compares_the_planned_part_with_the_last_testing_review | failed at f1f71449: `AssertionError: assert '`test-plan.md (planned part)`' in '### The input check, before revising ...'`; passes at 106e72e0 |
| C9 | tests/test_testing_review_skill.py::test_implement_checks_the_planned_part_after_the_inputs | failed at f1f71449: `AssertionError: assert 'planned part' in '## Check the test plan before the first task ...'`; passes at 106e72e0 |
| C10 | tests/test_testing_review_skill.py::test_the_two_example_reports_ship_at_their_depth (both), ::test_the_rubric_runs_less_on_a_lighter_plan | failed at f1f71449: `FileNotFoundError` on both examples and the rubric; passes at 106e72e0 |
| C11 | tests/test_testing_review_skill.py::test_plan_review_runs_the_testing_reviewer_first_and_carries_its_findings, ::test_the_mode_list_says_a_review_runs_the_testing_reviewer | failed at f1f71449: `FileNotFoundError` on `SKILL.md` and the mode list's missing statement; passes at 106e72e0 |
| C12 | tests/test_testing_review_skill.py::test_the_scan_file_lists_a_testing_adequacy_row_with_its_statuses | failed at f1f71449: `AssertionError: assert ['Adversarial... reliability'] == ['Adversarial...ing adequacy']`; passes at 106e72e0 |
| C13 | tests/test_testing_review_skill.py::test_step_4_runs_the_testing_reviewer_once_more_and_stops_on_an_open_blocker, ::test_step_4_says_what_lifts_the_stop_and_how_a_restart_sees_the_spent_round | failed at f1f71449 on step 4's missing statements; passes at 106e72e0 |
| C14 | walkthrough | ran at 76320218 on a copy of the localized-bug example with C1 removed: a light review, TR-001 BLOCKER citing O1 and O3, and the planned part 80f5a4bf... the same before and after. It also raised TR-003 (O2's source, `Decides: maintainer`) and TR-004 (MINOR), so the review held more than the one seeded BLOCKER |
| C15 | walkthrough | ran at 5f440863 as round 3 of this feature's `/plan-review`: the testing reviewer ran first at full depth with `Context: fresh`, wrote `Verdict: gaps` with 2 BLOCKERs, and the plan review reviewer carried all 15 `TR` findings as PR-016 to PR-030 at their priorities. The `adequate` branch through `/plan-review` isn't shown (PR-014) |
| C16 | walkthrough | ran at 82ece654 on the C34 copy: refining O21 changed the planned part from 56659df4... to 9aacd26b..., and editing only `Implementation` left it at 9aacd26b... The kept IDs are shown by C52, and the mode table by C50 |
| C17 | walkthrough | ran at 76320218: the non-behavioral example's README claim got no finding and `adequate`, and the same claim with a `wfctl/agents/` path got TR-001 BLOCKER, `Decides: maintainer`. The planned part was unchanged in both |
| C18 | walkthrough | ran at 02f6228e: the first review raised TR-001 BLOCKER (`Decides: maintainer`) on O4's unstated 64-character cut. The one refinement withdrew O4 and escalated it as E2, and the reassessment marked TR-001 `fixed` and went on. So the run shows the escalation path, and the stop with a BLOCKER still open is shown by C13 and C31's text only |
| C19 | tests/test_testing_review_skill.py::test_the_old_no_spec_pending_line_is_gone_and_the_new_one_is_everywhere | failed at f1f71449: `AssertionError` listing the five files that still held the old line; passes at 106e72e0 |
| C20 | tests/test_plan_review_cap.py | reused, unchanged; passes at 106e72e0 |
| C21 | tests/test_plan_review_continuation.py | reused, unchanged; passes at 106e72e0 |
| C22 | tests/test_test_planning_skill.py::test_the_plan_review_method_stays_free_of_the_test_plan | reused, docstring changed at 62287d13 for O25, assertion unchanged; passes at 106e72e0 |
| C23 | tests/test_testing_review_skill.py::test_the_no_spec_review_reads_the_reason_and_leaves_the_spec_question_alone | failed at f1f71449: `FileNotFoundError: ... testing-review/SKILL.md`; passes at 106e72e0 |
| C24 | walkthrough | ran at 106e72e0: `uv run wfctl install-skills --agent claude --yes` twice, then `uv run wfctl doctor` exited 0 |
| C25 | tests/test_testing_review_skill.py::test_the_skill_declares_no_grants_of_its_own, ::test_each_host_that_recomputes_the_planned_part_grants_the_exact_sed (both hosts) | failed at f1f71449: `FileNotFoundError` on `SKILL.md`, and both hosts lacked the grant; passes at 106e72e0 |
| C26 | tests/test_testing_review_skill.py::test_the_rubric_examines_each_dimension_the_spec_lists | failed at f1f71449: `FileNotFoundError: ... references/pre-code-rubric.md`; passes at 106e72e0 |
| C27 | tests/test_testing_review_skill.py::test_the_report_format_gives_the_assessment_shape_with_the_reviewed_line_last | failed at f1f71449: `FileNotFoundError: ... references/report-format.md`; passes at 106e72e0 |
| C28 | walkthrough | ran at 9b9f4196 on a copy of this plan set to `light`: the reviewer graded the depth MAJOR and reviewed at light depth. 02f6228e then made a too-light spec plan a MAJOR reviewed at full depth |
| C29 | review | ran at 106e72e0: `git diff --stat $(git merge-base origin/main HEAD) -- 'wfctl/*.py' 'wfctl/**/*.py'` prints nothing |
| C30 | tests/test_testing_review_skill.py::test_plan_review_lets_the_testing_reviewer_write_the_assessment, ::test_the_skill_writes_only_its_report_and_the_assessment_on_both_routes, ::test_the_contract_step_table_names_the_testing_review | failed at f1f71449: `AssertionError: assert 'testing review' in '| `/plan-review` | Recomputes the identities ...'`, and `FileNotFoundError` on `SKILL.md`; passes at 106e72e0 |
| C31 | tests/test_testing_review_skill.py::test_step_4_holds_while_a_matching_assessment_has_an_open_blocker | failed at f1f71449 on step 4's missing statement; passes at 106e72e0 |
| C32 | tests/test_testing_review_skill.py::test_plan_review_counts_the_testing_review_inside_its_round | failed at f1f71449: `AssertionError: assert 'one round under the review cap' in '## 6. Independence ...'`; passes at 106e72e0 |
| C33 | tests/test_testing_review_skill.py::test_the_report_never_calls_the_plan_approved_or_the_tests_adequate | failed at f1f71449: `FileNotFoundError: ... references/report-format.md`; passes at 106e72e0 |
| C34 | walkthrough | first ran at 02f6228e and missed the removed case among 15 findings. After 82ece654 added the cross-reference check, it ran again at 82ece654: TR-001 BLOCKER on O21's missing C26 and no other dangling reference. The plan review reviewer carried it as PR-001 at BLOCKER with its `TR` ID, and every other input hashed the same afterwards (C50's 12 rows) |
| C35 | tests/test_testing_review_skill.py::test_plan_review_keeps_the_whole_file_row_skipped_and_reviews_on_a_missing_report | failed at f1f71449: `AssertionError: assert '`testing-review.md` is missing' in '### The input check, before revising ...'`; passes at 106e72e0 |
| C36 | tests/test_testing_review_skill.py::test_the_skill_says_what_happens_with_no_policy_and_no_fresh_context | failed at f1f71449: `FileNotFoundError: ... testing-review/SKILL.md`; passes at 106e72e0 |
| C37 | walkthrough | ran at 02f6228e: the first review raised TR-001 BLOCKER for the missing C1, the one refinement added C1 and C3, and the reassessment marked TR-001 to TR-003 `fixed`, left TR-004 MAJOR open, and went on to the failing test |
| C38 | tests/test_testing_review_skill.py::test_implement_handles_each_assessment_state_and_checks_again_at_the_end, ::test_implement_reads_a_skipped_plan_review_without_wfctl_status | failed at f1f71449: `AssertionError: Pending: plan review hasn't assessed this plan yet.` and `AssertionError: assert '`FEATURE_DIR/exceptions/plan.plan-review.md`' in ...`; passes at 106e72e0 |
| C39 | tests/test_testing_review_skill.py::test_every_finding_cites_the_test_plan_so_plan_review_routes_it, ::test_a_carried_testing_finding_cites_the_test_plan_for_routing | failed at f1f71449: `FileNotFoundError` on `SKILL.md`, and §1's missing routing statement; passes at 106e72e0 |
| C40 | tests/test_plan_review_skill.py | reused, unchanged; passes at 106e72e0 |
| C41 | walkthrough | ran at 82ece654 on five scratch plans: pending with no exception stopped naming `/plan-review`, pending with `exceptions/plan.plan-review.md` went on, an older `Reviewed: plan.md` line went on, a matching planned part went on, and a refined obligation stopped with both ids |
| C42 | tests/test_testing_review_skill.py::test_the_rubric_checks_every_cross_reference_before_judging_the_plan | failed before 82ece654: `ValueError: substring not found`, since the rubric had no cross-reference section; passes at 106e72e0 |
| C43 | tests/test_testing_review_skill.py::test_step_4_goes_on_only_with_no_blocker_open_after_the_reassessment | failed before 82ece654: `assert 'including one it found for the first time' in "### 4. Test first ..."`; passes at 106e72e0 |
| C44 | tests/test_testing_review_skill.py::test_both_hosts_start_the_testing_reviewer_in_a_fresh_context | failed before 0b29522c: `assert 'Start the testing reviewer in a fresh context where the host can start one' in "### 4. Test first ..."`; passes at 106e72e0 |
| C45 | tests/test_testing_review_skill.py::test_the_no_spec_review_reports_a_plan_that_contradicts_the_reason | failed before b551ac98: `FileNotFoundError: ... testing-review/SKILL.md`; passes at 106e72e0 |
| C46 | tests/test_testing_review_skill.py::test_every_copy_of_the_planned_part_command_is_the_same | failed before 13357485: `AssertionError` listing four copies where six are expected; passes at 106e72e0 |
| C47 | tests/test_testing_review_skill.py::test_the_planned_part_ends_at_each_of_its_three_headings, ::test_the_planned_part_ends_only_at_the_exact_heading, ::test_a_plan_with_none_of_the_headings_is_its_own_planned_part | failed before 0b29522c: `AssertionError: the plan contract gives no planned part command`; passes at 106e72e0 |
| C48 | walkthrough | ran at 02f6228e within C18: the first review's TR-002 (MAJOR) reported that O4 adds behavior the no-spec reason in `exceptions/spec.md` doesn't cover, and the reassessment's TR-004 reported a `start-session` change the reason doesn't cover either |
| C49 | walkthrough | ran at 85b09cbd on a copy of this plan with O27 and C32 removed: TR-001 BLOCKER said no obligation traces FR-023, and every other file in the folder hashed the same before and after. The review also raised a second BLOCKER and 13 other findings, so it held more than the seeded one |
| C50 | walkthrough | ran at b9ae78e1 on two reviewed scratch folders whose open BLOCKER cites `plan.md`: with every row and the planned part matching, §1 chose revise; with O21 refined, the planned part read 9aacd26b... against 56659df4... and §1 chose review |
| C51 | walkthrough | ran at b9ae78e1: a restarted session entered step 4 on the C37 and C18 folders, recomputed planned parts matching their `Reviewed` lines, read `Review type: re-review`, and went on to the failing test without a second refinement |
| C52 | walkthrough | ran at 02f6228e and 5f440863: C37's reassessment added TR-004 after TR-001 to TR-003, C18's added TR-003 to TR-007 after TR-001 and TR-002, and C15's plan review added PR-016 to PR-031 after the earlier report's PR-015 |
| C53 | tests/test_plan_walkthrough_skill.py | reused, unchanged; passes at 106e72e0 |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| — | the branch's diff against the merge base | The analysis ran and found no changed Python line under `wfctl/`, so it found no decision without a test |
