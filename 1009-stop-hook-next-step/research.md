# Research: A Stop hook keeps an autonomous run moving

Each entry is a question the plan had to settle before Phase 1, with the decision, the reason, and what else was weighed.

## R1. How the hook finds the wfctl to run `status`

- Decision: the hook runs `[sys.argv[0], "status", "--json"]` with the repository root as its working directory and a 10-second timeout.
- Rationale: Claude Code starts the hook as `wfctl hook auto-continue`, which it finds on `PATH`, so `sys.argv[0]` is that copy, and the hook and the status it runs always come from the same wfctl. A different wfctl would read a different payload version. In this repository the copy on `PATH` is the `uv tool` install, not the working tree, so trying the hook here needs `uv tool install --force` from the worktree first (quickstart step 3). Until then the released wfctl has no `auto-continue` subcommand and writes no `prompt` events, so the walkthrough can't see the change.
- Alternatives considered: `shutil.which("wfctl")` finds the `uv tool` copy in a worktree, which is the wrong one here (AGENTS.md, "the same wfctl for both"). `python -m wfctl` doesn't work, since the package has no `__main__.py`.

## R2. What Claude Code passes to the two hooks, and what it reads back

- Decision: the Stop hook reads `session_id`, `cwd`, `transcript_path`, and `background_tasks` from its input. It blocks with `{"decision": "block", "reason": "..."}` on stdout and exit 0. It names a reason for an allowed stop with `{"systemMessage": "..."}`. The prompt hook reads `session_id`, `cwd`, and `prompt`.
- Rationale: these are the fields the Claude Code hooks reference documents for Stop and `UserPromptSubmit`, checked during brainstorm (`1009-turn-owner-from-prompt-hook.md`, Verified). `session-restart` already reads `session_id`, `cwd`, and `transcript_path` the same way.
- Alternatives considered: exit code 2 with the reason on stderr also blocks a stop, but the JSON form keeps a single exit-0 path, which the restart hook relies on since a non-zero exit on Stop blocks the stop.
- Still to check at implement, before the first test: one live run that logs both inputs, since the design records list `prompt` and `background_tasks` as assumed. If `background_tasks` is missing, the hook falls back to `outstanding_children(transcript)` from `wfctl/session/_restart.py`, which the restart hook already uses for the same question.

## R3. Whether `wfctl status --json` is fast enough to run on every stop

- Decision: run it, and time it at implement on a branch with a full spec folder and review notes.
- Rationale: it took 0.35 seconds on this branch with no spec folder. The hook reads the mode first and returns before running status when auto-approve is off, so only auto-approve sessions pay the cost.
- Alternatives considered: calling `build_report` in the hook's own process (`1009-hook-reads-status-output.md`, Considered).

## R4. Where the record check `agent-accept` runs can be shared

- Decision: move the checks that read only the record set into `wfctl.arch` as `agent_accept_blocker(record, records) -> str | None`. They are a threat model, a testing policy, a supersede, and a person's earlier accept. `cli.py`'s `_refuse_threat_model`, `_refuse_testing_policy`, `_refuse_successor` and `_refuse_person_accepted` call it and keep their messages.
- Rationale: the Context Map's `AR --> EV` arrow lets evidence and derivation import `wfctl.arch`, and two copies of the checks would drift (`pipeline-state-is-one-payload.md`). The trunk and grant checks need git and the state dir, so they stay in `cli.py`, and status makes its own version of each from what it already reads. Status lists every proposed record with `branch_records(...)` and counts a record the added-only listing leaves out as refused, since `_refuse_trunk_record` refuses every record that was on the trunk. It also counts every record as refused while auto-approve is on with no grant (`newest_is_grant`), as `_refuse_without_grant` does. If git can't be asked, `branch_records` comes back empty and status reports no record approval. In that case the worktree guard's refusal to open a PR while a branch record is proposed is what stops the run.
- Alternatives considered: status calls `cli.py`'s refusals. We didn't choose this because `cli.py` is wiring, and evidence may not import it.

## R5. How status reads an `Outstanding` clarify question

- Decision: `_evidence.py` gains `scan_outstanding(spec_dir, step) -> list[str]`. It returns the category of every coverage row whose status is `Outstanding` in the newest `## Session` section of `scans/<step>.md`.
- Rationale: a later session can settle a question an earlier one left open, and `writing-a-scan-file` appends sessions rather than replacing them. So only the newest session says what's still open.
- Alternatives considered: reading the `- Verdict:` line. We didn't choose this because `unsatisfied` also covers a high-impact `Deferred` row, which a later step answers without a person.

## R6. Which layers get the Stop hook

- Decision: only the `claude` layer. `_merge_hooks` writes `MANAGED_HOOKS` into `.bob/settings.json` as well, so the new entry is left out of the `bob` targets.
- Rationale: the block output is Claude Code's format, and `stop-hook-continues-autonomous-run.md` scopes the hook to Claude. A Bob Shell reading it as unknown output would let every stop through with no gain, and one reading it differently could loop.
- Alternatives considered: shipping it to Bob too. We didn't choose this because nobody has checked Bob's Stop contract.

## R7. How a prompt is matched against the pipeline's commands

- Decision: `_pipeline.py` gains `pipeline_commands(repo_root) -> frozenset[str]`, holding every step and pass command in `_STEPS`, every declared pass command from `wfctl.json`, `/start-session`, and `/speckit.orchestrate`. The prompt hook takes the first whitespace-separated word of the stripped prompt and compares it exactly against each entry and against the entry with each `.` in its name turned into `-`, so `/speckit-plan` matches `/speckit.plan`.
- Rationale: in the Claude layer, each command ships both as a slash command (`speckit.plan`) and a skill (`speckit-plan`), and either can be typed. A prefix or substring match would read `/speckit.planx` or a sentence that names a command as a pipeline prompt.
- Alternatives considered: a hand-kept list in the hook. We didn't choose this because declared passes would be missed, and the table already exists.

## R8. Stop conditions in `wfctl check config`

- Decision: no change. `wfctl.json` has no `stop_conditions` key yet, and `autonomous-run-stop-condition.md` adds it only once some reason can be changed. No repository can turn off `approval`, since there's no setting to turn it off with.
- Rationale: FR-017 holds with no code, and adding a key only to reject it would be new configuration with nothing to configure.

## R9. The supervisory screen

- Decision: no change in this repository. The screen lives outside wfctl and reads `attention` from `wfctl status --json` (`supervisory-screen-owns-grouping.md`). The version bump to 1.5 is what tells it a new kind can appear. The contract file `wfctl/contracts/status-payload.json` lists key paths and types, and `attention.kind` is a `string`, so listing permitted values there would be a new mechanism, as `wfctl-owns-whether-a-worktree-wants-a-human.md` says.
- Rationale: the code search found no renderer for attention kinds under `wfctl/`.
