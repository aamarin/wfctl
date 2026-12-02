# Research: Run the full test suite once per branch

Each entry gives the decision, why we chose it, and what else we looked at.
Line numbers are from `main` at `7cdd6e29`.

## R1. The full run is a `full-verify` substep under `review`, advanced by a new `/full-verify` command

**Decision**: `_STEPS["review"]` gains
`SubStep("full-verify", "/full-verify", _AUTOMATIC, _evidence.full_verify)`. A
new command file, `wfctl/agents/commands/full-verify.md`, tells the agent to run
`wfctl verify`, and says what to do when it fails.

**Rationale**: The user chose a substep under `review` in clarify. The code
confirms the order the clarify answer relied on: `_pass_states`
(`wfctl/_pipeline.py:578`) evaluates a step's passes only when the step's own
reading is `done`, so the substep comes up the moment every review group has
reviewed HEAD, and `pre-open` waits behind it.

The substep's command has to be a shipped slash command, not `wfctl verify`.
`tests/test_pipeline_commands.py` checks that every built-in pass command has a
command file, and `speckit-orchestrate` turns an automatic `next_command` into
`EXECUTE_COMMAND: <name>`, which a host runs as a slash command. `/store-specs`
is the same shape: a command file with no skill behind it that runs one wfctl
command and says what to do with each outcome.

The spec's Story 2 and FR-007 said status names `wfctl verify` as the next
command. They now name `/full-verify`, and the `full-verify` row's text says
"run `wfctl verify`", so a person reading status sees the command that runs.

**Alternatives considered**:

- The substep's command is the bare `wfctl verify`. We didn't choose this
  because it fails the shipped-command test, and an unattended loop would emit
  `EXECUTE_COMMAND: wfctl verify`, which no host runs.
- `review` stays done and its reason routes to `wfctl verify`, the way a held
  `implement` does. We didn't choose this because a held step routes with
  `auto: false`, so an unattended run would stop at every full run.

## R2. Two verdict functions: any pass, and a full pass

**Decision**: `verification_block(repo_root)` answers whether a light or a full
pass is at HEAD on a clean tree. It backs `implement` and is what it is today
when the repository declares no usable light list. A new
`full_verification_block(repo_root)` answers whether a full pass is at HEAD. It
backs the `full-verify` substep and `check-body`.

Both share one record check, `_record_block(record, commands, sha, dirty)`,
taken out of today's `verification_block` (`wfctl/_evidence.py:871`) so the
order of reasons (malformed, unverified, inconclusive, failed, stale list,
stale commit, dirty) stays in one place.

A light list is in use when `verify` is a valid non-empty list and
`verify_light` is too. That's `Evidence.light_declared`. Without one,
`verification_block` is exactly today's function, reasons included. With one, it
checks these in order and returns the first that applies:

1. A full pass at HEAD on a clean tree returns `None`.
2. A light pass at HEAD on a clean tree returns `None`.
3. A light record at HEAD that failed or was inconclusive returns its reason,
   such as `light run failed — 1 of 5 at <sha>: <commands>` or `light run
   inconclusive — re-run \`wfctl verify --light\``.
4. A full record at HEAD that failed returns `full run failed — F of N at
   <sha>: <commands>`. One that was inconclusive returns `full run inconclusive
   — re-run \`wfctl verify --light\``, since the light run is what `implement`
   needs.
5. A record at HEAD on a dirty tree returns `stale — verified at <sha>, tree has
   uncommitted changes`.
6. Otherwise it returns `light pass needed at <sha> — run \`wfctl verify
   --light\``.

Today's first two checks come before this list, unchanged: a malformed `verify`
returns `definition of done is malformed — run \`wfctl verify\``, and no
`verify` list never blocks. A light list can't be in use in either case, so the
list above is never reached there.

The light record comes before the full one at step 3 because the light run is
the one the agent was just told to run. No step compares `at`, so two records
written in the same second can't tie. A record whose `command` differs from its
list counts as absent in steps 1 - 5, so a changed list falls through to step
6.

**Rationale**: The design record `935-verify-kinds-in-separate-records` keeps
the two kinds in separate files so the PR gate reads only the full one. Two
functions keep that split in the code too, and `check-body` keeps calling one
function, just a different one.

**Alternatives considered**: One function with a `kind` parameter. We didn't
choose this because every caller would then pick the kind, and `implement`
needs both kinds at once.

## R3. The light list has its own loader, which never blocks the full list

**Decision**: `_verify.load_light_config(repo_root)` returns
`(commands | None, problems)`. `None` means the key is missing, `[]` means the
repository set an empty list, and a non-empty list is the light list. A
malformed `verify_light` returns `None` with problems.

`load_config` doesn't read `verify_light`. So a malformed light list never
blocks `wfctl verify`, `implement`, or `doctor`'s existing check of `verify`
(`wfctl/cli.py:9924`). `check config`, `wfctl verify`, and `wfctl verify
--light` report the problems.

**Rationale**: The light list is optional. If a typo in it blocked the full
list, a repository would lose the check it already had. Shape checks reuse the
`verify` rules: each entry is a non-empty list of strings, and a string entry
is refused, never split.

**Alternatives considered**: Return both lists from `load_config`. We didn't
choose this because `load_config` has four callers that would each need to
ignore the second list, and `doctor` would start reporting a key that isn't
install drift.

## R4. A failed full run at HEAD holds the substep, even with a PR open

**Decision**: `full_verify` reads in this order:

1. A full pass at HEAD on a clean tree reads `done`, with the text `full pass
   at <sha>`.
2. A full record at HEAD that failed or was inconclusive reads `in_progress`,
   with the record's own reason as its text, whatever the tracker says.
3. A light pass at HEAD with an open PR reads `done`, with the text `light pass
   at <sha>; CI runs the full suite on the open PR`.
4. A light pass at HEAD with no open PR, or no answer from the tracker, reads
   `in_progress`, with the text `light pass at <sha>; the PR needs a full pass —
   run \`wfctl verify\``.
5. A repository with no usable light list reads what `full_verification_block`
   says. Since `implement` already needed a full pass at HEAD there, this reads
   `done` in practice.

Every reading puts its text in the assessment's `display` and leaves `reason`
as `None`, the same as `store_specs` and `plan_review`. The roll-up in
`_infer_steps` copies a pass's `reason` onto its step, and a step with a reason
routes to the step's own command with `auto: false`. So a `reason` here would
send the agent to `/fanning-out-code-review` instead of `/full-verify`, and a
`done` reading with a `reason` would show as a warning on every status.

**Rationale**: Case 2 is amended into FR-007. A local full run that failed at
HEAD is a known failure, and reading `done` because CI will run the suite again
would hide it. CI would fail on the same commit.

When `/full-verify` keeps failing with no new commit, the stall count in
`_stall.py` stops the loop after three tries, the same as any pass that changes
nothing.

## R5. The open-PR lookup reuses the session report's tracker read

**Decision**: `build_evidence` asks the tracker only once `review` reads `done`,
a light pass is at HEAD, and the full record at HEAD neither passed nor failed,
meaning no full run happened at HEAD. In the other cases the answer can't
change what `full_verify` reads (R4). It calls
`tracker.read_text(repo_root, "changes", "branch", {"branch": branch})`
(`wfctl/tracker/_tracker.py:512`), the same read the session report makes
(`wfctl/session/_session_report.py:142`). Code `ok` with text means an open PR.
Every other code (`none`, `no-tracker`, `unsupported`, `failed`, `timeout`,
`bad-config`) means no open PR. `Evidence.open_pr` holds the answer, and
nothing caches it between runs.

`check-body` reads no review state, so it asks the tracker whenever a light pass
is at HEAD and no full run happened at HEAD. A full run that failed at HEAD is
reported without asking, as the contract's `check-body` rules say. FR-010a
covers `wfctl status` only, and `check-body` runs once per PR body, not on
every command.

**Rationale**: This is FR-010 and FR-010a, and the decision record
`open-pr-ends-local-full-verify` says no tracker gains a verb. `tracker` is a
shared package, so `_evidence` may import it under the Context Map.

Two limits are accepted:

1. The answer depends on the backend keeping the `branch` verb's contract,
   which is to print nothing when no change is open. The shipped GitHub script
   asks only for open PRs from the same repository. A custom backend that
   prints a line such as "no PR" with exit 0 reads as an open PR, and the
   branch skips its local full run. CI's full run on the PR still catches a
   failure, so the cost is a late failure, not a hidden one.
2. Once review is done and only a light pass is at HEAD, every command that
   builds the report, such as `status`, `next`, `resume`, `start`, and `end`,
   makes the tracker call. A slow tracker adds up to the read's 15-second
   timeout to each one. The window closes once a full pass is at HEAD or a new
   commit lands.

## R6. `implement` routes to `wfctl verify --light` when the light list is in use

**Decision**: `next_step_content` gains a `verify_command` keyword, defaulting
to `"wfctl verify"`. `build_report` passes `"wfctl verify --light"` when
`Evidence.light_declared` is true, meaning `verify_light` is a valid non-empty
list. The `implement` arm at `wfctl/_pipeline.py:929` returns it in place of
the literal.

**Rationale**: `next_step_content` reads no disk on purpose. Its docstring says
every input comes from the caller, so the light list arrives the same way
`tasks_open` does.

## R7. The definition of done row reads only the config and the two records

**Decision**: `fact_definition_of_done` keeps its signature and its owners,
which are `wfctl.json` and the verify records. It reads these in order:

1. No `verify` list: `n/a`, as today.
2. `verification_block` blocks: `unmet` with its reason (R2).
3. A full pass at HEAD: `met`, with `full pass at <sha>`.
4. A light pass at HEAD: `met`, with `light pass at <sha>; no full pass at
   HEAD`.

The fact reads no step state and no tracker answer. The `full-verify` row under
`review` is what says the PR needs a full pass, or that CI runs one on the open
PR.

**Rationale**: FR-013 asks the fact to say which kind of pass is at HEAD, and
case 4 says that. The `facts()` docstring and `readiness-is-not-a-step-state`
(proposed) say no fact derives from a step state or from another fact. If the
fact said "the PR needs a full pass" only after review, it would need the
review state and the tracker's answer, which breaks that rule. The sentence
"no full pass at HEAD" is true at every point in the branch, so the fact needs
neither.

This departs from `design.md`'s Behavior section, which drew the fact as
`○ light pass at <sha>; the PR needs a full pass` once review was done. The
handoff for this branch says those lines were draft wording. The same text now
shows on the `full-verify` row, which is the row that holds the pipeline.

**Alternatives considered**: Pass the `full_verify` reading into the fact. We
didn't choose this because the fact would then depend on a step's state, which
is the dependency the docstring says a future fact would have to break
visibly. Nothing in the spec needs the fact itself to change with review.

## R8. `wfctl verify --light` with no light list refuses, and with an empty one runs full

**Decision**: These come from clarify.

1. With no key, the command prints the notice and exits 1. It writes nothing.
2. With an empty list, it prints `ℹ wfctl.json sets verify_light to [], so this
   repository runs the full list every round.`, then runs `verify`. It writes
   `verify.json` and a `verify` event with `kind: "full"`.
3. With a malformed list, it prints the problems and exits 1, the same as a
   malformed `verify`.

`perform` gains a `light: bool` parameter. It picks the list and the record
path, and writes the kind into the event. The run itself, the identity check
before and after, and the exit codes stay as they are.

## R9. The notice prints in `verify` and `check config`, and changes neither exit code

**Decision**: The notice prints only when `verify` is a valid non-empty list and
`verify_light` is missing. Otherwise its first line, "every review round runs
the full list", isn't true.

1. `wfctl verify` prints it after its verdict.
2. `wfctl check config` prints it as an `ℹ` line. A missing key isn't a
   problem, so `check config` still exits 0.
3. A malformed `verify_light` prints its problems instead of the notice, in
   both commands.
4. `check config` reports a `verify_light` declared with no `verify` list as a
   problem, since no step would read its passes.

The text is the two lines in `design.md`'s Behavior section.

## R10. Each event carries its kind, and `timings` reports two blocks

**Decision**: The `verify` event gains `kind`, either `"light"` or `"full"`.
`collect` sorts each event by `event.get("kind", "full")`. `Summary` keeps
today's fields for full runs and gains `light_runs`, `light_timed`,
`light_whole_run`, and `light_commands`. The report prints `Verify (full)` and
then `Verify (light)`, and leaves the light block out when there are no light
runs.

**Rationale**: FR-005 and FR-016. An old event has no `kind`, and `wfctl
verify` always ran the full list, so it reads as full.

## R11. `changed_tests.py` follows the record's five rules, measured from the trunk

**Decision**: `.github/scripts/changed_tests.py` does the following:

1. It lists changed paths with `git diff --name-only <base>...HEAD`, where
   `<base>` is `--base`, defaulting to `origin/main`, then `main`.
2. It maps each path with the five rules in
   `design/935-light-list-matches-test-names`.
3. It drops selected files that don't exist, such as a deleted test.
4. It runs `python -m pytest -q <files>` with the same interpreter, or the whole
   suite when a rule asks for it.
5. It exits 0 with `no tests match the change` when nothing was selected.

`wfctl.json` gains:

```json
"verify_light": [
  ["uv", "run", "--frozen", "--extra", "dev", "python", ".github/scripts/changed_tests.py"],
  ["uv", "run", "--frozen", "--extra", "dev", "ruff", "check", "wfctl/", "tests/"],
  ["uv", "run", "--frozen", "--extra", "dev", "mypy"],
  ["uv", "run", "--frozen", "--extra", "dev", "python", ".github/scripts/check_release_note.py"],
  ["uv", "run", "--frozen", "--extra", "dev", "python", ".github/scripts/check_imports.py"]
]
```

The script takes a `--dry-run` flag that prints the selection without running
it, which is what its tests call.

**Rationale**: A light run happens on a clean committed tree, since a light
pass on a dirty tree never completes `implement`. So diffing commits is enough.
The `mypy` config already covers `.github/scripts`, so the script is
type-checked.

## R12. The skill text changes go in the wrappers and wfctl's own skills

**Decision**: These files change:

1. `wfctl/agents/commands/speckit.implement.md` says its step 9c replaces the
   skill's step 9c. The new step runs `wfctl verify --light`, and runs `wfctl
   verify` when that command refuses because no light list is declared.
   `speckit-implement/SKILL.md` is spec-kit-derived and stays unedited
   (`vendor-upstream-skills`), and FR-017 now names the wrapper.
2. In `wfctl/agents/skills/pre-open/SKILL.md`, the order after a fix that
   commits becomes "`wfctl verify --light`, the review groups, `/full-verify`,
   and then this step".
3. `wfctl/agents/skills/opening-a-change/SKILL.md` names the new
   `verification:` finding text and says the PR needs a full pass unless one
   is already open.
4. In `wfctl/agents/skills/fanning-out-code-review/SKILL.md`, the rule that a
   reviewer doesn't run `wfctl verify` covers `--light` too, since both write a
   record the parent relies on.
5. `wfctl/agents/commands/full-verify.md` is new (R1).

`design-levels`, `clean-code`, and `python-pattern-selection` name `wfctl
verify` as an example of the definition of done, and they stay as they are.

## R13. Known overlap with other branches

`#936` measures why each run is slow, so `tests/conftest.py` stays untouched.
`#768` will move `_verify.py`, `_evidence.py`, and `_pipeline.py` into their
packages later, so this change edits them in place and adds no module.
`#877` (PR #924) edits `pre-open`, `opening-a-change`, and the implement
wrapper. Rebase onto `main` once #924 merges.

## R14. The loop stops at a light run, as it stops at a full run today

A held `implement` routes `wfctl verify --light` with `auto: false`, the same
as it routes `wfctl verify` today. `next_step_content` returns `auto: false`
for every held step whatever the grant, so `speckit-orchestrate` stops at each
light run, attended or not, as it stops at each full run now. This is intended.
The change makes the run shorter and doesn't change how the loop treats it.
`/full-verify` is automatic because it's a substep, as `/store-specs` is.

## R15. The branch's own `wfctl.json` names the light list

`verify_light` is read from the branch's `wfctl.json`, the same as `verify`
today, and the agent can edit both. The code review groups read every change to
`wfctl.json`, and once a PR is open, CI's full run is what catches a light list
that was cut down. This feature adds no new protection there.

## R16. A claimed `full-verify` still leaves `check-body` holding the PR

`wfctl step none review.full-verify --reason "…"` marks the substep skipped, the
same as any pass. `check-body` reads `full_verification_block` and the tracker
directly, not the substep, so it still reports a branch with only a light pass.
The claim's reason goes in the PR body like any other.
