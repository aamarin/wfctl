Implementation complete: 2026-12-13

## Tasks at completion

~~~~markdown
# Tasks: Shared method for resolving engineering findings

**Input**: `plan.md`, `spec.md`, `contracts/fix-commit-trailers.md`,
`data-model.md`, `research.md`, `quickstart.md`, `test-plan.md`,
`plan-review.md`

Every test marked `Fails before: yes` in `test-plan.md` is committed failing
before the change that makes it pass. `[O…]` names the obligations a test
carries. `PR-0…` names an open plan review finding a task closes.

Core below means `wfctl/agents/skills/resolving-engineering-findings/SKILL.md`,
and `test_core` means `tests/test_resolving_findings_skill.py`.

## Phase 1: Failing tests

- [X] T001 Create `test_core` with the core's content cases C1, C3, C8, C23, C32 [O1, O3, O8, O9, O11, O26, O30, O35, O36, O37]; verify with `uv run pytest -q tests/test_resolving_findings_skill.py` failing on a missing skill
- [X] T002 Add the count cases C4, C26, C28, C31 to `test_core`, plus one that merges the trunk after a `Reassessed` commit and expects the trunk's commits left out (C36, PR-029) [O4, O29, O33, O36, O44]; verify with the same command failing
- [X] T003 Add the reference and caller cases C2, C6, C20, C27, C33, C35, C38 to `test_core` [O2, O6, O23, O31, O32, O38, O39, O40, O43]; verify with the same command failing
- [X] T004 [P] Add C11 and C24 to `tests/test_review_fanout_skill.py` and change `test_the_panel_skill_names_every_skill_it_layers_over` to name `code-review` and the core [O13, O14, O27]; verify with `uv run pytest -q tests/test_review_fanout_skill.py` failing
- [X] T005 [P] Add C13 to `tests/test_skill_cross_references.py` and C19 to `tests/test_testing_review_skill.py` [O14, O16, O17, O22]; verify with those two files failing
- [X] T006 [P] Add C14, C16, C18, C29 to `tests/test_install_skills.py`, drop `receiving-code-review` from `_SUPPRESSED_ON_A_MIRRORING_LAYER`, and add C30 to `tests/test_skill_attribution.py` [O18, O19, O20, O21, O42]; verify with `uv run pytest -q tests/test_install_skills.py tests/test_skill_attribution.py`, expecting C14, C16, C18 to fail
- [X] T007 Commit the failing tests; verify with `git log -1 --stat`

## Phase 2: The shared method (US1, US2)

**Independent Test**: C1, C3, C4, C6, C8, C26, C28, C31, C32 pass.

**Verification**: `uv run pytest -q tests/test_resolving_findings_skill.py`

- [X] T008 [US1] Write the core: read, check, materiality, authority limits, count, fix or dispose, obligations, report, in the order of plan note 1, with the three count commands and `^<base>` on the third so merged trunk commits don't count (PR-029); update the contract's command to match; verify with C1, C3, C4, C8, C28, C31
- [X] T009 [US2] Write `resolving-engineering-findings/references/reassessment.md` with its five parts, three outcomes, escalation record, and redesign route; verify with C6, C27
- [X] T010 [US1] Write `resolving-engineering-findings/references/sources.md` from `research.md`, with no "Derived from" line; verify with `tests/test_skill_attribution.py`

## Phase 3: Callers (US3, US4)

**Independent Test**: C2, C11, C19, C20, C24, C27, C33, C35 pass.

**Verification**: `uv run pytest -q tests/test_resolving_findings_skill.py tests/test_review_fanout_skill.py tests/test_testing_review_skill.py`

- [X] T011 [US4] Edit `wfctl/agents/skills/fanning-out-code-review/SKILL.md`: description, hand-off rules in Step 2, the `Corrects` name check in Step 4, dispositions in Step 5, the example's rejected row, and the "does not own" table; verify with C11, C20, C24, C33
- [X] T012 [US3] Add the material-finding stop to the round-cap steps in that skill's Step 1 and `opening-a-change/SKILL.md` Step 1, and file the nonmaterial findings you didn't fix rather than "accepted" ones (PR-031); verify with C35
- [X] T013 [US3] [O45] Add a case to `tests/test_review_agent_sign_off.py` for `_cap_line_under_auto_approve` and add the material-finding stop to that line in `wfctl/cli.py` (PR-030), and update the file's two exact assertions on that line (PR-033); verify with that test failing first, then passing
- [X] T014 [P] [US3] Edit `code-review/SKILL.md` description and Step 6, wording the pointer for whoever acts on the findings so a dispatched reviewer doesn't read the core; verify with C2, C33
- [X] T015 [P] [US3] Point `testing-review/SKILL.md`'s reconciliation section at the core, keeping `escalated`; verify with C19
- [X] T016 [P] [US3] Add the pointer to `wfctl/agents/commands/plan-review.md`'s revise mode and to `commands/speckit.implement.md`, and grant `Bash(wfctl state-dir*)` in the latter for the escalation write (PR-020); verify with C2, C27

## Phase 4: Retirement and install (US5)

**Independent Test**: C13, C14, C16, C17, C18, C29, C30 pass.

**Verification**: `uv run pytest -q tests/test_install_skills.py tests/test_skill_cross_references.py tests/test_skill_attribution.py`

- [X] T017 [US5] Delete `requesting-code-review/`, `receiving-code-review/`, and their wrappers, and swap the mirror entry in `wfctl/cli.py`; verify with C13, C14, C16, C18, C29
- [X] T018 [US5] Drop both skills from `NOTICES.md` and from `docs/architecture/vendor-upstream-skills.md` with an `amended` Log line; verify with C17, C30 and `uv run wfctl arch check`
- [X] T019 [US5] Add `changes/1167.change.md`; verify with `uv run python .github/scripts/check_release_note.py` or `uv run wfctl verify --light`
- [X] T020 [US5] Run `uv run wfctl install-skills --agent claude --prune` and `uv run wfctl doctor`; verify the new skill is under `.claude/skills/`
- [X] T021 Run `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, and commit

## Phase 5: Replays, snapshot, follow-up

**Independent Test**: each walkthrough row names its commit and result.

T022 and T023 keep their results as notes in this folder until T024 writes the
scan.

**Verification**: `uv run wfctl arch check`

- [X] T022 [US1] Replay #1128's guard fixes with a two-rule control, and #1146's reader fixes; record in the scan of T024 [O5, O7]; verify by the recorded count and outcome
- [X] T023 [US3] Replay #945's rejected finding, a partial #1088 fix, the round-cap scenario, and a testing review of a multi-place obligation [O10, O12, O15, O41]; verify by each recorded result
- [X] T024 Write `docs/architecture/scans/1167-evaluation.md` with the research comparison, replays, limits, and method version 1.0 [O25]; verify with `uv run wfctl arch check`
- [X] T025 [US5] Check the diff adds no command, step, or review default [O28]; verify with `git diff origin/main -- wfctl/`
- [ ] T026 [US5] Cut the snapshot and install it in an idle worktree per `quickstart.md`, setting the snapshot path in the other worktree (PR-032) and using the snapshot's own `wfctl`, then roll back; record in `snapshot.md` with the manifest's `content_hash` (PR-019) [O24, O34]; the maintainer approves the commit before it's published
- [X] T027 File the follow-up issue for a check on a third `Corrects` with no reassessment with `wfctl issue create`; verify with `wfctl issue view`
~~~~
