# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 0c320b8978bb8087adff25daf057fb44b1eb8abc | technical strategy |
| spec.md | 1f15fd45aa4c23aa6819616906b47b85ca48c0e1 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | a0808f753426d8b76c082aa1af1ae8abe8df88a4 | design-record index |
| docs/architecture/local-review-overrides.md | 55db1f5116947c55bfc0c55d68e5572d970a031e | architecture record |
| docs/architecture/reviewer-model-requested-and-observed.md | c4d55efa075b9c0c2fc6d651e3709f629f39c07b | architecture record |
| docs/architecture/design/1154-override-applied-once.md | 3c7b02108202c4f40661e01de2f2687f7b2fecdb | design record |
| docs/architecture/agent-facts-stay-per-context.md | 58d81f68e00a8bc29d8b2edabb4eb9c85a2caf7c | architecture record |
| research.md | 86fc0fdbefbb6fe50b4bf6742a86943ce675546e | planning evidence |
| data-model.md | 3dc562013336d688c275ecaff67dbc92b9ba7006 | planning evidence |
| contracts/cli.md | 0197532c22014cf31554c7436bd9527dc755a693 | command contract |
| quickstart.md | 65debdc0cc5afa3bbc30f2eb27b457d9a1cc47a7 | walkthroughs |
| test-plan.md | 751547a2ce0c6564166d95d14a93fe3cbcfe6fa4 | test plan |
| testing-review.md | 4250404d67811c5098f2095fdcd8f11926a42cba | testing review |
| plan-review.plan.md | b047a0ffa9700f82b326c4479317d76aa9967738 | base of this re-review |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification
- Conditional lenses: security and reliability applied, since the feature lets a
  user lower a review panel and adds a guard check on that write
- Changed since the earlier report: `plan.md`, which gained `§ How the guard
  sees a write` and `§ The panel skill`, and `spec.md`, `research.md`,
  `data-model.md`, `contracts/cli.md`, `test-plan.md`, and `testing-review.md`.
  Each was read in full, and the whole of `plan.md` was reviewed against them
- Existing code inspected: `wfctl/guard/_hook.py`, `wfctl/_review_gate.py`
  (`refusal`, `read`, `_prompt_will_ask`), `wfctl/_review.py` (`start`),
  `wfctl/cli.py` (the review commands, `relay`, `_refuse_unprotected`),
  `wfctl/_review_config.py`, `wfctl/evidence/_prompted.py`, and
  `.github/scripts/check_imports.baseline`
- Testing review: `testing-review.md` ran again. Its open `TR` findings are
  carried at the priority it gave them, and the four new ones without an earlier
  entry are PR-031 to PR-034. TR-028 is the same gap as PR-030, so it stays
  under that ID
- Reviewers: the lenses above, run in sequence by one agent in a fresh context

## Summary

BLOCKER: 2
MAJOR: 13
MINOR: 7

13 earlier findings are fixed: PR-001 to PR-006, PR-009, and PR-024 to PR-029.
The main open themes are:

1. No test case shows the warning for a count, dropped agent, or added agent
   override (PR-031).
2. No test case asserts what a write prints, including the line for a value a
   branch override hides (PR-032).
3. The term the plan adds to the guard misses a write to the override folder
   that doesn't name the file (PR-035).

## Findings

### PR-001: TR-001, no case for a stored override that later gives 0 or more than 20 reviewers

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases C27`
- Finding: The earlier test plan checked counts with no stage named.
- Why it matters: A later change to `wfctl.json` can leave a group with no
  reviewers.
- Suggested response: Fixed by C27.
- Corroborated by: testing review

### PR-002: TR-002, no case removes a stale override

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations O24` and `§ Cases C28`
- Finding: The earlier test plan never ran the named removal command.
- Why it matters: A stale override would have no command that removes it.
- Suggested response: Fixed by C28.
- Corroborated by: testing review

### PR-003: TR-003, no case refuses a write under Claude Code without the guard hook

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations O30` and `§ Cases C29`
- Finding: The earlier test plan had no case for the missing hook.
- Why it matters: Without the hook nothing asks the user.
- Suggested response: Fixed by O30 and C29.
- Corroborated by: testing review

### PR-004: TR-004, C15 misses a quoted path and other spellings of a file write

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Cases C15`
- Finding: The earlier C15 listed four writers and no quoted or relative path.
- Why it matters: The override file could be written with no prompt.
- Suggested response: Fixed by the longer C15.
- Corroborated by: testing review

### PR-005: TR-005, C12 refuses two modes where the contract asks

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations O14` and `§ Cases C12`
- Finding: The earlier C12 asked in default mode only.
- Why it matters: A test could require the opposite of what the contract states.
- Suggested response: Fixed by O14 and C12.
- Corroborated by: testing review

### PR-006: TR-006, no source says what a model-only override does when the group lacks the agent

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md § Edge Cases` 13
  - `test-plan.md § Obligations O31` and `§ Cases C30`
- Finding: No source stated the outcome.
- Why it matters: Code that skips the entry runs the committed panel while an
  override is set.
- Suggested response: Fixed by edge case 13, which the maintainer has yet to
  check at the PR.
- Corroborated by: testing review

### PR-007: TR-007, the guard cases name no write spellings or chained forms

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases C12`: "every other form", with no form named
  - `test-plan.md § Obligations O13` names `env`, `uv run`, and stacked short
    flags only
  - `contracts/cli.md`, under the option table, states the read forms, and no
    obligation does
- Finding: A guard that only looks for `-m`, `-a`, and `-c` passes C12.
- Why it matters: `--unset`, `-u`, `-l` alone, `--rounds`, `--model=sonnet`,
  `-msonnet`, or a chained write could run with no prompt.
- Suggested response: State the read list as an obligation, and give C12 a table
  of every write flag in each form, plus chained, piped, and `bash -c` forms.
- Corroborated by: testing review

### PR-008: TR-008, the guard is tested at unit level only

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Obligations` puts O13, O14, and O16 at `unit`
  - `plan.md § How the guard sees a write` needs a new term and a check ahead of
    the `/` exit
- Finding: A decision function can pass while the hook never calls it.
- Why it matters: A plain write would run with no prompt.
- Suggested response: Feed the hook a plain write from a main checkout and a
  linked worktree, and assert ask, refusal, and pass.
- Corroborated by: testing review

### PR-009: TR-009, three refusals in the contract have no obligation

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md § Obligations O32` and `§ Cases C31`
- Finding: The earlier test plan had no obligation for the three refusals.
- Why it matters: Any of the three could ship as a write.
- Suggested response: Fixed by O32 and C31.
- Corroborated by: testing review

### PR-010: TR-010, four refusal cases don't assert that nothing was written

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases C6, C8, C19, C20`
  - `contracts/cli.md § Refusals` requires it of every refusal
- Finding: A command that writes first and refuses after passes those cases.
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
  - `data-model.md § Applying it`, step 2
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
  - `research.md R7`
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
- Why it matters: A blocked reviewer's report might not be saved.
- Suggested response: Add that `relay` to C9.
- Corroborated by: testing review

### PR-018: TR-018, C14 lacks a read of the override file

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases C14`
  - `research.md R6`
- Finding: A guard that refuses `cat .git/wfctl/config.json` passes every case.
- Why it matters: A harmless read would be blocked.
- Suggested response: Add that near miss to C14.
- Corroborated by: testing review

### PR-019: TR-019, C2 doesn't check an existing file

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases C2`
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
  - `test-plan.md § Cases C23`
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
  - `contracts/cli.md`: Tab completes from `wfctl.json` and the default groups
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
  - `spec.md § FR-015`
- Finding: Help that names a refused flag with no reason passes.
- Why it matters: FR-015 would be half met.
- Suggested response: Assert the trunk setting that controls each.
- Corroborated by: testing review

### PR-024: The record and the contract disagree on which commands are writes

- Priority: BLOCKER
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `contracts/cli.md`, under the option table: the read forms are listed, and
    every other form is a write for the command and the guard
  - `local-review-overrides § Consequences`
- Finding: The earlier contract listed the writes and treated the rest as reads.
- Why it matters: A write the guard didn't parse would pass with no prompt.
- Suggested response: Fixed by the revised contract.
- Corroborated by: testing review

### PR-025: The plan doesn't say how a `config review` command reaches the guard check

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md § How the guard sees a write`: names the new term, places the check
    ahead of the `/` exit, and says `_hook.py` returns `ask`
- Finding: The earlier plan mentioned neither early exit nor the ask path.
- Why it matters: A plain write would get no prompt.
- Suggested response: Fixed by the new section. The term it names has its own
  gap, in PR-035.
- Corroborated by: single reviewer

### PR-026: A write from an agent wfctl can't detect happens with no prompt

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md § Edge Cases` 14
  - `research.md R5` and `contracts/cli.md § Refusals` 11
- Finding: A Copilot shell looked like a plain terminal to the command.
- Why it matters: An agent could lower its own panel.
- Suggested response: Fixed by requiring a terminal for any shell outside Claude
  Code.
- Corroborated by: single reviewer

### PR-027: A clone write can be shadowed by a branch override without saying so

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/cli.md`, under the option table: a write is checked against the
    current branch's panel, and the output names a value the branch hides
- Finding: No artifact said what a shadowed clone write prints.
- Why it matters: The user could believe a setting was active.
- Suggested response: Fixed by the contract. The test side is PR-032.
- Corroborated by: single reviewer

### PR-028: The warning line for a count override isn't defined

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/cli.md § wfctl review start`: lines for a count, a dropped agent,
    and an added agent
- Finding: The earlier contract showed the model line only.
- Why it matters: A lowered count weakens a review.
- Suggested response: Fixed by the contract. The test side is PR-031.
- Corroborated by: single reviewer

### PR-029: A coordinator that can't name a model has no stated behavior

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md § The panel skill`
- Finding: No artifact said what a Bob Shell or Codex coordinator does.
- Why it matters: The run record could name a model the reviewer didn't run on.
- Suggested response: Fixed by the new section. The test side is PR-034.
- Corroborated by: single reviewer

### PR-030: TR-028, the test plan still says shell completion isn't built

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Escalations` E2: "Held: not built"
  - `test-plan.md § Obligations O27` and `§ Open clarifications` plan it
- Finding: The same document both plans completion and holds it as not built.
- Why it matters: A reader of `Escalations` could leave FR-017 out.
- Suggested response: Remove E2 from `Escalations`, or mark it answered there.
- Corroborated by: testing review

### PR-031: TR-024, no case shows the warning for a count, dropped agent, or added agent override

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Obligations O10` and `§ Cases C10`, which exercise a model
    override
  - `contracts/cli.md § wfctl review start`
  - `spec.md § FR-010, SC-003`
  - `local-review-overrides § Threat model`, under `Accepts`
- Finding: Code that warns only when a model is requested passes every case.
- Why it matters: A lowered reviewer count runs with no `⚠` line and nothing in
  the run record.
- Suggested response: Add a table to C10 with a count, a dropped agent, an added
  agent, and two overrides at once, asserting each exact line, its `-b` form,
  and the run record's `overrides`.
- Corroborated by: testing review

### PR-032: TR-025, no case asserts the write output, including the line for a hidden value

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Obligations O3, O4` and `§ Cases C4, C5`
  - `contracts/cli.md § Write output`, and the hidden value line above
    `§ Read output`
- Finding: No obligation or case asserts what a write prints.
- Why it matters: A clone write can report that every worktree uses the new
  model while the current branch keeps the old one.
- Suggested response: Add an obligation for the write output, with a case that
  writes a clone model under a branch override, and one that runs the printed
  undo command.
- Corroborated by: testing review

### PR-033: TR-026, no case refuses `-l` or `-b` alone

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Cases C31` refuses "`-a` alone"
  - `contracts/cli.md`: a write that changes nothing, such as `-l` alone, is
    refused
- Finding: Code that refuses only `-a` alone passes.
- Why it matters: `-l` or `-b` alone could write an empty entry or report
  success.
- Suggested response: Add both to C31, with the file unchanged.
- Corroborated by: testing review

### PR-034: TR-027, no case covers a coordinator that can't set a reviewer's model

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md § Obligations O12` and `§ Cases C11` run a Sonnet review only
  - `plan.md § The panel skill`
- Finding: The skill could omit the step that tells the user.
- Why it matters: A user would believe reviewers ran on the requested model.
- Suggested response: Add the statement to an obligation, with a walkthrough step
  under a coordinator that can't set a model.
- Corroborated by: testing review

### PR-035: The guard's new term misses a write to the override folder

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md § How the guard sees a write`: the new term needs `config`, and
    also `review` or `wfctl`
  - `research.md R6` and `contracts/cli.md § Worktree guard`: refuse a shell
    write naming `.git/wfctl` or `wfctl/config.json`
  - `wfctl/guard/_hook.py § worktree_guard`: no term in the current list matches
    `.git/wfctl`
- Finding: `rm -rf .git/wfctl`, `mv .git/wfctl /tmp/x`, and
  `cp -r /tmp/seed/. .git/wfctl/` hold no `config`, so the hook never imports
  the check. The last one can write `config.json` without naming it.
- Why it matters: An agent can remove or replace the override file, although
  `research.md R6` says the command is refused. The record's must-catch T1,
  which names the file, is still caught.
- Suggested response: Have the term also match a command that holds `.git` and
  `wfctl`, and add `rm -rf .git/wfctl` and a directory copy to C15.
- Corroborated by: single reviewer

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001, FR-002 | plan.md § Order of work 2; contracts/cli.md § Read output | PR-011 |
| FR-003, FR-004 | plan.md § Summary; data-model.md | PR-032 |
| FR-005 | data-model.md § Applying it | PR-012 |
| FR-006, FR-007 | contracts/cli.md § Refusals; research.md R7 | PR-013 |
| FR-008 | contracts/cli.md § Refusals | covered |
| FR-009 | research.md R1; plan.md § Order of work 3 | PR-017 |
| FR-010 | data-model.md § Run record; contracts/cli.md § wfctl review start | PR-031 |
| FR-011 | plan.md § The panel skill | PR-034 |
| FR-012 | plan.md § How the guard sees a write; research.md R4, R5 | PR-007, PR-008 |
| FR-013 | research.md R6; plan.md § How the guard sees a write | PR-035 |
| FR-014 | 1154-override-applied-once § Decision | covered |
| FR-015, FR-016 | plan.md § Project Structure, `docs/reference.md` | PR-023 |
| FR-017 | plan.md § Order of work 5 | PR-022, PR-030 |
| SC-001, SC-002 | quickstart.md § Scopes | covered |
| SC-003 | data-model.md § Run record | PR-031 |
| SC-004 | contracts/cli.md § wfctl review start | PR-021 |

## Assumptions challenged

- Claude Code takes a model name when it starts a helper. It holds for the names
  in `research.md R3`.
- A hook can ask for one command. It holds: `_hook.py` already returns `ask` for
  spec root git commands, and `_host_wont_ask` names the modes.
- `review check` reads the roster from the run record, so a later override
  doesn't change an earlier run. It holds.
- The new module stays inside one context. It holds:
  `check_imports.baseline` places `_review.py`, `_review_config.py`, and
  `_review_gate.py` in `evidence`.
- `plan.md § Technical Context` says a guarded command that isn't about
  `config review` imports nothing new. The new term also matches commands such
  as `uv run wfctl check config`, so it holds only approximately. The cost is
  one import, and no finding is filed.

## Reviewer disagreement

- PR-017 is carried at the testing review's priority. Its consequence is
  narrower in the source than written there: `_review.relay` matches a reviewer
  id against the run record, so a `relay` that reads the committed panel still
  finds an added reviewer in an existing group. The missing case stays a gap.
- The testing review marks PR-006's source gap closed because `spec.md` now
  states the outcome. It notes that the agent decided edge cases 13 and 14 under
  auto-approve, and that neither has an `Escalations` entry.

## Strengths worth preserving

- `1154-override-applied-once` puts the override in one function and keeps the
  guard and CI out of it, so the required groups can't change.
- `plan.md § Order of work` ships the guard in the same change as the writes.
- `research.md R2` keeps the `model` field in `run.json` and adds
  `requested_model`, so run records on disk still read.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
