# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 340d91e9c0da3e3eaa1465e28815542ee69bd47b | technical strategy |
| spec.md | 61e04d20f231616892dd1ccf217b9d5d55edfc36 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 22022b016469baecf629bfbf67a48baee0f97dd5 | design-record index |
| docs/architecture/design/877-plan-records-input-identity.md | 91f542eab449ea71c968a9d93bccb675c7aba087 | design record (level 3, accepted) |
| docs/architecture/test-plan-in-spec-folder.md | ed4ccfd53c16450939eeeac77878536606ef86cf | design record (level 2, accepted) |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | accepted policy record |
| docs/architecture/design/plan-review-boundaries.md | d42bf8973577c710e0c1e558f0bfc8fd204fa105 | design record (proposed) for the plan-review skill and command the plan edits |
| AGENTS.md | 32bf044a559458eddf17da728138cfdcf0dc098e | repository rules standing in for the constitution |
| research.md | 402ccab67dc93c46e317d0ace1779f4ccc7f680f | planning evidence |
| data-model.md | 2137046ad7a274d118e0869e54216b685787a99e | planning evidence |
| contracts/test-plan-contract.md | 038df5f16bc65e41d49b2e4ca92dc729777e7a8e | contract |
| quickstart.md | d63bbd7e359530dc6f138de7767a1f3ac9f9adea | verification walkthrough |
| scans/clarify.md | 12f0ce4863a15e7a65740178912621ab8f7bb2ff | clarify scan |
| test-plan.md | 9b423e7f7bb7c91cc448d1114e3377ec14f3b627 | test plan |
| plan-review.plan.md | adf1be2a6bfe5dbfacce1c8c4b9b64c2cb2abdca | base of this re-review |

## Review scope

- Re-review: the plan copy's identity equals the earlier report's `plan.md`
  row.
- The plan diff changes four places, all for PR-020: `§Summary`,
  `§Technical Context` (Constraints), the complexity line of
  `§Constitution Check`, and `§Project Structure`, which gains the tracker
  files and `tests/test_tracker.py`. The parts that refer to them were
  reviewed with them: `§Technical Context` (Scale/Scope), the
  `§Constitution Check` closing line, and `§Where plan review's part goes`.
- Changed since the earlier report, each re-read in full with the whole of
  `plan.md` reviewed against it:
  - `test-plan.md`: its `plan.md` row now holds `plan.md`'s current identity,
    and its `Assumptions` bullet names `wfctl issue content 877` in place of
    `wfctl issue view 877`. Every `Inputs` row matches its file now, the
    issue's with `uv run wfctl issue content 877 | git hash-object --stdin`,
    which gives `381c353c60c9332de515a04b2edb328f1d610efa`.
- Every other earlier row matches its file now.
- Existing code inspected, to check the plan's new claim about which Python
  changes: `git diff main...HEAD --stat` over `wfctl/` and
  `tests/test_tracker.py`, and the full diff of `wfctl/cli.py`,
  `wfctl/tracker/_tracker.py`, `wfctl/_evidence.py`, `wfctl/_plan_review.py`,
  and `wfctl/agents/skills/plan-review/`.
- Read as context, not as reviewed inputs: `tasks.md`,
  `wfctl/agents/commands/plan-review.md`,
  `wfctl/agents/skills/test-planning/references/plan-contract.md`, and
  `changes/877.addition.md` as shipped on this branch. A finding's status
  follows the plan's evidence only. Where these respond to a finding, the
  finding says so.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, dependency and feasibility,
  scope and simplicity
- Conditional lenses: the security half did not apply, since the change is
  markdown read by agents plus one read-only tracker verb, touches no
  authorization, secret, or sensitive data, and the issue text is hashed,
  never executed. The reliability half applied in part, for the reasons the
  earlier report gave (PR-002, PR-013, PR-017) and for a tracker lookup that
  exits 0 when it fails (PR-021).
- Reviewers: the lenses above, run in sequence by one agent

## Summary

BLOCKER: 0
MAJOR: 7
MINOR: 12

No BLOCKER findings identified in this review.

PR-020 is now fixed. The plan names the `content` verb as FR-019's one
exception, drops the no-Python claim, and lists the files the verb touches and
the test that pins it. One finding is new, PR-025: the plan's statement of
what changes still leaves out edits the branch makes to the plan-review skill
and to two Python docstrings.

The open themes are unchanged. The plan is silent on a step that can't run
`content` (PR-021), the walkthrough misses decompose, tasks, implement, and
the assessor (PR-004), and a refined test plan keeps an `Assessment` written
for an older version (PR-002). The test plan still lacks the rows for the two
records it draws on, and an obligation for the record's failed-lookup stop
(PR-022, PR-023).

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
  assessor never read. This happened on this branch twice: the test plan was
  refined after each of the last two reviews and kept the earlier review's
  `Assessment` and `Reviewed` line until the next review replaced them.
- Why it matters: A stale verdict reads as a current one, which undoes the
  independence `test-plan-in-spec-folder.md` decides on. Two implementers will
  choose different behavior for the section on refinement.
- Suggested response: Have the command record in `Assessment` the identity of
  the test plan it judged, and have a refinement that changes the plan mark
  the section as stale.
- Corroborated by: adversarial implementation, reliability
- Outside the plan: issue #912 tracks the stale `Assessment`, and the test
  plan escalates it as E1. The `Reviewed` line records `plan.md`'s identity,
  not the test plan's.

### PR-003: The wrappers that recompute identities can't run the hash command

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `plan.md §Technical Context` (Target Platform): the skill assumes the host
    can run `wfctl`, `cat`, and `git hash-object --stdin`
  - `data-model.md §Input` and `contracts/test-plan-contract.md §Inputs`:
    every step that refines or reads the plan recomputes each identity,
    including `wfctl issue content <n> | git hash-object --stdin`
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
- Outside the plan: each shipped wrapper now grants `wfctl issue content*`,
  and the test plan's C6 checks the grants.

### PR-004: The walkthrough never exercises decompose, tasks, implement, or the assessor

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `spec.md §SC-005` and User Story 4: after decompose, every `planned`
    obligation is assigned and each spanning one appears in both issue bodies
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
  lists walkthrough cases for decompose and `/plan-review` (C14, C15).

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
- Status: fixed
- Evidence:
  - `spec.md §FR-009`: the issue's identity comes from `wfctl issue content
    <n>`, which prints only the title and body
  - `877-plan-records-input-identity.md §Decision` and `§Assumed`: the same,
    and a new comment leaves the hash the same
  - `research.md §R4`: records why `issue view` was replaced
  - `wfctl/agents/trackers/github.json`: `content` runs `gh issue view {id}
    --json title,body` with a `--jq` that prints the title and body alone
- Finding: The earlier identity hashed `wfctl issue view`, which prints board
  status, links, labels, and the comment count. The spec, the record, and the
  research now hash the title and body alone, so a board move or a new link
  no longer changes the identity.
- Why it matters: Fixed. A board move no longer stops implement.
- Suggested response: Fixed by `spec.md §FR-009` and the amended record.
- Corroborated by: reliability

### PR-008: The base path for an `Inputs` row is ambiguous

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `data-model.md §Input`: "A path relative to the repository or spec folder"
  - `contracts/test-plan-contract.md §Inputs`: the example mixes `spec.md` and
    `docs/architecture/testing-policy.md`, and gives no rule
- Finding: No rule in the planning artifacts says which base a row uses, so
  `cat <path>` from the repository root fails for `spec.md` when the spec
  folder sits outside the working tree, as it does here.
- Why it matters: Two steps can resolve the same row to different files, or to
  none.
- Suggested response: Adopt the rule plan review uses: relative to the spec
  folder for a file in it, and to the repository root otherwise.
- Corroborated by: adversarial implementation
- Outside the plan: the shipped `references/plan-contract.md §Inputs` states
  that rule and looks each row up in the spec folder first.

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
- Why it matters: The test plan exists, written by `tasks.md` T030, but no
  task in `tasks.md` carries an obligation ID, so FR-011 is never shown on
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
  - `plan.md §Technical Context` (Constraints): wfctl's Python changes only
    for the `content` verb's allowlist entry and its help line
  - `_MIRRORED_SKILLS` in `wfctl/cli.py`: `architecture-design` is listed
    because an agent that reached for `Skill(architecture-design)` was refused
    without membership
  - `plan.md §Project Structure`: ten files will name `test-planning`, and
    the `wfctl/cli.py` entry covers only the `wfctl issue` help
- Finding: The plan doesn't say whether agents reach the skill through
  `/test-planning` or by path, or whether the skill joins the mirror. The plan
  now allows a `cli.py` change, but only for the help text.
- Why it matters: The `/test-planning` wrapper keeps a working route, so the
  cost is a failed first attempt.
- Suggested response: Have each pointer name the command, or add the
  one-line `_MIRRORED_SKILLS` change to the plan's `cli.py` entry.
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
- Outside the plan: the shipped command's section 1 skips the `test-plan.md`
  row, naming #912. `plan-review-boundaries.md` is unchanged, so the record and
  the command disagree.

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
  - `plan.md §Where plan review's part goes` item 3: the scan mode doesn't
    write `Assessment`
- Finding: The plan doesn't say whether the subagent or the main session
  writes `Assessment`, where it sits in order beside the plan copy and the
  scan file, or what happens when `test-plan.md` has no `## Assessment`
  heading. A review that stopped before the `Assessment` write isn't
  recovered the way the scan mode recovers a missing scan section.
- Why it matters: The verdict is derived from the report, so no judgment
  moves, but an implementer still has to choose.
- Suggested response: Name the session that writes `Assessment`, its order
  relative to the scan file, and what the step does with a missing heading.
- Corroborated by: adversarial implementation
- Outside the plan: the shipped command's sections 5.6 and 6 place the step
  after the plan copy and before the scan file, give it to the fresh
  reviewer, and add a missing heading.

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
  `/test-planning` and the next `/plan-review` run reviews, or the run
  continues into the review once the plan exists. The plan names neither, and
  doesn't say whether the exit writes a scan file section or hands back. On a
  host without a subagent, the second reading has the session that just wrote
  `test-plan.md` review it and write its `Assessment`, which `spec.md §FR-015`
  and `data-model.md` exist to prevent.
- Why it matters: Two implementers will write different section 7 and 8 text
  for the command, and the independence of the `Assessment` depends on the
  choice.
- Suggested response: State that the exit writes no scan section, ends the
  run after `/test-planning`, and leaves the next `/plan-review` run to
  review, or state the alternative and why independence still holds.
- Corroborated by: adversarial implementation, reliability
- Outside the plan: the shipped command's section 4 item 6 takes the second
  reading. The plan still doesn't say so, or what happens on a host that
  allows no subagent.

### PR-018: The test plan's `Inputs` row for the accepted record is stale

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Inputs`: carries no stale identity for
    `docs/architecture/test-plan-in-spec-folder.md`
- Finding: An earlier test plan recorded the record's identity from before it
  was accepted, so every step that recomputed the identities read it as
  stale. A later refinement updated the row, and a refinement after that
  removed the row altogether, which PR-022 files.
- Why it matters: Fixed as filed. The test plan's mismatch rule no longer
  fires on that row.
- Suggested response: Fixed by `test-plan.md §Inputs`.
- Corroborated by: adversarial implementation and verification

### PR-019: Four success criteria and one acceptance scenario have no obligation in the test plan

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations`: O24 cites SC-001, O25 cites User Story 2
    scenario 5, and O5, O7, and O19 cite SC-002, SC-003, and SC-006
  - `test-plan.md §Cases` C20 and C21, which name tests in
    `tests/test_test_planning_skill.py`
- Finding: An earlier test plan cited none of SC-001, SC-002, SC-003, SC-006,
  or User Story 2 scenario 5. Each now has an obligation with a case.
- Why it matters: Fixed. Every success criterion and the scenario trace to an
  obligation with a case.
- Suggested response: Fixed by `test-plan.md §Obligations` O24 and O25, and
  `§Cases` C20 and C21.
- Corroborated by: requirements and traceability, verification

### PR-020: The plan says no Python changes, and the spec now requires a new tracker verb

- Priority: BLOCKER
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Summary`: "The one addition to wfctl's Python is a `content`
    tracker verb, which `wfctl issue content` runs to print an issue's title
    and body so the plan can hash them (FR-009, FR-019)"
  - `plan.md §Technical Context` (Constraints): Python changes only for the
    `content` entry in the verb allowlist in `wfctl/tracker/_tracker.py` and
    its line in `wfctl issue`'s help
  - `plan.md §Constitution Check`: the complexity line now counts "one
    read-only tracker verb"
  - `plan.md §Project Structure`: lists `wfctl/tracker/_tracker.py`,
    `wfctl/agents/trackers/github.json`,
    `wfctl/agents/skills/scaffold-tracker/SKILL.md`, `wfctl/cli.py`, and
    `tests/test_tracker.py # pins GitHub's content command`
  - `spec.md §FR-009` and `§FR-019`: the verb and its exception
- Finding: The earlier plan forbade any Python change and listed none of the
  files the verb touches, which contradicted FR-009 and FR-019. The plan now
  names the verb as FR-019's exception, lists each file it touches, and names
  the test that pins its output. The branch's diff of `_tracker.py` and
  `cli.py` matches the plan's description of the verb.
- Why it matters: Fixed. The plan and the spec agree on what this change may
  touch.
- Suggested response: Fixed by `plan.md §Summary`, `§Technical Context`,
  `§Constitution Check`, and `§Project Structure`.
- Corroborated by: requirements and traceability, architecture and
  boundaries

### PR-021: The plan is silent on a step that can't run the `content` verb

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `877-plan-records-input-identity.md §Decision`: a tracker that can't print
    the title and body alone leaves the verb out, and a step then stops and
    reports the failed lookup
  - `dispatch` in `wfctl/tracker/_tracker.py` and `issue_cmd` in
    `wfctl/cli.py`: an unsupported verb degrades to exit 0 with a notice
  - Observed in this worktree at the earlier review: `wfctl issue content 877`
    with the installed `wfctl` prints only a notice that `content` is an
    unknown verb, exits 0, and hashes to
    `4cbc5c991360bb416773eb970a541086d51578e6`, where `uv run wfctl` gives
    `381c353c60c9332de515a04b2edb328f1d610efa`
  - `AGENTS.md §Declaring what a change must carry`: a bare `install-skills`
    never refreshes a tracker config that's already there
  - `plan.md §Technical Context` (Constraints): the verb "reads the issue and
    enforces nothing", and the plan names no failed lookup anywhere
- Finding: The plan now names the verb, but not what a step does when the
  verb isn't there. Three hosts can't run `content`: a project whose tracker
  config predates the release, a tracker other than GitHub that doesn't
  declare the verb, and an installed `wfctl` older than the branch. In each,
  the pipe exits 0 and hashes a notice, so a step that reads only the hash
  records or compares a value that never changes when the issue does. The
  record decides the step stops, and the plan doesn't carry that decision or
  say how a step tells a notice from content.
- Why it matters: The failure is silent, and on a host that keeps it, the
  issue row stops detecting anything (P2). The wrappers grant the bare
  `wfctl issue content*`, which on this branch is the installed binary, so
  each step run here before the tool is reinstalled meets the notice.
- Suggested response: State in the plan that a failed lookup stops the step,
  how the step recognizes one, and how an existing project gets the verb.
- Corroborated by: reliability, dependency and feasibility
- Outside the plan: the shipped `references/plan-contract.md §Inputs` says to
  read the command's output, treats a line saying the tracker doesn't support
  `content` as a failed lookup that stops the step, and
  `tests/test_test_planning_skill.py` pins that text. `changes/877.addition.md`
  tells existing projects to run `wfctl install-skills --tracker github`.

### PR-022: The refined test plan dropped the rows for the records it draws on

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Inputs`: nine rows, none for
    `docs/architecture/design/877-plan-records-input-identity.md` or
    `docs/architecture/test-plan-in-spec-folder.md`. The version stored in
    `specs-trunk` commit `3a7e0549` carried both
  - `test-plan.md §Obligations` O21: sourced from
    `877-plan-records-input-identity, Decision`
  - Shipped `references/plan-contract.md §Inputs`: one row for each file the
    plan was derived from, and records are checked only through the rows the
    plan already has
  - `test-plan.md §Assumptions`: now names `wfctl issue content 877`, which
    settles the half of the earlier evidence about `wfctl issue view 877`
- Finding: The refinement removed the rows of the two records rather than
  updating the one that changed. A record is checked only through its row, so
  a later amendment to either record no longer sends the plan back. The
  latest refinement updated the `Assumptions` bullet and the `plan.md` row,
  and didn't restore the two rows.
- Why it matters: The plan still derives O21 and its ownership rules from
  these records, and the mechanism this feature builds no longer watches
  them.
- Suggested response: Restore both rows with their current identities,
  `91f542eab449ea71c968a9d93bccb675c7aba087` and
  `ed4ccfd53c16450939eeeac77878536606ef86cf`.
- Corroborated by: verification

### PR-023: The record's failed-lookup stop has no obligation in the test plan

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `877-plan-records-input-identity.md §Decision`: a step that can't compute
    the issue's identity stops and reports the failed lookup
  - `test-plan.md §Obligations` O9 and O21: cover the piped id, the title and
    body alone, and that each step can run the recompute, and no obligation
    states the stop
  - `test-plan.md §Failure families` P2 and P9: cite only the missing plan
    and C19, not a lookup that exits 0 on a tracker config `install-skills`
    didn't refresh
  - `tests/test_test_planning_skill.py`:
    `test_the_contract_says_how_to_tell_a_failed_issue_lookup` and
    `test_a_failed_issue_lookup_stops_the_step` exist, and no case names them
- Finding: A required behavior from an accepted record has no obligation, and
  the tests that observe it aren't cases, so the plan's trace misses the
  failure PR-021 describes.
- Why it matters: The tests exist, so the gap is in the plan's trace, not the
  coverage. A reviewer reading the plan can't see that the silent path is
  guarded.
- Suggested response: Add an obligation sourced from the record's Decision
  with the two tests as cases, and name it under P2.
- Corroborated by: verification, reliability

### PR-024: `design.md` still says wfctl's code doesn't change

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `design.md §Recommended Direction`: "The skill adds no command to wfctl,
    no pipeline step, and no gate, and wfctl's code doesn't change"
  - `design.md §Level 3: checked and assumed`: assumes `wfctl issue content`
  - `spec.md §FR-019` and `plan.md §Summary`: the `content` verb is the
    exception
- Finding: `design.md` updated its assumption to the new verb and left its
  direction saying no code changes. The spec and now the plan both name the
  verb, so `design.md` is the one input that still gives the old scope. The
  spec governs, so this forces no choice.
- Why it matters: A reader of `design.md` alone gets the old scope.
- Suggested response: Name the `content` verb as the one code change in
  `design.md §Recommended Direction`.
- Corroborated by: requirements and traceability

### PR-025: The plan's list of what changes leaves out three edits the branch makes

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md §Technical Context` (Constraints): "wfctl's Python changes only
    to add the `content` entry to the tracker verb allowlist ... and its line
    in `wfctl issue`'s help"
  - `plan.md §Where plan review's part goes`:
    "`wfctl/agents/skills/plan-review/SKILL.md` stays unedited"
  - `plan.md §Technical Context` (Scale/Scope): "One new skill folder with six
    files, one new command wrapper, sections in ten existing files, one test
    file, and one release note", with no count for the four tracker files or
    `tests/test_tracker.py` the plan now lists
  - `git diff main...HEAD`: `wfctl/_evidence.py` and `wfctl/_plan_review.py`
    change a comment and a docstring, and
    `wfctl/agents/skills/plan-review/SKILL.md` and its
    `references/report-format.md` change the identity command from
    `git hash-object --no-filters <path>` to
    `cat <path> | git hash-object --stdin`
  - `spec.md §FR-009` and `research.md §R4`: the test plan's identities use
    `cat <path> | git hash-object --stdin`
- Finding: The branch moves plan review onto the same identity command FR-009
  gives the test plan, which prints the same value, and the plan doesn't list
  that edit. The plan's sentence that the skill stays unedited is about where
  the `Assessment` write goes, but read alone it says the skill isn't touched
  at all. The Python edits are comments and a docstring, which the test
  plan's C8 allows and the plan's constraint doesn't mention.
- Why it matters: The edits change no behavior, so no implementer is forced to
  guess. A task generator working from the plan alone won't produce the
  skill edit, and a reader checking the branch against the plan finds files
  the plan says don't change.
- Suggested response: List the plan-review skill and `report-format.md` edits
  in `§Project Structure` with their reason, say that the skill stays free of
  the `Assessment` write rather than unedited, allow comment and docstring
  edits in the constraint as C8 does, and update the Scale/Scope counts.
- Corroborated by: scope and simplicity, requirements and traceability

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
| FR-009 | plan.md §Summary, research.md §R4, data-model.md §Input, contracts §Inputs | PR-003, PR-008, PR-021; PR-007 and PR-020 fixed |
| FR-010 | research.md §R5 | PR-003, PR-011 |
| FR-011 | contracts §How each step uses the plan | PR-004, PR-009, PR-011 |
| FR-012 | research.md §R6, quickstart §Input mismatch | covered for the mismatch; PR-004 for the obligation finding |
| FR-013 | research.md §R5 | PR-004 |
| FR-014 | research.md §R5 | PR-004, PR-006 |
| FR-015 | plan.md §Where plan review's part goes | PR-001 fixed; PR-002, PR-013, PR-015, PR-016, PR-017 |
| FR-016 | research.md §R5 | PR-004 |
| FR-017 | contracts §How each step uses the plan, plan.md §Where plan review's part goes item 1 | PR-014 fixed; PR-004, PR-017 |
| FR-018 | plan.md §Project Structure, research.md §R2 | PR-005 |
| FR-019 | plan.md §Summary, §Technical Context, §Constitution Check, §Project Structure | PR-020 fixed; PR-009, PR-012, PR-025 |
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
  isn't a finding. PR-003 is about whether the steps can run it at all, and
  PR-021 about a run that hashes a notice.
- The two records are accepted before the PR opens (`spec.md §Assumptions`).
  Both are now accepted.
- The issue's title and body change only when someone edits them, and a new
  comment leaves the hash the same (`877-plan-records-input-identity.md
  §Assumed`). The record gives the reason comments are left out, so a
  decision made only in a comment reaches the plan once it's written into the
  body or the spec. Sound, and not a finding.
- A verdict the command derives from the report's findings moves no judgment
  out of the method (`plan.md §Where plan review's part goes` item 2). Sound.
- Every feature already past `plan` when this ships has no `test-plan.md`, so
  its next `/plan-review` run stops and sends it to `/test-planning`. This
  follows FR-017 and isn't a finding, but the plan doesn't mention it.
- The `content` verb is read-only and enforces nothing, so it isn't a gate
  under FR-019 (`plan.md §Technical Context`). Sound: the verb only prints the
  issue's title and body.
- The test plan's escalation E2 asks whether analyze counts an `escalated` or
  `accepted risk` obligation as uncovered. The spec says `planned` for
  decompose (FR-013, SC-005), and FR-012 still doesn't, so E2 stands as held.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- `plan.md §Where plan review's part goes` gives its reasons by citing the
  skill's Boundaries and the test that holds the record, and names each
  research item it overrides.
- The revised `plan.md §Technical Context` says why the verb fits FR-019's
  exception: it reads the issue and enforces nothing.
- `research.md §R4` records the first mechanism, the evidence that broke it,
  and why `content` replaced it, so a reader can see why the verb exists.
- The record's amendment decides the failure case for a tracker without the
  verb rather than leaving it to the implementer.
- `test-plan.md` traces every functional requirement and success criterion to
  an obligation with at least one case, and gives the new verb its own cases,
  C22 and C23, which fail before the change.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, a
material planning artifact, or the test plan changes, this report no longer
describes the current plan, and a new review is needed before it counts as
current evidence.
