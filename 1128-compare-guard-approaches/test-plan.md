# Test plan: Compare the ways the worktree guard could decide what to refuse

Route: no-spec
Depth: exemption claim

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 6354f84108714f61ba43502e3253033460e8b213 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| maintainer's directive of 2026-12-30, kept in the branch's private state folder | eb6e99ab2b7698ec3066c0e41aabd2f4ec2dc587 |
| maintainer's second directive of 2026-12-30, kept in the same folder | 4d7b5af9cd2b3193344f5e3875bb8fb635d24466 |
| maintainer's conditions of 2026-12-30 for the review round, kept in the same folder | cd5058e78d2c0b6b0fe5824a16033e97bcb27023 |
| maintainer's approval of 2026-12-31 for the parser evaluation's PR, kept in the same folder | 73e845fc97d9a6e304a204708a9b014e4fcb6112 |
| maintainer's directive of 2026-12-31 that stopped #1499, kept in the same folder | 5cd92e90be34e18962abf2f2563b26e6ab717832 |
| maintainer's approval of 2026-12-31 for #1418 and the corrected evaluation, kept in the same folder | 75e1a2674ee938b81bea5e77b2a6e285a5f65d49 |

## Policy

`docs/architecture/testing-policy.md` applies. The change claims its exemption for a change with no runtime or agent-facing effect. The branch's first PR, #1482, added `docs/architecture/scans/1128-comparison.md` and `changes/1128.none.1.md`, and has merged. Its second PR adds `docs/architecture/scans/1128-shell-parsers.md` and `changes/1128.none.2.md`. Neither changes anything under `wfctl/`.

These checks still run:

1. The five commands `wfctl verify` runs: the test suite, `ruff`, `mypy`, the release note check, and the import check.
2. The six checks `main` requires before a merge.
3. `wfctl arch check` on the research file.

This plan was written before any comparison ran. O1 to O7 and O10 to O12 list what the research has to show, so a reviewer can tell a skipped experiment from one that wasn't needed. O10 to O13 and the wider O2, O5, and O6 were added after the comparisons ran, when the testing review found that the plan left out parts of the directive.

O14 to O18 were added later still. O14 to O17 cover the maintainer's second directive, and were added after the launch check was scored and the live session ran. O18 covers the conditions the maintainer set for the review round. O19 to O23 cover the second PR, and were added on 2026-12-31 after the evaluation was written. O23 changed and O24 to O26 were added later that day, when the maintainer stopped #1499 and approved the corrected evaluation. The assessment below was made before O14 to O26 existed, so it doesn't cover them.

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
| O8 | AC1, E2 answered (maintainer, issue #1128 comment 8238114742) | The issue records the direction the maintainer chose | — | exemption claimed | none: the issue's text |
| O9 | AC2, AC3, AC4, AC5, AC6, AC7, AC11 | Each criterion is met by the guard change or by its follow-up issues | — | escalated | none: see E1 |
| O10 | maintainer's directive of 2026-12-30, section 7 | Each viable approach, today's guard included, has its misses, false refusals, run-time limits, Bash and zsh behavior, speed, memory, failure behavior, distribution, license, upstream health, owned code, migration risk, and effect on interruptions | — | exemption claimed | none: a research file |
| O11 | maintainer's directive of 2026-12-30, section 9 | The brief answers the directive's nine questions. It gives a recommendation, the strongest alternative, what would change the recommendation, and the follow-up work, and keeps measured results, estimates, and proposals apart | — | exemption claimed | none: a research file and a chat brief |
| O12 | maintainer's directive of 2026-12-30, section 5 | Each case set the directive lists has a result or a stated gap, including broken and very large input, and a parser that fails, times out, or is missing | — | exemption claimed | none: a research file |
| O13 | issue #1128, additional criterion 1 | The comparison of the parsers is recorded | — | exemption claimed | none: delivered by PR #1474, and extended by this file |
| O14 | maintainer's second directive of 2026-12-30, section 1 | One live session covers approval, rejection, delay, cancellation, concurrent requests, subagents, auto mode, a command the user types, and a crash. The file keeps what is documented, observed, and assumed apart, and says that the launch check was replayed on the session's records and didn't run live | — | exemption claimed | none: a research file, checked against the session's private log |
| O15 | maintainer's second directive of 2026-12-30, sections 2 and 6 | The leading design keeps no approval state. It is scored as one design on both sets of commands, beside today's guard and the cut-down guard. The file says that both sets informed the choice of design, so neither one validates it, and names the protections the scores leave out | — | exemption claimed | none: a throwaway prototype outside the repository |
| O16 | maintainer's second directive of 2026-12-30, sections 3 and 4 | Past guard defects are sorted by cause. The file says what each agent host, Git, and GitHub already enforce, and gives a result for each alternative or a written reason it was dropped | — | exemption claimed | none: a research file |
| O17 | maintainer's second directive of 2026-12-30, section 5 | Each list of program names the recommendation keeps has its reason, its limits, and its size beside today's list | — | exemption claimed | none: a research file |
| O18 | maintainer's conditions of 2026-12-30 for the review round | The file names PR #1474, says how its direction differs, and says the architecture decision is pending. It says the launch check shows how a command was launched and not that a person approved it. It keeps prototype results apart from expected production outcomes, and records the undocumented launch dependency, the macOS gap, and the prerequisites for building anything | — | exemption claimed | none: a research file |
| O19 | AC8 | The file says which of the guard's responsibilities belong where the action takes effect, which to existing parsing software, and which to wfctl's own rules | — | exemption claimed | none: a research file, finding 1 |
| O20 | AC9 | The parsing that's still needed has a recommendation backed by measured results | — | exemption claimed | none: a research file, findings 2 to 6 |
| O21 | AC10 | The custom parsing the guard keeps has a justification, with evidence on existing software | — | exemption claimed | none: a research file, finding 6 |
| O22 | issue #1128, the six evaluation items | Each item has a coverage row with a result or a stated gap | — | exemption claimed | none: a research file, rows 1 to 6 |
| O23 | maintainer's approval of 2026-12-31 | The file keeps the 15 newly allowed commands as a limitation of the `shfmt` design, and labels #1499's figures as trial results of stopped work | — | exemption claimed | none: a research file, checked against the saved results |
| O24 | maintainer's approval of 2026-12-31, section 4 | The file says #1499 was stopped and why, recommends neither of its rules, and gives the revised order: #1418's design first, with every other guard change on hold. The rejected parsers and the limits stay in the file | — | exemption claimed | none: a research file, findings 2 and 6 |
| O25 | maintainer's approval of 2026-12-31, success criteria | The file keeps measured results apart from projections | — | exemption claimed | none: a research file, limit 4 and finding 5 |
| O26 | issue #1128, evaluation item 5 | Beside what each option saves, the file gives the must-refuse commands it would miss, and what today's guard already misses | — | exemption claimed | none: a research file, findings 1 and 5 |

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

- Each PR's diff changes only its research file and its release note. Any other file voids the claim.

## Completion criteria

- The five `wfctl verify` commands and the six required checks pass.
- `1128-comparison.md` covers O1 to O7, O10 to O12, and O14 to O18. `1128-shell-parsers.md` covers O19 to O26.
- The code review group confirms the change has no runtime or agent-facing effect, and the maintainer confirms it at the PR.
- The PR body's section for validation states the claim.
- The maintainer answers E1.

## Assessment

Verdict: adequate

Reviewed: test-plan.md (planned part) a99d9df70949a3caa54e60521b1b400bdc8776f3 on 2026-12-30T04:32Z

The first assessment found 5 gaps, TR-001 to TR-005, after the comparisons had run. This version fixes them.

## Open clarifications

- E1 answered: maintainer: open the PR as "Part of #1128", and keep #1128 open with all outstanding acceptance criteria preserved (reply in the #1128 session, 2026-12-30)
- E2 answered: maintainer: wfctl enforces a protected action where it takes effect whenever that's practical, and prefers established software for reading shell syntax (issue #1128 comment 8238114742, 2026-12-30, confirmed in this branch's session on 2026-12-31)

## Implementation

The second PR adds one research file and one release note, so it has no cases to write. The code review group confirmed the exemption at 01980963, and the maintainer confirms it at the PR.
