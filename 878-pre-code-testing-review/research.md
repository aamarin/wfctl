# Research: Pre-code testing review

## R1. Where the spec route runs the testing reviewer

- Decision: `/plan-review` §6 starts the testing reviewer first, then the plan
  review reviewer with `testing-review.md` as an input it carries.
- Rationale: the method's synthesis rules (`plan-review/SKILL.md` §7) already
  merge findings from more than one reviewer without regrading them, so the
  method's `SKILL.md` needs no edit and stays free of the test plan.
- Alternatives considered: running both reviewers in parallel and merging in the
  command session, which puts the merge in the session that may have written the
  plan; a lens inside the method, which the no-spec route can't host.

## R2. The grant for the planned part command

- Decision: grant the exact command
  `Bash(sed -e '/^## Assessment$/,$d' -e '/^## Open clarifications$/,$d' -e '/^## Implementation$/,$d')`
  in each wrapper that runs it, with no wildcard.
- Rationale: a wildcard after the script would allow `sed '<script>' -i <file>`,
  since GNU sed reads options after the script. The exact form allows only the
  stdin filter. The three expressions carry no parentheses.
- Alternatives considered: `Bash(sed *)`, which allows in-place edits;
  `head -n` with a line number from `grep -n`, which needs a subshell and an
  off-by-one rule; a wfctl verb, which FR-021 rules out and #912 owns.

## R3. Re-review on the testing report

- Decision: every run reviews the whole plan, reads the earlier
  `testing-review.md` first, and carries its IDs forward.
- Rationale: a test plan is short beside `plan.md`, and a plan copy for diffing
  adds a file whose only use the planned part identity already covers.
- Alternatives considered: a `testing-review.test-plan.md` copy and a diff, as
  `/plan-review` does for `plan.md`.

## R4. No slash command

- Decision: no `commands/testing-review.md`.
- Rationale: both hosts run the skill by path, and a pre-code review outside a
  host would write an `Assessment` no gate reads. `test-planning` has a command
  because a person runs it to refine a plan.
- Alternatives considered: a command a person could run on any plan. Left for
  #879 to decide, since the post-code mode runs in the review panel.

## R5. The `Reviewed` line on each route

- Decision: `Reviewed: test-plan.md (planned part) <id> on <timestamp>` on both
  routes, as the section's last line. The testing reviewer writes it.
- Rationale: both records state this shape and this writer
  (`pre-code-testing-review.md`, `878-assessment-names-planned-part.md`), and
  plan review PR-001 found the first plan departing from them. The report path
  is fixed beside the plan, so a `Report` line adds nothing.
- Alternatives considered: adding `plan.md`'s identity on the spec route, which
  would tie the assessment to a plan review the testing reviewer didn't run.

## R6. The no-spec stop

- Decision: the agent stops before the failing test and tells the person which
  finding is open and who decides it. The plan's `Assessment` keeps the BLOCKER,
  and step 4 reads it on re-entry.
- Rationale: clarify Q2. `wfctl report-block` records refused outward actions,
  which a plan finding isn't.
- Alternatives considered: listing the finding in the PR body and going on,
  rejected in `pre-code-testing-review.md`.
