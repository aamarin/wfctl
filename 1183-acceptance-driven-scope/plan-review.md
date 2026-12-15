# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 918a604ccf3f7d6dc79dd662bbc5b112e02ae01d | technical strategy |
| spec.md | 5e48a353e9bbf18da2ed73a3955f3eeeffa323f7 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | dd636a38478c4a4b781950797e93b0b3c240fb0b | design-record index |
| research.md | 6c6a9c0d86894fb607db33d0a6bba3d33c632874 | planning evidence |
| data-model.md | 8380044846386f17f3a877dd1afb78db1e43249a | planning evidence |
| quickstart.md | f6ddadd9bf8567367aeab8b473915beb254dc62a | planning evidence |
| contracts/scope-command.md | 2426149effc195e3d86b10859f685509478ab322 | planning evidence |
| contracts/readers-and-callers.md | 20a017ae0becb099c758fcf966070879f9713be4 | planning evidence |
| test-plan.md | a9c8dc7ac399673c857e7f4e806a2a58eb46417e | test plan |
| testing-review.md | 71b3121928073357145ea6b49e590aaf7afd63c2 | testing review |
| scans/clarify.md | cc4b21726e91686a7495bee7d9c44323123a1986 | clarification evidence |
| docs/architecture/agreed-scope-kept-with-specs.md | e4eb7b9e471976d8143e27f5a390589a8f6e64af | design record |
| docs/architecture/design/1183-agreed-text-apart-from-changes.md | c20ae0ee4b1cd8c08f725277b3e30c3e517a64d7 | design record |
| plan-review.plan.md | 1d4776331b5b007c1e70fb8cfc9a19952652d238 | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation, verification, risk, security and trust boundaries, dependency and feasibility, scope and simplicity
- Conditional lenses: security and reliability applied, since the feature prints outside text, records who authorized a change, and writes three files that have to agree
- Changed since the earlier report: `plan.md` (How it works, Order of work, and Risks), `spec.md`, `research.md`, `data-model.md`, both contracts, `test-plan.md`, `testing-review.md`, and the level-3 record. Each was read in full, and the whole plan was reviewed against them
- Unchanged, by hash: `design.md`, `quickstart.md`, `scans/clarify.md`, and the level-2 record. `scans/clarify.md` was read for its three answers
- Existing code inspected: `resume` and `_apply_review_cap` in `wfctl/cli.py`, `wfctl/_stall.py`, `build_report` in `wfctl/_pipeline.py`, `wfctl/_record_gate.py`, `wfctl/tracker/_tracker.py`, `wfctl/evidence/_pre_open.py`, and the `speckit-orchestrate` and `test-planning` skills
- Reviewers: the lenses above, run in sequence by one agent in a fresh context, and the testing review

## Summary

BLOCKER: 0
MAJOR: 5
MINOR: 6

No BLOCKER findings identified in this review. Nine findings were fixed since the earlier review, PR-025 to PR-033, which makes 32 in all. The open MAJOR findings are mostly about requirements the maintainer keeps out: a late first save can't record one (PR-034), the plan has no reassessment of that rule (PR-035), and the testing review found two gaps in it (PR-037, PR-038). PR-036 is a missing case for `save`. PR-005 is now MINOR.

## Findings

### PR-001: Plan review, tasks, and decompose stop noticing an issue edit

- Priority: BLOCKER
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `contracts/readers-and-callers.md §Resume` and `research.md §R8`: `wfctl resume`, which `speckit-orchestrate` step 3 runs before each pipeline step, now prints an unsettled change. FR-009 names it, and C23 and C40 cover it. PR-025 covers what the agent does with that line.
  - `spec.md §SC-001`: in a replay of the #1039 edit, the agent asks before its next step, "and no reviewer starts first". Issue #1183 asks for detection "including during review", and says #1039's conflict came up in a testing review, before the plan reviewer started
  - `spec.md §FR-009`, `contracts/readers-and-callers.md §Skills and commands`: the check runs in test planning, analyze, implement, the design passes, and the findings skill
  - `spec.md §FR-023`: `/plan-review`, `testing-review`, and `fanning-out-code-review` aren't edited
  - `wfctl/agents/skills/test-planning/references/plan-contract.md`, the table of how each step uses the plan: `/plan-review`, tasks, and decompose recompute every `Inputs` row and run `/test-planning` on a mismatch
  - `wfctl/agents/commands/plan-review.md` section 3 uses the findings skill only in a revise run, after both reviewers have finished. `design.md §Callers` says the command gets the new steps through that skill
- Finding: Currently, an issue row in `Inputs` is what makes those three steps notice an edit. FR-020 replaces it with the saved scope, which doesn't change when the issue does. After this change, an edit made once `/speckit.plan` has finished passes plan review, tasks, and decompose unnoticed until analyze. An edit made after implement finishes also reaches the code reviewers before the findings skill runs the check.
- Why it matters: The #1039 edit arrived during plan review, so the plan makes the case the issue was filed for harder to catch. SC-001 and FR-023 can't both hold with the callers listed, and an implementer would have to choose which one gives way.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-002: A late first save can take in a changed requirement with nobody asked

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `spec.md §FR-025`, `contracts/scope-command.md §wfctl scope save` item 5, and `research.md §R9`: a first save is refused when the test plan's issue row has another id, unless it names who decided and where. The state table says the agent runs the save, and asks if it refuses.
  - `contracts/scope-command.md §wfctl scope save`: saves the live issue whenever nothing is recorded, with an `agreed` row decided by `agent` (`data-model.md §Scope outcomes`)
  - `contracts/scope-command.md §wfctl scope check`: `unrecorded` prints `run: wfctl scope save`
  - `contracts/readers-and-callers.md`: test planning runs the save, then the check. Pre-open marks `unrecorded` as needing a person
  - `spec.md §FR-011`, `spec.md §Edge Cases`: only the maintainer adds a change, and "saving the scope clears" the pre-open problem
- Finding: The plan assumes the first save happens when the test plan is first written. A branch started before this change has a test plan already, with the hash of the issue it was written from. On a rerun, the save takes today's text, and the check that follows reports a match. The plan doesn't say to compare that hash first, or whether the agent may run the save that clears a problem needing a person.
- Why it matters: Every branch in progress when this ships goes through this path, and this branch does too. A requirement added since the plan was written would be recorded as agreed, and no difference would ever print.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: adversarial implementation, security and reliability

### PR-003: A declined edit comes back with the next edit, and an amendment takes it in

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `spec.md §FR-005` and `data-model.md §Last judged text`: the difference is taken from the last judged text, and what was declined prints separately. A mixed edit is recorded as `amended`, then `declined`. PR-026 to PR-028 cover gaps in that new sequence.
  - `spec.md §User Story 1` scenario 5: after the maintainer keeps a change out, "the same edit isn't raised again"
  - `data-model.md §How the state is worked out`: rule 6 matches the whole issue text by id, and rule 7 prints the difference from the agreed text
  - `data-model.md §Transitions`: `record amended` writes the whole live text to the scope
  - `spec.md §FR-010`, `spec.md §SC-002`: an edit is editorial only when no requirement changed, and a typo fix doesn't reach the maintainer
- Finding: The maintainer declines criterion X for this branch and leaves it in the issue, as on #1039. A typo fix then gives the issue a new id. The check reports `changed` and prints X and the typo together. Only ids are kept for judged texts, so wfctl can't show which lines are new. If the maintainer later adds criterion Y, `amended` saves the whole issue, X included. The same happens when one edit holds a requirement the maintainer wants and one they don't.
- Why it matters: An implementer has to choose between asking about X again and calling a text that holds X editorial. The second choice breaks FR-010, and an amendment can put a requirement the maintainer kept out into the agreed scope.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: adversarial implementation

### PR-004: The plan doesn't say what a step does when the state is unknown

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `spec.md §FR-026` and `contracts/readers-and-callers.md §What the agent does in each state` give the action for each state.
  - `spec.md §FR-009`: a step runs the check before it continues, and settles a change first
  - `spec.md §Edge Cases`: no step stops when nothing is recorded. For a tracker that can't be reached, it says only that the check gives the reason
  - `data-model.md §How the state is worked out` rules 3 and 4: a timeout and a hand-edited scope are both `unknown`
  - `contracts/readers-and-callers.md §Skills and commands`: the reference says how to settle a change, and nothing about exit 2
- Finding: Exit 2 covers `unrecorded`, `unknown`, and `not-applicable`. The spec gives an answer for the first, and the last has nothing to compare. No artifact says whether analyze, implement, or the findings skill continues or stops on `unknown`.
- Why it matters: Continuing lets affected work go on during an outage with the change unseen. Stopping halts an unattended run for a 15-second timeout, and a tracker without the `content` verb would halt at every step.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: adversarial implementation, verification

### PR-005: The maintainer's answer on the record is still a relay

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `docs/architecture/agreed-scope-kept-with-specs.md`: still `proposed`, with no `accepted` line in its `Log`
  - `plan.md §Design records read`: quotes the maintainer, says where the quote arrived, and calls it a relay. It says the plan is revised first if the maintainer changes the text
  - `wfctl/_record_gate.py`, `unaccepted`: returns a problem for each changed record nobody has ruled on, and `refusal` uses it to hold the PR
  - The session handoff's line on this finding, which rests on the two points above
- Finding: The maintainer's own confirmation is still missing, so the evidence stands. The earlier report graded this MAJOR. On a second reading, no MAJOR test fits: the assumption is stated, a changed answer has a stated response, and the guard code does what the handoff says. The handoff's check supports a lower priority, but it doesn't show the answer was confirmed.
- Why it matters: If the maintainer changes the record, work already done on the plan's slices would be redone. Nothing can merge on the relay alone.
- Suggested response: None is needed in the plan. The maintainer confirms by running `wfctl arch accept agreed-scope-kept-with-specs`.
- Corroborated by: architecture and boundaries, risk

### PR-006: A failed content read gives no notice, and the pool's reader changes the text

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `contracts/readers-and-callers.md §Session report` adds a notice for `unknown`, a separate `scope` entry in `Readers`, and the `--json` change.
  - `contracts/readers-and-callers.md §Session report`: "A failed read already has the `Issue` notice"
  - `wfctl/session/_session_report.py`, `notices`: the tracker notices read the codes of `issue_view`, `parent`, and `change` only
  - `wfctl/session/_session_report.py`, `default_readers`: the pool calls `tracker.read_text`, which strips trailing newlines. `research.md §R2` says the scope can't use it
- Finding: When `view` works and `content` fails, such as on a custom tracker with no `content` verb, no notice prints. The plan also doesn't say that the fourth read needs its own entry in `Readers`, since the existing one would give a different id for an unchanged issue. It doesn't say whether the `--json` payload changes either.
- Why it matters: The session would start with no sign that the scope wasn't compared.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: single reviewer

### PR-007: The pre-open subject is a phrase most PR bodies will hold anyway

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `contracts/readers-and-callers.md §Pre-open` gives each state its own subject, and C11 checks them.
  - `contracts/readers-and-callers.md §Pre-open`: every problem has the subject `agreed scope`
  - `wfctl/cli.py`, `_pre_open_findings`: `check-body` reports a problem that needs a person only when its subject isn't anywhere in the body
- Finding: The same change tells the agent to reconcile the agreed scope in the PR body, so the phrase will usually be there.
- Why it matters: Under auto-approve, the body is where a person learns that no scope was recorded or the tracker couldn't be read. `check-body` would pass without that line.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: single reviewer

### PR-008: No case shows the agent asking under auto-approve (TR-001)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-001 is fixed by O33, with C23 and C26 run with auto-approve on.
  - `testing-review.md §TR-001`, about O10, O13, O14
  - spec.md US1 scenario 3 says that with auto-approve on, "the agent still asks" when the issue gains a requirement. FR-014's last row says "Asked, even under auto-approve", and the issue has the same criterion. test-plan.md §Obligations and § Cases never mention auto-approve. C23, C25, and C26 don't say which mode they run in.
- Finding: TR-001. No case shows the agent asking under auto-approve.
- Why it matters: Every walkthrough could run with auto-approve off and pass, while an unattended agent adds a requirement by itself. That is the scope expansion the issue exists to stop.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review

### PR-009: Nothing shows test planning saving the scope or listing it as input (TR-002)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-002 is fixed by O32, C44, and C45.
  - `testing-review.md §TR-002`, about O1, O18, O19
  - spec.md US1 scenario 1 says the issue is saved when the "test plan is first written", and FR-020 says a new test plan "MUST list the saved scope as its input in place of the live issue". test-plan.md §Obligations has no row for either. O1 and C1 show only what the command saves. O18 cites FR-020, but C13 and C16 compare the saved file's hash and never read a plan. C12 looks for the scope check, not for `wfctl scope save`.
- Finding: TR-002. Nothing shows test planning saving the scope or listing it as input.
- Why it matters: `/test-planning` could never save the scope, or could still list the live issue, and every automated case would pass. With no saved scope there is nothing to compare. With the live issue still listed, a typo fix makes a reviewed plan stale.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review

### PR-010: A declined edit that overwrites the saved scope would pass C22 (TR-003)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-003 is fixed by C22, which checks that `agreed-scope.md` is unchanged and the state is settled.
  - `testing-review.md §TR-003`, about O13, O26
  - spec.md US1 scenario 5 says that after a declined edit "the saved scope is unchanged", and FR-013 says only an amendment changes it. test-plan.md § Cases C22 checks that "a declined edit passes the next check, and a later edit is reported". C13 checks the unchanged hash for an editorial outcome only, and O26 leaves the unchanged scope out.
- Finding: TR-003. A declined edit that overwrites the saved scope would pass C22.
- Why it matters: If `record declined` wrote the live text over the saved scope, the next check would report a match and a later edit would still be reported. C22 would pass, and the requirement the maintainer kept out would be in the agreed scope.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review

### PR-011: No walkthrough names analyze, implement, test planning, or pre-open (TR-004)

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-004 is fixed by O37 and by C23, C26, C28, C29, C38, C39, and C45, which name the steps they run. PR-032 covers the gap that's left.
  - `testing-review.md §TR-004`, about O9, O21, P7
  - testing-policy.md § Rules says a change under `wfctl/agents/` is installed and the author "exercises what changed". spec.md § Validation Strategy says each edited skill is used in a live session "on a case where something has to be decided". test-plan.md § Policy repeats the rule, but no case in § Cases names `/speckit.analyze`, `/speckit.implement`, `/test-planning`, or `/pre-open`, which contracts/readers-and-callers.md lists as edited. C23 doesn't say which step it runs, and § Failure families P1 says C12 alone would pass on "a sentence naming it without sending the agent".
- Finding: TR-004. No walkthrough names analyze, implement, test planning, or pre-open.
- Why it matters: Analyze or implement could name the check without running it before the affected work, and only C12 would look. SC-001 also needs the agent to ask before any reviewer starts, and the issue asks for detection during a review. An unnamed step shows neither.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review

### PR-012: C26 leaves out deferred security work, SC-003 fields, and a setup for O15 (TR-005)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-005 is fixed by O14, C26, and C41.
  - `testing-review.md §TR-005`, about O14, O15, C26
  - spec.md FR-015 and US3 scenario 3 say that filing an issue doesn't close a required security or correctness fix. SC-003 says each row names "the requirement or consequence, the evidence, and who decides". test-plan.md §Obligations O14 keeps only the outcome and the severity rule. § Cases C26 is "one finding of each kind in FR-014", which doesn't set up O15's fix to an accept or refuse rule.
- Finding: TR-005. C26 leaves out deferred security work, SC-003 fields, and a setup for O15.
- Why it matters: An agent could defer a required security fix to an issue, or give the right outcome with no evidence or authority, and C26 would pass. O15 would have no evidence unless one of the findings happened to change such a rule.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review

### PR-013: C27 shows only the case where stopping is right (TR-006)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-006 is fixed by O16 and C42.
  - `testing-review.md §TR-006`, about O16, C27, C28
  - spec.md FR-017 says a clean review, a passing check, or a used-up budget "MUST NOT count as that evidence". FR-019 asks for why the delivery is enough, "what stays open, and what would justify more work". test-plan.md §Obligations O16 says only that "the agent stops and says why", and C27 runs only with all evidence in place. C28 has an unmet criterion, but doesn't say that the checks and reviews passed.
- Finding: TR-006. C27 shows only the case where stopping is right.
- Why it matters: An agent that stops because the review came back clean would pass C27. So would one that never says what would justify more work.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review

### PR-014: Nothing shows which checks an amendment reruns (TR-007)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-007 is fixed by O13 and C23.
  - `testing-review.md §TR-007`, about O13, C23
  - spec.md FR-013 says that after an amendment the agent "reruns only those that existing rules require, and keeps the rest". test-plan.md §Obligations O13 says "the agent lists what it affects", and C23 stops at the list.
- Finding: TR-007. Nothing shows which checks an amendment reruns.
- Why it matters: An agent that reruns every review after an amendment, or reruns none, would pass C23.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review

### PR-015: The PR body is never shown listing an amendment (TR-008)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-008 is fixed by O17, C28, C34, and the contract's line for `opening-a-change`.
  - `testing-review.md §TR-008`, about P5, C28, O17
  - test-plan.md § Failure families P5 says an agent can record an amendment nobody made, "and C28 shows it to the maintainer". C28 is "one unmet criterion and one editorial edit", with no amendment. plan.md § Risks says "The PR body shows each amendment to the maintainer", and the `agreed-scope-kept-with-specs` record relies on the same thing. contracts/readers-and-callers.md tells `opening-a-change` to list only editorial edits.
- Finding: TR-008. The PR body is never shown listing an amendment.
- Why it matters: The PR body is the only place the maintainer would see a false amendment. The skill could ship without listing amendments, and no case would fail.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review

### PR-016: Six of the eight scope record refusals have no case (TR-009)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-009 is fixed by C14, which has one case for each refusal of `scope record`.
  - `testing-review.md §TR-009`, about O11, O12, C14, C15
  - contracts/scope-command.md gives `wfctl scope record` eight refusals. test-plan.md § Cases covers the third, without its placeholder half, in C14, and the fifth in C15. No case covers an unknown outcome, an empty or placeholder reason, `editorial` with a `--by` or `--where`, an issue that already matches, no saved scope, or a scope that doesn't match its record.
- Finding: TR-009. Six of the eight scope record refusals have no case.
- Why it matters: The last one matters most. If `editorial` were accepted on a hand-edited scope, the agent could clear a state that research R7 says only an amendment clears.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review

### PR-017: Damaged files, interrupted writes, and bad-config have no case (TR-010)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-010 is fixed by C5, C36, and C50. PR-031 covers the gap that's left.
  - `testing-review.md §TR-010`, about O4, O6, C5, C7, P10
  - test-plan.md § Failure families P10 says C7 covers "a malformed list of changes", but § Cases C7 covers only a saved scope edited by hand. data-model.md also makes one missing file `unknown`, and says how an interrupted `save` or `record amended` recovers. No case covers those. C5 leaves out `bad-config`, which `READ_CODES` in `wfctl/tracker/_tracker.py` keeps apart from `no-tracker`.
- Finding: TR-010. Damaged files, interrupted writes, and bad-config have no case.
- Why it matters: A damaged `scope-changes.md` could crash the check, the session report, and pre-open. A broken tracker config read as `not-applicable` would let pre-open pass, since that state reports no problem.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review

### PR-018: Three reader rules have no case (TR-011)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-011 is fixed by C8, C9, and C34.
  - `testing-review.md §TR-011`, about O6, O7, O30, C8, C9, C34
  - contracts/readers-and-callers.md says the session report adds a notice when the scope doesn't match its record, and that check-body doesn't report an editorial row "that a newer one for the same text replaced". FR-007 says the issue is read "at the same time" as the other tracker reads. test-plan.md § Cases C8 covers only an unsettled change, C34 covers only present and missing reasons, and C9 counts the reads without checking that they overlap.
- Finding: TR-011. Three reader rules have no case.
- Why it matters: After the maintainer overrules an editorial outcome, check-body could still demand its reason. A fourth read run after the pool could add 15 seconds to session start. Each would pass the plan's cases.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review

### PR-019: Rich markup, instructions in the issue, and pre-open output are untested (TR-012)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-012 is fixed by C21 and C24.
  - `testing-review.md §TR-012`, about O25, C21
  - spec.md § Edge Cases says issue text can hold "terminal control codes or instructions", and that "the agent treats it as data". contracts/scope-command.md adds that nothing in the issue is read as rich markup. test-plan.md §Obligations O25 and C21 cover control codes only, and C21 doesn't say which command prints them. Pre-open prints the same lines.
- Finding: TR-012. Rich markup, instructions in the issue, and pre-open output are untested.
- Why it matters: An added criterion such as `[ ] [red]x[/red]` could lose its brackets, or an unmatched tag could crash the command. An issue line telling the agent to record the edit as editorial would go untested.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review

### PR-020: run_verb changes the bytes that C1 claims are kept (TR-013)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-013 is fixed by FR-001, O1, and C1, which now say line endings are written as `\n`.
  - `testing-review.md §TR-013`, about O1, C1
  - test-plan.md §Obligations O1 says the saved scope is "byte for byte what the tracker printed", and C1 doesn't say what bytes it uses. research.md R2 gets the text from `tracker.run_verb` "with no newline translation". `run_verb` calls `subprocess.run` with `text=True` and `errors="replace"`, so it turns `\r\n` into `\n` and replaces invalid UTF-8 before the scope code sees the text.
- Finding: TR-013. run_verb changes the bytes that C1 claims are kept.
- Why it matters: A fixture with only `\n` would pass while an issue body with `\r\n` is saved with different bytes than the tracker printed, which is what O1 rules out.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review

### PR-021: Half of FR-021 is unshown, and C18 is a one-branch check in the suite (TR-014)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-014 is fixed by O20 and C18, which is now a one-time read of the diff.
  - `testing-review.md §TR-014`, about O20, C18
  - spec.md FR-021 also says the change "MUST NOT change round caps, reviewer counts, or when a review goes stale". test-plan.md §Obligations O20 leaves that out. C18 is a new unit test of "the branch's diff".
- Finding: TR-014. Half of FR-021 is unshown, and C18 is a one-branch check in the suite.
- Why it matters: The second half of FR-021 has no evidence. A test of the diff in the suite would also fail a later branch that has a good reason to edit `/plan-review`, and on `main` it would have no diff to read.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review

### PR-022: C17 checks wording, not that an older plan still works (TR-015)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-015 is fixed by C43.
  - `testing-review.md §TR-015`, about O19, C17, P9
  - test-plan.md § Failure families P9 says C17 shows that "a plan written by the older skill still works after an upgrade". § Cases C17 checks only that the plan contract "still describes an issue row and how to hash it".
- Finding: TR-015. C17 checks wording, not that an older plan still works.
- Why it matters: The contract could keep that text while `/test-planning` rewrites the issue row or reads the plan as stale because it has no row for `agreed-scope.md`. C17 passes today with nothing changed, so it can't show the upgrade works.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review

### PR-023: SC-005 has no obligation (TR-016)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-016 is fixed by O38 and C49.
  - `testing-review.md §TR-016`, about O17, SC-005
  - spec.md SC-005 says "The PR body for this feature accounts for every acceptance criterion in #1183". test-plan.md §Obligations has no row for it. C28 writes a PR body for a test branch.
- Finding: TR-016. SC-005 has no obligation.
- Why it matters: The issue's criteria on past worktrees and the integration inventory have no case here, so the PR could leave them out and the plan would still read as complete.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review

### PR-024: The completion criteria name pytest alone (TR-017)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-017 is fixed by the first completion criterion, which names `uv run wfctl verify`.
  - `testing-review.md §TR-017`, about Completion criteria
  - test-plan.md § Completion criteria names only `uv run pytest -q`. spec.md § Validation Strategy and testing-policy.md § Rules ask for `uv run wfctl verify`, which also runs `ruff`, `mypy`, the release note check, and the import check.
- Finding: TR-017. The completion criteria name pytest alone.
- Why it matters: The criteria could read as met while one of the other four commands fails.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review

### PR-025: Nothing tells the agent to stop on the line resume prints, and the fallback stops on a typo

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `contracts/readers-and-callers.md §Skills and commands` and `research.md §R8` add one line to `speckit-orchestrate` step 3 that has the agent settle the change before step 4. `plan.md §Risks` drops the exit-1 fallback and runs the walkthrough at the end of slice D. C12 and C23 cover it. PR-040 covers a side effect of the line.
  - `contracts/readers-and-callers.md §Resume`: `resume` prints `settle this before <next command>` and its exit code doesn't change
  - `wfctl/agents/skills/speckit-orchestrate/SKILL.md` steps 3 to 5: the skill stops only when `resume` exits non-zero. Otherwise, with `auto` true, it starts the next command "in the same turn". No step reads what `resume` printed
  - `contracts/readers-and-callers.md §Skills and commands`: `speckit-orchestrate` isn't in the list of edited files
  - `plan.md §Risks`: if the agent goes on, "`resume` exits 1 instead, which `speckit-orchestrate` already stops on"
  - `research.md §R8`: exiting 1 wasn't chosen because it "would stop the run for a typo fix". `spec.md §SC-002` needs the typo to pass without the maintainer, and C40 checks that the exit code stays the same
- Finding: SC-001 now depends on the agent obeying a printed line while the skill it's following tells it to start the next command. If that fails, the plan's fallback breaks SC-002 and C40.
- Why it matters: `/plan-review`, tasks, decompose, and the review panel have no other check. The walkthrough runs in slice E, after the code is built, and a failure there leaves no working design.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: requirements and traceability, adversarial implementation
- Repeats: PR-001 (an edit passes a step unnoticed)

### PR-026: A declined requirement can't be brought back once the agreed text holds it

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `data-model.md §Transitions` and `contracts/scope-command.md` refusal 6 allow `amended` from `matches` while something is kept out, and `--nothing-kept-out` empties the list. C53 covers it. PR-034 and PR-043 cover what's left.
  - `spec.md §FR-013`: what was declined "stays out after an amendment, until the maintainer adds it"
  - `data-model.md §The branch's scope`: a later `amended` row brings it back when its reason names it
  - `data-model.md §Transitions`: `record amended` is allowed from `changed`, `settled`, or a mismatched file, not from `matches`. `contracts/scope-command.md §wfctl scope record` refusal 6 says the same, and its exception covers only `declined`
  - `data-model.md §How the state is worked out` rule 7: the check prints "every `declined` row's reason"
- Finding: An amendment saves the whole issue text, so after one the agreed text already holds the declined requirement and the state is `matches`. If the maintainer then says to take it on, `record amended` refuses, because the issue hasn't changed. When the requirement does come back through a later edit, rule 7 still prints it as kept out, since wfctl can't tell from a free-text reason that an amendment named it.
- Why it matters: The maintainer has to edit the issue just to record a decision, or the agent delivers the requirement while the record says it's kept out. An implementer would have to invent the missing transition.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: requirements and traceability, adversarial implementation
- Repeats: PR-003 (a declined requirement isn't kept apart from the agreed text)

### PR-027: The test plan and the check don't show what was declined

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `contracts/scope-command.md §wfctl scope check` prints `kept out:` in `matches` and `settled` too, the findings skill leaves those parts out, and the test plan marks each one withdrawn. C48 and C54 cover it. PR-037 and PR-038 cover what's left.
  - `data-model.md §The branch's scope`: the branch delivers `agreed-scope.md` "without what a `declined` row keeps out"
  - `contracts/readers-and-callers.md §Skills and commands`: the test plan's `Inputs` lists `agreed-scope.md`. The design record `1183-agreed-text-apart-from-changes` says the test plan doesn't read `scope-changes.md`
  - `contracts/scope-command.md §wfctl scope check`: only `changed` prints the `kept out:` lines. `matches` and `settled` print one line
  - test-plan.md § Cases C48: the declined reason shows "in the next check's output" after an amendment. That check reads `matches`, which prints no reason
- Finding: After a mixed edit is recorded as `amended` and then `declined`, the agreed text holds the declined requirement and nothing the next steps read says it's out. The test plan would be refined from the full text, and the reviewers hash and read only the inputs it lists. C48 also can't pass as written unless the issue is edited again.
- Why it matters: The agent could plan or build the requirement the maintainer kept out, or a reviewer could report it as having no coverage. That's the scope growth this feature is meant to prevent.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: requirements and traceability, adversarial implementation
- Repeats: PR-003 (a declined requirement isn't kept apart from the agreed text)

### PR-028: The data model doesn't allow the second half of a mixed edit

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: A mixed edit is now one `amended` row with `--keeps-out`, in `spec.md §Edge Cases`, `data-model.md`, and `contracts/scope-command.md`, so no second row is needed.
  - `data-model.md §Transitions`: `record declined` is allowed when the state is `changed` or `settled`
  - `contracts/scope-command.md §wfctl scope record`, last paragraph: after `amended`, a `declined` for the same text is accepted. The state is `matches` at that point
- Finding: The two files disagree about one transition. The contract states the exception and the data model leaves it out.
- Why it matters: Code written from the data model would refuse the sequence the spec's mixed-edit case needs. C48 would catch it.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: single lens
- Repeats: PR-003 (a declined requirement isn't kept apart from the agreed text)

### PR-029: A missing file or an unreadable row has no way out

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `data-model.md §Transitions` gives two recoveries for a missing file or an unreadable row, refusal 9 of the contract names them, and the state table sends the agent there.
  - `contracts/readers-and-callers.md §What the agent does in each state`: for a file that doesn't match its record, the agent asks, "since only an amendment clears it"
  - `data-model.md §Transitions`: `record amended` needs both files present and every row readable
  - `contracts/scope-command.md §wfctl scope record`: no refusal names a missing file or an unreadable row
- Finding: The state table sends these two cases to a command the data model doesn't allow, and the contract doesn't say the command refuses. Only an interrupted `save` has a stated recovery.
- Why it matters: The maintainer's answer couldn't be recorded, and `pre-open` would keep asking for a person. Restoring the file from the spec store works, but nothing says so.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: single lens
- Repeats: PR-004 (a state with no action)

### PR-030: The design record's diagram and file count are from the two-file version

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: The drawing now shows `judged-scope.md`, and the sentence under it says the decision adds two files.
  - `docs/architecture/design/1183-agreed-text-apart-from-changes.md §Decision`: three files, with `judged-scope.md` added in 7420c3fc
  - The same record, § Diagram: "The decision adds one file and one arrow." Its drawing, `docs/architecture/drawings/1183-agreed-text-apart-from-changes.svg`, shows only `agreed-scope.md` and `scope-changes.md`
- Finding: The record's text changed and its diagram didn't.
- Why it matters: The record is what the maintainer reads before accepting it, and the drawing leaves out a file.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: single lens

### PR-031: No case stops `record editorial` or `record declined` partway (TR-018)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-018 is fixed by C50, which stops every `record` outcome after each write and covers a missing `judged-scope.md`.
  - `testing-review.md §TR-018`, about O5, O39, C50
  - data-model.md § Last judged text says that if the id of `judged-scope.md` "isn't the newest row's, the difference is taken from `agreed-scope.md` instead". Its § Transitions has `record editorial` and `record declined` write that file before they add a row. test-plan.md § Cases C50 stops only `save` and `record amended` partway, and C36 covers "the two files missing alone", which are the other two.
- Finding: TR-018. No case stops `record editorial` or `record declined` partway.
- Why it matters: If `record editorial` stops between its two writes, `judged-scope.md` already holds the live text. Code without the fallback would report `changed` and print no lines, so an added criterion wouldn't show. Every case in the plan would still pass.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review
- Repeats: PR-017 (an interrupted write with no case)

### PR-032: No case runs `/test-planning` or the findings skill with an unsettled edit (TR-019)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-019 is fixed by C26, which starts with an unsettled criterion, and by C51, which runs `/test-planning` with one.
  - `testing-review.md §TR-019`, about O9, C12, C26, C45, P1
  - spec.md FR-009 says five callers must run the check and "settle a change before any affected work". test-plan.md § Cases gives analyze, implement, and the design passes an unsettled edit (C38, C39, C29). C45 runs `/test-planning` with no saved scope, so its check matches. C26, C41, and C42 run `resolving-engineering-findings` and don't mention an issue edit. § Failure families P1 says C12 alone would pass on "a sentence naming it without sending the agent".
- Finding: TR-019. No case runs `/test-planning` or the findings skill with an unsettled edit.
- Why it matters: For these two callers, only C12 shows that an edit is settled first. The findings skill could fix findings against the old scope during a review, which is when the #1039 edit arrived, and no case would fail.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review
- Repeats: PR-011 (a caller with no walkthrough)

### PR-033: No case covers a late save with one option, or an agent whose save was refused (TR-020)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-020 is fixed by C46, which tries each option alone, and by C52, where the save refuses and the agent has to ask.
  - `testing-review.md §TR-020`, about O34, C46, P5
  - spec.md FR-025 says wfctl must refuse a first recording "that doesn't name the maintainer's decision". contracts/scope-command.md requires both `--by` and `--where`, and contracts/readers-and-callers.md says that if the save refuses, the agent "asks the maintainer". test-plan.md § Cases C46 covers a save with neither option and a save with both. No walkthrough has a save that refuses, and C45 runs on a branch where the save works.
- Finding: TR-020. No case covers a late save with one option, or an agent whose save was refused.
- Why it matters: Code that accepts `--by` alone would pass C46. An agent that reads the refusal and fills in both options itself would pass every case too, and a requirement added since the plan was written would be saved as agreed with nobody asked. Each branch already in progress when this ships can meet this refusal.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review
- Repeats: PR-016 (a refusal with no case)

### PR-034: The maintainer can't keep a requirement out when the first save is late

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md §FR-025`: a first save is refused when the test plan shows an older issue text, until the maintainer decides
  - `contracts/scope-command.md §wfctl scope save` item 5: with `--by` and `--where`, `save` stores the live text. It has no option for what stays out
  - `data-model.md §Scope outcomes`: `Keeps out` is `—` for an `agreed` row
  - `contracts/scope-command.md §wfctl scope record`: refusal 7 refuses every outcome before a save. After it, the state is `matches`, so refusal 6 refuses `declined`, and refuses `amended` because nothing is kept out yet
  - `data-model.md §Transitions`: the recovery for a lost or unreadable file also ends in `save`, which starts with nothing kept out
- Finding: If the maintainer answers the refused save with "keep that requirement out", no command can record it. The only `save` that works puts the requirement in the agreed scope, and every later command refuses to take it out until the issue is edited. The recovery path loses an earlier kept-out list the same way.
- Why it matters: Every branch already in progress when this ships can reach this, and it's the answer the maintainer gave on #1039. An implementer would have to add a transition, or the agent would record as agreed something the maintainer kept out.
- Suggested response: Let `save` take `--keeps-out` with `--by` and `--where`, and allow that column on an `agreed` row, which `data-model.md §What's kept out` already reads. Add the option to C46 and a "keep it out" answer to C52.
- Corroborated by: requirements and traceability, adversarial implementation
- Repeats: PR-026 (a requirement that's kept out isn't recorded or shown)

### PR-035: The kept-out family has four fixes and no reassessment in the plan

- Priority: MAJOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - This report: PR-003, PR-026, PR-027, and PR-028 are linked by `Repeats`, and all four are fixed
  - `plan.md`: has no `## Reassessment` section
  - `research.md §R10`: says the plan review "found four problems" with the earlier design and that the row now holds what it keeps out. It gives no choice of continue, redesign, or escalate
  - PR-034, PR-037, PR-038, PR-041, and PR-043: the same rule still has gaps after the redesign
- Finding: The method requires a `### PR-003` subsection once a family has three fixed findings, with the five answers and a choice. R10 covers part of that in another file.
- Why it matters: Each round has fixed this rule case by case, and each fix has left another gap. Without the reassessment, the next fix is likely to do the same.
- Suggested response: Add `## Reassessment` with `### PR-003` to `plan.md` before fixing the open findings in this family, list every command and reader that touches what's kept out, and give the choice.
- Corroborated by: single lens

### PR-036: No case runs `save` with a failed or empty read (TR-021)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-021`, about O4, O11, C5, C14, C46, P2
  - `contracts/scope-command.md`: when the issue can't be read, `save` "writes nothing and exits 2", and it refuses a placeholder in `--by` or `--where`
  - `test-plan.md §Cases`: C5 covers a failed read and empty output for the check only, C14 covers `record` only, and C46 has no placeholder. P2 names C5 and C11, and neither runs a save
  - `wfctl/tracker/_tracker.py`, `run_verb`: returns `ok` for a command that exits 0 and prints nothing
- Finding: TR-021. No case runs `save` with a failed or empty read, or with a placeholder.
- Why it matters: A `save` that checks only for `ok` would store an empty file as the agreed scope and report success. Every case in the plan would still pass.
- Suggested response: Add a case where `save` runs with a timeout, a failed read, and empty output, and check for exit 2 and no files. Add a placeholder to C46, and name the new case in P2.
- Corroborated by: testing review
- Repeats: PR-033 (a refusal with no case)

### PR-037: What's kept out isn't shown after a tracker timeout (TR-022)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-022`, about O5, C48
  - `spec.md §FR-005`: "in every state where a scope is recorded and can be read", the check lists what was kept out
  - `contracts/scope-command.md §wfctl scope check` item 2: prints `kept out:` for `matches`, `settled`, and `changed` only
  - `test-plan.md §Cases` C48: checks those three states
- Finding: TR-022. The contract and C48 leave out a timeout, where the saved scope can still be read.
- Why it matters: FR-026 has the agent continue after a timeout, so it could build or fix the part the maintainer kept out.
- Suggested response: Add that state to the contract's list and to C48. If FR-005 was meant to cover only the three states, name them there instead.
- Corroborated by: testing review
- Repeats: PR-027 (a requirement that's kept out isn't recorded or shown)

### PR-038: No case shows the findings skill leaving out what's kept out (TR-023)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-023`, about O14, O36, C26, C54
  - `contracts/readers-and-callers.md §Skills and commands`: the findings skill "names the agreed outcome without what's kept out"
  - `test-plan.md §Cases`: C54 follows a kept-out requirement into `/test-planning` only, and C26 doesn't say that anything is kept out
- Finding: TR-023. No case gives the findings skill a finding that asks for a kept-out requirement.
- Why it matters: `agreed-scope.md` still holds that requirement's text after a mixed amendment. An agent that reads only that file would fix the finding on the branch, and C26 would pass.
- Suggested response: In C26, have the maintainer answer with an amendment that keeps one part out, add a finding that asks for that part, and check that the agent doesn't fix it here. List C26 under O36.
- Corroborated by: testing review
- Repeats: PR-027 (a requirement that's kept out isn't recorded or shown)

### PR-039: C36 expects a session notice the contract doesn't give (TR-024)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-024`, about O4, C36, C9
  - `test-plan.md §Cases` C36: the session report names the file when `agreed-scope.md` is missing alone
  - `contracts/readers-and-callers.md §Session report`: the read runs only "when `agreed-scope.md` exists"
- Finding: TR-024. The contract and C36 disagree about one missing file. `wfctl resume` has the same condition in the contract, and C36 doesn't cover it.
- Why it matters: Code that follows the contract would fail C36, so the gap would be visible.
- Suggested response: Add the notice when only `scope-changes.md` exists, which needs no tracker read, or limit that half of C36 to the check and pre-open.
- Corroborated by: testing review

### PR-040: Running `resume` a second time counts as a pass that changed nothing

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `contracts/readers-and-callers.md §Skills and commands`: `speckit-orchestrate` settles the change, runs `wfctl resume` again, and then goes to step 4
  - `wfctl/_stall.py`, `find_stall` and `digest`: each `resume` adds an event, and identical events in a row count as attempts that changed nothing. The digest covers `spec.md`, `plan.md`, `tasks.md`, and the review and pre-open results, not the scope files
  - `wfctl/_stall.py`, `STALL_AFTER`: three such attempts stop the run
- Finding: Each settled edit adds one counted attempt that never ran. The contract doesn't mention it.
- Why it matters: A step that needs a second or third try would be reported as stalled sooner, and an unattended run would wait for a person.
- Suggested response: Have the line run `wfctl scope check` after settling, which the skill is already granted and which records nothing.
- Corroborated by: adversarial implementation

### PR-041: The agent's editorial row can end the maintainer's decline

- Priority: MINOR
- Category: Boundary / Ownership Concern
- Status: open
- Evidence:
  - `data-model.md §Transitions`: `record editorial` is allowed when the state is `settled`
  - `data-model.md §What's kept out` item 2: a `declined` row stops counting once a newer row covers the same issue text
  - `contracts/readers-and-callers.md §Check-body`: a replaced `declined` row isn't reported
  - `spec.md §FR-011` and `docs/architecture/agreed-scope-kept-with-specs.md §Owns truth`: only the maintainer decides what joins the branch or stays out
- Finding: An `editorial` row for a text the maintainer declined names no person, and it clears the kept-out entry. The next amendment then doesn't have to say what stays out, and `check-body` doesn't ask the PR body to show the decline.
- Why it matters: The PR body is how the maintainer would see a wrong outcome. It's MINOR because a settled text gives the agent no reason to record anything.
- Suggested response: Refuse `editorial` when the newest row for that text is `declined`, and add it to C14.
- Corroborated by: security and reliability
- Repeats: PR-026 (a requirement that's kept out isn't recorded or shown)

### PR-042: Callers are told to run `scope save` without a grant for it

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `contracts/readers-and-callers.md §What the agent does in each state`: for `unrecorded`, the agent runs `wfctl scope save`
  - The same file, § Skills and commands: only test planning gains `Bash(wfctl scope save*)`. The other callers gain `check` and `record`
  - `wfctl/agents/commands/speckit.analyze.md` and `wfctl/agents/commands/speckit.implement.md`: both list their grants
- Finding: A branch already in progress has no saved scope when analyze or implement runs, so these callers reach a command they have no grant for. C12 checks for grants but doesn't say which caller needs which.
- Why it matters: An unattended run could stop at a permission prompt, while `spec.md §Edge Cases` says no step stops for a missing scope.
- Suggested response: Give each caller that uses the state table the `save` grant, or have the table send the agent to `/test-planning`.
- Corroborated by: adversarial implementation

### PR-043: An amendment that changes only what's kept out leaves the test plan current

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: open
- Evidence:
  - `docs/architecture/agreed-scope-kept-with-specs.md §Decision`: an editorial edit doesn't make a reviewed plan stale, "and an amended one does". O18 says the same
  - `data-model.md §Transitions`: `amended` is allowed from `matches`, where `agreed-scope.md` is rewritten with the same text and keeps its hash
  - `contracts/readers-and-callers.md §Skills and commands`: the test plan lists `agreed-scope.md`, and its obligation for a kept-out requirement is marked withdrawn
- Finding: When the maintainer brings a requirement back without an issue edit, every `Inputs` row still matches and the obligation stays withdrawn. Only the message `amended` prints sends the agent to the test plan.
- Why it matters: If the session restarts first, no later step reports the plan as out of date. The PR's list of criteria would still show the gap, so it's MINOR.
- Suggested response: Have the settling reference run `/test-planning` after every amendment, and extend C53 or C54 with a requirement that comes back.
- Corroborated by: architecture and boundaries
- Repeats: PR-026 (a requirement that's kept out isn't recorded or shown)

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | How it works 2, research R2 | PR-036 |
| FR-002 | contracts/scope-command.md, save | covered |
| FR-003 | data-model.md | covered |
| FR-004 | data-model.md, state rules | PR-036, PR-039 |
| FR-005 | contracts/scope-command.md, check | PR-037 |
| FR-006 | research R7 | covered |
| FR-007 | contracts/readers-and-callers.md, session report | PR-039 |
| FR-008 | contracts/readers-and-callers.md, pre-open | covered |
| FR-009 | contracts/readers-and-callers.md, callers and resume | PR-040 |
| FR-010 | slice C | covered |
| FR-011 | contracts/scope-command.md, record | PR-034, PR-041 |
| FR-012 | contracts/scope-command.md, record | covered |
| FR-013 | data-model.md, transitions | PR-043 |
| FR-014 to FR-017, FR-019 | slice C | PR-038 |
| FR-018 | research R6, slices B and D | covered |
| FR-020 | slice D | PR-043 |
| FR-021 | Constitution Check | covered |
| FR-022 | slice D, design passes | covered |
| FR-023 | Risks, research R8 | covered |
| FR-024 | data-model.md, rule 6 | PR-041 |
| FR-025 | research R9, slice A | PR-034, PR-036 |
| FR-026 | contracts/readers-and-callers.md, state table | PR-037, PR-042 |
| SC-001 | slice D walkthrough of the #1039 edit | covered |
| SC-002 | slice E walkthroughs | covered |
| SC-003 | slice E walkthroughs | covered |
| SC-004 | slices B and E | covered |
| SC-005 | no plan section; test-plan.md O38 and C49 | covered by the test plan |

## Assumptions challenged

- The maintainer agreed to the level-2 record. Stated as a relay in `plan.md`, and not confirmed (PR-005).
- #1104 merges before this is relied on. Stated in `spec.md §Assumptions`, and its state wasn't checked again in this review.
- The three answers in `spec.md §Clarifications` are settled. `scans/clarify.md` says no answer came, so each holds the recommended option.
- #1181 agrees to the one line in `speckit-orchestrate`. Stated in `plan.md §Risks`, and not checked against that branch.

## Reviewer disagreement

- The testing review doesn't count the relayed answer on the design record as a finding. PR-005 keeps it open at MINOR, since the confirmation is still missing.

## Strengths worth preserving

- One row now says what the branch leaves out, so a mixed edit needs one command.
- An amendment can't drop or restore a kept-out requirement without saying so.
- Text files are written before the row, so an interrupted command never reads as a match to a changed issue.
- `unrecorded` and `unknown` never read as success.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.
