# Test plan: A Stop hook keeps an autonomous run moving

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 5ac33b71945605cf63c19f4e16145a50edc92b57 |
| spec.md | 18b29d55b468a3ccff36540855b238c2214df77f |
| plan.md | 962eedadd986d067b5aa9347d8cd18da6ea15048 |
| research.md | cdbc23b1cb7fbf54c9925f79318bcecdaf7af1d8 |
| data-model.md | 41ef536e6473e01b37d2801976067a53abda6355 |
| quickstart.md | e74ecf4874b2e89cd1e4de794ce2fa581b6b240e |
| contracts/hook-auto-continue.md | d2d2cb8cd8482edef9a582ee49d21e5179eef46b |
| contracts/hook-user-prompt.md | 4d80b9d888eddd6a921131196c317c690f614150 |
| contracts/orchestrate-skill.md | f897d409685b362a664ac2eb64a570da82fdd435 |
| issue #1009 | 6baef80b47ccf2253cc128c681a030210e42589e |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| docs/architecture/stop-hook-continues-autonomous-run.md | b6ff511b61723b5e4815639b69b19ec54b244e9b |
| docs/architecture/autonomous-run-stop-condition.md | 31ccdb1683512f3f496af8bb8fd177883f8c1fd9 |
| docs/architecture/wfctl-owns-whether-a-worktree-wants-a-human.md | 1a00a1f5e05ba6438d8088c0b1192cb581095d3e |
| docs/architecture/design/1009-hold-names-person-approval.md | dbd8887f5c5c221ef8b73ba2e532989a6afe2f62 |
| docs/architecture/design/1009-hook-reads-status-output.md | 5dded5b8094e8aaac4dc4a850072a2338afcf929 |
| docs/architecture/design/1009-turn-owner-from-prompt-hook.md | 3110309a56b67e09c48755fe3351420d1ad35709 |

## Policy

- docs/architecture/testing-policy.md applies. The change alters runtime and agent-facing behavior, and it edits `wfctl/agents/`, so it claims no exemption. Each new behavior commits a failing test before the code, and the orchestrate skill change is exercised on an installed tree with `uv run wfctl install-skills`.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-002; stop-hook-continues-autonomous-run, case 1; 1009-hook-reads-status-output | With auto-approve off, the hook lets the stop through and doesn't run `wfctl status` | unit | planned | C1 |
| O2 | FR-003; stop-hook-continues-autonomous-run, case 2; issue #1009 | With `next_command` null, the hook lets the stop through | unit | planned | C2 |
| O3 | FR-004; stop-hook-continues-autonomous-run, case 3; issue #1009 | With `attention` set to any kind, `stalled` included, the hook lets the stop through and names the kind | unit | planned | C3 |
| O4 | FR-005; stop-hook-continues-autonomous-run, case 4; 1009-turn-owner-from-prompt-hook | When the newest `prompt` event for the session is `user`, or there is none, the hook lets the stop through | unit | planned | C4 |
| O5 | FR-007; stop-hook-continues-autonomous-run, case 5 | Above the restart threshold, the auto-continue hook lets the stop through, so only the restart hook acts | unit | planned | C5 |
| O6 | FR-008; stop-hook-continues-autonomous-run, case 6 | With a non-empty `background_tasks` in the Stop input, the hook lets the stop through | unit | planned | C6 |
| O7 | FR-009, FR-010; US4 scenario 3; stop-hook-continues-autonomous-run, case 7 and Owns truth; 1009-hook-reads-status-output; data-model, Auto-continue event | After 3 sends in a row with the same digest of `current`, `next_command`, each step's and sub-step's state, and each step's `progress`, the hook lets the stop through and says the pipeline didn't move. A changed digest starts the count again. The count is per session, so it carries through a compaction, which keeps the session id, and a new session id starts at 0. A change in a step's reason text alone, such as a new commit in a failed verify, doesn't restart the count. A finished review run or plan review does | unit | planned | C7, C8, C29, C31, C33 |
| O8 | FR-001; stop-hook-continues-autonomous-run, Decision; issue #1009 | When no case holds, the hook prints `{"decision":"block","reason":...}` and the reason names `next_command` as status printed it | unit | planned | C9 |
| O9 | FR-011; stop-hook-continues-autonomous-run, Boundary `break` row | If status fails, prints something unparseable, or the hook raises, the hook exits 0 and lets the stop through. With auto-approve on, it prints a message naming which of these happened | unit | planned | C10, C11, C32 |
| O10 | FR-010; 1009-hook-reads-status-output | Each send writes one `auto-continue` event carrying the session id and the digest | unit | planned | C9 |
| O11 | FR-012, FR-013; 1009-hold-names-person-approval | A review past its round cap that needs a person's sign-off, including a cap of 0, reports `attention` kind `approval` with the sign-off command as its detail | integration | planned | C12 |
| O12 | FR-015; wfctl-owns-whether-a-worktree-wants-a-human, rank; 1009-hold-names-person-approval, Decision; data-model, Attention kind | The rank is `blocked`, `approval`, `manual`, `stalled`. When `blocked` outranks an approval, the approval comes back once the block clears, and meanwhile a proposed record stays listed in the `architecture accepted` fact | unit | planned | C13 |
| O13 | FR-014; 1009-hold-names-person-approval, Context | A hold the agent can clear, such as brainstorm waiting on a record, reports no `approval` | integration | planned | C14 |
| O14 | FR-016, FR-018, FR-023; stop-hook-continues-autonomous-run, Consequences; research R9; data-model, Step field `progress` | `STATUS_PAYLOAD_VERSION` and `wfctl/contracts/status-payload.json` both read `1.5`. The bump is the whole signal for the new kind. The contract file's one new path is `steps[].progress`, set on implement to the done-task count, on review to the finished review runs, on plan to the finished plan reviews, and null on every other step | unit | planned | C15 |
| O15 | FR-006; 1009-turn-owner-from-prompt-hook | A prompt whose first word is a pipeline command, for a step or a pass, `/start-session`, or `/speckit.orchestrate`, writes a `prompt` event of `pipeline`. Any other prompt, a plain "continue" included, writes `user` | unit | planned | C16 |
| O16 | FR-019; stop-hook-continues-autonomous-run, Consequences; install-modes | `install-skills --agent claude` adds `wfctl hook auto-continue` as its own Stop entry beside `session-restart`, and `doctor` reports it when missing. The base and `codex` layers get no hook | integration | planned | C17, C18 |
| O22 | plan, Ownership; research R4 | `agent_accept_blocker` and `wfctl arch agent-accept` refuse the same records, and `agent-accept`'s messages don't change | unit | planned | C28 |
| O17 | FR-020; design.md, Recommended Direction; issue #1009 | The orchestrate skill tells the agent to start the next command in the same turn instead of printing it and stopping | walkthrough | planned | C19, C20 |
| O18 | FR-017; autonomous-run-stop-condition, `approval` row | `approval` stops the run under the stop list, and a repository can't change it, the same as `blocked` | unit | withdrawn (research R8: `wfctl.json` has no `stop_conditions` key, so no setting can change it, and O3 shows the stop) | — |
| O19 | FR-018; design.md, Contexts (attention) | The supervisory screen shows an `approval` attention the way it shows the other three kinds | unit | withdrawn (research R9: the screen lives outside wfctl, and O14 covers the contract it reads) | — |
| O20 | FR-021; US2 scenario 5; spec Clarifications Q1; 1009-hold-names-person-approval, Decision item 1; research R4 | Under auto-approve, a proposed record the branch adds or edits that `wfctl arch agent-accept` would refuse reports `approval` naming `wfctl arch accept <slug>`, at whatever step is current, for as long as the record stays proposed. Every record the branch edits counts as refused, since it was on the trunk, and every proposed record counts as refused while the mode is on with no grant | integration | planned | C25, C26 |
| O21 | FR-022, FR-012; spec Clarifications Q1; 1009-hold-names-person-approval, Decision item 2 | Under auto-approve, a clarify scan with an `Outstanding` row reports that a person is needed at `clarify`, with a detail naming `/speckit.clarify` and the scan file. A scan whose questions were all answered from the repository doesn't | integration | planned | C27 |
| O23 | SC-001; design.md, Recommended Direction | On an installed tree with auto-approve on and no step that needs a person, the run moves from one step to the next with no message from the user | walkthrough | planned | C20 |
| O24 | SC-005; FR-002; research R3 | With auto-approve off, the hook returns without running status, and a hook run takes under 1 second | unit, and a timed walkthrough for the 1 second | planned | C1, C30 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: auto-approve off, stub status to fail the test if called, hook exits 0 with no block | O1 | yes |
| C2 | new: auto-approve on, status prints `next_command: null`, hook lets the stop through | O2 | yes |
| C3 | new: decision table over `attention` kinds `blocked`, `approval`, `manual`, `stalled`, each lets the stop through and names the kind | O3 | yes |
| C4 | new: newest `prompt` event `user`, no `prompt` event, and a `pipeline` event followed by a `user` event, each lets the stop through | O4 | yes |
| C5 | new: context above `WFCTL_RESTART_THRESHOLD`, auto-continue lets the stop through while `session-restart` acts | O5 | yes |
| C6 | new: `background_tasks` non-empty lets the stop through, empty list and missing key don't. One row's entry is a background shell command, in the shape the live-input check in research R2 records, and it lets the stop through too | O6 | yes |
| C7 | new: boundary values for the cap: with 2 recorded sends of one digest, the next stop blocks and records a 3rd. With 3 recorded sends of one digest, the next stop goes through with the "didn't move" message | O7 | yes |
| C8 | new: 2 sends, then a send with a changed digest, then 2 more, all block | O7 | yes |
| C9 | new: no case holds, hook prints the block JSON with `next_command` and writes one `auto-continue` event with the session id and digest | O8, O10 | yes |
| C10 | new: status exits non-zero, and status prints non-JSON, each lets the stop through with exit 0 | O9 | yes |
| C11 | new: malformed Stop input on stdin: empty, not JSON, `background_tasks` of the wrong type, missing `session_id`, missing `cwd`, each exits 0. A missing `transcript_path` or `background_tasks` isn't malformed and goes on to the next check | O9 | yes |
| C12 | new: review group past its cap with `agent-sign-off` refused, and a cap of 0, each give `attention.kind == "approval"` with the sign-off command as detail | O11 | yes |
| C13 | new: in tests/test_status_attention.py, `blocked` outranks `approval`, and `approval` outranks `manual` and `stalled`. With `blocked` over a capped review, the approval comes back once the action is reported taken. With `blocked` over a refused record, the `architecture accepted` fact still lists the record | O12 | yes |
| C14 | new: brainstorm held on a missing record under auto-approve gives no `approval` attention | O13 | |
| C15 | new: in tests/test_status_contract.py, the payload version is `1.5` in both places, the shape test passes with `steps[].progress` as the one new path. A payload with 3 of 5 tasks done reports `progress: 3` on implement. An event log with 2 `review-complete` events reports `progress: 2` on review, and a plan-review scan file with 2 `## Review` sections reports `progress: 2` on plan. Every other step reports null | O14 | yes |
| C16 | new: equivalence classes and near-misses for the prompt kind: `/speckit.plan`, `/speckit.plan some args`, leading whitespace, a pass command, `/start-session`, `/speckit.orchestrate`, the hyphen forms `/speckit-plan`, `/speckit-orchestrate`, and `/fanning-out-code-review`, a question, `continue`, `Continue.`, `/speckit.planx`, and a sentence that names `/speckit.plan` mid-way | O15 | yes |
| C17 | new: `install-skills --agent claude` on a tree with only `session-restart` under Stop adds `auto-continue` as its own entry, and a second install leaves one of each | O16 | yes |
| C18 | new: `install-skills` for the base, `codex`, and `bob` layers writes no auto-continue hook, and `doctor` reports a Claude tree missing the entry | O16 | yes |
| C19 | new: tests/test_orchestrate_skill.py, the installed skill says to start the next command in the same turn and no longer says to print it and stop under auto-approve | O17 | yes |
| C20 | walkthrough: run `uv tool install --force .` from the worktree first, since Claude Code runs the `wfctl` on `PATH` (quickstart step 3). With the branch's proposed records accepted, or on a scratch branch with none (quickstart step 3), check status reports the `approval` stop first on this branch. Then, on the installed tree with auto-approve on, finish a step and watch the agent start the next one in the same turn with no message from the user, and stop it early once to see the hook send it back. Put the released wfctl back afterwards (quickstart step 8) | O17, O8, O23 | |
| C21 | withdrawn with O18 | — | |
| C22 | withdrawn with O19 | — | |
| C23 | new: two sessions in one state dir, a `pipeline` event from session A doesn't count for session B's stop, and session A's sends don't count toward session B's cap | O4, O7 | yes |
| C24 | new: run the command the installed Stop entry names, the way Claude Code would, with a Stop input on stdin, and it exits 0 | O16, O9 | yes |
| C25 | new: decision table under auto-approve over proposed records: a branch-added record with a `## Threat model`, a testing policy, a record that supersedes another, a record that was on the trunk and that the branch edits, any branch-added record while the mode is on with no grant in the event log, and a branch-added record the agent can accept with a grant behind the mode. The first five report `approval` naming `wfctl arch accept <slug>`, and the last reports none | O20 | yes |
| C26 | new: under auto-approve, with a branch-edited proposed record on the branch, status reports `approval` naming the record while the current step is `implement`, `review`, and `pre-open` in turn | O20 | yes |
| C27 | new: under auto-approve, a clarify scan whose newest session has an `Outstanding` row reports a person needed at clarify, with a detail naming `/speckit.clarify` and the scan file. One with only `Resolved` and `Deferred` rows doesn't, and neither does one whose `Outstanding` row is only in an older session | O21 | yes |
| C28 | new: in tests/test_arch_agent_accept.py, for each refusal, a threat model, a testing policy, a supersede, and a person's earlier accept, `agent_accept_blocker` returns a reason and `agent-accept` refuses with its existing message. A record that passes all four gets None and is accepted | O22 | yes |
| C29 | new: in tests/test_hook_auto_continue.py, the count comes from the event log alone. A fresh hook process given session A, with 3 sends of one digest already in the log, lets the stop through, which is what a compacted session sees. A stop from session B, a cleared conversation's new id, with the same digest and a `pipeline` prompt, blocks, since B's count starts at 0 | O7 | yes |
| C30 | walkthrough: time `wfctl hook auto-continue` with auto-approve off on a Stop input, and `wfctl status --json` at the review and full-verify steps (quickstart step 7). Record both times under `Implementation` | O24 | |
| C31 | new: in tests/test_hook_auto_continue.py, against payloads `build_report` produces rather than a stub: a failed light run at two different commits leaves the implement step's state unchanged and gives one digest, so the 4th stop goes through with the "didn't move" message. A sub-step whose state changes gives a new digest, and so does a done task that moves implement's `progress` from 12 to 13 while implement stays in progress | O7 | yes |
| C32 | new: with auto-approve on, a status timeout, a non-zero exit, non-JSON output, an exception after step 3, and malformed input with a string `cwd`, a missing `session_id` included, each print a `systemMessage` naming the case and exit 0. With auto-approve off, or input with no usable `cwd`, the hook prints nothing | O9 | yes |
| C33 | new: in tests/test_hook_auto_continue.py, against payloads `build_report` produces: with review in progress and a group still owing commits, a `review-complete` event appended between stops gives a new digest, so 3 stops each separated by a finished run all block. After the last finished run, 3 more stops with nothing changed block, and the next one goes through. A plan step held on plan-review gives a new digest when a `## Review` section is added to `scans/plan-review.md` | O7 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C16 |
| P2 silence reads as success | C10, C11, C4 (no `prompt` event lets the stop through rather than reading as a pipeline turn) |
| P3 presence or a count stands in for the condition | C8: the count of sends alone doesn't trip the cap, only sends with the same digest |
| P4 two components compute the same fact and disagree | C9 (the hook's command is the one status printed), C28 and C25 (status and `agent-accept` agree on which records need a person, the trunk and grant refusals included) |
| P5 gate trusts an input the gated actor can change | no: the event log is writable by the agent, but a forged event only lets the agent stop, which is the safe direction, and the hook is not a security control (stop-hook-continues-autonomous-run, Consequences) |
| P6 fallback inherits state that belongs to something else | C23 |
| P7 shipped step can't be invoked by the agent told to run it | C24, C20 (run against the branch's wfctl on `PATH`, not the released one) |
| P8 second host behaves like the first | C18 (Bob Shell gets no Claude-format Stop hook) |
| P9 install leaves state across versions or repeat runs | C17 |
| P10 malformed value crashes code that promises not to | C11, C10 |
| P11 skill instructions contradict the environment or code | C19, C20 |

## Escalations

- E1  Answered at clarify: both an open question the repository can't answer and a record the agent can't accept stop the run. O20 and O21 carry it.
- E2  Answered at clarify: a first review group that can't run is out of scope, tracked in #1049. No obligation states an outcome for it.
- E3  Answered at clarify: a plain "continue" is not a pipeline command, and `/speckit.orchestrate` is. O15 and C16 carry it.
- E4  Answered at plan: status reports `approval` for a record the agent can't accept for as long as the record stays proposed, whatever step is current, so the run stops before pre-open. `pre-open-is-pipeline-step.md` and the pre-open reader are unchanged, and the worktree guard's refusal to open a PR while a branch record is proposed stays the backstop. C25 and C26 carry it.
- E5  Answered at plan review by the user: a proposed record the branch edits stops an auto-approve run too, since `agent-accept` refuses every record that was on the trunk. C25 carries it.

## Assumptions

- The `UserPromptSubmit` hook input carries a `prompt` field (1009-turn-owner-from-prompt-hook, Assumed).
- `wfctl status --json` finishes in under 1 second on a branch with a full spec folder and review records (1009-hook-reads-status-output, Assumed).
- If Claude Code's Stop input has no `background_tasks`, the hook falls back to `outstanding_children(transcript)` (research R2), and C6 is rewritten against the fallback.
- Claude Code's own cap of 8 consecutive continuations, reset when Claude calls a tool, doesn't cut in before the hook's cap of 3.
- The two Stop hooks run in parallel, and the restart threshold check is the only point where both would act.

## Completion criteria

- Every `planned` case passes, and each case marked `yes` was seen failing before its code.
- C20 ran on an installed tree with the branch's wfctl on `PATH`, and its result is recorded under `Implementation`. C30's times are recorded there too.
- No escalation is left open.
- `wfctl verify` passes at HEAD.

## Assessment

Verdict: gaps

- PR-014 (MINOR): P4 says C25 and C28 cover the trunk refusal, but no C25 row covers a clone with no `origin/HEAD` or an unreadable base, where status's trunk check and `agent-accept`'s disagree.
- PR-024 (MINOR): the `Inputs` table records `plan.md` 45c3f7b4… and `data-model.md` dd2f51e0…, which have since changed.
- PR-025 (MINOR): `plan.md` item 4 may change the `fanning-out-code-review` skill if `background_tasks` leaves out background shell commands, and no obligation or case covers that skill text.

Reviewed: plan.md 962eedadd986d067b5aa9347d8cd18da6ea15048 on 2026-12-08T19:40Z

## Open clarifications

None.

## Implementation

| Case | Evidence |
| --- | --- |
| C28 | failed at 03bc4d9c (`assert None == 'testing-policy'`), passes at ee258217 |
| C15 | failed at 612ac5f4 (`assert '1.4' == '1.5'`, `assert None == 3`), passes at 20947ca2 |
| C1 - C11, C23, C29, C31 - C33 | failed at e589c0d3, passes at 5669a065. Each let-through case failed against a stub that blocks every stop. The 5 block cases passed against that stub and failed against one that lets every stop through, which is how a session behaves today |
| C3, C4 | failed at e589c0d3, passes at 5669a065 |
| C6, background shell row | passes as written, with no failure first. The hook lets the stop through on any non-empty `background_tasks` and never reads an entry's `type`, so the code from 5669a065 already handled a shell entry. The row pins that against a check that filters by `type` |
| C17, C18 (doctor), C24 | failed at 42ad1bcd, passes at 5669a065 |
| C18 (bob layer) | no failure about the behavior before 5669a065: no layer had the entry, so the guard passes on the old code too |
| C12, C13, C25, C26, C27 | failed at 13659f26, passes at 04626c6e |
| C14, and the negative rows of C25 and C27 | no failure about the behavior before 04626c6e: nothing reported `approval` before, so a row asserting none passes on the old code |
| C16 | failed at 4700551f (the 15 classification rows), passes at 8310a2f0. The no-input and digest rows pass on the old code, since it wrote nothing |
| C19 | failed at d97e78d1, passes at 1e5b8122 |
| C20 | run on 2026-12-08 with the branch's wfctl installed and its 3 records accepted by the user (588ae610). Step 2: with auto-approve off, every stop went through and no `auto-continue` line was written. Steps 4 - 6 with auto-approve on: a stop after `/speckit-orchestrate` was sent back with "Run /speckit.implement now" and logged an `auto-continue` line; a stop after an ordinary message went through with none; the fixed input blocked 3 times and the fourth printed "sent back 3 times and the pipeline didn't move from implement". The `approval` stop in step 3 wasn't observed live, because the user accepted the records before the run started. C14, C25, and C27 cover it |
| C30 | `wfctl hook auto-continue` with auto-approve off: 0.06s. `wfctl hook user-prompt`: 0.16s. `wfctl status --json`: 0.35s at implement in this repository, and 0.12s at review and at pre-open in the test fixture. All under 1 second |

Changed for O16: 4 tests in `tests/test_install_hook_merge.py` pinned the `Stop` list as the restart hook alone, and now expect the auto-continue entry beside it: `test_install_creates_a_valid_settings_file_when_none_exists`, `test_install_merges_hooks_for_bob_agent` (Bob gets every hook but this one), `test_a_repo_with_the_old_reply_check_on_stop_gets_it_pruned_and_gains_the_restart`, and `test_install_prunes_a_wfctl_row_on_stop_this_wfctl_no_longer_ships`.

C13 changed during implement. A block outranks the review's sign-off only from the review step itself, and the block replaces that step's reason and remedy, so the sign-off isn't on the step meanwhile. C13 now checks that the approval comes back once the action is reported taken. FR-015, data-model, and `1009-hold-names-person-approval` say the same (d1ebfe12).

Added with the code, beyond the planned cases: `tests/test_evidence.py` pins the review reader's approval to the sign-off its remedy names, including the first group's own sign-off, and to None where the agent signs off itself.

Gap analysis, after the refactor pass (e15cf75a): branch coverage over the changed tests against the diff from `origin/main` found 6 uncovered decisions in new code. 4 now have tests (ff07889b, 7e8c75b0): an empty prompt reads as `user`, records kept outside the repository give no approval, `read_status` hands back the payload status printed, and a `cwd` outside any repository lets the stop through. 2 stay uncovered on purpose: the prompt hook's return on a terminal stdin, and `_approval`'s return with no spec folder. Each is a one-line guard on an input the suite doesn't produce, and both return before anything is written.

Live input (T001), recorded on 2026-12-08 from a logging hook in `.claude/settings.local.json` over one session:

1. The Stop input has `background_tasks` on every stop. It's `[]` when nothing runs, and while a background shell command ran it held one entry: `{"id", "type": "shell", "status": "running", "description", "command"}`. A background shell command is listed, so a Codex reviewer started that way holds the stop the same as a subagent does.
2. The `UserPromptSubmit` input has `prompt`, with the user's text as typed. It has no `background_tasks`.
3. The Stop input also carries `session_crons`, `stop_hook_active`, `last_assistant_message`, `permission_mode`, and `effort`, which the hook doesn't read.

T038: no edit to `fanning-out-code-review` was needed, since `background_tasks` already lists a command reviewer that runs as a background shell. The research R2 fallback to the transcript stays for a host that sends no list.
