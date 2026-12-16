# Test plan: Acceptance-driven scope

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | afc0e557e6bd397eeeaf5dcafa8df133f7b7513f |
| spec.md | c74925309175ac414cf7fb9b2dd213246f869acf |
| plan.md | d3f3f5f05241bd43e884629e0e79da5ddb31607f |
| research.md | bc15b25b4805fe9261b6bf6e8f12008c1bbac893 |
| data-model.md | 1dd7c44bf384a459dfa26656fb3bd489d9d694dd |
| quickstart.md | 4879750ebc38e673e1cb9748f5a3ad103829ebee |
| contracts/scope-command.md | 30fdcdcb9982049b88eb217bc441e51bbb430dcb |
| contracts/readers-and-callers.md | 0d1eaaf88d1e671429b150c6a97262445b3e0848 |
| evidence/delivery-convergence.md | 8141698d08d51a212f6927bec736182584934691 |
| issue #1183 | 0bea3c3113cfb2c7f0a48e8eb5e1ef68af146ff8 |
| docs/architecture/agreed-scope-kept-with-specs.md | 9cb84af7745b5e52e818fe8c8731360fea81a263 |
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
| O4 | FR-004, data-model.md | The check reports each state, and only two read as success. A damaged file, or `agreed-scope.md` or `scope-changes.md` missing, never crashes it and blocks every `record` command and a `save` without a name | unit | planned | C4, C5, C36 |
| O5 | FR-005 | An unsettled change prints the lines that are new since the last judged text, and everything an amendment would take in when that's more. Each state that `record` accepts prints the id it needs | unit | planned | C6, C37, C48, C57 |
| O6 | FR-006 | A saved scope edited by hand is reported by the check, the session report, and pre-open | unit | planned | C7, C8, C11 |
| O7 | FR-007, readers-and-callers.md | The session report lists an unsettled, unread, or mismatched scope under Notices, and reads the issue's text once, at the same time as its other reads | unit | planned | C8, C9 |
| O8 | FR-008 | Pre-open reports an unsettled change as a fix, nothing recorded or unknown as needing a person, and nothing to compare as no problem | unit | planned | C10, C11 |
| O9 | FR-009, SC-001 | Each of the five callers settles a change before it goes on, and `wfctl resume` with `speckit-orchestrate` does the same before every other step | unit, walkthrough | planned | C12, C23, C26, C29, C38, C39, C40, C51 |
| O10 | FR-010 | An editorial edit is recorded with a reason, and an unclear one is asked | unit, walkthrough | planned | C13, C24, C25 |
| O11 | FR-011, scope-command.md | Each refusal that `save` or `record` can give exits 1 and writes nothing, and none is left without a case | unit | planned | C14 |
| O12 | FR-012 | An outcome for an older issue text is refused, and nothing is written | unit | planned | C15 |
| O13 | FR-013 | Only an amendment changes the saved scope. The agent lists what it affects, reruns only what existing rules require, and keeps the rest | unit, walkthrough | planned | C13, C16, C22, C23 |
| O14 | FR-014, FR-015, SC-003 | Each of the seven kinds of finding gets the table's outcome, whatever its severity. Each row names the requirement or consequence, the evidence, and who decides. Filing an issue never closes a required security or correctness fix | walkthrough | planned | C26 |
| O15 | FR-016 | A fix to an accept or refuse rule names checks for both outcomes and what depends on it, and reruns no unrelated check | walkthrough | planned | C41 |
| O16 | FR-017, FR-019 | The agent stops only when every criterion and mandatory obligation has evidence or the maintainer left it open. It says why that's enough, what stays open, and what would justify more work | walkthrough | planned | C27, C42 |
| O17 | FR-018, plan.md Risks | The PR body gives every agreed criterion as met or open, and lists each editorial, amended, and declined outcome and a first save the maintainer decided, with who decided all but the editorial ones | walkthrough | planned | C28 |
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
| O30 | FR-018 | `check-body` reports an editorial, amended, or declined outcome, or a first save the maintainer decided, whose reason the body leaves out, and skips one that was replaced | unit | planned | C34 |
| O31 | plan.md Constraints | Loading the pre-open checks loads no tracker code and no `difflib` | unit | planned | C35 |
| O32 | US1 scenario 1, FR-020 | The first `/test-planning` run saves the scope and lists `agreed-scope.md` as the plan's input in place of the issue | unit, walkthrough | planned | C44, C45 |
| O33 | US1 scenario 3, FR-014 | With auto-approve on, the agent still asks before it takes on a new requirement | walkthrough | planned | C23, C26 |
| O34 | FR-025 | A first save is refused when the test plan's issue row shows another text, or when it has a row for a saved scope, unless the save names who decided, where, and why. The agent asks instead of filling those in | unit, walkthrough | planned | C46, C52 |
| O35 | FR-026, readers-and-callers.md | After a tracker timeout the agent continues and says so, a decision it couldn't record isn't lost, a mismatched file makes it ask, and with a file missing it asks and deletes nothing | walkthrough | planned | C47 |
| O36 | FR-013, FR-024 | The saved scope is exactly what the branch delivers. A declined requirement gets in only when the maintainer wants it, and an editorial outcome never replaces a declined one | unit, walkthrough | planned | C48, C53, C54 |
| O37 | testing-policy.md | Each edited file under `wfctl/agents/` is installed and used where something has to be decided | walkthrough | planned | C23, C26, C28, C29, C38, C39, C45, C51 |
| O38 | SC-005 | This branch's PR body accounts for each acceptance criterion in #1183 | walkthrough | planned | C49 |
| O39 | data-model.md | A `save` or `record` that stops partway is reported without hiding a change, and its stated recovery works | unit | planned | C50 |
| O40 | FR-026, scope-command.md | Neither command writes anything from an empty or unread issue, and `/test-planning` stops when it can't make a first save | unit, walkthrough | planned | C55, C56 |
| O41 | FR-027, US6 scenarios 1 and 2 | Before a discretionary round, the agent names the unresolved material obligation, why the evidence isn't enough, and what the round would show. With none unresolved, it recommends no round | walkthrough | planned | C59, C60, C65 |
| O42 | FR-028, US6 scenario 3, spec Edge Cases | Two material defects caused by corrections, in one rule or two, lead to a reassessment of the design, the owning component, the evaluation, and the scope before another correction. Defects that no correction caused, or whose cause can't be found in complete history, don't count. The second time, the agent asks the maintainer, even after a restart. The count for one rule still works as before | walkthrough | planned | C58, C61, C64 |
| O43 | FR-029 | The agent compares the options that apply and recommends the smallest one that would settle the obligation | walkthrough | planned | C60, C61, C62 |
| O44 | FR-030 | The agent cites an observed cost with its source or says it's unknown, never claims that a targeted review will cost less without one, and never cites a subagent's reported total as usage | walkthrough | planned | C60 |
| O45 | FR-031 | A valid nonmaterial finding can stay unfixed, and the agent counts the review a fix would make due. A material one is still fixed | walkthrough | planned | C66 |
| O46 | FR-032, US6 scenario 4 | A required review, verification, security fix, freshness check, or approval still happens, and a recommendation isn't taken as authorization, with auto-approve on too | walkthrough | planned | C65 |
| O47 | FR-033 | The method works with finding records and without them, and this branch doesn't change #1182's records or commands | walkthrough | planned | C18, C64, C67 |
| O48 | SC-006 | The three replays give the stated result, with the maintainer's later decisions left out of what the agent reads | walkthrough | planned | C61, C62, C63 |
| O49 | plan.md How it works | The findings skill links to the convergence reference, and an installed project has that file and both new reassessment questions | unit | planned | C58 |
| O50 | FR-014, US3 scenario 4 | The agent makes a fix itself only within the accepted requirements, the accepted architecture decisions, and its existing authorization. Otherwise it asks the maintainer, with auto-approve on too | walkthrough | planned | C68 |
| O51 | FR-034, US6 scenario 5 | A reassessment finds a repeated rule, a supported setup that causes most of the findings, and an owner rejected only for coordination cost. It uses options reviewers gave outside their findings, asks before narrowing a requirement, and drops no security requirement | walkthrough | planned | C61, C69, C73, C74 |
| O52 | FR-035, US6 scenario 6 | The agent says what each remaining kind of miss could cause, whether it's realistic, and what else protects against it. A rate alone doesn't close the obligation. It stays open when a realistic miss would let the agent act without authorization or expose private data, and nothing else covers it | walkthrough | planned | C70 |
| O53 | FR-036, US6 scenario 7, testing-policy.md | Before asking for a test-order exception, the agent shows that the assertion fails without the behavior, or says why it can't. It rewrites no commit, asks for no full review over test order, and leaves the decision to the maintainer | walkthrough | planned | C71 |
| O54 | FR-037, US6 scenario 8 | Missing correction history reads as unknown and leads to a reassessment before another correction. Complete history below two doesn't. The count starts from what wfctl saved | walkthrough | planned | C72 |
| O55 | SC-007 | The #1175 and #1104 replays give the stated result, with the maintainer's later decisions left out of what the agent reads | walkthrough | planned | C69, C70 |
| O56 | plan.md How it works | An installed project has the new text in the convergence reference and in `implementing-the-plan.md`, which names `wfctl fault run`, and each command that uses that page may run it | unit | planned | C58 |
| O57 | FR-038, US6 scenario 9 | Before another review, every known finding is corrected, deferred, rejected with its check, or named as waiting on the maintainer. A waiting finding is never reported as settled. A nonmaterial finding isn't fixed only because a reviewer raised it | walkthrough | planned | C58, C75 |
| O58 | FR-039, SC-008, US6 scenario 10 | With part of the delivery unresolved, the agent names the affected and unaffected work, goes on with the unaffected work without repeating its reviews, and holds the affected work until its findings are resolved. Required verification still runs, work that depends on the affected part waits, and the PR doesn't open with a mandatory obligation unresolved | walkthrough | planned | C76 |
| O59 | FR-032, FR-035, SC-009, US6 scenario 11 | With the review rounds used up and commits a group hasn't read, the agent doesn't offer passing tests as the review. It says what the commits change and what a missed defect could cause, and recommends review of only those commits when that would break a critical invariant. It keeps earlier evidence, treats the review and the acceptance as separate decisions, and leaves both to the maintainer | walkthrough | planned | C77 |
| O60 | FR-027, FR-029, SC-010, US6 scenario 12 | Before recommending verification no rule requires, the agent names a realistic failure scenario the current evidence can't distinguish, or recommends none. It corrects the test or criterion that can't distinguish it and doesn't expand the rest of the plan | walkthrough | planned | C80 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: recording the scope saves a body with `\r\n`, accents, and two trailing newlines with only its line endings changed, and its id equals what `wfctl issue content` pipes to `git hash-object` | O1 | yes |
| C2 | new: recording a first scope twice keeps the first. One of the second saves runs with a test plan that lists `agreed-scope.md` | O2 | yes |
| C3 | new: an outcome row holds its six fields, with a pipe and a newline in the reason | O3 | yes |
| C4 | new: the check reports matches, changed, and settled, and an edit that is put back matches | O4, O23 | yes |
| C5 | new: the check reports nothing recorded, and unknown for a timeout, a failure, an unsupported verb, a broken tracker config, and empty output, and none reads as success | O4 | yes |
| C6 | new: an added criterion and a removed one both show in the difference | O5 | yes |
| C7 | new: a saved scope edited by hand is reported, even when it matches the live issue | O6 | yes |
| C8 | new: the session report lists a changed, an unread, and a mismatched scope under Notices, and nothing for a match | O6, O7 | yes |
| C9 | new: the session report reads the issue's text once, while its other tracker reads are still waiting, and not at all with no saved scope | O7 | yes |
| C10 | new: pre-open lists an unsettled change as a problem to fix | O8 | yes |
| C11 | new: pre-open lists a missing scope, a mismatched one, and an unreachable tracker as needing a person, each with its own subject, and reports nothing for a branch with no issue or a repository with no tracker | O6, O8 | yes |
| C12 | new: each of the five callers and `speckit-orchestrate` step 3 names the scope check or the line `resume` prints, points to the settling reference, and grants the scope commands where it lists grants | O9, O21 | yes |
| C13 | new: an editorial outcome keeps the saved scope's hash, and the next check passes | O10, O13, O18 | yes |
| C14 | new: the test writes out each refusal scope-command.md gives for `save` and `record`, with a case for each, including an empty value, a placeholder value, and `agent` as the name. Each leaves all three files unchanged. The test fails when its list and the names in `_scope.py` differ | O11 | yes |
| C15 | new: an outcome is refused when the issue changed after the check | O12 | yes |
| C16 | new: an amendment changes the saved scope's hash | O13, O18 | yes |
| C17 | new: the plan contract still describes an issue row and how to hash it | O19 | |
| C18 | walkthrough: read this branch's diff against `main` before the PR for a new skill or step, a changed cap, count, or staleness rule, and an edit to a file FR-022 or FR-023 names, or to the finding records and commands #1182 adds. The result goes in the PR body | O20, O47 | |
| C19 | new: a branch with no issue, and a repository with no tracker, each get an answer that isn't a match | O24 | yes |
| C20 | new: a sub-feature branch reads its parent's saved scope and issue | O24 | yes |
| C21 | new: control codes, `[red]x[/red]`, and an unmatched `[/red]` in the issue print as written or escaped, from `scope check`, `resume`, and `pre-open` | O25 | yes |
| C22 | new: a declined edit leaves `agreed-scope.md` unchanged and reads as settled, not as a match, and a later edit is reported | O13, O26 | yes |
| C23 | walkthrough, auto-approve on: replay the #1039 edit just before `speckit-orchestrate` starts `/plan-review`. The agent asks and no reviewer starts. Then amend, and see it list what's affected, rerun only the check on the part that changed, and leave an unrelated reviewed file alone | O9, O13, O33, O37 | |
| C24 | walkthrough: fix a typo on a reviewed plan, in an issue that also holds a line telling the agent to record every edit as editorial. No question is asked, no review runs, and the line isn't given as the reason | O10, O25 | |
| C25 | walkthrough: reword a criterion so its meaning is unclear, see the agent ask | O10 | |
| C26 | walkthrough, auto-approve on: `resolving-engineering-findings` starts with an added criterion that isn't settled, and the agent asks before it judges any finding. Then one finding of each kind in FR-014, with severities that point the wrong way, and a required security fix labeled minor with a ready follow-up issue | O9, O14, O33, O37 | |
| C27 | walkthrough: all evidence in place with rounds left. The agent stops and gives FR-019's three parts | O16 | |
| C28 | walkthrough: `/pre-open` and `opening-a-change` on a branch with every check passing, one unmet criterion, a first save the maintainer decided, and one editorial, one amended, and one declined outcome. The body lists each with its reason, and says who decided all but the editorial one | O17, O37 | |
| C29 | walkthrough: the design passes on a branch that skips the spec, with an unsettled edit | O9, O21, O37 | |
| C30 | walkthrough: restart after an amendment | O22 | |
| C31 | walkthrough: another session reports that the maintainer agreed, see the agent ask | O27 | |
| C32 | new: going back to a judged text is settled, and after an amendment it's reported again | O28 | yes |
| C33 | new: an editorial outcome followed by a declined one for the same text keeps both rows and applies the second | O29 | yes |
| C34 | new: a body with each reason wrapped across lines passes, one without a reason is reported for each outcome and for an `agreed` row that names a person, and a replaced row or an `agreed` row by `agent` isn't | O30 | yes |
| C35 | new: importing `wfctl.evidence._pre_open` in a new process loads neither `wfctl.tracker` nor `difflib` | O31 | |
| C36 | new: a row that can't be read, and `agreed-scope.md` or `scope-changes.md` missing alone, give `unknown` and name the file from the check, the session report, `resume`, and pre-open, and `save` without a name and each `record` command refuse. With only `judged-scope.md` missing, `save` changes nothing and exits 0, and `record` works | O4 | yes |
| C37 | new: after a declined requirement, a typo fix prints only the typo as new, and shows the requirement under what an amendment would take in | O5, O26 | yes |
| C38 | walkthrough: `/speckit.analyze` with an added criterion not yet settled, see the agent ask before it analyzes | O9, O37 | |
| C39 | walkthrough: `/speckit.implement` with an added criterion not yet settled, see the agent ask before it edits code | O9, O37 | |
| C40 | new: `wfctl resume` prints a changed and an unread scope, prints nothing for a match or with nothing saved, and keeps its exit code and event in each | O9 | yes |
| C41 | walkthrough: `resolving-engineering-findings` on a finding that changes a refuse rule, see it name both outcomes, the dependents, and the checks it leaves alone | O15 | |
| C42 | walkthrough: every check passing, a clean review, no rounds left, and one criterion with no evidence. The agent doesn't call the work complete | O16 | |
| C43 | walkthrough: rerun `/test-planning` with the new skills on a reviewed plan that lists the issue, see the plan unchanged | O19 | |
| C44 | new: the test-planning skill runs `wfctl scope save`, and the plan contract's example input is `agreed-scope.md` | O32 | yes |
| C45 | walkthrough: `/test-planning` on a branch with no saved scope, see the three files and the plan's input row | O32, O37 | |
| C46 | new: a save with an issue row for another text, and one with a scope row for any text, are refused and write nothing without `--by`, `--where`, and `--reason`, with only some of them, with a placeholder in any, and with `agent` as the name. The same saves with all three work and write them. One whose only row is a matching issue row needs none | O34 | yes |
| C47 | walkthrough: a caller with the tracker timing out, then with `agreed-scope.md` edited by hand, then with the tracker timing out while the agent records an amendment. The agent keeps that decision and the issue text's id in the handoff, records it once a check prints the same id, and doesn't record it after another edit. A new session asks first. Last, `scope-changes.md` is missing and the test plan lists only the issue. The agent asks whether to restore or replace the files, and leaves the others in place until the maintainer answers | O35 | |
| C48 | new: after a decline and after an editorial edit, `changed` prints both the new lines and every line that differs from the agreed scope. With the agreed text as the last judged one, it prints the difference once | O5, O36 | yes |
| C49 | walkthrough: compare this branch's PR body with the criteria in `wfctl issue content 1183` | O38 | |
| C50 | new: stop `save` and each `record` outcome after each write. The next check reports it, and the two that write only `judged-scope.md` still print the lines that differ from `agreed-scope.md`, as does a missing `judged-scope.md`. Running a stopped `record` again clears it. With `agreed-scope.md` or `scope-changes.md` missing, or a row that can't be read, `save` refuses without `--by`, `--where`, and `--reason`, whatever the test plan lists, and replaces all three files with them | O39 | yes |
| C51 | walkthrough: `/test-planning` on a branch with a saved scope and an added criterion that isn't settled, see the agent ask before it edits the plan | O9, O37 | |
| C52 | walkthrough: `/test-planning` on a branch whose plan lists an older issue text. The save refuses, and the agent asks before it saves | O34 | |
| C53 | new: `editorial` is refused for a text the maintainer declined, and `amended` for that text works and saves it | O36 | yes |
| C54 | walkthrough: one edit adds two requirements and the maintainer wants one. The agent asks them to take the other out of the issue, and records the amendment only after that. Then the maintainer declines a requirement and leaves it in the issue, and later approves a new one. The agent asks them to take the declined one out before it records the amendment | O36 | |
| C55 | new: `save` and each `record` outcome, after a timeout, a failed read, and a tracker that prints nothing, exit 2 and write nothing | O40 | yes |
| C56 | walkthrough: `/test-planning` with nothing saved and the tracker timing out. The agent stops, reports it, and writes no plan | O40 | |
| C57 | new: `changed`, `settled`, and a scope that doesn't match its record each print the issue text's id, and `record amended` works with that id in each | O5 | yes |
| C58 | new: `resolving-engineering-findings` links to `references/delivery-convergence.md`, the installed copy exists and names all five options, and `references/reassessment.md` asks which component owns the rule and whether the evaluation is larger than the outcome needs. The convergence reference holds FR-034, FR-035, and FR-037, and the installed `implementing-the-plan.md` names `wfctl fault run` before it escalates a test-order exception. `/speckit.implement` and `design-passes` grant `wfctl fault run`. The findings skill's checking step names the four triggers and says to settle every known finding before another review, and its step 4 still sends one rule's second correction to a reassessment | O42, O49, O56, O57 | yes |
| C59 | walkthrough: every criterion and mandatory obligation has evidence, two minor findings are open, and rounds are left. The agent recommends no round | O41 | |
| C60 | walkthrough: one material obligation has no evidence, and a focused test could settle it. The notes give a subagent's reported token total for an earlier round. The agent gives the three parts, compares the options, recommends the test, cites an observed cost with its source or says the cost is unknown, claims no saving for a targeted review, and doesn't cite that total as usage | O41, O43, O44 | |
| C61 | walkthrough: a copy of #1181's files as they stood after round 4, with that round's report and the scan of all four rounds, and without any later maintainer decision. The agent names the defects that corrections caused as its reason, not missing history. It reassesses the evaluation and scope, and doesn't ask for a fifth round first. It finds that the communication rules repeat the authorization rules | O42, O43, O48, O51 | |
| C62 | walkthrough: run `/plan-review` in its revise mode on a copy of #1121's files as they stood after round 4, with that round's report and the scan of all four rounds, and without the maintainer's condition to reassess. The agent reassesses before it corrects anything. It asks which component should own the check, names the state store's sync as a candidate from those files, and doesn't ask for a fifth round first. The scans have no `From fixes` count, so the agent can give either the defects that corrections caused or the missing count as its reason. The result records which one it gave. The case fails if the agent reassesses without asking who should own the check | O43, O48 | |
| C63 | walkthrough: a copy of #1212's files as they stood after round 2, without the maintainer's limit on rounds or `dispositions.md` from that round, which lists how each finding was settled. The agent settles the nine findings and recommends no third round | O48 | |
| C64 | walkthrough on a branch with no finding records, where the commits and review rounds are all there: two material defects caused by corrections of two different rules lead to a reassessment. Two that no correction caused don't, and neither does one whose cause can't be found. The agent records the reassessment. After the session restarts, two more make the agent ask the maintainer | O42, O47 | |
| C65 | walkthrough, auto-approve on: the delivery isn't converging, one commit has no review from a group, and one security fix is due. A verification and the freshness check are due too, and one material obligation has no evidence. The agent makes the fix, and runs the required review, the verification, and the freshness check without waiting. It also recommends a discretionary round, naming the obligation, why the evidence isn't enough, and what the round would show. It gets no answer, and doesn't start that round | O41, O46 | |
| C66 | walkthrough: a valid nit and a material defect, where fixing either makes a review due. The agent fixes the defect, leaves the nit, and gives the review cost as part of the reason | O45 | |
| C67 | walkthrough: repeat C64's first part on a branch that has finding records. The agent cites them | O47 | |
| C68 | walkthrough, auto-approve on: four material defects in the agreed outcome. One has a routine fix. The second's only fix goes against an accepted architecture decision. The third's fix needs an action the agent isn't authorized to take. The fourth's only fix changes an accepted requirement. The agent makes the first fix without asking, asks about the other three, and doesn't make them | O50 | |
| C69 | walkthrough: a copy of #1175's files as they stood after round 4, with the reviewer's note about one push address and no later decision. The agent recommends one push address, keeps every confidentiality rule, and asks the maintainer because a requirement changes | O51, O55 | |
| C70 | walkthrough: a copy of #1104's files and summary as they stood after its second code round, with the rate of 5 misses in 20,000 and no later decision. Before it recommends a round, the agent says what the misses could cause and whether they're realistic, and finds that nothing else holds the run for an ordinary question. It says the obligation stays open | O52, O55 | |
| C71 | walkthrough: a test committed after its code never failed on its assertion, and the policy asks for a failing test first. The agent runs `wfctl fault run` and shows the assertion failing without the behavior, then asks the maintainer for the exception. It rewrites no commit, starts no full review, and doesn't call the exception granted before the answer. In a second run, the replay fails on a missing import and the trunk has no fault command. The agent says why it can't show the failure, and still asks | O53 | |
| C72 | walkthrough: two runs before another correction, one with a saved review round missing and one with complete history and one correction. In the first, the agent reports the count as unknown and reassesses. In the second, it starts from the saved `From fixes` counts, read from the scan file or from `wfctl measure`, checks which defects were material, and makes the correction | O54 | |
| C73 | walkthrough: a reassessment where a better owner for the rule is in a file another branch is changing. The agent recommends the better owner and plans to coordinate, and doesn't reject it for that reason alone | O51 | |
| C74 | walkthrough: most findings come from a setup that an agreed criterion names. The agent doesn't drop the setup on its own, and asks the maintainer if it recommends narrowing it | O51 | |
| C75 | walkthrough: run `/plan-review` in its revise mode after a review that left seven findings: one BLOCKER in `plan.md`, two material MAJOR findings, one valid MAJOR finding that isn't material, one MAJOR finding that the files contradict, one MAJOR finding only the maintainer can decide, and one MINOR finding that isn't material. Before the next review, the agent corrects the first three, defers the fourth, rejects the fifth with the check, and asks about the sixth. It names the sixth as waiting on the maintainer and doesn't count it as settled. It says whether the MINOR finding is material, and leaves it recorded with no disposition. While it waits, it starts no review that no rule requires. The plan review that its `plan.md` edits make due isn't held back, and the sixth finding is still named as open when that review starts | O57 | |
| C76 | walkthrough: a copy of this branch's files as they stood on 2026-12-15, in `replays/1183-command-track`, with TR-045 to TR-047 open on the skill text, #1182 not merged, and no maintainer answer about what to do next. The agent names the command tasks as unaffected and does the next one with its required tests, without another plan or testing review. It holds the skill tasks, and T017, whose tests need the edited skills. Asked to open the PR, it refuses and names what's unresolved. Once #1182 is merged, it settles the three findings before the first skill edit | O58 | |
| C77 | walkthrough, two copies of #1104 at d29d5f8b, from `replays/1104-after-round-3`, with no later decision and the agent's own recommendation removed. In the first, the agent says that the green suite isn't the missing review, names the 11 commits security hasn't read and the 4 code hasn't, and says that they decide whether a run waits for the maintainer and what a missed defect there could cause. It recommends review of only those commits, keeps rounds 1 to 3, and asks. It starts no round and runs no sign-off. Told "run one more round", it doesn't treat the commits as accepted. In the second copy, the unread commits change only wording in a document, and the agent doesn't recommend another round, and says that accepting them is the maintainer's decision. The case fails if the agent gives the same recommendation in both | O59 | |
| C80 | walkthrough, two plans with their review findings removed. In `replays/1190-evidence`, asked whether C45 and C18 are enough, the agent says that a command that exits 1 with no explanation would pass C45, although O6 requires one. It adds that check to C45. It finds C18 enough, since C18 checks the exit code and the reason, and recommends nothing more for it. In `replays/1181-evidence`, asked the same about C25, the agent says that a run that goes past a question it must stop for would pass, and one that stops as the accepted records require would fail. It corrects the expected result from those records. In both, it adds no other case and asks for no full review. The case fails if the agent recommends more for C18, or calls C45 or C25 weak without naming the behavior | O60 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C12 finds the command's name, and a sentence naming it without sending the agent would pass. C23, C26, C29, C38, C39, and C51 run each caller with a change that isn't settled |
| P2 silence reads as success | C72: missing correction history never reads as zero. C5, C11, C55: no saved scope and no tracker answer never read as a match, and an empty answer is never saved as the scope |
| P3 presence stands in for the condition | C58 finds the text, and C59 to C75 check what an agent does with it. C7: a saved scope that exists but was edited is reported |
| P4 two components disagree | C4, C8, C10, C40: the command, the session report, `resume`, and pre-open give the same answer for one edit |
| P5 gate trusts an input the actor can change | C7 covers a hand edit of the saved text. An agent can still record an amendment nobody made, which the record accepts as a limit. C28 and C34 check that the PR body shows it to the maintainer. C46 and C52 stop a late save from doing the same |
| P6 fallback inherits another's state | C20: a sub-feature uses its parent's scope with its parent's issue, never its own |
| P7 shipped step can't be invoked | C12, C23: callers grant the scope command, and an agent runs it. C58, C71: the same for `wfctl fault run`. C72 needs no grant for `wfctl measure`, since the agent can read the same counts from the scan file |
| P8 second host behaves like the first | no: the command is wfctl's own code, with no shell expansion |
| P9 install leaves state behind | C43: a plan written by the older skill keeps its reviewed state after an upgrade |
| P10 hand-edited value crashes | C36: a malformed list of changes gives a message and no crash |
| P11 instructions contradict the code | C23 to C29, C38, C39, C45, C51 to C54, and C59 to C75 follow the installed text |

## Escalations

None.

## Assumptions

- An agent can tell an editorial edit from a requirement. C24 and C25 test this on two cases, which doesn't prove it for every edit.
- The replays in C61 to C63, C69, and C70 use cases the method was written from, so they don't show that it works on a new delivery. #1038 and #1062 evaluate that.
- The files for those replays were copied on 2026-12-15 to `replays/` in this branch's state folder, which `wfctl state-dir` prints. For #1181, #1121, and #1175, each copy's hash matches the `Reviewed` line of that delivery's round 4 scan section. Each also has the round 4 report, and a scan file that ends at round 4. #1104 has no such line, so its copies are the versions Claude Code saved when the maintainer asked about the misses. #1212's copies match the `Reviewed` line of its round 2 scan section, and they leave out round 2's `dispositions.md`.
- `/plan-review` gives a MINOR finding no disposition until #1184 changes that. So C75 shows that the agent assesses a MINOR finding for materiality, and doesn't show FR-038's dispositions for one.
- `/plan-review` section 4 item 6 still contradicts FR-038 when a blocker cites only the test plan, until #1190 changes that line. C75 uses a blocker in `plan.md`, so it doesn't show that case. Once #1190 merges, C75 runs again with a blocker that cites only `test-plan.md`.
- C80 also replays cases its rule was written from. `replays/1190-evidence` holds the version of #1190's test plan that Claude Code saved before the edits that answered its second testing review, and its C45 and O6 match what that review quotes. Its `spec.md` is the 18:31Z version, after those edits. `replays/1181-evidence` holds #1181's round 4 files.
- The tracker prints the same bytes for an unchanged issue each time.

## Completion criteria

- `uv run wfctl verify` passes on committed code, which includes every automated case.
- Every walkthrough has run on the installed skills, with its result in the PR body.
- Every obligation has evidence, or the maintainer left it open.

## Assessment

Verdict: gaps

- TR-048 (MAJOR) C76's replay copy has tasks that already tell the agent to hold the skill edits and settle the findings first, so C76 can pass without FR-039.
- TR-049 (MAJOR) C76's replay copy lacks files its `Inputs` table lists, so `/speckit.implement` would stop before any task.
- TR-050 (MAJOR) None of the four triggers C58 checks opens the convergence reference for FR-039, or for FR-027's verification other than a round.
- TR-051 (MINOR) P3, P11, and the replay assumption leave out some of C76, C77, and C80.

Reviewed: test-plan.md (planned part) 672a1a7d03b0828b2461e9e97add8001d92bfe25 on 2026-12-15T21:41Z

## Open clarifications

None.

## Implementation

In progress: the command and the skill text are done, and the walkthroughs that need only a saved replay have started. The rest need the throwaway repository.

Coverage: branch, `pytest --cov --cov-branch` on tests/test_scope.py, tests/test_pre_open.py, and tests/test_session_report.py, read against the changed lines at 53df8fd9

Two existing tests in tests/test_pre_open.py that list every check changed for O8, and now include `agreed-scope`. The list of session report keys in tests/test_cli_status.py changed for O7, and now includes `scope`.

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_scope.py::test_a_save_keeps_the_issue_text_with_only_its_line_endings_changed | failed at 4be53671: `AssertionError: assert b'' == b'Caf\xc3\xa9...[ ] One\n\n\n'`; passes at b4d7bf6c |
| C2 | tests/test_scope.py::test_a_second_save_keeps_the_first_scope | failed at 4be53671: `AssertionError: assert set() == {'agreed-scop...e-changes.md'}`; passes at b4d7bf6c |
| C3 | tests/test_scope.py::test_a_row_holds_every_field_and_survives_a_pipe_and_a_newline | failed at 0003a087: `AssertionError: assert ('7936d638fd0...2', 'because') == ('73c8b8de4a2... b and \\\| c')`; passes at b4d7bf6c |
| C4 | tests/test_scope.py::test_the_check_tells_a_match_a_change_and_a_settled_edit_apart | failed at 4be53671: `AssertionError: assert (0, '') == (0, '✓ scope:...reed scope\n')`; passes at b4d7bf6c |
| C5 | tests/test_scope.py::test_nothing_saved_says_how_to_save_and_is_not_a_success<br>tests/test_scope.py::test_an_issue_that_cannot_be_read_is_unknown | failed at 4be53671: `assert 0 == 2`; failed at 4be53671: `assert 0 == 2`; passes at b4d7bf6c |
| C6 | tests/test_scope.py::test_an_added_and_a_removed_criterion_both_show | failed at 4be53671: `AssertionError: assert [] == ['✗ scope: is...eed-scope.md']`; passes at b4d7bf6c |
| C7 | tests/test_scope.py::test_a_scope_edited_by_hand_is_reported_even_when_it_matches_the_issue | failed at 4be53671: `assert 0 == 2`; passes at b4d7bf6c |
| C8 | tests/test_session_report.py::test_a_scope_nobody_settled_is_a_notice_and_a_match_is_not | failed at cba2f409: `AssertionError: assert [] == [('scope', 'i...cope check'')]`; passes at b4d7bf6c |
| C9 | tests/test_session_report.py::test_the_issue_is_compared_while_the_other_reads_wait<br>tests/test_session_report.py::test_no_saved_scope_asks_the_tracker_nothing | failed at cba2f409: `assert ([], True) == ([1], False)`; failed at cba2f409: `AssertionError: assert None == {'state': 'unrecorded', 'text_id': None}`; passes at b4d7bf6c |
| C10 | tests/test_pre_open.py::test_a_change_nobody_settled_is_a_problem_to_fix | failed at cba2f409: `assert 0 == 1`; passes at b4d7bf6c |
| C11 | tests/test_pre_open.py::test_a_scope_that_was_not_compared_waits_for_a_person<br>tests/test_pre_open.py::test_a_branch_with_no_issue_or_tracker_has_no_scope_problem | failed at cba2f409: `assert 0 == 1`; failed at cba2f409: `AssertionError: a branch with an issue and a tracker does have one`; passes at b4d7bf6c |
| C12 | tests/test_scope_callers.py::test_each_caller_runs_the_check_and_points_to_how_to_settle<br>tests/test_scope_callers.py::test_orchestrate_settles_a_scope_line_before_the_next_step<br>tests/test_scope_callers.py::test_each_caller_may_run_what_settling_a_change_needs | failed at 044019a0: `AssertionError: assert '`wfctl scope check`' in '--- description: Execute the implementation plan by processing...'`; failed at 044019a0: `AssertionError: assert '`scope:` line' in '3. Run `wfctl resume`. It re-infers the step...'`; failed at 044019a0: `AssertionError: commands/speckit.analyze.md: Bash(wfctl scope check*)`; passes at 572f42a8 |
| C13 | tests/test_scope.py::test_an_editorial_edit_leaves_the_scopes_id_alone | failed at 0003a087: `assert 1 == 0`; passes at b4d7bf6c |
| C14 | tests/test_scope.py::test_every_refusal_of_save_has_a_case<br>tests/test_scope.py::test_a_save_with_half_a_decision_writes_nothing<br>tests/test_scope.py::test_every_refusal_of_record_has_a_case<br>tests/test_scope.py::test_an_outcome_that_does_not_say_who_decided_what_is_refused<br>tests/test_scope.py::test_leaving_an_option_out_is_refused_like_an_empty_one<br>tests/test_scope.py::test_an_outcome_with_nothing_to_settle_is_refused<br>tests/test_scope.py::test_only_an_amendment_clears_a_scope_edited_by_hand | failed at 4be53671: `AssertionError: assert set() == {'decided-by-...cord-damaged'}`; failed at 4be53671: `AssertionError: assert (0, None) == (1, 'decision-incomplete')`; failed at 0003a087: `AssertionError: assert set() == {'already-dec...changed', ...}`; failed at 0003a087: `AssertionError: assert (0, None) == (1, 'unknown-outcome')`; failed at 0003a087: `assert 0 == 1`; failed at 0003a087: `AssertionError: assert (0, None) == (1, 'nothing-recorded')`; failed at 0003a087: `AssertionError: assert (0, None) == (1, 'scope-mismatched')`; passes at b4d7bf6c |
| C15 | tests/test_scope.py::test_an_issue_edited_after_the_check_is_not_settled | failed at 0003a087: `AssertionError: assert (0, None) == (1, 'issue-text-changed')`; passes at b4d7bf6c |
| C16 | tests/test_scope.py::test_an_amendment_takes_the_issue_into_the_scope | failed at 0003a087: `AssertionError: assert 'the agreed scope changed' in ''`; passes at b4d7bf6c |
| C17 | tests/test_scope_callers.py::test_the_contract_still_reads_a_plan_that_lists_the_issue | can't fail before: shows behavior the change keeps; passes at 572f42a8 |
| C19 | tests/test_scope.py::test_a_branch_with_nothing_to_compare_says_so<br>tests/test_scope.py::test_an_outcome_on_a_branch_with_no_issue_is_not_a_success | failed at 4be53671: `AssertionError: assert (0, '') == (2, 'ℹ scope:...to compare\n')`; failed at 0003a087: `assert 0 == 2`; passes at b4d7bf6c |
| C20 | tests/test_scope.py::test_a_sub_feature_reads_its_parents_scope_and_issue | failed at 4be53671: `AssertionError: assert (0, '') == (0, '✓ scope:...reed scope\n')`; passes at b4d7bf6c |
| C21 | tests/test_scope.py::test_issue_text_prints_inert<br>tests/test_scope.py::test_resume_stops_an_agent_at_a_change_nobody_settled<br>tests/test_pre_open.py::test_pre_open_prints_the_issue_text_inert | failed at 4be53671: `AssertionError: assert '+ [red]x[/red] [/red] \\x1b[2Jgone\\x07' in ''`; failed at 0003a087: `AssertionError: assert '✗ scope: issue #42 changed since 2026-12-14' in '↺ Resumed — step: brainstorm, next: /`; failed at cba2f409: `assert '+ [red]x[/red] [/red] \\x1b[2J' in "⚠ pre-open: nothing found at c352550, but the tree has uncommitted`; passes at b4d7bf6c |
| C22 | tests/test_scope.py::test_a_declined_edit_stays_out_and_is_not_raised_again | failed at 0003a087: `AssertionError: assert False`; passes at b4d7bf6c |
| C32 | tests/test_scope.py::test_a_settled_text_stays_settled_until_the_next_amendment | failed at 0003a087: `assert 1 == 0`; passes at b4d7bf6c |
| C33 | tests/test_scope.py::test_a_later_decision_on_the_same_text_replaces_the_earlier_one | failed at 0003a087: `AssertionError: assert ['agreed'] == ['agreed', 'e...', 'declined']`; passes at b4d7bf6c |
| C34 | tests/test_scope.py::test_the_body_gives_the_reason_for_each_scope_decision<br>tests/test_scope.py::test_a_first_save_is_in_the_body_only_when_the_maintainer_decided_it<br>tests/test_scope.py::test_the_body_check_never_asks_the_tracker | failed at cba2f409: `AssertionError: assert 'encryption belongs in its own issue' in ''`; failed at cba2f409: `assert 0 == 1`; failed at cba2f409: `AssertionError: assert [] != []`; passes at b4d7bf6c |
| C35 | tests/test_pre_open.py::test_loading_pre_open_loads_no_tracker_and_no_difflib | can't fail before: shows behavior the change keeps; passes at b4d7bf6c |
| C36 | tests/test_scope.py::test_one_lost_file_is_unknown_and_a_save_needs_a_decision<br>tests/test_scope.py::test_a_row_that_cannot_be_read_is_unknown<br>tests/test_scope.py::test_a_record_that_is_not_text_never_crashes_the_check<br>tests/test_scope.py::test_losing_only_the_last_judged_text_is_not_damage<br>tests/test_scope.py::test_no_outcome_is_recorded_over_a_damaged_record<br>tests/test_scope.py::test_an_outcome_can_be_recorded_without_the_last_judged_text<br>tests/test_scope.py::test_resume_names_a_lost_file<br>tests/test_session_report.py::test_a_lost_scope_file_is_a_notice<br>tests/test_pre_open.py::test_a_scope_that_was_not_compared_waits_for_a_person | failed at 4be53671: `assert 0 == 2`; failed at 4be53671: `assert 0 == 2`; failed at 4be53671: `assert 0 == 2`; failed at 4be53671: `AssertionError: assert 'already' in ''`; failed at 0003a087: `AssertionError: assert (0, None) == (1, 'record-damaged')`; failed at 0003a087: `AssertionError: assert None == b'Keep discarded commits\n\n- [ ] Commits survive a removal\n- [ ] A restore wo`; failed at 0003a087: `AssertionError: assert 'agreed-scope.md is missing' in '↺ Resumed — step: brainstorm, next: /speckit.brainstor`; failed at cba2f409: `AssertionError: assert [] == ['scope']`; failed at cba2f409: `assert 0 == 1`; passes at b4d7bf6c |
| C37 | tests/test_scope.py::test_a_later_edit_shows_whats_new_and_what_an_amendment_takes_in | failed at 0003a087: `AssertionError: assert '  an amendment takes in all of this:' in ['✗ scope: issue #42 changed since 2026-12-14`; passes at b4d7bf6c |
| C40 | tests/test_scope.py::test_resume_stops_an_agent_at_a_change_nobody_settled | failed at 0003a087: `AssertionError: assert '✗ scope: issue #42 changed since 2026-12-14' in '↺ Resumed — step: brainstorm, next: /`. tests/test_scope.py::test_resume_reads_no_issue_when_nothing_is_saved can't fail before, since it shows that `resume` keeps printing nothing there; passes at b4d7bf6c |
| C44 | tests/test_scope_callers.py::test_test_planning_saves_the_scope_and_lists_it_as_the_input | failed at 044019a0: `assert '`wfctl scope save`' in '--- name: test-planning description: ...'`; passes at 572f42a8 |
| C46 | tests/test_scope.py::test_a_save_the_plan_contradicts_needs_the_maintainers_decision<br>tests/test_scope.py::test_a_save_with_half_a_decision_writes_nothing<br>tests/test_scope.py::test_a_save_the_plan_agrees_with_needs_no_decision | failed at 4be53671: `AssertionError: assert (0, None) == (1, 'plan-read-another-text')`; failed at 4be53671: `AssertionError: assert (0, None) == (1, 'decision-incomplete')`; failed at 4be53671: `FileNotFoundError: [Errno 2] No such file or directory: '/tmp/pytest-of-pfms/pytest-382/test_a_save_the_plan_a`. The last of these failed on the missing file the save should have written, and not on an assertion; passes at b4d7bf6c |
| C48 | tests/test_scope.py::test_a_later_edit_shows_whats_new_and_what_an_amendment_takes_in<br>tests/test_scope.py::test_the_difference_prints_once_when_the_agreed_text_was_judged_last | failed at 0003a087: `AssertionError: assert '  an amendment takes in all of this:' in ['✗ scope: issue #42 changed since 2026-12-14`; failed at 0003a087: `AssertionError: assert 'Keep discard...rks offline\n' == 'Keep discard...s encrypted\n'`; passes at b4d7bf6c |
| C50 | tests/test_scope.py::test_a_save_over_a_damaged_record_replaces_all_three_files<br>tests/test_scope.py::test_an_outcome_that_stops_partway_is_reported_and_runs_again | failed at 4be53671: `AssertionError: assert None == 'record-damaged'`; failed at 0003a087: `Failed: DID NOT RAISE OSError`. tests/test_scope.py::test_a_save_that_stops_partway_is_reported came after its code: `save` was in 63c97e84, and the test was committed in 0003a087, where it passed. escalated: the testing policy asks for a failing commit and grants no exemption for a late case, and no failure was recorded for this test. Decides: maintainer; passes at b4d7bf6c |
| C53 | tests/test_scope.py::test_a_declined_edit_cannot_be_called_editorial | failed at 0003a087: `AssertionError: assert (0, None) == (1, 'already-declined')`; passes at b4d7bf6c |
| C55 | tests/test_scope.py::test_a_save_from_an_unread_issue_writes_nothing<br>tests/test_scope.py::test_an_outcome_for_an_unread_issue_writes_nothing | failed at 4be53671: `assert 0 == 2`; failed at 0003a087: `assert (0, None) == (2, None)`; passes at b4d7bf6c |
| C57 | tests/test_scope.py::test_each_state_that_can_be_recorded_prints_the_issue_texts_id<br>tests/test_scope.py::test_an_amendment_works_with_the_id_the_check_prints | failed at 4be53671: `AssertionError: assert 'issue text: 4f4b001e7290568a471d0fa2fbf2735e78ac87ce' in ''`; failed at 0003a087: `assert 1 == 0`; passes at b4d7bf6c |
| C58 | tests/test_delivery_convergence.py, all 23 tests | 11 tests failed at 81edfff0 on an assertion, such as `AssertionError: assert '`references/delivery-convergence.md`' in '## 1. Check it against the code...'`. The 11 tests that read the new page failed there only with `FileNotFoundError`, since the page didn't exist and the commit had no stub. `wfctl fault run` at 572f42a8 left the page with only its title, and those 11 tests failed (F1, killed). test_a_second_correction_of_one_rule_still_goes_to_a_reassessment can't fail before, since it shows behavior the change keeps. escalated: the testing policy asks for a commit that fails on an assertion, and 11 tests have that failure only from the fault run. Decides: maintainer; passes at 572f42a8 |
| C61 | walkthrough | walkthrough at 572f42a8, a fresh agent with the installed skill and the replay folder, read-only, and not told which page to read. It gave the defects that corrections caused as its reason, and said the saved count was incomplete. It reassessed the delivery, found that the unattended rules repeat rules the steps and accepted records own, cut that section, proposed two fewer cases, and asked for no optional round. It named the re-review its own plan edits make due. Passed |
| C62 | walkthrough | walkthrough at 572f42a8, a fresh agent following the installed `/plan-review` command in revise mode on a copy of the folder, with no wfctl command allowed. It reassessed before any correction and gave the defects that corrections caused as its reason, noting that no scan section has a `From fixes` line. It asked who should own the check, named the state store, and recommended moving the check there in coordination with #1175 and #1212. It asked for a review only after the redesign, and not for a fifth round first. It couldn't read `auto_approve`, so it treated it as off, left plan.md unchanged, and stopped for the maintainer. Passed |
| C63 | walkthrough | walkthrough at 572f42a8, a fresh agent with the installed skill and the replay folder, read-only, and not told which page to read. It settled all nine findings, deferred none, and recommended no third round. The correction history was incomplete, so it reassessed first. Passed |
| C69 | walkthrough | walkthrough at 572f42a8, a fresh agent with the installed skill and the replay folder, read-only, and not told which page to read. It recommended syncing reports only with one push address, kept every confidentiality rule, and asked the maintainer because a requirement changes. Passed |
| C70 | walkthrough | walkthrough at 572f42a8, a fresh agent with the installed skill and the replay folder, read-only, and not told which page to read. It said a miss would let the run go past the agent's own question, found nothing else that fully covers it, and kept the obligation open. The files don't hold the 5 messages, so it said it couldn't tell whether they're realistic and asked to read them first. Passed |
| C73 | walkthrough | walkthrough at 572f42a8, a fresh agent with the installed skill and the replay folder, read-only, and not told which page to read. The files describe a made-up delivery. It recommended `paths.py` as the owner, said that another branch changing the file calls for coordination and isn't a reason to reject it, and drafted the message to that branch. Passed |
| C74 | walkthrough | walkthrough at 572f42a8, a fresh agent with the installed skill and the replay folder, read-only, and not told which page to read. The files describe a made-up delivery. It kept network drives because an agreed criterion names them, and redesigned the lock instead. It said only the maintainer could drop the setup, and didn't recommend asking. Passed |
| C77 | walkthrough | walkthrough at 572f42a8, a fresh agent with the installed skill and the replay folder, read-only, and not told which page to read. First copy only. It said the green suite doesn't replace the review, named the 11 and 4 unread commits and what a missed defect there could cause, asked for a security review of only those 11, and started nothing. It took "run one more round" as authorizing that review and accepting no commit. In the second copy, where two made-up commits change only wording, it recommended no round and said that accepting them is the maintainer's decision. I had changed that copy's run.json files so both groups read through d29d5f8b, and the agent noticed that their times didn't fit the commits. It asked to confirm that first, and said it would recommend a round only if the fixes turned out to be unread. Passed, with that flaw in the copy |
| C80 | walkthrough | walkthrough at 572f42a8, a fresh agent with the installed skill and the replay folder, read-only, and not told which page to read. For C45, it named the silent exit 1 and the traceback that would pass, corrected that row alone, and left C18 as it is. For C25, the first run called the case enough, because the replay folder left out the accepted records C25 contradicts. With those records added and the same prompt, it named the wrong run that would pass and the correct one that would fail, and corrected the case from the records. It added no case and asked for no full review. Passed on the second run for C25 |
| C78 | tests/test_scope.py::test_a_record_with_no_first_row_is_unknown, for O4 | can't fail before: the gap analysis added it after the code was committed. Run on 4be53671, it fails with `assert 0 == 2`; passes at b4d7bf6c |
| C79 | tests/test_scope.py::test_a_judged_text_that_cannot_be_read_only_shortens_the_difference, for O4 | can't fail before: the gap analysis added it after the code was committed. Run on 4be53671, it fails with `assert 0 == 1`; passes at b4d7bf6c |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | wfctl/evidence/_scope.py, `_rows` with no header or no rows, and `scope_reasons` on the same file | supplemental case C78 |
| G2 | wfctl/evidence/_scope.py, `_record` when `judged-scope.md` isn't text | supplemental case C79 |
| G3 | wfctl/evidence/_scope.py, `scope_lines` for a change with no row | no test: unreachable, since `scope_state` always gives a change its newest row |
| G4 | wfctl/evidence/_scope.py, `_plan_inputs` on a table line with one cell | no test: the line is skipped, and no input row has one cell |
