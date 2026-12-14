# Clarify scan: #696

## Session 2026-12-14

- Verdict: satisfied
- Scanned: spec.md, with design.md and the #696 issue as the basis for answers
- Asked: 3 · Answered: 3 · Outstanding: 0 · Deferred: 1
- Detail: /home/pfms/wfctl-specs/696-rereview-context/spec.md § Clarifications

This run was unattended under auto-approve. Each question was put with its recommendation, no answer came back, and the recommendation was recorded with its basis.

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Clear |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Clear |
| Non-Functional Quality Attributes | Resolved |
| Integration & External Dependencies | Deferred |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Resolved |
| Completion Signals | Clear |
| Misc / Placeholders | Clear |

### Findings

- **Edge Cases & Failure Handling**: the spec covered unreadable finding records and an earlier run with no reports, but not an earlier run whose `run.json` can't be read or parsed.
  Q: If an earlier run's `run.json` can't be read or parsed, what does `review start` do? → A: It starts the run and lists that earlier run as unreadable in the brief and on the `earlier` line (option A).
  Basis: FR-011 already says a failed read of finding records doesn't refuse the run, and FR-007 says a missing value reads as unknown, never as zero. The same rule applied to the run record keeps the brief honest without blocking the review.
  Decided against **B, refuse the run and name the unreadable file**: the brief is reviewer guidance and refuses nothing (`review-brief-from-records`), so one bad earlier file shouldn't stop a review of new commits.
  Decided against **C, leave the run out of the brief**: the brief would then show fewer earlier runs than the branch has, and the reader couldn't tell a missing run from one that never existed.
  Spec changes: an Edge Cases bullet, and FR-011.
  Narrowed during plan, the same day: `review start` already refuses when the latest run's `run.json` can't be read (`latest_run` in `wfctl/_review.py`), since the next run number comes from it. The answer now applies to every earlier run except the latest, and that refusal stays as it is.
- **Non-Functional Quality Attributes**: the spec didn't say whether the brief has a size bound. On #1167 the code group reached 8 runs, so a brief listing everything can grow.
  Q: Does the brief cap how many earlier runs or findings it lists? → A: No. It lists every earlier run and every finding (option A).
  Basis: FR-004 and the sign-off edge case already ask for every earlier run. design.md says rejected findings are listed to stop repeat false alarms, which a cap would drop. A brief of a few dozen lines is small next to the 67,000 - 70,000 tokens a reviewer spent rebuilding context on #544.
  Decided against **B, list only the last N runs**: it would drop the rejected findings of older runs, which is the case where a reviewer most often raises a finding again.
  Decided against **C, collapse findings whose correcting commits a completed run already reviewed**: it adds a rule about what counts as settled, and the brief would no longer be a plain list of the records.
  Spec changes: FR-004.
- **Terminology & Consistency**: the spec used "round" and "run" as if they were the same, but design.md's output shows `run 006 · round 2 of 4`, so the two counters differ.
  Q: Do "run" and "round" name the same thing? → A: No. A run is numbered across the whole branch, and a round is the run's place in the current sign-off window. The brief covers runs (option A).
  Basis: design.md's `review start` examples and `review-round-window`, which resets the round count at each sign-off. The spec's edge case says a brief after a sign-off still lists every earlier run, which only holds if the brief counts runs.
  Decided against **B, treat them as synonyms and say "round" throughout**: the requirements would then contradict the `review start` line, where the two numbers differ after a sign-off.
  Spec changes: a Key Entities entry for run and round.

Two maintainer questions from design.md weren't asked. Whether incomplete runs keep re-covering the branch is out of this spec's scope, as its Assumptions say. Whether rejected findings stay in the brief is decided in the spec (User Story 2) and in design.md. The maintainer can overrule either at the PR.

### Outstanding

None.

### Deferred

- **Integration & External Dependencies**: the finding record's format and where it's read from belong to #1159, whose field list isn't settled. This is low impact for the spec, because FR-007 and FR-011 define what the brief shows while the records are missing, and User Story 1 works without them. The plan picks this up once #1159 agrees the field list.
