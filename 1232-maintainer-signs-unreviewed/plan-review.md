# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 3ff928d4612e3aced79176586a0e74bbbcb83c51 | technical strategy |
| spec.md | b73ab5d75a06e9169b04889928d526e3446a2b04 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 2deb267de65229e388a92a835ed234d4e8aa0f58 | design-record index |
| docs/architecture/maintainer-signs-unreviewed-commits.md | b762459fae86d6e025904f2d950d921929d87be9 | design record |
| research.md | 0d4dcf1505ecb8c2b1c3e2c4c051261dac2794e2 | planning evidence |
| data-model.md | f40e9cf208b7bbe82e28f682e3ea2b29fcf56668 | planning evidence |
| contracts/cli.md | cb1e004f8209922013a6e60fe3d4566439d20c54 | planning evidence |
| quickstart.md | 26feaa0588d3a96af156ff953ffe3d3f3136876f | planning evidence |
| test-plan.md (planned part) | eea80ae81e46131515762ca15293d944fe7cee74 | test plan |
| testing-review.md | 03a29a664e5fed10d3d67b3d7b486e98e119fcdd | testing review |
| plan-review.plan.md | 3ff928d4612e3aced79176586a0e74bbbcb83c51 | base of this re-review |

## Review scope

- Re-review: the plan copy's identity equals the earlier report's `plan.md` row, and `plan.md` is byte-identical to the copy, so the diff is empty. The review rests on the changed inputs
- Inputs that changed since the earlier report and were re-read in full, with the whole plan reviewed against each: `spec.md` (Validation Strategy now points at the test plan's `Cases` table), `test-plan.md` (planned part, whose `spec.md` Inputs row was recomputed), and `testing-review.md` (rewritten, no open TR finding). `design.md`, the design record, `research.md`, `data-model.md`, `contracts/cli.md`, and `quickstart.md` match their earlier identities. `tasks.md` is not a review input
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification, scope and simplicity
- Conditional lenses: security and reliability applied, since the change decides who may accept unreviewed commits and the guard and the `review` check read agent-reachable state. Nothing in the changed inputs opens a new trust path
- Deterministic checks: no `[NEEDS CLARIFICATION` marker stands in spec.md. The constitution is absent. The plan lists no design record, and design.md's Software design decisions section lists none. Every FR and SC in the spec traces to a plan section and to a case, and the Cases and Shows cells of the test plan resolve in both directions. The spec's Validation Strategy and the test plan's `Fails before` column no longer name different sets
- Existing code: not re-inspected, since the plan and the claims it makes about code are unchanged from the earlier report, which inspected `_review.py`, `_review_notes.py`, `_evidence.py`, `cli.py`, and `evidence/_mode.py`
- Testing review: its seven TR findings are all `fixed`, so PR-001 to PR-007 stay `fixed`. The testing review's one disagreement, about which cases fail first, was a spec wording and is resolved by the spec change (PR-014)
- Reviewers: the lenses above, run in sequence by one agent

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 1

No BLOCKER findings identified in this review. 14 of the 15 earlier findings are fixed, and 1 more (PR-014) was fixed since the earlier review. The one open MINOR finding is a `review start` cap line that the plan and contract leave unspecified in the mixed state (PR-015).

## Findings

### PR-001: O17 names case C23, which is a stray row in the Obligations table (TR-001)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations`: ends O16 to O19 with no case rows
  - `test-plan.md § Cases`: holds C23, and `testing-review.md` marks TR-001 fixed
- Finding: Testing review TR-001. The C23 row now sits in the Cases table, and O17 resolves to it.
- Why it matters: O17 covers the ordering the plan keeps beyond the removal, and it now has a case.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review, adversarial implementation and verification

### PR-002: Reused cases C11 and C13 cannot pass unchanged (TR-002)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C11 and C13: now name their edits. `§ Completion criteria` reads "unchanged except for the edits C11 and C13 name"
  - `plan.md §7`: moves the shared helpers to a helper module before the delete
- Finding: Testing review TR-002. The two cases are edited cases, and the plan and test plan agree on where their helpers come from.
- Why it matters: An implementer edits the two tests knowingly.
- Suggested response: Fixed by the revised `test-plan.md` and `plan.md §7`.
- Corroborated by: testing review

### PR-003: No obligation shows the stop at the cap when a last report has a blocker (TR-003)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O18, C24, C25: the stop with every owing group capped, and with another group still owing rounds
  - `plan.md §2`: keeps the stop through `rounds_left_first`
- Finding: Testing review TR-003. Both blocker states now have a case asserting `attention` and the cap message.
- Why it matters: A branch that dropped the blocker condition fails C25.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-004: C5 omits the unreadable agent file FR-002 names (TR-004)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C5 and P10: cover a valid, a malformed, and an unreadable file
- Finding: Testing review TR-004. The unreadable form is now a case.
- Why it matters: FR-002 names all three forms.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-005: C8, C9 and C22 leave Fails before blank (TR-005)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases`: every new case now states `yes` or `no` with a reason
- Finding: Testing review TR-005. A reader can tell a regression guard from a missed failing test.
- Why it matters: `testing-policy` asks a failing test first for a behavior change.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-006: No case holds auto-approve on after added rounds (TR-006)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` O19 and C26: grant the mode, add rounds, start the next round, assert the mode is still on
- Finding: Testing review TR-006. The continuation after added rounds is a case.
- Why it matters: A regression that stops the run after `wfctl review authorize rounds` now fails C26.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-007: C15 shows the old text is gone, not that the stop instruction exists (TR-007)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C15: also asserts the round-cap section of `fanning-out-code-review/SKILL.md` names `wfctl ask` and the three choices
- Finding: Testing review TR-007. Deleting the instruction no longer passes.
- Why it matters: A skill that says nothing at the cap leaves the agent to guess.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: testing review

### PR-008: A capped group's blocker no longer stops the run while another group has rounds left

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §2`: now keeps three of `agent_sign_off_open`'s conditions as `rounds_left_first` (no blocker in a capped group's last completed run, no old-wfctl rounds at the cap, rounds ran on this branch under its current name), and says the run still stops on a blocker "as it does today (spec FR-009)"
  - `research.md R2` and `data-model.md § Review step states under auto-approve`: both say the same, and the data model has a row for the false case
  - `wfctl/_review.py` lines 2984 - 2989: the three conditions the plan keeps match today's `sign_off_open` less the grant and the agent's file
- Finding: The earlier finding no longer holds. The plan keeps today's decision in the mixed state, and the test plan shows it (C23 for the clean case, C25 for the blocker).
- Why it matters: An unattended run spends no rounds on a delivery that holds a blocker only the maintainer can weigh.
- Suggested response: Fixed by the revised `plan.md §2`, `research.md R2`, and `data-model.md`.
- Corroborated by: single reviewer

### PR-009: C5 and C6 cannot fail before the change as written

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C5: states the setup (the file naming the head, a counted note, and a group owing the head) and marks `yes` for the valid file only, with the reason
  - `test-plan.md` C6: marked `no`, since the guard reads the note only through the file today
  - `wfctl/_review.py` `agent_tip` (line 2670): returns the file's sha only when `counted_agent_sign_offs` also counts it, which is the reading C5 and C6 now state
- Finding: The earlier finding no longer holds. The two cases say which part fails today and which guards a future reader.
- Why it matters: The completion rule's "each `yes` case was seen failing" is now satisfiable.
- Suggested response: Fixed by the revised `test-plan.md`.
- Corroborated by: single reviewer

### PR-010: Plan §2 does not say which auto-approve conditions survive

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §2`: lists four conditions, including `coverage.cap` at least 1 and the first group not capped
  - `data-model.md`: rows for a capped first group and a cap of 0
- Finding: The earlier finding no longer holds. The surviving conditions are written down and the data model agrees.
- Why it matters: Status, `review start`, and the Stop hook read this state, and two implementers now reach the same one.
- Suggested response: Fixed by the revised `plan.md §2` and `data-model.md`.
- Corroborated by: single reviewer

### PR-011: Plan §6 does not say whether the agent still files nonmaterial findings at the cap

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §6.1`: the question lists the nonmaterial findings the agent didn't fix, the agent files them once the maintainer signs off, and a blocker, security, or material finding goes to the maintainer unfiled
- Finding: The earlier finding no longer holds. The filing step is placed after the maintainer's choice, with its reason.
- Why it matters: The skill text an implementer writes now has one answer.
- Suggested response: Fixed by the revised `plan.md §6`.
- Corroborated by: single reviewer

### PR-012: Plan §7's test inventory disagrees with the code and the test plan

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §7`: names the shared helpers (`fix`, `sign`, `rounds`, `round_of`, `note`, `terminal`), moves them to a helper module before the delete, and points to the test plan's `Cases` table instead of listing cases
  - `tests/test_review_interrupted_start.py` line 16, `tests/test_review_notes_delivery.py` lines 20 - 21, `tests/test_review_rename.py` line 26: the importers, which match the three files the plan names
- Finding: The earlier finding no longer holds.
- Why it matters: Deleting the file no longer breaks three modules at import, and one list of cases stands.
- Suggested response: Fixed by the revised `plan.md §7`.
- Corroborated by: single reviewer

### PR-013: The removal list in plan §1 omits the code that only the agent's note used

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §1.5` and `§1.6`: add `_AGENT_LINE`, `_ISSUE_LINES`, `agent_line`, `ledger.agent_lines`, `_AtCap.lines`, and the two docstring sentences, and require a search of `wfctl/` and `tests/` for every removed name
  - `wfctl/_review_notes.py` lines 54 - 55 and 66, `wfctl/_review.py` lines 2231 and 3175: the names exist where the plan says
- Finding: The earlier finding no longer holds. The sweep in §1.6 also covers helpers such as `_delivery_and_limit` that the removed recount may leave unused.
- Why it matters: Dead code that only the removed path used is searched for.
- Suggested response: Fixed by the revised `plan.md §1`.
- Corroborated by: single reviewer

### PR-014: spec.md's Validation Strategy disagrees with the test plan on which cases fail first

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md § Validation Strategy`: now says every case in the test plan's `Cases` table passes, the cases marked `Fails before: yes` are committed failing first, and the reused cases pass with only the edits their rows name, and calls the table "the one list of cases"
  - `test-plan.md § Completion criteria`: states the same rule
  - `plan.md §7`: defers to the same table
- Finding: The earlier finding no longer holds. The spec no longer carries its own lists of failing-first and reused cases, so the three artifacts name one list.
- Why it matters: The completion check reads one list.
- Suggested response: Fixed by the revised `spec.md § Validation Strategy`.
- Corroborated by: testing review (as a disagreement), single reviewer

### PR-015: The cap line `review start` prints in the mixed state is unspecified

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `wfctl/cli.py` `_cap_line_under_auto_approve` (line 10745): prints "run wfctl review start <group> ... The agent signs off once every group that owes commits has used its rounds" when `left and coverage.agent_sign_off_open`
  - `plan.md §3`: keeps a line for "a group that owes commits and has rounds left" and prints the attended message otherwise, with no word on `rounds_left_first` and none on the sentence that names the agent signing off
  - `contracts/cli.md § Changed output`: covers `review start` only "once every owing group is capped", and not the mixed state where `rounds_left_first` is false
  - `test-plan.md` C25: asserts the cap message in that state
- Finding: Section 3 names the "rounds left" condition and not the field that replaced `agent_sign_off_open`, so two implementers can gate the line on `left` alone. The kept line's own sentence, "The agent signs off once...", also describes the removed path, and the plan and contract don't say what replaces it.
- Why it matters: `review start` and `status` are meant to read one state (`§3`, "so the two still agree"). Gated on `left` alone, `review start` tells the agent to run a group that status holds for the maintainer. C25 catches that, but the plan should not leave it to the test.
- Suggested response: Say in §3 that the line is gated on the same four conditions as §2, give its replacement text, and add the mixed-state row to the contract.
- Corroborated by: single reviewer
- Repeats: PR-010 (a surviving condition left unsaid)

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §4.1 | covered |
| FR-002 | plan.md §1.2, §1.4 | covered |
| FR-003 | plan.md §1.1, §4.3 | covered |
| FR-004 | plan.md §2, research R1 | covered |
| FR-005 | research R3 | covered, checked against `_auto_continue.py` earlier |
| FR-006 | plan.md §3, research R4 | covered. PR-015 |
| FR-007 | not named in plan.md | unchanged path. C8 |
| FR-008 | not named in plan.md | unchanged path. C13, C14, C26 |
| FR-009 | plan.md §2, §6.1 | covered. The mixed state keeps today's stop |
| FR-010 | plan.md §4.2 | covered |
| FR-011 | plan.md §6 | covered. C15 |
| FR-012 | plan.md §5.3 | covered |
| FR-013 | Constitution Check | covered |
| SC-001 - SC-004 | plan.md §1 - §6 | covered |
| Validation Strategy | spec.md, test-plan.md | covered; the spec points at the test plan's Cases table (PR-014 fixed) |

## Assumptions challenged

- `rounds_left_first` drops the grant check because it "protected only the agent's sign-off" (`plan.md §2`). `newest_is_grant` is also the start of the cap's count (`wfctl/evidence/_mode.py`), and a hand-edited mode file with no grant event now runs the groups with rounds left before stopping. That needs a hand-planted file, and the mode already runs the panel for an uncapped branch with no grant check, so it is recorded here and not raised.
- The attended assessment gives the right stop in the mixed state (`plan.md §2`). Checked against `_evidence.review`: the capped branch returns `approval=_capped_sign_off(coverage)`, which `_derive_attention` turns into `attention`.
- `_capped_by_auto_approve`'s note still reads sensibly after its sign-off clause goes (`plan.md §2`). Its text is built from `_review_display` and the capped groups, so it stays a sentence, and no case checks its wording.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- `plan.md §2` states the four conditions of the auto-approve branch as a list, and `data-model.md` carries the same states as a table, so status, `review start`, and the Stop hook have one definition to read.
- `plan.md §1.6` asks implementation to search for every removed name, which catches the orphans the removal leaves in a repo whose lint rules don't report them.
- `plan.md §7` keeps the case list in one place, the test plan, and moves the shared helpers before the delete.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
