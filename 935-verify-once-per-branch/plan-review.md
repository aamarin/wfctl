# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 696d5042d281020f4bae829d683c9c0f854a8bae | technical strategy |
| spec.md | e52d2af700de52cdf4dd5eb91362cb42e7e7420d | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 8568f053bc986a312c282df1362e0e282ebb6531 | design-record index |
| docs/architecture/design/935-verify-kinds-in-separate-records.md | 9d2d3ed12b003c222e9999f0ee78bf738952c222 | design record |
| docs/architecture/design/935-light-list-matches-test-names.md | ed6633d183af38a368231f9da676858eaef35ead | design record |
| docs/architecture/light-verify-between-review-rounds.md | 27c14fa159d326e03e76c68d93337e7ecbb9860c | proposed level-2 record the plan follows |
| docs/architecture/open-pr-ends-local-full-verify.md | c4e65f10d45aef2b5eb05d7fb1136bd21d8a20bd | proposed level-2 record the plan follows |
| docs/architecture/review-step-reads-guard-state.md | 94ab0f6dbcfea44ae996a29e81922802fa25efec | accepted record the plan's Constitution Check cites |
| docs/architecture/readiness-is-not-a-step-state.md | 13b04260a9091492fd9444c4bf86284cd33c8026 | proposed record the plan's Constitution Check cites |
| research.md | 83bbc3897fe5f703d6739f7f9730df4d628200fc | planning evidence |
| data-model.md | 08d7f2013c2927939b3a4c570aeab466f5d2c872 | planning evidence |
| contracts/cli.md | 302980ddbbd6a9bf16eb2039a4db0fdffb13329f | planning evidence |
| quickstart.md | 4c1574acec69f1c9104ba8e5d2a2943b62c55763 | planning evidence |
| plan-review.plan.md | c177f4a08c865f14d7a0e26478d3b2ffccbf75d5 | base of this re-review |

## Review scope

- Re-review: the earlier report and the plan copy both exist, and the copy's identity equals the earlier report's `plan.md` row.
- Changed in `plan.md`: Performance Goals (the tracker read's 15-second cost), a new Constitution Check row for `readiness-is-not-a-step-state`, the Phase 1 re-check paragraph, the research range (R1 - R16), the test inventory (`test_shape.py`, `test_pipeline_needs_person.py`), and a paragraph on the payload snapshot. Each was reviewed with the sections and artifacts that refer to it.
- Changed inputs, each re-read in full with the whole plan reviewed against it: `spec.md`, `design.md`, `research.md`, `data-model.md`, `contracts/cli.md`, `docs/architecture/design/935-verify-kinds-in-separate-records.md`, and `docs/architecture/light-verify-between-review-rounds.md`. The other rows match the earlier report.
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification.
- Conditional lenses: security and reliability applied. The feature changes what counts as proof that the full suite passed, and the agent shouldn't be able to produce that proof itself. It also adds a network read (the tracker's open-PR lookup) to `wfctl status` and `wfctl check-body`.
- Existing code inspected: `wfctl/_evidence.py` (`Assessment`, `verification_block`, `fact_definition_of_done`, `facts`, `build_evidence`, `plan_review`, `store_specs`, `implement`, `review`), `wfctl/_pipeline.py` (`_STEPS`, `_infer_steps` roll-up, `_pass_states`, `next_step_content`, `build_report`), `wfctl/cli.py` (status rendering of steps and passes, `_verification_finding`), `wfctl/agents/skills/speckit-orchestrate/SKILL.md` (the `auto` branches), `wfctl/agents/commands/speckit.implement.md`, `tests/test_shape.py`, `tests/test_verify.py`, `tests/test_pipeline_needs_person.py`.
- Reviewers: the four lenses above, run in sequence by one agent.

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 6

No BLOCKER findings identified in this review. All 11 earlier findings are fixed. The six new MINOR findings are text the revisions left behind or edges the new ordered lists don't place: FR-009 and Story 3 still state the open-PR rule without FR-007's failed-run exception (PR-012), the design records still say the PR gate reads only `verify.json` (PR-013), R14 ties the light run's stop to auto-approve when the code stops it either way (PR-014), R2's light-list order doesn't place a missing or malformed `verify` list (PR-015), the tracker is asked in a case whose answer is ignored (PR-016), and the status example shows `/full-verify` on a row that prints its text instead (PR-017).

R7's choice holds up. The definition of done fact reads only `wfctl.json` and the two records, and every spec scenario and FR that mentions it now agrees: FR-013, Story 1 scenario 2, Story 2 scenario 1, Story 3 scenario 1, `design.md §Behavior`, and `quickstart.md` step 3.

## Findings

### PR-001: The `full-verify` reading's text has to go in `display`, but the plan puts it in `reason`

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `research.md §R4`: "Every reading puts its text in the assessment's `display` and leaves `reason` as `None`, the same as `store_specs` and `plan_review`", with the reason given
  - `data-model.md §The full-verify substep`: the column is now "Text, in `display`"
  - `wfctl/_pipeline.py` `next_step_content` lines 931-934: an outstanding pass with no reason on its step routes to the pass's own command with `auto` from its `on_finish`
- Finding: The earlier plan put the reading's text in `reason`, which would route to `/fanning-out-code-review` with `auto: false`. The plan now puts it in `display`, which routes to `/full-verify` with `auto: true`.
- Why it matters: The routing the contract promises now follows from the plan's words.
- Suggested response: Fixed by R4 and the data-model table.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-002: The plan gives three different reasons for "no pass at HEAD" when a light list is in use

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md §R2`: one numbered list of six checks, with the light record ahead of the full one at step 3, and "No step compares `at`"
  - `data-model.md §verification_block with a light list in use`: the same order as a table
  - `data-model.md §The definition of done row`: `unmet` with `verification_block`'s reason
- Finding: The earlier plan had three different answers for a failed light run and no rule for a tie. R2 now gives one order, and the data model and R7 both defer to it.
- Why it matters: The reason text tests pin now has one source.
- Suggested response: Fixed by R2 and data-model.md. PR-015 covers two edges the new list doesn't place.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-003: The definition-of-done fact starts reading a step's state, which the code says no fact does

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `research.md §R7`: `fact_definition_of_done` keeps its signature and reads only `wfctl.json` and the two records, never a step state or the tracker
  - `spec.md §FR-013`: the same rule, and "The `full-verify` row is what says the PR needs a full pass"
  - `plan.md §Constitution Check`: a new row for `readiness-is-not-a-step-state`
  - `wfctl/_evidence.py` `facts()` (lines 1488-1512): the fact takes `repo_root` and `verification_block`'s answer, which the docstring of `fact_definition_of_done` (lines 1307-1329) calls a hoist from the fact's own owner
- Finding: The fact no longer depends on the `review` step or the tracker. What the PR still needs moved to the `full-verify` row, so the `facts()` docstring stays true.
- Why it matters: The plan keeps the rule the code documents instead of breaking it silently.
- Suggested response: Fixed by R7, FR-013, and the Constitution Check row.
- Corroborated by: architecture and boundaries

### PR-004: The status example shows `review ●`, but the existing roll-up prints `review ▶`

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md` User Story 2 and `contracts/cli.md §wfctl status`: the example now shows `review ▶`
  - `contracts/cli.md §wfctl status`: "The payload's `review` state is the roll-up, not the guard's answer"
  - `data-model.md §The full-verify substep`: the payload's `review` state rolls up to `in_progress`
- Finding: The contract and spec now match the roll-up in `wfctl/_pipeline.py` lines 512-516.
- Why it matters: A test written from the example now passes against the existing roll-up.
- Suggested response: Fixed. PR-017 covers the substep row's text in the same example.
- Corroborated by: requirements and traceability

### PR-005: R4 case 2 changes FR-007 without amending the spec, and `check-body` has no rule for that case

- Priority: MINOR
- Category: Scope Expansion
- Status: fixed
- Evidence:
  - `spec.md §FR-007`: "A full run that failed at HEAD keeps the substep in progress even with a PR open"
  - `contracts/cli.md §wfctl check-body` rule 2: a failed or inconclusive full record at HEAD gives its reason "whether or not a PR is open"
- Finding: FR-007 now carries R4's case 2, and `check-body` has a rule for it.
- Why it matters: The substep and `check-body` now agree on a branch whose full run failed at HEAD.
- Suggested response: Fixed. PR-012 covers FR-009 and Story 3, which still state the rule without the exception.
- Corroborated by: requirements and traceability

### PR-006: The plan doesn't say what the notice and the light list do when `verify` itself is missing or `verify_light` is malformed

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md §FR-014`: the notice prints only with a valid non-empty `verify` list, a malformed `verify_light` prints its problems instead, and `check config` reports a `verify_light` with no `verify`
  - `research.md §R9` items 1 - 4 and `contracts/cli.md §The notice` and `§wfctl check config`: the same rules, with exit codes
- Finding: The notice no longer says something false, and the misconfigured cases each have an output.
- Why it matters: The notice is the feature's interface for a repository that hasn't chosen, and its text is now true in every case it prints.
- Suggested response: Fixed. PR-015 covers how the step readers treat the same misconfigurations.
- Corroborated by: adversarial implementation

### PR-007: "The same call in the same case" is ambiguous for `check-body`

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md §R5`: "`check-body` reads no review state, so it asks the tracker whenever a light pass is at HEAD and no full pass is"
  - `contracts/cli.md §wfctl check-body`: "reads no review state", with four ordered rules
- Finding: The plan now says when `check-body` makes the call, and why FR-010a doesn't govern it.
- Why it matters: The network call and the finding are now defined for a branch whose review isn't done.
- Suggested response: Fixed. PR-016 covers a mismatch between R5's wording and the contract's rule order.
- Corroborated by: adversarial implementation

### PR-008: Any output from the tracker's `branch` verb reads as an open PR, and each status in that window can wait up to 15 seconds

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md §R5` "Two limits are accepted": the backend has to keep the `branch` verb's contract, and each command that builds the report can wait up to the 15-second timeout
  - `plan.md §Technical Context` Performance Goals: states the same worst case
- Finding: Both limits are now written down as accepted, with the reason the first fails late rather than hidden.
- Why it matters: A reader of the plan learns the cost and the trust assumption before building on them.
- Suggested response: Fixed by R5 and the Performance Goals.
- Corroborated by: security and reliability

### PR-009: The test inventory names a file that doesn't exist and misses one that pins the pass list

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Source Code`: `tests/test_shape.py` replaces `test_check_body*.py`, and `tests/test_pipeline_needs_person.py` is listed
  - `tests/test_shape.py` lines 120-325: holds the `check-body` verification finding tests
  - `tests/test_pipeline_needs_person.py` lines 213-214: the pinned pass names
  - `plan.md §Structure Decision`: the snapshot changes only if a case reaches a finished review
  - `research.md §R3`: "`load_config` has four callers"
- Finding: Each slip the earlier report named is corrected.
- Why it matters: Tasks built from the inventory now point at files that exist.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation and verification

### PR-010: The design records still describe behavior the plan changed

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `docs/architecture/design/935-verify-kinds-in-separate-records.md §Decision`: now says an empty `verify_light` makes `--light` write the full file
  - `docs/architecture/light-verify-between-review-rounds.md §Consequences`: now names `/full-verify` after review
  - `design.md §Behavior`: now shows `next: /full-verify`
- Finding: The three sentences the earlier report named now match the plan.
- Why it matters: A person accepting the records accepts text the plan follows on these points.
- Suggested response: Fixed. PR-013 covers other sentences in the same records that the later revisions made untrue.
- Corroborated by: architecture and boundaries

### PR-011: FR-017 names the `speckit-implement` skill, and the plan edits its wrapper instead

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §FR-017`: names the `speckit.implement` command wrapper, and says the wrapper replaces the skill's step 9c
  - `research.md §R12` item 1: the wrapper says its step 9c replaces the skill's
- Finding: The spec and the plan now name the same file.
- Why it matters: `analyze` can trace FR-017 to a planned change.
- Suggested response: Fixed. `design.md §MVP Scope` item 6 still names `speckit-implement`, which PR-013 lists.
- Corroborated by: requirements and traceability

### PR-012: FR-009 and Story 3 still say a light pass with an open PR completes `full-verify`, without FR-007's exception

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md §FR-007`: the substep is done with an open PR and a light pass at HEAD only when "no full run at HEAD failed", and stays in progress "even with a PR open" otherwise
  - `spec.md §FR-009`: "When the tracker reports an open PR for the branch, a light pass at HEAD MUST complete the `full-verify` substep", with no exception
  - `spec.md` User Story 3 scenario 1: the same rule, with no exception
  - `docs/architecture/open-pr-ends-local-full-verify.md §Decision`: "If it does, a light pass at HEAD is enough"
  - `research.md §R4` case 2 and `data-model.md §The full-verify substep`: a full record at HEAD that "failed or was inconclusive" holds the substep, while FR-007 names only "failed"
- Finding: On a branch with an open PR, a light pass at HEAD, and a failed full run at HEAD, FR-007 says the substep is in progress and FR-009 says it MUST be done. The plan follows FR-007, which is the specific rule. FR-007 also names only a failed run, while R4 holds the substep for an inconclusive one too.
- Why it matters: `analyze` reports two FRs that disagree, and a test written from FR-009 or Story 3 for that branch fails against R4. The person accepting the open-PR record accepts a sentence the code doesn't follow in that case.
- Suggested response: Add FR-007's exception to FR-009 and Story 3 scenario 1, say "failed or was inconclusive" in FR-007, and add the exception to the open-PR record's Decision before it is accepted.
- Corroborated by: requirements and traceability, architecture and boundaries

### PR-013: Text written before the revisions still says the PR gate reads only `verify.json`

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: open
- Evidence:
  - `docs/architecture/design/935-verify-kinds-in-separate-records.md §Decision`: "The PR gate reads only `verify.json`"
  - The same record, `§Consequences`: "The PR gate and `check-body` read the same file they read today, so they need no change to keep asking for a full pass"
  - `spec.md §Edge Cases`: "the PR gate ignores it, since it reads only the full record"
  - `contracts/cli.md §wfctl check-body` rule 3 and `research.md §R4` cases 3 and 4: both readers read the light record to decide the open-PR case
  - `wfctl/cli.py` `_verification_finding` line 8969: `check-body` calls `verification_block` today, which R2 changes to accept a light pass, so `check-body` has to switch to `full_verification_block`
  - `research.md §R1`: "the definition of done line still says 'run `wfctl verify`'", while R7 and `data-model.md §The definition of done row` now put that text on the `full-verify` row
  - `design.md §MVP Scope` item 6: names `speckit-implement`, which FR-017 replaced with the wrapper
- Finding: The `full-verify` substep and `check-body` both read `verify-light.json` for the open-PR case, and `check-body` changes the function it calls. The design record says neither happens. R1 and `design.md` carry two smaller sentences the R7 and FR-017 revisions made untrue.
- Why it matters: The design record waits on a person's acceptance. If it is accepted as written, a later reviewer finds the code contradicting it on day one, which is the problem PR-010 named. The `check-body` sentence is the one that would mislead an implementer, since following it leaves `check-body` accepting a light pass.
- Suggested response: Amend the record's Decision to say the PR gate never accepts a light pass as a full one and reads the light record only for the open-PR case, and drop "need no change" from its Consequences. Reword the spec edge case to match. Fix R1's sentence and `design.md` MVP item 6.
- Corroborated by: architecture and boundaries, requirements and traceability

### PR-014: R14 says a light run stops for a person only without auto-approve, but a held step stops either way

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `research.md §R14` heading: "A light run is held for a person when nothing has granted auto-approve", and the body says "an attended loop stops at each light run"
  - `wfctl/_pipeline.py` `next_step_content` lines 918-930: a blocked step returns `auto=False` before `auto_approve` is read, and the docstring says "A grant never reaches a blocked step"
  - `wfctl/agents/skills/speckit-orchestrate/SKILL.md` step 5, "`auto` is `false`": displays the command and stops
- Finding: A held `implement` routes `wfctl verify --light` with `auto: false` whether or not auto-approve is on. So an unattended run under auto-approve also stops at every light run, the same as it stops at every `wfctl verify` today. R14's heading implies a grant would let the loop continue.
- Why it matters: This isn't a regression. But a reader who expects an unattended run to go straight through the review rounds will find it stopping after each fix, and the plan says otherwise.
- Suggested response: Change R14 to say the light run stops the loop whether or not auto-approve is on, the same as today's full run, and that changing that is out of scope.
- Corroborated by: adversarial implementation

### PR-015: R2's light-list order doesn't place a missing or malformed `verify` list

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `research.md §R2`: with a light list in use, `verification_block` "checks these in order", starting at "A full pass at HEAD"; the config checks are not in the list
  - `wfctl/_evidence.py` `verification_block` lines 892-896: today the function returns the malformed reason first, then `None` when no `verify` list is declared, before it reads any record
  - `data-model.md §Evidence fields`: `light_declared` is true when `verify_light` is a valid non-empty list, whatever `verify` holds
  - `research.md §R2` step 4: a full record at HEAD that was inconclusive keeps today's text, `inconclusive — re-run \`wfctl verify\``, while R6 routes the held `implement` to `wfctl verify --light`
- Finding: Read literally, R2 lets a light pass complete `implement` while `verify` is malformed, where today a malformed `verify` holds it. With `verify_light` declared and no `verify` list, `light_declared` is true, review can finish, and the `full-verify` substep asks for `/full-verify`, which runs `wfctl verify` and records nothing. The substep then never completes. Separately, an inconclusive full record at HEAD gives a reason naming `wfctl verify` while `next:` names `wfctl verify --light`.
- Why it matters: Each case needs a misconfigured `wfctl.json` or an unusual run order, and `check config` reports the first two. But two implementers would write different tests for them, and the third case shows `status` naming two different commands on one screen.
- Suggested response: Say in R2 that the config checks run first, as today, whether or not a light list is in use. Define `light_declared` as false when `verify` is missing or malformed. Pick one command for the inconclusive full record's text and the routing.
- Corroborated by: adversarial implementation

### PR-016: The tracker is asked when a failed full run at HEAD makes its answer irrelevant

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `data-model.md §Evidence fields`: `open_pr` is read once review is done, `full_verification` blocks, and `light_at_head` is set, which includes a failed full record at HEAD
  - `research.md §R4` case 2: a failed full record at HEAD reads `in_progress` "whatever the tracker says"
  - `research.md §R5`: `check-body` asks the tracker "whenever a light pass is at HEAD and no full pass is, failed or not"
  - `contracts/cli.md §wfctl check-body`: rule 2 (a failed full record) comes before rule 3 (ask the tracker), so the contract doesn't ask in that case
- Finding: After `/full-verify` fails at HEAD, every command that builds the report asks the tracker and then ignores the answer. That is the window where the loop re-runs `/full-verify`, so each status can wait up to 15 seconds for nothing. For `check-body`, R5 says it asks in that case and the contract's rule order says it doesn't.
- Why it matters: A test that asserts whether the fake tracker was called gets a different answer from R5 than from the contract. The wasted call is bounded by the timeout and FR-010a allows it.
- Suggested response: Ask the tracker only when no full record at HEAD failed or was inconclusive, in both `build_evidence` and `check-body`, and make R5 and the data model say so.
- Corroborated by: security and reliability, adversarial implementation

### PR-017: The status example shows `/full-verify` on the substep row, but a row with text prints the text

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `contracts/cli.md §wfctl status` and `spec.md` User Story 2: `full-verify  ▶  /full-verify`
  - `data-model.md §The full-verify substep`: every `in_progress` reading carries text in `display`, such as `light pass at <sha>; the PR needs a full pass — run \`wfctl verify\``
  - `wfctl/cli.py` status rendering, lines 1062-1074: a pass with an annotation prints the annotation, and only a current pass with none prints its command
  - `design.md §Behavior`: shows the text on the row, which matches the code
- Finding: Under the data model, the `full-verify` row prints its text, never `/full-verify`. The contract example, which tests pin, shows the command. `design.md` shows the text, so the planning artifacts disagree with each other.
- Why it matters: A console test written from the contract's example fails against the plan's own reader.
- Suggested response: Change the contract and Story 2 examples to show the `display` text, as `design.md §Behavior` does.
- Corroborated by: requirements and traceability

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | research.md §R3, data-model.md §The verify_light key | covered |
| FR-002 | research.md §R3, contracts/cli.md §wfctl check config | covered |
| FR-003 | research.md §R8, data-model.md §Verify records | covered |
| FR-004 | data-model.md §Verify records | covered |
| FR-005 | research.md §R10, data-model.md §The verify event | covered |
| FR-006 | research.md §R2, data-model.md §verification_block | covered; PR-015 |
| FR-007 | research.md §R1, §R4, data-model.md §The full-verify substep | covered; PR-012, PR-017 |
| FR-008 | research.md §R6 | covered; PR-015 for the inconclusive text |
| FR-009 | research.md §R4 | PR-012 |
| FR-010 | research.md §R5 | covered |
| FR-010a | research.md §R5, data-model.md §Evidence fields | covered; PR-016 |
| FR-011 | research.md §R5, contracts/cli.md §wfctl check-body | covered; PR-016 |
| FR-012 | design/935-verify-kinds-in-separate-records, research.md §R8 | covered; PR-013 |
| FR-013 | research.md §R7, data-model.md §The definition of done row | covered |
| FR-014 | research.md §R9, contracts/cli.md §The notice, §wfctl check config | covered |
| FR-015 | research.md §R8, contracts/cli.md §wfctl verify --light | covered |
| FR-016 | research.md §R10 | covered |
| FR-017 | research.md §R12 | covered |
| FR-018 | research.md §R11 | covered |
| SC-001 | quickstart.md step 7 | covered |
| SC-002 | quickstart.md step 2, design/935-light-list-matches-test-names §Verification | covered, measured by hand |
| SC-003 | contracts/cli.md §wfctl check-body | covered |
| SC-004 | research.md §R7 case 3, quickstart.md step 6 | covered |
| SC-005 | data-model.md §The full-verify substep, last row | covered |

## Assumptions challenged

- R4's cases cover every branch that reaches the substep. `build_evidence` reads review coverage only once `implement` reads done (`wfctl/_evidence.py` lines 1576-1581), and `review` reads pending otherwise (line 2382). So whenever the substep is evaluated, `verification_block` has passed, and with a light list in use that means a full or light pass at HEAD on a clean tree. The plan relies on this without saying so, and it holds in the code.
- R12 item 1 has the wrapper fall back to `wfctl verify` when `--light` "refuses because no light list is declared". A refusal and a failed light run both exit 1, so the wrapper tells them apart by the printed text. Following `wfctl status`'s `next:` line would avoid that, and the plan doesn't say which the wrapper does.
- R15 relies on the code review groups to catch a cut-down `verify_light` in the branch's own `wfctl.json`, with CI's full run as the backstop once a PR is open. This is stated and accepted.
- R16 relies on `check-body` to catch a claimed `review.full-verify`. `check-body` reports and blocks nothing, which matches the level-2 record.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- R7 keeps the definition of done fact on its two owners, and the spec, data model, design doc, and quickstart all moved with it, so the one fact the code documents as owner-bound stays that way.
- R2 replaces "the newer record" with an order that never compares `at`, which removes the tie case instead of ruling on it.
- R4 and the data model state why the text goes in `display`, with the routing consequence spelled out, so the choice survives a later edit.
- R5 writes down both limits of the tracker read as accepted, with the reason each one fails late rather than open.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.
