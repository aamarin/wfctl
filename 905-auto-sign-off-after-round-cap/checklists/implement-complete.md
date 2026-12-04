Implementation complete: 2026-12-04

## Tasks at completion

~~~~markdown
# Tasks: Auto-approve signs off once the round cap ends the review

**Input**: Design documents from `specs/905-auto-sign-off-after-round-cap/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/cli.md, test-plan.md

**Tests**: Each behavior gets a failing test committed before its code (`testing-policy`). Test tasks carry the obligation IDs from `test-plan.md`.

## Format: `[ID] [P?] [Story] Description`

## Phase 1: Setup

- [x] T001 Add the release note `changes/905.change.md` with `uv run towncrier create 905.change.md --content "…"`. Verification: `wfctl verify` runs `check_release_note.py`.

## Phase 2: Foundational (default cap and agent sign-off state)

- [x] T002 [P] [US1] [O1] Rename `tests/test_review_config.py::test_the_default_cap_is_three_rounds` to assert 4, and see it fail.
- [x] T003 [US1] Set `DEFAULT_ROUNDS = 4` in `wfctl/_review_config.py`, and update every test, skill and doc line that assumes 3 (`grep -rn "of 3\b\|start_rounds(3" tests/`, `AGENTS.md`'s review section, `wfctl/agents/skills/fanning-out-code-review/SKILL.md`'s example header). Verification: `uv run pytest -q tests/test_review*.py tests/test_remaining_commands.py tests/test_timings.py`.
- [x] T004 [P] [US3] [O11, O21, O16] Tests in `tests/test_review.py`: `coverage_from_state` returns the agent's commit beside the person's, and `pending_at_head` reads nothing owed under it (C13); a malformed agent file reads as no agent tip (C23); `coverage_from_state(..., agent=False)` leaves it out (C25's unit half). See them fail.
- [x] T005 [US3] In `wfctl/_review.py`, add `agent_sign_off_path`, `agent_sign_off(agent_dir, sha, after)`, `agent_signed_off(agent_dir) -> tuple[sha, after] | None` (malformed reads as None), and the `agent` keyword on `coverage_from_state`. Verification: T004 passes.

## Phase 3: User Story 2 - the checks and their refusals (P1)

- [x] T006 [P] [US2] [O5] Tests in `tests/test_review.py` for `last_run_blocker`: a `**BLOCKER**` line counts in any group; `* Severity: Medium` counts in `security` whatever its skill and in any `reviewing-security` group; prose mentioning "a blocker" doesn't count; the latest completed run in the window is the one read (C5, C5b, C6, C6b unit halves). See them fail.
- [x] T007 [US2] Add `last_run_blocker(agent_dir, group, since_counts)` in `wfctl/_review.py`, returning the run number, reviewer id and line, or None. Verification: T006 passes.
- [x] T008 [P] [US2] [O2, O3, O4, O5, O8, O9, O22, O25, O28] CLI tests in `tests/test_review_cli.py` for `wfctl review agent-sign-off`: mode off and no grant (C2, asserting no state file and no note afterwards and that the refusal names `wfctl review sign-off`); cap 0 (C3); rounds left (C4); blocker in an owing group (C5), in a group owing nothing (C5b), in security (C6, C6b); first group owed (C10); wrong `--head` (C11); latest run incomplete (C24); missing ask rule (C27); nothing owed exits 0 (C30); `--help` names `wfctl review sign-off` (C2, FR-016). See them fail.
- [x] T009 [US2] Add `agent_sign_off_refusal(...)` in `wfctl/_review.py`, returning the first failed row of `contracts/cli.md`'s table (rows 4 to 10) as a value with its message and next line.
- [x] T010 [US2] Add `wfctl review agent-sign-off --head` in `wfctl/cli.py`, in the contract's order: `_refuse_unprotected`, mode, grant, head, repair, the checks, then the local recount (T015), then the file, the `review-agent-sign-off` event, the note, and the send. The `--help` text names `wfctl review sign-off` as the person's way. Verification: T008 passes.

## Phase 4: User Story 1 - the sign-off and its note (P1)

- [x] T011 [P] [US1] [O10, O24, O6, O16] CLI tests: a sign-off at the cap writes the state file and the note and sends the notes ref to `origin` (C12); a rerun after the note was deleted writes it again (C26); a second agent sign-off after a new commit is refused (C7); `review start` still refuses at the cap after an agent sign-off and runs after a person's (C8); `review sign-off --head H` after an agent sign-off at H lists the commits and writes `signed off by a person` (C25). See them fail.
- [x] T012 [US1] Make `review sign-off` and its `--group` form read `coverage_from_state(..., agent=False)`, and finish T010's success and repair paths. Verification: T011 passes.

## Phase 5: User Story 3 - CI's recount (P1)

- [x] T013 [P] [US3] [O12, O13, O14, O23, O26, O7] Tests in `tests/test_review_notes.py` and `tests/test_review_cli.py`: `check reviews --base main` in a detached checkout passes on an agent note with every owing group noted on the cap's commits and prints the auto-approve line (C14), and in the same test fails with code noted on two fewer commits (C15) and with a first group never noted (C16); the local command refuses when the notes show fewer rounds than the issue tally (C28); a branch `rounds: 1` is ignored (C9); `unlisted` doesn't count an agent tip (plan review PR-010). See them fail.
- [x] T014 [US3] Add `trunk` to `trunk_rounds` and `_trunk_config` in `wfctl/_review.py`.
- [x] T015 [US3] In `wfctl/_review_notes.py`, add `AGENT_SIGN_OFF_LINE`, `agent_sign_off_counts(repo_root, head, candidate, groups, cap, …)` with research R3's window, owing-set and first-group rules over the trunk's required groups, and `counted_agent_sign_offs`. `coverage_from_notes` appends counted tips unless called with `agent=False`, which `unlisted` passes. Verification: T013 passes.
- [x] T016 [US3] Print the auto-approve line in `check reviews` in `wfctl/cli.py`. Verification: C14.

## Phase 6: User Story 4 - the skills and the cap refusal (P2)

- [x] T017 [P] [US4] [O27, O17] Tests: `review start` at the cap prints the agent path under auto-approve with a grant and the ask-the-user line without (C29); the guard in auto mode lets `wfctl review agent-sign-off --head <sha>` through and refuses `wfctl review sign-off --head <sha>` (C18, `tests/test_worktree_guard.py`). See C29 fail.
- [x] T018 [US4] Change `review start`'s `RoundCapReached` handler in `wfctl/cli.py` (research R4b). Verification: T017 passes.
- [x] T019 [P] [US4] [O18] Skill-text test in `tests/test_review_fanout_skill.py`: the review skill names `wfctl review agent-sign-off`, filing before it, and the stop on a blocker or any security finding (C19). See it fail.
- [x] T020 [US4] Edit `wfctl/agents/skills/fanning-out-code-review/SKILL.md` and `wfctl/agents/skills/opening-a-change/SKILL.md` for the at-cap path under auto-approve. Verification: T019 passes, then `uv run wfctl install-skills --agent claude --yes` and the walkthrough C20.

## Phase 7: User Story 5 - the PR body (P2)

- [x] T021 [P] [US5] [O15] `check-body` tests: a body missing the agent sign-off's short sha is reported when `reviews/agent-sign-off.json` names a branch commit, and nothing is reported with no file (C17). See it fail.
- [x] T022 [US5] Add `_agent_sign_off_findings(body)` to `check-body` in `wfctl/cli.py`. Verification: T021 passes.

## Phase 8: Polish

- [x] T023 Update `AGENTS.md`'s review section for the default of 4 and the agent sign-off. Verification: read it against the code.
- [x] T024 Run `wfctl verify --light`, then `uv run wfctl doctor`.

## Verification

Each story's verification is its test tasks above. The full bar is `wfctl verify` before the PR.

## Dependencies

T002 before T003. T004 before T005. T005 and T007 before T009. T009 before T010. T014 and T015 before T010's recount and T016. T010 before T011's code. Test tasks marked [P] can be written in parallel with each other.
~~~~
