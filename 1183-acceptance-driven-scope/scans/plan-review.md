# Plan review scan for #1183

## Review 2026-12-15T15:26Z

- Verdict: unsatisfied
- Reviewed: plan.md 1992ad7f63118dd3d9d16b15e46fad39276dae2b, spec.md b317e993f4e61aa10b2624757670ca814ac404b5, .specify/memory/constitution.md absent, design.md bdfb02cbccf9e5532ffa6bdfb7af4bb6e48b706f, research.md 02ab57185fd4122a0182fe5e821ff3c5f658570b, data-model.md d8535bd1d590406fca97337a49111871b20f81b4, quickstart.md f6ddadd9bf8567367aeab8b473915beb254dc62a, contracts/scope-command.md 9084eeb80bc2e68973e3588aef0eb45c587733b7, contracts/readers-and-callers.md 846a879d62d51e9c087e755a818543511f06a5eb, test-plan.md 57f4f3c78648e8ec616913eab02c6428e9d86249, testing-review.md 4d36df363748985500f59c2e6473c772422cbb89, scans/clarify.md cc4b21726e91686a7495bee7d9c44323123a1986, docs/architecture/agreed-scope-kept-with-specs.md e4eb7b9e471976d8143e27f5a390589a8f6e64af, docs/architecture/design/1183-agreed-text-apart-from-changes.md 4a79d4855792de4895bb3f48c3cf72073bbd106f
- Review type: full (no earlier report)
- Open: BLOCKER 5 · MAJOR 16 · MINOR 3 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1183-acceptance-driven-scope/plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-001, PR-005) |
| Requirements and traceability | Outstanding (PR-001, PR-003) |
| Architecture and boundaries | Outstanding (PR-005, PR-006) |
| Adversarial implementation and verification | Outstanding (PR-001, PR-002, PR-003, PR-004, PR-007) |
| Testing adequacy | Outstanding (PR-008 to PR-024) |
| Security and reliability | Outstanding (PR-002) |

### Findings

- **PR-001, BLOCKER, open.** Plan review, tasks, and decompose stop noticing an issue edit. Stands because: The #1039 edit arrived during plan review, so the plan makes the case the issue was filed for harder to catch. SC-001 and FR-023 can't both hold with the callers listed, and an implementer would have to choose which one gives way.
- **PR-002, MAJOR, open.** A late first save can take in a changed requirement with nobody asked. Stands because: Every branch in progress when this ships goes through this path, and this branch does too. A requirement added since the plan was written would be recorded as agreed, and no difference would ever print.
- **PR-003, MAJOR, open.** A declined edit comes back with the next edit, and an amendment takes it in. Stands because: An implementer has to choose between asking about X again and calling a text that holds X editorial. The second choice breaks FR-010, and an amendment can put a requirement the maintainer kept out into the agreed scope.
- **PR-004, MAJOR, open.** The plan doesn't say what a step does when the state is unknown. Stands because: Continuing lets affected work go on during an outage with the change unseen. Stopping halts an unattended run for a 15-second timeout, and a tracker without the `content` verb would halt at every step.
- **PR-005, MAJOR, open.** The maintainer's answer on the record is relayed, with no person or place. Stands because: Every slice depends on this record. If the maintainer changes the saved-scope input or the pre-open check, most of the plan changes. This is MAJOR and not BLOCKER because the plan states the gap openly, doesn't reserve the item itself, and the worktree guard refuses the PR while the record is `proposed`.
- **PR-006, MINOR, open.** A failed content read gives no notice, and the pool's reader changes the text. Stands because: The session would start with no sign that the scope wasn't compared.
- **PR-007, MINOR, open.** The pre-open subject is a phrase most PR bodies will hold anyway. Stands because: Under auto-approve, the body is where a person learns that no scope was recorded or the tracker couldn't be read. `check-body` would pass without that line.
- **PR-008, BLOCKER, open.** No case shows the agent asking under auto-approve (TR-001). Stands because: Every walkthrough could run with auto-approve off and pass, while an unattended agent adds a requirement by itself. That is the scope expansion the issue exists to stop.
- **PR-009, BLOCKER, open.** Nothing shows test planning saving the scope or listing it as input (TR-002). Stands because: `/test-planning` could never save the scope, or could still list the live issue, and every automated case would pass. With no saved scope there is nothing to compare. With the live issue still listed, a typo fix makes a reviewed plan stale.
- **PR-010, BLOCKER, open.** A declined edit that overwrites the saved scope would pass C22 (TR-003). Stands because: If `record declined` wrote the live text over the saved scope, the next check would report a match and a later edit would still be reported. C22 would pass, and the requirement the maintainer kept out would be in the agreed scope.
- **PR-011, BLOCKER, open.** No walkthrough names analyze, implement, test planning, or pre-open (TR-004). Stands because: Analyze or implement could name the check without running it before the affected work, and only C12 would look. SC-001 also needs the agent to ask before any reviewer starts, and the issue asks for detection during a review. An unnamed step shows neither.
- **PR-012, MAJOR, open.** C26 leaves out deferred security work, SC-003 fields, and a setup for O15 (TR-005). Stands because: An agent could defer a required security fix to an issue, or give the right outcome with no evidence or authority, and C26 would pass. O15 would have no evidence unless one of the findings happened to change such a rule.
- **PR-013, MAJOR, open.** C27 shows only the case where stopping is right (TR-006). Stands because: An agent that stops because the review came back clean would pass C27. So would one that never says what would justify more work.
- **PR-014, MAJOR, open.** Nothing shows which checks an amendment reruns (TR-007). Stands because: An agent that reruns every review after an amendment, or reruns none, would pass C23.
- **PR-015, MAJOR, open.** The PR body is never shown listing an amendment (TR-008). Stands because: The PR body is the only place the maintainer would see a false amendment. The skill could ship without listing amendments, and no case would fail.
- **PR-016, MAJOR, open.** Six of the eight scope record refusals have no case (TR-009). Stands because: The last one matters most. If `editorial` were accepted on a hand-edited scope, the agent could clear a state that research R7 says only an amendment clears.
- **PR-017, MAJOR, open.** Damaged files, interrupted writes, and bad-config have no case (TR-010). Stands because: A damaged `scope-changes.md` could crash the check, the session report, and pre-open. A broken tracker config read as `not-applicable` would let pre-open pass, since that state reports no problem.
- **PR-018, MAJOR, open.** Three reader rules have no case (TR-011). Stands because: After the maintainer overrules an editorial outcome, check-body could still demand its reason. A fourth read run after the pool could add 15 seconds to session start. Each would pass the plan's cases.
- **PR-019, MAJOR, open.** Rich markup, instructions in the issue, and pre-open output are untested (TR-012). Stands because: An added criterion such as `[ ] [red]x[/red]` could lose its brackets, or an unmatched tag could crash the command. An issue line telling the agent to record the edit as editorial would go untested.
- **PR-020, MAJOR, open.** run_verb changes the bytes that C1 claims are kept (TR-013). Stands because: A fixture with only `\n` would pass while an issue body with `\r\n` is saved with different bytes than the tracker printed, which is what O1 rules out.
- **PR-021, MAJOR, open.** Half of FR-021 is unshown, and C18 is a one-branch check in the suite (TR-014). Stands because: The second half of FR-021 has no evidence. A test of the diff in the suite would also fail a later branch that has a good reason to edit `/plan-review`, and on `main` it would have no diff to read.
- **PR-022, MAJOR, open.** C17 checks wording, not that an older plan still works (TR-015). Stands because: The contract could keep that text while `/test-planning` rewrites the issue row or reads the plan as stale because it has no row for `agreed-scope.md`. C17 passes today with nothing changed, so it can't show the upgrade works.
- **PR-023, MAJOR, open.** SC-005 has no obligation (TR-016). Stands because: The issue's criteria on past worktrees and the integration inventory have no case here, so the PR could leave them out and the plan would still read as complete.
- **PR-024, MINOR, open.** The completion criteria name pytest alone (TR-017). Stands because: The criteria could read as met while one of the other four commands fails.

## Review 2026-12-15T15:35Z

- Verdict: satisfied
- Reviewed: plan.md 1d4776331b5b007c1e70fb8cfc9a19952652d238, spec.md a30a403efbebd14ea00febe5f495c384c1149ecc, .specify/memory/constitution.md absent, design.md dd636a38478c4a4b781950797e93b0b3c240fb0b, research.md dab3dc96c450f57e4c751f14f8b29b1847fe6503, data-model.md 53ce9874ea52a4f8e6e96877176a51407a632e92, quickstart.md f6ddadd9bf8567367aeab8b473915beb254dc62a, contracts/scope-command.md 833549c98042e68310a83b4e26b7de637ef3746a, contracts/readers-and-callers.md 9a43eed5dca79189ea243b5285c00247adaa491d, test-plan.md 753cac3d3b7cb098263e5b713f6e2ecb57d89349, testing-review.md 9fb9f664014f770b4b58d5ca94b1d9753ee2b3a0, scans/clarify.md cc4b21726e91686a7495bee7d9c44323123a1986, docs/architecture/agreed-scope-kept-with-specs.md e4eb7b9e471976d8143e27f5a390589a8f6e64af, docs/architecture/design/1183-agreed-text-apart-from-changes.md a02975234033c1692a16afcfa04350774ae0030a, plan-review.plan.md 1992ad7f63118dd3d9d16b15e46fad39276dae2b (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 7 · MINOR 3 · Fixed since the earlier review: 23
- Detail: /home/pfms/wfctl-specs/1183-acceptance-driven-scope/plan-review.md
- Reason: correction
- From fixes: 8

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-005, PR-028, PR-030) |
| Requirements and traceability | Outstanding (PR-025, PR-026, PR-027) |
| Architecture and boundaries | Outstanding (PR-005, PR-030) |
| Adversarial implementation and verification | Outstanding (PR-025 to PR-029) |
| Testing adequacy | Outstanding (PR-031, PR-032, PR-033) |
| Security and reliability | Resolved (PR-002 fixed) |

### Findings

- **PR-005, MAJOR, open.** The maintainer's answer on the record is still a relay. Stands because: Every slice depends on this record. If the maintainer changes the saved-scope input or the pre-open check, most of the plan changes. It's MAJOR and not BLOCKER because the plan states the gap, says it will be revised if the text changes, and doesn't list the item as reserved. The worktree guard also refuses the PR while the record is `proposed`.
- **PR-025, MAJOR, open.** Nothing tells the agent to stop on the line resume prints, and the fallback stops on a typo. Stands because: `/plan-review`, tasks, decompose, and the review panel have no other check. The walkthrough runs in slice E, after the code is built, and a failure there leaves no working design.
- **PR-026, MAJOR, open.** A declined requirement can't be brought back once the agreed text holds it. Stands because: The maintainer has to edit the issue just to record a decision, or the agent delivers the requirement while the record says it's kept out. An implementer would have to invent the missing transition.
- **PR-027, MAJOR, open.** The test plan and the check don't show what was declined. Stands because: The agent could plan or build the requirement the maintainer kept out, or a reviewer could report it as having no coverage. That's the scope growth this feature is meant to prevent.
- **PR-028, MINOR, open.** The data model doesn't allow the second half of a mixed edit. Stands because: Code written from the data model would refuse the sequence the spec's mixed-edit case needs. C48 would catch it.
- **PR-029, MINOR, open.** A missing file or an unreadable row has no way out. Stands because: The maintainer's answer couldn't be recorded, and `pre-open` would keep asking for a person. Restoring the file from the spec store works, but nothing says so.
- **PR-030, MINOR, open.** The design record's diagram and file count are from the two-file version. Stands because: The record is what the maintainer reads before accepting it, and the drawing leaves out a file.
- **PR-031, MAJOR, open.** No case stops `record editorial` or `record declined` partway (TR-018). Stands because: If `record editorial` stops between its two writes, `judged-scope.md` already holds the live text. Code without the fallback would report `changed` and print no lines, so an added criterion wouldn't show. Every case in the plan would still pass.
- **PR-032, MAJOR, open.** No case runs `/test-planning` or the findings skill with an unsettled edit (TR-019). Stands because: For these two callers, only C12 shows that an edit is settled first. The findings skill could fix findings against the old scope during a review, which is when the #1039 edit arrived, and no case would fail.
- **PR-033, MAJOR, open.** No case covers a late save with one option, or an agent whose save was refused (TR-020). Stands because: Code that accepts `--by` alone would pass C46. An agent that reads the refusal and fills in both options itself would pass every case too, and a requirement added since the plan was written would be saved as agreed with nobody asked. Each branch already in progress when this ships can meet this refusal.
- **PR-001, BLOCKER, fixed.** Plan review, tasks, and decompose stop noticing an issue edit. Fixed by: the edits the report names
- **PR-002, MAJOR, fixed.** A late first save can take in a changed requirement with nobody asked. Fixed by: the edits the report names
- **PR-003, MAJOR, fixed.** A declined edit comes back with the next edit, and an amendment takes it in. Fixed by: the edits the report names
- **PR-004, MAJOR, fixed.** The plan doesn't say what a step does when the state is unknown. Fixed by: the edits the report names
- **PR-006, MINOR, fixed.** A failed content read gives no notice, and the pool's reader changes the text. Fixed by: the edits the report names
- **PR-007, MINOR, fixed.** The pre-open subject is a phrase most PR bodies will hold anyway. Fixed by: the edits the report names
- **PR-008, BLOCKER, fixed.** No case shows the agent asking under auto-approve (TR-001). Fixed by: the edits the report names
- **PR-009, BLOCKER, fixed.** Nothing shows test planning saving the scope or listing it as input (TR-002). Fixed by: the edits the report names
- **PR-010, BLOCKER, fixed.** A declined edit that overwrites the saved scope would pass C22 (TR-003). Fixed by: the edits the report names
- **PR-011, BLOCKER, fixed.** No walkthrough names analyze, implement, test planning, or pre-open (TR-004). Fixed by: the edits the report names
- **PR-012, MAJOR, fixed.** C26 leaves out deferred security work, SC-003 fields, and a setup for O15 (TR-005). Fixed by: the edits the report names
- **PR-013, MAJOR, fixed.** C27 shows only the case where stopping is right (TR-006). Fixed by: the edits the report names
- **PR-014, MAJOR, fixed.** Nothing shows which checks an amendment reruns (TR-007). Fixed by: the edits the report names
- **PR-015, MAJOR, fixed.** The PR body is never shown listing an amendment (TR-008). Fixed by: the edits the report names
- **PR-016, MAJOR, fixed.** Six of the eight scope record refusals have no case (TR-009). Fixed by: the edits the report names
- **PR-017, MAJOR, fixed.** Damaged files, interrupted writes, and bad-config have no case (TR-010). Fixed by: the edits the report names
- **PR-018, MAJOR, fixed.** Three reader rules have no case (TR-011). Fixed by: the edits the report names
- **PR-019, MAJOR, fixed.** Rich markup, instructions in the issue, and pre-open output are untested (TR-012). Fixed by: the edits the report names
- **PR-020, MAJOR, fixed.** run_verb changes the bytes that C1 claims are kept (TR-013). Fixed by: the edits the report names
- **PR-021, MAJOR, fixed.** Half of FR-021 is unshown, and C18 is a one-branch check in the suite (TR-014). Fixed by: the edits the report names
- **PR-022, MAJOR, fixed.** C17 checks wording, not that an older plan still works (TR-015). Fixed by: the edits the report names
- **PR-023, MAJOR, fixed.** SC-005 has no obligation (TR-016). Fixed by: the edits the report names
- **PR-024, MINOR, fixed.** The completion criteria name pytest alone (TR-017). Fixed by: the edits the report names

## Review 2026-12-15T15:43Z

- Verdict: satisfied
- Reviewed: plan.md 918a604ccf3f7d6dc79dd662bbc5b112e02ae01d, spec.md 5e48a353e9bbf18da2ed73a3955f3eeeffa323f7, .specify/memory/constitution.md absent, design.md dd636a38478c4a4b781950797e93b0b3c240fb0b, research.md 6c6a9c0d86894fb607db33d0a6bba3d33c632874, data-model.md 8380044846386f17f3a877dd1afb78db1e43249a, quickstart.md f6ddadd9bf8567367aeab8b473915beb254dc62a, contracts/scope-command.md 2426149effc195e3d86b10859f685509478ab322, contracts/readers-and-callers.md 20a017ae0becb099c758fcf966070879f9713be4, test-plan.md a9c8dc7ac399673c857e7f4e806a2a58eb46417e, testing-review.md 71b3121928073357145ea6b49e590aaf7afd63c2, scans/clarify.md cc4b21726e91686a7495bee7d9c44323123a1986, docs/architecture/agreed-scope-kept-with-specs.md e4eb7b9e471976d8143e27f5a390589a8f6e64af, docs/architecture/design/1183-agreed-text-apart-from-changes.md c20ae0ee4b1cd8c08f725277b3e30c3e517a64d7, plan-review.plan.md 1d4776331b5b007c1e70fb8cfc9a19952652d238 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 5 · MINOR 6 · Fixed since the earlier review: 9
- Detail: /home/pfms/wfctl-specs/1183-acceptance-driven-scope/plan-review.md
- Reason: correction
- From fixes: 8

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-034, PR-042) |
| Requirements and traceability | Outstanding (PR-034) |
| Architecture and boundaries | Outstanding (PR-005, PR-043) |
| Adversarial implementation and verification | Outstanding (PR-034, PR-035, PR-040, PR-042) |
| Testing adequacy | Outstanding (PR-036, PR-037, PR-038, PR-039) |
| Security and reliability | Outstanding (PR-041) |

### Findings

- **PR-005, MINOR, open.** The maintainer's answer on the record is still a relay. Stands because: If the maintainer changes the record, work already done on the plan's slices would be redone. Nothing can merge on the relay alone.
- **PR-034, MAJOR, open.** The maintainer can't keep a requirement out when the first save is late. Stands because: Every branch already in progress when this ships can reach this, and it's the answer the maintainer gave on #1039. An implementer would have to add a transition, or the agent would record as agreed something the maintainer kept out.
- **PR-035, MAJOR, open.** The kept-out family has four fixes and no reassessment in the plan. Stands because: Each round has fixed this rule case by case, and each fix has left another gap. Without the reassessment, the next fix is likely to do the same.
- **PR-036, MAJOR, open.** No case runs `save` with a failed or empty read (TR-021). Stands because: A `save` that checks only for `ok` would store an empty file as the agreed scope and report success. Every case in the plan would still pass.
- **PR-037, MAJOR, open.** What's kept out isn't shown after a tracker timeout (TR-022). Stands because: FR-026 has the agent continue after a timeout, so it could build or fix the part the maintainer kept out.
- **PR-038, MAJOR, open.** No case shows the findings skill leaving out what's kept out (TR-023). Stands because: `agreed-scope.md` still holds that requirement's text after a mixed amendment. An agent that reads only that file would fix the finding on the branch, and C26 would pass.
- **PR-039, MINOR, open.** C36 expects a session notice the contract doesn't give (TR-024). Stands because: Code that follows the contract would fail C36, so the gap would be visible.
- **PR-040, MINOR, open.** Running `resume` a second time counts as a pass that changed nothing. Stands because: A step that needs a second or third try would be reported as stalled sooner, and an unattended run would wait for a person.
- **PR-041, MINOR, open.** The agent's editorial row can end the maintainer's decline. Stands because: The PR body is how the maintainer would see a wrong outcome. It's MINOR because a settled text gives the agent no reason to record anything.
- **PR-042, MINOR, open.** Callers are told to run `scope save` without a grant for it. Stands because: An unattended run could stop at a permission prompt, while `spec.md §Edge Cases` says no step stops for a missing scope.
- **PR-043, MINOR, open.** An amendment that changes only what's kept out leaves the test plan current. Stands because: If the session restarts first, no later step reports the plan as out of date. The PR's list of criteria would still show the gap, so it's MINOR.
- **PR-025, MAJOR, fixed.** Nothing tells the agent to stop on the line resume prints, and the fallback stops on a typo. Its first evidence line in the report says what fixed it.
- **PR-026, MAJOR, fixed.** A declined requirement can't be brought back once the agreed text holds it. Its first evidence line in the report says what fixed it.
- **PR-027, MAJOR, fixed.** The test plan and the check don't show what was declined. Its first evidence line in the report says what fixed it.
- **PR-028, MINOR, fixed.** The data model doesn't allow the second half of a mixed edit. Its first evidence line in the report says what fixed it.
- **PR-029, MINOR, fixed.** A missing file or an unreadable row has no way out. Its first evidence line in the report says what fixed it.
- **PR-030, MINOR, fixed.** The design record's diagram and file count are from the two-file version. Its first evidence line in the report says what fixed it.
- **PR-031, MAJOR, fixed.** No case stops `record editorial` or `record declined` partway (TR-018). Its first evidence line in the report says what fixed it.
- **PR-032, MAJOR, fixed.** No case runs `/test-planning` or the findings skill with an unsettled edit (TR-019). Its first evidence line in the report says what fixed it.
- **PR-033, MAJOR, fixed.** No case covers a late save with one option, or an agent whose save was refused (TR-020). Its first evidence line in the report says what fixed it.
