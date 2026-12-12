# Testing review: Local review overrides

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 0841d9935d22eb43ea09df8360f72246d3c32aa4 | test plan |
| design.md | a0808f753426d8b76c082aa1af1ae8abe8df88a4 | design |
| spec.md | bbfdd9924de02ed22f12ee7556a28b5fe5bce99b | requirements |
| docs/architecture/local-review-overrides.md | 55db1f5116947c55bfc0c55d68e5572d970a031e | architecture record |
| docs/architecture/reviewer-model-requested-and-observed.md | c4d55efa075b9c0c2fc6d651e3709f629f39c07b | architecture record |
| docs/architecture/design/1154-override-applied-once.md | 3c7b02108202c4f40661e01de2f2687f7b2fecdb | design record |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| issue #1154 | 2dc47141931b2bbc7ba6ff82a51128259cfda73e | issue |
| plan.md | b047a0ffa9700f82b326c4479317d76aa9967738 | plan |
| research.md | 5cef67da3ff1fcba2d0ebb1e5e4835b1ed401f34 | research |
| data-model.md | 68503c375e68e423a61c9c8a9902963a95374879 | data model |
| quickstart.md | 65debdc0cc5afa3bbc30f2eb27b457d9a1cc47a7 | walkthroughs |
| contracts/cli.md | 02a6ec5f96f6fc252d9d8b6e8724902790560eec | command contract |
| docs/architecture/agent-facts-stay-per-context.md | 58d81f68e00a8bc29d8b2edabb4eb9c85a2caf7c | architecture record |

Every identity matches the plan's `Inputs` table.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: first
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · BLOCKER · open

- About: O22, C20, O24
- Evidence: test-plan.md § Obligations O22 says "A group can't reach zero reviewers or pass the count limit", and § Cases C20 is "counts 0, 1, the limit, and one past it", with no stage named. data-model.md "Applying it" step 6 says "A total of 0, or more than 20, is a problem" when the override is applied.
- Why it matters: code that checks counts only on a write passes C20. A later change to `wfctl.json`, or another branch's panel, can then leave a group with no reviewers, and that run has nothing to wait for.
- Response: add a case where a stored override that was valid when written gives 0, and then 21, reviewers against the current `wfctl.json`, and `review start` stops with no run written.

### TR-002 · BLOCKER · open

- About: O7, O24, C7, C22
- Evidence: test-plan.md § Obligations O24 says a file naming a missing group "stops `review start` with no run written". spec.md edge 8 also says it "names the command that removes it", and contracts/cli.md says "`--unset` accepts a group that only the override file names". No obligation or case in the plan shows either one.
- Why it matters: C21 refuses an unknown group. Code that applies the same check to `--unset` passes every planned case and leaves a stale override that no command can remove.
- Response: extend O24 and C22 to assert the named command, then run that command and assert the stale entry is gone and `review start` works.

### TR-003 · BLOCKER · open

- About: O13, C13
- Evidence: test-plan.md § Cases C13 is "the command refuses a write under Codex and Bob Shell markers". contracts/cli.md refusal 11 and research.md R5 also refuse a write "under Claude Code without the guard hook". No obligation or case covers that.
- Why it matters: without the hook nothing asks the user, so an agent could lower its own panel with no prompt, and every planned case would still pass.
- Response: add a case that removes the guard hook under Claude Code markers and asserts the write is refused and the file is unchanged, plus one where a plain terminal writes.

### TR-004 · BLOCKER · open

- About: O16, C15, P1
- Evidence: test-plan.md § Cases C15 lists "redirect, `tee`, `cp`, and `rm` on the override file". research.md R6 refuses a command "whose unquoted text names `.git/wfctl` or `wfctl/config.json`". local-review-overrides T1 requires the guard to keep catching a shell write to the file.
- Why it matters: `echo {} > ".git/wfctl/config.json"` is an ordinary way to write the command, and code that follows R6 literally lets it through while C15 passes.
- Response: add to C15 a double-quoted and a single-quoted target, an absolute path into the shared `.git` from a linked worktree, `cd .git && ... > wfctl/config.json`, and a writer that isn't in the list, such as `sed -i` or `mv`.

### TR-005 · BLOCKER · open

- About: O14, C12
- Evidence: test-plan.md § Cases C12 is "ask in default mode, refuse the rest", and § Obligations O14 names default mode only. contracts/cli.md "Worktree guard" and research.md R4 say a plain write asks "in default, accept-edits, or plan mode".
- Why it matters: a test written from C12 can require a refusal in accept-edits and plan mode, which is the opposite of what the sources state.
- Response: change O14 and C12 to ask in all three modes, and to refuse in auto, bypass-permissions, don't-ask, and a missing or unknown mode.

### TR-006 · BLOCKER · open

- About: O24, `Escalations`
- Evidence: test-plan.md § Escalations has no entry for this, and no obligation states it. data-model.md "Applying it" step 3 says "Append an agent the group didn't have. It needs a count", and step 6 lists only two problems, the total and a missing group. A clone override that sets only a model is valid on one branch, and on a branch whose `wfctl.json` has no reviewer of that agent in the group there is no count. No source says whether `review start` stops or skips that entry.
- Why it matters: code that skips the entry silently runs the committed panel while an override is set, and no planned case would fail.
- Response: add an `Escalations` entry, and an obligation and case once it's answered.
- Decides: maintainer

### TR-007 · MAJOR · open

- About: O13, O15, C12, C14, P1
- Evidence: test-plan.md § Obligations O13 names "auto mode, behind `env` or `uv run`, with stacked short flags, from Bob Shell, and from Codex". local-review-overrides Consequences says the guard "treats anything other than a bare read, `--show-origin`, or `--help` as a write", and contracts/cli.md refuses "any other write", including one that isn't lone and plain.
- Why it matters: a guard that only looks for `-m`, `-a`, and `-c` passes C12 and misses `--unset`, `-u`, `--rounds`, `--model=sonnet`, `-msonnet`, or a write chained after `&&`.
- Response: state the record's rule as an obligation, and give C12 a table with every write flag in its long, short, `=`, and attached forms, plus chained, piped, and `bash -c` forms.

### TR-008 · MAJOR · open

- About: O13, O14, O16, C12
- Evidence: test-plan.md § Obligations puts O13, O14, and O16 at `unit`, and § Cases C12 is a "guard decision". plan.md puts the detection in `_review_gate.py` and the ask or refusal in `guard/_hook.py`, and SC-002 writes from a main checkout.
- Why it matters: a decision function can pass while the hook never calls it, or returns before it in the main checkout, and then a write runs with no prompt.
- Response: add an integration case that feeds the hook its input from a main checkout and a linked worktree and asserts `ask`, refusal, and pass.

### TR-009 · MAJOR · open

- About: `Escalations` E1 and E3, O21
- Evidence: test-plan.md § Escalations says "No input says" what `-b` does on a detached HEAD, or what `-a` alone and `-u` with `-m` or `-c` do, and "no obligation states it". contracts/cli.md refusals 2 and 10 state all three, and research.md R7 states the `-u` one. The plan lists both files under `Inputs`.
- Why it matters: code could ship any of the three as a write, and no planned test would fail.
- Response: add one obligation and case for the three refusals, citing contracts/cli.md, and record E1 and E3 as closed by it.

### TR-010 · MAJOR · open

- About: O6, O8, O20, O21, O22, C6, C8, C19, C20
- Evidence: test-plan.md § Cases asserts "file unchanged" only in C21 and C25. contracts/cli.md says every refusal "exits 1, writes nothing, and names the fix".
- Why it matters: a command that writes first and refuses after passes C6, C8, C19, and C20.
- Response: have every refusal case assert exit 1, an unchanged or absent file, and the fix in the message.

### TR-011 · MAJOR · open

- About: O1, O2, C1, C3
- Evidence: test-plan.md § Obligations O2 is `unit`, and C3 is a decision table. No case runs `wfctl config review --show-origin` or `-o`, or reads one group with `wfctl config review <group>`. FR-001, FR-002, and contracts/cli.md "Read output" state the command and its lines, including `model not set`.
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
- Evidence: test-plan.md § Cases C25 and C21 only refuse an added agent. No case adds one successfully with `-a` and `-c`. data-model.md "Applying it" step 3 appends it, and review-commands-from-trunk, which plan.md keeps, takes its command from the trunk and not the branch.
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
- Why it matters: if `relay` reads the committed panel, it rejects the report of a reviewer an override added, and the run can't complete.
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
- Response: name the test, such as `tests/test_review_cli.py::test_start_prints_the_run_the_reports_path_and_one_line_per_reviewer`, which asserts the exact start lines.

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

## Disagreements

1. local-review-overrides says the guard treats anything other than a bare read, `--show-origin`, or `--help` as a write. contracts/cli.md says a command is a write when it has `-m`, `-a`, `-c`, `-r`, or `-u`, and "Anything else is a read". The two differ on a command such as `wfctl config review code -l` or one with an unknown option. The record is accepted, so TR-007 follows it.
