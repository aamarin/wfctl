# Plan Review Report

Review state: completed
Review type: full

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | b047a0ffa9700f82b326c4479317d76aa9967738 | technical strategy |
| spec.md | bbfdd9924de02ed22f12ee7556a28b5fe5bce99b | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | a0808f753426d8b76c082aa1af1ae8abe8df88a4 | design-record index |
| docs/architecture/local-review-overrides.md | 55db1f5116947c55bfc0c55d68e5572d970a031e | architecture record |
| docs/architecture/reviewer-model-requested-and-observed.md | c4d55efa075b9c0c2fc6d651e3709f629f39c07b | architecture record |
| docs/architecture/design/1154-override-applied-once.md | 3c7b02108202c4f40661e01de2f2687f7b2fecdb | design record |
| docs/architecture/agent-facts-stay-per-context.md | 58d81f68e00a8bc29d8b2edabb4eb9c85a2caf7c | architecture record |
| research.md | 5cef67da3ff1fcba2d0ebb1e5e4835b1ed401f34 | planning evidence |
| data-model.md | 68503c375e68e423a61c9c8a9902963a95374879 | planning evidence |
| contracts/cli.md | 02a6ec5f96f6fc252d9d8b6e8724902790560eec | command contract |
| quickstart.md | 65debdc0cc5afa3bbc30f2eb27b457d9a1cc47a7 | walkthroughs |
| test-plan.md | 4e1522d1bd626307728caf9a9b8a8d5f98655108 | test plan |
| testing-review.md | d923d9461c458420b1bdeb75fb8db3cf7d4e95fb | testing review |

## Review scope

- Full review: there's no earlier report
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification
- Conditional lenses: security and reliability applied, since the feature lets a
  user lower a review panel and adds a guard check on that write
- Design records: 1 listed in `design.md`,
  `docs/architecture/design/1154-override-applied-once.md`. The two
  architecture records `design.md` lists were read too, and
  `agent-facts-stay-per-context` because `research.md` R3 relies on it
- Existing code inspected: `wfctl/cli.py` (review commands, `relay`,
  `_review_groups_or_exit`, `_refuse_unprotected`), `wfctl/_review_config.py`,
  `wfctl/_review.py` (`start`, `relay`), `wfctl/_review_gate.py`,
  `wfctl/guard/_hook.py`, `wfctl/evidence/_prompted.py`, and the dispatch step
  of the `fanning-out-code-review` skill
- Testing review: `testing-review.md` ran first, and its 23 open `TR` findings
  are carried as PR-001 to PR-023 at the priority it gave them
- Reviewers: the lenses above, run in sequence by one agent in a fresh context

## Summary

BLOCKER: 7
MAJOR: 13
MINOR: 10

Of these, PR-001 to PR-023 come from the testing review, and PR-024 to PR-029
come from this review. The main open themes are:

1. The test plan lets several guard and refusal behaviors ship untested.
2. The accepted record and the command contract define a guarded write in
   opposite ways (PR-024).
3. The plan leaves two paths where a write could happen with no prompt
   (PR-025, PR-026).

## Findings

### PR-001: TR-001, no case for a stored override that later gives 0 or more than 20 reviewers

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Obligations O22` and `§ Cases C20` name no stage for the
    count check
  - `data-model.md § Applying it`, step 6, checks the total when the override is
    applied
- Finding: Code that checks counts only on a write passes C20.
- Why it matters: A later change to `wfctl.json` can leave a group with no
  reviewers, and that run has nothing to wait for.
- Suggested response: Add a case where a stored override gives 0, and then 21,
  reviewers, and `review start` stops with no run written.
- Corroborated by: testing review

### PR-002: TR-002, no case removes a stale override

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Obligations O24` covers only that `review start` stops
  - `spec.md § Edge Cases` 8 and `contracts/cli.md § Refusals` also require the
    named command and an `--unset` that takes the missing group
- Finding: Code that applies the unknown-group refusal to `--unset` passes every
  planned case.
- Why it matters: A stale override would have no command that removes it.
- Suggested response: Assert the named command, run it, and assert that the
  entry is gone and `review start` works.
- Corroborated by: testing review

### PR-003: TR-003, no case refuses a write under Claude Code without the guard hook

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases C13` covers Codex and Bob Shell only
  - `contracts/cli.md § Refusals` 11 and `research.md R5` also name a missing
    guard hook
- Finding: No obligation or case covers the missing hook.
- Why it matters: Without the hook nothing asks the user, and every planned case
  would still pass.
- Suggested response: Add the missing-hook case, plus one where a plain terminal
  writes.
- Corroborated by: testing review

### PR-004: TR-004, C15 misses a quoted path and other spellings of a file write

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases C15` lists a redirect, `tee`, `cp`, and `rm`
  - `research.md R6` matches unquoted text, and `local-review-overrides` T1
    requires a shell write to stay caught
- Finding: `echo {} > ".git/wfctl/config.json"` can pass code that follows R6
  literally while C15 passes.
- Why it matters: The override file could be written with no prompt.
- Suggested response: Add quoted targets, an absolute path from a linked
  worktree, `cd .git && ... > wfctl/config.json`, and `sed -i` or `mv`.
- Corroborated by: testing review

### PR-005: TR-005, C12 refuses two modes where the contract asks

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases C12` and `§ Obligations O14` ask in default mode only
  - `contracts/cli.md § Worktree guard` and `research.md R4` also ask in
    accept-edits and plan mode
- Finding: A test written from C12 can require the opposite of what the sources
  state.
- Why it matters: The implementation and its test would disagree with the
  contract.
- Suggested response: Ask in all three modes, and refuse in every other mode and
  when the mode is missing.
- Corroborated by: testing review

### PR-006: TR-006, no source says what a model-only override does when the group lacks the agent

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Escalations` has no entry and no obligation states it
  - `data-model.md § Applying it`, step 3, needs a count to append an agent, and
    step 6 doesn't list a missing count as a problem
- Finding: A clone model override is valid on one branch and has no count on a
  branch whose group lacks that agent.
- Why it matters: Code that skips the entry runs the committed panel while an
  override is set, and no case would fail.
- Suggested response: The maintainer decides whether `review start` stops or
  skips. Then add the obligation and case.
- Corroborated by: testing review

### PR-007: TR-007, the guard cases miss most write spellings and chained forms

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Obligations O13` names a few spellings
  - `local-review-overrides § Consequences` and `contracts/cli.md § Worktree
    guard` cover every write
- Finding: A guard that only looks for `-m`, `-a`, and `-c` passes C12.
- Why it matters: `--unset`, `--rounds`, `--model=sonnet`, `-msonnet`, or a
  chained write could run with no prompt.
- Suggested response: Give C12 a table of every write flag in each form, plus
  chained, piped, and `bash -c` forms.
- Corroborated by: testing review

### PR-008: TR-008, the guard is tested at unit level only

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Obligations` puts O13, O14, and O16 at `unit`
  - `plan.md § Project Structure` splits detection and the ask across two files
- Finding: A decision function can pass while the hook never calls it.
- Why it matters: A write would run with no prompt.
- Suggested response: Feed the hook its input from a main checkout and a linked
  worktree, and assert ask, refusal, and pass.
- Corroborated by: testing review

### PR-009: TR-009, three refusals in the contract have no obligation

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Escalations` E1 and E3 say no input covers them
  - `contracts/cli.md § Refusals` 2 and 10 state all three
- Finding: `-b` on a detached HEAD, `-a` alone, and `-u` with `-m` or `-c` could
  ship as writes.
- Why it matters: No planned test would fail.
- Suggested response: Add one obligation and case citing the contract, and close
  E1 and E3.
- Corroborated by: testing review

### PR-010: TR-010, most refusal cases don't assert that nothing was written

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases` asserts an unchanged file only in C21 and C25
  - `contracts/cli.md § Refusals` requires it of every refusal
- Finding: A command that writes first and refuses after passes C6, C8, C19, and
  C20.
- Why it matters: A refused write could still change the panel.
- Suggested response: Assert exit 1, an unchanged or absent file, and the fix in
  the message in every refusal case.
- Corroborated by: testing review

### PR-011: TR-011, no case runs `--show-origin` or a one-group read through the command

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Obligations O2` is `unit`, and C3 is a decision table
  - `spec.md § FR-001, FR-002` and `contracts/cli.md § Read output`
- Finding: The flag could be unwired, or a one-group read treated as a write.
- Why it matters: C1 and C3 would still pass.
- Suggested response: Add an integration case for both flag forms and for a
  one-group read.
- Corroborated by: testing review

### PR-012: TR-012, precedence per field and per agent isn't tested

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases C3` names no mixed fields
  - `data-model.md § Applying it`, step 2, resolves each agent and field
- Finding: Code that replaces the whole clone entry with the branch entry passes.
- Why it matters: A clone model is dropped when the branch sets only a count.
- Suggested response: Add a mixed-field row and a two-agent row.
- Corroborated by: testing review

### PR-013: TR-013, `--unset -a` has no case

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases C7`
  - `research.md R7`: with `-a`, only that agent's override is removed
- Finding: Code that ignores `-a` removes the whole group's override and passes.
- Why it matters: The user loses an override they meant to keep.
- Suggested response: Add `--unset -a` to C7.
- Corroborated by: testing review

### PR-014: TR-014, no case drops one agent from a mixed group with `-c 0`

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Obligations O22`
  - `spec.md § Edge Cases` 3
- Finding: Code that refuses every `-c 0` passes.
- Why it matters: The maintainer couldn't drop one agent from a mixed group.
- Suggested response: Add the success case and assert the ids are numbered again.
- Corroborated by: testing review

### PR-015: TR-015, no case adds an agent with its command from the trunk

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases C21, C25` only refuse an added agent
  - `data-model.md § Applying it`, step 3
- Finding: Code could refuse every new agent, or take a command only the branch
  declares, and pass.
- Why it matters: The branch could pick the command a reviewer runs.
- Suggested response: Add a case that adds `codex` to a Claude group, and one
  where only the branch declares the command and the write is refused.
- Corroborated by: testing review

### PR-016: TR-016, an unreadable file is tested on `review start` only

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Obligations O24` and `§ Cases C22`
  - `research.md R8` and `data-model.md § Override file`
- Finding: A read could show the committed panel, and a write could overwrite a
  file wfctl couldn't read.
- Why it matters: The override would be lost or hidden.
- Suggested response: Run C22's files through every command, and add the wrong
  version and unknown key files.
- Corroborated by: testing review

### PR-017: TR-017, `relay` isn't tested against the overridden panel

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Obligations O9` names three commands
  - `1154-override-applied-once § Decision` and `plan.md § Order of work` 3 name
    `relay` too
- Finding: No case runs `relay` for a reviewer an override added.
- Why it matters: A blocked reviewer's report might not be saved, and the run
  couldn't complete.
- Suggested response: Add that `relay` to C9.
- Corroborated by: testing review

### PR-018: TR-018, C14 lacks a read of the override file

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases C14`
  - `research.md R6` lets a read-only command pass
- Finding: A guard that refuses `cat .git/wfctl/config.json` passes every case.
- Why it matters: A harmless read would be blocked.
- Suggested response: Add that near miss to C14.
- Corroborated by: testing review

### PR-019: TR-019, C2 doesn't check an existing file

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases C2` asserts only that the file stays absent
- Finding: A read that rewrites an existing file passes.
- Why it matters: The issue requires a read to change nothing.
- Suggested response: Run C2 once with an override present and compare bytes.
- Corroborated by: testing review

### PR-020: TR-020, completion criteria omit E3 and the validation checks

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Completion criteria`
  - `spec.md § Validation Strategy`
- Finding: E3, `wfctl doctor`, the release note, and the other checks are left
  out.
- Why it matters: The criteria can read as met with a check not run.
- Suggested response: Add them.
- Corroborated by: testing review

### PR-021: TR-021, C23 names a file and not a test

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases C23` names `tests/test_review_cli.py`
- Finding: A reader can't tell which test shows unchanged output.
- Why it matters: SC-004 has no named evidence.
- Suggested response: Name the test that asserts the exact start lines.
- Corroborated by: testing review

### PR-022: TR-022, C24 omits the default groups

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases C24`
  - `contracts/cli.md` completes from `wfctl.json` and the default groups
- Finding: Completion could omit `security` and `code` with no `review` key.
- Why it matters: FR-017 would be half met.
- Suggested response: Add that repository to C24.
- Corroborated by: testing review

### PR-023: TR-023, C17 doesn't assert why a setting is refused

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Obligations O18`
  - `spec.md § FR-015` requires the reason
- Finding: Help that names a refused flag with no reason passes.
- Why it matters: FR-015 would be half met.
- Suggested response: Assert the trunk setting that controls each.
- Corroborated by: testing review

### PR-024: The record and the contract disagree on which commands are writes

- Priority: BLOCKER
- Category: Architecture / Decision Conflict
- Status: open
- Evidence:
  - `local-review-overrides § Consequences`: the guard treats anything other
    than a bare read, `--show-origin`, or `--help` as a write
  - `contracts/cli.md`, under the option table: a command is a write when it has
    `-m`, `-a`, `-c`, `-r`, or `-u`, and anything else is a read
- Finding: The record lists what is a read and treats the rest as a write. The
  contract lists what is a write and treats the rest as a read. They differ on
  an unknown option, a form the parser doesn't split, and a command such as
  `wfctl config review code -l`.
- Why it matters: Under the contract's rule, a write spelled in a way the guard
  doesn't parse passes with no prompt. Under the record's rule, it asks or is
  refused. An implementer has to pick one, and the choice decides whether the
  guard fails open.
- Suggested response: Change the contract to the record's rule, and name the
  read forms exactly, including a group argument and `-o`.
- Corroborated by: testing review, under `§ Disagreements`

### PR-025: The plan doesn't say how a `config review` command reaches the guard check

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `wfctl/guard/_hook.py § worktree_guard` imports `_review_gate` only when the
    command holds one of a fixed list of terms, such as `sign`, `accept`, or
    `arch`, and returns 0 for a command with no `/`
  - `wfctl config review code -m sonnet` holds none of those terms and no `/`
  - `plan.md § Project Structure` says `_review_gate.py` finds the write and
    `_hook.py` asks, and doesn't mention either early exit
- Finding: A new check inside `_review_gate.py` never runs for a plain write
  unless the term list in `_hook.py` grows. The same applies to a file write
  such as `cp x .git/wfctl/config.json`. `_review_gate.refusal` also returns
  only a refusal or nothing, so the ask needs a path the plan doesn't describe.
- Why it matters: Missing either change gives no prompt at all. PR-008 is the
  test side of the same risk.
- Suggested response: State in the plan which terms the fast path adds, matched
  with quotes removed, that the check sits before the `/` exit, and how the ask
  answer gets from the check to the hook's output.
- Corroborated by: single reviewer

### PR-026: A write from an agent wfctl can't detect happens with no prompt

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `spec.md § FR-012`: a write is refused where the host can't ask
  - `research.md R5`: the command refuses under Codex, Bob Shell, and Claude
    Code without the hook, and a plain terminal may write
  - `agent-facts-stay-per-context § Consequences`: Codex and Copilot get no
    worktree guard hook
  - `wfctl/evidence/_prompted.py` has markers for Claude Code, Codex, and Bob
    Shell, and none for Copilot
- Finding: A Copilot shell looks like a plain terminal to the command, and no
  guard runs there, so its write goes through. The plan states no assumption
  about this.
- Why it matters: An agent can lower its own panel on a supported host, against
  FR-012 and the record's rule that each write waits for the user.
- Suggested response: The maintainer either records the limit in the plan and
  the record's `Accepts` list, or requires a terminal for a write when no
  Claude Code guard can ask.
- Corroborated by: single reviewer

### PR-027: A clone write can be shadowed by a branch override without saying so

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `spec.md § FR-005`: branch wins over clone
  - `contracts/cli.md § Write output` says a clone write applies in every
    worktree of the clone
  - `data-model.md § Applying it` doesn't say which view a write is checked
    against
- Finding: With a branch override set, a clone write changes nothing on that
  branch while the output says it applies everywhere. No artifact says whether
  the count refusals use the current branch's panel or the clone's alone.
- Why it matters: The user can believe a setting is active when it isn't.
- Suggested response: Check a write against the current branch's panel, and
  print a line when a branch override hides the value just written.
- Corroborated by: single reviewer

### PR-028: The warning line for a count override isn't defined

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `spec.md § FR-010`: each start that uses an override names it
  - `contracts/cli.md § wfctl review start` shows the model form only
- Finding: No artifact shows the line for a count, a dropped agent, or an added
  one.
- Why it matters: A lowered count is the change that weakens a review, so its
  line is the one the user most needs to read.
- Suggested response: Add the count and dropped-agent lines to the contract.
- Corroborated by: single reviewer

### PR-029: A coordinator that can't name a model has no stated behavior

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `spec.md § FR-011`: each reviewer is started with the requested model
  - `plan.md § Project Structure` changes the skill to start a reviewer on the
    requested model
  - an override written from Claude Code is read by every session in the clone
- Finding: No artifact says what a Bob Shell or Codex coordinator does with
  `model=sonnet` on a `claude` reviewer.
- Why it matters: The run record names a model the reviewer may not run on.
- Suggested response: Have the skill tell the coordinator to say so to the user
  when its host can't set the model.
- Corroborated by: single reviewer

### PR-030: The test plan still says shell completion isn't built

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Escalations` E2: the spec drops completion, and it's not
    built
  - `test-plan.md § Obligations O27` and `§ Open clarifications` plan it, per
    `spec.md § FR-017`
- Finding: The same document both plans completion and holds it as not built.
- Why it matters: A reader of `Escalations` could leave FR-017 out.
- Suggested response: Remove E2 from `Escalations` and from the completion
  criteria.
- Corroborated by: single reviewer

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001, FR-002 | plan.md § Order of work 2; contracts/cli.md § Read output | PR-011 |
| FR-003, FR-004 | plan.md § Summary; data-model.md | PR-027 |
| FR-005 | data-model.md § Applying it | PR-012 |
| FR-006, FR-007 | contracts/cli.md § Refusals; research.md R7 | PR-013 |
| FR-008 | contracts/cli.md § Refusals | covered |
| FR-009 | research.md R1; plan.md § Order of work 3 | PR-017 |
| FR-010 | data-model.md § Run record | PR-028 |
| FR-011 | plan.md § Project Structure, the skill | PR-029 |
| FR-012 | research.md R4, R5 | PR-024, PR-025, PR-026 |
| FR-013 | research.md R6 | PR-004, PR-025 |
| FR-014 | 1154-override-applied-once § Decision | covered |
| FR-015, FR-016 | plan.md § Project Structure, `docs/reference.md` | PR-023 |
| FR-017 | plan.md § Order of work 5 | PR-022, PR-030 |
| SC-001, SC-002 | quickstart.md § Scopes | covered |
| SC-003 | data-model.md § Run record | PR-028 |
| SC-004 | contracts/cli.md § wfctl review start | PR-021 |

## Assumptions challenged

- Claude Code takes a model name when it starts a helper. It holds: the agent
  tool takes `sonnet`, `opus`, `haiku`, and `fable`, the list in `research.md`
  R3.
- A hook can ask for one command. It holds: `_hook.py` already returns `ask`
  for spec root git commands.
- `review check` reads the roster from the run record, so a later override
  doesn't change an earlier run. It holds, and `_review.relay` checks ids
  against the run record too.
- Every host that can't ask is detectable. It doesn't hold (PR-026).

## Reviewer disagreement

- PR-017 is carried at the testing review's priority. Its stated consequence is
  narrower in the source than written there: `_review.relay` matches a
  reviewer id against the run record, not against the current panel, so a
  `relay` that reads the committed panel still finds an added reviewer in an
  existing group. The missing case stays a gap.

## Strengths worth preserving

- `1154-override-applied-once` puts the override in one function and keeps the
  guard and CI out of it, so the required groups can't change.
- `plan.md § Order of work` ships the guard in the same change as the writes.
- `research.md` R2 keeps the `model` field in `run.json` and adds
  `requested_model`, so run records on disk still read.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
