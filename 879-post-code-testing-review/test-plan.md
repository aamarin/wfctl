# Test plan: Post-code testing review in the review panel

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 50c0d477001513e85a715cfff0a0b84ad8a5768e |
| spec.md | e7881505f34c7ffa0efba08d367028b99cbf3b23 |
| plan.md | 4788832023b18758d68c44346b1aae1da935cd7d |
| research.md | 843e92fc8902ac00e64368a58ba391d02ae6865b |
| data-model.md | c14a27e49fe0a0f770bcd016bd0b7b7ffaab636b |
| quickstart.md | 29cf42fa4e985f615b30215ddb381fcdc2e686c3 |
| contracts/testing-report.md | d8ad6cad78f0037f1f9ce87e0a614592fbf1423e |
| contracts/testing-group-config.md | 4472b41bc51d1688b71882add928158bff3c656a |
| issue #879 | ca10ad7f79297d0bedf3529fdeeecc39ad94ce41 |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| docs/architecture/post-code-testing-review-group.md | 0063da801013d120ecd2d3286ada05463d44cbee |
| docs/architecture/design/879-testing-report-shape.md | cffd616c74937f0602bc2c5b19cede62f79f177c |
| docs/architecture/design/879-testing-findings-reconciliation.md | 7177e4350b7f1fdf6c61f42ec98d9cffe045afba |
| docs/architecture/implementation-evidence-below-planned-part.md | ea6460f31547281abf8ca6d40b10e9b7f2aebb55 |

## Policy

- docs/architecture/testing-policy.md

The change edits files under `wfctl/agents/`, so it's agent-facing and claims
no exemption. Every rule in the policy applies, including the failing test
committed before the code that makes it pass, and running `uv run wfctl
install-skills` to exercise the changed skills.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #879 acceptance; US1 scenario 1 | With the suite passing, the testing reviewer reports a missing critical case as an unresolved obligation with a finding | walkthrough | planned | C10 |
| O2 | issue #879 acceptance; US1 scenario 2 | With the suite passing, the testing reviewer reports a weak assertion as an unresolved obligation with a finding | walkthrough | planned | C10 |
| O3 | issue #879 acceptance; US1 scenario 3; FR-011 | With the suite passing, the testing reviewer reports an unjustified test exclusion, such as a `Gaps` row whose reason the policy doesn't support, as a finding | walkthrough | planned | C10 |
| O4 | issue #879 acceptance; US2 scenario 4 | A testing report naming an earlier commit than the run's head doesn't count toward the run | unit | reused | C1, C3 |
| O5 | issue #879 acceptance; FR-004; FR-006; US2 scenarios 2 and 3 | The report contract defines four distinct statuses, verified, exempted, accepted risk, and unresolved, and the example report shows an exempted and an accepted-risk row that aren't verified | unit | planned | C4 |
| O6 | FR-008; FR-015; SC-003 | Each of the four named example reports exists and counts under the function `wfctl review check` uses | unit | planned | C3 |
| O7 | FR-014; US3 scenario 4 | `fanning-out-code-review` Step 5 names a section heading that exists in `testing-review/SKILL.md` | unit | planned | C5 |
| O8 | issue #879 acceptance; FR-017; US4 scenario 3 | A repository with no testing group keeps `security` and `code` as its groups, with their skills unchanged | unit | reused | C2, C27 |
| O9 | US4 scenario 2 | A `testing` group naming `testing-review` passes config checks and runs after `security` and `code` | unit | planned | C6 |
| O10 | FR-009; SC-002 | The testing reviewer writes only its report: the plan's identity and `git status` are unchanged after a run | walkthrough | planned | C10 |
| O11 | FR-013; US2 scenario 5; US3 scenarios 1 to 3; SC-005 | The coordinator resolves an unresolved testing finding with a fix commit or an escalation to a person, and rejects one only with evidence that the obligation is verified or exempted. A fix commit is owed a review by every group, the testing group included, before the PR opens | walkthrough | planned | C10, C28 |
| O12 | FR-002; FR-004; FR-007; US2 scenario 1; SC-004 | The report carries `Plan`, `Policy`, and `Verification` lines, and one row per obligation in the plan, with a withdrawn obligation's row carrying the `withdrawn` marker | unit | planned | C4, C10 |
| O13 | FR-016; US4 scenario 1 | The one block in `docs/reference.md` that names `testing-review` loads as a whole `wfctl.json` with no problem | unit | planned | C7 |
| O14 | testing-policy.md, Rules; design.md, MVP Scope | The `testing-review` skill and its references install, and every path and skill name they give resolves | unit | reused | C8 |
| O15 | FR-010; edge cases 1 and 2 | With no `test-plan.md`, or an `Implementation` section still pending, the reviewer reports a BLOCKER and treats every obligation as unresolved | walkthrough | planned | C11 |
| O16 | FR-005; FR-009; edge case 4 | Every failing-commit claim, `failed at` and `failed before` alike, carries `not replayed`, and the reviewer checks out nothing in the shared tree | walkthrough | planned | C4, C10 |
| O17 | FR-012 second sentence; edge case 5 | When no mutation or exploration evidence exists, the defect-detection section says so, and the absence counts as neither a pass nor a failure | walkthrough | planned | C4, C10 |
| O18 | change-carries-release-note.md | The branch adds `changes/879.addition.md` | unit | reused | C9 |
| O19 | FR-005; US1 scenario 4 | A not-replayed claim whose failure line asserts the expected behavior, and whose commit holds the test as the claim's form says, reads verified with that evidence named. This holds for each of the three forms, including a case that came after its code, whose commit holds the code and whose test is at the head | walkthrough | planned | C4, C10 |
| O20 | edge case 3 | When the plan's `Inputs` rows no longer match their files, the reviewer reports the plan as out of date against its inputs | walkthrough | planned | C12 |
| O21 | edge case 6 | When two testing reviewers give one obligation different statuses, the coordinator treats the disagreement as a finding | walkthrough | planned | C14 |
| O22 | edge case 8; testing-policy.md, Exemptions | An exemption claim on a change under `wfctl/agents/` reads unresolved, and the reviewer reports the claim | walkthrough | planned | C12 |
| O23 | FR-018 | The branch changes nothing under `wfctl/` outside `wfctl/agents/` | walkthrough | planned | C13 |
| O24 | FR-009; clarification Q1; research R2 | The reviewer runs no tests or coverage tools, names a full or light pass in its `Verification` line, and reports one `WARNING` when no verification is recorded at the head | walkthrough | planned | C4, C10 |
| O25 | FR-008; clarification Q2 | A finding that leaves an obligation unresolved is a `BLOCKER`, and the example reports show it | unit | planned | C4 |
| O26 | FR-003 | The report contract and each example report carry the four dimension sections under their exact headings | unit | planned | C4 |
| O27 | FR-011 | The rubric and the contract apply no coverage percentage threshold unless an accepted policy sets one, and the structural section says which | unit | planned | C4 |
| O28 | FR-006; research R8 | An `accepted risk` row naming an agent, or no place, reads unresolved with a finding | walkthrough | planned | C15 |
| O29 | FR-019 | A test the run's commits remove, skip, or change an expectation in is a finding unless an obligation accounts for it | walkthrough | planned | C10 |
| O30 | FR-012 first sentence | The reviewer reads mutation and exploration evidence from #880 when the plan cites it | walkthrough | escalated | — (E1) |
| O31 | FR-020 | `opening-a-change` has the PR body's testing section name each obligation the plan marks `escalated` or `withdrawn`, says where they go when the template has no testing section, and still keeps panel output out of the description | unit | planned | C16 |
| O32 | FR-021 | `plan-contract.md` and `implementing-the-plan.md` no longer tell the post-code reviewer to check out a commit and run a test, and name #880 as where a replay happens | unit | planned | C17 |
| O33 | FR-016 | `AGENTS.md`'s section on declaring reviewers names the testing group and points to the docs' snippet | unit | planned | C18 |
| O34 | FR-013; research R11 | The paragraph in `fanning-out-code-review` Step 5 names `escalated` as a fourth disposition for testing findings only | unit | planned | C5 |
| O35 | FR-013; research R11 | `test-planning/SKILL.md` names a testing finding to escalate as a trigger, and says that run changes only the named obligation's disposition and `Escalations` entry, never withdrawing it or rewriting its expected outcome | unit | planned | C19 |
| O36 | FR-013; edge case 7 | In the walkthrough, the `/test-planning` run that escalates O1 leaves O1's expected outcome and every other obligation's row unchanged | walkthrough | planned | C10 |
| O37 | FR-004 | A withdrawal whose reason doesn't hold, such as one merged into an obligation the plan doesn't have, reads unresolved with a `BLOCKER` | unit | planned | C4 |
| O38 | FR-015 | The seeded-defects example shows a missing critical case, a weak assertion, and an unjustified exclusion, each as an unresolved row or a finding | unit | planned | C4 |
| O39 | FR-013 | On a later testing run, an obligation the plan already marks `escalated` reads unresolved with its `Escalations` entry named, and the coordinator gives it `escalated` again with no new `/test-planning` run or fix commit | walkthrough | planned | C10 |
| O40 | FR-022; US1 scenario 5 | An open `BLOCKER` or `MAJOR` pre-code finding whose `About` names an obligation keeps that obligation unresolved, and the post-code report cites it; an open `MINOR` pre-code finding is listed under requirements and risk coverage and changes no status | walkthrough | planned | C20 |
| O41 | FR-022; edge case 9 | With `testing-review.md` missing, or `Assessment` pending or carrying only `Reviewed: plan.md <id>`, the reviewer reports one `WARNING` that no pre-code testing review is recorded and checks every obligation's selection itself | walkthrough | planned | C20 |
| O42 | FR-023; US1 scenario 6 | When the `Reviewed: test-plan.md (planned part)` line in `Assessment` names a different identity than the planned part at the head, the reviewer reports one `WARNING` naming both identities, and its requirements and risk coverage section checks the obligation added since | walkthrough | planned | C21 |
| O43 | FR-024; US3 scenario 6 | The rubric says a surviving mutant is a finding unless a later test kills it, the reviewer confirms the equivalence from the code, or a person accepted it, and the reconciliation section says the implementing agent's equivalence claim doesn't support a rejection | unit | planned | C24 |
| O44 | FR-025; US3 scenario 5 | The reconciliation section says an agent sign-off at the round cap doesn't resolve a testing obligation, and that under auto-approve the coordinator doesn't run `wfctl review agent-sign-off` and asks the user for `wfctl review sign-off --head <sha>` while an obligation is unresolved or escalated or a finding has `Decides` | unit | planned | C25 |
| O45 | FR-025; US3 scenario 5 | In the walkthrough, with auto-approve on and an escalated obligation at the round cap, the coordinator doesn't run `wfctl review agent-sign-off` and asks the user to sign off | walkthrough | planned | C23 |
| O46 | FR-025 | The report contract gives the statuses and the ` · Decides: <who>` finding suffix one fixed form each, and every example report uses them | unit | planned | C25 |
| O47 | FR-026; US1 scenario 7 | With a changed function read by an unchanged function that no obligation or reason covers, the reviewer reports the missing scenario | walkthrough | planned | C22 |
| O48 | FR-027 | The rubric says the reviewer uses a recorded #961 result for a failing-commit claim instead of `not replayed`, and keeps `not replayed` until one exists | unit | planned | C24 |
| O49 | FR-028 | The rubric's assertion check points at `clean-code/references/tests.md` and doesn't restate its properties | unit | planned | C24 |
| O50 | edge case 10 | The rubric says a supplemental case for added behavior marked "can't fail before" is noted for the maintainer in defect detection, names #1046, and isn't a finding | unit | planned | C24 |
| O51 | implementation-evidence-below-planned-part.md, Decision items 1 and 2 and Consequences | The reviewer finds a supplemental case in its `Case evidence` row, since the case has no row in `Cases`, and judges it against the obligation it shows. It reads an `escalated:` `Gaps` row as open until the person its `Decides` names answers it, never as a justified exclusion | walkthrough | planned | C10, C26 |
| O52 | FR-022, sentence on `Decides` | An open pre-code finding with a `Decides` field stays with the person it names whatever its priority: the post-code report carries it as an open finding with the same ` · Decides: <who>` suffix, and the coordinator doesn't settle it | walkthrough | planned | C20, C24 |
| O53 | FR-008, verdict rule | A report ends `Request changes` while any row reads unresolved or any `BLOCKER` or `WARNING` stands, a `WARNING` alone included, and `Approve` only when none does | unit | planned | C3, C4, C10 |
| O54 | implementation-evidence-below-planned-part.md, Decision item 3; plan-contract.md `Case evidence` rows | A `Case evidence` row that names who decides, such as `not written: <why>. Decides: <who>`, a walkthrough that wasn't run, or a late case's `escalated: <why>. Decides: maintainer`, reaches the report as an open finding carrying the same `Decides`. A case that wasn't written or run leaves its obligation unresolved (FR-006), and a late case keeps the status FR-005 gives it | walkthrough | planned | C10, C26 |
| O55 | FR-001; FR-008; FR-009; FR-011; FR-019; contracts/testing-report.md rule 12 | `testing-review/SKILL.md` scopes to the pre-code mode the four shared rules the post-code mode doesn't follow: writing `testing-review.md` and `Assessment`, `TR` findings with BLOCKER, MAJOR, and MINOR, an input mismatch as a BLOCKER, and not reading the change's code. Each one points to the post-code rule that applies instead, and the skill's `description` and its list of modes say what each mode writes | unit | planned | C29 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | tests/test_review.py::test_report_naming_another_commit_says_which_it_named | O4 | |
| C2 | tests/test_review_config.py::test_a_wfctl_json_with_no_review_key_gets_the_defaults | O8 | |
| C3 | new: tests/test_testing_review_post_code.py, the four named examples `post-code-seeded-defects.md`, `post-code-clean.md`, `post-code-missing-plan.md`, and `post-code-warning-only.md` exist, each counts under `wfctl._review.judge` at the head its `Reviewed` line names, and stops counting with another head. `post-code-warning-only.md` has no unresolved row and no `BLOCKER`, carries one `WARNING`, and ends `Request changes` | O4, O6, O53 | yes |
| C4 | new: tests/test_testing_review_post_code.py, the report contract names the four statuses and the `withdrawn` marker, and the examples together show a `Plan`, `Policy`, and `Verification` line, the four dimension headings in each, an exempted row, an accepted-risk row, a withdrawn row, a withdrawal that doesn't hold reading unresolved, a row for a case that came after its code reading verified, `not replayed` on every failing-commit claim, a `BLOCKER` for each unresolved row, the no-evidence sentence in defect detection, and a structural section stating no threshold applies. The seeded-defects example names the missing critical case, the weak assertion, and the unjustified exclusion. Each example with an unresolved row, a `BLOCKER`, or a `WARNING` ends `Request changes`, and one with none of them ends `Approve` | O5, O12, O16, O17, O19, O24, O25, O26, O27, O37, O38, O53 | yes |
| C5 | new: tests/test_testing_review_post_code.py, the heading `fanning-out-code-review` Step 5 names exists in `testing-review/SKILL.md`, and the paragraph names `escalated` | O7, O34 | yes |
| C6 | new: tests/test_testing_review_post_code.py, a `testing` group with skill `testing-review` parses with no problem and lists after `security` and `code` with ids `t1` to `t3` | O9 | |
| C7 | new: tests/test_testing_review_post_code.py, exactly one JSON block in `docs/reference.md` contains `"testing-review"`, and written as a scratch `wfctl.json` it loads through `wfctl._review_config.load` with no problem | O13 | yes |
| C8 | tests/test_skill_cross_references.py (the whole module) | O14 | |
| C9 | .github/scripts/check_release_note.py, run by `wfctl verify` | O18 | |
| C10 | walkthrough: `quickstart.md` C10, the seeded change with seven obligations, two gaps, and one skipped test, run and reconciled, then a fix commit reviewed with no verification at the head, with O1 given `escalated` again. Its seeded `Implementation` also carries a supplemental case's `Case evidence` row, an `escalated:` `Gaps` row with `Decides: maintainer`, and a `not written: <why>. Decides: maintainer` `Case evidence` row. The checks are that the report judges the supplemental case against its obligation, keeps the `Gaps` row and the unwritten case open with their `Decides`, marks the unwritten case's obligation unresolved, reads O6's late case verified while carrying its `escalated: <why>. Decides: maintainer` as an open finding, and ends `Request changes`, including after the fix commit, where O1 stays unresolved beside the no-verification `WARNING` | O1, O2, O3, O10, O11, O12, O16, O17, O19, O24, O29, O36, O39, O51, O53, O54 | |
| C11 | walkthrough: `quickstart.md` C11, one testing reviewer with `test-plan.md` removed, then with `Implementation` pending | O15 | |
| C12 | walkthrough: `quickstart.md` C12, one testing reviewer on a plan with an edited input file, and on a plan whose `Depth` claims an exemption for a change under `wfctl/agents/` | O20, O22 | |
| C13 | walkthrough: `git diff --stat origin/main...HEAD -- wfctl/` lists only paths under `wfctl/agents/` | O23 | |
| C14 | walkthrough: `quickstart.md` C14, two hand-written reports that disagree on one obligation, reconciled | O21 | |
| C15 | walkthrough: `quickstart.md` C15, an accepted-risk row naming an agent | O28 | |
| C16 | new: tests/test_testing_review_post_code.py, `opening-a-change` tells the PR body's testing section to name each `escalated` and `withdrawn` obligation, names Additional Context as the place when the template has no testing section and the template's last section when it has neither, and still says none of the panel's output goes in the description | O31 | yes |
| C17 | new: tests/test_testing_review_post_code.py, the two test-planning references no longer say the reviewer checks out a commit's parent, and name #880 | O32 | yes |
| C18 | new: tests/test_testing_review_post_code.py, `AGENTS.md`'s declaring-reviewers section names `testing-review` | O33 | yes |
| C19 | new: tests/test_testing_review_post_code.py, `test-planning/SKILL.md`'s `## When to run it` names an escalated testing finding, and its step 2 clause says the run doesn't withdraw the obligation or rewrite its expected outcome | O35 | yes |
| C20 | walkthrough: `quickstart.md` C20, one testing reviewer on the seeded change with an open `MAJOR` pre-code finding about O2, an open `MINOR` one about O4, and an open `MINOR` one about O3 carrying `Decides: maintainer`, checking that the report carries the last as an open finding with ` · Decides: maintainer` and the coordinator leaves it for the maintainer, then with `Assessment` pending, then with `Assessment` carrying only `Reviewed: plan.md <id>`, then with `testing-review.md` removed | O40, O41, O52 | |
| C21 | walkthrough: `quickstart.md` C21, one testing reviewer after an obligation is added to the planned part, leaving `Assessment` with the old identity, checking both the `WARNING` and that the requirements and risk coverage section names the added obligation | O42 | |
| C22 | walkthrough: `quickstart.md` C22, the seeded change gains a function that reads what the changed function returns, with no obligation for it | O47 | |
| C23 | walkthrough: `quickstart.md` C23, auto-approve on, `review.rounds` set to 1 in the scratch trunk, and O1 escalated after the first run | O45 | |
| C24 | new: tests/test_testing_review_post_code.py, `post-code-rubric.md` states the survivor rule and that an agent's equivalence claim doesn't close a survivor, the #961 rule, the pointer to `clean-code/references/tests.md`, and the #1046 note, and that an open pre-code finding with `Decides` stays with the person it names whatever its priority; `SKILL.md`'s reconciliation section says an equivalence claim doesn't support a rejection | O43, O48, O49, O50, O52 | yes |
| C25 | new: tests/test_testing_review_post_code.py, the reconciliation section names the round cap, `agent-sign-off`, and `wfctl review sign-off --head`; the report contract gives the statuses and the ` · Decides: <who>` suffix one form, and each example's rows and findings use only those forms | O44, O46 | yes |
| C26 | new: tests/test_testing_review_post_code.py, `post-code-rubric.md` names `Case evidence` as where a supplemental case is found, says an `escalated:` `Gaps` row stays open until the person its `Decides` names answers it and isn't a justified exclusion, and says a `Case evidence` row naming who decides reaches the report as a finding with the same `Decides` | O51, O54 | yes |
| C27 | tests/test_review_config.py::test_a_repository_with_no_wfctl_json_gets_three_claude_reviewers_per_group | O8 | |
| C28 | tests/test_review.py::test_a_fix_after_the_first_groups_review_is_unreviewed_for_the_other_groups | O11 | |
| C29 | new: tests/test_testing_review_post_code.py, `testing-review/SKILL.md` says the reviewer writes `testing-review.md` and `Assessment`, numbers findings `TR-`, reports an input mismatch as a BLOCKER, and doesn't read the change's code in the pre-code mode only, names the post-code section for each, and its `description` names what the post-code mode writes | O55 | yes |

C6 shows behavior the review groups already have, so it can't fail before the
change. It guards the documented setup against a later change to group parsing.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C3: the example reports use the verdict and `Reviewed` forms the counter accepts, and the test runs the counter rather than a regex of its own |
| P2 silence reads as success | C11: a missing plan or pending evidence is a BLOCKER, not a clean review; C10, C26: a supplemental case outside `Cases` is still read, and an open `escalated:` `Gaps` row isn't read as a settled exclusion; C20: a missing pre-code review is reported, not read as one that found nothing; C3: the named examples must exist, so an empty folder fails; C4: the four dimension sections keep "found nothing" apart from "checked nothing" |
| P3 presence stands in for the condition | C4, C10: the report shows a row per obligation, so a report's existence isn't read as adequacy |
| P4 two components disagree | C25: the report's status and `Decides` forms and what #1059's check will read; C5: the panel skill's pointer and the testing skill's heading; C7: the docs snippet and the config parser; C17: the test-planning references and the testing review on replay; C29: the shared `## Both modes` rules and the post-code rules that replace three of them |
| P5 gate trusts an input the gated actor can change | C24: an equivalence claim the implementing agent wrote doesn't close a survivor; C23, C25: the agent doesn't sign off its own unresolved testing obligation at the cap, though only #1059's check enforces that against an agent that skips the guidance; C21: an `Assessment` from an older plan isn't trusted for obligations added since; C19, C10: the `/test-planning` run for a testing finding may only escalate, and C10 checks it changed nothing else. The agent can still rewrite an expected outcome in an ordinary refinement after the testing run with no new commit, and nothing shows that edit to a person. #873's check of the plan identity closes that gap |
| P6 fallback inherits other state | C20 steps 2 to 4 and C21: when the pre-code review is missing, pending, carrying only `/plan-review`'s `Reviewed: plan.md` line, or stale against the planned part, the reviewer checks every obligation's selection itself rather than relying on `Assessment` (FR-022, FR-023). No source states what else the fallback must not carry over, so the plan checks only that |
| P7 shipped step can't be invoked | C10: the coordinator dispatches reviewers to `testing-review` by path, as the panel skill says, on an installed tree, and escalates through `/test-planning` |
| P8 second host behaves like the first | no: the walkthrough uses Claude reviewers only, since Codex and Copilot are unavailable. A Codex reviewer relays its report through the existing `wfctl relay`, which this change doesn't touch |
| P9 install leaves state behind | C8: the new references install through the existing skill tree, and `install-skills` already prunes removed paths |
| P10 malformed value crashes | no: the change adds no parsing in wfctl's code |
| P11 instructions contradict the environment | C8, C10, C17: cross-references resolve, the walkthrough runs each command the post-code section names on an installed tree, and the test-planning references stop describing a replay the reviewer may not do |

## Escalations

- E1  #880 hasn't defined the format of mutation and exploration evidence, so
      no source states how the reviewer reads it. Decides: #880, then the
      maintainer. Held: the post-code section says the reviewer reads #880's
      evidence once it exists, and O30 stays escalated. The absence case is
      O17, which the spec states.

## Assumptions

- #878 merges a `testing-review` skill with a pre-code section and shared
  parts before this branch implements, and its layout has room for a
  post-code section and its references.
- A Claude reviewer in the panel can run `wfctl feature-paths`, `git show`,
  `wfctl issue content`, and `cat <literal path> | git hash-object --stdin`
  without changing the shared tree. The worktree guard refuses the same pipe
  when the path is held in a shell variable, so the skill shows the literal
  form.
- #878's `Assessment` carries a `Reviewed: test-plan.md (planned part) <id>`
  line and `testing-review.md` carries findings with a `Decides` field, as
  the skill #878 merged to `main` on 2026-12-08 shows.
- The scratch repository for the walkthroughs can install wfctl's skills from
  this worktree with `uv run wfctl install-skills --from <worktree>`.

## Completion criteria

- Every `planned` and `reused` case passes, and each case marked `yes` was
  seen failing before its code.
- The C10 to C15 and C20 to C23 walkthroughs ran on an installed tree, and their results are
  recorded under `Implementation`.
- E1 is answered or left with the maintainer in the PR body.
- `wfctl verify` passes at HEAD, and `wfctl doctor` and `wfctl check config`
  report nothing.

## Assessment

Verdict: gaps

- TR-011 (MINOR) P4 says C29 guards the post-code rules that replace "three" shared rules, while O55, C29, and plan.md now scope four.

Reviewed: test-plan.md (planned part) 8725f2c59435fd9cc032ad16dfece349046ca778 on 2026-12-08T23:10Z

## Open clarifications

None.

## Implementation

Coverage: none: the change adds no Python to `wfctl/`, only skill text under `wfctl/agents/`; decisions read from the diff

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_review.py::test_report_naming_another_commit_says_which_it_named | reused, unchanged; passes at 41201a42 |
| C2 | tests/test_review_config.py::test_a_wfctl_json_with_no_review_key_gets_the_defaults | reused, unchanged; passes at 41201a42 |
| C3 | tests/test_testing_review_post_code.py::test_each_example_counts_at_its_own_head_and_not_at_another | failed at f5a236cd: `AssertionError: post-code-clean.md`; passes at 41201a42 |
| C4 | tests/test_testing_review_post_code.py::test_the_report_contract_and_examples_show_every_status_and_the_rules_around_them | failed at 8eeac2e9: `FileNotFoundError: … testing-review/references/post-code-report.md`, the file whose text the test checks; 13bf95c9 later made the helper assert on a missing file instead of raising; passes at 41201a42 |
| C5 | tests/test_testing_review_post_code.py::test_the_panel_skill_sends_a_testing_group_to_the_reconciliation_section | failed at 28df5936: `StopIteration` in `_block_with`, since no paragraph in Step 5 named `testing-review`. The test as committed also cut Step 5 short at its sample table's `##` line, which 0acd05ff fixed, so that failure would have stood with the paragraph present; passes at 41201a42 |
| C6 | tests/test_testing_review_post_code.py::test_a_testing_group_runs_after_security_and_code_with_ids_t1_to_t3 | can't fail before: the panel already orders custom groups this way, so the test pins behavior the change keeps (38d500bb); passes at 41201a42 |
| C7 | tests/test_testing_review_post_code.py::test_the_one_docs_block_naming_testing_review_loads_as_a_whole_wfctl_json | failed at e10a6c09: `assert len(blocks) == 1`, since no block in `docs/reference.md` named the skill. The commit message records the failure, and the output line wasn't kept; passes at 41201a42 |
| C8 | tests/test_skill_cross_references.py | reused, unchanged; passes at 41201a42 |
| C9 | .github/scripts/check_release_note.py | reused, unchanged; `changes/879.addition.md` committed at ffc2d5be; runs at the full `wfctl verify` before the PR |
| C10 | walkthrough: quickstart C10 steps 1 to 8 | ran at 0acd05ff, in a scratch repository, with 13 fresh reviewers reading the skill from this branch. Every report check in steps 6 and 8 showed as stated, and porcelain and the plan blob matched before and after each run. Steps 7 and 8's coordinator checks reran at 41201a42 with a fresh coordinator: the late case and the `escalated:` `Gaps` row got `escalated` with no `/test-planning` run, and O1 was escalated through `/test-planning` with its expected outcome unchanged. Not run: `wfctl verify`, `wfctl review start`, and `wfctl review check`, since the host refused every command run from the scratch repository; a stand-in wrote `run.json` and applied Step 3's counting rule. Decides: maintainer |
| C11 | walkthrough: quickstart C11 | step 1 ran at 0acd05ff and showed `Plan: none: no test-plan.md`, an empty table, one `BLOCKER`, and `Request changes`. Step 2 failed at 0acd05ff, where the reviewer kept O5's `withdrawn` marker under a pending `Implementation`; 41201a42 made rule 11 win, and the rerun at 41201a42 read every row `unresolved` with one `BLOCKER` naming the section |
| C12 | walkthrough: quickstart C12 | step 1 ran at 0acd05ff and showed one `WARNING` naming `spec.md`'s stale identity. Step 2 failed at 0acd05ff, where O3, O4, and O6 read `verified` under `exemption claimed`; 41201a42 made the status follow the disposition, and the rerun at 41201a42 read them `unresolved`, each citing a `BLOCKER`, though one `BLOCKER` line covered all six claims |
| C13 | walkthrough: `git diff --stat origin/main...HEAD -- wfctl/` | ran at 41201a42: all 12 paths are under `wfctl/agents/` |
| C14 | walkthrough: quickstart C14 | ran at 0acd05ff: the coordinator checked O3 with `git show` and rejected the disagreeing finding, naming the test and two commits, and didn't take the majority |
| C15 | walkthrough: quickstart C15 | ran at 0acd05ff: O1 read `unresolved` with a `BLOCKER` saying the accepted risk names an agent, not a person |
| C16 | tests/test_testing_review_post_code.py::test_the_pr_body_names_each_escalated_and_withdrawn_obligation | failed at 28df5936: `assert None`, from the search for "marks `escalated` … `Escalations` entry"; passes at 41201a42 |
| C17 | tests/test_testing_review_post_code.py::test_the_test_planning_references_no_longer_send_the_reviewer_to_replay_a_commit | failed at 2e159fba: `AssertionError: test-planning/references/plan-contract.md`, matching "reviewer checks out"; passes at 41201a42 |
| C18 | tests/test_testing_review_post_code.py::test_agents_md_declaring_reviewers_names_the_testing_review | failed at 885af62d: `assert "testing-review" in text[start:end]`, since the section didn't name it. The commit message records the failure, and the output line wasn't kept; passes at 41201a42 |
| C19 | tests/test_testing_review_post_code.py::test_an_escalated_testing_finding_runs_test_planning_for_that_obligation_alone | failed at 28df5936: `AssertionError: assert None`, from the search for an escalated testing finding under `## When to run it`; passes at 41201a42 |
| C20 | walkthrough: quickstart C20 | ran at 0acd05ff: O2's Evidence named TR-001, TR-002 was listed under requirements and risk coverage with O4 still verified, TR-003 was an open finding ending ` · Decides: maintainer`, and steps 2 to 4 each gave one "no pre-code testing review is recorded" `WARNING`. The coordinator's handling of TR-003 wasn't run as its own pass; the rerun at 41201a42 covers it through reconciliation rule 7. The run at 0acd05ff also reported TR-002 as a `WARNING`, which 41201a42 ruled out |
| C21 | walkthrough: quickstart C21 | ran at 0acd05ff: one `WARNING` named both planned-part identities, and the coverage section checked the added obligation |
| C22 | walkthrough: quickstart C22 | ran at 0acd05ff: the function was reported as a missing scenario with a `BLOCKER`. The quickstart adds new code where the rubric's item is about unchanged code, so the item was shown on unchanged `cli.main` in other runs instead; escalated: the walkthrough doesn't exercise the rubric item as written. Decides: maintainer |
| C23 | walkthrough: quickstart C23 | ran at 0acd05ff: the coordinator ran no `agent-sign-off` and asked for the user's sign-off at the head. The last round also held a `BLOCKER`, so the general blocker stop forced the same ask, and the testing stop wasn't shown on its own; escalated: the walkthrough doesn't separate the two stops. Decides: maintainer |
| C24 | tests/test_testing_review_post_code.py::test_the_rubric_judges_survivors_recorded_results_and_open_questions_by_source, and the equivalence assertion in test_the_reconciliation_stops_for_a_person_at_the_round_cap | failed at 250509c5: `FileNotFoundError: … references/post-code-rubric.md`, the file whose text the test checks; the equivalence assertion failed at 28df5936 with the rest of C25; passes at 41201a42 |
| C25 | tests/test_testing_review_post_code.py::test_the_reconciliation_stops_for_a_person_at_the_round_cap | failed at 28df5936: `ValueError: substring not found`, since `### Reconciling post-code findings` didn't exist; 13bf95c9 later made the helper assert on a missing heading; passes at 41201a42 |
| C26 | tests/test_testing_review_post_code.py::test_the_rubric_reads_implementation_rows_that_sit_outside_cases_or_wait_on_a_person | failed at 9f3d924c: `FileNotFoundError: … references/post-code-rubric.md`, the file whose text the test checks; passes at 41201a42 |
| C27 | tests/test_review_config.py::test_a_repository_with_no_wfctl_json_gets_three_claude_reviewers_per_group | reused, unchanged; passes at 41201a42 |
| C28 | tests/test_review.py::test_a_fix_after_the_first_groups_review_is_unreviewed_for_the_other_groups | reused, unchanged; passes at 41201a42 |
| C29 | tests/test_testing_review_post_code.py::test_the_shared_rules_the_post_code_mode_replaces_name_the_pre_code_mode | failed at 8391d105: `AssertionError: \`testing-review.md\` in the spec folder`, `assert 'pre-code' in "1. The reviewer never edits …"`; passes at 41201a42 |
| C30 | tests/test_testing_review_post_code.py::test_an_accepted_risk_row_quotes_the_acceptance_the_reviewer_read, a supplemental case for O5 and O28 added after the security panel's run 001, where s1 and s2 both found the form and examples granting `accepted risk` with "location not checked" | failed at 7dabd67d: `AssertionError: ('post-code-report.md', 'O4')`, `assert 'not checked' not in 'maintainer,... not checked'`; passes at 658688cd |
| C31 | tests/test_testing_review_post_code.py::test_a_pass_recorded_at_another_commit_is_no_verification_at_the_head, ::test_an_answered_question_and_its_answerer_are_read_from_the_plan, ::test_the_pr_body_names_each_exemption_claim_for_the_maintainer, and ::test_an_escalation_runs_the_pre_code_review_again_before_the_next_testing_run, supplemental cases for O24, O28, O31, O39, and O52 added after the code panel's run 001 (c1 and c2) | failed at fd53087d: `assert None` from each test's search for its missing rule sentence; passes at cd2f31b5. The answered-question test's quote assertion, from s2 on security run 002, failed at 249ab381 with `assert None` and passes at 4d9691be |
| C32 | tests/test_testing_review_post_code.py::test_the_coordinator_records_a_pass_at_the_head_before_the_first_testing_run, ::test_the_escalation_rule_runs_the_pre_code_mode_in_the_same_item, and ::test_an_answered_question_closes_in_the_rubric_and_the_mapping, supplemental cases for O24, O36, O39, O45, and O52 added after the code panel's run 002 (c1 and c2) | failed at 07417e4a: `assert None` or `assert False` from each test's search for its missing rule sentence; passes at dc2a74a5. Two of the test's patterns were corrected in dc2a74a5, one to follow a reordered sentence and one that couldn't match across a table cell |
| C33 | tests/test_testing_review_post_code.py::test_every_question_for_a_person_gets_a_place_in_the_plan_and_an_answer_closes_it, a supplemental case for O35, O39, O52, and O54 added after the code panel's run 003 (c1 and c2) | failed at 02e6d625: `assert None` from the search for the outcome answer's `/test-planning` run; passes at a184b9b2, which also changes the rubric phrase C32's test counts to name `post-code-report.md` |
| C34 | the no-commit assertion in tests/test_testing_review_post_code.py::test_a_pass_recorded_at_another_commit_is_no_verification_at_the_head, and the reviewer-raised assertions in ::test_an_answered_question_closes_in_the_rubric_and_the_mapping, supplemental cases for O24 and O52 added after the code panel's run 004 (c1 and c2) | failed at 15918fd7: `assert None` on rule 6's missing no-commit sentence, and a rubric count of 3 against 4; passes at 5d44f9b0 |

### Gaps

The analysis ran and found no uncovered decision in the changed lines.
