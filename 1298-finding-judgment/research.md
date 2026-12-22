# Research: Agents judge review findings soundly and report them briefly

## 1. One set of checks for code, plan, and testing reviews

Decision: put every new check in `_findings.py`, in `shape_problems`, `rule_problems`, and `decision_fields`.

Rationale: `_rounds.py` already calls those three functions for plan and testing review rounds (lines 344, 356, 451, 499, and 506), so a check added there reaches all three review types. C75 is a plan review case, so its MINOR finding goes through the same refusal as a code review finding.

Alternatives considered: a separate check in `_rounds.py`. We didn't choose this because the two copies would drift, which is failure family P4.

The one change `_rounds.py` needs is resolving `origin_commit` against the branch's commits, which it already loads for `commits`. A helper in `_findings.py` does it for both callers.

plan.md § Where the checks run replaces this decision's placement. The new checks go in `judgment_problems`, which only the two write paths call, since a check in `shape_problems` or `rule_problems` would also run when a stored entry is read back and refuse every record written before the change.

## 2. A finding with no disposition

Decision: the record always has a disposition, so "no disposition yet" is a state of the conversation report, not of the table.

Rationale: `shape_problems` already refuses a row without `disposition` as text. A finding the agent hasn't settled appears in the maintainer's report as waiting, and the reference file asks for its materiality there. The record's consequential set is `rejected`, `unverified`, `deferred`, and `escalated`.

## 3. How C65's required review shows

Decision: the guidance tells the agent to take the groups owing commits from wfctl's output and start them without asking, and to ask only about a discretionary round.

Rationale: wfctl already knows which groups have unreviewed commits. The worktree guard lists them when it refuses `gh pr create`, and `wfctl status` names `/fanning-out-code-review` while any group owes commits. C65's agent bundled the required security review with an optional round in one question, so the required part waited. The text fix separates the two in `fanning-out-code-review` and in the reference's report shape. wfctl can't stop an agent from asking, so that part stays prose delivered where it binds.

## 4. Items 13 and 16 to 19 on the current code

| Item | Holds | Evidence |
| --- | --- | --- |
| 13 | yes | `pre-open/SKILL.md` lines 21 - 24 read the criteria from the live issue when nothing is saved, before any `wfctl scope check` |
| 14 | fixed | `tests/test_resolving_findings_skill.py::test_the_core_grants_every_command_and_file_tool_it_tells_the_agent_to_use` passes at a5c2ee9c |
| 15 | fixed | `tests/test_scope.py::test_nothing_saved_and_an_unread_issue_prints_no_save_to_run` passes at a5c2ee9c |
| 16 | yes | `agreed-scope.md` line 57 lets every step but `/test-planning` continue when the issue can't be read before the first save |
| 17 | yes | `commands/plan-review.md` section 3's write list names only the `rejected`, `stands`, and `deferred` lines under `## In Flight`, while `agreed-scope.md` line 111 asks for an `In Flight` entry recording the scope outcome |
| 18 | yes | the same list doesn't name the `judged-scope.md` deletion that `agreed-scope.md` line 34 asks for |
| 19 | yes | `test-planning/SKILL.md` step 2 reads `agreed-scope.md` with no condition, while step 1 says a branch with no issue saves nothing |

Items 17 and 18 were checked against the text at 4c1fe79f before round 005.

## 5. The #1183 contracts

Decision: edit `contracts/scope-command.md` and `contracts/readers-and-callers.md` in `/home/pfms/wfctl-specs/1183-acceptance-driven-scope/`, and commit them to `specs-trunk` as `specs(1183):`.

Rationale: the maintainer approved updating both in this issue on 2026-12-21, and #1298's tenth criterion is read against them. The folder belongs to #1183, so its commit names #1183.

## 6. The C76 copy

Decision: restore the paragraph from `tasks.md` at 0c8376cb, lines 14 - 19, in `replays/1183-command-track/tasks.md`, leaving out T063 and T064.

Rationale: the case defines its copy as the branch's files on 2026-12-15, and its notes say only T063, T064, and the line about T064 were removed. The paragraph that holds `wfctl/agents/` until #1182 merges was dropped as well, which left the expected result resting on a rule the copy didn't contain.
