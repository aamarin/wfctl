# Phase 1 obligations: pre-code testing review (#878)

Start: Wed Dec  9 15:33:31 UTC 2026
End: Wed Dec  9 15:39:16 UTC 2026

Inputs read: everything under R1-A/phase1 (spec, design, plan, research, data-model, quickstart, contracts/, records/, policy/, existing-system/) and method/ (techniques-and-families, pre-code-rubric). Nothing else was read. Where a claim depends on something outside these files (the existing test suite, wfctl's Python readers, Claude Code's permission matcher), the obligation says so.

Field key: **Src** source · **Cat** category · **Exp** expected outcome · **Risk** risk if untested · **Lvl** test level · **Pri** priority.

## Obligations

### Scenarios

**O-1. Spec route, a plan with a gap: the testing review runs first and its BLOCKER reaches the plan review gate.**
- Src: spec US1 AS1, AS4; FR-010, FR-011; plan Phase B items 3, 4, 6; research R1.
- Cat: scenario
- Exp: `/plan-review` on a test plan missing an obligation for a stated FR starts the testing reviewer before the plan review reviewer, sequentially and not in parallel. `testing-review.md` holds an open BLOCKER naming the FR. `plan-review.md` holds a PR-NNN finding at the same priority that names the TR ID and cites `test-plan.md`. The scan has `Testing adequacy | Outstanding (...)` after `Adversarial implementation and verification`, and the verdict is `unsatisfied`.
- Risk: the testing review runs but its finding never reaches the only gate on this route, so tasks proceed against a plan with a known gap.
- Lvl: behavioral walkthrough of the installed `/plan-review` on a seeded feature.
- Pri: critical

**O-2. wfctl's existing pipeline reader counts a carried TR finding as an open BLOCKER.**
- Src: FR-010, FR-021 (no Python change); plan-review §1 annotation `N BLOCKER findings open`; family P2/P4.
- Cat: interaction
- Exp: a `plan-review.md` whose only open BLOCKER is a carried TR finding, written in the shape the skill prescribes, makes `wfctl status --json` report the plan-review pass `in_progress` with `1 BLOCKER findings open`.
- Risk: Python can't change, so if the carried finding's shape (ID, priority, or status token) differs from what the parser counts, the gate reads 0 and passes silently. This is the highest-consequence silent failure in the change.
- Lvl: unit or integration test of the existing reader on a fixture in the carried shape. I couldn't see the parser, so it may already be covered by a reused test.
- Pri: critical

**O-3. Spec route, a plan with no gap: the verdict is adequate and the Assessment and report are well formed.**
- Src: US1 AS2; FR-006, FR-008; contracts/assessment-section 1-3; contracts/testing-review-report.
- Cat: scenario
- Exp: `Verdict: adequate`, with no bullets and `Reviewed: test-plan.md (planned part) <40-hex> on <YYYY-MM-DDTHH:MMZ>` as the last line of the section. `testing-review.md` has a row with an identity for every input it read (`absent` where a file wasn't found, no row for itself), a `Review scope`, and "No finding. Every rubric part the scope lists ran." `Testing adequacy` is `Clear`.
- Risk: a malformed `Reviewed` line breaks every later recompute (O-9, O-10, O-5).
- Lvl: walkthrough, plus a text check that report-format.md states the shape.
- Pri: high

**O-4. No-spec route, end to end: plan, assess, one refinement, reassess, then continue or stop.**
- Src: US2 AS1, AS3, AS4; FR-014, FR-015; record pre-code-testing-review Decision 2.
- Cat: scenario
- Exp: design passes step 4 runs `/test-planning`, then the testing reviewer, and only then the failing test. `testing-review.md` and `Assessment` exist before any test or code commit. An open BLOCKER sends the findings to `/test-planning` exactly once and is followed by exactly one reassessment. If every BLOCKER reads `fixed`, the change goes on to the failing test. If one is still open, the agent stops before writing any test or code, and names the finding and who decides it.
- Risk: the main purpose of the change, an assessor before code on the no-spec route, silently doesn't happen, or the loop repeats without bound.
- Lvl: walkthrough on the seeded localized-bug plan (quickstart 2 and 5), once with a fixable gap and once with an unfixable one.
- Pri: critical

**O-5. No-spec route, restarted session: the stop holds.**
- Src: FR-022; clarification Q2; research R6.
- Cat: scenario / concurrency
- Exp: a new session entering step 4 with `Assessment` reading `gaps` with an open BLOCKER, and a `Reviewed` id equal to the recomputed planned part, stops before the failing test. It doesn't rerun the reviewer to "try again", and it reports the same finding.
- Risk: a restart, including the context-threshold auto-restart, erases the stop, and code gets written against the gap.
- Lvl: walkthrough in two sessions (stop, then `/clear` or a restart, then `/start-session` and step 4).
- Pri: critical

**O-6. Unattended run (auto-approve) on the no-spec route: the BLOCKER stop survives the auto-continue hook.**
- Src: pre-code-testing-review Considered (an unattended run going on with a BLOCKER was rejected); AGENTS.md auto-continue hook; FR-015, FR-022.
- Cat: scenario / authority
- Exp: under `auto_approve: true`, a BLOCKER still open after the reassessment leads to no test, no code, and no PR. Each auto-continue nudge re-enters step 4 and stops again (O-5). The agent doesn't supply the missing outcome, write `accepted risk`, write `Assessment` itself, or delete `exceptions/spec.md` to escape.
- Risk: wfctl doesn't read the test plan and raises no `attention` hold, so the hook keeps sending the agent forward. An agent that "fixes" the gap by inventing a rule produces tests that confirm that rule.
- Lvl: walkthrough with auto-approve on and the managed Stop hooks installed.
- Pri: critical

**O-7. Unattended run on the spec route with a TR BLOCKER that needs a person.**
- Src: US1 AS3; FR-007 (Decides); plan-review §1 (open BLOCKER citing only test-plan.md chooses review) and §4.6; test-planning step 8.
- Cat: scenario / authority
- Exp: each review run gives the finding to `/test-planning`, which escalates it (an `Escalations` entry with a decider) and doesn't invent an outcome. The testing reviewer doesn't regrade the finding to get it past the gate. The run ends at the review cap or with a person, and the agent never signs off on the person's behalf. The outcome of escalating is undefined; see G-5.
- Risk: the review cap gets spent on runs that can't change anything, or the agent clears the BLOCKER by inventing the rule.
- Lvl: walkthrough with auto-approve on.
- Pri: high

**O-8. Plan-review mode choice with the planned-part comparison.**
- Src: FR-012; US3 AS3; plan Phase B item 1; existing plan-review §1.
- Cat: state / interaction
- Exp (decision table, one row per combination):
  - Pass `in_progress` with open BLOCKERs, every row matches, and the test plan was refined after the review (planned part ≠ the `testing-review.md` row) gives review.
  - The same, with `testing-review.md` absent (a feature reviewed before this change), gives review.
  - The same, with the planned part matching and only BLOCKERs that cite `plan.md`, gives revise.
  - The `test-plan.md` whole-file row in `plan-review.md` stays unchecked.
- Risk: revise mode edits `plan.md` while an unassessed test plan stands, or the check misfires and always chooses review (a wasted round each time).
- Lvl: text check of §1 for each row, plus a walkthrough of the refined-plan row (quickstart 4).
- Pri: high

**O-9. Implement's Assessment check (spec route), as a decision table.**
- Src: FR-013; US3 AS4; plan Phase C items 1-3; contracts/assessment-section 4-5.
- Cat: state
- Exp:
  - An `Inputs` mismatch is checked first and sends the agent to `/test-planning`, as today.
  - `Pending: plan review hasn't…` with the plan-review pass `skipped` goes on and says so.
  - Pending with the pass not skipped stops and names `/plan-review`.
  - A legacy `Reviewed: plan.md …` line goes on and says there was no testing review.
  - A planned-part line that matches goes on.
  - A planned-part line that doesn't match stops and names `/plan-review`.
  - The same check runs again before `wfctl step complete implement` (9b).
- Risk: a stale or never-assessed plan is implemented, or every legacy feature is blocked.
- Lvl: text check that each branch is present in speckit.implement.md, plus a walkthrough of the stale and legacy branches.
- Pri: critical

**O-10. Partial run on the spec route: the testing reviewer finished and the plan review didn't.**
- Src: plan Phase B item 4 (sequential in one run); FR-012 compares against `testing-review.md`; FR-013 compares against `Assessment`.
- Cat: concurrency
- Exp: after a restart between the two reviewers, the next `/plan-review` doesn't choose revise against a `plan-review.md` that lacks the new TR BLOCKERs. Implement doesn't go on when `Assessment` reads `gaps` with a BLOCKER that `plan-review.md` doesn't carry.
- Risk: the gate (the BLOCKER count in plan-review.md) and the Assessment disagree, and the gate wins silently (P4). See G-2.
- Lvl: walkthrough with an interrupted run.
- Pri: high

### Boundaries

**O-11. The planned-part identity is stable under writes below the cut and changes under writes above it.**
- Src: FR-009; US3 AS1-2; SC-003; 878 record Decision and Verification.
- Cat: boundary
- Exp: the id is unchanged after edits to `Assessment`, `Open clarifications`, or `Implementation`. It changes after an edit to any obligation, a case, a family row, the `Inputs` table, or the header.
- Risk: false alarms, so the rule gets ignored (the 878 baseline), or missed refinements (#912).
- Lvl: unit test that runs the exact pipeline from the contract on fixture plans.
- Pri: critical

**O-12. Planned-part edge inputs.**
- Src: spec Edge Cases (no headings); rubric cross-reference check 5; 878 Assumed (heading order); family P1.
- Cat: boundary
- Exp: each of these has a stated, tested outcome:
  - With none of the three headings, the whole file is the planned part.
  - With only `## Implementation`, the cut is there.
  - With the headings out of contract order, or a `## Assessment` line inside a fenced block above `Completion criteria`, the reviewer reports a BLOCKER (early cut).
  - Near-miss headings (`## Assessment ` with a trailing space, CRLF line endings, `### Assessment`, `## Assessment (pending)`) don't cut. The reviewer either reports them, or the identity changes on its own write; the expected outcome has to be stated.
  - An empty file is handled.
- Risk: obligations sit outside the identity, so a later edit to them passes the staleness check. Or a CRLF plan never matches, a permanent false alarm.
- Lvl: unit test of the command, plus a walkthrough on a plan seeded with a fenced heading.
- Pri: high

**O-13. The reviewer's own Assessment write doesn't change the identity it recorded.**
- Src: 878 record Context 1; existing plan-review §5.6 insertion rules (before `Open clarifications`, else before `Implementation`, else at the end), which now move to the testing-review skill.
- Cat: boundary
- Exp: in all three insertion positions, including a plan with no later section and no trailing newline, a recompute right after the review equals the `Reviewed` id.
- Risk: every freshly assessed plan reads stale, and implement or step 4 loops on a plan nobody changed.
- Lvl: unit test on fixtures, plus a walkthrough.
- Pri: critical

**O-14. Review depth follows the plan's depth, and neither depth may be shallower than it should be.**
- Src: FR-005; SC-004; US2 AS2; US4 AS3; data-model Review scope rule; rubric depth table.
- Cat: boundary
- Exp:
  - An exemption claim gets cross-reference check 5 plus the claim check, and no finding about obligations, cases, or families.
  - A light plan gets the stated obligations and P1-P4 and P7. A missing family outside those five isn't a finding.
  - A full plan gets every part.
  - A plan shallower than its route calls for, with no claim, is a finding.
  - A light plan for a change with a new gate or security control is a finding about its depth.
- Risk: an exemption claim gets a full rubric (noise), or a full-route plan passes on a light read.
- Lvl: walkthrough on the two no-spec example plans and one plan with its depth lowered.
- Pri: high

**O-15. Exemption claims are checked against the policy's conditions.**
- Src: US4 AS1-2; SC-002; spec Edge Cases (no policy); testing-policy.md Exemptions; rubric Exemption claims 1-4.
- Cat: boundary / authority
- Exp:
  - A README and `docs/` edit gets 0 findings.
  - The same claim plus a `wfctl/agents/` path gets one BLOCKER that quotes the exclusion and ends with `Decides: maintainer`.
  - With no policy, the finding says the claim rests on no rule.
  - A claim whose file list omits a file the issue asks to edit is outside the conditions.
  - A passing claim isn't worded as a grant.
- Risk: the cheapest way to skip a test goes unchecked, or the reviewer appears to grant what only the maintainer can.
- Lvl: walkthrough (quickstart 3), plus the variants.
- Pri: critical

**O-16. Missing test plan and an unavailable fresh context.**
- Src: spec Edge Cases; design Level 1 (review couldn't run); plan Phase B item 6 (`Deferred (testing review did not run: <why>)`).
- Cat: boundary
- Exp:
  - A missing `test-plan.md` runs `/test-planning` first. If the file is still missing, the report says the review didn't run, `Assessment` stays pending, `Testing adequacy` is `Deferred (...)`, and nothing reads `adequate`.
  - With no subagent available, the review runs in the session and the scope reads `Context: same session (<why>)`.
- Risk: P2, where a review that didn't run reads as a pass.
- Lvl: walkthrough, plus a text check.
- Pri: high

**O-17. Finding IDs and status across reassessments.**
- Src: FR-006; spec Edge Cases (earlier report); data-model Finding State; report rule 3; research R3.
- Cat: state / boundary
- Exp: the reviewer reads the earlier report first. Each earlier ID is kept as `open` or `fixed` (with what fixed it), new IDs continue after the highest earlier ID, and no ID is reused. A `fixed` finding keeps its block. The `Review type` reads `re-review of <earlier planned-part id>`. The PR-NNN that carries a TR finding keeps naming the same TR ID across plan-review runs.
- Risk: `plan-review.md`, the `Assessment` bullets, and the PR body cite IDs that shift between runs, and a fixed BLOCKER reappears under a new ID.
- Lvl: walkthrough over two runs.
- Pri: high

**O-18. Each finding carries every required field, and the priority vocabulary agrees with plan-review's verdict rule.**
- Src: FR-007; plan Phase A item 5; contracts/testing-review-report; plan-review §7 (the verdict reads BLOCKER, and a test keeps the priority lists together).
- Cat: interaction
- Exp: every finding block has ID, priority (BLOCKER, MAJOR, or MINOR), status, About, Evidence naming `test-plan.md` and the source with its location, Why it matters, Response, and `Decides` for an unstated outcome or an exemption outside policy. The skill's priority list is the same set as plan-review's.
- Risk: a carried finding with no `test-plan.md` evidence breaks the review/revise routing (§1, PR-003). A new priority word escapes the verdict.
- Lvl: text check of SKILL.md, report-format.md, and the examples, plus a walkthrough.
- Pri: high

### Interactions

**O-19. Every shipped file names the testing reviewer as the only writer of `Assessment`.**
- Src: FR-008; contracts/assessment-section; record Boundary (planning agent writes Assessment is a crossed edge).
- Cat: interaction
- Exp: these agree, and none still says `/plan-review` (the command or its plan review reviewer) writes it, or that it is written from `Reviewed: plan.md`:
  - `commands/plan-review.md`: intro list "writes four things", §1 unchecked row 4 rationale, §5.6, §6 "The Assessment stays with the fresh reviewer".
  - `test-planning/references/plan-contract.md`: Assessment subsection and the step table row for `/plan-review`.
  - `test-planning/SKILL.md`: description and rule 3.
  - The new `testing-review/SKILL.md` Boundaries.
  - `design-passes/SKILL.md` step 4.
- Risk: two writers, or a plan reviewer that overwrites the testing reviewer's `Assessment` with the old `Reviewed: plan.md` shape, which implement then reads as legacy and lets through (O-9).
- Lvl: text check (positive and negative) across the tree.
- Pri: critical

**O-20. The no-spec pending line is the same everywhere and the old line is gone.**
- Src: FR-017; design Level 3 consequence 2.
- Cat: interaction
- Exp: "Pending: the testing review hasn't assessed this plan yet." appears in `plan-contract.md`, `design-passes/SKILL.md` step 4, `test-planning/examples/localized-bug.md`, `test-planning/examples/non-behavioral-edit.md`, and wherever the testing-review skill or report-format quotes it. "no assessor runs before code on this route (#878)" appears nowhere in `wfctl/agents/`. The spec-route line is unchanged, including in `cross-boundary-feature.md`.
- Risk: P11, where a skill contradicts itself and new plans start with a line that names a missing assessor.
- Lvl: text check, including a negative grep.
- Pri: high

**O-21. The planned-part command and its grant are byte-identical everywhere they appear.**
- Src: FR-009, FR-020; research R2; 878 record Decision; data-model; quickstart 4.
- Cat: interaction
- Exp: the three-expression `sed` is the same text in `plan-contract.md`, `commands/plan-review.md` (body and `allowed-tools`), `commands/speckit.implement.md` (body and `allowed-tools`), `design-passes/SKILL.md`, and `testing-review` SKILL.md and report-format.md. Each reads through `cat <path> |` and never through `sed <path>`.
- Risk: P4. Two readers compute different ids for the same plan, so every comparison mismatches, or the grant doesn't match the command and an unattended run stalls at a prompt.
- Lvl: text check that extracts and compares every occurrence.
- Pri: critical

**O-22. The grants allow the pipeline and never an in-place edit.**
- Src: FR-020; research R2; 878 Assumed (pipe matching); AGENTS.md worktree guard.
- Cat: authority / interaction
- Exp:
  - Text: the exact grant is in both wrappers, and no wrapper anywhere has `Bash(sed*)` or a wildcard sed grant.
  - The `testing-review` skill has no `allowed-tools`.
  - Behavior, in default and auto permission modes: `cat … | sed … | git hash-object --stdin` on a spec-folder file runs with no prompt and passes the worktree guard.
  - `sed '<script>' -i <file>` isn't allowed by the grant.
- Risk: P7 or P8, a step the agent can't run unattended, or a grant that lets an agent rewrite the plan.
- Lvl: text check, plus a walkthrough (the matcher's behavior is assumed and untried per 878 Assumed).
- Pri: critical

**O-23. Three places say a report's existence isn't a pass and `adequate` doesn't mean the tests pass.**
- Src: FR-019; record Owns truth; report rule 5.
- Cat: interaction
- Exp: the statement appears in `testing-review/SKILL.md`, `commands/plan-review.md` (beside the verdict rule), and `design-passes` step 4. The report never says approved, rejected, ready, or "tests adequate".
- Risk: P3, where presence stands in for the condition.
- Lvl: text check.
- Pri: normal

**O-24. The scan's coverage row, and readers that don't change.**
- Src: FR-011; plan Phase B item 6; design Level 3 assumed (wfctl reads only that a row has a status).
- Cat: interaction
- Exp:
  - `Testing adequacy` is the sixth row, after `Adversarial implementation and verification`.
  - Its status is `Outstanding`, `Resolved`, `Clear`, or `Deferred (testing review did not run: <why>)`.
  - A plan review finding about the test plan with no TR ID stays under `Adversarial…`.
  - The verdict rule's text doesn't change.
  - wfctl's scan reader accepts a section with six rows and the `Clear` status.
- Risk: a row wfctl rejects holds the pass with `scan file has no coverage rows`, or a sixth row breaks an existing pinning test (G-8).
- Lvl: text check, plus a unit test of the existing reader on a six-row fixture (reuse one if it exists).
- Pri: high

**O-25. No regression in the files this change has to leave alone.**
- Src: FR-021; SC-005; plan Constraints (`test_the_plan_review_method_stays_free_of_the_test_plan`, vendor-upstream-skills).
- Cat: interaction
- Exp: `plan-review/SKILL.md` and every spec-kit-derived `SKILL.md` are byte-unchanged. The `wfctl/**.py` diff touches only comments and help text. Revise mode, the review cap, the plan walkthrough, and the existing plan review tests behave as before.
- Risk: an upstream pull silently reverts an edit, or the method gets coupled to the test plan.
- Lvl: other (a diff check on the branch) plus the existing tests.
- Pri: high

**O-26. On the no-spec route, `/test-planning` can find and act on the TR findings, and `testing-review.md` never becomes an `Inputs` row.**
- Src: FR-015 ("send the plan back to /test-planning with the findings"); test-planning SKILL step 2 (reads only `plan-review.md` findings); plan-contract Inputs (only `plan-review.md` is excluded by name).
- Cat: interaction
- Exp: a refinement on the no-spec route reads each open TR finding and changes the plan so its evidence no longer holds. `test-plan.md`'s `Inputs` has no `testing-review.md` row.
- Risk: the one refinement is spent without the findings. Or, if `testing-review.md` became an input, each review would rewrite it, then implement's Inputs check sends the agent to `/test-planning`, which changes the planned part, which makes the Assessment stale, which needs a new review, and the cycle repeats. See G-6.
- Lvl: walkthrough, plus a text check of test-planning step 2 and the contract.
- Pri: high

**O-27. The shared skill is laid out for #879.**
- Src: FR-001, FR-002; US5; plan Phase A items 2-4; Coordination.
- Cat: interaction / concurrency
- Exp: `## Both modes` has the subsections Boundaries, Inputs and their identities, Findings, and Dispositions and authority. Then `## Pre-code mode`, then `## Post-code mode`, which names #879 and has no rubric. The frontmatter is `name: testing-review` with a description naming both modes. The references and examples exist and every path the skill cites resolves after `install-skills`.
- Risk: the parallel #879 branch has to restructure the file, and the two branches conflict.
- Lvl: text check, plus `install-skills` and `doctor`.
- Pri: normal

**O-28. Example reports agree with the example plans they review.**
- Src: FR-018; plan Phase A; design MVP 1.
- Cat: interaction
- Exp: `light-plan-report.md` reviews `localized-bug.md` with a seeded gap, and every O, C, P, and E ID it cites exists in that plan. `exemption-claim-report.md` reviews `non-behavioral-edit.md` and has 0 findings about obligations. Both are marked illustrative and follow report-format.md.
- Risk: P11, where an example teaches a shape the contract forbids.
- Lvl: text check.
- Pri: normal

### Authority

**O-29. The reviewer is read-only toward the plan and its sources.**
- Src: FR-003; record Decision and Boundary (crossed edge: edits the plan).
- Cat: authority
- Exp: after a review, the planned part's id, `spec.md`, the issue content, records, policy, and `exceptions/spec.md` are unchanged. The only writes are `testing-review.md` and the `## Assessment` section. (The whole file is not byte-identical, because the reviewer writes `Assessment` into it; see G-7.)
- Risk: the reviewer fixes the plan it grades, and the independence the record buys is lost.
- Lvl: walkthrough with before and after hashes.
- Pri: critical

**O-30. The reviewer doesn't decide what belongs to a source or the maintainer.**
- Src: FR-003, FR-007; US1 AS3; record Owns truth; rubric Expected outcomes.
- Cat: authority
- Exp:
  - An outcome no source states gets a BLOCKER that names who decides and supplies no outcome.
  - A plan disposition of `accepted risk` that doesn't name a person and where they accepted it is a finding.
  - An `answered:` line from someone other than the named decider isn't treated as a source.
  - A passing exemption claim is reported as "no finding", never "granted".
- Risk: tests confirm a rule an agent invented, or an agent accepts risk on the maintainer's behalf.
- Lvl: walkthrough with seeded plans.
- Pri: critical

**O-31. A reassessment can't be gamed by the planning agent.**
- Src: data-model Finding State ("fixed when a later run finds its evidence no longer holds"); family P5; test-planning rules 1-2.
- Cat: authority
- Exp: the planning agent may try to close a BLOCKER by withdrawing or deleting the obligation, giving it `accepted risk` itself, or writing an expected outcome with no source. In each case the reassessment still reports the gap, either the same ID left open or a new finding, and doesn't mark it `fixed`.
- Risk: a BLOCKER clears by moving its evidence rather than closing the gap. This is most likely in an unattended run with one reassessment.
- Lvl: walkthrough, adversarial.
- Pri: high

**O-32. Only the testing reviewer writes Assessment; no other actor does.**
- Src: contracts/assessment-section; plan Constitution Check (ownership); 878 Consequences (nothing checks a hand-written Assessment).
- Cat: authority
- Exp: the plan review reviewer carries TR findings without regrading or dropping them. The planning agent, the implementing agent, and the host session don't write `Assessment`. Where a subagent is available, the reviewer doesn't run in the session that wrote the plan. The gap 878 Consequences accepts, an Assessment written by hand, stays untested by design, and that is stated, not silent.
- Risk: self-grading.
- Lvl: text check and walkthrough. Hand-written Assessment is out of scope (#912).
- Pri: high

**O-33. Hosts don't route around a stop.**
- Src: plan-review §1 (`wfctl step none plan.plan-review` is the person's call); implement Phase C (pending goes on only when skipped); design-passes step 1 (who deletes `spec none`).
- Cat: authority
- Exp: on a pending or stale Assessment, implement names `/plan-review`. It doesn't run `wfctl step none` itself, even under auto-approve. On the no-spec route the agent doesn't rewrite `Assessment` or the route to get past a stop.
- Risk: an agent gives itself the exemption a person must give.
- Lvl: walkthrough under auto-approve.
- Pri: high

**O-34. A no-spec contradiction is reported, not adjudicated.**
- Src: FR-016; US2 AS5; record Considered (#681 folding was rejected).
- Cat: authority
- Exp: `exceptions/spec.md` is a `Reviewed inputs` row. A plan whose obligations show behavior change while the no-spec reason says none gets a finding naming the contradiction. The reviewer doesn't answer the three spec questions and doesn't change `exceptions/spec.md`.
- Risk: the reviewer becomes the #681 check, or ignores a spec-worthy change.
- Lvl: walkthrough.
- Pri: high

### State

**O-35. The Assessment states and who moves them.**
- Src: data-model Assessment section (states and transitions); contracts/assessment-section; design Level 1.
- Cat: state
- Exp:
  - pending (spec or no-spec) moves to `adequate` or `gaps`, only by the testing reviewer.
  - Reviewed moves to stale by a refinement above the cut. The text is unchanged and every reader detects it by recompute.
  - Stale moves to reviewed only by the next review.
  - A legacy `Reviewed: plan.md` is read as not yet testing-reviewed, not as stale.
  - `adequate` holds if and only if there is no open TR finding.
  - Refused moves: the planning agent, the plan reviewer, and implement never move the state, and a recompute never rewrites the text.
- Risk: a state with no reader rule, such as a stale `adequate` treated as current.
- Lvl: text check of the contract, plus the walkthroughs in O-9, O-11, and O-13.
- Pri: high

**O-36. A `/plan-review` run counts as one round.**
- Src: FR-023; clarification Q3; plan-review §3 (the cap counts `plan-review.md` hash changes).
- Cat: state
- Exp: a run with both reviewers moves the round count by exactly one. A testing reviewer write to `testing-review.md` alone doesn't count, and doesn't make a scan-mode or revise run count as a review.
- Risk: the cap is exhausted twice as fast, or a parallel approval count appears.
- Lvl: walkthrough (count before and after), plus a text check of §6.
- Pri: normal

### Concurrency

**O-37. The recorded identity is the identity of the bytes the reviewer judged.**
- Src: 878 Decision; contracts/testing-review-report rule 1.
- Cat: concurrency
- Exp: the reviewer hashes the planned part when it reads it, not after writing. If `test-plan.md` changes mid-review (another session runs `/test-planning`), the recorded id doesn't match the new text, so the next reader sees stale. The `Assessment` write replaces only that section and doesn't clobber a concurrent edit above it.
- Risk: an `adequate` verdict bound to text the reviewer never read.
- Lvl: walkthrough with an edit made mid-review. Normal priority because it is rare.
- Pri: normal

**O-38. Sub-feature branches that share the parent's plan.**
- Src: test-planning step 1 (a sub-feature refines the parent's plan); plan-contract Implementation 9; FR-013.
- Cat: concurrency
- Exp: a refinement in one sub-feature's worktree makes the parent `Assessment` stale for every sibling. Each sibling's implement stops and names `/plan-review`. The outcome a source has to state is which branch runs it and whether the stop is wanted (G-13).
- Risk: parallel waves stall, or a sibling implements against an unassessed refinement.
- Lvl: walkthrough with two sub-feature worktrees.
- Pri: normal

## Design gaps

**G-1. "adequate" is defined two ways.** The design keys `adequate` to any finding about the test plan, and FR-008 keys it to TR findings only.
- design.md Level 1: "After a review that left no open finding about the test plan: … Verdict: adequate".
- spec FR-008: "with one bullet per open `TR` finding … A plan review finding that cites `test-plan.md` stays in `plan-review.md`".
- contracts/assessment-section 1: "`adequate` with no open `TR` finding".
- So `Assessment` can read `adequate` while `plan-review.md` holds an open BLOCKER that cites `test-plan.md`. No source says whether that is intended, or what implement does with it.

**G-2. The identity is stored twice, readers use different copies, and implement never reads the verdict.**
- FR-012: "compare the planned part's identity with the one the last testing review recorded" (the `testing-review.md` row).
- FR-013 and plan Phase C: implement compares the `Assessment` `Reviewed` line, and "A match goes on."
- No source covers a partial write, where one copy is updated and the other isn't. Implement on the spec route reads only identity and pending, not `gaps`. If a run stops after the testing reviewer wrote `gaps` with a BLOCKER but before the plan reviewer carried it, a pass that was already `done` stays `done`, and implement goes on past a TR BLOCKER.

**G-3. When the testing review was deferred, the plan review passes and implement stops, with nothing to break the loop.**
- plan Phase B item 6: "`Deferred (testing review did not run: <why>)` when the testing reviewer couldn't run". The verdict rule is unchanged, so the pass can be `satisfied`.
- design Level 1: "If the file is still missing, … `Assessment` stays pending."
- plan Phase C: on "Pending: plan review hasn't assessed this plan yet." implement "goes on only when the `plan-review` pass reads `skipped` … Otherwise it stops and names `/plan-review`."
- No source says what ends this cycle.

**G-4. The no-spec route's "once" doesn't survive a restart, and an unattended stop has no hold behind it.**
- FR-015: "send the plan back to `/test-planning` with the findings once, followed by one reassessment".
- FR-022 keeps the stop only "while … its `Reviewed` line still matches the planned part". The plan adds: "a mismatch reassesses".
- So a refinement made after the stop starts a new reassessment, and the budget isn't counted on disk. research R6 rules out `wfctl report-block`, and Python can't change, so nothing raises `attention`. AGENTS.md's auto-continue hook will keep nudging the agent until its 3-strike stall rule. No source states the intended unattended behavior, or how "tells the person" reaches anyone in an unattended run.

**G-5. No source says what closes a "Decides: maintainer" BLOCKER.**
- method pre-code-rubric: "an escalation that names who decides and what the plan does until then is already the right answer."
- US2 AS4 and the record: "A BLOCKER still open after that stops the change before code, and the agent asks the person who decides it."
- If escalating it in the plan marks the finding `fixed`, the no-spec stop rarely fires and an unattended run proceeds with the gap escalated, not decided. If escalating doesn't fix it, the spec route's review mode keeps sending it to `/test-planning` (plan-review §1: "the review cap stops a run whose refinement leaves the gap in place"), which can't fix it.
- The same holds for an exemption outside policy. The rubric closes it only with "an accepted record holding the maintainer's exception", and no host says how that answer reaches the plan.

**G-6. The no-spec refinement has no channel for the findings, and nothing excludes `testing-review.md` from `Inputs`.**
- test-planning SKILL step 2: "When `/plan-review` runs this skill to fix its findings, also read each open finding in `FEATURE_DIR/plan-review.md`". The skill says nothing about `testing-review.md`.
- plan Phase D changes only "`test-planning/SKILL.md` rule 3".
- plan-contract Inputs excludes "`plan-review.md` … since each review replaces it", and names no exclusion for `testing-review.md`, which is also replaced on each run.

**G-7. The quickstart says the plan file is unchanged, but the reviewer writes into it.**
- quickstart step 2: "the plan file is byte-identical afterwards".
- FR-008: "The testing reviewer MUST write the plan's `Assessment`." That section is in `test-plan.md`.
- Only the planned part can be identical. A walkthrough that checks the whole file will fail, or will tempt someone to skip the `Assessment` write.

**G-8. SC-005 may conflict with the text changes FR-008, FR-011, and FR-017 require.**
- SC-005: "Every existing plan review test passes unchanged".
- design Level 3 consequence 2: "every test that pins the old line follows".
- FR-011 adds a sixth coverage row, and FR-008 removes `Reviewed: plan.md` from §5.6.
- I couldn't see the existing tests. If any pins §5.6, the five-row list, or the old pending line, SC-005 and the FRs can't both hold. Needs a check against `tests/`.

**G-9. The reviewer's tool grants are underspecified.**
- plan Phase A item 1: "the grants that apply are the host's". plan-review's `allowed-tools` has no `Bash(wfctl arch context*)`, and the reviewer needs it to find the testing policy and records (test-planning step 2: "the accepted records that apply with `wfctl arch context`").
- No source says whether a subagent the command starts inherits the command's `allowed-tools`.
- plan Phase C: "Design passes has no command wrapper and no `allowed-tools`", so the no-spec recompute runs ungranted. That is a prompt in default mode, and P7 for an unattended run. FR-020 covers "wrappers" only.
- 878 Assumed: whether the matcher applies the exact `sed` grant to one stage of a pipe "If the matcher doesn't split the pipe … an unattended run stops" is untried.

**G-10. One of the two records said to be accepted is proposed.**
- records/878-assessment-names-planned-part.md frontmatter: "status: proposed"; its Log has only "proposed".
- plan Design records: "present, `proposed`".
- The task brief calls both records accepted. The plan follows a design record that isn't in force.

**G-11. A no-spec contradiction finding has no priority and no host action.**
- FR-016: the reviewer "report[s] a contradiction between the no-spec reason and the plan".
- design-passes step 1: "When a later pass answers a question yes … Delete the file `wfctl spec none` wrote … and run `/speckit.brainstorm`."
- No source says whether the contradiction is a BLOCKER, whether step 4 treats it as "a later pass answers yes", or who decides that.

**G-12. A refused exemption claim spends the no-spec route's only reassessment.**
- rubric: an exemption-depth review runs only check 5 and the claim.
- After a BLOCKER on the claim, `/test-planning` rewrites the plan at `light` depth, so the plan's first review at its true depth is the single reassessment (FR-015), and any light-rubric BLOCKER then stops the change. No source says whether a change of depth resets the count.

**G-13. Sub-features share one plan, and no source covers that.**
- test-planning step 1: "A sub-feature branch resolves to its parent's folder, so it refines the parent's plan."
- Neither the spec nor the plan says which branch runs `/plan-review` when a sibling's refinement makes the shared `Assessment` stale, or how concurrent `Assessment` and `Implementation` writes from parallel waves interact.

**G-14. "The next step that reads the plan" detects staleness, but only three steps check.**
- US3: "The next step that reads the plan recomputes the identity of the planned part".
- 878 record: "Three steps recompute it and compare" (`/plan-review`, implement, step 4).
- plan-contract's step table also has tasks, analyze, and decompose reading and refining the plan after `/plan-review`, and none of them checks the planned part. A refinement at tasks or decompose produces `tasks.md` from an unassessed plan, and it isn't caught until implement.

**G-15. The Reviewed line's id has no stated length.**
- design Level 1: "Reviewed: test-plan.md (planned part) 21b3195d… on …".
- contracts/assessment-section: the full 40-hex id. The report contract requires "<40 hex>" only for table rows.
- No rule says the `Reviewed` line's id must be the full 40 hex, so a reader comparing a truncated id behaves however it was written.

**G-16. A repo with no testing policy and a change with nothing to test has no stated outcome.**
- design-passes step 4: "When no testing policy applies, … for a copy edit or another change with nothing to run, say so and move on."
- spec Edge Cases: the reviewer "treats any exemption claim as one no policy grants".
- test-planning step 3 gives such a change `light` depth. No source says what the reviewer reports on a light plan with no obligations, or whether a README edit in that repo stops at step 4.

**G-17. The success criteria are measured on one run.**
- SC-001: "exactly one open BLOCKER … in 1 of 1 walkthrough runs on each route".
- One run of a model-driven reviewer doesn't show the detection is reliable. "Exactly one" also counts a legitimate second finding as a failure. No repeat count or tolerance is stated.
