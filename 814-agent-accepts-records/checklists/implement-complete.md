Implementation complete: 2026-11-30

## Tasks at completion

~~~~markdown
# Tasks: The agent accepts its own records under auto-approve

**Input**: Design documents from `specs/814-agent-accepts-records/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/agent-accept.md, quickstart.md

**Tests**: Each refusal is a control, so every "Must keep catching" and "Must let through" item in `docs/architecture/agent-accepts-own-records.md` gets a test. Tests run in temporary git repositories with a trunk and an `origin` whose `origin/HEAD` is set, since `review_trunk` reads the default branch only then.

**Organization**: The feature ships as one PR. The phases below are the order of work inside it, grouped by user story.

Design records: none — design.md records no level-3 decision

## Corrections from the plan review

These come from the second and third plan reviews' MINOR findings, which the plan doesn't carry. Where a task below and `plan.md`, `research.md`, or `contracts/agent-accept.md` disagree, the task wins.

1. `on_trunk_at_base(repo_root, path, trunk)` has three "can't tell" cases: a failed `merge-base`, a failed `ls-tree`, and a record outside the repository. The caller passes `review_trunk(...).name` as `trunk` (PR-016).
2. `has_threat_model` stays case-sensitive, so it keeps matching `reviewing-security`'s `git grep -l '^## Threat model'`, which two tests pin. The agent's accept calls it with `any_case=True`, so a record headed `## Threat Model` still refuses there (PR-015).
3. The `check-body` finding lists every record the branch changes, with `branch_records(repo_root, arch, added_only=False)`, not only added ones. A trunk record the agent accepted through the fallback in the record's Accepts item 9 then still shows up. A record that carried an agent `Log` line from an earlier PR and is changed again here is listed too, which costs one extra name in the body (PR-013, PR-014).
4. `THREAT_MODEL.md` changes T6 and T8, and the record's Consequences already says so (PR-016).
5. The contract's `main` in refusals is `review_trunk(...).name`, not `trunk_branch`'s answer (PR-016).
6. `architecture-decisions` gets a new `allowed-tools: Bash(wfctl arch agent-accept *)` line in its frontmatter, since it has no such key today (PR-018).
7. The exercise keeps `scratch-decision.md` until after the auto-approve-off check, and shows the threat-model refusal with a second scratch record, since the user accepts `agent-accepts-own-records` before any code (PR-017).
8. T021 deletes both scratch records when it finishes, so the review groups in T022 never see them. T023 writes `scratch-decision.md` again, uncommitted, for the auto-approve-off check, and deletes it after (PR-017).
9. A skill's `allowed-tools` in Claude Code grants the listed commands without asking and limits nothing else, so adding the key to `architecture-decisions` changes no command it can run today (PR-018).
10. `THREAT_MODEL.md` changes T6 and T8, wherever plan.md's Project Structure says T8 only, and plan change 6's note that `redrawn` goes past FR-010 is out of date, since FR-010 now names `redrawn` lines (PR-019).

## Phase 1: Setup

**Purpose**: The user accepts the record before code is written.

- [X] T001 Pause for the user to accept `docs/architecture/agent-accepts-own-records.md`. Run `uv run wfctl arch check-accept agent-accepts-own-records` first and report that it passes. The user runs `wfctl arch accept agent-accepts-own-records` in Claude Code's default mode or in their own terminal, since the guard refuses it in auto mode and the record has a threat model. Verify: `wfctl arch context --all` lists the record as accepted.

**Checkpoint**: No code task starts until T001 is done.

## Phase 2: Foundational

**Purpose**: The helpers every story uses. Tests come first and fail.

- [X] T002 [P] Write tests in `tests/test_arch_records.py` for `AGENT_ACCEPT`, `agent_accepted` (an agent `accepted` line, an agent `redrawn` line, a person's later line clearing it, a fenced line ignored, no Log section), and `has_threat_model` (fenced heading ignored, `## Threat Model` matched only with `any_case=True`). Verify: they fail with an import error.
- [X] T003 [P] Write tests in `tests/test_core_paths.py` (or the file `on_trunk_at_base`'s siblings use; find it with `grep -ln records_on_this_branch tests/`) for `on_trunk_at_base`: True for a committed trunk record, False for a record only on the branch, False for an uncommitted new record, and None for a bad trunk ref, a ref with no merge base, and a path outside the repository. Verify: they fail with an import error.
- [X] T004 Move `_has_threat_model` and `_THREAT_MODEL_HEADING` from `wfctl/_evidence.py` into `wfctl/arch/_records.py` as `has_threat_model(body, *, any_case=False)`, export it from `wfctl/arch/__init__.py`, and import it in `wfctl/_evidence.py`. Add `AGENT_ACCEPT` and `agent_accepted(record)` beside `accepted_on`, both exported. Verify: T002 passes, `uv run pytest -q tests/test_pipeline_threat_baseline.py tests/test_threat_model_skills.py` stays green, and `uv run python .github/scripts/check_imports.py` passes.
- [X] T005 Add `on_trunk_at_base(repo_root, path, trunk) -> bool | None` to `wfctl/core/_paths.py` and export it from `wfctl/core/__init__.py`. It runs `git merge-base <trunk> HEAD`, then `git ls-tree --full-name <base> -- <repo-relative path>`, and returns None when either exits non-zero or the path is outside `repo_root`. Verify: T003 passes.
- [X] T006 Move the body of `arch_accept_cmd` in `wfctl/cli.py` into `_accept_record(slug, agreed, dry_run, *, agent)` with no change in behavior. `arch_accept_cmd` and `arch_check_accept_cmd` call it with `agent=False`. Verify: `uv run pytest -q tests/test_arch_accept.py tests/test_arch_accept_drawing.py tests/test_arch_accept_dry_run.py` is green and unchanged.

**Checkpoint**: Helpers exist, and the person's accept behaves as before.

## Phase 3: User Story 1 and User Story 2, the command (Priority: P1)

**Goal**: The agent accepts a record its branch adds under auto-approve, and the command refuses everything that stays the user's.

**Independent Test**: In a temp repo with a trunk, grant auto-approve, add a record on a branch, run `wfctl arch agent-accept`, and check the status and last `Log` line. Then run each refusal case and check exit 1, the refusal text, and an unchanged file.

**Verification**: `uv run pytest -q tests/test_arch_agent_accept.py`, plus the guard tests in T011.

- [X] T007 [US1] [US2] Write `tests/test_arch_agent_accept.py` with a fixture building a repo with `main` holding three records (one proposed, one accepted, one accepted with an SVG drawing), an `origin` with `origin/HEAD` set to `main`, and a branch. The fixture grants auto-approve with `grant_auto_approve` in the branch's state dir. One test per item, each failing until T008:
  - Must keep catching 1: mode off. 2: revoked by `revoke_auto_approve`, and the refusal prints the reason. 3: `mode.json` missing, and `mode.json` holding `[]`. 4: `mode.json` on with the newest mode event a revocation. 5: the trunk's proposed record. 6: the trunk's accepted record amended on the branch (last Log line `amended`). 7: the trunk's accepted record with its SVG changed. 8: a branch record with `## Threat model`, and one with `## Threat Model`. 9: no trunk (no `origin/HEAD`, no `main`), and a trunk ref that doesn't resolve. 10: a branch record with no drawing prints the same lines `wfctl arch accept --dry-run` prints.
  - The working tree's `wfctl.json` declares `"trunk"` as an older branch that lacks the trunk's proposed record, and the command still refuses that record (PR-001).
  - Must let through 1: a branch record is accepted, with the contract's success lines and the `AGENT_ACCEPT` Log line. 2: the same record amended and accepted again. 5: `wfctl arch check-accept` writes nothing under auto-approve.
  - The command needs no terminal (`_at_terminal` patched to False) and no `--agreed`. The no-slug listing ends with `wfctl arch agent-accept <slug>`.
  - Every refusal leaves the record's bytes unchanged.
- [X] T008 [US1] [US2] Add `@arch_app.command("agent-accept")` in `wfctl/cli.py`, calling `_accept_record(slug, None, False, agent=True)`. In the agent path, keep `_refuse_unprotected("wfctl arch agent-accept")`, skip the `--agreed` and terminal checks, and run the checks in the contract's order after the record is found: the mode (`auto_approve`, `revoked`, `newest_is_grant` on `resolve_agent_dir(repo_root, branch, create=False)`), the status, the trunk (`_review.review_trunk(repo_root, branch=branch)`, mapping `ReviewError` to the "couldn't find the trunk branch" refusal, then `core.on_trunk_at_base`, with True and None each refusing in the contract's words), then `has_threat_model(record.body, any_case=True)`. Write with `AGENT_ACCEPT` as the citation through `_arch.accept` or `_arch.redraw`. Verify: T007 passes.
- [X] T009 [US1] Write the command's docstring to say why it exists beside `wfctl arch accept` (no `ask` rule matches it) and what it checks, citing `agent-accepts-own-records`. Verify: `uv run wfctl arch agent-accept --help` reads correctly.

**Checkpoint**: The command works and refuses every Must keep catching form.

## Phase 4: User Story 3, the PR body (Priority: P2)

**Goal**: `wfctl check-body` reports each agent-accepted record the body doesn't name.

**Independent Test**: On a branch with one agent-accepted record, run `wfctl check-body` on a body without the slug, then with it.

**Verification**: `uv run pytest -q tests/test_arch_agent_accept.py -k check_body`.

- [X] T010 [US3] Add tests to `tests/test_arch_agent_accept.py` for spec User Story 3's three scenarios, for an agent `redrawn` line raising the finding, and for a person's later `accepted` line clearing it. Then add `_agent_accept_findings(body)` to `wfctl/cli.py` per correction 3, printing the contract's line, and add it to the list in `check_body_cmd`. Update `check_body_cmd`'s docstring to name the new rule. Verify: the new tests pass.

## Phase 5: User Story 4, nothing changes with auto-approve off (Priority: P2)

**Goal**: The person's accept, the guard, and the `ask` rules behave as before.

**Independent Test**: The guard and rule tests below, and quickstart step 5.

**Verification**: `uv run pytest -q tests/test_review_gate.py tests/test_prompted.py tests/test_prompted_rules.py`.

- [X] T011 [P] [US4] Add tests to `tests/test_review_gate.py`: `wfctl arch agent-accept s` and `uv run wfctl arch agent-accept s` pass the guard with modes `auto`, `default`, `acceptEdits`, `bypassPermissions`, and none (Must let through 3 and 4). Add that a commit message naming `wfctl arch agent-accept s` passes the guard (spec Edge Cases). Add to `tests/test_prompted.py` that `prompted_match("wfctl arch agent-accept s")` is None, and that `prompted_match("wfctl arch accept s")` still matches (Must keep catching 11). Verify: they pass with no guard change.
- [X] T012 [P] [US4] Add `"wfctl arch agent-accept some-record"` to the `not_match` list of the `wfctl arch accept` rule in `wfctl/agents/codex/rules/wfctl.rules`. Verify: `uv run pytest -q tests/test_prompted_rules.py` (or whichever test loads the Codex rules; find it with `grep -ln wfctl.rules tests/`) passes.

## Phase 6: User Story 5, the skills (Priority: P3)

**Goal**: An unattended run knows when to run the command.

**Independent Test**: After `uv run wfctl install-skills --agent claude`, each installed skill carries the instruction.

**Verification**: `uv run pytest -q tests/test_skill_commands.py tests/test_skill_cross_references.py`, then reading each installed skill.

- [X] T013 [US5] In `wfctl/agents/skills/speckit-brainstorm/SKILL.md`, rewrite the paragraph after "Records land `proposed`" to say: under auto-approve, the agent accepts a record its branch adds with `wfctl arch agent-accept <slug>` once `Considered` is filled and `wfctl arch check-accept` passes; a record with a threat model, or one already on the trunk, waits for the user; and the person's `wfctl arch accept` still runs only when the user says to. Add `Bash(wfctl arch agent-accept *)` to `allowed-tools` in the skill and in `wfctl/agents/commands/speckit.brainstorm.md`. Verify: the skill tests pass.
- [X] T014 [P] [US5] Add a short section to `wfctl/agents/skills/architecture-decisions/SKILL.md` with the same rule, for a record written in any step (FR-016), and add `allowed-tools: Bash(wfctl arch agent-accept *)` to its frontmatter. Verify: the skill tests pass.
- [X] T015 [P] [US5] In `wfctl/agents/skills/opening-a-change/SKILL.md`, beside the step for proposed records (around the line naming `wfctl arch accept <slug>`), say the PR body names each record the agent accepted, and `wfctl check-body` reports one it leaves out. Verify: the skill tests pass.
- [X] T016 [US5] Run `uv run wfctl install-skills --agent claude`, then read the installed copies under `.agents/skills/` and `.claude/` for the three skills and the brainstorm command. Verify: `uv run wfctl doctor` is green.

## Phase 7: Polish and cross-cutting

- [X] T017 [P] Update `AGENTS.md` under Safety: after the paragraph on the three person-only commands, add one or two sentences on `wfctl arch agent-accept` and its four conditions. Verify: read it back.
- [X] T018 [P] Update `THREAT_MODEL.md`: T6 says the agent can grant itself auto-approve where nothing asks first and then accept its branch's records; T8 says a forged grant now also lets the agent accept records. Both say the `Log` line shows each one in the PR diff (FR-015). Verify: read it back.
- [X] T019 [P] Write `changes/814.addition.md` with `uv run towncrier create 814.addition.md --content "…"`, saying what a user notices. Verify: `uv run wfctl verify` sees it.
- [ ] T020 Run the definition of done: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, `uv run wfctl doctor`, then `uv run wfctl verify`.
- [X] T021 Run quickstart steps 1 to 4 on this branch, with the corrections in plan change 10 and correction 7: reinstall the global `wfctl` from the branch with `uv tool install --force .`, accept an uncommitted `scratch-decision.md` with `wfctl arch agent-accept`, check its Log line and a PR body through `wfctl check-body`, and show the threat-model refusal with a second scratch record. Verify: each output matches the contract.
- [ ] T022 Run the review groups, as `opening-a-change` Step 1 says, and apply what they find.
- [ ] T023 Run quickstart step 5: `uv run wfctl auto-approve off`, then `wfctl arch agent-accept scratch-decision` refuses. Note that the person's prompt check is the user's in auto mode. Then delete both scratch records and reinstall `wfctl` from `main` with `uv tool install --force` (PR-012). Verify: the refusal matches the contract.
- [ ] T024 Open the PR per `opening-a-change`, from the template, with the exception reasons and any agent-accepted record named in the body, after confirming with the user.

## Dependencies

- T001 blocks every later task.
- T002 and T003 come before T004 and T005. T006 needs nothing but T001.
- Phase 3 needs T004 to T006. Phase 4 needs Phase 3. Phase 5 needs Phase 3 only for T011's command to exist, and T012 can run anytime after T001.
- Phase 6 can run alongside Phases 4 and 5.
- T020 needs every code task. T021 to T024 run in order.

## Parallel execution

- T002 and T003 together.
- T011, T012, T014, T015, T017, T018, and T019 touch different files and can run together once Phase 3 is done.

## Implementation strategy

The MVP is Phases 2 and 3: the command and its refusals, which are the control. Phase 4 adds the PR body check, Phase 5 pins that nothing else changes, and Phase 6 makes an unattended run use it. Everything ships in one PR, since the command without the skills is never run, and the skills without the command name something missing.
~~~~
