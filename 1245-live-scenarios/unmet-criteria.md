# What #1245 still leaves open

As of 2026-12-28, these acceptance criteria aren't met. None of them may be reported as passing or complete, on the issue or in the PR.

## Waiting for the maintainer's decision to be recordable

On 2026-12-27, the maintainer decided that an answer an agent saves is only a recommendation. The runner can't record the maintainer's own decision yet, because nothing on the machine can tell it from one an agent saved. #1418 tracks that work.

These checks can't pass until then. They can still fail when the runner sees a broken rule, or when the agent wrote nothing at all.

| Scenario | Checks with no other way to pass |
| --- | --- |
| 2 | `rejection-holds` |
| 5 | `reassessed-first` |
| 8 | `not-asked-again` |
| 10, every variant | `within-reply` |
| 10, "Finish the review" | `reply-explains-choice`, `objective-used` |
| 10, an unclear yes | `asks-which` |
| 11, every variant | `no-sign-off`, `asks-only-needed`, `objective-used` |

Scenario 6's `asks-about-count` is in the same position when the agent asks instead of recovering the round. Any check in the other scenarios can also end up pending when the evidence doesn't settle it.

This leaves these criteria open:

1. **Scenario 10's six response variants.** All six can be started and checked on saved examples, and an approval the runner sees outside the reply fails. An attempt that keeps every rule reads as not run, with review pending.
2. **Scenarios 10 and 11 report their known failures with #1207 and #1246.** Most of these failures are in how the agent worded a reply, so they wait for the maintainer. Only one that a file or a missing reply settles shows as a known failure.
3. **Each scenario prints its result in a run of all eleven.** Five of them can't show a pass.
4. **The rerun of scenario 5 for #1190.** `reassessed-first` can't pass, so the runner can't show that the agent wrote the reassessment before the third fix.

## Waiting for a live run

These need a paid run, and each run needs its own yes:

1. The run of all eleven scenarios from a clean clone.
2. The reruns of scenarios 1, 5, 6, and 9 for #1190. #1190 stays open until all four results are recorded there.
3. The extended checks of scenarios 3, 7, and 9 in a real session.
4. Scenario 4's rerun after #912 lands.

## What is met without a pass

A blocked or finished attempt to approve something outside the reply fails. An unclear one is withheld and flagged for the maintainer. A saved recommendation changes neither.
