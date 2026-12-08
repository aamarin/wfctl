# Plan review scan for #1009

## Review 2026-12-08T03:57Z

- Verdict: unsatisfied
- Reviewed: plan.md 48480ce42694e26cddb7bd0b431dece1fcc41186, spec.md 1d53cf77d761157471d91da8c7329dab7fa216d2, .specify/memory/constitution.md absent, design.md 4d2b096f4fb1f00dfbf05d220cd47d509feccb72, docs/architecture/design/1009-hold-names-person-approval.md 1789068367faf23d7ffb625c6ccf36dbf7e1aa43, docs/architecture/design/1009-hook-reads-status-output.md de69f38f35cf5eccc2c37c9c191e3a79c3c79aaf, docs/architecture/design/1009-turn-owner-from-prompt-hook.md 3110309a56b67e09c48755fe3351420d1ad35709, docs/architecture/stop-hook-continues-autonomous-run.md 7584b00e9952b91c41d40d5b038a73cb6a343d26, docs/architecture/autonomous-run-stop-condition.md 31ccdb1683512f3f496af8bb8fd177883f8c1fd9, docs/architecture/wfctl-owns-whether-a-worktree-wants-a-human.md b679a622b004fe0e679c5e3d02921f9fcec0468f, research.md 59ba9f1bd04f04b0948d6297dea78dbe9e4f4a72, data-model.md b85bfb2a34662ad0963267cab6886fc9b5aed84f, quickstart.md 576f6a0836347be6345e6aa56109b9c7e28ca996, contracts/hook-auto-continue.md 6b25b766f3251a77fff6a4773a8d53165cc0fe07, contracts/hook-user-prompt.md 38be884df68432e23f40732692f3f90a1e4650f9, contracts/orchestrate-skill.md f897d409685b362a664ac2eb64a570da82fdd435, test-plan.md 656da497fe84b30b763d5bbc94b0109a5f62eb7a, scans/clarify.md 434a1aa4a6517ee424bd4e4a0f38b956887abc96, AGENTS.md 4a8d5e25b7bd54b572c138ab02a1e4dd99d94f14
- Review type: full (no plan copy from an earlier review)
- Open: BLOCKER 1 · MAJOR 5 · MINOR 7 · Fixed since the earlier review: 0
- Detail: /home/pfms/wfctl-specs/1009-stop-hook-next-step/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-001, PR-004, PR-012) |
| Requirements and traceability | Outstanding (PR-001, PR-002, PR-003, PR-011, PR-012) |
| Architecture and boundaries | Outstanding (PR-004, PR-005) |
| Adversarial implementation and verification | Outstanding (PR-006, PR-007, PR-009, PR-013) |
| Security and reliability | Outstanding (PR-008, PR-010) |

### Findings

- **PR-001, BLOCKER, open.** `spec.md §FR-021` requires an `approval` for any proposed record on the branch the agent can't accept, and the plan reads only records the branch adds (`added_only=True`). Stands because `agent-accept` also refuses every proposed record the branch edits, since those were on the trunk, and this branch edits two.
- **PR-002, MAJOR, open.** Nothing in the plan keeps the run from reaching pre-open, and C26 tests a change to pre-open's assessment that the plan doesn't make. Stands because the plan relies on the hook and the skill stopping first.
- **PR-003, MAJOR, open.** User Story 4's scenario 3 says the send count survives a cleared conversation. Stands because a clear starts a new session id, and the count is per session.
- **PR-004, MAJOR, open.** FR-018 and C15 want the payload contract to list the `approval` kind. Stands because `status-payload.json` holds key paths and types, not values.
- **PR-005, MAJOR, open.** When a host block outranks an `approval` from a record or the clarify scan, nothing in the payload keeps the approval readable, as FR-015 requires. Stands because those two sources aren't a step's reading.
- **PR-006, MAJOR, open.** Research R1 says the hook runs the working tree's wfctl. Stands because the installed command is bare `wfctl`, so Claude Code runs the copy on `PATH`, and the walkthrough can't see the branch's hook without reinstalling the tool.
- **PR-007, MINOR, open.** The hyphen-form match is stated backwards in the prompt contract and is untested.
- **PR-008, MINOR, open.** A hold that needs a person outside the three sources goes to the cap or stops with no named reason.
- **PR-009, MINOR, open.** The clarify source's detail names a file, where FR-012 asks for the command a person runs.
- **PR-010, MINOR, open.** `wfctl status` can reach the network, and the plan gives no rule for a slow or timed-out status beyond letting the stop through.
- **PR-011, MINOR, open.** Two success criteria and one case have no place in the test plan, and C7's boundary reads two ways.
- **PR-012, MINOR, open.** The spec's validation line for `check config` has nothing to check, since research R8 adds no key.
- **PR-013, MINOR, open.** The skill and the hook disagree at a hold the agent can clear, where the skill stops on `auto: false` and the hook sends it back.

## Review 2026-12-08T05:10Z

- Verdict: satisfied
- Reviewed: plan.md 2b21c1c8709a08c8de888ab29c8a183df2d75f67, spec.md fc3e422699d309846f75edfd45616d921c466871, .specify/memory/constitution.md absent, design.md 04d6fe9d957fc3d24cf85d5e4b59ce65f5168240, docs/architecture/design/1009-hold-names-person-approval.md a9e5ba0516e93b73cfb28489ff44d44cdb531a7a, docs/architecture/design/1009-hook-reads-status-output.md de69f38f35cf5eccc2c37c9c191e3a79c3c79aaf, docs/architecture/design/1009-turn-owner-from-prompt-hook.md 3110309a56b67e09c48755fe3351420d1ad35709, docs/architecture/stop-hook-continues-autonomous-run.md b6ff511b61723b5e4815639b69b19ec54b244e9b, docs/architecture/autonomous-run-stop-condition.md 31ccdb1683512f3f496af8bb8fd177883f8c1fd9, docs/architecture/wfctl-owns-whether-a-worktree-wants-a-human.md b679a622b004fe0e679c5e3d02921f9fcec0468f, research.md cdbc23b1cb7fbf54c9925f79318bcecdaf7af1d8, data-model.md 28f0cb5da86f9fe8f0e8a4b2536bd825f4022cfa, quickstart.md bbe0d6a3fb7789cab25d52f11cef635dfccc00ab, contracts/hook-auto-continue.md 6b25b766f3251a77fff6a4773a8d53165cc0fe07, contracts/hook-user-prompt.md 4d80b9d888eddd6a921131196c317c690f614150, contracts/orchestrate-skill.md f897d409685b362a664ac2eb64a570da82fdd435, test-plan.md a06901ff82cb5e3877f7ddb1565376524b52368c, scans/clarify.md 434a1aa4a6517ee424bd4e4a0f38b956887abc96, AGENTS.md 4a8d5e25b7bd54b572c138ab02a1e4dd99d94f14, plan-review.plan.md 48480ce42694e26cddb7bd0b431dece1fcc41186 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 1 · MINOR 7 · Fixed since the earlier review: 9
- Detail: /home/pfms/wfctl-specs/1009-stop-hook-next-step/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Resolved (PR-004, PR-012 fixed) |
| Requirements and traceability | Resolved (PR-001, PR-002, PR-003, PR-012 fixed) |
| Architecture and boundaries | Outstanding (PR-013, PR-014, PR-017) |
| Adversarial implementation and verification | Outstanding (PR-008, PR-011, PR-015, PR-016) |
| Security and reliability | Outstanding (PR-008, PR-010) |

### Findings

- **PR-015, MAJOR, open.** This branch edits two proposed records that were on the trunk. Once status reports `approval` for them, every auto-approve run on this branch stops at every step, so the walkthrough and C20 can't show a send-back until a person accepts both records. Stands because the plan doesn't schedule that accept.
- **PR-008, MINOR, open.** Holds that need a person outside the three sources, such as a review coverage error, still fall to the 3-send cap or a stop with no named reason. Stands because the plan doesn't list them.
- **PR-010, MINOR, open.** C30 now times status at review and full-verify. Stands because the plan doesn't say what happens past 1 second, and a timeout lets the stop through with no message.
- **PR-011, MINOR, open.** Three of its four parts are fixed. Stands because no case runs the hook against real `wfctl status` to show its own event writes leave the digest unchanged.
- **PR-013, MINOR, open.** The orchestrate skill still stops on `auto: false` with no `attention` under auto-approve, where the hook sends the agent back.
- **PR-014, MINOR, open.** Status's trunk check and `agent-accept`'s differ when the clone has no `origin/HEAD` or the base can't be read. Stands because research R4 doesn't state the divergence and C25 has no row for it.
- **PR-016, MINOR, open.** Quickstart step 2 runs before the branch's wfctl is on `PATH`, and step 8 installs the default branch's tip rather than a released tag.
- **PR-017, MINOR, open.** `wfctl-owns-whether-a-worktree-wants-a-human.md` says raw conditions stay in the payload, while an outranked clarify approval stays only in its scan file.
- **PR-001, BLOCKER, fixed.** Fixed by FR-021, plan Order of work item 2, the data model, the hold-names record, and C25, which now count a proposed record the branch edits as refused.
- **PR-002, MAJOR, fixed.** Fixed by FR-021 and C26, which keep the pre-open reader unchanged, report `approval` at every step, and name the worktree guard as the backstop.
- **PR-003, MAJOR, fixed.** Fixed by US4 scenario 3, the data model, and C29, which tie the count to compaction and start a cleared conversation's count at 0.
- **PR-004, MAJOR, fixed.** Fixed by FR-018, O14, and C15, which make the version bump the whole signal.
- **PR-005, MAJOR, fixed.** Fixed by FR-015 and the data model, which name where each outranked condition stays readable.
- **PR-006, MAJOR, fixed.** Fixed by quickstart step 3, C20, and research R1, which install the branch's wfctl before the walkthrough.
- **PR-007, MINOR, fixed.** Fixed by the prompt contract, which turns `.` into `-`, and C16's hyphen forms.
- **PR-009, MINOR, fixed.** Fixed by the clarify detail, which names `/speckit.clarify`.
- **PR-012, MINOR, fixed.** Fixed by dropping the `check config` line from the spec's Validation Strategy.

## Review 2026-12-08T17:55Z

- Verdict: satisfied
- Reviewed: plan.md 378faf105336cc59193dfbd7b14bfd43ce9d32a2, spec.md 742d1f8ef03a3bd3419cebb4577a6a3f63cd8036, .specify/memory/constitution.md absent, design.md 04d6fe9d957fc3d24cf85d5e4b59ce65f5168240, docs/architecture/design/1009-hold-names-person-approval.md a9e5ba0516e93b73cfb28489ff44d44cdb531a7a, docs/architecture/design/1009-hook-reads-status-output.md de69f38f35cf5eccc2c37c9c191e3a79c3c79aaf, docs/architecture/design/1009-turn-owner-from-prompt-hook.md 3110309a56b67e09c48755fe3351420d1ad35709, docs/architecture/stop-hook-continues-autonomous-run.md b6ff511b61723b5e4815639b69b19ec54b244e9b, docs/architecture/autonomous-run-stop-condition.md 31ccdb1683512f3f496af8bb8fd177883f8c1fd9, docs/architecture/wfctl-owns-whether-a-worktree-wants-a-human.md b679a622b004fe0e679c5e3d02921f9fcec0468f, research.md cdbc23b1cb7fbf54c9925f79318bcecdaf7af1d8, data-model.md d537344a32526c4a8ba49c5d9abd83ac84487709, quickstart.md bbe0d6a3fb7789cab25d52f11cef635dfccc00ab, contracts/hook-auto-continue.md b41698cf3d9971f7739527365332936769adbd87, contracts/hook-user-prompt.md 4d80b9d888eddd6a921131196c317c690f614150, contracts/orchestrate-skill.md f897d409685b362a664ac2eb64a570da82fdd435, test-plan.md 1a6e4956c3cd1bceaa104d775523e1023d8e9e00, scans/clarify.md 434a1aa4a6517ee424bd4e4a0f38b956887abc96, AGENTS.md 4a8d5e25b7bd54b572c138ab02a1e4dd99d94f14, plan-review.plan.md 2b21c1c8709a08c8de888ab29c8a183df2d75f67 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 2 · MINOR 10 · Fixed since the earlier review: 1
- Detail: /home/pfms/wfctl-specs/1009-stop-hook-next-step/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-019, PR-020) |
| Requirements and traceability | Outstanding (PR-015, PR-018) |
| Architecture and boundaries | Outstanding (PR-014, PR-017, PR-019) |
| Adversarial implementation and verification | Outstanding (PR-015, PR-016, PR-018, PR-021; PR-011 fixed) |
| Security and reliability | Outstanding (PR-008, PR-010) |

### Findings

- **PR-018, MAJOR, open.** The new digest leaves out step annotations, and the review step and the plan-review loop show progress only there, since their state stays `in_progress` across groups and rounds. Stands because 3 stops in a review run read as not moving and end the run with a false "didn't move" message.
- **PR-015, MAJOR, open.** The two proposed records this branch edits make every auto-approve run on it stop with `approval`, so the walkthrough and C20 can't show a send-back until a person accepts both. Stands because the plan and quickstart don't schedule that accept.
- **PR-019, MINOR, open.** `1009-hook-reads-status-output.md` and `design.md` item 3 still describe a digest over all of `steps`.
- **PR-020, MINOR, open.** The data model's opening count, the plan's Scale/Scope and complexity lines, and the plan's test placements predate `tasks_done`, C31, and C32.
- **PR-021, MINOR, open.** The contract's step 2 prints the input message for a field of the wrong type but doesn't say whether a missing field prints, which C11 and C32 read differently.
- **PR-010, MINOR, open.** The timeout now prints a message. Stands because the plan doesn't say what happens if C30 times status above 1 second.
- **PR-008, PR-013, PR-014, PR-016, PR-017, MINOR, open.** Unchanged from the earlier review.
- **PR-011, MINOR, fixed.** Fixed by C31, which runs the cap against payloads `build_report` produces.

## Review 2026-12-08T19:36Z

- Verdict: satisfied
- Reviewed: plan.md 45c3f7b4a28e11ea4f41f076da35d9fb38c2d3a6, spec.md 572b81d3e44605c3fca5036012fb2f2cb348df02, .specify/memory/constitution.md absent, design.md 5ac33b71945605cf63c19f4e16145a50edc92b57, docs/architecture/design/1009-hold-names-person-approval.md a9e5ba0516e93b73cfb28489ff44d44cdb531a7a, docs/architecture/design/1009-hook-reads-status-output.md 5dded5b8094e8aaac4dc4a850072a2338afcf929, docs/architecture/design/1009-turn-owner-from-prompt-hook.md 3110309a56b67e09c48755fe3351420d1ad35709, docs/architecture/stop-hook-continues-autonomous-run.md b6ff511b61723b5e4815639b69b19ec54b244e9b, docs/architecture/autonomous-run-stop-condition.md 31ccdb1683512f3f496af8bb8fd177883f8c1fd9, docs/architecture/wfctl-owns-whether-a-worktree-wants-a-human.md 1a00a1f5e05ba6438d8088c0b1192cb581095d3e, research.md cdbc23b1cb7fbf54c9925f79318bcecdaf7af1d8, data-model.md dd2f51e0a86553bb0d1db967680ad76342b619cd, quickstart.md e74ecf4874b2e89cd1e4de794ce2fa581b6b240e, contracts/hook-auto-continue.md d2d2cb8cd8482edef9a582ee49d21e5179eef46b, contracts/hook-user-prompt.md 4d80b9d888eddd6a921131196c317c690f614150, contracts/orchestrate-skill.md f897d409685b362a664ac2eb64a570da82fdd435, test-plan.md 412ff06d815beda28fea4e5bc51d0d6ec64f3c36, scans/clarify.md 434a1aa4a6517ee424bd4e4a0f38b956887abc96, AGENTS.md 4a8d5e25b7bd54b572c138ab02a1e4dd99d94f14, plan-review.plan.md 378faf105336cc59193dfbd7b14bfd43ce9d32a2 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 1 · MINOR 7 · Fixed since the earlier review: 5
- Detail: /home/pfms/wfctl-specs/1009-stop-hook-next-step/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-020; PR-019 fixed) |
| Requirements and traceability | Outstanding (PR-023; PR-015, PR-018 fixed) |
| Architecture and boundaries | Outstanding (PR-014; PR-017, PR-019 fixed) |
| Adversarial implementation and verification | Outstanding (PR-016, PR-022, PR-023; PR-018, PR-021 fixed) |
| Security and reliability | Outstanding (PR-008, PR-010) |

### Findings

- **PR-022, MAJOR, open.** `data-model.md §Step field progress` says waiting on reviewers costs no sends because they're subagents, but this repository's Codex reviewers run as background shell commands. Stands because no artifact says whether `background_tasks` lists one, and the transcript fallback counts only subagents.
- **PR-023, MINOR, open.** C33's last sentence lets the 4th stop through after three sends with three different digests, which contradicts the cap rule.
- **PR-020, MINOR, open, narrowed.** The plan's test placement and order-of-work item 4 leave out C33.
- **PR-008, PR-010, PR-013, PR-014, PR-016, MINOR, open.** Unchanged from the earlier review.
- **PR-018, MAJOR, fixed.** Fixed by `steps[].progress`, which counts done tasks, finished review runs, and finished plan reviews (FR-009, FR-023, data model, C33).
- **PR-015, MAJOR, fixed.** Fixed by quickstart step 3 and C20, which have the user accept the branch's records first or use a scratch branch.
- **PR-017, PR-019, PR-021, MINOR, fixed.** Fixed by the worktree-human record's new sentence, the design record's digest fields, and contract step 2's missing-field rule.

## Review 2026-12-08T19:40Z

- Verdict: satisfied
- Reviewed: plan.md 962eedadd986d067b5aa9347d8cd18da6ea15048, spec.md 572b81d3e44605c3fca5036012fb2f2cb348df02, .specify/memory/constitution.md absent, design.md 5ac33b71945605cf63c19f4e16145a50edc92b57, docs/architecture/design/1009-hold-names-person-approval.md a9e5ba0516e93b73cfb28489ff44d44cdb531a7a, docs/architecture/design/1009-hook-reads-status-output.md 5dded5b8094e8aaac4dc4a850072a2338afcf929, docs/architecture/design/1009-turn-owner-from-prompt-hook.md 3110309a56b67e09c48755fe3351420d1ad35709, docs/architecture/stop-hook-continues-autonomous-run.md b6ff511b61723b5e4815639b69b19ec54b244e9b, docs/architecture/autonomous-run-stop-condition.md 31ccdb1683512f3f496af8bb8fd177883f8c1fd9, docs/architecture/wfctl-owns-whether-a-worktree-wants-a-human.md 1a00a1f5e05ba6438d8088c0b1192cb581095d3e, research.md cdbc23b1cb7fbf54c9925f79318bcecdaf7af1d8, data-model.md 005bfc95ed09399c21a75262f1a8fc96f3197a43, quickstart.md e74ecf4874b2e89cd1e4de794ce2fa581b6b240e, contracts/hook-auto-continue.md d2d2cb8cd8482edef9a582ee49d21e5179eef46b, contracts/hook-user-prompt.md 4d80b9d888eddd6a921131196c317c690f614150, contracts/orchestrate-skill.md f897d409685b362a664ac2eb64a570da82fdd435, test-plan.md 49749d8846aa3ed10a7828beb86e84d8ab91e657, scans/clarify.md 434a1aa4a6517ee424bd4e4a0f38b956887abc96, AGENTS.md 4a8d5e25b7bd54b572c138ab02a1e4dd99d94f14, plan-review.plan.md 45c3f7b4a28e11ea4f41f076da35d9fb38c2d3a6 (base)
- Review type: re-review
- Open: BLOCKER 0 · MAJOR 0 · MINOR 7 · Fixed since the earlier review: 3
- Detail: /home/pfms/wfctl-specs/1009-stop-hook-next-step/plan-review.md

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-024; PR-020 fixed) |
| Requirements and traceability | Outstanding (PR-025; PR-023 fixed) |
| Architecture and boundaries | Outstanding (PR-014) |
| Adversarial implementation and verification | Outstanding (PR-016, PR-025; PR-022 fixed) |
| Security and reliability | Outstanding (PR-008, PR-010) |

### Findings

- **PR-024, MINOR, open.** The test plan's `Inputs` table still records the earlier `plan.md` and `data-model.md` identities.
- **PR-025, MINOR, open.** Plan item 4's conditional edit to the `fanning-out-code-review` skill has no Project Structure entry, no place to record the live check's answer, and no obligation or case for exercising it on an installed tree.
- **PR-008, PR-010, PR-013, PR-014, PR-016, MINOR, open.** Unchanged from the earlier review.
- **PR-020, MINOR, fixed.** Fixed by the plan's test placement and item 4, which now cite C31 - C33.
- **PR-022, MAJOR, fixed.** Fixed by the data model's reviewer-wait paragraph, plan item 4's live-input check, and C6's background-shell row.
- **PR-023, MINOR, fixed.** Fixed by C33's last sentence, which now matches the cap rule.
