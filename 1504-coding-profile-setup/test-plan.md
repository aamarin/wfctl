# Test plan: Correct the evaluation with the dry run's results, and put the tested steps in the guide

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 142f19cbe83c559ae8bed1cc9880a5bc3bafe2b9 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change edits a report, its drawing, a guide, a test file, and a release note, and nothing under `wfctl/`. The report, the drawing, and the release note claim the policy's exemption for a change with no runtime or agent-facing effect.

The guide is a README, so the policy exempts it too. This plan goes further than the policy asks, because the guide now gives commands that a developer runs. C1 runs those commands, and its test is committed failing before the guide changes.

These checks still run: the commands `wfctl verify` runs, the checks `main` requires before a merge, and `wfctl arch check` on the evaluation file.

This PR is part of #1504 and doesn't close it. Each row below says what this PR contributes and what's left. The exemption covers only the files named above. No criterion claims it.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1 | The developer runs the analysis skill from its guide | — | escalated | none: E1. #1305's run shows it |
| O2 | AC2 | Each inferred preference can be confirmed, changed, rejected, or deferred | — | escalated | none: E1. #1438's runs on made-up history showed it, and #1305's run shows it on real history |
| O3 | AC3 | A standard `SKILL.md` is saved only after its exact text is approved | — | escalated | none: E1. #1305's run shows it |
| O4 | AC4 | The skill works on another machine after a copy by hand | — | escalated | none: E1. One copy after #1305 shows it |
| O5 | AC5 | A developer who follows only the guide's steps gets `OK to start` and a session that lists the skill | walkthrough | planned | C2 |
| O6 | AC6 | The agent follows the preferences, and the project's rules win a conflict | — | escalated | none: E1. Checked by hand in the evaluation's trials and the dry run (issue comment 8265188002). The session with the real skill is left |
| O7 | AC7 | A session started without `--add-dir`, as the guide says, doesn't list the skill | walkthrough | planned | C2 |
| O8 | AC8 | No skill text, evidence, or path is in this repository, the project, the spec folder, or the state folder | — | escalated | none: E1. Searched after the dry run (issue comment 8265188002). The search after the first real session is left |
| O9 | agreed-scope.md, "The check before each session" | The guide's commands print `OK to start` for two separate copies with the same content, and don't print it when a file differs, is added, or is missing, when either folder is or holds a symbolic link, when a file is a hard link, or when both paths lead to the same folder, directly or through a linked parent folder | integration | planned | C1 |
| O10 | agreed-scope.md, "Decisions and constraints" | The report, the drawing, the guide, and the issue give the same check and the same order of copies | — | planned | C3 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: run the guide's own commands on a made-up skill, then change the folders one way at a time and run the guide's check again | O9 | yes |
| C2 | walkthrough: follow only the guide's steps with a made-up skill and Claude Code, then start again without `--add-dir` | O5, O7 | |
| C3 | review: read the report, the drawing, the guide, and the issue side by side | O10 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C1: symbolic links, hard links, a folder that is itself a link, the same path given twice, and a linked parent folder |
| P2 silence reads as success | C1: a missing private folder doesn't print `OK to start` |
| P3 presence stands in for the condition | C1: a private folder that exists with different content doesn't pass |
| P4 two components disagree | C3 |
| P5 gate trusts an input the actor can change | no: no gate changes. The approved folder can be edited by an agent in the same account, the maintainer accepted that, and #1513 covers it |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | C1 and C2: both run the steps as the guide prints them |
| P8 second host behaves like the first | no: the steps are for Claude Code, and the guide says it was tried only on Linux |
| P9 install leaves state behind | no: nothing installs. The guide says to delete both folders before making them again |
| P10 hand-edited value crashes | no: nothing reads a new value |
| P11 instructions contradict the code | C2 |

## Escalations

- E1  This PR doesn't show six of the issue's criteria: AC1 - AC4, AC6, and AC8. They need #1305's run on real history, one copy to another machine, and the first session with the real skill, and each needs its own authorization. The issue says how each one is verified, and nothing says that this PR can merge before they are. Decides: maintainer. Held: the PR says `Part of #1504` and lists the six, and the issue stays open.

## Assumptions

- The diff touches only the evaluation, its drawing, the guide, `tests/test_history_analysis.py`, and a release note. Any other file voids the exemption claim.
- The dry run's results are the ones in issue comment 8265188002. Nothing repeats them, since the maintainer asked not to run the trials again without a specific reason.

## Completion criteria

- C1 passes, and C2 and C3 are recorded with the commit they ran at.
- `wfctl verify` and the required checks pass.
- The code review group confirms the exemption claim, and the maintainer confirms it at the PR.
- The PR body's Validation section states the claim.

## Assessment

Verdict: gaps

- TR-003 (MAJOR) Nothing shows that another project isn't affected (AC7).
- TR-004 (MAJOR) O5 and C2 show that the skill is listed, not that it's invoked with normal settings (AC5).
- TR-005 (MAJOR) C2 can pass without the guide saying how to answer the trust question.
- TR-006 (MAJOR) No obligation covers the accuracy of the report's dry run corrections.
- TR-007 (MINOR) No case shows that both folders are deleted and made again after a revision.

Reviewed: test-plan.md (planned part) 425ecdbddc971daead5d0fe10c835dffc553c32c on 2026-12-31T23:50Z

## Open clarifications

- E1 answered: the maintainer: this PR can go ahead with AC1 - AC4, AC6, and AC8 open. The PR documents each one's dependencies and owner, and #1504 stays open (this branch's session, 2027-01-01)

## Implementation

Coverage: none: nothing under `wfctl/` changes. The changed lines are text and the guide's commands, which C1 runs. Decisions were read from the diff

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_history_analysis.py::test_the_guides_check_fails_when_the_copies_are_not_separate_and_equal (10 bad cases), tests/test_history_analysis.py::test_the_guides_copies_can_be_checked_and_made_again, and tests/test_history_analysis.py::test_the_check_passes_only_after_new_copies_from_the_right_path (8 starting states) | the first two failed at 5055d672: `AssertionError: the guide gives no check to run before a session`. Removing any one of the check's three lines from the guide failed at least one case. The second test also makes both copies again after a revision (TR-007). The third test covers a mistyped path, a path one level short, and a missing `SKILL.md`, each with and without old copies. Its cases failed at 8ca93c7c, 19c5c659, and f63add3a, before the guide's copy commands changed. All three tests pass at 79e30fda |
| C2 | walkthrough: the guide's steps with a made-up skill, Claude Code 2.1.358, Opus, normal settings, and two empty projects | ran at 79e30fda, with the final copy commands and the made-up skill's path: `OK to start` before the session, and the copies still matched after it. Claude Code asked about the folder, and "No, start without it" was selected, as the guide says (TR-005). After "Yes, add it", the session listed the skill, and `/personal-coding-skill` loaded its text (TR-004). Without `--add-dir`, neither the same project nor another one listed it (TR-003). Typing the command again after `/clear` loaded it again, as the guide says. Earlier runs at e25d470a and 7f75a49b gave the same results and had answered "Yes, add it" for the same folder path. Claude Code asked again, and its question says "Your answer holds for this session", so the answer covers one session. At 7f75a49b, another session showed that the skill's text was gone after `/clear` |
| C3 | review: the report, the drawing, the guide, and the issue, and the report against issue comments 8265188002 and 8263272682 | read at 79e30fda: the report's check is the issue's, compared by a script. The guide's is the same with example paths. The guide now copies only `SKILL.md` to the approved folder, which matches the report's step 4. All give the same order of copies, and say to remake both after a revision. The report and the guide also say to remake both when the check fails. The report's dry run table, row L, and the two details match the comments (TR-006), which were read at d3fa6762, and no later commit changed them |

### Gaps

The analysis ran and found no uncovered decision in the changed lines.
