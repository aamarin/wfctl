# Corrections on #1183 that caused new findings

Recorded 2026-12-15 for the retrospective in `delivery-convergence.md`. This is a separate file because that one is an input to the test plan, and editing it would make the test plan read as out of date before any code is written.

## #1183's own test plan

A correction to case C75 caused a MAJOR finding, TR-046.

1. The 17:58Z testing review found 4 MAJOR and 1 MINOR gaps (TR-040 to TR-044). TR-042 said that C75 never checked whether a finding waiting on the maintainer is named and not treated as settled.
2. The correction added that check. It also said the agent "starts no review while it waits", which neither the finding nor FR-038 asked for.
3. The 18:05Z review found that the added words contradict FR-032, since a required review must not wait on an unrelated decision. An agent that followed the rules would have failed C75.

| Finding | Priority | Caused by a correction | Status |
| --- | --- | --- | --- |
| TR-045: C75 leaves out MINOR findings | MAJOR | No. C75 gave no priorities before the correction either | Open until the skill work |
| TR-046: C75 holds back a required review | MAJOR | Yes, the correction for TR-042 | Open until the skill work |
| TR-047: C62 can pass because history is missing | MINOR | Partly. The correction for TR-040 added the check on the agent's reason to C61 and not to C62 | Open until the skill work |

The full text of every finding is in `testing-review.md`, which carries each one forward under its ID.

**What would have caught it.** Checking the new wording of C75 against every requirement that limits FR-038, and not only against the finding it answered.

**What ended the rounds.** The three open findings cover only skill text, which waits for #1182. The maintainer approved starting the command with them open, and one focused review of their corrections when the skill work starts.

**Unknown.** What the two reviews cost. The totals the subagents reported (224,209 and 219,859) are their final context sizes, not their usage.

## #1121, reported on 2026-12-15

#1121's plan went through eight rounds before any code was written, and moving one file ended them. The report is [a comment on #1183](https://github.com/aamarin/wfctl/issues/1183#issuecomment-7744960868). It adds three things to the retrospective:

1. Two earlier reassessments named the folder that was chosen in the end. They redesigned the check and kept the requirement that forced it, so the useful question was which requirement forces the mechanism, and whether the outcome needs it.
2. All three new findings in round 7 came from the edits made after round 6, and TR-035 in round 8 came from the edits after round 7.
3. Nobody has reviewed the redesign yet, so it doesn't show that the plan converged.

The first point isn't in FR-027 to FR-038. It's a candidate for the reassessment questions when the skill work starts, and adding it needs the maintainer's yes.
