# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | adf1be2a6bfe5dbfacce1c8c4b9b64c2cb2abdca | technical strategy |
| spec.md | 229cb3c3def3c771fd0000df40f71ae5e3b4d4bf | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 4cb5454bcc4a1aa825f5876b087933b6b776d6c2 | design-record index |
| docs/architecture/design/877-plan-records-input-identity.md | f0569dc9b6ecf989ebe7da27481dc241d73837d2 | design record (level 3, proposed) |
| docs/architecture/test-plan-in-spec-folder.md | 6fd37e86352a8bf651dc65441d9a9c334a89b975 | design record (level 2, proposed) |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | accepted policy record |
| docs/architecture/design/plan-review-boundaries.md | d42bf8973577c710e0c1e558f0bfc8fd204fa105 | design record (proposed) for the plan-review skill and command the plan edits |
| AGENTS.md | 32bf044a559458eddf17da728138cfdcf0dc098e | repository rules standing in for the constitution |
| research.md | 95b3b1b04b033e553bb50ba67a3760b228233028 | planning evidence |
| data-model.md | 41ca7fe7ef6314aa9b33ad99ed98aa03ac5061c6 | planning evidence |
| contracts/test-plan-contract.md | 56fe6419b2aeeb70659a208b58f8fa3c93e25eb1 | contract |
| quickstart.md | d63bbd7e359530dc6f138de7767a1f3ac9f9adea | verification walkthrough |
| scans/clarify.md | 12f0ce4863a15e7a65740178912621ab8f7bb2ff | clarify scan |
| plan-review.plan.md | e2e8fb0080812fc368b4ad80e0226f9aaa4669f4 | base of this re-review |

## Review scope

- Re-review: the plan copy's identity equals the earlier report's `plan.md`
  row.
- Changed since the earlier report: one sentence of `plan.md §Where plan
  review's part goes` item 1. A missing `test-plan.md` now makes the command
  stop before the review and run `/test-planning`, where it used to be
  recorded as `absent` and filed as a finding. The change was reviewed
  together with the parts that refer to it: item 2 (the `Assessment` write),
  item 3 (the revise and scan modes), the closing paragraph on independence,
  `spec.md §FR-017`, `contracts/test-plan-contract.md §How each step uses the
  plan`, and sections 1, 5, 6, 7, and 8 of
  `wfctl/agents/commands/plan-review.md`, which define the command's exits.
- Every other input row matches its file, so no input was re-read in full for
  a change.
- Read as context, not as reviewed inputs: `tasks.md`,
  `checklists/analysis-report.md`, and `scans/analyze.md`. This review judges
  the plan, so a finding's status follows the plan's evidence only. Where
  `tasks.md` or issue #912 responds to a finding, the finding says so.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, dependency and feasibility,
  scope and simplicity
- Conditional lenses: the security half did not apply, since the change is
  markdown read by agents and touches no authorization, secret, or sensitive
  data, and the issue text is hashed, never executed. The reliability half
  applied in part, because the plan puts two writers on one file
  (`test-plan.md`), adds a stop-on-mismatch path, has the `/plan-review`
  command write into a file its own review recorded as an input, and now
  adds a stop exit to that command. Those questions are filed as PR-002,
  PR-007, PR-013, and PR-017.
- Issue #877 was read in an earlier review with `wfctl issue view 877` as
  data. It has no row above, since the table holds file paths only.
- Existing code inspected, to check claims the changed sentence relies on:
  `wfctl/agents/commands/plan-review.md` (sections 1, 3, 5, 6, 7, and 8, and
  its `allowed-tools` line)
- Reviewers: the lenses above, run in sequence by one agent

## Summary

BLOCKER: 0
MAJOR: 6
MINOR: 9

No BLOCKER findings identified in this review. PR-014 is fixed: the plan now
has the `/plan-review` command stop and run `/test-planning` when
`test-plan.md` is missing, as `spec.md §FR-017` and the contract ask of every
step that needs the plan. Since the review no longer runs without the file,
the `Assessment` write never meets a missing file either.

The change raised one new finding. The plan doesn't say how the new stop exit
ends, whether the review continues after `/test-planning` in the same run,
or what the scan file records for it (PR-017, MINOR). The other MAJOR
findings, PR-002 to PR-006 and PR-013, still stand on the plan's evidence.
`tasks.md` responds to most of them, and issue #912 tracks PR-002.

## Findings

### PR-001: Plan review is told to write into a file it reviews, against its own boundaries

- Priority: BLOCKER
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `plan.md §Where plan review's part goes`: the write goes in
    `wfctl/agents/commands/plan-review.md`, the skill stays unedited, and the
    section cites the skill's Boundaries and `test_the_method_names_no_runner`
    as the reason
  - `plan.md §Project Structure`: lists
    `wfctl/agents/commands/plan-review.md # review test-plan.md, write
    Assessment`, and doesn't list the skill
  - `docs/architecture/design/plan-review-boundaries.md §Decision`: everything
    tied to wfctl goes in the command
- Finding: An earlier plan sent a wfctl-specific write, with a verdict, to the
  skill whose boundaries and design record keep it free of all three. The
  plan moved the write to the command, makes `test-plan.md` a reviewed input,
  and points the R8 wiring test at the command.
- Why it matters: Fixed. Neither the skill's boundaries nor the record has to
  move.
- Suggested response: Fixed by `plan.md §Where plan review's part goes`.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-002: A refined plan keeps an `Assessment` written for an older version

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `spec.md §FR-015` and `data-model.md §Test plan`: the planning agent never
    writes `Assessment`
  - `contracts/test-plan-contract.md §Inputs` and `data-model.md §States`: a
    mismatch at analyze or implement sends the agent back to `test-planning`,
    which refines the plan after plan review has run
  - `plan.md §Where plan review's part goes` item 2: the `Assessment` holds a
    verdict and one bullet per finding, and records no identity for the test
    plan it judged
  - `wfctl/agents/commands/plan-review.md §1`: the `/plan-review` pass reads
    stale only when `plan.md` changes, so a refined `test-plan.md` doesn't
    send the pass back to review
- Finding: When `test-planning` refines the plan after plan review, it can't
  touch `Assessment`, so an `adequate` verdict stays over obligations the
  assessor never read.
- Why it matters: A stale verdict reads as a current one, which undoes the
  independence `test-plan-in-spec-folder.md` decides on. Two implementers will
  choose different behavior for the section on refinement.
- Suggested response: Have the command record in `Assessment` the identity of
  the test plan it judged, and have a refinement that changes the plan mark
  the section as stale.
- Corroborated by: adversarial implementation, reliability
- Outside the plan: issue #912 tracks the stale `Assessment`. `tasks.md` T031
  adds the line `Reviewed: plan.md <id> on <timestamp>`, which records
  `plan.md`'s identity, not `test-plan.md`'s, so a refined test plan still
  can't be told apart from the one judged.

### PR-003: The wrappers that recompute identities can't run the hash command

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `plan.md §Technical Context` (Target Platform): the skill assumes the host
    can run `wfctl`, `cat`, and `git hash-object --stdin`
  - `data-model.md §Input` and `contracts/test-plan-contract.md §Inputs`:
    every step that refines or reads the plan recomputes each identity,
    including `wfctl issue view <n> | git hash-object --stdin`
  - The `allowed-tools` lines of `speckit.analyze.md`, `speckit.implement.md`,
    `speckit.plan.md`, `speckit.tasks.md`, `speckit.specify.md`,
    `speckit.clarify.md`, `speckit.decompose.md`, and `speckit.brainstorm.md`
    grant neither `cat` nor `git hash-object`
  - `wfctl/agents/commands/plan-review.md` frontmatter: grants
    `git hash-object*` but not `cat` or `wfctl issue view`
- Finding: The plan adds a section to each wrapper but lists no change to its
  frontmatter, and doesn't check that the steps can run the comparison
  they're told to run.
- Why it matters: The comparison is the whole of User Story 3. Under an
  unattended run, each recompute either prompts or is skipped, and a skipped
  comparison leaves no trace, as `877-plan-records-input-identity.md
  §Consequences` notes.
- Suggested response: List the `allowed-tools` additions per wrapper in the
  plan, and check the grants in `tests/test_test_planning_skill.py`.
- Corroborated by: dependency and feasibility
- Outside the plan: `tasks.md` rule 2 and T031 add the missing grants to each
  wrapper.

### PR-004: The walkthrough never exercises decompose, tasks, implement, or the assessor

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §SC-005` and User Story 4: after decompose, every obligation is
    assigned and each spanning one appears in both issue bodies
  - `spec.md` User Story 1 scenario 4 (tasks), User Story 3 scenario 3
    (implement stops), User Story 5 (assessment), `§FR-016` (design passes step
    4), and `§FR-017` (missing plan stops the step)
  - `quickstart.md`: unchanged, runs `/test-planning` three times and
    `/speckit.analyze` once, and nothing else
- Finding: Six required behaviors have no route by which anyone observes them,
  and the `Assessment` step and the new missing-plan stop in `/plan-review`
  are two of them. SC-005 has no demonstration at all.
- Why it matters: The wiring is prose an agent follows, so a walkthrough is
  the only evidence it works (`AGENTS.md §Definition of done`).
- Suggested response: Add walkthrough steps for decompose on a split of Case 3,
  for tasks carrying obligation IDs, for implement stopping on the mismatch,
  for `/plan-review` writing `Assessment` with both verdicts and stopping on a
  missing test plan, for a no-spec change reaching `test-planning` through
  design passes step 4, and for a step that finds no plan.
- Corroborated by: requirements and traceability, verification

### PR-005: The walkthrough writes all three example plans into this feature's folder

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `contracts/test-plan-contract.md` and `spec.md §FR-001`: the skill writes
    `test-plan.md` in the folder `wfctl feature-paths` names
  - `wfctl feature-paths` takes no arguments, so on this branch it names
    `877-test-planning`
  - `quickstart.md §Case 1` and `§Case 2`: run `/test-planning` for two merged
    changes from this branch, and don't say how the inputs are pinned to the
    historical commit
- Finding: As written, Cases 1 and 2 overwrite this feature's own plan, and
  their inputs hash to today's files, not the versions in each commit.
- Why it matters: The three examples are a deliverable (`spec.md §FR-018`),
  and an implementer has to invent the setup before any example exists.
- Suggested response: Name the setup for each historical case, including the
  spec folder and the commit its inputs come from.
- Corroborated by: adversarial implementation
- Outside the plan: `tasks.md` T020 writes each plan in the session scratchpad
  and hashes inputs with `git show <commit>:<path>`.

### PR-006: Implement hands obligations to #872 guidance that doesn't exist yet

- Priority: MAJOR
- Category: Missing Information
- Status: open
- Evidence:
  - `spec.md §FR-014` and `plan.md §Project Structure`
    (`speckit.implement.md # compare identities, hand off`)
  - Issue #877 Scope: "Define the handoff to #872"
  - No shipped skill under `wfctl/agents/` carries #872's guidance
- Finding: The plan doesn't say what the implement wrapper tells the agent to
  do with each obligation until #872 ships, or what the handoff carries.
- Why it matters: The handoff is in the issue's scope, and the wrapper text
  depends on it.
- Suggested response: State the interim behavior and the fields the handoff
  passes.
- Corroborated by: dependency and feasibility
- Outside the plan: `tasks.md` T023 states the interim behavior.

### PR-007: The issue's identity changes when its board status or links change

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `877-plan-records-input-identity.md §Assumed`: covers only a new comment
    changing the issue's hash
  - `wfctl issue view 877` prints `projects:`, `blocking:`, `sub-issues:`, and
    `sub-issues-completed:` lines
  - `spec.md §FR-012` and `§FR-014`: a mismatch is HIGH at analyze and stops
    implement
- Finding: Moving the issue on the project board or linking a new issue
  changes the hash, and implement then stops on a change that carries no
  decision.
- Why it matters: The false alarm costs a rerun of `test-planning`, which is
  bounded, but it lands at implement.
- Suggested response: Record this in the plan's assumptions, or hash only the
  title, body, and comments.
- Corroborated by: reliability

### PR-008: The base path for an `Inputs` row is ambiguous

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `data-model.md §Input`: "A path relative to the repository or spec folder"
  - `contracts/test-plan-contract.md §Inputs`: the example mixes `spec.md` and
    `docs/architecture/testing-policy.md`
- Finding: No rule says which base a row uses, so `cat <path>` from the
  repository root fails for `spec.md` when the spec folder sits outside the
  working tree, as it does here.
- Why it matters: Two steps can resolve the same row to different files, or to
  none.
- Suggested response: Adopt the rule plan review uses: relative to the spec
  folder for a file in it, and to the repository root otherwise.
- Corroborated by: adversarial implementation
- Outside the plan: `tasks.md` T004 states that rule in the shipped contract.

### PR-009: Obligation tags on a task line become part of the task's identity

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `plan.md §Constitution Check`: "The contract adds no field wfctl reads"
  - `contracts/test-plan-contract.md §How each step uses the plan`: tasks put
    `[O1, O4]` in the task's line
  - `wfctl/_completion.py` `_ID_AND_TAGS`: strips only `T<n>`, `[P]`, and
    `[US<n>]` from a task's description, which is its identity for matching
- Finding: wfctl does read task lines, and an obligation tag stays in the
  task's identity. Retagging a finished task after a refinement makes it read
  as new work.
- Why it matters: The direction is safe, since the step reopens rather than
  closes, but the plan's claim is inaccurate.
- Suggested response: Say where the tag goes and that a retag reopens
  implement, or correct the claim.
- Corroborated by: architecture and boundaries
- Outside the plan: `tasks.md` T014 places the tag and notes the retag.

### PR-010: Nothing says where the skill finds families a testing policy adds

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `spec.md §FR-006` and `research.md §R3`: the plan considers any family the
    repository's testing policy adds
  - `docs/architecture/testing-policy.md`: has no section for failure families
- Finding: The policy record format has no place for a family, so the skill
  has nothing to read.
- Why it matters: The requirement can't be observed in this repository.
- Suggested response: Name the section or field the skill reads, or note that
  policies add none today.
- Corroborated by: requirements and traceability
- Outside the plan: `tasks.md` T005 says a policy adds a family in an
  accepted `testing-policy*` record.

### PR-011: This feature's own test plan is listed but has no step that writes it in time

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md §Project Structure`: lists `test-plan.md # this feature's own
    plan`, and no such file is in the spec folder
  - `spec.md §FR-010` and `§FR-011`: brainstorm seeds the plan and tasks carry
    obligation IDs. Both ran before the skill exists
- Finding: The plan doesn't say that this feature bootstraps, or whether its
  `tasks.md` is regenerated once Case 3 writes the plan.
- Why it matters: Analyze on this branch will either find no plan or a plan
  whose obligations no task carries.
- Suggested response: State the bootstrap order for this feature in the plan.
- Corroborated by: adversarial implementation
- Outside the plan: `tasks.md` says the tasks carry no obligation IDs and T030
  writes this feature's plan.

### PR-012: An agent reaching for `Skill(test-planning)` is refused

- Priority: MINOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `plan.md §Summary`: no Python under `wfctl/` changes
  - `_MIRRORED_SKILLS` in `wfctl/cli.py`: `architecture-design` is listed
    because an agent that reached for `Skill(architecture-design)` was refused
    without membership
  - `plan.md §Project Structure`: ten files will name `test-planning`
- Finding: The plan doesn't say whether agents reach the skill through
  `/test-planning` or by path, or whether the skill joins the mirror.
- Why it matters: The `/test-planning` wrapper keeps a working route, so the
  cost is a failed first attempt.
- Suggested response: Have each pointer name the command, or accept the
  one-line `cli.py` change and drop the claim.
- Corroborated by: dependency and feasibility
- Outside the plan: `tasks.md` rule 1 has every wrapper name `/test-planning`.

### PR-013: The command's `Assessment` write changes an input its own review just recorded

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md §Where plan review's part goes` item 1: the report records
    `test-plan.md`'s identity under `## Reviewed inputs`. Item 2: a new step
    after the review then replaces the `Assessment` section of that file
  - `wfctl/agents/commands/plan-review.md §1` (The input check, before
    revising): the checked rows exclude only `plan.md`,
    `plan-review.plan.md`, and `plan-review.md`
  - `docs/architecture/design/plan-review-boundaries.md §Decision`: names the
    same exclusions, and no others
  - `wfctl/_plan_review.py`: `REVIEW_CAP = 3`, and `review_count` counts each
    change of the report's hash as a review
- Finding: The review records `test-plan.md` as it read it, and the command
  then edits that file. On the next run with a BLOCKER open, the
  `test-plan.md` row never matches, so the input check chooses review instead
  of revise, and the extra review spends a round of the cap of three.
- Why it matters: Each BLOCKER costs at least one extra review round before
  revise can run, and with a cap of three that can leave a plan waiting for a
  sign-off.
- Suggested response: Exclude the `test-plan.md` row from the command's input
  check and amend `plan-review-boundaries` to name it, or compare
  `test-plan.md` with its `Assessment` section left out. Excluding the row
  outright also hides a real refinement of `test-plan.md`, which bears on
  PR-002.
- Corroborated by: reliability, adversarial implementation
- Outside the plan: `tasks.md` T031 adds `test-plan.md` to the skipped rows.
  `plan-review-boundaries.md` is unchanged, so the record and the command
  would then disagree, and the refinement PR-002 describes is hidden from the
  input check.

### PR-014: A missing test plan becomes a review finding, where the spec says the step stops

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Where plan review's part goes` item 1: "If the file is missing,
    the command stops before the review and runs `/test-planning`, as FR-017
    asks of every step that needs the plan."
  - `spec.md §FR-017`: a step that needs the plan and finds none stops and
    runs `test-planning`
  - `contracts/test-plan-contract.md §How each step uses the plan`: the same
    rule, for every step
- Finding: The earlier plan had the review go on and file a finding for a
  missing `test-plan.md`, which FR-017 and the contract rule out. The plan
  now follows FR-017, and the `Assessment` write in item 2 never runs without
  the file, since the review doesn't start.
- Why it matters: Fixed. How the new stop exit ends is filed as PR-017.
- Suggested response: Fixed by `plan.md §Where plan review's part goes`
  item 1.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-015: The `Assessment` step leaves where it runs and its edge cases open

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md §Where plan review's part goes`: "the new step runs with it",
    after "Section 6 of the command already runs the review apart from the
    session that wrote the plan"
  - `wfctl/agents/commands/plan-review.md §6`: the subagent gets sections 2, 4,
    and 5, and writes the report and the plan copy. The scan file is written
    in the main session from the report
  - `plan.md §Where plan review's part goes` item 3: the scan mode doesn't
    write `Assessment`
- Finding: The plan doesn't say whether the subagent or the main session
  writes `Assessment`, where it sits in order beside the plan copy and the
  scan file, or what happens when `test-plan.md` has no `## Assessment`
  heading. A review that stopped before the `Assessment` write isn't
  recovered the way the scan mode recovers a missing scan section.
- Why it matters: The verdict is derived from the report, so no judgment
  moves, but an implementer still has to choose, and section 6 has to change
  if the subagent does it.
- Suggested response: Name the session that writes `Assessment`, its order
  relative to the scan file, and what the step does with a missing heading.
- Corroborated by: adversarial implementation
- Outside the plan: `tasks.md` T031 places the step after the plan copy and
  before the scan file and adds a missing heading. It also has the scan mode
  write `Assessment`, which `plan.md` item 3 rules out. That disagreement is
  analyze's to settle.

### PR-016: Research still names the plan-review skill as where the write goes

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `research.md §R5` table row naming
    `wfctl/agents/skills/plan-review/SKILL.md`, `§R7`, and `§R8` item 4,
    unchanged since the earlier review
  - `plan.md §Where plan review's part goes`: "This overrides research R5 and
    R7, and item 4 of R8, which name the skill"
- Finding: The plan states the override by item, so it forces no choice. The
  research file still says the opposite.
- Why it matters: A step that follows R5 or R8 item 4 writes a task, or a
  test, that edits the skill and then fails `test_the_method_names_no_runner`.
- Suggested response: Update the three research items to match the plan.
- Corroborated by: requirements and traceability
- Outside the plan: `tasks.md` T004 and T031 follow the plan's section, not
  research.

### PR-017: The plan doesn't say how the missing-plan stop in `/plan-review` ends

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md §Where plan review's part goes` item 1: "the command stops before
    the review and runs `/test-planning`"
  - `wfctl/agents/commands/plan-review.md §5` item 5 and `§7`: the scan file
    is written "on every exit path of the review mode", and the missing
    `spec.md` or `plan.md` exit is "the one exit that does not hand back"
  - `wfctl/agents/commands/plan-review.md §8`: every other exit invokes
    `speckit-orchestrate`
  - `plan.md §Where plan review's part goes`, closing paragraph: the review
    runs apart from the session that wrote the plan only "where the host
    allows a subagent"
  - `wfctl/agents/commands/plan-review.md` frontmatter: grants no route to
    another command or skill
- Finding: The new exit can end in two ways. Either the run stops after
  `/test-planning` and the person or the pipeline runs `/plan-review` again,
  or the run continues into the review once the plan exists. The plan names
  neither, and doesn't say whether the exit writes a scan file section or
  hands back. On a host without a subagent, the second reading has the
  session that just wrote `test-plan.md` review it and write its
  `Assessment`, which `spec.md §FR-015` and `data-model.md` exist to prevent.
- Why it matters: Two implementers will write different section 7 and 8 text
  for the command. Either way a review runs eventually, so the cost is
  bounded, but the independence of the `Assessment` depends on the choice.
- Suggested response: State that the exit writes no scan section, ends the
  run after `/test-planning`, and leaves the next `/plan-review` run to
  review, or state the alternative and why independence still holds. Name
  the grant the command needs to run `/test-planning`, if any.
- Corroborated by: adversarial implementation, reliability
- Outside the plan: `tasks.md` T031 repeats the plan's wording and doesn't
  settle it.

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Project Structure, research.md §R1 | covered |
| FR-002 | contracts §Header | covered |
| FR-003 | contracts §Sections, research.md §R8 item 5 | covered |
| FR-004 | data-model.md §Obligation, contracts §Obligations | covered |
| FR-005 | data-model.md §Case | covered |
| FR-006 | research.md §R3 | PR-010 |
| FR-007 | contracts §Escalations | covered |
| FR-008 | contracts §Header, quickstart §Case 1 | covered |
| FR-009 | research.md §R4 | PR-003, PR-007, PR-008 |
| FR-010 | research.md §R5 | PR-003, PR-011 |
| FR-011 | contracts §How each step uses the plan | PR-004, PR-009 |
| FR-012 | research.md §R6, quickstart §Input mismatch | covered for the mismatch; PR-004 for the obligation finding |
| FR-013 | research.md §R5 | PR-004 |
| FR-014 | research.md §R5 | PR-004, PR-006 |
| FR-015 | plan.md §Where plan review's part goes | PR-001 fixed; PR-002, PR-013, PR-015, PR-016, PR-017 |
| FR-016 | research.md §R5 | PR-004 |
| FR-017 | contracts §How each step uses the plan, plan.md §Where plan review's part goes item 1 | PR-014 fixed; PR-004, PR-017 |
| FR-018 | plan.md §Project Structure, research.md §R2 | PR-005 |
| FR-019 | plan.md §Constitution Check | PR-009, PR-012 |
| FR-020 | research.md §R5 | covered |
| SC-001 | quickstart §Case 1 - 3 | covered |
| SC-002 | quickstart §Case 3 | covered |
| SC-003 | quickstart §Case 3 | covered |
| SC-004 | quickstart §Input mismatch | covered |
| SC-005 | none | PR-004 |
| SC-006 | quickstart §Checks | covered |

## Assumptions challenged

- An agent following prose runs the identity comparison. Stated in
  `877-plan-records-input-identity.md §Consequences` and accepted there, so it
  isn't a finding. PR-003 is about whether the steps can run it at all.
- The two proposed records are accepted before the PR opens (`spec.md
  §Assumptions`). Explicit and not yet true.
- A verdict the command derives from the report's findings moves no judgment
  out of the method (`plan.md §Where plan review's part goes` item 2). Sound,
  and it follows the precedent of the scan file's verdict in
  `plan-review.md §7`.
- Every feature already past `plan` when this ships has no `test-plan.md`, so
  its next `/plan-review` run stops and sends it to `/test-planning`. This
  follows FR-017 and isn't a finding, but the plan doesn't mention it.
- `speckit-brainstorm` is wfctl's own layer and safe to edit. Verified in
  `plan-review-boundaries.md §Verified` and `vendor-upstream-skills.md`.
- No Python change is needed to ship a skill and command, with the caveat in
  PR-012.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- `plan.md §Where plan review's part goes` gives its reasons by citing the
  skill's Boundaries and the test that holds the record, and names each
  research item it overrides.
- The fix for PR-014 cites FR-017 by number, so the `/plan-review` command
  follows the same missing-plan rule as every other step instead of a rule of
  its own.
- The plan's edits all land in wrappers or wfctl-owned skills.
- `research.md §R2` picks real merged changes for the examples.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
