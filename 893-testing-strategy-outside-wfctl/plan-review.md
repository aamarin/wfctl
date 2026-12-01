# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | b80503f1ce32eebff76e41c12167ee6522f572fd | technical strategy |
| spec.md | 78b5d8f5d6dbfc5d03e27841ca558334d0ebe485 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | e1663b8ef5b619a0e825a81a57bd21b4cb333eff | design-record index |
| docs/architecture/design/893-testing-strategy-grants-uv-run.md | 3309a751820dd5406a840323162512f55c2ed14a | design record (proposed) |
| research.md | c2a61ebe30e10ac70925d1e550a16b56cf82b885 | planning evidence |
| data-model.md | 4e530ba6b88979e120d02b7c61c41be2d9641c43 | planning evidence |
| contracts/skill-output.md | 2ffac4c5bb79c350d8fc37a3927918323b9dee4b | contract |
| quickstart.md | 0106d2f0af4b86333cb652187a1ccba24b6a3072 | verification plan |
| scans/clarify.md | 4394b0b2401a622f8c9f879b822e63b11f33b48e | clarify scan |
| checklists/requirements.md | da72868f422033c31937ae86ef30b72acfeb5a62 | requirements checklist |
| exceptions/design-method/boundary.md | 7c26c46dae74d4ef698677e4ab9f1604d3c30da7 | boundary answer |
| wfctl/agents/skills/testing-strategy/SKILL.md | 3c40f1710502e2fb81118579a52eaf1aa00e832d | code being changed |
| wfctl/agents/skills/testing-strategy/policy-record-template.md | ba325a98612a031c88d041a8f1d384d6aa8bbd2c | code that must not change |
| wfctl/agents/skills/testing-strategy/references/question-bank.md | 00e95629878019aa3dc32746350586162354af56 | code the plan relies on |
| wfctl/agents/commands/testing-strategy.md | 6d413c92bbd098bd2934398a8e35379e5ca651e9 | code being changed |
| tests/test_testing_strategy_skill.py | f69e8645b98c3cd21f0874fae60ead2f209a4040 | tests being changed |
| .github/workflows/ci.yml | e5c5cc132071b9ee959f8565119245f971e72633 | CI checkout the new test runs under |
| plan-review.plan.md | c81923ed9c8490249026290393013a218acff45b | base of this re-review |

## Review scope

- Re-review: the plan copy's identity (`c81923ed…`) equals the earlier
  report's `plan.md` row
- Changed since the earlier report: `plan.md §Summary` item 1,
  `§Frontmatter and the wrapper` (two new paragraphs, on the `uv run` needle
  and the trust assumption), `§Section 3`, `§Section 4 steps 4 and 5`,
  `§Sections 2 and 8`, `§Section 9`, `§Section 7`, and `§Test mapping`.
  Reviewed together with `§Section 1 step 3`, `§Section 11` and
  `§Section 12`, which name the area-reason list the changed sections read
- Inputs that no longer match the earlier report, each re-read in full and
  the whole of plan.md reviewed against it: `research.md`, `data-model.md`,
  `contracts/skill-output.md`, `quickstart.md`. Every other row matches
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, dependency and feasibility
- Conditional lenses: security and reliability applied, since case 4 widens
  which commands the host runs with no person asked, in a skill that reads
  untrusted repository files and holds `Write` and `Edit`
- Constitution: `.specify/memory/constitution.md` is absent; plan.md takes its
  gates from `AGENTS.md`, and the review checked the plan against those
- Existing code inspected: `SKILL.md` sections 1 to 12,
  `tests/test_testing_strategy_skill.py` (`_GRANTS`, `_unfenced`, `_section`,
  the needle test, the grant test, the section 12 raw slice), every test file
  for another `uv run` needle (none), `wfctl/evidence/_mode.py` and
  `cli.py` for where `auto_approve` comes from, and the pfms checkout
  (`CLAUDE.md`, `.claude/settings.json` allow and ask lists, top-level files)
- Reviewers: the lenses above, run in sequence by one agent

## Summary

BLOCKER: 0
MAJOR: 1
MINOR: 4

No BLOCKER findings identified in this review. All twelve earlier findings
are fixed. The one MAJOR finding is new and predates the edits: the
quickstart's headless run never turns `auto_approve` on, and the skill reads
that key alone to decide it is unattended, so the run as written follows the
attended rules and the case 2 and 3 checks look for output it won't write.
The MINOR findings are about when the new section 2 item prints the records
line, a conflict raised before the "changes no rule" filter, a two-dot diff
against a moving `origin/main`, and a trust rationale that contradicts the
record's own reason for turning down `--project *`.

## Findings

### PR-001: An existing test forbids `uv run` in the skill folder

- Priority: BLOCKER
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `tests/test_testing_strategy_skill.py:263`: the needle `"uv run"` in
    `test_no_shipped_file_names_the_wfctl_repository`
  - `plan.md §Frontmatter and the wrapper (case 4)`, third paragraph: names
    the test, gives #876's reason for the needle, and narrows it to
    `uv run(?! wfctl)` with the other three needles kept
  - `plan.md §Test mapping`: a row for the narrowed needle and its docstring
  - no other test file carries a `uv run` needle
- Finding: The plan now names the test, chooses the narrowing, and says why
  #876's guard still holds for every other `uv run` form. Both planned
  occurrences (`Bash(uv run wfctl …)` and "as `uv run wfctl`") pass the
  narrowed pattern.
- Why it matters: The suite stays green with the guard kept for the case it
  was written for.
- Suggested response: Fixed by `plan.md §Frontmatter and the wrapper` and
  `§Test mapping`.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-002: The records closing line sits behind a gate the first run never passes

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Sections 2 and 8 (case 1)`: a new section 2 item, "on every
    run", prints the records line whatever the repo-wide policy's status;
    section 8 step 2 defers to it when the list isn't empty
  - `data-model.md §Area-reason record list` and
    `contracts/skill-output.md §Records closing line` say the same
- Finding: The line no longer depends on reaching section 8, so the first
  pfms run, with the policy only proposed, has a route to print it.
- Why it matters: FR-002 and SC-002 are now reachable on the run that
  measures them.
- Suggested response: Fixed by `plan.md §Sections 2 and 8`. PR-013 covers
  when in the run the item prints.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-003: "The same question from the bank" doesn't separate the case 2 example

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `plan.md §Section 3 (case 2)`: step 2 splits a compound bank question
    into parts and compares files part by part; the pfms pair is
    `AGENTS.md:294` against `.claude/context/testing.md:167`, with
    `AGENTS.md:363` answering a different part; design.md's example is named
    as written before R2 and superseded by it
  - `plan.md §Section 3`, last paragraph: defines the stricter reading for a
    fact, and adds that sentence to section 9
  - `research.md §R2`, `data-model.md §Conflict`,
    `contracts/skill-output.md §Conflict open decision`, `quickstart.md §5`
    item 3: all now name the same question, citations, and default
- Finding: The unit of conflict, the pfms example, and the default for a
  factual conflict now agree across plan, research, data model, contract,
  and quickstart. design.md still carries the old example, and the plan says
  which one governs.
- Why it matters: The implementer has one definition to write, and the
  rerun one expected outcome to check.
- Suggested response: Fixed by `plan.md §Section 3` and the four artifacts.
  PR-014 covers where the new step sits relative to section 3's filter.
- Corroborated by: requirements and traceability, architecture and boundaries

### PR-004: The case 4 rerun can pass without ever typing `uv run`

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `research.md §R1`: `--output-format stream-json --verbose`; the copy's
    `CLAUDE.md` gets the `uv run wfctl` line; every `wfctl` allow entry is
    stripped from the copy's `.claude/settings.json`; the check asserts a
    `uv run wfctl` Bash call ran and no denial names `wfctl`; unrelated
    denials are listed, not counted
  - `quickstart.md §2` and `§4`: the same edits and checks, after
    `install-skills` so the install can't restore the stripped entries
  - pfms `CLAUDE.md` exists and is auto-loaded, as its own line 3 says
- Finding: The run now learns the `uv run` form before its first `wfctl`
  call, only the skill's grants can pass a `wfctl` command, and the stream
  shows which form ran.
- Why it matters: An empty denial list now means the `uv run` grants were
  exercised.
- Suggested response: Fixed by `research.md §R1` and `quickstart.md §2, §4`.
- Corroborated by: adversarial implementation, dependency and feasibility

### PR-005: The section 7 test can't run in CI, and would fail #891's branch

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `plan.md §Section 7` and `§Test mapping`: no test; the check moves to a
    quickstart `git diff`, and the plan names the departure from the spec's
    Validation Strategy and its reason
  - `research.md §R3`: the decision and the three alternatives turned down
  - `quickstart.md §1`: the diff, and how to read it for section 7
- Finding: FR-014 is now a branch-scoped check with no permanent test, so CI
  and #891 are unaffected.
- Why it matters: The check now holds the constraint where it matters and
  nowhere else.
- Suggested response: Fixed by `plan.md §Section 7`. PR-015 covers the diff's
  base.
- Corroborated by: adversarial implementation, dependency and feasibility

### PR-006: A plain `uv run` grant can run code the agent wrote, the risk the record cites against `--project *`

- Priority: MAJOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `plan.md §Frontmatter and the wrapper`, fourth paragraph: states the
    trust assumption, names wfctl's own repository and vendored sources as
    the exposure, decides to accept it, says why `--frozen` and `--no-sync`
    don't help, and has implementation add the paragraph to the record's
    Consequences for the maintainer at the PR
- Finding: The assumption is now stated and routed to the maintainer with a
  decision, which is what the earlier finding asked for. The rationale given
  for accepting it has its own problem, filed as PR-016.
- Why it matters: The maintainer now sees the residual risk before the
  record is accepted.
- Suggested response: Fixed by `plan.md §Frontmatter and the wrapper`.
- Corroborated by: security and reliability, architecture and boundaries

### PR-007: The pinned strings sit in fences that the test helper strips

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Test mapping`, paragraph after the table: the tests slice a
    section's raw text by heading
  - `contracts/skill-output.md §Records closing line`: says the same
- Finding: The raw-slice approach is named, matching the existing section 12
  accept test.
- Why it matters: The FR-001, FR-004 and FR-010 tests now assert on the
  fenced lines.
- Suggested response: Fixed by `plan.md §Test mapping`.
- Corroborated by: adversarial implementation

### PR-008: Nothing checks that the template's record format stayed the same

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `quickstart.md §1`: `git diff --exit-code origin/main -- …/policy-record-template.md`
  - `plan.md §Test mapping`: the earlier claim that template tests hold it is
    gone, and FR-014's template half is assigned to the quickstart
- Finding: The template is now checked byte for byte against the trunk.
- Why it matters: A drift that #877 and #890 would read is caught.
- Suggested response: Fixed by `quickstart.md §1`. PR-015 covers the diff's
  base.
- Corroborated by: requirements and traceability

### PR-009: Section 4's Exemptions step and section 9's "no rule elsewhere" aren't reconciled with case 3

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Section 4 steps 4 and 5`: step 4 uses step 5's validator
  - `plan.md §Section 9`, last paragraph: one exception lets the drawing name
    the fallback validator while the open decision stands
- Finding: Both contradicting instructions are reconciled.
- Why it matters: FR-010 and FR-011 no longer pull against each other.
- Suggested response: Fixed by `plan.md §Section 4` and `§Section 9`.
- Corroborated by: adversarial implementation

### PR-010: The quickstart checks only the unattended halves of FR-008, FR-010, FR-011, and FR-002

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `quickstart.md §7`: lists the conflict prompt, the attended confirmation,
    the `CODEOWNERS` branch, and the attended records line as manual checks
    in the PR body, with a second-copy rerun offered for `CODEOWNERS`
  - `plan.md §Test mapping`: a test pins that the section 2 item runs on
    every run, which holds FR-002's status half in the file
- Finding: The unexercised paths are named for the maintainer rather than
  claimed covered.
- Why it matters: The PR says what the evidence doesn't show.
- Suggested response: Fixed by `quickstart.md §7`.
- Corroborated by: requirements and traceability

### PR-011: SC-002 has no expected list to check against

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `quickstart.md §3`: the expected records and reasons are written to
    `expected-records.txt` before the run
  - `quickstart.md §5` item 2: one line for each, "and no other"
- Finding: The run is measured against a list written before it.
- Why it matters: A run that lists only some records now fails.
- Suggested response: Fixed by `quickstart.md §3`.
- Corroborated by: adversarial implementation

### PR-012: The pfms-untouched check fails before the run starts

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `quickstart.md §2`: status saved before the copy
  - `quickstart.md §6`: compared after
- Finding: The check now compares before and after.
- Why it matters: Step 6 can only fail on a real change.
- Suggested response: Fixed by `quickstart.md §2` and `§6`.
- Corroborated by: single reviewer

### PR-013: The new section 2 item prints a "closing line" before the run has drafted anything

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `SKILL.md §2`: "Do them in this order", and the new item goes after
    item 1, before drafting (`plan.md §Sections 2 and 8` item 1, and the
    Test mapping row "before the drafting items")
  - `SKILL.md §12`: "End the run with these lines"
  - `spec.md §FR-001` and `contracts/skill-output.md §Records closing line`:
    a closing line, printed "in place of the no-contexts line"
  - `quickstart.md §5` item 2: checks "the closing lines"
  - `plan.md §Section 1 step 3`: still says "Section 8 step 2 reads that
    list", while `data-model.md` says the section 2 item reads it
- Finding: The item says to print the section 12 line, and section 2 runs
  before anything is drafted. Read literally, the line prints at the start of
  the run, and in a headless `-p` run the final result may then carry only
  the accept lines. The plan doesn't say whether the item prints immediately
  or queues the line for the closing lines.
- Why it matters: The SC-002 check in the quickstart reads the closing lines,
  and an implementer who prints at section 2 can fail it with correct
  behavior.
- Suggested response: Say in plan.md that the section 2 item decides the line
  and section 12 prints it with the other closing lines, and update the
  section 1 step 3 sentence to name the reader the plan now uses.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-014: A conflict is raised before section 3's "would change no rule" filter, and the pfms item states a fact

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `plan.md §Section 3`: the new step 2 follows step 1, so it comes before
    `SKILL.md §3` step 3, "If the answer wouldn't change any rule, exemption,
    or relaxation, skip it"
  - `SKILL.md §9`: the item is "the question, stated as the rule it would
    set"
  - `contracts/skill-output.md §Conflict open decision`: the pfms item is
    "The repository has an E2E suite", a fact, while `AGENTS.md:363`
    (uncontested) says nothing gates `e2e/`
- Finding: As ordered, every disagreement becomes an open decision, even one
  whose answer sets no rule. The pfms example looks like one: with nothing
  gating `e2e/`, whether a suite exists changes no rule the policy lists.
  The resulting item is a fact in a list section 9 defines as rules.
- Why it matters: An implementer who keeps step 3's filter first would skip
  the pfms conflict, and quickstart §5 item 3 would then fail on behavior
  the skill's own rules allow.
- Suggested response: Say whether the filter applies to a conflict, and
  either keep the pfms example (saying which rule its answer would change)
  or let section 9's item shape admit a fact.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-015: The FR-014 diffs compare against `origin/main`'s tip, not the branch point

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `quickstart.md §1` and `research.md §R3`: `git diff origin/main -- …SKILL.md`
    and `git diff --exit-code origin/main -- …policy-record-template.md`
  - `plan.md §Constraints`: #891 removes section 7, and #877 and #890 read
    the template, so all three may land on `main` while this branch is open
- Finding: A two-dot diff against `origin/main` shows every change merged to
  `main` since the branch point as if this branch made it. If #891 merges
  first, the section 7 check reports a hunk this branch didn't write.
- Why it matters: The check fails, or is waved through, for reasons unrelated
  to this branch.
- Suggested response: Diff from the merge base, as
  `git diff origin/main...HEAD -- <path>` plus the working tree, or fetch and
  rebase before step 1.
- Corroborated by: adversarial implementation

### PR-016: The trust rationale for plain `uv run` contradicts the record's reason against `--project *`

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `plan.md §Frontmatter and the wrapper`, fourth paragraph: accepts the risk
    because "the agent can already run code it writes through the host's
    other permissions", so "the grant … gives the agent nothing it couldn't
    already do"
  - design record `§Considered`: turns down `--project *` because it "would
    pre-approve running code the agent just wrote"
  - `research.md §R1` and `quickstart.md §4`: the unattended run uses
    `--permission-prompts none` and project settings only, where no other
    Bash permission exists
- Finding: In the unattended run this change targets, the skill's grants are
  the only Bash the host allows, so the claim that the agent can already run
  its own code is false there. If it were true, it would also answer the
  record's objection to `--project *`. Written into Consequences as planned,
  the record gives two reasons that undercut each other.
- Why it matters: The maintainer accepts the record on this reasoning, and the
  exposure, though narrow (wfctl's own repository or a vendored source), is
  real in exactly the unattended case.
- Suggested response: Rest the acceptance on the narrowness of the exposure
  rather than on other permissions, or say why the cwd form differs from
  `--project *` in a way the record's objection doesn't reach.
- Corroborated by: security and reliability, architecture and boundaries

### PR-017: The headless run never turns `auto_approve` on, so the skill runs attended

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `SKILL.md §1` step 1: unattended only when `wfctl status --json` reports
    `auto_approve: true`; missing, or a failed command, means attended
  - `wfctl/evidence/_mode.py`: `auto_approve` is a mode granted in the state
    dir, not inferred from the absence of a person
  - `quickstart.md §2`: makes a fresh git repository with no issue branch, and
    sets no mode
  - `quickstart.md §4`: "The run has no maintainer to answer, so it follows
    the unattended rules"
  - `quickstart.md §5` items 3 and 4: check `## Open decisions`, which only
    unattended rules write for these cases
- Finding: Nothing in the quickstart makes `auto_approve` true in the copy, so
  the skill reads it as false and follows the attended rules: it asks the
  conflict prompt and the validator confirmation and ends the turn there. The
  open decisions the case 2 and 3 checks look for are never written, and
  SC-001's "unattended rerun" never happens. This predates the edits and the
  earlier review missed it.
- Why it matters: SC-001, SC-003 and SC-004 are measured on this run, and the
  implementer either finds the run failing for a reason the plan doesn't
  name or improvises a way to grant the mode in a scratch copy with no issue.
- Suggested response: Say in quickstart.md how the copy gets `auto_approve`
  set (and that `wfctl status --json` there reports it true before the run),
  or record that this has to be done by the maintainer, as R1's fallback does
  for case 4.
- Corroborated by: adversarial implementation, dependency and feasibility

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Sections 2 and 8, §Section 12 | PR-013 |
| FR-002 | plan.md §Sections 2 and 8; Test mapping | covered |
| FR-003 | plan.md §Section 11; quickstart §5.2 | PR-017 |
| FR-004 | plan.md §Section 12; Test mapping | covered |
| FR-005 | plan.md §Sections 2 and 8; Test mapping | covered |
| FR-006 | plan.md §Section 3 | PR-014 |
| FR-007 | plan.md §Section 3; quickstart §5.3 | PR-017 |
| FR-008 | plan.md §Section 3, §Section 9; quickstart §5.3, §7 | PR-014, PR-017 |
| FR-009 | plan.md §Section 3; Test mapping | covered |
| FR-010 | plan.md §Section 4 steps 4 and 5; Test mapping | covered |
| FR-011 | plan.md §Section 4, §Section 9; quickstart §5.4, §7 | PR-017 |
| FR-012 | plan.md §Frontmatter and the wrapper; Test mapping | PR-016 |
| FR-013 | plan.md §Test mapping | covered |
| FR-014 | plan.md §Section 7, §Test mapping; quickstart §1 | PR-015 |
| SC-001 | quickstart §4, §5 | PR-017 |
| SC-002 | quickstart §3, §5.2 | PR-013 |
| SC-003 | quickstart §5.4 | PR-017 |
| SC-004 | plan.md §Section 3; quickstart §5.3 | PR-014, PR-017 |

## Assumptions challenged

- The skill treats a headless run as unattended. False: it reads only
  `auto_approve`, which the copy never sets (PR-017).
- The agent can already run code it writes, so a `uv run` grant adds
  nothing. Explicit in plan.md, false in the unattended run, and at odds with
  the record's `--project *` reasoning (PR-016).
- A disagreement always matters to the policy. Implicit in the new step's
  position before section 3's filter (PR-014).
- `origin/main` is this branch's base. Implicit in the quickstart diffs
  (PR-015).
- Claude Code matches `allowed-tools` against the typed command. Still an
  assumption in spec and record; the rerun now exercises it (PR-004 fixed).

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The needle narrowing keeps #876's guard for every `uv run` form except the
  one this change needs, and says why in the test's docstring.
- The case 4 check is now built so an empty denial list means something: the
  copy's own `wfctl` allow rules are stripped and the stream shows the form
  that ran.
- The plan names where it departs from the spec's Validation Strategy and
  from design.md's example, and why, rather than leaving either to be found.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
