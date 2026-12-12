# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | c3e1f7e6e3432ec1cb6923cfd5fc9e5dcb67ba8a | technical strategy |
| spec.md | 7cdfd23c54617bdf867f6a33c331a5dd6a8c1a16 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 05fd772fd208f04efc324e481b0837080b74a7f7 | design-record index |
| docs/architecture/agent-signs-off-at-round-cap.md | 592bc78812d148cd1c3fcdf1ef0b51e91880fca8 | design record (accepted, level 2) |
| docs/architecture/design/905-agent-sign-off-own-file.md | 79a4fe4ba1924428186755eca38813f020aed72d | design record (proposed, level 3) |
| research.md | 83c959e0b6d5e9be246909d54b0b7d2b3d3aa6ed | planning evidence |
| data-model.md | cc08b66874ed87497c0a6b2afebb409532c66912 | planning evidence |
| quickstart.md | 2694ae68902cc62f34bcc0e18e7db5b7b0446727 | planning evidence |
| contracts/cli.md | 93c362f309454951384115ea314a6c0689830a1d | interface contract |
| test-plan.md | ee6c210c83b255fa811a1140bcd686c7bd550fff | test plan |
| plan-review.plan.md | 12c84d1f3090848abfa0b906ec4679b129fed190 | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification (test plan read with this lens)
- Conditional lenses: security and reliability applied, since the change lets
  wfctl sign off without a person and so loosens the check that blocks a PR
  while a group has unreviewed commits
- Changed since the earlier report: `plan.md §Phases for tasks` (phases 2 to 10
  rewritten and one added). Inputs whose identity no longer matches, each
  re-read in full and the whole plan reviewed against it: `spec.md` (FR-003,
  FR-004 reworded; FR-017 to FR-021 and an edge case added), `research.md`
  (R3 pinned details, R3a, R3b, R4 rewritten, R4a, R4b),
  `contracts/cli.md` (ordered check table with rows 0, R, 5, 11; `review
  sign-off` and `review start` sections), `test-plan.md` (O5, O16, O24 to O28,
  C5b, C6b, C25 to C30), and
  `docs/architecture/design/905-agent-sign-off-own-file.md` (Decision 1 and 4).
  Unchanged: `design.md`, `data-model.md`, `quickstart.md`, the level-2 record;
  `data-model.md` and `quickstart.md` were re-read where the new contract rows
  refer to them (the `after` field, the repeat-run step)
- Existing code inspected: `wfctl/cli.py` (`review_sign_off_cmd`,
  `_unlisted_or_exit`, `_record_review_note`, `_send_review_notes`),
  `wfctl/_review_notes.py` (imports, `unlisted`), `wfctl/_review.py`
  (`trunk_rounds`)
- Reviewers: the four lenses above, run in sequence by one agent

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 2

No BLOCKER findings identified in this review. PR-001 to PR-007 and PR-009 are
fixed: the blocker check now reads every required group's last completed run,
`review sign-off` computes coverage without the agent's tip, a rerun repairs a
missing note, the `Severity:` rule follows the `security` group whatever its
skill, the command makes the unprotected-host check, the local command runs
CI's recount before writing, the recount's details are pinned, and `review
start`'s cap refusal names the agent's path. PR-008 stays open for one
remaining case, the `--help` text. PR-010 is new: the pinned recount takes its
group set from whichever caller asks, and `unlisted` asks with one group.

## Findings

### PR-001: The blocker check skips the last round of a group that owes nothing

- Priority: BLOCKER
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `spec.md §FR-003`: "no report in the latest completed round since the
    latest person's sign-off of any required group, owing or not, carries a
    blocker".
  - `contracts/cli.md` row 10, `research.md §R4` second paragraph.
  - `test-plan.md` O5, C5b: a `Severity: Medium` in security's last report
    when security reviewed the tip and owes nothing.
- Finding: The earlier plan read only owing groups' last rounds, which let an
  unfixed security finding through. Every required group's last completed run
  is now read.
- Why it matters: Restores the record's check 4 and I1.
- Suggested response: Fixed by the revised FR-003, contract row 10, and R4.
- Corroborated by: requirements and traceability, security and reliability

### PR-002: A person can't sign off on the tip the agent signed off on

- Priority: BLOCKER
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md §FR-017`; `research.md §R3a`: `coverage_from_state(...,
    agent=True)`, with `review sign-off` and its `--group` form passing
    `agent=False`.
  - `905-agent-sign-off-own-file.md §Decision` 1 now names `review sign-off`
    as the one exception.
  - `contracts/cli.md §wfctl review sign-off`; `test-plan.md` O16, C25.
  - `wfctl/cli.py` `review_sign_off_cmd`: `pending` comes from
    `coverage_from_state` and `unreviewed`, so with the agent's tip left out
    the commits under it are pending and the person's note is written.
- Finding: The earlier plan let the agent's tip make a person's sign-off on
  the same commit a no-op. The keyword closes that.
- Why it matters: Every "fails safe" path ends with this sign-off.
- Suggested response: Fixed by FR-017, R3a, and C25.
- Corroborated by: adversarial implementation, security and reliability

### PR-003: A failed note write after the agent's sign-off has no retry

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md §FR-018`; `research.md §R3b`: file first, then the note, then the
    send; a rerun on the same tip and same `after` writes only the note.
  - `contracts/cli.md` row R, placed before row 6.
  - `test-plan.md` O24, C26.
  - `wfctl/cli.py` `_send_review_notes`: a failed send points at `wfctl store
    reviews`, not at a rerun, so the repair row needs to cover only a failed
    note write.
- Finding: The rerun the failure line asks for now takes the repair row
  instead of hitting check 6.
- Why it matters: The run's own retry instruction now leads somewhere.
- Suggested response: Fixed by FR-018, R3b, row R, and C26.
- Corroborated by: adversarial implementation

### PR-004: The security rule is keyed to the skill, not the security group

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `spec.md §FR-004`: "the group named `security` or ... any group whose
    skill is `reviewing-security`".
  - `research.md §R4`; `test-plan.md` O5, C6b.
- Finding: The `Severity:` rule now applies to the `security` group whatever
  its skill.
- Why it matters: I1 no longer narrows for a supported configuration.
- Suggested response: Fixed by FR-004, R4, and C6b.
- Corroborated by: security and reliability

### PR-005: The plan leaves out the unprotected-host refusal `arch agent-accept` makes

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md §FR-019`; `research.md §R4a`; `contracts/cli.md` row 0;
    `plan.md §Phases for tasks` 5; `test-plan.md` O25, C27.
- Finding: The command now calls `_refuse_unprotected` first, as its sibling
  does.
- Why it matters: A worktree without the shipped `ask` rules can't have the
  agent grant itself the mode and then end its own review.
- Suggested response: Fixed by FR-019, R4a, row 0, and C27.
- Corroborated by: security and reliability

### PR-006: The local count and CI's recount can disagree in cases the spec doesn't list

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `spec.md §FR-020` and `§Edge Cases` third bullet.
  - `research.md §R3` pinned detail 4: one function,
    `agent_sign_off_counts`, answers CI and the local command.
  - `contracts/cli.md` row 11; `test-plan.md` O26, C28; `§Assumptions`.
- Finding: The local command now runs CI's recount over the local notes
  before writing, so rounds tallied on another branch and withheld notes are
  refused locally.
- Why it matters: SC-001 now holds for runs where every local check passes.
- Suggested response: Fixed by FR-020, R3 detail 4, row 11, and C28. PR-010
  is a narrower gap in the same recount.
- Corroborated by: adversarial implementation, verification

### PR-007: Recount and contract details an implementer has to pick

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md §R3` pinned details 1 to 3: where the cap comes from, which
    lines start a window, and that the owing set and first-group test run
    without any agent tip.
  - `contracts/cli.md` row 5: the nothing-owed exit sits after rows 0 to 4.
- Finding: All four details the earlier report named are pinned.
- Why it matters: Each had a wrong answer only a test written for it would
  catch.
- Suggested response: Fixed by R3 and the contract table.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-008: Test plan traceability gaps

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §FR-016`: "The `--help` text and the refusals MUST name `wfctl
    review sign-off`". `test-plan.md` O2 cites FR-016, and C2 asserts only that
    the refusal names it; no case reads `wfctl review agent-sign-off --help`.
  - The rest of the earlier evidence no longer holds: C2 and C28 assert
    nothing written, C12 asserts the notes ref on `origin`, C30 covers the
    nothing-owed exit, O15 matches the clarification, C21 names the released
    parser's equality test as its inspection target, C15 and C16 are built
    from C14's fixture and asserted with it, and P10 no longer credits C2 with
    a malformed file.
- Finding: One requirement still has no case: the `--help` half of FR-016.
- Why it matters: Help text is what an agent reads before it first runs the
  command, and nothing would catch it naming no way forward for the person.
- Suggested response: Extend C2, or add a case, asserting the `--help` output
  names `wfctl review sign-off`.
- Corroborated by: verification

### PR-009: `review start`'s cap refusal still says to ask the user

- Priority: MINOR
- Category: Enhancement Suggestion
- Status: fixed
- Evidence:
  - `spec.md §FR-021`; `research.md §R4b`; `contracts/cli.md §wfctl review
    start at the cap`; `plan.md §Phases for tasks` 6; `test-plan.md` O27, C29.
- Finding: Under auto-approve with a grant, the refusal now names the agent's
  path.
- Why it matters: The line the agent reads at the cap agrees with the skill.
- Suggested response: Fixed by FR-021, R4b, and C29.
- Corroborated by: adversarial implementation

### PR-010: The recount's group set depends on which caller asks

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `research.md §R3`: `coverage_from_notes` appends counted agent tips "so
    every caller, `check reviews`, `review sign-off`, and `unlisted`, gets
    them"; pinned detail 1 has `coverage_from_notes` run the recount itself.
    The recount checks "every group that owes commits" and "a first group, if
    any", without saying where that group list comes from.
  - `wfctl/_review_notes.py` `unlisted`: calls `coverage_from_notes(repo_root,
    head, [Group(group, "", ())], ...)`, a single synthetic group with no
    first flag.
  - `wfctl/cli.py` `review_sign_off_cmd` and `_note_covers_only_reviewed` use
    `unlisted` to decide which commits to list and whether to write a group's
    note.
  - `test-plan.md`: no case runs `unlisted` against a branch carrying an agent
    line.
- Finding: If the recount takes its groups from the `groups` argument, the
  call inside `unlisted` checks only one group and no first group, so it can
  count an agent tip that CI, reading the trunk's full required groups, won't.
  `unlisted` would then leave the commits under that tip out, and `review
  check` would write a note over commits that CI then counts as reviewed by
  that group. CI still fails while the full recount refuses the tip, and the
  person's sign-off that follows covers everything, so this stays bounded.
- Why it matters: `unlisted` exists to make the local answer match CI's, and
  this is a way for the two to differ that two reasonable implementers would
  resolve differently.
- Suggested response: State in research R3 that the recount reads the trunk's
  required groups (as `check reviews` does) whatever groups the caller passed,
  or that `unlisted` leaves agent tips out. Add a `test-plan.md` case for
  `unlisted` on a branch with an agent line that CI wouldn't count.
- Corroborated by: architecture and boundaries, adversarial implementation

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Phases 1, data-model.md | covered |
| FR-002 | research.md §R2 | covered |
| FR-003 | contracts/cli.md rows 1–10, plan.md §Phases 3 | covered |
| FR-004 | research.md §R4 | covered |
| FR-005 | contracts/cli.md preamble | covered |
| FR-006 | data-model.md, contract row 6 | covered |
| FR-007 | data-model.md | covered |
| FR-008 | plan.md §Phases 2 | covered |
| FR-009 | research.md §R1 | covered |
| FR-010 | plan.md §Phases 5, contract success | covered |
| FR-011 | research.md §R3, plan.md §Phases 4 | covered; PR-010 |
| FR-012 | contracts/cli.md `check reviews` | covered |
| FR-013 | research.md §R5, plan.md §Phases 7 | covered |
| FR-014 | research.md §R7, plan.md §Phases 8 | covered |
| FR-015 | plan.md §Phases 9 | covered |
| FR-016 | contracts/cli.md next lines | PR-008 |
| FR-017 | research.md §R3a, plan.md §Phases 2 | covered |
| FR-018 | research.md §R3b, contract row R | covered |
| FR-019 | research.md §R4a, contract row 0 | covered |
| FR-020 | research.md §R3 detail 4, contract row 11 | covered; PR-010 |
| FR-021 | research.md §R4b, plan.md §Phases 6 | covered |
| SC-001 | whole plan | covered |
| SC-002 | test-plan.md O1–O28 | covered (E12 by inspection, C21) |
| SC-003 | contract row 6 | covered |
| SC-004 | research.md §R7 | covered |

## Assumptions challenged

- The repair row trusts `reviews/agent-sign-off.json`. Explicit in R3b and
  row R, which skip rows 4 to 11. An agent that writes the file by hand gets a
  `signed off by auto-approve` note from wfctl with only the mode, grant, and
  head checked, which skips the blocker check. CI's recount still bounds what
  that note can pass (E4, E6, E9, E10), and the blocker check is already only
  as strong as the state dir, which the record accepts under T2. Noted here
  rather than filed; rerunning rows 4, 7 to 11 in the repair would cost little
  if the author wants it closed.
- A required group that owes nothing and whose latest run never completed is
  read through its previous completed run (R4). Partial reports from the
  abandoned run are not read. Reaching it takes a same-head rerun left
  unfinished, and it sits within T2.
- `plan.md §Phases` 10 lists the level-3 record's `review sign-off` exception
  as work, but the record already carries it (Decision 1). Harmless; an
  implementer may find nothing to do there.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The contract's ordered table names each check's next line, so FR-005's
  "what happens next" is testable row by row.
- One recount function serves CI and the local command (R3 detail 4), so the
  two can't drift apart except through the caller's arguments (PR-010).
- `review sign-off` keeps its own repair (`signed_off(agent_dir) == head`,
  reading the person's file alone), so the person's and the agent's repairs
  can't write each other's line.
- `_review_notes` already imports `_review` at top level and `_review` does
  not import `_review_notes`, so R3 detail 1's call to `trunk_rounds` adds no
  cycle; `trunk_rounds` returns its warning rather than printing it, so the
  guard's path stays quiet.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
