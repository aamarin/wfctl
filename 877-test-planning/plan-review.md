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
| docs/architecture/test-plan-in-spec-folder.md | ed4ccfd53c16450939eeeac77878536606ef86cf | design record (level 2, accepted) |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | accepted policy record |
| docs/architecture/design/plan-review-boundaries.md | d42bf8973577c710e0c1e558f0bfc8fd204fa105 | design record (proposed) for the plan-review skill and command the plan edits |
| AGENTS.md | 32bf044a559458eddf17da728138cfdcf0dc098e | repository rules standing in for the constitution |
| research.md | 95b3b1b04b033e553bb50ba67a3760b228233028 | planning evidence |
| data-model.md | 41ca7fe7ef6314aa9b33ad99ed98aa03ac5061c6 | planning evidence |
| contracts/test-plan-contract.md | 56fe6419b2aeeb70659a208b58f8fa3c93e25eb1 | contract |
| quickstart.md | d63bbd7e359530dc6f138de7767a1f3ac9f9adea | verification walkthrough |
| scans/clarify.md | 12f0ce4863a15e7a65740178912621ab8f7bb2ff | clarify scan |
| test-plan.md | 6203b89ab7a97c568698b9d5dcb6d50547462b18 | test plan |
| plan-review.plan.md | adf1be2a6bfe5dbfacce1c8c4b9b64c2cb2abdca | base of this re-review |

## Review scope

- Re-review: the plan copy's identity equals the earlier report's `plan.md`
  row.
- The plan diff is empty. `plan.md` is byte for byte the plan the earlier
  review read.
- Changed since the earlier report: `docs/architecture/test-plan-in-spec-folder.md`.
  Its only change is the status, from `proposed` to `accepted`, and a log
  line. It was re-read in full and the whole of `plan.md` was reviewed
  against it. The plan follows each of its rules: the file lives in the spec
  folder, a missing plan stops the step and runs `test-planning`, only the
  assessor writes `Assessment`, and a no-spec plan's `Assessment` reads as
  pending. No finding follows from the change. `plan.md`'s Input line still
  calls both records proposed, which forces no choice and isn't filed.
- New input: `test-plan.md`, with the role `test plan`, which section 4 of the
  command now adds. The earlier report had no row for it. It was read in full
  with the verification lens, against `spec.md`, the contract, and the data
  model, and its `Inputs` rows were recomputed. That raised PR-018 and PR-019.
- Every other input row matches its file.
- Read as context, not as reviewed inputs: `tasks.md` and
  `wfctl/agents/commands/plan-review.md` as shipped on this branch. This review
  judges the plan, so a finding's status follows the plan's evidence only.
  Where `tasks.md` or the shipped command responds to a finding, the finding
  says so.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, dependency and feasibility,
  scope and simplicity
- Conditional lenses: the security half did not apply, since the change is
  markdown read by agents and touches no authorization, secret, or sensitive
  data, and the issue text is hashed, never executed. The reliability half
  applied in part, because the plan puts two writers on one file
  (`test-plan.md`), adds a stop-on-mismatch path, has the `/plan-review`
  command write into a file its own review recorded as an input, and adds a
  stop exit to that command. Those questions are filed as PR-002, PR-007,
  PR-013, and PR-017.
- Issue #877 was hashed with `wfctl issue view 877 | git hash-object --stdin`,
  which gives `691d844c53a33a898bf25998d1f56e53e9eb4774`, the identity
  `test-plan.md` records. It has no row above, since the table holds file
  paths only.
- Reviewers: the lenses above, run in sequence by one agent

## Summary

BLOCKER: 0
MAJOR: 6
MINOR: 11

No BLOCKER findings identified in this review. No earlier finding changed
status, since `plan.md` is unchanged and the one changed input only moved a
record to accepted.

Two new MINOR findings come from reading `test-plan.md`. Its `Inputs` row for
`test-plan-in-spec-folder.md` records the record's identity from before it was
accepted, so the plan reads stale to every step that recomputes it (PR-018).
Four success criteria and one acceptance scenario are covered in substance by
obligations traced to functional requirements, but no obligation cites them,
and two parts of SC-001 have no case that observes them (PR-019).

The MAJOR findings, PR-002 to PR-006 and PR-013, still stand on the plan's
evidence. `tasks.md` and the shipped command respond to most of them, and
issue #912 tracks PR-002, which the test plan also escalates.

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
  independence `test-plan-in-spec-folder.md`, now accepted, decides on. Two
  implementers will choose different behavior for the section on refinement.
- Suggested response: Have the command record in `Assessment` the identity of
  the test plan it judged, and have a refinement that changes the plan mark
  the section as stale.
- Corroborated by: adversarial implementation, reliability
- Outside the plan: issue #912 tracks the stale `Assessment`. `tasks.md` T031
  adds the line `Reviewed: plan.md <id> on <timestamp>`, which records
  `plan.md`'s identity, not the test plan's, so a refined test plan still
  can't be told apart from the one judged. The test plan escalates the same
  gap to the maintainer.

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
  - `plan.md §Project Structure`: lists a section for each wrapper and no
    change to any wrapper's `allowed-tools` line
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
  wrapper, and the shipped `/plan-review` command now grants `cat *` and
  `wfctl issue view*`.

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
- Finding: Six required behaviors have no route by which anyone observes them
  in the plan's walkthrough, and the `Assessment` step and the missing-plan
  stop in `/plan-review` are two of them. SC-005 has no demonstration in it.
- Why it matters: The wiring is prose an agent follows, so a walkthrough is
  the only evidence it works (`AGENTS.md §Definition of done`).
- Suggested response: Add walkthrough steps for decompose on a split of Case 3,
  for tasks carrying obligation IDs, for implement stopping on the mismatch,
  for `/plan-review` writing `Assessment` with both verdicts and stopping on a
  missing test plan, for a no-spec change reaching `test-planning` through
  design passes step 4, and for a step that finds no plan.
- Corroborated by: requirements and traceability, verification
- Outside the plan: `tasks.md` T028 walks decompose by hand, and the test plan
  lists walkthrough cases for decompose and `/plan-review`.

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
    plan`, with no step that writes it
  - `spec.md §FR-010` and `§FR-011`: brainstorm seeds the plan and tasks carry
    obligation IDs. Both ran before the skill existed
- Finding: The plan doesn't say that this feature bootstraps, or whether its
  `tasks.md` is regenerated once Case 3 writes the plan.
- Why it matters: The test plan now exists, written by `tasks.md` T030, but
  no task in `tasks.md` carries an obligation ID, so FR-011 is never shown on
  this feature, and analyze on this branch reads a plan whose obligations no
  task carries.
- Suggested response: State the bootstrap order for this feature in the plan.
- Corroborated by: adversarial implementation
- Outside the plan: `tasks.md` says its tasks carry no obligation IDs because
  Phase 2 was done first, and T030 writes this feature's plan.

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
  - `docs/architecture/design/plan-review-boundaries.md §Decision`: names the
    rows the input check skips as `plan.md`, `plan-review.plan.md`, and
    `plan-review.md`, and no others
  - `wfctl/_plan_review.py`: `REVIEW_CAP = 3`, and `review_count` counts each
    change of the report's hash as a review
- Finding: The review records `test-plan.md` as it read it, and the command
  then edits that file. The plan doesn't exclude that row from the input
  check, so on the next run with a BLOCKER open the row never matches, the
  check chooses review instead of revise, and the extra review spends a round
  of the cap of three.
- Why it matters: Each BLOCKER costs at least one extra review round before
  revise can run, and with a cap of three that can leave a plan waiting for a
  sign-off.
- Suggested response: Exclude the `test-plan.md` row from the command's input
  check and amend `plan-review-boundaries` to name it, or compare
  `test-plan.md` with its `Assessment` section left out. Excluding the row
  outright also hides a real refinement of `test-plan.md`, which bears on
  PR-002.
- Corroborated by: reliability, adversarial implementation
- Outside the plan: `tasks.md` T031 adds `test-plan.md` to the skipped rows,
  and the shipped command's section 1 now skips it, naming #912.
  `plan-review-boundaries.md` is unchanged, so the record and the command
  disagree, and the refinement PR-002 describes is hidden from the input
  check.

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
- Finding: An earlier plan had the review go on and file a finding for a
  missing `test-plan.md`, which FR-017 and the contract rule out. The plan
  follows FR-017, and the `Assessment` write in item 2 never runs without the
  file, since the review doesn't start.
- Why it matters: Fixed. How the stop exit ends is filed as PR-017.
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
  before the scan file, adds a missing heading, and keeps the revise and scan
  modes from writing `Assessment`, as the plan says. The shipped command puts
  the step in section 5, which the subagent receives.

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
  - `wfctl/agents/commands/plan-review.md §7`: the scan file is written "on
    every exit path of the review mode"
  - `plan.md §Where plan review's part goes`, closing paragraph: the review
    runs apart from the session that wrote the plan only "where the host
    allows a subagent"
- Finding: The exit can end in two ways. Either the run stops after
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
- Outside the plan: `tasks.md` T031 and the shipped command's section 4 take
  the second reading: run `/test-planning` in the invoking session, then go
  on to the review in a fresh context where the host allows one. The plan
  still doesn't say so, or what happens on a host that allows none.

### PR-018: The test plan's `Inputs` row for the accepted record is stale

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Inputs`: records
    `docs/architecture/test-plan-in-spec-folder.md` as
    `6fd37e86352a8bf651dc65441d9a9c334a89b975`
  - The file now hashes to `ed4ccfd53c16450939eeeac77878536606ef86cf`. The
    change moved the record from `proposed` to `accepted` and added a log line
  - `data-model.md §States` and `spec.md §FR-012`, `§FR-014`: one differing
    identity makes the plan stale, analyze reports it as HIGH, and implement
    stops
- Finding: The test plan wasn't refined after the record was accepted, so
  every step that recomputes its identities reads it as stale. The other six
  rows match their inputs, including the issue.
- Why it matters: No obligation depends on the record's status, so the fix is
  a refinement that updates one row. Until then the test plan's own mismatch
  rule fires on this branch, and an `Assessment` written over it judges a plan
  the pipeline treats as out of date.
- Suggested response: Rerun `/test-planning` to refresh the row, and confirm
  that no obligation changes.
- Corroborated by: adversarial implementation and verification

### PR-019: Four success criteria and one acceptance scenario have no obligation in the test plan

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Obligations`: sources are FR-001 to FR-020, the input
    identity record, SC-004, and SC-005. No row cites SC-001, SC-002, SC-003,
    SC-006, or User Story 2 scenario 5
  - `spec.md §SC-001`: the exemption example has no obligations, and the
    cross-boundary example has an obligation for every requirement it traces
  - `test-plan.md §Cases` C10 and C11: C10 checks that the #735 example claims
    the exemption, not that it has no obligations. C11 checks the #699 count
  - `spec.md` User Story 2 scenario 5 and `contracts/test-plan-contract.md
    §Assessment`: a no-spec plan's `Assessment` reads as pending
- Finding: SC-002, SC-003, and SC-006 are covered in substance by O5, O7, and
  O19, which trace to the functional requirements. SC-001 is covered only in
  part: no case checks that the exemption claim has no obligations, or that
  the cross-boundary example has an obligation for every requirement. No
  obligation or case shows that a no-spec plan's `Assessment` reads as
  pending.
- Why it matters: The test plan is meant to let a reviewer tell an omitted
  test from one that was never needed. A criterion with no obligation leaves
  that question open for the two unobserved parts of SC-001 and for the
  no-spec `Assessment`.
- Suggested response: Add obligations for SC-001 and User Story 2 scenario 5,
  with cases that read the two examples and a no-spec plan, and cite SC-002,
  SC-003, and SC-006 on the obligations that already show them.
- Corroborated by: requirements and traceability, verification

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
| FR-009 | research.md §R4 | PR-003, PR-007, PR-008, PR-018 |
| FR-010 | research.md §R5 | PR-003, PR-011 |
| FR-011 | contracts §How each step uses the plan | PR-004, PR-009, PR-011 |
| FR-012 | research.md §R6, quickstart §Input mismatch | covered for the mismatch; PR-004 for the obligation finding |
| FR-013 | research.md §R5 | PR-004 |
| FR-014 | research.md §R5 | PR-004, PR-006 |
| FR-015 | plan.md §Where plan review's part goes | PR-001 fixed; PR-002, PR-013, PR-015, PR-016, PR-017 |
| FR-016 | research.md §R5 | PR-004 |
| FR-017 | contracts §How each step uses the plan, plan.md §Where plan review's part goes item 1 | PR-014 fixed; PR-004, PR-017 |
| FR-018 | plan.md §Project Structure, research.md §R2 | PR-005 |
| FR-019 | plan.md §Constitution Check | PR-009, PR-012 |
| FR-020 | research.md §R5 | covered |
| SC-001 | quickstart §Case 1 - 3 | covered in the plan; PR-019 for the test plan |
| SC-002 | quickstart §Case 3 | covered |
| SC-003 | quickstart §Case 3 | covered |
| SC-004 | quickstart §Input mismatch | covered |
| SC-005 | none | PR-004 |
| SC-006 | quickstart §Checks | covered |

## Assumptions challenged

- An agent following prose runs the identity comparison. Stated in
  `877-plan-records-input-identity.md §Consequences` and accepted there, so it
  isn't a finding. PR-003 is about whether the steps can run it at all.
- The two records are accepted before the PR opens (`spec.md §Assumptions`).
  `test-plan-in-spec-folder` is now accepted.
  `877-plan-records-input-identity` is still proposed.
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
- The test plan's escalation E2, whether analyze counts an `escalated` or
  `accepted risk` obligation as uncovered, is a real gap in FR-012 and is
  held sensibly. It isn't filed, since the test plan routes it to the
  maintainer as FR-007 asks.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- `plan.md §Where plan review's part goes` gives its reasons by citing the
  skill's Boundaries and the test that holds the record, and names each
  research item it overrides.
- The plan's edits all land in wrappers or wfctl-owned skills.
- `research.md §R2` picks real merged changes for the examples.
- `test-plan.md` traces every functional requirement to an obligation with at
  least one case, gives each of P1 to P11 a row with a case or a reason, and
  escalates two gaps rather than stating an outcome for them.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, a
material planning artifact, or the test plan changes, this report no longer
describes the current plan, and a new review is needed before it counts as
current evidence.
