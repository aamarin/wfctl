# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 59b76636b309050f6f7297323b5e007f5ee076ea | technical strategy |
| spec.md | 356d43e257b6e4c203eaa9df8624a7a68b55930a | requirements |
| design.md | 5a5a6ef15f13eebbe4767f2f28e54b17d339e140 | design-record index |
| research.md | 43611311d6217c1afe02b2c39148d78c320c531d | planning evidence |
| data-model.md | c6790f78195413d8418de850595eb42ba7ebf397 | planning evidence |
| quickstart.md | ab16a469ad89e06c03bc7bff943b52c81b181c09 | walkthrough steps |
| contracts/status-hold.md | 3f4d5eeca2103a4d477062a6c249aa232896bbe6 | contract |
| contracts/testing-review-command.md | 8eff53174190964adbf0c632e15ed09f0dad3ee0 | contract |
| testing-review.md | 5a72c21be3aa77cf0f2437d7089ffc45dcfb5cd0 | testing review |
| agreed-scope.md | 72a403fd1ff4477d692581ad3799f4b8b57744a2 | agreed issue text |
| test-plan.md (planned part) | 7e9540e8edc6c2e71aa6bbf31afef8baa0e28f1d | test plan |
| docs/architecture/design/1367-implement-reader-holds-unreviewed-plan.md | fd7cd2f8442de55cfc89b443c18cf9445e4fed57 | design record |
| docs/architecture/pre-code-testing-review.md | 591192cdede707a8296057dfcc035855a8e0f386 | record this change amends |
| docs/architecture/design/1009-hold-names-person-approval.md | dbd8887f5c5c221ef8b73ba2e532989a6afe2f62 | proposed record behind the approval hold |
| docs/architecture/question-holds-unattended-run.md | 88acdac991629f5d695677fee62c050f445776fa | accepted record on asking under auto-approve |
| docs/architecture/wfctl-counts-the-passes.md | 0b47b74f1958c1db254b828ea026269934bc4ebd | record behind the stall count |
| .specify/memory/constitution.md | absent | constitution |
| plan-review.plan.md | 790b1673db68f039f408332193bf704b4d07d173 | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries, adversarial
  implementation and ambiguity, verification and evidence, risk and recovery,
  scope and simplicity
- Conditional lenses: security and reliability did not apply as a trust boundary
  lens, since the hold reads local files and the plan already says an agent can
  write the `Reviewed` line or a finding's status itself. Restart and retry were
  reviewed under risk.
- Changed since the earlier report: most of `plan.md`, for the redesign that
  limits the rule to implementation readiness. Every changed input was read in
  full, and the whole plan was reviewed against them. The two records behind
  asking and the stall count haven't changed and weren't read again.
- Existing code inspected: `wfctl/_evidence.py`, `wfctl/_pipeline.py`,
  `wfctl/_stall.py`, `wfctl/cli.py` (`next` and the status payload),
  `wfctl/evidence/_rounds.py`, `wfctl/session/_auto_continue.py`, and the
  shipped text of `design-passes`, `test-planning`, `testing-review`,
  `speckit-orchestrate`, and `speckit.implement.md`. No test or walkthrough
  was run.
- Reassessment: the family that starts at PR-009 has nine fixed findings, and the
  one that starts at PR-016 has four. `plan.md § Reassessment` has both
  subsections, each with five answers and a choice, and `### Delivery` replaces
  their choices with the redesign.
- Agreed criteria: `wfctl scope check` reports 3 of 3 with an obligation
- Record amendment: `docs/architecture/pre-code-testing-review.md` waits for the
  maintainer's acceptance, which is expected
- Reviewers: one agent in a fresh context, running the lenses in sequence, after
  a separate testing reviewer

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 5

No BLOCKER or MAJOR findings are open. PR-033 to PR-038 are fixed, since the
redesign removed the steps they were about. PR-012 is still open. PR-039 to
PR-042 are new, and the last round's fixes caused all four. None of the open
findings lets code start early.

## Findings

### PR-001: TR-001, two planned obligations have no case in the Cases table

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases`: C15 and C16 are now full four-cell rows
  - `test-plan.md § Obligations`: every case an obligation names has a row in `Cases`
- Finding: TR-001. The earlier plan had both case rows inside the `Obligations` table, so O20 and O21 named cases missing from `Cases`.
- Why it matters: A reader working from `Cases` leaves the contract row (FR-014) and the stall digest (research R4) without a test.
- Suggested response: Fixed by the revised `test-plan.md § Cases`.
- Corroborated by: the testing review

### PR-002: TR-002, the implement case leaves out two of the stops

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O15: lists the pending, older, mismatched, and unrecognized states
  - `test-plan.md § Cases` C10: reads every row of the contract's table, with and without the exception
- Finding: TR-002. The earlier plan checked states 1 and 2 only.
- Why it matters: The command could name `/plan-review` for an outdated review under the exception, while `next_command` names `/testing-review`.
- Suggested response: Fixed by the revised O15 and C10.
- Corroborated by: the testing review

### PR-003: TR-003, the decision table leaves out three plan states

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C1: lists an empty plan, a plan whose bytes aren't UTF-8, and several `Reviewed` lines in both orders
  - `test-plan.md § Obligations` O1, O2, and O4: state the outcome of each
- Finding: TR-003. The earlier C1 left out those three states.
- Why it matters: A test written from the C1 row skips a wrong command, a crash in `status`, and an old line that lifts the hold.
- Suggested response: Fixed by the revised C1, O1, O2, and O4.
- Corroborated by: the testing review

### PR-004: TR-004, the stop on an open BLOCKER is checked only as text

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O27 and O28, and `§ Cases` C21 and C22: read the hold on an open BLOCKER from the status payload
  - `test-plan.md § Obligations` O25 and `§ Cases` C17: a walkthrough under auto-approve in which a review leaves a BLOCKER open
- Finding: TR-004. The earlier plan checked the stop only by reading the skill's text.
- Why it matters: The instructions were the only stop on this path, and the status payload pointed at code.
- Suggested response: Fixed by O25, O27, O28, C17, C21, and C22.
- Corroborated by: the testing review

### PR-005: TR-005, the record case shows only part of its obligation

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C14: reads the check, the standalone review, the list of stops, and the `amended` line
  - `test-plan.md § Completion criteria` item 3: runs `wfctl arch check` on both records
- Finding: TR-005. The earlier C14 covered one of the four things O17 expects.
- Why it matters: Every case could pass with the standalone review or the `amended` line missing from the record.
- Suggested response: Fixed by the revised C14 and completion criterion 3.
- Corroborated by: the testing review

### PR-006: TR-006, two planned text edits have no obligation

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O24 and `§ Cases` C19: cover the `plan-review.md` text and the paragraph about a reviewer that couldn't start
- Finding: TR-006. The earlier test plan covered neither edit.
- Why it matters: `/plan-review` could go on describing the old rule with every case passing.
- Suggested response: Fixed by O24 and C19.
- Corroborated by: the testing review

### PR-007: TR-007, the hook is never checked with a missing plan

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases` C6: the hook names `/testing-review` for a missing and an outdated review, and `/test-planning` for a missing plan
- Finding: TR-007. The earlier C6 checked only `/testing-review`.
- Why it matters: The missing-plan path through the hook goes unshown.
- Suggested response: Fixed by the revised C6.
- Corroborated by: the testing review

### PR-008: TR-008, nothing checks that only one row of the test-planning skill changes

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O20: ends "No other line of the `test-planning` skill changes"
  - `test-plan.md § Completion criteria` item 6: checks the branch's diff under that skill
- Finding: TR-008. The limit on the edit had no check.
- Why it matters: Another branch owns that skill, and an extra edit would pass every case.
- Suggested response: Fixed by the revised O20 and completion criterion 6.
- Corroborated by: the testing review

### PR-009: The implement command still goes on past an open BLOCKER in a reviewed test plan

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md § The reader`: wfctl holds the `implement` step while a BLOCKER is open
  - `contracts/testing-review-command.md` `§ speckit.implement.md`: with the exception, a matching planned part with an open BLOCKER stops
- Finding: The first plan put the BLOCKER stop only in the skill section, so a restarted session went on to code. wfctl now holds the step, and the implement command stops there too.
- Why it matters: A restarted session could write code from a plan with an open BLOCKER.
- Suggested response: Fixed by the revised `plan.md § The reader` and the contract's table.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-010: A turn started with /testing-review or /test-planning isn't continued by the hook

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `plan.md § Routing`: puts both commands in `_HOLD_COMMANDS`, which `pipeline_commands` reads
  - `wfctl/cli.py` `_record_prompt`: the only caller of `pipeline_commands`, so the turn is recorded as `pipeline`
  - `test-plan.md § Obligations` O23 and `§ Cases` C18: start a turn with each command
- Finding: The earlier plan added the commands to `_LOOSE_COMMANDS` only, so the auto-continue hook let every stop in such a turn through. `plan.md` now replaces that choice from `research.md § R7`.
- Why it matters: Typing the command wfctl names is the ordinary way to start this review, and the way forward when a person opens a new session for it. Under auto-approve the run then stops silently at the first turn end instead of going on. C6 passes as written if its fixture starts the turn with another command.
- Suggested response: Fixed by the revised `plan.md § Routing`.
- Corroborated by: adversarial implementation

### PR-011: Other instructions still send the agent to /plan-review under the exception

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md § Risks`: says `speckit.tasks.md` still names `/plan-review`, and why that is safe
  - `design.md § Not Doing`: leaves the sentence alone, since another branch owns the contract row that says the same
  - `spec.md § FR-010`, `§ FR-014`: ask for the change in the implement command and row only
- Finding: An earlier plan didn't account for the sentence in `speckit.tasks.md` that names `/plan-review` whether or not the exception exists. The last revision removed the edit that fixed it. The plan now leaves the sentence out of scope on purpose and gives the reason.
- Why it matters: The agent runs a review the person set aside. `/plan-review` also clears the hold, so no review is skipped.
- Suggested response: Fixed by stating the limit in `plan.md § Risks` and `design.md § Not Doing`.
- Corroborated by: requirements and traceability

### PR-012: A stall under the hold names files the hold never reads

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md § The stall digest`: adds the hold to the digest only
  - `wfctl/_stall.py` `find_stall`: picks `unchanged` from `REVIEW_COVERED`, `PRE_OPEN_COVERED`, or `COVERED`, which is `spec.md`, `plan.md`, and `tasks.md`
- Finding: A run that stalls on this hold, such as one where no reviewer can start, reports the three artifacts as unchanged and leaves out `test-plan.md` and `testing-review.md`. The review and pre-open steps each have their own entry for this reason. No fix from the last round caused this.
- Why it matters: The person is sent to files that have nothing to do with the hold.
- Suggested response: Have the stall name `test-plan.md` and `testing-review.md` while the hold stands.
- Corroborated by: adversarial implementation

### PR-013: The walkthrough steps don't run this branch's wfctl in the scratch repository

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `quickstart.md § Set up`: puts this branch's `.venv/bin` first on `PATH` and installs the skills into the scratch repository
  - `.venv/bin/wfctl` and its editable install: load the `wfctl` package from this worktree, so `install-skills` copies this branch's skills
  - `wfctl/install/_settings.py` `MANAGED_PREFIX`: each installed hook runs `wfctl hook …`, which `PATH` resolves
  - `wfctl/session/_auto_continue.py` `read_status`: runs the same `wfctl` that started the hook
  - `quickstart.md`: now has steps for C17
- Finding: The earlier steps ran the installed release in the scratch repository, and had none for C17. Commands and hooks now reach this branch's code. PR-037 covers what the setup still leaves out.
- Why it matters: C12 and C13 are the evidence for the second and third acceptance criteria, and as written they fail at step 3 or exercise the wrong code.
- Suggested response: Fixed by the revised `quickstart.md`.
- Corroborated by: verification and evidence

### PR-014: With no test plan, the readiness entry names a command that can't help

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/testing-review-command.md` item 1: with a missing or empty plan, the agent runs `/test-planning` first
- Finding: With no plan, `next_command` says `/test-planning` and the readiness entry says `/testing-review`. The earlier contract had no answer for an agent that followed the second.
- Why it matters: An agent reading the list starts a reviewer with nothing to review.
- Suggested response: Fixed by contract item 1.
- Corroborated by: adversarial implementation

### PR-015: Three planning statements disagree with the current plan

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `design.md § Not Doing`: allows the implement row of the plan contract
  - `design.md § Recommended Direction`: names the hold and the implement command for an open BLOCKER
  - `plan.md § Technical Context`: "Four Python files" and "four edited skill or command files", which match `§ Project Structure`
- Finding: The earlier design left out the contract row and the second stop, and the file count was one short.
- Why it matters: A later session that reads `design.md` first could drop the contract row or the second stop.
- Suggested response: Fixed by the revised `design.md` and `plan.md`.
- Corroborated by: requirements and traceability

### PR-016: TR-009, no case checks the rule that says whether the refinement is still owed

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md § Text`: the agent asks right away, so no refinement is owed
  - `test-plan.md § Obligations` O14 and `§ Cases` C9: an open BLOCKER goes to the person without the one refinement
- Finding: TR-009. An earlier plan let the agent refine the plan once before it asked, and no case showed how a restarted session chose between the two. The maintainer removed that refinement.
- Why it matters: The skill could ask a person too early, or leave the rule out, with C9 passing.
- Suggested response: Fixed by the revised rule, O14, and C9.
- Corroborated by: the testing review

### PR-017: TR-010, no case reads the check made before the step closes

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O15: covers the check after the last task and the command it names
  - `test-plan.md § Cases` C10: reads that command with and without the exception
- Finding: TR-010. The earlier plan had no obligation or case for the closing check.
- Why it matters: The check could name the wrong command or lose its stop with C10 passing.
- Suggested response: Fixed by the revised O15 and C10.
- Corroborated by: the testing review
- Repeats: PR-002 (implement stops with no case)

### PR-018: TR-011, O20 doesn't say whether the contract row includes the open BLOCKER stop

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O20: says that, with the exception, implement stops on an open BLOCKER and names `/testing-review`
  - `§ Cases` C15: expects the same stops in both texts
- Finding: TR-011. C15 asked for a stop O20 didn't state.
- Why it matters: The author of C15 had to guess whether the row includes the open BLOCKER.
- Suggested response: Fixed by the revised O20.
- Corroborated by: the testing review

### PR-019: TR-012, no case reads the hold's reason in the step's annotation

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O5: the annotation shows the task count and the reason
  - `test-plan.md § Cases` C1: reads the annotation
- Finding: TR-012. The annotation had no case.
- Why it matters: The status line a person reads could lose the reason or the task count with every case passing.
- Suggested response: Fixed by the revised O5 and C1.
- Corroborated by: the testing review

### PR-020: Nothing on this path writes the marker that says the refinement is spent

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/testing-review-command.md` item 4: the agent doesn't run the one refinement before it asks
- Finding: An earlier plan read a marker that nothing on this path wrote. With no refinement before the answer, this path needs no marker.
- Why it matters: Without the marker, a restarted session refined the plan again instead of asking the person.
- Suggested response: Fixed by removing the refinement.
- Corroborated by: adversarial implementation
- Repeats: PR-009 (open BLOCKER rule on this path)

### PR-021: A person's answer doesn't lift the BLOCKER stop

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/testing-review-command.md` item 4: the answer goes through the paragraph in step 4 of `design-passes`
  - `wfctl/agents/skills/design-passes/SKILL.md § 4. Test first`, "A person lifts the stop by answering it": records the `answered:` line, then has the reviewer reassess
  - `test-plan.md § Obligations` O28: the hold lifts once the reviewer closes every BLOCKER
- Finding: An earlier plan had no step for the reply, so the run came back to the same question. The existing paragraph covers the reply now.
- Why it matters: An implementer had to invent the way out, or let any reply start the code.
- Suggested response: Fixed by reusing the existing paragraph.
- Corroborated by: adversarial implementation
- Repeats: PR-009 (open BLOCKER rule on this path)

### PR-022: At the BLOCKER stop, wfctl still sends the agent back to /speckit.implement

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md § Routing`: an open BLOCKER sets `approval`, so `attention` reports it
  - `wfctl/_pipeline.py` `_approval`: reads the current step's `approval` in any mode
  - `wfctl/session/_auto_continue.py` `_decide`: lets the stop through on any `attention` before it sends the agent back
  - `test-plan.md § Obligations` O27 and `§ Cases` C6: cover the hook
- Finding: An earlier plan ended the turn with nothing holding the run, and the hook sent the agent back to a command that stopped again. The approval hold now stops the run, in the same session and after a restart.
- Why it matters: An unattended run could use up its 3 sends without asking the person.
- Suggested response: Fixed by the revised `plan.md § Routing`.
- Corroborated by: adversarial implementation
- Repeats: PR-009 (open BLOCKER rule on this path)

### PR-023: TR-013, no case checks that this path goes on to /speckit.implement

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O14 and `§ Cases` C9: the path goes on through `speckit-orchestrate`
  - `test-plan.md § Obligations` O25 and `§ Cases` C17: check that the agent runs `/speckit.implement`
- Finding: TR-013. The earlier test plan left out the command that continues the run.
- Why it matters: An agent could start code without `/speckit.implement` and skip its scope, input, and task checks, with C9 passing.
- Suggested response: Fixed by O14, O25, C9, and C17.
- Corroborated by: the testing review
- Repeats: PR-016 (open BLOCKER text with no case)

### PR-024: TR-014, the walkthrough leaves out two restarts

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `§ Cases` C17: restarts while the BLOCKER is open
  - `test-plan.md § Obligations` O26: withdrawn, since the maintainer accepts a repeated question after an interruption
  - `§ Cases` C1, C2, and C22: show the hold after each change to the plan or the report
- Finding: TR-014. An earlier C17 left out two restarts. C17 now covers one, the maintainer accepted the result of the other, and nothing depends on a marker.
- Why it matters: A restarted session could refine the plan twice or miss an answer the person already gave.
- Suggested response: Fixed by the revised C17 and the maintainer's answer.
- Corroborated by: the testing review
- Repeats: PR-016 (open BLOCKER text with no case)

### PR-025: TR-015, no case reads the paragraph about the run that comes back from a review

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O24 and `§ Cases` C19: cover the paragraph about the run that comes back from a review
- Finding: TR-015. The edit had no obligation or case.
- Why it matters: The paragraph could go on naming only `/plan-review` with every case passing.
- Suggested response: Fixed by the revised O24 and C19.
- Corroborated by: the testing review
- Repeats: PR-006 (planned text edit with no obligation)

### PR-026: /testing-review starts a reviewer before anything reads the marker

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/testing-review-command.md` item 4: with the exception, a matching planned part, and an open BLOCKER, the agent starts no reviewer and asks
- Finding: An earlier contract started a reviewer before anything read the marker, so a restart could allow a second refinement. No refinement runs before the answer now.
- Why it matters: The agent could refine the plan a second time instead of asking the person.
- Suggested response: Fixed by the revised contract and the maintainer's decision.
- Corroborated by: adversarial implementation, requirements and traceability
- Repeats: PR-022 (open BLOCKER rule on this path)

### PR-027: Step 4's rule for the marker doesn't fit a plan that changed after coding started

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/testing-review-command.md` item 4: the path skips the one refinement, whether or not coding has started
- Finding: The earlier plan didn't say what the agent tells the reviewer when the plan changes partway through the tasks. The agent has nothing to tell it now, since the rule is the same at every point.
- Why it matters: A refinement that never ran could have read as spent.
- Suggested response: Fixed by removing the refinement.
- Corroborated by: adversarial implementation
- Repeats: PR-020 (open BLOCKER rule on this path)

### PR-028: TR-016, an answer that leaves the plan unchanged brings back the same question

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `wfctl/agents/skills/design-passes/SKILL.md § 4. Test first`, "A person lifts the stop by answering it": the reviewer reassesses after any answer
  - `wfctl/agents/skills/testing-review/SKILL.md § Findings` item 3: an `answered:` line that names the finding closes it
  - `test-plan.md § Obligations` O28 and `§ Cases` C17 and C22: cover a deferral that leaves the plan unchanged
- Finding: TR-016. The earlier contract started no reviewer on an unchanged plan, so a deferral brought back the same question. The session that gets the answer now has the reviewer reassess. PR-041 covers a narrower case, where that session can't start a reviewer.
- Why it matters: Implementation can't start even though the person answered. No code is written, so the stop is safe, but the only way out is to change a plan that needs no change.
- Suggested response: Fixed by reusing the existing paragraph, and by O28, C17, and C22.
- Corroborated by: the testing review, adversarial implementation
- Repeats: PR-021 (open BLOCKER rule on this path)

### PR-029: TR-017, the record case leaves out the open BLOCKER rule

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O17 and `§ Cases` C14: name the check, the open BLOCKER, the standalone review, and the pointer to the design passes
  - `docs/architecture/pre-code-testing-review.md § Decision`: states each of these
- Finding: TR-017. The earlier rows left out the rule the record states.
- Why it matters: A test that looks for any mention of the exception in the list would fail on the correct record. The record could also lose the new rule with every case passing.
- Suggested response: Fixed by the revised O17 and C14.
- Corroborated by: the testing review
- Repeats: PR-005 (record case shows part of its obligation)

### PR-030: The family that starts at PR-016 has three fixed findings and no reassessment

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `plan.md § Reassessment`: `### PR-016` has the five answers and the choice to redesign how the cases are written
- Finding: The family had three fixed findings and no subsection.
- Why it matters: The test plan has fallen behind this rule in each round that changed it, and PR-028 and PR-029 show it again. Without the reassessment, the next fix can repeat the pattern.
- Suggested response: Fixed by the new subsection.
- Corroborated by: verification and evidence

### PR-031: /testing-review doesn't refresh a test plan whose inputs changed

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/testing-review-command.md` item 1: refreshes the plan when an `Inputs` row doesn't match or a planning file has no row, before the reviewer starts
- Finding: The earlier contract sent a plan with a changed input to the reviewer, which would report a BLOCKER that nobody has to decide.
- Why it matters: An unattended run stops on a question the person has nothing to decide. This should be rare, since the tasks and decompose steps refresh the plan before implementation.
- Suggested response: Fixed by contract item 1.
- Corroborated by: adversarial implementation

### PR-032: The new rule doesn't say who decides a BLOCKER that names nobody

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `wfctl/agents/skills/design-passes/SKILL.md § 4. Test first`: the person `Decides` names, or the maintainer, answers, and a finding with no `Decides` is the maintainer's
  - `contracts/testing-review-command.md` item 4: sends the answer there
- Finding: The earlier rule didn't say who decides a BLOCKER with no `Decides`.
- Why it matters: The agent has to infer whom to ask and whose answer counts. The skill already accepts the maintainer's answer for any finding, so a wrong guess is unlikely.
- Suggested response: Fixed by reusing the existing step.
- Corroborated by: adversarial implementation

### PR-033: TR-018, no step has the plan cite the record that grants an exemption

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `wfctl/agents/skills/design-passes/SKILL.md § 4. Test first`, "A person lifts the stop by answering it": asks the maintainer for the accepted record or for the claim to be dropped, and passes `/test-planning` the answer and each open BLOCKER's ID
  - `contracts/testing-review-command.md` item 4: sends the answer there
- Finding: TR-018. The earlier contract had its own steps for an answer, and none of them had the plan cite the record once the maintainer accepted it. Those steps are gone, and the existing paragraph has the plan refined for that BLOCKER.
- Why it matters: The run couldn't go on, although the maintainer had settled the BLOCKER.
- Suggested response: Fixed by removing the separate steps.
- Corroborated by: the testing review, adversarial implementation
- Repeats: PR-028 (open BLOCKER rule on this path)

### PR-034: TR-019, C9 doesn't name two states of an open BLOCKER

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations` O28 and `§ Cases` C22: an `answered:` line alone doesn't lift the hold
  - `§ Cases` C21: a review with two open BLOCKERs
- Finding: TR-019. The earlier contract had rules for two states that C9 didn't name. The rules are gone, and tests of the hold cover both states.
- Why it matters: The author of C9 could have missed both states.
- Suggested response: Fixed by C21 and C22.
- Corroborated by: the testing review
- Repeats: PR-024 (open BLOCKER text with no case)

### PR-035: TR-020, a changed input passes a deferred BLOCKER to /test-planning

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `contracts/testing-review-command.md` item 1: a changed input passes no finding ID
  - `test-plan.md § Obligations` O15: the open BLOCKER check comes before the `Inputs` check
- Finding: TR-020. The earlier contract passed every answered BLOCKER to `/test-planning` when an input changed, including a deferred one. It passes none now. `plan.md § Risks` leaves the same conflict in the existing step 4 of `design-passes` to its own issue.
- Why it matters: The agent could fix what the person deferred.
- Suggested response: Fixed by contract item 1 and O15.
- Corroborated by: the testing review
- Repeats: PR-031 (changed input on this path)

### PR-036: The test plan contract's tasks row disagrees with the edited speckit.tasks.md

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md § Project Structure`: no longer lists `speckit.tasks.md`
  - `design.md § Not Doing`: says why the sentence stays
- Finding: The earlier plan edited the sentence in `speckit.tasks.md` and couldn't edit the contract row that describes it. The plan leaves both alone now, so they agree.
- Why it matters: The two texts would have named different commands for the same stop.
- Suggested response: Fixed by dropping the edit.
- Corroborated by: architecture and boundaries
- Repeats: PR-011 (other text that names /plan-review)

### PR-037: The walkthrough setup doesn't reach the states its steps need

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `quickstart.md § Set up` step 3: starts from a branch finished through `decompose`, with at least three incomplete tasks
  - `quickstart.md § Set up` step 6: starts every session with `/start-session`
- Finding: The earlier setup left `analyze` and `decompose` unfinished, never ran `/start-session`, and had one incomplete task for two walkthroughs.
- Why it matters: C12 would have failed at its first step, and C17 couldn't have shown the agent going on.
- Suggested response: Fixed by the revised `quickstart.md § Set up`.
- Corroborated by: verification and evidence
- Repeats: PR-013 (walkthrough setup)

### PR-038: Step 3 recognizes an applied answer only when an obligation cites it

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/testing-review-command.md`: has no step that looks for an obligation citing the answer
  - `wfctl/agents/skills/design-passes/SKILL.md § 4. Test first`, "A person lifts the stop by answering it": passes the ID of each open BLOCKER with the answer
- Finding: The earlier contract recognized an applied answer only when an obligation cited it, which some answers never lead to. The step is gone, and the existing paragraph passes the finding's ID.
- Why it matters: `/test-planning` could have run again each time, with no finding named.
- Suggested response: Fixed by removing the step.
- Corroborated by: adversarial implementation
- Repeats: PR-028 (open BLOCKER rule on this path)

### PR-039: TR-021, O11 doesn't list the case that shows it with an open BLOCKER

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Obligations` O11: lists only C7
  - `§ Cases` C21: shows O11 for finished tasks, a host block, and no exception
- Finding: TR-021. C21 names O11, and O11 doesn't name C21. The last round's fix caused this gap, since it added C21.
- Why it matters: C7 doesn't mention an open BLOCKER. Someone working from O11 would miss the case that does.
- Suggested response: Add C21 to O11's `Cases` cell.
- Corroborated by: the testing review
- Repeats: PR-001 (obligations and cases disagree)

### PR-040: TR-022, O29 gives no outcome for a report with bad bytes that still parses

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Obligations` O29: covers a missing report and one `read_findings` refuses
  - `§ Cases` C23: also tests a report with bytes that aren't UTF-8
  - `wfctl/evidence/_rounds.py` `load_report`: decodes with `errors="replace"`, so a bad byte in a finding's prose isn't refused
- Finding: TR-022. C23 tests a state O29 gives no outcome for. The last round's fix caused this gap, since it added both.
- Why it matters: The author of C23 could expect a hold where the existing reader finds every BLOCKER. A damaged heading is still refused, so no open BLOCKER gets through.
- Suggested response: Say in O29 and C23 that the report is decoded the way `load_report` does it. Bad bytes in a heading hold the step, and bad bytes in prose change nothing.
- Corroborated by: the testing review
- Repeats: PR-018 (a case tests what its obligation leaves out)

### PR-041: On a host with no subagents, a recorded deferral doesn't lead to a review

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `contracts/testing-review-command.md` item 4: with a BLOCKER open and the planned part unchanged, the agent starts no reviewer, "since a second review of the same plan would find the same BLOCKER"
  - `wfctl/agents/skills/testing-review/SKILL.md § Findings` item 3: an `answered:` line that names the finding closes it, so a second review can differ
  - `wfctl/agents/skills/design-passes/SKILL.md § 4. Test first`: the session that gets the answer runs `/test-planning` before the reviewer
  - `wfctl/agents/skills/testing-review/SKILL.md § Independence`: a session that wrote or refined the plan never runs the review itself
- Finding: Item 4 doesn't check whether the BLOCKER already has an answer. If the session that got the deferral can't start a subagent, it asks for a new session. When that session runs `/testing-review` on the unchanged plan, item 4 sends it back to the question instead of letting it review. Following the paragraph again makes that session the plan's author too. The last round's fix caused this gap, since the removed steps ran the reviewer once every BLOCKER had an answer.
- Why it matters: Starting a new session doesn't clear the hold by following the contract. This goes past the repeated question the maintainer accepts, since the next session gets the same result. It needs a host with no subagents and an answer that leaves the plan unchanged, and no code starts.
- Suggested response: Limit the rule in item 4 to a BLOCKER with no `answered:` line, and have C9 read that. This adds no way to settle a finding.
- Corroborated by: adversarial implementation
- Repeats: PR-038 (open BLOCKER rule on this path)

### PR-042: The attention detail tells the person to answer in a file only the reviewer writes

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `contracts/status-hold.md § Reasons` and `data-model.md § When it is set`: the detail reads "answer TR-001, TR-004 in testing-review.md"
  - `wfctl/agents/skills/design-passes/SKILL.md § 4. Test first`: the answer counts in the conversation, or in an issue comment the person confirms, and is recorded in `test-plan.md`
  - `wfctl/session/_auto_continue.py` `_decide`: prints the detail to the person as it is
- Finding: The detail can be read as telling the person to write the answer into `testing-review.md`. An answer there isn't one the existing workflow accepts, and the next review replaces the file. The last round's fix caused this, since it added the approval hold.
- Why it matters: A person who follows the line literally gives an answer nobody reads. The BLOCKER stays open, so no code starts.
- Suggested response: Reword the detail, such as "tell the agent how to settle TR-001, TR-004, described in testing-review.md".
- Corroborated by: requirements and traceability, risk and recovery

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| Agreed criterion 1 | plan.md § The reader, § Routing | covered by O1 to O4 |
| Agreed criterion 2 | plan.md § Text, quickstart.md | covered by O3, O13, and C12 |
| Agreed criterion 3 | plan.md § Text, the amended record | covered by O15, O17, and C13 |
| FR-001 | plan.md § The reader, data-model.md | covered |
| FR-002 | contracts/status-hold.md § Reasons | covered |
| FR-003 | data-model.md § When it is set | covered |
| FR-004 | plan.md § Routing | covered, PR-040 on an unreadable report |
| FR-005 | plan.md § Routing | covered |
| FR-006 | plan.md § The reader, research.md § R1 and § R3b | covered |
| FR-007 | research.md § R6 | covered |
| FR-008 | contracts/testing-review-command.md | covered |
| FR-009 | plan.md § Routing, § Text | covered, PR-042 on the detail's wording |
| FR-015 | contracts/testing-review-command.md item 4 | covered, PR-041 on a host with no subagents |
| FR-010 | contracts/testing-review-command.md § speckit.implement.md | covered |
| FR-011 | plan.md § Routing, research.md § R2 and § R5 | covered, PR-039 on its cases |
| FR-012 | test-plan.md O16 | covered, no code needed |
| FR-013 | the amended record | covered |
| FR-014 | plan.md § Project Structure | covered |
| SC-001, SC-003, SC-004 | test-plan.md C1, C3, C7, C21 | covered |
| SC-002 | quickstart.md | covered |

## Assumptions challenged

- An open BLOCKER's hold gives the outcomes `contracts/status-hold.md` states.
  This holds against the code. `next_step_content` returns `auto` false for every
  step with a reason today, so the new argument has to come first, as the plan
  says. `_approval` reads the current step in any mode, and `_derive_attention`
  reports it after a host block.
- An agent follows `next_command`. The plan says so, and C12 and C17 show it.
- Existing instructions can override a deferral. Step 4 of `design-passes` passes
  every open BLOCKER to `/test-planning` after any answer, and step 2 of
  `test-planning` changes the plan for each one. The `testing-review` skill and
  the plan contract say an `answered:` line closes a deferred finding with no
  change. This is a real conflict, and it's already on `main`. `plan.md § Risks`
  sends it to its own issue. The changed plan needs a new review before code
  starts, so no agreed criterion depends on it.
- A signed-off plan review routes as it does today, so wfctl adds no hold there.
  The agreed scope covers the exception only.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The hold calls the readiness check instead of repeating its rule, so the two
  can't disagree.
- wfctl holds on an open BLOCKER, so the stop no longer relies on the agent.
- The answer goes through the paragraph `design-passes` already has, and the plan
  adds no steps of its own for settling a finding.
- `_apply_block_hold` clears the hold command in the one place both callers share.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
