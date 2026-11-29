# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | fbe4fd0a046c1f37e878bae47c187b611c58df79 | technical strategy |
| spec.md | f6a02c6dd8abc92340034dfdb700b88509be6081 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | cec0070abc253abe1b5dc97728b444cb44b7c76c | design-record index |
| docs/architecture/design/876-skill-has-no-adapter.md | f1ea402e9cbff41d88b356ddafc425e62a4ece1d | design record |
| docs/architecture/records-hold-testing-policy.md | 440ccbe97a77affaee754d782f47d770c30dff34 | accepted level-2 record the plan renamed and edited (earlier report read it as `testing-policy-is-a-record.md`, proposed) |
| research.md | 28ebe852a8252763231079d5ee4202a428a7c9be | planning evidence |
| data-model.md | 8d37886baa3b06255cd25eacf014b3edb1c396aa | planning artifact |
| contracts/skill-output.md | f05a48729ae8274f7a31474f51833d719ffb321e | planning artifact |
| quickstart.md | 5b265e39d5008ea9d0c40114bd51162e858cafe1 | verification plan |
| scans/clarify.md | 256138715d31c94204691f1e3bba0a1e2e84807d | clarify record |
| tasks.md | 18366368d2b42d75a40fcf0c1e8f7e56d2c52454 | task list, read for the filing task and the per-record `arch check` runs PR-029 and PR-030 cite |
| scans/analyze.md | f72d0b61e687e1308ab54f291b3dc7e62559f6f4 | analyze record, read for what changed in `spec.md` |
| AGENTS.md | c359e09445bad0b4bc538ea00b7f271a815e0ae8 | repository working rules |
| docs/architecture/a-rule-is-expressed-as-a-check.md | 81e9a7d67301935f73a6e3b97c9b06284310879f | accepted record the plan's gate cites |
| docs/architecture/branch-contexts-select-records.md | 06dd5c4d9c75c78add625ea1a7ec738b5b37c17c | accepted record the plan relies on |
| docs/architecture/domain/wfctl.md | 9908d72fb9aef2e289bc66fca3ff685dc607edf8 | domain page the area rules read |
| wfctl/agents/skills/architecture-decisions/SKILL.md | e21bab172b9f89433cd60150db3c6af862a335b0 | shipped skill the plan edits (FR-014b, check 13); now carries the reserved-prefix paragraph |
| wfctl/agents/skills/speckit-delivery-plan/SKILL.md | 67b8db853a8c502dd3db856c574e1df312739bdc | shipped skill whose refusal step the filing task copies |
| wfctl/agents/commands/speckit.implement.md | 68cf30148370ca43372c908b6fdd285a70c3fdb6 | wrapper that runs the filing task and owns its host-refusal rule |
| tests/test_skill_cross_references.py | c77cf3a98b057df4dbf0d095048bcacf3e9c4d47 | precedent for check 12 |
| tests/test_skill_frontmatter.py | 92ffaddcdc683f83d18857d9a65f1cebe7c99e24 | test the new template has to pass |
| plan-review.plan.md | 4e62f970ce457ada69f812e8ef408b32cb0d965a | base of this re-review |

## Review scope

- Re-review: the plan copy's identity (`4e62f970…`) equalled the earlier
  report's `plan.md` row, so the review diffed the copy against `plan.md` and
  started from the earlier report's thirty findings. The earlier report's
  `plan-review.plan.md` row (`fcc939a3…`) is not compared, as the method says.
- Plan diff: two edits and a deletion. `§Constitution Check`, the
  `a-rule-is-expressed-as-a-check` row, and `§Follow-up issues` items 1 and 2
  now say #890 and #891 where they said "the `arch check` follow-up" and "the
  `arch accept` follow-up". The sentence "The follow-up keeps its name because
  research and the data model use it" is gone, and the closing sentence now
  reads "They're filed as #890 and #891." Both issues exist and are open, and
  their titles match the two follow-ups (`wfctl doctor` reports a malformed
  testing policy record; `wfctl arch accept` marks the superseded record).
- Inputs that no longer match the earlier report, each re-read in full with the
  whole plan reviewed against it:
  - `research.md` and `data-model.md`: the same placeholder-to-number swap, as
    expected. `research.md §R-006` check 8, its closing paragraph, `§R-008`
    alternative 3, and `§R-013` now name #890, #891, and `doctor`'s record
    validation. No other substantive edit found.
  - `quickstart.md`: changed after the earlier report was written, with the
    corrections PR-029 asked for (see that finding).
  - `tasks.md`: changed. Its header now records the two corrections, T028 is
    marked done and says to replace the two names once filed, and T001 to T023
    and T028 and T029 are checked off.
  - `docs/architecture/design/876-skill-has-no-adapter.md`: the one reference
    now reads `records-hold-testing-policy.md`, which is what plan step 1 says.
  - `docs/architecture/records-hold-testing-policy.md`: the renamed record,
    now `status: accepted`, with the reserved-prefix and supersession rules the
    plan's five answers call for. Its row replaces the earlier report's
    `testing-policy-is-a-record.md` row, which no longer exists.
  - `wfctl/agents/skills/architecture-decisions/SKILL.md`: now carries the
    reserved-prefix paragraph plan step 4 adds, in the section check 13 reads.
- Unchanged since the earlier report: `spec.md`, `design.md`,
  `contracts/skill-output.md`, `scans/clarify.md`, `scans/analyze.md`,
  `AGENTS.md`, both accepted records the gates cite, the domain page, the two
  shipped files the filing task copies from, and the two tests.
- Note for the caller: the caller expected only `plan.md`, `research.md`, and
  `data-model.md` to differ. `quickstart.md`, `tasks.md`, the design record, the
  renamed decision record, and `architecture-decisions/SKILL.md` differ as well,
  from edits made after the earlier report and from the branch's commits, so
  each was re-read.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, plus risk and failure,
  dependency and feasibility, and scope and simplicity.
- Conditional lenses: security and reliability applied, since the skill edits
  an accepted record's `status`, which takes a binding policy out of force,
  and its grants decide what an unattended run can do without a prompt. The
  grants line in `research.md §R-012` and the supersession rule in `§R-008` are
  unchanged, and the lens found nothing new.
- Constitution: none at `.specify/memory/constitution.md`. The plan takes its
  gates from `AGENTS.md` and the accepted records, and the review held it to
  those.
- Design records: 1 listed in `design.md`,
  `docs/architecture/design/876-skill-has-no-adapter.md`, changed only in the
  renamed reference.
- `spec.md` carries no `[NEEDS CLARIFICATION` marker, and no planning
  artifact carries a TODO or placeholder. A search of the feature folder for
  "the `arch check` follow-up", "the `arch accept` follow-up", and "keeps its
  name" finds them only in `tasks.md` T028's instruction to replace them and in
  `follow-up-issues.md`, which describe the replacement and not a leftover.
- Existing code and files inspected: `wfctl/cli.py` and
  `wfctl/arch/_records.py` as in the earlier round (the claims about
  `arch_check_cmd` and `_arch.validate` were not touched by this round's edits
  and were not re-derived), plus the commit history for the design record and
  `architecture-decisions/SKILL.md`.
- Reviewers: the lenses above, run in sequence by one agent.

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 0

No BLOCKER findings identified in this review. Both findings the earlier
review left open are now fixed: `quickstart.md` runs `arch check` only as
`wfctl arch check <path>` after the record is committed, and `research.md`
puts the follow-up's checks in `doctor`'s record validation in all three places.
`plan.md` now names the two follow-ups by their issue numbers, and `research.md`
and `data-model.md` use the same numbers, so the planning files agree with each
other and with the code. No new finding.

## Findings

### PR-001: Nothing moves the old repo-wide policy to `superseded`

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md §R-008` and `data-model.md §Policy record lifecycle`
  - `contracts/skill-output.md §Files` (fifth row) and `§Closing lines`
- Finding: Fixed, and still holds after this round's edits.
- Why it matters: Fixed by R-008.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries, adversarial implementation

### PR-002: Record-shape rules stay prose although the produced records would show a violation

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `research.md §R-006`: checks 5 to 13
  - `plan.md §Constitution Check`, `a-rule-is-expressed-as-a-check` row
- Finding: Fixed.
- Why it matters: Fixed by R-006 and the gate row.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries, verification

### PR-003: An unattended run has no defined signal or notes-page output

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md §R-009`, `data-model.md §Unattended run`, and
    `contracts/skill-output.md §Notes page lines`
- Finding: Fixed. `auto_approve` in `wfctl status --json` comes from the state
  dir (`read_auto_approve(agent_dir)` in `wfctl/_pipeline.py`), so setting
  `WFCTL_ARCH_DIR` for step 7.1 leaves it alone.
- Why it matters: Fixed by R-009.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation, requirements and traceability

### PR-004: The plan defines no area for a repository whose domain page names no contexts

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `data-model.md §Area` and `research.md §R-010`
- Finding: Fixed.
- Why it matters: Fixed by R-010.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability, dependency and feasibility

### PR-005: Several required behaviors have no run that observes them

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `quickstart.md §2`, `§3`, `§5`, and `§7`
- Finding: Fixed.
- Why it matters: Fixed by the quickstart steps.
- Suggested response: Fixed.
- Corroborated by: verification, requirements and traceability

### PR-006: The sample area policy runs before its precondition holds

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `plan.md §Order of work`, step 7 pauses for the accepts before step 8
- Finding: Fixed.
- Why it matters: Fixed by the order of work.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation

### PR-007: The skill's and wrapper's tool grants are unspecified

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md §R-012` and `research.md §R-006`, check 12
- Finding: Fixed.
- Why it matters: Fixed by R-012 and check 12.
- Suggested response: Fixed.
- Corroborated by: security and reliability

### PR-008: The plan doesn't say how the skill finds its own proposed drafts

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md §R-005` and `data-model.md §How the skill finds existing
    policy records`
- Finding: Fixed.
- Why it matters: Fixed by R-005.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation

### PR-009: A revision's name can look like an area policy's

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `data-model.md §Repo-wide policy record`
- Finding: Fixed.
- Why it matters: Fixed by the naming rule.
- Suggested response: Fixed.
- Corroborated by: single reviewer

### PR-010: The notes-page line formats disagree across artifacts

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/skill-output.md §Notes page lines` and `data-model.md §Notes
    page`
- Finding: Fixed.
- Why it matters: Fixed by the contract.
- Suggested response: Fixed.
- Corroborated by: single reviewer

### PR-011: Two of R-006's structural checks lack a definition a test can hold

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `research.md §R-006`, checks 3 and 4
- Finding: Fixed.
- Why it matters: Fixed by R-006.
- Suggested response: Fixed.
- Corroborated by: verification

### PR-012: How repository evidence maps to a context is left to the agent

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Order of work`, step 3, and `data-model.md §Notes page`
- Finding: Fixed.
- Why it matters: Fixed by the question bank's instruction.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation

### PR-013: A revision of an accepted area policy has no name and no reader rule

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `data-model.md §Area policy record` and `contracts/skill-output.md §Files`,
    fourth row, `§Closing lines`, and `§What a reader may rely on`, item 3
- Finding: Fixed.
- Why it matters: Fixed by the data model and the contract.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-014: Quickstart step 7 can't run as written

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `quickstart.md §7`: the run happens in this worktree, which has the
    installed skill and the worktree guard
- Finding: Fixed.
- Why it matters: Fixed by the rewritten step 7.
- Suggested response: Fixed.
- Corroborated by: verification, dependency and feasibility

### PR-015: The two-accepted tie-break lives only in the spec folder's contract

- Priority: MINOR
- Category: Boundary / Ownership Concern
- Status: fixed
- Evidence:
  - `plan.md §Structure Decision`, answer 4
- Finding: Fixed. The accepted `records-hold-testing-policy` now carries the
  rule, as the plan says.
- Why it matters: Fixed by answer 4.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries

### PR-016: Three of R-006's checks don't say what the test reads

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `research.md §R-006`: the template's three sections and their fenced
    blocks, and check 10 reading the `## Notes page lines` block
- Finding: Fixed.
- Why it matters: Fixed by R-006.
- Suggested response: Fixed.
- Corroborated by: verification

### PR-017: R-009 doesn't say what an unreadable `auto_approve` means

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md §R-009` and `data-model.md §Unattended run`
- Finding: Fixed.
- Why it matters: Fixed by R-009.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation

### PR-018: A premature supersession passes every check

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md §R-006`, check 8, and `plan.md §Complexity Tracking`
- Finding: Fixed. Check 8 catches the premature edit, and its stated reason now
  names `doctor`'s record validation and its VR-002 orphan check (`_arch.validate`)
  as the place that doesn't, which is what the code does.
- Why it matters: Fixed by check 8.
- Suggested response: Fixed.
- Corroborated by: security and reliability

### PR-019: Check 8 fails on a policy's second legitimate revision

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `research.md §R-006`, check 8: "A successor that is itself `superseded`
    passes"
- Finding: Fixed.
- Why it matters: Fixed by check 8's wording.
- Suggested response: Fixed.
- Corroborated by: verification, risk and failure

### PR-020: The test's failing-first account leaves out two things the test will meet

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Order of work`, steps 1 to 6, and `research.md §R-006`
- Finding: Fixed. The plan's step list and R-006's account agree on which
  checks fail at each step.
- Why it matters: Fixed by the reordered steps and R-006.
- Suggested response: Fixed.
- Corroborated by: verification, adversarial implementation

### PR-021: The unattended run starts where there's nothing left to draft

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `quickstart.md §7.1`: a second scratch copy with every `testing-policy*`
    record and the notes page deleted
- Finding: Fixed.
- Why it matters: Fixed by step 7.1.
- Suggested response: Fixed.
- Corroborated by: verification

### PR-022: An accepted misnamed record can never clear the reserved-prefix rule

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md §FR-014b`, `research.md §R-006` and `§R-013`,
    `data-model.md §Reserved prefix`, and `contracts/skill-output.md §Closing
    lines`
- Finding: Fixed.
- Why it matters: Fixed by FR-014b, R-006, and the contract.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation, requirements and traceability

### PR-023: The reserved-prefix line in `architecture-decisions` has no check

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `research.md §R-006`, check 13, and
    `wfctl/agents/skills/architecture-decisions/SKILL.md`, the section headed
    `## Identity is the slug, and the slug is the filename`
- Finding: Fixed. The skill now carries the paragraph naming the
  `testing-policy` prefix and the rename exception, in the section check 13
  reads.
- Why it matters: Fixed by check 13.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries, verification

### PR-024: No step or actor files the follow-up issue

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `plan.md §Follow-up issues`
- Finding: Fixed. The two issues are filed, as #890 and #891, and the plan says
  so.
- Why it matters: Fixed by `§Follow-up issues`.
- Suggested response: Fixed.
- Corroborated by: requirements and traceability

### PR-025: A few statements are stale or shaped unlike the repository

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Summary`, the `vendor-upstream-skills` gate row,
    `contracts/skill-output.md §Files`, and `research.md §R-012`
- Finding: Fixed.
- Why it matters: Fixed by the edits the earlier report lists.
- Suggested response: Fixed.
- Corroborated by: single reviewer

### PR-026: Quickstart step 7 reads a scratch copy, while the skill's wfctl commands read the real arch root

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `quickstart.md §7`: each part starts its own session with
    `WFCTL_ARCH_DIR` set to that part's copy, "such as `WFCTL_ARCH_DIR=<copy>
    claude`", and the agent runs `/testing-strategy` "with no hand
    substitution"
  - `wfctl/_paths.py` `arch_root`: reads `WFCTL_ARCH_DIR` before the manifest
    and the default
  - `wfctl/cli.py` `arch_context_cmd` and `arch_root_cmd`: both resolve the
    root through `arch_root`
- Finding: Fixed. Step 7 now says `wfctl arch-root` and `wfctl arch context`
  read the copy and says `wfctl arch check <path>` exits 1 on any record in an
  uncommitted copy, which is the corrected form of the claim PR-029 carried.
- Why it matters: Fixed by step 7's `WFCTL_ARCH_DIR`.
- Suggested response: Fixed.
- Corroborated by: verification, dependency and feasibility

### PR-027: Check 8 doesn't say where it looks for a misnamed record's successor

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `research.md §R-006`, check 8: "The test looks for that record among
    every record under the arch root, not only the `testing-policy*` ones"
- Finding: Fixed.
- Why it matters: Fixed by check 8's sentence.
- Suggested response: Fixed.
- Corroborated by: adversarial implementation, verification

### PR-028: `/speckit.decompose` files issues for tasks, and neither follow-up has one

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `plan.md §Follow-up issues`: decompose "doesn't file them", and
    `tasks.md` T028 files both with `wfctl issue create`; the plan now ends
    "They're filed as #890 and #891."
  - `wfctl issue --help`: `create --title T --body TEXT` is a verb
  - `wfctl/agents/commands/speckit.implement.md §Report a host refusal`: a
    later successful `wfctl issue` write lifts the hold
- Finding: Fixed. The filing happened, and the two issues are open on the
  tracker with titles matching the two follow-ups.
- Why it matters: Fixed by `§Follow-up issues`.
- Suggested response: Fixed.
- Corroborated by: dependency and feasibility, requirements and traceability

### PR-029: The validation step `uv run wfctl arch check` names no record, and exits 2

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `quickstart.md §2`: now runs `uv run wfctl arch check-accept
    testing-policy`, `uv run wfctl doctor`, and `uv run wfctl arch context
    --all`, says "`wfctl arch check <path>` waits until the record is
    committed, since it checks only that one record's commit state", and no
    longer says "The first two pass" about a bare `arch check`
  - `quickstart.md §7`: now says `wfctl arch-root` and `wfctl arch context`
    read the copy, and "`wfctl arch check <path>` exits 1 on any record in an
    uncommitted copy"
  - `plan.md §Order of work`, step 5, which sends the implementer to
    "quickstart steps 1 to 3", now sends them to steps that run no bare `arch
    check`
  - `wfctl/cli.py` `arch_check_cmd`: `record: Path = typer.Argument(...)`, a
    required path, so the corrected form matches the code
- Finding: Fixed. The verification plan agrees with the plan and the spec on
  the one form `arch check` takes, and credits `doctor` with the record-set
  checks.
- Why it matters: Fixed. An implementer following quickstart no longer meets an
  exit 2 or a claim that `arch check` reads the arch root.
- Suggested response: Fixed.
- Corroborated by: deterministic checks, adversarial implementation and
  verification

### PR-030: The `arch check` follow-up names a command `doctor` doesn't call

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `research.md §R-006`, check 8: now "which `wfctl doctor`'s record
    validation doesn't, since its orphan check (VR-002 in `_arch.validate`)
    counts a successor of any status"
  - `research.md §R-006`, closing paragraph: now "#890 adds the rules of checks
    5 to 8, the reserved prefix among them, to `wfctl doctor`'s record
    validation for every repository"
  - `research.md §R-013`: now "#890 adds the check to `wfctl doctor`'s record
    validation for every repository", and its alternative is "The `wfctl
    doctor` finding on this branch"
  - `plan.md §Follow-up issues`, item 1, and `data-model.md §Reserved prefix`:
    the same
  - `wfctl/cli.py`: `doctor` runs `_check_arch_records`, which calls
    `_arch.validate`, defined in `wfctl/arch/_records.py`, where the VR-002
    orphan check lives
- Finding: Fixed. Research, the data model, the plan, and the filed issue's
  title all put the follow-up's checks in `doctor`'s record validation, which
  is where the code supports them.
- Why it matters: Fixed. Whoever picks up #890 reads one account of where the
  check lands.
- Suggested response: Fixed.
- Corroborated by: architecture and boundaries, dependency and feasibility

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Source Code | covered |
| FR-002 | plan.md §Source Code, research.md §R-012 | covered |
| FR-003 | research.md §R-005, §R-006 checks 1 and 2 | covered |
| FR-004 | plan.md §Technical Context, §Follow-up issues | covered; follow-ups are #890 and #891 |
| FR-005 | research.md §R-007 | covered |
| FR-006 | research.md §R-005 | covered |
| FR-007 | plan.md §Constitution Check, quickstart.md §2 and §3 | prose plus runs |
| FR-008 | data-model.md §Repo-wide policy record, R-006 checks 5 and 6 | covered |
| FR-009 | data-model.md §Area policy record, R-006 checks 5 and 6 | covered |
| FR-010 | quickstart.md §6 | covered |
| FR-011 | data-model.md §Open decision, R-006 check 7 | covered |
| FR-012 | research.md §R-003 | covered by `accept_blockers` |
| FR-013 | contracts/skill-output.md §Closing lines, R-012, R-006 check 12 | covered |
| FR-014 | data-model.md §Policy record lifecycle, R-008, R-006 check 8, quickstart.md §3 and §7 | covered |
| FR-014a | contracts/skill-output.md §Closing lines, quickstart.md §7.2 | covered |
| FR-014b | data-model.md §Reserved prefix, R-013, R-006 checks 6, 8, and 13, quickstart.md §7.4 | covered |
| FR-015 | data-model.md §Notes page | covered |
| FR-016 | contracts/skill-output.md §Notes page lines, R-006 check 10 | covered |
| FR-016a | plan.md §Order of work step 3, quickstart.md §5 | covered |
| FR-017 | research.md §R-009, data-model.md §Unattended run, quickstart.md §7.1 | covered |
| FR-018 | plan.md §Order of work step 1, research.md §R-011 | covered |
| FR-019 | plan.md §Order of work step 6 | covered |
| FR-020 | plan.md §Order of work step 5 | content decided in the run (clarify deferral) |
| FR-021 | plan.md §Order of work step 9 | covered |
| SC-001 | quickstart.md §2 | covered |
| SC-002 | quickstart.md §5 | covered |
| SC-003 | quickstart.md §6 | covered |
| SC-004 | quickstart.md §8 | covered |
| SC-005 | quickstart.md §1, research.md §R-006 check 4 | covered |
| SC-006 | quickstart.md §9 | covered |
| Validation Strategy, `arch check <path>` and `doctor` | plan.md §Technical Context, validation-plan gate row, quickstart.md §2 and §7 | covered; the three agree |

## Assumptions challenged

- `plan.md §Technical Context`: `arch check` "takes one record and reports
  only whether that record is committed and unmodified". Carried from the
  earlier round, where it was verified in `arch_check_cmd`; this round's edits
  don't touch it.
- `plan.md §Follow-up issues`: the orphan check behind check 8 lives in
  `_arch.validate` (`wfctl/arch/_records.py`), which counts a claim from a
  successor of any status. Carried from the earlier round and unchanged.
- `spec.md §Validation Strategy`: `doctor` "reports no record finding" is
  stricter than `doctor` exiting 0, since the VR-002 orphan finding is a
  warning. It holds only if no record is superseded without a successor. The
  rename supersedes nothing, and no record names `testing-policy-is-a-record`
  in `supersedes`. Not filed as a finding.
- The plan's statement that an accepted `records-hold-testing-policy` carries
  the five answers was checked only by its reserved-prefix, supersession, and
  prefix-reservation passages (lines 21 to 32 and 119 to 129 of the record),
  not by a full read of the record against the plan.
- Carried from earlier reviews and unchanged by this round's edits:
  `WFCTL_ARCH_DIR` redirects `wfctl arch-root` and `wfctl arch context`
  through `arch_root`; setting it leaves `auto_approve` alone; the filing
  task's refusal path holds the step through `report_block_cmd`; the
  `superseded_by` regex matches the planned `Log` line; `wfctl arch context
  --all` lists accepted records only; `speckit-brainstorm` carries its grants
  as one space-separated `allowed-tools` line.
- `research.md §R-012`: `Write` and `Edit` carry no path limit, so an
  unattended run could edit an accepted policy's body without a prompt. The
  same exposure `speckit-brainstorm`'s `Write` grant already has, and the plan
  narrows the one grant whose misuse would bind a policy. Not filed as a
  finding.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- `plan.md §Technical Context` says what `arch check` answers and what it
  doesn't, so the per-record runs and the `doctor` run each check the thing
  they can check.
- `plan.md §Follow-up issues` names the function the follow-up extends and
  why the other command isn't the place, and now names the issues, so the
  rationale and the tracker entry point at each other.
- `tasks.md` T028 names every stale sentence it corrects, and the replacement
  left no placeholder behind.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
