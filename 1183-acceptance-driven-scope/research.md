# Research: Acceptance-driven scope

## R1. Where the session notice gets the issue text

- Decision: the session report reads the `content` verb once, in the same pool as its three tracker reads, and only when `agreed-scope.md` exists.
- Rationale: the report reads `view`, which prints labels and a comment count that change while the text doesn't (`wfctl/tracker/_tracker.py`, the comment above `content`). design.md assumed the existing read was enough, and it isn't. A read in the pool doesn't add to the report's 15-second bound.
- Alternatives considered: cutting the body out of the `view` text. We didn't choose this because the cut depends on one backend's output.

## R2. Which bytes are saved and hashed

- Decision: save what `tracker.run_verb(repo_root, "verbs", "content", …)` returns, encoded as UTF-8, and hash those bytes with the blob id `_plan_review.identity` computes.
- Rationale: `run_verb` already turns `\r\n` into `\n`, and so does `wfctl issue content`, so the two give the same id. An edit that changes only line endings isn't an edit worth judging. `cat agreed-scope.md | git hash-object --stdin` prints that id too, which is how the test plan's `Inputs` are checked. `read_text` strips trailing newlines, so it isn't used.
- Alternatives considered: normalizing whitespace before the hash. We didn't choose this because an edit to code or a list in the issue can be whitespace only, and the agent should judge it.

## R3. Which issue a branch compares with

- Decision: take the issue key from the name of the spec folder `core.feature_dir` returns, not from the branch.
- Rationale: a sub-feature branch falls back to its parent's folder. Its own key would compare the parent's scope with the sub-issue's text.
- Alternatives considered: one saved scope for each sub-issue. We didn't choose this because they share one spec and one test plan.

## R4. Where the code goes

- Decision: one module, `wfctl/evidence/_scope.py`, exported from `wfctl.evidence`. Its top level imports only the standard library, and leaves `difflib` to the function that uses it.
- Rationale: the Context Map already lets session continuity import evidence, so no new arrow or baseline line is needed. `_pre_open` imports the module at its top level to build `CHECKS`, and the worktree guard loads `_pre_open` before every shell command.
- Alternatives considered: a flat `wfctl/_scope.py`. We didn't choose this because it needs a new baseline line, which waits for the maintainer.

## R5. A branch with nothing to compare

- Decision: a branch with no issue and a repository with no tracker both report `not-applicable`, and pre-open reports no problem. A tracker that can't print an issue's text reports `unknown`.
- Rationale: without this, every PR in a repository with no tracker would wait for a person at pre-open.
- Alternatives considered: `unknown` for all three. We didn't choose this because the person would have nothing to do.

## R6. Listing editorial edits in the PR body

- Decision: `wfctl check-body` reports each editorial reason the body leaves out, the same way it reports a design exception's reason.
- Rationale: `a-rule-is-expressed-as-a-check` asks for a check when a violation shows in an artifact the work already produces, and a missing reason shows in the body.
- Alternatives considered: checking each criterion too. We didn't choose this because issues have no fixed format to read criteria from, so the agent reports them.

## R7. Correcting a hand-edited scope

- Decision: when `agreed-scope.md` doesn't match the newest `agreed` or `amended` row, the check reports `unknown` and names the file. Only `amended` clears it.
- Rationale: wfctl can't tell which text the maintainer agreed to, so the maintainer decides.
- Alternatives considered: restoring the file from the live issue. We didn't choose this because the issue may have changed too.

## R8. Noticing an edit before a step this change can't edit

- Decision: `wfctl resume` reads the scope state and prints an unsettled change. One line in `speckit-orchestrate` step 3 has the agent settle it before the next command starts. `resume` still exits 0 and records the step.
- Rationale: `speckit-orchestrate` runs `wfctl resume` before every pipeline step, so this covers `/plan-review`, `/speckit.tasks`, `/speckit.decompose`, and the review panel. FR-023 leaves those files alone because #1182 and #1190 are editing them. The printed line isn't enough alone, since the skill's next steps start the command without reading it.
- Alternatives considered: adding the check to each of those files. We didn't choose this because it edits files two other branches hold. Exiting 1 was the other choice. We didn't choose it because the skill stops on it, so a typo fix would stop the run.
- After settling, the agent runs `wfctl scope check` and not `wfctl resume`, since `_stall.py` counts a `resume` that changes nothing, and three of them stop the run.
- Limit: an edit made while a step is running is noticed when that step ends.

## R9. A first recording on a branch that's already in progress

- Decision: if `test-plan.md` has a row for `agreed-scope.md`, or one for the issue whose id isn't the live one, `save` refuses unless it's given `--by`, `--where`, and `--reason`. A row for `agreed-scope.md` means a scope was saved before, so its record was lost, whatever the id.
- Rationale: that row is the only record left of the text the branch agreed to. An equal id shows that nothing changed since. With no test plan, no text was agreed to yet, so the first save takes today's.
- Alternatives considered: saving today's text with a warning. We didn't choose this because an added requirement would become agreed with nobody asked.

## R10. A requirement the maintainer kept out

- Decision: `agreed-scope.md` is exactly what the branch delivers, and wfctl keeps no list of what was left out. When the maintainer wants only part of an edit, they take the rest out of the issue before the amendment is recorded. `judged-scope.md` holds the last judged text, so a later typo fix shows only what's new.
- Rationale: every reader, including the testing reviewer whose skill this change can't edit, then needs one file. The `agreed-scope-kept-with-specs` record already says a declined edit names the issue that takes the rest. plan.md § Reassessment gives the argument.
- Alternatives considered: a list of kept-out requirements that each reader subtracts from the agreed text. We didn't choose this after trying two forms of it, since each one left a state where the list and the text disagreed.
- Cost: the maintainer sometimes has to edit the issue. The agent can make that edit with `wfctl issue edit` once they say what to remove.

## R11. Where the delivery-level check goes

**Decision**: the check is a step in `resolving-engineering-findings`, with its own reference file. wfctl gains no command or gate for it.

**Why**: `evidence/delivery-convergence.md` shows that the agent had the facts it needed on all five deliveries, and that no instruction had it look at them together. Every review step already loads this skill, so one edit reaches them all.

**Alternatives**:

1. Count defects that corrections caused in wfctl. We didn't choose this because whether a correction caused a defect is a judgment, and #1182's records don't have a field for it.
2. Widen the count for one rule to a whole component. We didn't choose this because #1181 and #1121 churned in their plans, where no commit carries a `Corrects` trailer.
3. Wait for #1147. Its whole-branch review is still useful, but it adds a review. Here, the agent reassesses before asking for one.

## R12. What the second retrospective pass adds

**Decision**: the new questions go in the two findings references R11 names, and the test-order demonstration goes in `implementing-the-plan.md`. wfctl gains no command, and nothing here counts corrections.

**Why**: `evidence/delivery-convergence.md` compares six decisions with what each agent did first. Four were missed because no text asked the question. The late-case rule already sends a test-order exception to the maintainer, but no skill names `wfctl fault run`, which removes a behavior and shows whether the test notices. #1190 already adds the count from #1182's records.

**Alternatives**:

1. Put the options a reviewer gives outside its findings into `/plan-review`'s revise mode. We didn't choose this because #1190 is editing that command, and the revise mode already loads the findings skill, which can tell the agent to read them.
2. Set a detection rate that counts as enough. We didn't choose this because the same rate can be harmless for one check and let an agent act without permission for another.
3. Ask the maintainer whenever the delivery's correction history is missing. We didn't choose this because a reassessment is safe without an answer, and it costs the maintainer nothing. The count for one rule keeps #1190's rule, which recovers the history or asks.
