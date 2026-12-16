# Reassessment evaluation: plan review rounds 3 and 4

This records what the #1167 reassessment method did on this branch, for #1062 and #1155. It compares plan review round 3, before the reassessment, with round 4, after the approved redesign. The round 3 artifacts are kept unchanged in `$(wfctl state-dir)/baseline-round3/` (the report, the plan copy, both scan files, the test plan, the testing review, every planning file, both design records, and the measurement files).

## Findings by severity

| | BLOCKER | MAJOR | MINOR | Total open |
| --- | --- | --- | --- | --- |
| Round 3, open | 0 | 6 | 6 | 12 |
| Round 4, open | 1 | 6 | 9 | 16 |

All 42 findings from rounds 1 to 3 are `fixed` in round 4. The open count went up, so the count alone doesn't show whether the plan got better. The breakdown below does.

## How round 3's open findings were resolved

| Finding | Priority | Resolved by |
| --- | --- | --- |
| PR-038 | MAJOR | Redesign, root cause 1 (one definition of the counting rule) |
| PR-039 | MAJOR | Redesign, root cause 2 (the existing BLOCKER hold replaces `report-block`) |
| PR-040 | MAJOR | Redesign, root cause 2 (the PR body is out of scope until #1159) |
| PR-032 | MAJOR | Redesign, root cause 2 (E1 answered by reusing #1174's rule) |
| PR-019 | MAJOR | Maintainer decision through the redesign approval (E3), and the spec now matches |
| PR-033 | MAJOR | Direct fix (shipped skill paths) |
| PR-041 | MINOR | Direct fix (named clause, split on whether `plan.md` changed) |
| PR-042 | MINOR | Direct fix (wording) |
| PR-034 - PR-037 | MINOR | Direct fixes to test plan cross-references |

None was deferred or rejected, and none became inapplicable.

## Round 4's open findings

| Finding | Priority | Origin | Same family as an earlier fixed finding |
| --- | --- | --- | --- |
| PR-052 | BLOCKER | The redesign's own rule applied to E2, which is unanswered. This is the hold working as designed, not a defect. | no |
| PR-053 | MAJOR | Redesign: the in-place path the PR-001 reassessment didn't examine | PR-001 (root cause 2) |
| PR-054 | MAJOR | Redesign and round 2: rubric text names pipeline concepts | no |
| PR-043 - PR-046 | MAJOR | Testing review of the new obligations (TR-024 - TR-027) | no |
| PR-055 | MINOR | Redesign: a maintainer decision reaches the stall count, not a stop row | no |
| PR-056 | MINOR | Round 2 fix to PR-016 | PR-016 |
| PR-057 | MINOR | Leftover "chain" and "four changes" wording | PR-021, PR-038 (root cause 1) |
| PR-058 | MINOR | A declined MAJOR's check lives only in the unpushed handoff | PR-040 (root cause 2) |
| PR-047 - PR-051 | MINOR | Testing review of the new obligations (TR-028 - TR-032) | PR-051 checks root cause 1 |

## Did the reassessment resolve the two root causes

1. **Root cause 1, a rule restated in many files.** Mostly resolved. The reviewer judged the reassessment's answers adequate, and the rule now has one home. Two traces remain: leftover wording (PR-057, MINOR) and no test that keeps the definition in one file (PR-051, MINOR). No MAJOR from this family recurred.
2. **Root cause 2, promises that need a channel across sessions.** Resolved for the security and maintainer-decision paths, which now reuse the BLOCKER hold. One MAJOR recurred in the family (PR-053, the in-place fallback), and one MINOR (PR-058). The reassessment's item 3 didn't trace the in-place path, which is a gap in how thoroughly that reassessment checked its own assumption.

No previously fixed finding reappeared under its own ID. Three new findings are in a family that already had fixed members, which is the pattern the `Repeats` field will track once it ships.

## Cost

| Measure | Round 3 baseline | After round 4 | Change |
| --- | --- | --- | --- |
| `wfctl measure` tokens out | 274,658 | 339,602 | +64,944 |
| `wfctl measure` agent time | 56m 33s | 56m 33s | unchanged (see limitations) |
| Reviews (plan, testing) | 6 (3, 3) | 8 (4, 4) | +1 round |
| Reviews from earlier fixes | 7 | 13 | +6 |
| Plan reviewer subagent, round 4 | | 40,468 tokens out, 9m 44s | |
| Testing reviewer subagent, round 4 | | 24,476 tokens out, 6m 8s | |

The two round 4 reviewers account for the whole +64,944 change in tokens out (40,468 + 24,476). The harness reported 199,831 and 144,975 tokens for the same two subagents, but those totals include cache reads, so adding them to the `wfctl measure` figure would count the same work twice.

The reassessment and redesign ran in the main session between 2026-12-14T13:58Z and 14:26Z, and round 4 ran from 14:26Z to 14:47Z.

## Process

- Review rounds: 4, with the count kept as the maintainer asked. Correction attempts on plan findings: three revisions before the reassessment, and one redesign.
- Maintainer interventions: 4. The maintainer asked whether the step-back had run, which prompted the reassessment. They sent an ambiguous one-word reply that the agent asked about rather than acting on. They told the agent to go ahead with the step-back. They approved the redesign with six refinements.
- Session restarts: none in this session. Context compactions: none observed. A manual `/clear` started the session.
- Do escalations survive context loss: the mechanism was checked in the code, not by a live restart. `wfctl status` reads the BLOCKER count from `plan-review.md` on disk on every call. After round 4 it reads the pass `in_progress` with "1 BLOCKER findings open" for E2, and `tests/test_plan_review_continuation.py::test_no_run_of_resume_reaches_tasks_while_a_blocker_is_open` pins that no `resume` reaches tasks. One gap stays: the agent can still run `wfctl step sign-off`, which #100 owns.

## Limitations

1. `wfctl measure` attributes all work after the first review to review or correction, so it can't separate the reassessment and redesign from ordinary fixes (#1180).
2. `wfctl measure` reported the same agent time before and after round 4. Agent time is inferred from the main session's turns, so it doesn't grow while subagents run inside one of those turns. Adding the main session's seconds to the subagents' seconds gives about 104 minutes for the branch, against 59 minutes of agent time. The token count does include subagents: they produced about 220,000 of the branch's roughly 346,000 tokens out. An earlier version of this file said the reverse, and the subagent figures above now come from `wfctl measure` rather than the harness. #1180 tracks both gaps.
3. One branch is one sample. Whether the method saves rounds in general is #1038's comparison.
