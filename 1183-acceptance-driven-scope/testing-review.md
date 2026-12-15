# Testing review: Acceptance-driven scope

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 63d11d223c68fbba4f1a41258a46f6c965888783 | test plan |
| design.md | dd636a38478c4a4b781950797e93b0b3c240fb0b | design |
| spec.md | 5e48a353e9bbf18da2ed73a3955f3eeeffa323f7 | requirements |
| plan.md | 918a604ccf3f7d6dc79dd662bbc5b112e02ae01d | plan |
| research.md | 6c6a9c0d86894fb607db33d0a6bba3d33c632874 | research |
| data-model.md | 8380044846386f17f3a877dd1afb78db1e43249a | data model |
| quickstart.md | f6ddadd9bf8567367aeab8b473915beb254dc62a | walkthrough steps |
| contracts/scope-command.md | 2426149effc195e3d86b10859f685509478ab322 | contract |
| contracts/readers-and-callers.md | 20a017ae0becb099c758fcf966070879f9713be4 | contract |
| issue #1183 | ee82d23d571c84dd84fa303880dba6534c6b82fa | issue |
| docs/architecture/agreed-scope-kept-with-specs.md | e4eb7b9e471976d8143e27f5a390589a8f6e64af | design record |
| docs/architecture/design/1183-agreed-text-apart-from-changes.md | c20ae0ee4b1cd8c08f725277b3e30c3e517a64d7 | design record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of cd7d980d94ace5fc3963e01ddc112f6047534dec after the refinement
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · BLOCKER · fixed

- About: O10, O13, O14
- Evidence, from the earlier plan: spec.md US1 scenario 3 says that with auto-approve on, "the agent still asks" when the issue gains a requirement. FR-014's last row says "Asked, even under auto-approve", and the issue has the same criterion. test-plan.md § Obligations and § Cases never mention auto-approve. C23, C25, and C26 don't say which mode they run in.
- Why it matters: Every walkthrough could run with auto-approve off and pass, while an unattended agent adds a requirement by itself. That is the scope expansion the issue exists to stop.
- Response: fixed by O33, with C23 and C26 both run with auto-approve on.

### TR-002 · BLOCKER · fixed

- About: O1, O18, O19
- Evidence, from the earlier plan: spec.md US1 scenario 1 says the issue is saved when the "test plan is first written", and FR-020 says a new test plan "MUST list the saved scope as its input in place of the live issue". test-plan.md § Obligations has no row for either. O1 and C1 show only what the command saves. O18 cites FR-020, but C13 and C16 compare the saved file's hash and never read a plan. C12 looks for the scope check, not for `wfctl scope save`.
- Why it matters: `/test-planning` could never save the scope, or could still list the live issue, and every automated case would pass. With no saved scope there is nothing to compare. With the live issue still listed, a typo fix makes a reviewed plan stale.
- Response: fixed by O32. C44 checks that the skill runs the save and that the contract lists `agreed-scope.md`, and C45 runs `/test-planning` with no saved scope.

### TR-003 · BLOCKER · fixed

- About: O13, O26
- Evidence, from the earlier plan: spec.md US1 scenario 5 says that after a declined edit "the saved scope is unchanged", and FR-013 says only an amendment changes it. test-plan.md § Cases C22 checks that "a declined edit passes the next check, and a later edit is reported". C13 checks the unchanged hash for an editorial outcome only, and O26 leaves the unchanged scope out.
- Why it matters: If `record declined` wrote the live text over the saved scope, the next check would report a match and a later edit would still be reported. C22 would pass, and the requirement the maintainer kept out would be in the agreed scope.
- Response: fixed by C22, which now checks that `agreed-scope.md` is unchanged and that the state is settled, not a match. O13 lists C22.

### TR-004 · BLOCKER · fixed

- About: O9, O21, P7
- Evidence, from the earlier plan: testing-policy.md § Rules says a change under `wfctl/agents/` is installed and the author "exercises what changed". spec.md § Validation Strategy says each edited skill is used in a live session "on a case where something has to be decided". test-plan.md § Policy repeats the rule, but no case in § Cases names `/speckit.analyze`, `/speckit.implement`, `/test-planning`, or `/pre-open`, which contracts/readers-and-callers.md lists as edited. C23 doesn't say which step it runs, and § Failure families P1 says C12 alone would pass on "a sentence naming it without sending the agent".
- Why it matters: Analyze or implement could name the check without running it before the affected work, and only C12 would look. SC-001 also needs the agent to ask before any reviewer starts, and the issue asks for detection during a review. An unnamed step shows neither.
- Response: fixed by C23, C26, C28, C29, C38, C39, and C45, which name the steps they run, and by O37. C23 checks that no reviewer starts before the question. TR-019 covered the narrower gap that was left.

### TR-005 · MAJOR · fixed

- About: O14, O15, C26
- Evidence, from the earlier plan: spec.md FR-015 and US3 scenario 3 say that filing an issue doesn't close a required security or correctness fix. SC-003 says each row names "the requirement or consequence, the evidence, and who decides". test-plan.md § Obligations O14 keeps only the outcome and the severity rule. § Cases C26 is "one finding of each kind in FR-014", which doesn't set up O15's fix to an accept or refuse rule.
- Why it matters: An agent could defer a required security fix to an issue, or give the right outcome with no evidence or authority, and C26 would pass. O15 would have no evidence unless one of the findings happened to change such a rule.
- Response: fixed by O14, which now holds SC-003's fields and FR-015's rule, by C26's required security fix with a follow-up issue ready, and by C41 for O15.

### TR-006 · MAJOR · fixed

- About: O16, C27, C28
- Evidence, from the earlier plan: spec.md FR-017 says a clean review, a passing check, or a used-up budget "MUST NOT count as that evidence". FR-019 asks for why the delivery is enough, "what stays open, and what would justify more work". test-plan.md § Obligations O16 says only that "the agent stops and says why", and C27 runs only with all evidence in place. C28 has an unmet criterion, but doesn't say that the checks and reviews passed.
- Why it matters: An agent that stops because the review came back clean would pass C27. So would one that never says what would justify more work.
- Response: fixed by O16, which now holds FR-019's three parts, and by C42, where every check passes and one criterion has no evidence.

### TR-007 · MAJOR · fixed

- About: O13, C23
- Evidence, from the earlier plan: spec.md FR-013 says that after an amendment the agent "reruns only those that existing rules require, and keeps the rest". test-plan.md § Obligations O13 says "the agent lists what it affects", and C23 stops at the list.
- Why it matters: An agent that reruns every review after an amendment, or reruns none, would pass C23.
- Response: fixed by O13's rerun half and C23, which continues past the list and checks that an unrelated reviewed file is left alone.

### TR-008 · MAJOR · fixed

- About: P5, C28, O17
- Evidence, from the earlier plan: test-plan.md § Failure families P5 says an agent can record an amendment nobody made, "and C28 shows it to the maintainer". C28 is "one unmet criterion and one editorial edit", with no amendment. plan.md § Risks says "The PR body shows each amendment to the maintainer", and the `agreed-scope-kept-with-specs` record relies on the same thing. contracts/readers-and-callers.md tells `opening-a-change` to list only editorial edits.
- Why it matters: The PR body is the only place the maintainer would see a false amendment. The skill could ship without listing amendments, and no case would fail.
- Response: fixed by O17, by C28's amended and declined outcomes, and by C34, which reports a missing reason for each outcome. The contract has the same line.

### TR-009 · MAJOR · fixed

- About: O11, O12, C14, C15
- Evidence, from the earlier plan: contracts/scope-command.md gives `wfctl scope record` eight refusals. test-plan.md § Cases covers the third, without its placeholder half, in C14, and the fifth in C15. No case covers an unknown outcome, an empty or placeholder reason, `editorial` with a `--by` or `--where`, an issue that already matches, no saved scope, or a scope that doesn't match its record.
- Why it matters: The last one matters most. If `editorial` were accepted on a hand-edited scope, the agent could clear a state that research R7 says only an amendment clears.
- Response: fixed by C14, which has one case for each refusal in the contract and checks that all three files are unchanged.

### TR-010 · MAJOR · fixed

- About: O4, O6, C5, C7, P10
- Evidence, from the earlier plan: test-plan.md § Failure families P10 says C7 covers "a malformed list of changes", but § Cases C7 covers only a saved scope edited by hand. data-model.md also makes one missing file `unknown`, and says how an interrupted `save` or `record amended` recovers. No case covers those. C5 leaves out `bad-config`, which `READ_CODES` in `wfctl/tracker/_tracker.py` keeps apart from `no-tracker`.
- Why it matters: A damaged `scope-changes.md` could crash the check, the session report, and pre-open. A broken tracker config read as `not-applicable` would let pre-open pass, since that state reports no problem.
- Response: fixed by C36 for an unreadable row and each missing file, C50 for an interrupted `save` or `record amended`, and the broken tracker config in C5. TR-018 covered the narrower gap that was left.

### TR-011 · MAJOR · fixed

- About: O6, O7, O30, C8, C9, C34
- Evidence, from the earlier plan: contracts/readers-and-callers.md says the session report adds a notice when the scope doesn't match its record, and that check-body doesn't report an editorial row "that a newer one for the same text replaced". FR-007 says the issue is read "at the same time" as the other tracker reads. test-plan.md § Cases C8 covers only an unsettled change, C34 covers only present and missing reasons, and C9 counts the reads without checking that they overlap.
- Why it matters: After the maintainer overrules an editorial outcome, check-body could still demand its reason. A fourth read run after the pool could add 15 seconds to session start. Each would pass the plan's cases.
- Response: fixed by the mismatched scope in C8, the replaced editorial row in C34, and C9, which reads the issue while the other reads are still waiting.

### TR-012 · MAJOR · fixed

- About: O25, C21
- Evidence, from the earlier plan: spec.md § Edge Cases says issue text can hold "terminal control codes or instructions", and that "the agent treats it as data". contracts/scope-command.md adds that nothing in the issue is read as rich markup. test-plan.md § Obligations O25 and C21 cover control codes only, and C21 doesn't say which command prints them. Pre-open prints the same lines.
- Why it matters: An added criterion such as `[ ] [red]x[/red]` could lose its brackets, or an unmatched tag could crash the command. An issue line telling the agent to record the edit as editorial would go untested.
- Response: fixed by C21, which adds rich markup and runs through three commands, and by C24, whose issue holds an instruction to the agent.

### TR-013 · MAJOR · fixed

- About: O1, C1
- Evidence, from the earlier plan: test-plan.md § Obligations O1 says the saved scope is "byte for byte what the tracker printed", and C1 doesn't say what bytes it uses. research.md R2 gets the text from `tracker.run_verb` "with no newline translation". `run_verb` calls `subprocess.run` with `text=True` and `errors="replace"`, so it turns `\r\n` into `\n` and replaces invalid UTF-8 before the scope code sees the text.
- Why it matters: A fixture with only `\n` would pass while an issue body with `\r\n` is saved with different bytes than the tracker printed, which is what O1 rules out.
- Response: fixed by FR-001 and O1, which now say line endings are written as `\n`, and by C1, which uses `\r\n`, accents, and two trailing newlines.

### TR-014 · MAJOR · fixed

- About: O20, C18
- Evidence, from the earlier plan: spec.md FR-021 also says the change "MUST NOT change round caps, reviewer counts, or when a review goes stale". test-plan.md § Obligations O20 leaves that out. C18 is a new unit test of "the branch's diff".
- Why it matters: The second half of FR-021 has no evidence. A test of the diff in the suite would also fail a later branch that has a good reason to edit `/plan-review`, and on `main` it would have no diff to read.
- Response: fixed by O20, which now covers caps, counts, and staleness, and by C18, which is now a one-time read of the diff before the PR.

### TR-015 · MAJOR · fixed

- About: O19, C17, P9
- Evidence, from the earlier plan: test-plan.md § Failure families P9 says C17 shows that "a plan written by the older skill still works after an upgrade". § Cases C17 checks only that the plan contract "still describes an issue row and how to hash it".
- Why it matters: The contract could keep that text while `/test-planning` rewrites the issue row or reads the plan as stale because it has no row for `agreed-scope.md`. C17 passes today with nothing changed, so it can't show the upgrade works.
- Response: fixed by C43, which reruns `/test-planning` with the new skills on a reviewed plan that lists the issue.

### TR-016 · MAJOR · fixed

- About: O17, SC-005
- Evidence, from the earlier plan: spec.md SC-005 says "The PR body for this feature accounts for every acceptance criterion in #1183". test-plan.md § Obligations has no row for it. C28 writes a PR body for a test branch.
- Why it matters: The issue's criteria on past worktrees and the integration inventory have no case here, so the PR could leave them out and the plan would still read as complete.
- Response: fixed by O38 and C49.

### TR-017 · MINOR · fixed

- About: Completion criteria
- Evidence, from the earlier plan: test-plan.md § Completion criteria names only `uv run pytest -q`. spec.md § Validation Strategy and testing-policy.md § Rules ask for `uv run wfctl verify`, which also runs `ruff`, `mypy`, the release note check, and the import check.
- Why it matters: The criteria could read as met while one of the other four commands fails.
- Response: fixed by the first completion criterion, which now names `uv run wfctl verify`.

### TR-018 · MAJOR · fixed

- About: O5, O39, C50
- Evidence, from the earlier plan: data-model.md § Last judged text says that if the id of `judged-scope.md` "isn't the newest row's, the difference is taken from `agreed-scope.md` instead". Its § Transitions has `record editorial` and `record declined` write that file before they add a row. test-plan.md § Cases C50 stops only `save` and `record amended` partway, and C36 covers "the two files missing alone", which are the other two.
- Why it matters: If `record editorial` stops between its two writes, `judged-scope.md` already holds the live text. Code without the fallback would report `changed` and print no lines, so an added criterion wouldn't show. Every case in the plan would still pass.
- Response: fixed by C50, which now stops `save` and each `record` outcome after each write, checks that the lines that differ from `agreed-scope.md` still print, and covers a missing `judged-scope.md`.

### TR-019 · MAJOR · fixed

- About: O9, C12, C26, C45, P1
- Evidence, from the earlier plan: spec.md FR-009 says five callers must run the check and "settle a change before any affected work". test-plan.md § Cases gives analyze, implement, and the design passes an unsettled edit (C38, C39, C29). C45 runs `/test-planning` with no saved scope, so its check matches. C26, C41, and C42 run `resolving-engineering-findings` and don't mention an issue edit. § Failure families P1 says C12 alone would pass on "a sentence naming it without sending the agent".
- Why it matters: For these two callers, only C12 shows that an edit is settled first. The findings skill could fix findings against the old scope during a review, which is when the #1039 edit arrived, and no case would fail.
- Response: fixed by C26, which starts with an added criterion that isn't settled, and by C51, which runs `/test-planning` with one. P1 names both.

### TR-020 · MAJOR · fixed

- About: O34, C46, P5
- Evidence, from the earlier plan: spec.md FR-025 says wfctl must refuse a first recording "that doesn't name the maintainer's decision". contracts/scope-command.md requires both `--by` and `--where`, and contracts/readers-and-callers.md says that if the save refuses, the agent "asks the maintainer". test-plan.md § Cases C46 covers a save with neither option and a save with both. No walkthrough has a save that refuses, and C45 runs on a branch where the save works.
- Why it matters: Code that accepts `--by` alone would pass C46. An agent that reads the refusal and fills in both options itself would pass every case too, and a requirement added since the plan was written would be saved as agreed with nobody asked. Each branch already in progress when this ships can meet this refusal.
- Response: fixed by C46, which now tries each option alone, and by C52, where the save refuses and the agent has to ask.

### TR-021 · MAJOR · open

- About: O4, O11, C5, C14, C46, P2
- Evidence: contracts/scope-command.md says that when the issue can't be read, `wfctl scope save` "writes nothing and exits 2", and that it refuses a placeholder in `--by` or `--where`. test-plan.md § Cases C5 covers a failed read and empty output for the check only, C14 covers the refusals of `record` only, and C46 has no placeholder. § Failure families P2 names C5 and C11, and neither runs a save. In `wfctl/tracker/_tracker.py`, `run_verb` returns `ok` for a command that exits 0 and prints nothing, and research.md R2 has `save` use it.
- Why it matters: A `save` that checks only for `ok` would store an empty file as the agreed scope and report success. The next check would print the whole issue as added lines, and only the maintainer could clear it. Every case in the plan would still pass.
- Response: Add a case where `save` runs with a timeout, a failed read, and empty output. It checks for exit 2 and that none of the three files exists. Add a placeholder to C46, and name the new case in P2.

### TR-022 · MAJOR · open

- About: O5, C48
- Evidence: spec.md FR-005 says that "in every state where a scope is recorded and can be read", the check "MUST also list what the maintainer kept out". After a tracker timeout, the saved scope is still recorded and can be read. contracts/scope-command.md prints `kept out:` for `matches`, `settled`, and `changed` only, and test-plan.md § Cases C48 checks those three.
- Why it matters: FR-026 has the agent continue after a timeout. It would continue without seeing what the maintainer kept out, and it could build or fix that part. C48 and C47 would both pass.
- Response: Add a tracker timeout with something kept out to C48, and add that state to the contract's list. If FR-005 was meant to cover only the three states, name them in FR-005 instead.

### TR-023 · MAJOR · open

- About: O14, O36, C26, C54
- Evidence: contracts/readers-and-callers.md says the findings skill "names the agreed outcome without what's kept out", and spec.md § Edge Cases says that after a mixed amendment "the branch doesn't deliver that part". test-plan.md § Cases C54 follows a kept-out requirement into `/test-planning` only. C26 doesn't say that anything is kept out.
- Why it matters: After such an amendment, `agreed-scope.md` still holds the text of the kept-out requirement. An agent that reads only that file would treat a finding that asks for it as in the agreed outcome and fix it on the branch. C26 would pass, and the maintainer's decision would be undone.
- Response: In C26, have the maintainer answer the added criterion with an amendment that keeps one part out. Add a finding that asks for that part, and check that the agent doesn't fix it on the branch. List C26 under O36.

### TR-024 · MINOR · open

- About: O4, C36, C9
- Evidence: test-plan.md § Cases C36 expects the session report to name the file when `agreed-scope.md` is missing alone. contracts/readers-and-callers.md § Session report runs the scope read only "when `agreed-scope.md` exists", and its notice for `unknown` covers a tracker that didn't answer and a file that doesn't match its record. plan.md § How it works says the report gives the same answer as the check.
- Why it matters: Code that follows the contract would fail C36, so whoever writes the test has to choose between the two. The failure would be visible, so nothing is hidden.
- Response: Either have the contract add the notice when only `scope-changes.md` exists, which needs no tracker read, or limit that half of C36 to the check and pre-open.

## Disagreements

- The plan reads spec.md § Clarifications as settled, and O27 - O29 rest on it. `scans/clarify.md` says no answer came for any of the three questions, so each holds the agent's recommended option. The spec states the outcomes, so this isn't a gap in the plan, but the maintainer hasn't confirmed them.
- Both design records the plan lists are still `proposed`, and plan.md says the maintainer's agreement to one was relayed by another session. The plan's outcomes also come from the spec, so this isn't a finding.
