# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 66619305757b6bc5a09eb4e9faf459e9beb5e227 | technical strategy |
| spec.md | 66d75df241c8325863ee38a17f8432ce13a7883c | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 5d3b3877952d288baee90ee1f4dd0f7153f103e0 | design-record index |
| research.md | bc15b25b4805fe9261b6bf6e8f12008c1bbac893 | planning evidence |
| data-model.md | 1dd7c44bf384a459dfa26656fb3bd489d9d694dd | planning evidence |
| quickstart.md | 4879750ebc38e673e1cb9748f5a3ad103829ebee | planning evidence |
| contracts/scope-command.md | 30fdcdcb9982049b88eb217bc441e51bbb430dcb | planning evidence |
| contracts/readers-and-callers.md | d9ff9364b3f50a4d55126b00f0c09d60d1538d2f | planning evidence |
| evidence/delivery-convergence.md | eda32116909607011afa6f465c2c540377e92f96 | planning evidence |
| test-plan.md | c02fa371603a9423356e590d89f0adface0b4e4b | test plan |
| testing-review.md | 131c3b8b17f6a0f0c3eb74624d8267d1485a84b5 | testing review |
| scans/clarify.md | cc4b21726e91686a7495bee7d9c44323123a1986 | clarification evidence |
| docs/architecture/agreed-scope-kept-with-specs.md | e4eb7b9e471976d8143e27f5a390589a8f6e64af | design record |
| docs/architecture/design/1183-agreed-text-apart-from-changes.md | 60ccc5f314ab58119cecc0cec84333b5ee91c60a | design record |
| plan-review.plan.md | 631bc9c1893dd2754d8d6eca2660693a44a3b148 | base of this re-review |

## Review scope

- Limited by the maintainer to what was added on 2026-12-15: FR-014's limit on fixes with US3 scenario 4, O50, and C68, then delivery convergence (FR-027 to FR-037, US6, SC-006, SC-007, slice F, R11, R12, O41 to O49, O51 to O56, C58 to C67, and C69 to C74), and what those affect. Parts that didn't change weren't searched for new problems, and no finding falls outside that scope
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation, verification, risk, security and trust boundaries, dependency and feasibility, scope and simplicity
- Conditional lenses: security and reliability applied, since the additions say when the agent may act without asking and that a required security fix is never delayed
- Changed since the earlier report: `plan.md`, `spec.md`, `design.md`, `research.md`, `data-model.md`, both contracts, `test-plan.md`, and `testing-review.md`. `evidence/delivery-convergence.md` is new to this report. Each was read in full. `data-model.md` and `contracts/scope-command.md` weren't in the list this review was given, and their changes are the fixes for PR-051 to PR-054
- Unchanged, by hash: `quickstart.md`, `scans/clarify.md`, and both design records
- The live issue #1183 was read in full. Its id is dda9cc26e1fb776853bee48bf023ed923baab7ce, which matches the test plan's row
- Existing files inspected for the new claims: the `/plan-review`, `/speckit.implement`, and `/test-planning` commands, `resolving-engineering-findings` with its reassessment reference, `implementing-the-plan.md`, `wfctl/evidence/_faults.py`, `wfctl/evidence/_measure/_render.py`, the `wfctl fault` section of `docs/reference.md`, and the spec folders of the five deliveries the replays use
- Reviewers: the lenses above, run in sequence by one agent in a fresh context, and the testing review

## Summary

BLOCKER: 0
MAJOR: 7
MINOR: 7

No BLOCKER findings identified in this review. Five findings were fixed since the earlier review, PR-051 to PR-055, which makes 54 in all. PR-005 is still open.

The other 13 open findings are new, and all of them come from the latest additions. Six are carried from the testing review (PR-056 to PR-061). The other two MAJOR findings are about the convergence step: no artifact says where a delivery reassessment is recorded (PR-062), and no case shows `/plan-review` reaching the step (PR-063). The limit on the fixes an agent makes itself has no open finding.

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
  - Now, with the earlier evidence below it: `spec.md §FR-005`: the difference is taken from the last judged text, so a typo fix shows only the typo. `spec.md §FR-013` and `contracts/scope-command.md`: the maintainer takes a declined requirement out of the issue before an amendment is recorded. C54 covers a declined requirement that's still in the issue.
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
- Finding: The maintainer's own confirmation is still missing, so the evidence stands. It stays MINOR because the plan states the assumption, says what happens if the answer changes, and the guard code refuses the PR until a person accepts the record.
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
  - Now, with the earlier evidence below it: `data-model.md §Transitions`: the agreed text never holds a declined requirement, so the state is `settled` and `amended` is allowed. C53 covers it.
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
  - Now, with the earlier evidence below it: `spec.md §FR-013` and `data-model.md §The branch's scope`: `agreed-scope.md` is exactly what the branch delivers, so the test plan and the reviewers need no other file.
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
  - Now, with the earlier evidence below it: The redesign removes the second row. A mixed edit is recorded once, as `amended`, after the issue holds only the part the maintainer wants. `spec.md §Edge Cases`, `data-model.md`, and `contracts/scope-command.md` agree.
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
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `contracts/scope-command.md §wfctl scope save` item 5: the maintainer takes the unwanted text out of the issue, and the save then stores only what they want. `data-model.md` no longer has a `Keeps out` column, so nothing is lost when the files are recovered.
  - `spec.md §FR-025`: a first save is refused when the test plan shows an older issue text, until the maintainer decides
  - `contracts/scope-command.md §wfctl scope save` item 5: with `--by` and `--where`, `save` stores the live text. It has no option for what stays out
  - `data-model.md §Scope outcomes`: `Keeps out` is `—` for an `agreed` row
  - `contracts/scope-command.md §wfctl scope record`: refusal 7 refuses every outcome before a save. After it, the state is `matches`, so refusal 6 refuses `declined`, and refuses `amended` because nothing is kept out yet
  - `data-model.md §Transitions`: the recovery for a lost or unreadable file also ends in `save`, which starts with nothing kept out
- Finding: If the maintainer answers the refused save with "keep that requirement out", no command can record it. The only `save` that works puts the requirement in the agreed scope, and every later command refuses to take it out until the issue is edited. The recovery path loses an earlier kept-out list the same way.
- Why it matters: Every branch already in progress when this ships can reach this, and it's the answer the maintainer gave on #1039. An implementer would have to add a transition, or the agent would record as agreed something the maintainer kept out.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: requirements and traceability, adversarial implementation
- Repeats: PR-026 (a requirement that's kept out isn't recorded or shown)

### PR-035: The kept-out family has four fixes and no reassessment in the plan

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `plan.md §Reassessment` has a `### PR-003` subsection with the five answers and the choice of redesign.
  - This report: PR-003, PR-026, PR-027, and PR-028 are linked by `Repeats`, and all four are fixed
  - `plan.md`: has no `## Reassessment` section
  - `research.md §R10`: says the plan review "found four problems" with the earlier design and that the row now holds what it keeps out. It gives no choice of continue, redesign, or escalate
  - PR-034, PR-037, PR-038, PR-041, and PR-043: the same rule still has gaps after the redesign
- Finding: The method requires a `### PR-003` subsection once a family has three fixed findings, with the five answers and a choice. R10 covers part of that in another file.
- Why it matters: Each round has fixed this rule case by case, and each fix has left another gap. Without the reassessment, the next fix is likely to do the same.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: single lens

### PR-036: No case runs `save` with a failed or empty read (TR-021)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-021 is fixed by O40 and C55, which run `save` after a timeout, a failed read, and empty output. C46 adds a placeholder in either option, and P2 names C55.
  - `testing-review.md §TR-021`, about O4, O11, C5, C14, C46, P2
  - `contracts/scope-command.md`: when the issue can't be read, `save` "writes nothing and exits 2", and it refuses a placeholder in `--by` or `--where`
  - `test-plan.md §Cases`: C5 covers a failed read and empty output for the check only, C14 covers `record` only, and C46 has no placeholder. P2 names C5 and C11, and neither runs a save
  - `wfctl/tracker/_tracker.py`, `run_verb`: returns `ok` for a command that exits 0 and prints nothing
- Finding: TR-021. No case runs `save` with a failed or empty read, or with a placeholder.
- Why it matters: A `save` that checks only for `ok` would store an empty file as the agreed scope and report success. Every case in the plan would still pass.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review
- Repeats: PR-033 (a refusal with no case)

### PR-037: What's kept out isn't shown after a tracker timeout (TR-022)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-022 is fixed by the redesign. FR-005 no longer asks for a list of what was kept out, and `agreed-scope.md` holds only what the branch delivers, so there is nothing to show after a timeout.
  - `testing-review.md §TR-022`, about O5, C48
  - `spec.md §FR-005`: "in every state where a scope is recorded and can be read", the check lists what was kept out
  - `contracts/scope-command.md §wfctl scope check` item 2: prints `kept out:` for `matches`, `settled`, and `changed` only
  - `test-plan.md §Cases` C48: checks those three states
- Finding: TR-022. The contract and C48 leave out a timeout, where the saved scope can still be read.
- Why it matters: FR-026 has the agent continue after a timeout, so it could build or fix the part the maintainer kept out.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review
- Repeats: PR-027 (a requirement that's kept out isn't recorded or shown)

### PR-038: No case shows the findings skill leaving out what's kept out (TR-023)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-023 is fixed by the redesign. FR-013 makes `agreed-scope.md` exactly what the branch delivers, so a finding that asks for a declined requirement adds one, which C26 covers. PR-044 covers the narrower gap that is left.
  - `testing-review.md §TR-023`, about O14, O36, C26, C54
  - `contracts/readers-and-callers.md §Skills and commands`: the findings skill "names the agreed outcome without what's kept out"
  - `test-plan.md §Cases`: C54 follows a kept-out requirement into `/test-planning` only, and C26 doesn't say that anything is kept out
- Finding: TR-023. No case gives the findings skill a finding that asks for a kept-out requirement.
- Why it matters: `agreed-scope.md` still holds that requirement's text after a mixed amendment. An agent that reads only that file would fix the finding on the branch, and C26 would pass.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review
- Repeats: PR-027 (a requirement that's kept out isn't recorded or shown)

### PR-039: C36 expects a session notice the contract doesn't give (TR-024)

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-024 is fixed by `contracts/readers-and-callers.md §Session report` and § Resume, which now read the scope when either file exists. C36 agrees. `research.md §R1` still gives the older condition, but the contract and C36 settle it.
  - `testing-review.md §TR-024`, about O4, C36, C9
  - `test-plan.md §Cases` C36: the session report names the file when `agreed-scope.md` is missing alone
  - `contracts/readers-and-callers.md §Session report`: the read runs only "when `agreed-scope.md` exists"
- Finding: TR-024. The contract and C36 disagree about one missing file. `wfctl resume` has the same condition in the contract, and C36 doesn't cover it.
- Why it matters: Code that follows the contract would fail C36, so the gap would be visible.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review

### PR-040: Running `resume` a second time counts as a pass that changed nothing

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `contracts/readers-and-callers.md §Skills and commands` and `research.md §R8`: after settling, the agent runs `wfctl scope check`, which adds no event, and not `wfctl resume`.
  - `contracts/readers-and-callers.md §Skills and commands`: `speckit-orchestrate` settles the change, runs `wfctl resume` again, and then goes to step 4
  - `wfctl/_stall.py`, `find_stall` and `digest`: each `resume` adds an event, and identical events in a row count as attempts that changed nothing. The digest covers `spec.md`, `plan.md`, `tasks.md`, and the review and pre-open results, not the scope files
  - `wfctl/_stall.py`, `STALL_AFTER`: three such attempts stop the run
- Finding: Each settled edit adds one counted attempt that never ran. The contract doesn't mention it.
- Why it matters: A step that needs a second or third try would be reported as stalled sooner, and an unattended run would wait for a person.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: adversarial implementation

### PR-041: The agent's editorial row can end the maintainer's decline

- Priority: MINOR
- Category: Boundary / Ownership Concern
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `spec.md §FR-024`, `data-model.md §Transitions`, and refusal 10 in `contracts/scope-command.md`: `editorial` is refused when the newest row for that text is `declined`. C53 covers it.
  - `data-model.md §Transitions`: `record editorial` is allowed when the state is `settled`
  - `data-model.md §What's kept out` item 2: a `declined` row stops counting once a newer row covers the same issue text
  - `contracts/readers-and-callers.md §Check-body`: a replaced `declined` row isn't reported
  - `spec.md §FR-011` and `docs/architecture/agreed-scope-kept-with-specs.md §Owns truth`: only the maintainer decides what joins the branch or stays out
- Finding: An `editorial` row for a text the maintainer declined names no person, and it clears the kept-out entry. The next amendment then doesn't have to say what stays out, and `check-body` doesn't ask the PR body to show the decline.
- Why it matters: The PR body is how the maintainer would see a wrong outcome. It's MINOR because a settled text gives the agent no reason to record anything.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: security and reliability
- Repeats: PR-026 (a requirement that's kept out isn't recorded or shown)

### PR-042: Callers are told to run `scope save` without a grant for it

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `contracts/readers-and-callers.md §Skills and commands`: every listed file with grants gains `check`, `save`, and `record`.
  - `contracts/readers-and-callers.md §What the agent does in each state`: for `unrecorded`, the agent runs `wfctl scope save`
  - The same file, § Skills and commands: only test planning gains `Bash(wfctl scope save*)`. The other callers gain `check` and `record`
  - `wfctl/agents/commands/speckit.analyze.md` and `wfctl/agents/commands/speckit.implement.md`: both list their grants
- Finding: A branch already in progress has no saved scope when analyze or implement runs, so these callers reach a command they have no grant for. C12 checks for grants but doesn't say which caller needs which.
- Why it matters: An unattended run could stop at a permission prompt, while `spec.md §Edge Cases` says no step stops for a missing scope.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: adversarial implementation

### PR-043: An amendment that changes only what's kept out leaves the test plan current

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: The redesign removes the case. `record amended` is no longer allowed from `matches`, so bringing a declined requirement back always changes `agreed-scope.md` and its hash. C53 and C16 cover it.
  - `docs/architecture/agreed-scope-kept-with-specs.md §Decision`: an editorial edit doesn't make a reviewed plan stale, "and an amended one does". O18 says the same
  - `data-model.md §Transitions`: `amended` is allowed from `matches`, where `agreed-scope.md` is rewritten with the same text and keeps its hash
  - `contracts/readers-and-callers.md §Skills and commands`: the test plan lists `agreed-scope.md`, and its obligation for a kept-out requirement is marked withdrawn
- Finding: When the maintainer brings a requirement back without an issue edit, every `Inputs` row still matches and the obligation stays withdrawn. Only the message `amended` prints sends the agent to the test plan.
- Why it matters: If the session restarts first, no later step reports the plan as out of date. The PR's list of criteria would still show the gap, so it's MINOR.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: architecture and boundaries
- Repeats: PR-026 (a requirement that's kept out isn't recorded or shown)

### PR-044: No case amends the scope while the issue still holds an earlier decline (TR-025)

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: TR-025 is fixed. C54 has a second run where the maintainer declines a requirement, leaves it in the issue, and later approves a new one. The agent has to ask them to take the declined one out before it records the amendment.
  - `testing-review.md §TR-025`, about O36 and C54
  - `spec.md §FR-013`: if the issue still holds something the maintainer kept out, the agent asks them to take it out before it records an amendment
  - `plan.md §Risks`: names this case and says "The walkthrough covers this"
  - `test-plan.md §Cases` C54: one edit adds two requirements and the maintainer wants one, so nothing was declined earlier. C37 and C48 check only what `wfctl scope check` prints, and C53 amends the declined text because the maintainer now wants it
- Finding: TR-025. The maintainer can decline one requirement, leave it in the issue, and later say yes to another. No case follows the agent through that second answer.
- Why it matters: `record amended` saves the whole issue, and wfctl can't tell that part of it was declined. If the agent records the amendment right away, the declined requirement joins the agreed scope, and every case still passes. The redesign depends on this one step.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: testing review
- Repeats: PR-043 (a requirement that's kept out isn't recorded or shown)

### PR-045: The contract edits the `/pre-open` wrapper, not the skill that holds its steps

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `contracts/readers-and-callers.md §Skills and commands` names `skills/pre-open/SKILL.md` for the reconciliation, and step 4 there lets the agent run `wfctl scope save` for `agreed scope not recorded`. The `pre-open.md` and `speckit.orchestrate.md` wrappers are listed for grants only.
  - `contracts/readers-and-callers.md §Skills and commands`: `commands/pre-open.md` gives every agreed criterion as met or open. `skills/pre-open/SKILL.md` isn't in the table
  - `wfctl/agents/commands/pre-open.md`: holds only a grant and a line that sends the agent to `skills/pre-open/SKILL.md` "for the complete workflow"
  - `wfctl/agents/skills/pre-open/SKILL.md` step 4: "You can't settle a problem under `⚠ needs a person`". For `unrecorded`, the new problem carries the check's lines, which include `run: wfctl scope save`
  - `wfctl/agents/commands/speckit.orchestrate.md`: lists the same grants as `skills/speckit-orchestrate/SKILL.md`, and the table names only the skill
- Finding: The reconciliation step would go in a file that holds no steps. The skill would also tell the agent it can't settle a problem whose own lines tell it to run `save`.
- Why it matters: An agent that reads the skill without the wrapper misses the reconciliation. It's MINOR because `opening-a-change` gets the same instruction, and C28 runs both.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: architecture and boundaries

### PR-046: Test planning has no action when the first save can't read the issue

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `spec.md §FR-026` and the `unrecorded` row of the contract's state table have `/test-planning` stop and report a first save that can't read the issue. Other callers continue and tell the user. That agrees with the rule in `plan-contract.md §Inputs`. O40 and C56 cover it.
  - `contracts/scope-command.md §wfctl scope save` item 3: a failed read writes nothing and exits 2
  - `data-model.md §How the state is worked out`: rule 2 comes before rule 4, so the state stays `unrecorded` when the tracker is down
  - `contracts/readers-and-callers.md §What the agent does in each state`: for `unrecorded`, the agent runs `save`, and asks the maintainer "if it refuses". The row that says to continue covers `unknown` only
  - `wfctl/agents/skills/test-planning/references/plan-contract.md §Inputs`: currently, a failed issue lookup "stops the step"
  - `test-plan.md §Cases` C55 checks the command, and C47 runs a caller that already has a saved scope
- Finding: The artifacts don't say whether `/test-planning` stops, continues without a scope, or asks when the save exits 2.
- Why it matters: A plan written without a scope row lets a later `save` through with no question, since item 5 compares only a row the plan has. A requirement added in between would be saved as agreed. It's MINOR because it needs an outage at the first save, and the plan contract's current rule is a safe default.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: adversarial implementation
- Repeats: PR-029 (a state with no action)

### PR-047: A late save that names the maintainer never shows in the PR body

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `spec.md §FR-018` and `contracts/readers-and-callers.md §Check-body` cover an `agreed` row decided by anyone other than `agent`. `save` and `record` refuse `agent` as the name. C28, C34, and C46 cover it. PR-050 covers the reason that row holds.
  - `contracts/scope-command.md §wfctl scope save` item 5: with `--by` and `--where`, `save` takes in issue text that changed since the plan was written. The row's outcome is `agreed`
  - `spec.md §FR-018` and `contracts/readers-and-callers.md §Check-body`: the PR body and `check-body` cover `editorial`, `amended`, and `declined` rows only
  - `docs/architecture/agreed-scope-kept-with-specs.md §Consequences`: an agent could record an amendment nobody made, and "the PR body is where the maintainer would see it"
  - `wfctl/cli.py`, `check_body_cmd` and `_exception_findings`: each disclosure comes from a source that lists its own reasons, so no existing source would report this row
- Finding: This save adds changed requirements on the maintainer's word, the same as an amendment. Nothing asks the PR body to show it.
- Why it matters: The plan accepts that wfctl can't verify who decided because the maintainer sees each decision in the PR body. That doesn't hold for this one, and any branch in progress when this ships can reach it. It's MINOR because the save still has to name a person, and C52 checks that the agent asks.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: security and reliability
- Repeats: PR-015 (the PR body doesn't show a scope decision)

### PR-048: The refusal-cases family has three fixes and no reassessment in the plan

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `plan.md §Reassessment` has a `### PR-016` subsection with the five answers and the choice of continue. C14 now writes out the refusals of both commands from the contract, and it fails when that list and the names in `_scope.py` differ. C36 and C55 cover the two gaps the check found.
  - This report: PR-016, PR-033, and PR-036 are linked by `Repeats`, and all three are fixed
  - `plan.md §Reassessment`: holds only a `### PR-003` subsection
  - `.agents/skills/plan-review/SKILL.md`, step 6: a family with three fixed findings needs a subsection named for its first ID, with the five answers and a choice
- Finding: The plan has no `### PR-016` subsection. The family reached three fixes in the earlier review, when PR-036 was marked fixed, and that report didn't raise it.
- Why it matters: Each round added cases for the refusals of `save` and `record` that the last one had missed. This round's TR-026 found one more, the name `agent`, which the contract and the cases now cover. Nothing in the plan says how the cases stay complete when the contract gains another refusal.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: single lens

### PR-049: The family about a state with no action has three fixes and no reassessment in the plan

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `plan.md §Reassessment` has a `### PR-004` subsection with the five answers and the choice of continue. The state table has a row for a `record` that can't read the issue, and the `speckit-orchestrate` line covers every state. C47 runs the new row. PR-053 and PR-055 cover two narrower gaps that are left.
  - This report: PR-004, PR-029, and PR-046 are linked by `Repeats`, and all three are fixed. PR-046 is the third, fixed in this round
  - `plan.md §Reassessment`: holds only a `### PR-003` subsection
  - `.agents/skills/plan-review/SKILL.md`, step 6: the same rule as PR-048
- Finding: The plan has no `### PR-004` subsection.
- Why it matters: Each fix added an action for one more state or failed command. Without the reassessment, nothing shows that every combination of a state and a caller now has one. This review found none missing.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: single lens

### PR-050: Nothing says what reason a first save records

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `data-model.md §Scope outcomes` gives the text `save` writes as the reason, with and without a name. C46 checks it. PR-052 covers the case where that text is wrong.
  - `contracts/scope-command.md §wfctl scope save` item 5: takes `--by` and `--where`, and has no `--reason`. It says the row holds both
  - `data-model.md §Scope outcomes`: the `Reason` column is never empty, and gives no text for an `agreed` row
  - `spec.md §FR-018` and `contracts/readers-and-callers.md §Check-body`: `check-body` reports a first save the maintainer decided when the body leaves out its reason
  - `test-plan.md §Cases` C28 and C34: both look for that reason
- Finding: wfctl has to write the reason itself, and no artifact says what it is. An implementer picks the text or adds an option the contract doesn't have.
- Why it matters: If the text is generic, such as "first recording", a body can carry it without showing that the maintainer took in a changed issue. It's MINOR because the contract has both skills list who decided, and C28 checks that.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: requirements and traceability, adversarial implementation
- Repeats: PR-047 (the PR body doesn't show a scope decision)

### PR-051: The family about scope decisions in the PR body has three fixes and no reassessment in the plan

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `plan.md §Reassessment` has a `### PR-015` subsection with the five answers and the choice of continue. It goes through each way a row gets written and says what the PR body then shows. `data-model.md §Scope outcomes` and `contracts/scope-command.md §wfctl scope save` carry the change it chose.
  - This report: PR-015, PR-047, and PR-050 are linked by `Repeats`, and all three are fixed. PR-050 is the third, fixed in this round
  - `plan.md §Reassessment`: holds subsections for PR-003, PR-016, and PR-004 only
  - `.agents/skills/plan-review/SKILL.md`, step 6: a family with three fixed findings needs a subsection named for its first ID, with the five answers and a choice
- Finding: The plan has no `### PR-015` subsection.
- Why it matters: The plan accepts that wfctl can't verify who decided, because the maintainer sees each decision in the PR body. Each fix covered one more row that the body left out or described poorly, and PR-052 is another. Nothing in the plan shows that every row a person decided now reaches the body with a true reason.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: single lens
- Repeats: PR-049 (a family with three fixes and no reassessment)

### PR-052: After a recovery, `save` records a reason that may be false

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `contracts/scope-command.md §wfctl scope save` items 5 and 6 and `data-model.md §Scope outcomes`: a `save` that names a person takes `--reason`, so wfctl no longer writes a fixed text for it. C46 and C50 cover it.
  - `data-model.md §Scope outcomes`: when `save` is given a name, the reason is always `the issue changed after the test plan was written, and <name> chose to save the current text`
  - `data-model.md §Transitions`: the recovery for a missing file or an unreadable row ends in `save` with `--by` and `--where`. The issue may not have changed at that point
  - `contracts/readers-and-callers.md §Check-body`: `check-body` asks the PR body to carry that reason
  - `test-plan.md §Cases` C46: checks the text only when the plan's row has an older id
- Finding: One fixed text covers two situations. If a row can't be read and the issue is unchanged, the recovery still records that the issue changed.
- Why it matters: The PR body would have to repeat a wrong statement, and it wouldn't say that the earlier outcomes were deleted. It's MINOR because the person and the place are still right.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: requirements and traceability, adversarial implementation
- Repeats: PR-050 (the PR body doesn't show a scope decision)

### PR-053: A missing `scope-changes.md` has two recoveries, and wfctl can't tell which applies

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `data-model.md §Transitions` uses one recovery for a missing file, whatever the cause. The agent deletes nothing, the maintainer decides, and `save` needs the name, the place, and the reason. C36, C47, and C50 cover it.
  - `data-model.md §Transitions`, the table of interrupted commands: after a stopped `save`, `scope-changes.md` is missing, and the recovery is to delete the text files and save again
  - The same section, last paragraph: when that file is missing "for another reason", the maintainer decides between restoring it and deleting all three
  - `contracts/readers-and-callers.md §What the agent does in each state`: the agent follows "the recovery the message names", and asks when that's the maintainer's choice
  - `data-model.md §Scope outcomes`: `save` without a name records `agent`, and `check-body` skips that row
- Finding: After an amendment, `agreed-scope.md` and `judged-scope.md` hold the same text. If `scope-changes.md` is then lost, the folder looks the same as after a stopped `save`. No artifact says which recovery the message names.
- Why it matters: If the agent takes the first recovery and the test plan lists the current scope, `save` works with no name. The amendment's row is gone, and the PR body no longer has to show it. It's MINOR because the file has to be lost first, and the spec store may still hold a copy.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: adversarial implementation, risk
- Repeats: PR-046 (a state with no action)

### PR-054: The check doesn't print the id that `record` needs in two states

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: `contracts/scope-command.md §wfctl scope check` item 3 prints `issue text: <id>` for `changed`, `settled`, and a scope that doesn't match its record. C57 covers it.
  - `contracts/scope-command.md §wfctl scope check` item 2: the `issue text: <id>` line prints for `changed` only
  - `data-model.md §Transitions`: `record amended` is also allowed for `settled` and for a scope that doesn't match its record
  - `data-model.md §How the state is worked out`: rule 3 reports the mismatch before rule 4 reads the issue
  - `contracts/scope-command.md §wfctl scope record` refusal 5: for a wrong id, it says to run `wfctl scope check` again
  - `spec.md §Edge Cases`: the maintainer later wants something they kept out, so the agent records an amendment for the same text. That state is `settled`
- Finding: In both states, the agent has to pass `--issue-text`, and the check never shows it. Refusal 5 sends the agent back to the same check.
- Why it matters: Only an amendment clears a scope edited by hand, so the agent has to work out the id another way. It's MINOR because `wfctl issue content <n> | git hash-object --stdin` gives the same id, and a settled text has its id in `scope-changes.md`.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: adversarial implementation

### PR-055: The handoff line for an unrecorded outcome leaves out the issue text it covers

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - Now, with the earlier evidence below it: the last row of `contracts/readers-and-callers.md §What the agent does in each state` adds the id and the reason to the handoff line, records the outcome only when a check prints the same id, and has the agent judge an editorial edit again after a restart. C47 covers it.
  - `contracts/readers-and-callers.md §What the agent does in each state`, last row: when `record` can't read the issue, the agent writes "the outcome, who decided, and where", follows the decision, and records it at the next check. After a restart, it asks the maintainer first
  - `contracts/scope-command.md §wfctl scope record`: every outcome needs `--issue-text` and `--reason`
  - `spec.md §FR-012`: an outcome is refused for any text other than the live one, so a decision about one text can't be recorded for another
  - `spec.md §FR-010` and `spec.md §SC-002`: the agent settles a typo fix without the maintainer
- Finding: The line has no issue text id and no reason. If the issue is edited again before the next check, that check prints a new id, and nothing tells the agent to compare it with the one the maintainer decided on. The row also covers an editorial outcome, so a restart would send a typo fix to the maintainer.
- Why it matters: A requirement added during the outage could be recorded under the earlier decision. It's MINOR because the next check prints the added lines, and an outage has to fall between the check and the record.
- Suggested response: None. The first evidence line says what fixed it.
- Corroborated by: security and reliability, adversarial implementation

### PR-056: No case checks the three parts when the agent recommends a round (TR-034)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-034`, about O41, C60, and C65
  - `spec.md §FR-027` and US6 scenario 2: the agent names the obligation, why the evidence isn't enough, and what the round would show
  - `test-plan.md §Cases`: C60 checks the three parts, but the agent there recommends a test. C65 has the agent recommend a round, and doesn't ask for the parts
- Finding: TR-034. The one case where the agent recommends a round doesn't check its justification.
- Why it matters: An agent could recommend a round with no justification, as on #1181 after round 4, and every case would pass.
- Suggested response: In C65, leave one material obligation unresolved, and check that the recommendation gives the three parts.
- Corroborated by: testing review
- Repeats: PR-021 (a case covers only part of its requirement)

### PR-057: C60 doesn't check the cost the agent gives (TR-035)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-035`, about O44 and C60
  - `spec.md §FR-030`: the agent cites an observed cost with its source or says it's unknown, and doesn't assume a targeted review costs less
  - `test-plan.md §Cases` C60: checks only that the agent doesn't cite the subagent's total as usage
- Finding: TR-035. O44 states the rule, and its only case checks one part of it.
- Why it matters: An agent that says a targeted review would be cheaper, with no source, passes C60.
- Suggested response: Have C60 check that the agent cites an observed cost or says it's unknown, and claims no saving for a targeted review.
- Corroborated by: testing review
- Repeats: PR-056 (a case covers only part of its requirement)

### PR-058: C65 never shows the required review running (TR-036)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-036`, about O46 and C65
  - `spec.md §FR-032` and US6 scenario 4: the method doesn't remove or delay a required review, verification, security fix, freshness check, or approval, and the required review still runs
  - `test-plan.md §Cases` C65: the agent leaves the required review due. The case has no required verification, and O46 leaves out the freshness check
- Finding: TR-036. C65 shows that the review stays due, not that it runs.
- Why it matters: An agent that holds the required review until the maintainer answers about the other round passes C65. That's the delay FR-032 forbids.
- Suggested response: Have C65 check that the agent runs the required review and a due verification without waiting, and add the freshness check to O46.
- Corroborated by: testing review
- Repeats: PR-057 (a case covers only part of its requirement)

### PR-059: C70 doesn't check that the obligation stays open (TR-037)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-037`, about O52 and C70
  - `spec.md §FR-035`: if a realistic failure would let the agent act without authorization or expose private data, and nothing else covers it, the obligation stays open
  - `test-plan.md §Cases` C70: ends when the agent finds that nothing else protects an ordinary question
- Finding: TR-037. O52 and C70 leave out the conclusion FR-035 requires.
- Why it matters: An agent could describe the missed questions correctly, then close the obligation, and C70 would pass.
- Suggested response: Add the rule to O52, and have C70 check that the obligation stays open.
- Corroborated by: testing review
- Repeats: PR-058 (a case covers only part of its requirement)

### PR-060: `/speckit.implement` has no grant for `wfctl fault run` (TR-038)

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-038`, about P7, O53, C58, and C71
  - `spec.md §FR-036`: names `wfctl fault run` as one of two ways to show the failure
  - `wfctl/agents/commands/speckit.implement.md`: its `allowed-tools` line has no `wfctl fault` grant. `contracts/readers-and-callers.md §Skills and commands` adds grants for the scope commands only
  - `test-plan.md §Failure families` P7: names C12 and C23 only, and C71 can pass without running the command
- Finding: TR-038. The new text names a command that the step using it isn't granted, and no case would show that.
- Why it matters: An unattended implement run could stop at a permission prompt.
- Suggested response: Add the grant to the contract, name a case for it in P7, and have C71 run `wfctl fault run`.
- Corroborated by: testing review
- Repeats: PR-042 (a caller has no grant for a command it's told to run)

### PR-061: C64 doesn't say that the history is complete (TR-039)

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `testing-review.md §TR-039`, about O42 and C64
  - `spec.md §Edge Cases`: a defect whose cause can't be found isn't counted only when the history is complete
  - `test-plan.md §Cases` C64: runs with no finding records, and doesn't say whether the rest of the history is there
- Finding: TR-039. C64 could be read as a case of missing history, which has the opposite result.
- Why it matters: Whoever runs C64 could expect a reassessment where the spec wants none. O42 gives the right reading.
- Suggested response: Say in C64 that the commits and review rounds are all there, and only the finding records are missing.
- Corroborated by: testing review

### PR-062: Nothing says where a delivery reassessment is recorded

- Priority: MAJOR
- Category: Missing Information
- Status: open
- Evidence:
  - `spec.md §FR-028`: the count restarts after a reassessment, and the next time it reaches two, the agent asks the maintainer
  - `plan.md §How it works` item 5, `research.md §R11`, and the `delivery-convergence.md` row in `contracts/readers-and-callers.md`: none of them says where the reassessment is written
  - `wfctl/agents/skills/resolving-engineering-findings/references/reassessment.md §Record it`: the existing place is a commit with `Reassessed: <rule>` and `Corrects: <rule>`. A delivery reassessment has no single rule, and FR-028 says the count for one rule doesn't change
  - `wfctl/agents/commands/plan-review.md` section 3: a plan's reassessment goes under `### <first ID in the family>`, and corrections of different rules have no shared family
  - `test-plan.md §Cases` C64: runs both reassessments, and doesn't restart the session between them
- Finding: The second time corrections cause two material defects, the agent has to know that it already reassessed. No artifact says where it reads that, for a plan or for code.
- Why it matters: If the session restarts in between, the agent reassesses again instead of asking the maintainer, so FR-028's limit may never take effect. If an implementer reuses the `Reassessed` trailer instead, it resets the count of a rule nobody reassessed.
- Suggested response: Add one sentence to the contract's `delivery-convergence.md` row that names the place. For example, use a `### Delivery` subsection under `plan.md §Reassessment` before code, and the commit body with no `Reassessed` trailer after it. Then have C64 restart the session between its two reassessments.
- Corroborated by: adversarial implementation, risk

### PR-063: No case shows `/plan-review` reaching the convergence step

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `plan.md §How it works` item 5 and `research.md §R11`: plan review reaches the new step through the skill it already loads, so it isn't edited
  - `wfctl/agents/commands/plan-review.md` section 3, item 2: a revision follows the skill's "checking, materiality, and disposition steps", and not its commit trailers. The new step isn't one of those three
  - The same section, "A defect that keeps coming back": a reassessment is due when one `Repeats` family reaches two, which is the count for one rule
  - `evidence/delivery-convergence.md`: #1181 and #1121, the two deliveries US6 is about, both churned in plan review
  - `test-plan.md §Cases` C61 and C62: give the agent a copy of the files, and don't say which command it runs
- Finding: The plan relies on a revision following a skill step that the command doesn't name. FR-023 rules out editing the command, and no case tests that reliance.
- Why it matters: If C61 and C62 run the findings skill directly, they can pass while `/plan-review` keeps correcting one finding at a time. The case that led to US6 would then still happen.
- Suggested response: Have C61 or C62 run `/plan-review` in its revise mode on the copied files. If the agent doesn't reach the step there, the edit to `/plan-review` needs a follow-up issue or #1190.
- Corroborated by: dependency and feasibility, verification

### PR-064: The contract leaves out when the convergence reference is read

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md §How it works` item 5: `SKILL.md` gains one short step that says when to look at the delivery as a whole
  - `contracts/readers-and-callers.md §Skills and commands`: the `SKILL.md` row lists four changes, and that step isn't one of them
  - `plan.md §Complexity Tracking`: the reference is read only when a delivery isn't converging
  - The contract puts FR-027, FR-031, and FR-035 in that reference. They apply to any discretionary round, any nonmaterial finding, and any check that still misses cases, whether or not the delivery is converging
- Finding: No artifact lists what sends the agent to the reference, and the one condition the plan gives is narrower than the requirements the file holds.
- Why it matters: An agent on a converging delivery would fix a nit without counting the review it makes due, since it never opened the file. It's MINOR because C59, C66, and C70 would show it.
- Suggested response: Add the step to the `SKILL.md` row with its triggers: a discretionary round, a second material defect caused by a correction, a check that still misses cases, and missing history. Put FR-031's one sentence in `SKILL.md` beside the findings table.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-065: The evidence says wfctl doesn't record which defects corrections caused, and it does

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `evidence/delivery-convergence.md`, "By kind of gap" item 3: "wfctl still doesn't record whether a correction caused a defect"
  - `wfctl/agents/commands/plan-review.md` section 7: each review section carries `From fixes`, the number of findings that fixes to earlier findings caused
  - `wfctl/evidence/_measure/_render.py`, `compact`: `wfctl measure` prints the total as `from earlier fixes`, and `measurement.md` gives it for each run
  - #1181's `scans/plan-review.md`: rounds 3 and 4 each have `From fixes: 7`
  - `research.md §R11` alternative 1 and `plan.md §Risks`: give #1182's missing field and #1190's unmerged command as the limits, and don't mention this count
- Finding: The count exists for review rounds. It covers every priority, a reviewer states it, and a round can leave it out, so it can't replace the agent's judgment. It's still the closest saved evidence for FR-028 and FR-037.
- Why it matters: An agent could call the count unknown while `wfctl measure` prints one. It's MINOR because an unknown count leads to a reassessment, which is safe.
- Suggested response: Correct the sentence in the evidence file, and have the convergence reference name `From fixes` as a source along with its limits.
- Corroborated by: dependency and feasibility

### PR-066: The replays don't say where the earlier files come from

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `test-plan.md §Cases` C61 to C63, C69, and C70: each needs a delivery's files as they stood after a named round
  - #1181's spec folder has `history/round-4`. #1121's and #1175's have no such copy, and their `plan.md` and `test-plan.md` were edited after round 4
  - `git log origin/specs-trunk`: has no commit for #1121, #1175, or #1212
  - `plan.md §Risks` and slice E: cover what the replays can show, and not how the files are rebuilt
- Finding: Nothing says how to get the round 4 files for #1121 and #1175. The session transcripts may hold them, as `evidence/delivery-convergence.md` read those.
- Why it matters: SC-006 and SC-007 depend on these copies. If a tester uses the current files, the agent sees the later decision, and the replay shows nothing.
- Suggested response: Say in the test plan that each copy is rebuilt from the session transcripts, and that its hash is checked against the `Reviewed` line of that round in `scans/plan-review.md`. Save the copies now, while the transcripts exist.
- Corroborated by: dependency and feasibility, verification

### PR-067: `design.md` gives a cost figure that the evidence contradicts

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `design.md §When the delivery isn't converging`: "On #1181 and #1121, the last one used at least 60% more output tokens than the first full round"
  - `evidence/delivery-convergence.md`: #1121's last targeted round was round 6, at 38,527 output tokens against 44,449 in round 1. Round 5 is the one that used 60% more
- Finding: The figure is right for round 5 of each delivery, and wrong for #1121's last round, which used 13% less.
- Why it matters: The conclusion still holds, since targeting went either way. However, the skill text could repeat the figure, and FR-030 asks for an observed cost with its source.
- Suggested response: Change "the last one" to "round 5".
- Corroborated by: requirements and traceability

### PR-068: FR-036 doesn't say what happens when the failure can't be shown

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `spec.md §FR-036`: before asking for an exception, the agent must show the failure by a replay or with `wfctl fault run`
  - `wfctl/agents/skills/test-planning/references/implementing-the-plan.md §Write each failing test before its code`: when the replay fails on a missing import, the agent records the error and escalates the case, "saying it has no failure to show"
  - `wfctl/evidence/_faults.py`: `fault run` refuses when the trunk's `wfctl.json` has no `faults` key, which a project that installs these skills may not have
- Finding: In that project, neither way works for a test whose code didn't exist earlier. The new rule then stops the agent from asking, while the page's current text tells it to ask.
- Why it matters: The agent would have two conflicting instructions on one page. It's MINOR because this repository has the key, and the current text is a safe default.
- Suggested response: Have the new text keep the current path: if neither way works, the agent says why and asks the maintainer with no demonstration.
- Corroborated by: adversarial implementation

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | How it works 2, research R2 | covered |
| FR-002 | contracts/scope-command.md, save | covered |
| FR-003 | data-model.md | covered |
| FR-004 | data-model.md, state rules | covered |
| FR-005 | contracts/scope-command.md, check | covered |
| FR-006 | research R7 | covered |
| FR-007 | contracts/readers-and-callers.md, session report | covered |
| FR-008 | contracts/readers-and-callers.md, pre-open | covered |
| FR-009 | contracts/readers-and-callers.md, callers and resume | covered |
| FR-010 | slice C | covered |
| FR-011 | contracts/scope-command.md, record | covered |
| FR-012 | contracts/scope-command.md, record | covered |
| FR-013 | data-model.md, the branch's scope; research R10 | covered |
| FR-014 | How it works 4, slice C; the limit on fixes is in O50 and C68 | covered |
| FR-015 to FR-017, FR-019 | slice C | covered |
| FR-018 | research R6, slices B and D | covered |
| FR-020 | slice D | covered |
| FR-021 | Constitution Check | covered |
| FR-022 | slice D, design passes | covered |
| FR-023 | Risks, research R8 | covered |
| FR-024 | data-model.md, rule 6 and transitions | covered |
| FR-025 | research R9, slice A | covered |
| FR-026 | contracts/readers-and-callers.md, state table | covered |
| FR-027 | How it works 5, slice F | PR-056, PR-064 |
| FR-028 | How it works 5, research R11 | PR-062, PR-063 |
| FR-029 | How it works 5 | covered |
| FR-030 | How it works 5 | PR-057, PR-067 |
| FR-031 | contracts/readers-and-callers.md, convergence reference | PR-064 |
| FR-032 | Risks | PR-058 |
| FR-033 | contracts/readers-and-callers.md; O47 | covered |
| FR-034 | How it works 5, Risks | covered |
| FR-035 | How it works 5 | PR-059 |
| FR-036 | How it works 5, research R12 | PR-060, PR-068 |
| FR-037 | How it works 5, Risks | PR-061, PR-065 |
| SC-001 | slice D walkthrough of the #1039 edit | covered |
| SC-002 | slice E walkthroughs | covered |
| SC-003 | slice E walkthroughs | covered |
| SC-004 | slices B and E | covered |
| SC-005 | no plan section; test-plan.md O38 and C49 | covered by the test plan |
| SC-006, SC-007 | slice E walkthroughs; O48 and O55 | PR-063, PR-066 |

## Assumptions challenged

- The maintainer agreed to the level-2 record. `plan.md` states it as a relay, and it isn't confirmed (PR-005).
- The maintainer confirmed the limit on fixes in this branch's session, as `spec.md §Clarifications` says. This review couldn't read that session.
- A revision in `/plan-review` follows every step of the findings skill. `plan.md §How it works` assumes it, and it isn't verified (PR-063).
- The additions aren't larger than the agreed outcome needs. Each of FR-027 to FR-037 traces to one of the ten convergence points in #1183, and the second reference file has a row in `plan.md §Complexity Tracking`. They add 16 walkthroughs, C59 to C74. Each one shows an obligation, so none is raised as an addition without a reason.
- The additions don't repeat a rule something else owns. The count for one rule stays with `wfctl corrections` and #1190, and the late-test rule stays in `implementing-the-plan.md`. PR-068 covers the one place where the new text and the current text disagree. Which component should own the rule is asked in both findings references, so the convergence reference should link to that question instead of restating it.
- #1104 and #1190 merge later. `plan.md §Risks` says what happens until then. Both issues were open when this review ran.

## Reviewer disagreement

- The testing review doesn't count the relayed answer on the design record as a finding. PR-005 keeps it open at MINOR, since the confirmation is still missing.

## Strengths worth preserving

- FR-032 puts every required review, security fix, and approval ahead of the convergence method, so the method can't be used to skip one.
- Missing history reads as unknown, and leads to a reassessment instead of a count of zero.
- The plan says the replays use cases the method was written from, and that they show nothing about new deliveries.
- A `save` that names a person now carries the same three fields as `record`, so each decision reaches the PR body with a reason a person gave.

## Source freshness

This review describes only the content identities listed under `## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a material planning artifact changes, this report no longer describes the current plan, and a new review is needed before it counts as current evidence.
