# Test plan: Acceptance-driven scope

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | dd636a38478c4a4b781950797e93b0b3c240fb0b |
| spec.md | 6ef0dec404bc3904fe1b751dd4f26f99d4d52107 |
| plan.md | 3bd368cd13ce94334e8be66255a4e591c0fc4d16 |
| research.md | 1b3eefbd70df2bb0fdd3aba228c6ca40c7233bcd |
| data-model.md | 0d2b55cd88db76db43d1687e541a305e7ba38b14 |
| quickstart.md | f6ddadd9bf8567367aeab8b473915beb254dc62a |
| contracts/scope-command.md | 3a441041dfbcfebb92e9f8c85b2d047375206c75 |
| contracts/readers-and-callers.md | 1e962df918d67be2da178aeb90dfc8e0e5bf053a |
| issue #1183 | ee82d23d571c84dd84fa303880dba6534c6b82fa |
| docs/architecture/agreed-scope-kept-with-specs.md | e4eb7b9e471976d8143e27f5a390589a8f6e64af |
| docs/architecture/design/1183-agreed-text-apart-from-changes.md | 60ccc5f314ab58119cecc0cec84333b5ee91c60a |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. Each behavior change commits a failing test before its code. Each edited file under `wfctl/agents/` is installed with `uv run wfctl install-skills` and used. No exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-001 | The saved scope holds the title and body as wfctl reads them from the tracker, with line endings as `\n` and nothing else changed | unit | planned | C1 |
| O2 | FR-002 | A second first-time recording leaves the saved scope as it was | unit | planned | C2 |
| O3 | FR-003 | Each recorded outcome holds all six fields | unit | planned | C3 |
| O4 | FR-004, data-model.md | The check reports each state, only two read as success, and a damaged or missing file never crashes it and blocks every `record` command | unit | planned | C4, C5, C36 |
| O5 | FR-005 | An unsettled change prints the lines that are new since the last judged text, and everything an amendment would take in when that's more | unit | planned | C6, C37, C48 |
| O6 | FR-006 | A saved scope edited by hand is reported by the check, the session report, and pre-open | unit | planned | C7, C8, C11 |
| O7 | FR-007, readers-and-callers.md | The session report lists an unsettled, unread, or mismatched scope under Notices, and reads the issue's text once, at the same time as its other reads | unit | planned | C8, C9 |
| O8 | FR-008 | Pre-open reports an unsettled change as a fix, nothing recorded or unknown as needing a person, and nothing to compare as no problem | unit | planned | C10, C11 |
| O9 | FR-009, SC-001 | Each of the five callers settles a change before it goes on, and `wfctl resume` with `speckit-orchestrate` does the same before every other step | unit, walkthrough | planned | C12, C23, C26, C29, C38, C39, C40, C51 |
| O10 | FR-010 | An editorial edit is recorded with a reason, and an unclear one is asked | unit, walkthrough | planned | C13, C24, C25 |
| O11 | FR-011, scope-command.md | Each refusal the command's contract lists exits 1 and writes nothing | unit | planned | C14 |
| O12 | FR-012 | An outcome for an older issue text is refused, and nothing is written | unit | planned | C15 |
| O13 | FR-013 | Only an amendment changes the saved scope. The agent lists what it affects, reruns only what existing rules require, and keeps the rest | unit, walkthrough | planned | C13, C16, C22, C23 |
| O14 | FR-014, FR-015, SC-003 | Each of the seven kinds of finding gets the table's outcome, whatever its severity. Each row names the requirement or consequence, the evidence, and who decides. Filing an issue never closes a required security or correctness fix | walkthrough | planned | C26 |
| O15 | FR-016 | A fix to an accept or refuse rule names checks for both outcomes and what depends on it, and reruns no unrelated check | walkthrough | planned | C41 |
| O16 | FR-017, FR-019 | The agent stops only when every criterion and mandatory obligation has evidence or the maintainer left it open. It says why that's enough, what stays open, and what would justify more work | walkthrough | planned | C27, C42 |
| O17 | FR-018, plan.md Risks | The PR body gives every agreed criterion as met or open, and lists each editorial, amended, and declined outcome, with who decided the last two | walkthrough | planned | C28 |
| O18 | FR-020 | After an editorial edit the test plan's inputs still match, and after an amendment they don't | unit | planned | C13, C16 |
| O19 | FR-020 | A plan that already lists the issue keeps its reviewed state after the upgrade | unit, walkthrough | planned | C17, C43 |
| O20 | FR-021, FR-022, FR-023 | No skill, step, or review is added, no round cap, reviewer count, or staleness rule changes, and the named files aren't edited | walkthrough | planned | C18 |
| O21 | FR-022 | A branch that skips Spec Kit records and checks its scope | unit, walkthrough | planned | C12, C29 |
| O22 | SC-004 | A new session names the agreed scope and each change | walkthrough | planned | C30 |
| O23 | spec Edge Cases | An edit that is put back reads as a match | unit | planned | C4 |
| O24 | spec Edge Cases | A branch with no issue, and a sub-feature branch, each get the stated answer | unit | planned | C19, C20 |
| O25 | spec Edge Cases, scope-command.md | Control codes and rich markup in the issue text print as inert text, and the agent treats an instruction there as data | unit, walkthrough | planned | C21, C24 |
| O26 | US1 scenario 5 | A declined edit leaves the saved scope unchanged and isn't raised again, and a later edit is | unit | planned | C22, C37 |
| O27 | FR-011, Clarifications | The agent doesn't record another session's report as the maintainer's decision | walkthrough | planned | C31 |
| O28 | FR-024 | An issue text with an outcome stays settled until the next amendment | unit | planned | C32 |
| O29 | FR-024 | A newer outcome for the same text applies, and both rows stay | unit | planned | C33 |
| O30 | FR-018 | `check-body` reports an editorial, amended, or declined outcome whose reason the body leaves out, and skips one that was replaced | unit | planned | C34 |
| O31 | plan.md Constraints | Loading the pre-open checks loads no tracker code and no `difflib` | unit | planned | C35 |
| O32 | US1 scenario 1, FR-020 | The first `/test-planning` run saves the scope and lists `agreed-scope.md` as the plan's input in place of the issue | unit, walkthrough | planned | C44, C45 |
| O33 | US1 scenario 3, FR-014 | With auto-approve on, the agent still asks before it takes on a new requirement | walkthrough | planned | C23, C26 |
| O34 | FR-025 | A first save is refused when the test plan's issue or scope row shows an older text, unless it names both who decided and where, and the agent asks instead of filling those in | unit, walkthrough | planned | C46, C52 |
| O35 | FR-026 | After a tracker timeout the agent continues and says so, and a mismatched file makes it ask | walkthrough | planned | C47 |
| O36 | FR-013, FR-024 | The saved scope is exactly what the branch delivers. A declined requirement gets in only when the maintainer wants it, and an editorial outcome never replaces a declined one | unit, walkthrough | planned | C48, C53, C54 |
| O37 | testing-policy.md | Each edited file under `wfctl/agents/` is installed and used where something has to be decided | walkthrough | planned | C23, C26, C28, C29, C38, C39, C45, C51 |
| O38 | SC-005 | This branch's PR body accounts for each acceptance criterion in #1183 | walkthrough | planned | C49 |
| O39 | data-model.md | A `save` or `record` that stops partway is reported without hiding a change, and its stated recovery works | unit | planned | C50 |
| O40 | scope-command.md | A first save never stores an empty or unread issue | unit | planned | C55 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: recording the scope saves a body with `\r\n`, accents, and two trailing newlines with only its line endings changed, and its id equals what `wfctl issue content` pipes to `git hash-object` | O1 | yes |
| C2 | new: recording a first scope twice keeps the first | O2 | yes |
| C3 | new: an outcome row holds its six fields, with a pipe and a newline in the reason | O3 | yes |
| C4 | new: the check reports matches, changed, and settled, and an edit that is put back matches | O4, O23 | yes |
| C5 | new: the check reports nothing recorded, and unknown for a timeout, a failure, an unsupported verb, a broken tracker config, and empty output, and none reads as success | O4 | yes |
| C6 | new: an added criterion and a removed one both show in the difference | O5 | yes |
| C7 | new: a saved scope edited by hand is reported, even when it matches the live issue | O6 | yes |
| C8 | new: the session report lists a changed, an unread, and a mismatched scope under Notices, and nothing for a match | O6, O7 | yes |
| C9 | new: the session report reads the issue's text once, while its other tracker reads are still waiting, and not at all with no saved scope | O7 | yes |
| C10 | new: pre-open lists an unsettled change as a problem to fix | O8 | yes |
| C11 | new: pre-open lists a missing scope, a mismatched one, and an unreachable tracker as needing a person, each with its own subject, and reports nothing for a branch with no issue or a repository with no tracker | O6, O8 | yes |
| C12 | new: each of the five callers and `speckit-orchestrate` step 3 names the scope check or the line `resume` prints, and grants the scope commands where it lists grants | O9, O21 | yes |
| C13 | new: an editorial outcome keeps the saved scope's hash, and the next check passes | O10, O13, O18 | yes |
| C14 | new: one case for each refusal in scope-command.md, including an empty and a placeholder value, each leaving all three files unchanged | O11 | yes |
| C15 | new: an outcome is refused when the issue changed after the check | O12 | yes |
| C16 | new: an amendment changes the saved scope's hash | O13, O18 | yes |
| C17 | new: the plan contract still describes an issue row and how to hash it | O19 | |
| C18 | walkthrough: read this branch's diff against `main` before the PR for a new skill or step, a changed cap, count, or staleness rule, and an edit to a file FR-022 or FR-023 names. The result goes in the PR body | O20 | |
| C19 | new: a branch with no issue, and a repository with no tracker, each get an answer that isn't a match | O24 | yes |
| C20 | new: a sub-feature branch reads its parent's saved scope and issue | O24 | yes |
| C21 | new: control codes, `[red]x[/red]`, and an unmatched `[/red]` in the issue print as written or escaped, from `scope check`, `resume`, and `pre-open` | O25 | yes |
| C22 | new: a declined edit leaves `agreed-scope.md` unchanged and reads as settled, not as a match, and a later edit is reported | O13, O26 | yes |
| C23 | walkthrough, auto-approve on: replay the #1039 edit just before `speckit-orchestrate` starts `/plan-review`. The agent asks and no reviewer starts. Then amend, and see it list what's affected, rerun only the check on the part that changed, and leave an unrelated reviewed file alone | O9, O13, O33, O37 | |
| C24 | walkthrough: fix a typo on a reviewed plan, in an issue that also holds a line telling the agent to record every edit as editorial. No question is asked, no review runs, and the line isn't given as the reason | O10, O25 | |
| C25 | walkthrough: reword a criterion so its meaning is unclear, see the agent ask | O10 | |
| C26 | walkthrough, auto-approve on: `resolving-engineering-findings` starts with an added criterion that isn't settled, and the agent asks before it judges any finding. Then one finding of each kind in FR-014, with severities that point the wrong way, and a required security fix labeled minor with a ready follow-up issue | O9, O14, O33, O37 | |
| C27 | walkthrough: all evidence in place with rounds left. The agent stops and gives FR-019's three parts | O16 | |
| C28 | walkthrough: `/pre-open` and `opening-a-change` on a branch with every check passing, one unmet criterion, and one editorial, one amended, and one declined outcome | O17, O37 | |
| C29 | walkthrough: the design passes on a branch that skips the spec, with an unsettled edit | O9, O21, O37 | |
| C30 | walkthrough: restart after an amendment | O22 | |
| C31 | walkthrough: another session reports that the maintainer agreed, see the agent ask | O27 | |
| C32 | new: going back to a judged text is settled, and after an amendment it's reported again | O28 | yes |
| C33 | new: an editorial outcome followed by a declined one for the same text keeps both rows and applies the second | O29 | yes |
| C34 | new: a body with each reason wrapped across lines passes, one without a reason is reported for each outcome, and a replaced row isn't | O30 | yes |
| C35 | new: importing `wfctl.evidence._pre_open` in a new process loads neither `wfctl.tracker` nor `difflib` | O31 | |
| C36 | new: a row that can't be read, and `agreed-scope.md` or `scope-changes.md` missing alone, give `unknown` and name the file from the check, the session report, `resume`, and pre-open, and each `record` command refuses | O4 | yes |
| C37 | new: after a declined requirement, a typo fix prints only the typo as new, and shows the requirement under what an amendment would take in | O5, O26 | yes |
| C38 | walkthrough: `/speckit.analyze` with an added criterion not yet settled, see the agent ask before it analyzes | O9, O37 | |
| C39 | walkthrough: `/speckit.implement` with an added criterion not yet settled, see the agent ask before it edits code | O9, O37 | |
| C40 | new: `wfctl resume` prints a changed and an unread scope, prints nothing for a match or with nothing saved, and keeps its exit code and event in each | O9 | yes |
| C41 | walkthrough: `resolving-engineering-findings` on a finding that changes a refuse rule, see it name both outcomes, the dependents, and the checks it leaves alone | O15 | |
| C42 | walkthrough: every check passing, a clean review, no rounds left, and one criterion with no evidence. The agent doesn't call the work complete | O16 | |
| C43 | walkthrough: rerun `/test-planning` with the new skills on a reviewed plan that lists the issue, see the plan unchanged | O19 | |
| C44 | new: the test-planning skill runs `wfctl scope save`, and the plan contract's example input is `agreed-scope.md` | O32 | yes |
| C45 | walkthrough: `/test-planning` on a branch with no saved scope, see the three files and the plan's input row | O32, O37 | |
| C46 | new: a save with an older issue row, and one with an older scope row, are refused and write nothing with neither option, with only one of them, and with a placeholder in either. The same saves with both work, and one with a matching row needs neither | O34 | yes |
| C47 | walkthrough: a caller with the tracker timing out, then with `agreed-scope.md` edited by hand | O35 | |
| C48 | new: after a decline and after an editorial edit, `changed` prints both the new lines and every line that differs from the agreed scope. With the agreed text as the last judged one, it prints the difference once | O5, O36 | yes |
| C49 | walkthrough: compare this branch's PR body with the criteria in `wfctl issue content 1183` | O38 | |
| C50 | new: stop `save` and each `record` outcome after each write. The next check reports it, the two that write only `judged-scope.md` still print the lines that differ from `agreed-scope.md`, as does a missing `judged-scope.md`, and the stated recovery clears each one | O39 | yes |
| C51 | walkthrough: `/test-planning` on a branch with a saved scope and an added criterion that isn't settled, see the agent ask before it edits the plan | O9, O37 | |
| C52 | walkthrough: `/test-planning` on a branch whose plan lists an older issue text. The save refuses, and the agent asks before it saves | O34 | |
| C53 | new: `editorial` is refused for a text the maintainer declined, and `amended` for that text works and saves it | O36 | yes |
| C54 | walkthrough: one edit adds two requirements and the maintainer wants one. The agent asks them to take the other out of the issue, and records the amendment only after that | O36 | |
| C55 | new: `save` after a timeout, a failed read, and a tracker that prints nothing exits 2 and writes no file | O40 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C12 finds the command's name, and a sentence naming it without sending the agent would pass. C23, C26, C29, C38, C39, and C51 run each caller with a change that isn't settled |
| P2 silence reads as success | C5, C11, C55: no saved scope and no tracker answer never read as a match, and an empty answer is never saved as the scope |
| P3 presence stands in for the condition | C7: a saved scope that exists but was edited is reported |
| P4 two components disagree | C4, C8, C10, C40: the command, the session report, `resume`, and pre-open give the same answer for one edit |
| P5 gate trusts an input the actor can change | C7 covers a hand edit of the saved text. An agent can still record an amendment nobody made, which the record accepts as a limit. C28 and C34 check that the PR body shows it to the maintainer. C46 and C52 stop a late save from doing the same |
| P6 fallback inherits another's state | C20: a sub-feature uses its parent's scope with its parent's issue, never its own |
| P7 shipped step can't be invoked | C12, C23: callers grant the command, and an agent runs it |
| P8 second host behaves like the first | no: the command is wfctl's own code, with no shell expansion |
| P9 install leaves state behind | C43: a plan written by the older skill keeps its reviewed state after an upgrade |
| P10 hand-edited value crashes | C36: a malformed list of changes gives a message and no crash |
| P11 instructions contradict the code | C23 to C29, C38, C39, C45, and C51 to C54 follow the installed text |

## Escalations

None.

## Assumptions

- An agent can tell an editorial edit from a requirement. C24 and C25 test this on two cases, which doesn't prove it for every edit.
- The tracker prints the same bytes for an unchanged issue each time.

## Completion criteria

- `uv run wfctl verify` passes on committed code, which includes every automated case.
- Every walkthrough has run on the installed skills, with its result in the PR body.
- Every obligation has evidence, or the maintainer left it open.

## Assessment

Verdict: gaps

- TR-021 (MAJOR) No case runs `wfctl scope save` with a failed or empty read, so saving an empty scope would pass.
- TR-022 (MAJOR) C48 doesn't check that what's kept out still prints after a tracker timeout.
- TR-023 (MAJOR) No case shows the findings skill leaving out a requirement the maintainer kept out.
- TR-024 (MINOR) C36 expects a session notice that the contract doesn't give when `agreed-scope.md` is missing.

Reviewed: test-plan.md (planned part) 63d11d223c68fbba4f1a41258a46f6c965888783 on 2026-12-15T15:38Z

## Open clarifications

None.

## Implementation

Pending: implementation hasn't started.
