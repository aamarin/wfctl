# Testing review: Local review overrides

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 1d8fddbbb0a7a4f71a0394d35883c664d4b79f25 | test plan |
| design.md | a0808f753426d8b76c082aa1af1ae8abe8df88a4 | design |
| spec.md | 1f15fd45aa4c23aa6819616906b47b85ca48c0e1 | requirements |
| docs/architecture/local-review-overrides.md | 55db1f5116947c55bfc0c55d68e5572d970a031e | architecture record |
| docs/architecture/reviewer-model-requested-and-observed.md | c4d55efa075b9c0c2fc6d651e3709f629f39c07b | architecture record |
| docs/architecture/design/1154-override-applied-once.md | 3c7b02108202c4f40661e01de2f2687f7b2fecdb | design record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| issue #1154 | 2dc47141931b2bbc7ba6ff82a51128259cfda73e | issue |
| plan.md | bdfc5a86c1af5c9eba318404e520627956ee6336 | plan |
| research.md | 86fc0fdbefbb6fe50b4bf6742a86943ce675546e | research |
| data-model.md | 3dc562013336d688c275ecaff67dbc92b9ba7006 | data model |
| quickstart.md | 65debdc0cc5afa3bbc30f2eb27b457d9a1cc47a7 | walkthroughs |
| contracts/cli.md | 0197532c22014cf31554c7436bd9527dc755a693 | command contract |
| docs/architecture/agent-facts-stay-per-context.md | 58d81f68e00a8bc29d8b2edabb4eb9c85a2caf7c | architecture record |

Every identity matches the plan's `Inputs` table.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 4ff602c83456f511b59016655bb9e66634ed1785
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · BLOCKER · fixed

- About: O22, C20, O24
- Evidence: the earlier test-plan.md § Cases C20 was "counts 0, 1, the limit, and one past it", with no stage named. data-model.md "Applying it" step 6 makes a total of 0, or more than 20, a problem when the override is applied.
- Why it matters: code that checks counts only on a write passes C20 and can leave a group with no reviewers.
- Response: fixed by C27, which has a stored override give 0, and then 21, reviewers, and asserts `review start` stops with no run written.

### TR-002 · BLOCKER · fixed

- About: O7, O24, C7, C22
- Evidence: the earlier test-plan.md § Obligations O24 had no case for the command that removes a stale entry. spec.md edge 8 and contracts/cli.md require it.
- Why it matters: a stale override that no command can remove passes the plan.
- Response: fixed by O24's new text and C28, which runs the named command and asserts the entry is gone and the start works.

### TR-003 · BLOCKER · fixed

- About: O13, C13
- Evidence: the earlier test-plan.md had no obligation or case for a write under Claude Code without the guard hook (contracts/cli.md refusal 11).
- Why it matters: without the hook nothing asks the user before a write.
- Response: fixed by O30 and C29.

### TR-004 · BLOCKER · fixed

- About: O16, C15, P1
- Evidence: the earlier test-plan.md § Cases C15 listed only "redirect, `tee`, `cp`, and `rm`".
- Why it matters: a quoted path or another writer gets past the guard.
- Response: fixed by C15, which adds `sed -i`, `mv`, a quoted target, an absolute path from a linked worktree, and `cd .git`.

### TR-005 · BLOCKER · fixed

- About: O14, C12
- Evidence: the earlier test-plan.md § Cases C12 was "ask in default mode, refuse the rest", against contracts/cli.md.
- Why it matters: a test could require a refusal where the sources say to ask.
- Response: fixed by O14 and C12, which ask in default, accept-edits, and plan mode and refuse every other mode and a missing one.

### TR-006 · BLOCKER · fixed

- About: O24, `Escalations`
- Evidence: no source said what `review start` does with a model-only override for an agent the group lacks.
- Why it matters: code that skips the entry runs the committed panel while an override is set.
- Response: fixed by spec.md edge 13, which now states that it stops, and by O31 and C30.
- Decides: maintainer

### TR-007 · MAJOR · open

- About: O13, O15, C12, C14, P1
- Evidence: test-plan.md § Cases C12 now reads "refuse every other mode, a missing mode, and every other form" and names no form. O13 names only `env`, `uv run`, and stacked short flags. contracts/cli.md says "A read is `wfctl config review`, with at most a group, `--show-origin` or `-o`, and `--help`. Every other form is a write", and no obligation states that rule.
- Why it matters: a guard that only looks for `-m`, `-a`, and `-c` can pass C12 and miss `--unset`, `-u`, `-l` alone, `--rounds`, `--model=sonnet`, `-msonnet`, or a write chained after `&&`.
- Response: state the read list as an obligation, and give C12 a table with every write flag in its long, short, `=`, and attached forms, plus chained, piped, and `bash -c` forms.

### TR-008 · MAJOR · open

- About: O13, O14, O16, C12
- Evidence: test-plan.md § Obligations puts O13, O14, and O16 at `unit`, and § Cases C12 is a "guard decision". plan.md "How the guard sees a write" says the hook imports the check only for certain terms and returns early for a command with no `/`, so it needs a new term, run before that exit. It now also needs the pair `.git` and `wfctl`, for the folder writes C15 lists.
- Why it matters: the decision function can pass while the hook never calls it, and then a plain write or a folder write runs with no prompt.
- Response: add an integration case that feeds the hook a plain write, with no `/`, from a main checkout and a linked worktree, and asserts `ask`, refusal, and pass. Feed it one of C15's folder writes too.

### TR-009 · MAJOR · fixed

- About: `Escalations` E1 and E3, O21
- Evidence: the earlier test-plan.md had no obligation for the refusals of `-b` on a detached HEAD, `-a` alone, and `-u` with `-m` or `-c`.
- Why it matters: any of the three could ship as a write.
- Response: fixed by O32 and C31.

### TR-010 · MAJOR · open

- About: O6, O8, O20, O21, O22, C6, C8, C19, C20
- Evidence: test-plan.md § Cases asserts an unchanged file in C21, C25, and C31, and O30 covers C29. C6, C8, C19, and C20 don't. contracts/cli.md says every refusal "exits 1, writes nothing, and names the fix".
- Why it matters: a command that writes first and refuses after passes those four cases.
- Response: have every refusal case assert exit 1, an unchanged or absent file, and the fix in the message.

### TR-011 · MAJOR · open

- About: O1, O2, C1, C3
- Evidence: test-plan.md § Obligations O2 is `unit`, and C3 is a decision table. No case runs `wfctl config review --show-origin` or `-o`, or reads one group. FR-001, FR-002, and contracts/cli.md "Read output" state the command and its lines, including `model not set`.
- Why it matters: the flag could be unwired, or `config review code` could be treated as a write, with C3 and C1 passing.
- Response: add an integration case for `--show-origin` in both forms and for a one-group read.

### TR-012 · MAJOR · open

- About: O5, C3, C5
- Evidence: test-plan.md § Cases C3 is a "decision table over branch, clone, and committed values", with no mixed fields named. data-model.md "Applying it" step 2 says "For each agent and each field, take the branch value, then the clone value, then `wfctl.json`".
- Why it matters: code that replaces the whole clone entry with the branch entry drops a clone model when the branch sets only a count.
- Response: add a row with a clone model and a branch count on the same group and agent, and one with two agents overridden at different scopes.

### TR-013 · MAJOR · open

- About: O7, C7
- Evidence: test-plan.md § Cases C7 is "unset by group, by scope, and with no group". research.md R7 also says "With `-a`, that agent's only".
- Why it matters: code that ignores `-a` removes the whole group's override and passes C7.
- Response: add `--unset -a` to C7, asserting the other agent's override and the other scope stay.

### TR-014 · MAJOR · open

- About: O22, C20
- Evidence: test-plan.md § Obligations O22 covers only that a group "can't reach zero reviewers or pass the count limit". spec.md edge 3 also says "`-c 0` drops one agent from a group only when another agent remains".
- Why it matters: code that refuses every `-c 0` passes, and the maintainer can't drop one agent from a mixed group.
- Response: add the success case on a mixed group, asserting the remaining ids are numbered again.

### TR-015 · MAJOR · open

- About: O3, O23, C4, C21, C25, P5
- Evidence: test-plan.md § Cases C25 and C21 only refuse an added agent. No case adds one successfully with `-a` and `-c`. data-model.md "Applying it" step 3 appends it, and its command comes from the trunk, not the branch.
- Why it matters: code could refuse every new agent, or accept one because the branch's `wfctl.json` declares a command, and pass.
- Response: add a case that adds `codex` to a Claude group and asserts `review start` lists it with the trunk's command, and one where only the branch declares a command and the write is refused.

### TR-016 · MAJOR · open

- About: O24, C22
- Evidence: test-plan.md § Obligations O24 says an unreadable file "stops `review start`". research.md R8 says every command that needs the panel stops and prints the file's path, "That includes `--unset`". data-model.md also makes a `version` other than 1 and an unknown key unreadable, and C22 lists neither.
- Why it matters: `config review` or `review groups` could show the committed panel as if no override existed, and a write could overwrite a file it couldn't read.
- Response: run C22's files through `config review`, `review groups`, a write, and `--unset`, and add the version and unknown key files.

### TR-017 · MAJOR · open

- About: O9, C9, P4
- Evidence: test-plan.md § Obligations O9 names three commands. The design record's Decision also has `relay` call the apply function, and plan.md "Order of work" step 3 says the same.
- Why it matters: no case shows that `relay` accepts the report of a reviewer an override added.
- Response: add a `relay` for an override-added reviewer id to C9.

### TR-018 · MINOR · open

- About: O15, C14
- Evidence: test-plan.md § Cases C14 is "reads and quoted mentions pass the guard". research.md R6 lets a read-only command that names the override file pass.
- Why it matters: a guard that refuses `cat .git/wfctl/config.json` passes every case.
- Response: add that near-miss to C14.

### TR-019 · MINOR · open

- About: O1, C2
- Evidence: test-plan.md § Cases C2 is "a read leaves the override file absent". The issue asks that "A read-only invocation makes no changes", which also covers an existing file.
- Why it matters: a read that rewrites an existing file passes.
- Response: run C2 once with an override present and compare the file's bytes.

### TR-020 · MINOR · open

- About: `Completion criteria`
- Evidence: test-plan.md § Completion criteria names the cases, walkthroughs, E1, and E2. It leaves out E3 and spec.md "Validation Strategy", such as `wfctl verify`, `wfctl doctor`, and the release note.
- Why it matters: the criteria can read as met with E3 open and a check not run.
- Response: add E3 and the validation steps.

### TR-021 · MINOR · open

- About: O26, C23
- Evidence: test-plan.md § Cases C23 names "tests/test_review_cli.py, existing tests run unchanged", a file and not a test.
- Why it matters: a later reader can't tell which test shows that output without an override is unchanged.
- Response: name the test, such as `tests/test_review_cli.py::test_start_prints_the_run_the_reports_path_and_one_line_per_reviewer`.

### TR-022 · MINOR · open

- About: O27, C24
- Evidence: test-plan.md § Cases C24 offers "the configured group names". contracts/cli.md says Tab completes from `wfctl.json` "and the default groups".
- Why it matters: completion could omit `security` and `code` in a repository with no `review` key.
- Response: add that repository to C24.

### TR-023 · MINOR · open

- About: O18, C17
- Evidence: test-plan.md § Obligations O18 says `--help` lists "refused settings". FR-015 says "which settings are refused and why".
- Why it matters: help that names a refused flag with no reason passes.
- Response: have C17 assert the reason, the trunk setting that controls each.

### TR-024 · BLOCKER · fixed

- About: O10, C10
- Evidence: test-plan.md § Cases C10 is "warning and requested model in output and run record", which exercises a model override. contracts/cli.md § `wfctl review start` also states lines for a changed count ("1 claude reviewer instead of 3 (branch override)"), a dropped agent, and an added agent, each with its scope and removal command. FR-010 and SC-003 require the line for every run that used an override, and local-review-overrides names it as what limits the damage.
- Why it matters: code that warns only when a model is requested passes every case, and a lowered reviewer count runs with no `⚠` line and nothing in the run record.
- Response: fixed by O33 and C32, which start a review under a lowered count, a dropped agent, and an added agent, and check the line and the run record for each. TR-029 covers the branch scope form of the line.

### TR-025 · BLOCKER · fixed

- About: O3, O4, C4, C5
- Evidence: test-plan.md § Obligations and § Cases assert no write output. contracts/cli.md says "A write is checked against the panel on the current branch. If a branch override hides a value written for the clone, the output says so", and "Write output" gives the `✓` line and its `undo:` command.
- Why it matters: a clone write can report that every worktree uses the new model while the current branch keeps the old one, and every case passes.
- Response: fixed by O34 and C33, which check the write output for a clone write, a branch write, and a clone write hidden by a branch override.

### TR-026 · MAJOR · open

- About: O32, C31
- Evidence: test-plan.md § Cases C31 refuses "`-a` alone". contracts/cli.md says "A write that changes nothing, such as `-l` alone, is refused."
- Why it matters: code that refuses only `-a` alone passes, and `-l` or `-b` alone could write an empty entry or report success.
- Response: add `-l` alone and `-b` alone to C31, with the file unchanged.

### TR-027 · MAJOR · open

- About: O12, C11
- Evidence: test-plan.md § Obligations O12 and C11 run a Sonnet review only. plan.md "The panel skill" says "If the host can't set a model, such as a Bob Shell or Codex coordinator, the skill tells the user before the review runs."
- Why it matters: the skill could omit that step, and a user would believe reviewers ran on the requested model.
- Response: add the statement to an obligation, with a walkthrough step that follows the skill under a coordinator that can't set a model.

### TR-028 · MINOR · open

- About: `Escalations` E2, O27
- Evidence: test-plan.md § Escalations E2 says the spec drops completion, "Held: not built". § Obligations O27 and C24 plan it, and § Open clarifications records the answer.
- Why it matters: a reader of `Escalations` could leave FR-017 out.
- Response: remove E2 from `Escalations`, or mark it answered there.

### TR-029 · MAJOR · open

- About: O10, O33, C10, C32
- Evidence: test-plan.md § Obligations O33 says the start "prints its `⚠` line with the removal command", and § Cases C32 and C10 name no scope. contracts/cli.md § `wfctl review start` gives a branch override its own line, "(branch override). Remove it with `wfctl config review code --unset -b`".
- Why it matters: code that always prints "(clone override)" and `--unset` with no `-b` can pass every case. A user who runs that command would remove the clone override and leave the branch override in place.
- Response: run one of C32's rows at branch scope, and assert the "(branch override)" text and the `--unset -b` command.

## Disagreements

1. TR-006 asked for the maintainer's answer. spec.md records that the agent decided edge 13 under auto-approve, for the maintainer to check at the PR. The finding is `fixed` because a source now states the outcome. The same applies to edge 14, and neither has an `Escalations` entry as E1 and E3 do.
