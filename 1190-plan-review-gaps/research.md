# Research: close the gaps #1195 left in plan review

Checked on 2026-12-15 against `main` at 406ccb22 and PR #1225 (#1182) at 60275299.

## R1. Where each input to the count comes from

- **Decision**: The rounds come from `findings/plan-review/<n>.json`. `Repeats` links come from the current `plan-review.md`, and `same_as` links come from the records. The reviews that ran come from `scans/plan-review.md`, and the reassessment's round comes from `plan.md`.
- **Rationale**: A round record has no `Repeats` field, but a later report is meant to carry each finding forward under its ID, with its link. If a report leaves one out, the count is unknown (data-model.md, rule 5, item 6). The command first checks that the latest round was recorded from the current report, so the links and the rounds describe the same review.
- **Alternatives considered**: Add `Repeats` to the round record. We didn't choose this because the accepted record says the count needs no new field.

## R2. How a review is matched to its round

- **Decision**: A round belongs to the latest `## Review <timestamp>` section that isn't later than its `recorded_at`. A section with no round of its own is a review nobody recorded.
- **Rationale**: `/plan-review` writes the scan section first and records the round after it. Recording the same report again keeps the first `recorded_at`, so a later decision doesn't move the round.
- **Alternatives considered**: Match on the plan's identity. We didn't choose this because the record stores the report's digest and not the plan's identity.

## R3. A review that couldn't run

- **Decision**: A section whose `Review type` starts with `not run` isn't a review that needs a round. A `## Sign-off` section isn't one either.
- **Rationale**: `/plan-review` writes a scan section for a review that stopped because `spec.md` or `plan.md` was missing, and tells the agent not to record it. The prototype counted every `## Review` section, so one such review would have made every later count unknown with nothing to recover.
- **A second section for one review**: The scan mode can add a section for a review whose round is already saved. It copies the `Reviewed` line from the same report, so a section with the same line as the one before it is the same review. This can't hide a correction, since any edit to the plan or the test plan between two reviews changes the line. We first deferred this to #1228 because one answer from the maintainer would clear it. The second plan review showed that the answer doesn't clear it until a later round is saved, so it's fixed here.
- **What's left**: If the first section has no readable `Reviewed` line, the two can't be matched. The count then reads unknown once a later round is saved, until the next reassessment. This never skips a reassessment.

## R4. How a reassessment names its round

- **Decision**: The finding's subsection under `## Reassessment` carries one line, such as `- Round: 002, after PR-002, PR-003`. It names the latest saved round when it's written and the corrections already made in that round, or only the round when there are none. wfctl prints the line, so the agent copies it. wfctl reads the subsections whose heading names a finding in the family. It uses the one with the highest round, and the last one in the file when two name the same round.
- **Rationale**: The subsection is already headed by the family's first ID. A family can be reassessed more than once, and the latest one is where the count restarts. A round alone isn't enough, since one run can make several fixes in a round. With only the round, the fixes that led to the reassessment would count again. The maintainer chose this baseline on 2026-12-15.
- **Alternatives considered**: A round in the heading. We didn't choose this because existing headings would stop matching, and a security family's subsection would need its own form.

- **A reused number**: The line names its round only by number, and #1182's recorder can give a moved file's number to the next round. We kept the number. When a file is moved out, the agent adds a `Lost round` line and deletes every `Round` line that names that round, so the count stays unknown.

## R5. Where the code goes

- **Decision**: A new module, `wfctl/evidence/_plan_corrections.py`, re-exported from `wfctl.evidence`. `wfctl corrections` gets a `--plan` option and prints the result.
- **Rationale**: `_corrections.py` reads git commits, and this count reads files. They share no step except the threshold of two. The round reader is in the same context, so the import needs no new arrow on the Context Map.
- **Alternatives considered**: Put it in `_rounds.py`. We didn't choose this because that module writes the records, and it's already 465 lines.

## R6. Telling the agent whether the security rule is off

- **Decision**: `wfctl check security-findings` calls `trunk_security_findings` and prints its answer.
- **Rationale**: The function already refuses each case gap 11 lists, and `tests/test_issue_security.py` has a clone setup for each one. An installed wfctl too old to have the command exits 2, which keeps the rule on.

## R7. What can start before #1182 merges

- **Decision**: The security command, the `/speckit.tasks` changes, and the test plan contract's pointer can start now. Everything that edits `/plan-review`, the report format, or the testing review, and the count's code, waits.
- **Rationale**: #1182 edits those texts and adds the round reader the count calls.

## R8. How the counting rules are tested

- **Decision**: Property tests with Hypothesis generate review histories and check the rules in `data-model.md` that always hold. Regression tests stay for each failure a review named, and for parsing and output. Hypothesis is a development dependency, pinned to `>=6.173,<7`, with `derandomize=True`, no example database, and no deadline.
- **Rationale**: Three reviews in a row found another history the hand-picked cases missed, so adding cases one at a time wasn't converging. The generator simulates reviews going forward and logs each fix, so the expected count doesn't come from the rules being tested. A throwaway model in `evidence/property-model/` caught 25 of the 28 wrong implementations we tried, including the BLOCKER, and it found two states the rules didn't cover. A fixed regression case catches each of the other three (C43 and C61). The fixed settings give the same histories on every run, so the suite can't fail on a branch that changed nothing.
- **Alternatives considered**: A longer decision table. We didn't choose this because someone still has to think of each row. A generator written with `random` would avoid the dependency, but it can't shrink a failing history to its smallest form. A TLA+ or Lean model would check the rules and not wfctl's code.

## R9. A lost round

- **Decision**: If any saved round file is lost, every count in the plan is unknown, even with a baseline. wfctl rebuilds nothing. The agent reuses an answer the maintainer already gave while it covers every reason printed. When a file is moved out, a `Lost round` line in `plan.md` keeps the evidence of the loss. The maintainer chose this on 2026-12-15.
- **Rationale**: A round can hold the only link between two findings. Losing it splits one rule in two, and each half then counts too low. wfctl can't tell which findings the link connected, so the doubt covers every finding.
- **How we got here**: The plan first listed the signs that a link was lost. Round 4 found one sign the list missed, a run of 20,000 histories found another, and the next review found two more. Every fix assumed that the list could be completed. One rule about the lost file replaces the list, and it covers both of that review's histories.
- **What it costs**: Losing a round from before a reassessment used to be harmless, and it now makes the count unknown. That can cost the maintainer one extra question.
- **Alternatives considered**: Keep adding signs to the list. We didn't choose this because four corrections hadn't closed it. Save links in every round. We didn't choose this because it changes #1182's record, and the maintainer ruled out rebuilding history.
