# Test plan: Compare the ways the worktree guard could decide what to refuse

Route: no-spec
Depth: exemption claim

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | fafd581ae25ae0b0dae4f9fd2604a94d19b1233e |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| maintainer's directive of 2026-12-30, kept in the branch's private state folder | eb6e99ab2b7698ec3066c0e41aabd2f4ec2dc587 |

## Policy

`docs/architecture/testing-policy.md` applies. The change claims its exemption for a change with no runtime or agent-facing effect. It adds one research file, `docs/architecture/scans/1128-comparison.md`, and a release note, `changes/1128.none.1.md`. It changes nothing under `wfctl/`.

These checks still run:

1. The five commands `wfctl verify` runs: the test suite, `ruff`, `mypy`, the release note check, and the import check.
2. The six checks `main` requires before a merge.
3. `wfctl arch check` on the research file.

This plan was written before any comparison ran. O1 to O7 and O10 to O12 list what the research has to show, so a reviewer can tell a skipped experiment from one that wasn't needed. O10 to O13 and the wider O2, O5, and O6 were added after the comparisons ran, when the testing review found that the plan left out parts of the directive.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | maintainer's directive of 2026-12-30, section 5 | An agent that has seen no prototype writes the holdout commands. Their hash is recorded before any candidate is adapted, and the research file gives how many times each candidate ran on them | — | exemption claimed | none: a research method, checked against the recorded hash and the run log |
| O2 | maintainer's directive of 2026-12-30, section 4B | The guard's current rules run on the facts from Parable, tree-sitter-bash, and mvdan/sh. The expected results stay the same, and so do the rules where possible. The file says what has to be adapted, which code could be removed, and whether each different answer comes from the reading or from a rule | — | exemption claimed | none: a throwaway prototype outside the repository, measured by the guard's own tests |
| O3 | maintainer's directive of 2026-12-30, sections 4A, 4C, 4D, and 4F | Each approach has a result on the same commands as today's guard, or a written reason it was dropped | — | exemption claimed | none: a research file |
| O4 | maintainer's directive of 2026-12-30, section 4E | Each protected operation has the seven answers the directive lists: the outcome, who may do it, where it takes effect, whether it can be checked there, whether reading text can stop, what the guard still does, and what remains | — | exemption claimed | none: a research file, checked against the accepted records |
| O5 | maintainer's directive of 2026-12-30, section 6 | Past guard fixes and new variations are counted for each viable approach by what they needed: no change, a parser change, a rule change, or an exception for one command. The file also says whether one fix covers a class of cases, what regressed, and how much code wfctl still owns | — | exemption claimed | none: a research file |
| O6 | maintainer's directive of 2026-12-30, section 3 | Parable, tree-sitter-bash, bashlex, mvdan/sh, Dippy, Claude Code, Codex, and OpenCode each have a result, or a written reason they were dropped | — | exemption claimed | none: a research file |
| O7 | maintainer's directive of 2026-12-30, section 5 | Every count has its denominator, and the commands used to adapt a prototype are counted apart from the unseen ones | — | exemption claimed | none: a research file |
| O8 | AC1 | The issue records the direction the maintainer chose | — | escalated | none: see E2 |
| O9 | AC2, AC3, AC5, AC6, AC7, AC8, AC9, AC10 | Each criterion is met by the guard change or by its follow-up issues | — | escalated | none: see E1 |
| O10 | maintainer's directive of 2026-12-30, section 7 | Each viable approach, today's guard included, has its misses, false refusals, run-time limits, Bash and zsh behavior, speed, memory, failure behavior, distribution, license, upstream health, owned code, migration risk, and effect on interruptions | — | exemption claimed | none: a research file |
| O11 | maintainer's directive of 2026-12-30, section 9 | The brief answers the directive's nine questions. It gives a recommendation, the strongest alternative, what would change the recommendation, and the follow-up work, and keeps measured results, estimates, and proposals apart | — | exemption claimed | none: a research file and a chat brief |
| O12 | maintainer's directive of 2026-12-30, section 5 | Each case set the directive lists has a result or a stated gap, including broken and very large input, and a parser that fails, times out, or is missing | — | exemption claimed | none: a research file |
| O13 | AC4 | The comparison of the parsers is recorded | — | exemption claimed | none: delivered by PR #1474, and extended by this file |

## Cases

None.

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | no: the change adds no check. The research measures this failure in each approach |
| P2 silence reads as success | no: no step or file is read |
| P3 presence stands in for the condition | no: no code reads the research file |
| P4 two components disagree | no: no component changes |
| P5 gate trusts an input the actor can change | no: no gate changes |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step ships |
| P8 second host behaves like the first | no: nothing runs |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: the change adds no file that code parses for a value |
| P11 instructions contradict the code | no: the research file isn't an agent instruction |

## Escalations

- E1  This branch is research only, so the criteria in O9 stay unmet. Decides: maintainer, on whether this PR may leave them open. Held: the PR says "Part of #1128" and doesn't close the issue.
- E2  The maintainer reopened the direction on 2026-12-30 and needs this research to choose one. Decides: maintainer. Held: any guard change. This PR doesn't wait for it.

## Assumptions

- The diff changes only the research file and the release note. Any other file voids the claim.

## Completion criteria

- The five `wfctl verify` commands and the six required checks pass.
- The research file covers O1 to O7 and O10 to O12.
- The code review group confirms the change has no runtime or agent-facing effect, and the maintainer confirms it at the PR.
- The PR body's section for validation states the claim.
- The maintainer answers E1.

## Assessment

Verdict: adequate

Reviewed: test-plan.md (planned part) a99d9df70949a3caa54e60521b1b400bdc8776f3 on 2026-12-30T04:32Z

The first assessment found 5 gaps, TR-001 to TR-005, after the comparisons had run. This version fixes them.

## Open clarifications

None.

## Implementation

Pending: implementation hasn't started.
