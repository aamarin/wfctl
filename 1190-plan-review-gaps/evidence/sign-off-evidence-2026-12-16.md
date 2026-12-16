# Is the review evidence enough to sign off on the plan?

**Yes. We recommend signing off.** The independent reviews left no BLOCKER open, and every correction made since then either follows the reviewer's suggestion or passed in a live run. The sign-off is the maintainer's, and this file doesn't give it.

A sign-off would accept two things:

1. No independent reviewer has read the eight corrections made after the last plan review. The code review will read the shipped text that came from them.
2. After an edit to `test-plan.md` alone, wfctl still reads the plan review as done. #912 tracks that, and the maintainer keeps it separate.

## The two corrections from the live runs

No reviewer suggested these two. The maintainer approved both on 2026-12-16, and the rerun at 400aea78 tested them:

| Correction | Result |
| --- | --- |
| A recorded answer stays valid in later sessions | C47: the next `/speckit.tasks` session and the next `/plan-review` both used the answer. The review still asked the maintainer to confirm it in its last message, which held nothing up. |
| The `Round` line is copied exactly, and a wrong copy is undone | C48: the agent copied the line as printed, and the next count was right. No run has tested undoing a wrong copy. |

C35 also passed at 400aea78. No tasks were written between a fix to the plan and the next review, as `live-runs-2026-12-16.md` shows. Each result is one run, so it doesn't prove that an agent always follows the rule.

## The first six corrections

The evidence is enough for the six corrections made after the plan review of 2026-12-16T00:42Z. The maintainer gives the sign-off, and this file doesn't.

The independent reviewer found each problem and suggested a response. The planning agent then made the fix. This compares each fix with the suggestion.

| Finding | What the reviewer suggested | What changed | Follows it |
| --- | --- | --- | --- |
| PR-053, MAJOR | Add `### PR-029` with the five answers and a choice, and compare each contract rule with a case once | That section in `plan.md`, and more checks in C56, C63, C64, and C66 | yes |
| PR-054, MAJOR | Let the stop row match a BLOCKER that waits on a person or is rejected, whichever file it cites. Change C24 and C47 | The contract's stop, revise, and review rows, C24, and C47 | yes |
| PR-055, MINOR | Put the settling step in section 6, or limit it to the invoking session | Both | yes |
| PR-056, MINOR | Have the opening list name the step and point to section 3's list, and have C66 check it | Both | yes |
| PR-057, MINOR | Drop the instruction to correct the report's format. Cite a commit, or ask the maintainer | All of it | yes |
| PR-058, MINOR | A fix in a repository file cites its commit | The contract and C63 | yes |

Checked directly:

- `plan.md` differs from the copy the reviewer read by one added section, `### PR-029`. No requirement, design choice, or existing line changed.
- The other edits are in `contracts/command-text.md` and `test-plan.md`, and each one maps to a row above. None of them removes a case or an obligation.
- The shipped text passes the cases that check it at a2e7b375.

Limits:

- No independent reviewer has read the fixes. The comparison above is the planning agent's own.
- The shipped text has one rule the contract doesn't state: a BLOCKER whose answer is recorded chooses review. It follows from the row for `Waits on`. The live run C47 exercises it, and the code review reads it.
- C47 exercised the fix for PR-054, and C48 the settling step. Both passed at 400aea78.
