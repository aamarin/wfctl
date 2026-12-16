# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 9c35c2ffc7a50a8abae94462d5b099b50658e71e | technical strategy |
| spec.md | 5e4afb1ff638d80bd1fcffacedec545ed8139916 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 219017851b8c60cd562bbc7fed82726ff4e6287b | design-record index |
| docs/architecture/design/1167-correction-method-layout.md | 7c43e17f4a50b55c931e6193df5ead56d810dc07 | design record |
| docs/architecture/findings-resolved-by-shared-method.md | cb1d061d8f8ebaf7afea724f641b1994fa7f07e4 | level-2 record named in design.md |
| docs/architecture/fix-commit-names-corrected-rule.md | 36f06231532c98fd1f284eab428f410fdadccd33 | level-2 record named in design.md |
| docs/architecture/agent-signs-off-at-round-cap.md | 34dd09f685d78e03cc16e40bcb3f72c0109af750 | record the plan says it leaves unamended |
| research.md | e72e4483d34d6639d04fc434cae2b9b051adb47f | planning evidence |
| data-model.md | d391f34d9a8a142388fe23c5bae9b3c89283c6c7 | planning artifact |
| quickstart.md | e39e7d37bcd80aef9aa6f51201d7047dd4c8a39d | planning artifact |
| contracts/fix-commit-trailers.md | c385fdeb2026ffebb4723d3dfa79b00da17cfd53 | contract |
| test-plan.md | 0c2cb9a992fa0514ae0983f9e9726f617444f592 | test plan |
| testing-review.md | 31184948ebd035e4ab338771b5c76e27a5bb3bd4 | testing review |
| plan-review.plan.md | ab97bee8b37a14b4fbf058a0ce316f92b9373262 | base of this re-review |

## Review scope

- Re-review: the plan copy's identity matched the earlier report's `plan.md`
  row. `plan.md` gained Design notes 16 and 17, read with the sections and
  artifacts that refer to them.
- Changed since the earlier report, and each read in full: `spec.md` (the
  requirements section), `design.md` (the snapshot section onward),
  `quickstart.md`, `contracts/fix-commit-trailers.md`, `test-plan.md`, and
  `testing-review.md` (inputs, scope, and the new findings). `data-model.md`,
  `research.md`, and the records match their earlier rows.
- `tasks.md` was consulted for T002, T003, and T013. It has no row, since it is
  downstream of the plan and its checkboxes change during implementation.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification.
- Conditional lenses: security and reliability applied in part, for the
  round-cap stop and the authority rules.
- The testing review has no open TR finding, so none is newly carried.
- Existing code inspected: `tests/test_review_agent_sign_off.py`, the two exact
  assertions on the cap refusal line.
- Reviewers: the three lenses, run in sequence by one agent in a fresh context.

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 1

No BLOCKER findings identified in this review. All 32 earlier findings are
fixed, 6 of them since the last review. One MINOR finding is new (PR-033).

## Findings

### PR-033: Two existing tests pin the cap refusal line exactly, and the test plan does not name them

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `tests/test_review_agent_sign_off.py`, two `assert
    result.output.splitlines()[1] == (...)` blocks on the full cap line
  - `plan.md § Design notes` item 16; `tasks.md` T013
  - `test-plan.md`, "Changed existing tests": neither is listed
- Finding: rewording the line turns both assertions red, and only C37, a new
  case, is planned in that file.
- Why it matters: the implementer must rewrite both, with no statement of what
  each asserts afterwards. The full test run shows it, so it cannot pass unseen.
- Suggested response: name both under "Changed existing tests".
- Corroborated by: single reviewer

### PR-029: After a `Reassessed` commit, the count includes commits merged from the trunk

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/fix-commit-trailers.md § Count`: `<since>` is
    `<reassessing commit>^`, and the third command is `git log <since>..HEAD`
  - `spec.md § FR-007, FR-024`: the count is of corrections on the branch
  - `plan.md § Design notes` item 5: the core copies the commands byte for byte
  - `test-plan.md § Cases C4, C26, C28`: no case merges the trunk into the branch
  - Scratch repository: a branch with a `Reassessed: guard/x` commit, two trunk
    commits carrying `Corrects: guard/x`, then a merge of the trunk. The third
    command listed both trunk commits. Adding `^<base>` listed none.
- Finding: `<reassessing commit>^..HEAD` excludes only what the reassessing
  commit's parent reaches. Commits that arrive by a later trunk merge are not
  reachable from it, so they are counted. The window with no `Reassessed` commit
  is correct, since `<base>` moves with the merge.
- Why it matters: once the convention ships, trunk history carries `Corrects`
  lines with the same rule names, and branches here merge the trunk. The agent
  then reassesses with no correction of its own, and every planned case passes.
  The error is on the cautious side and needs both conditions, which is why
  this is not a BLOCKER.
- Suggested response: none further. The contract's third command ends
  `^<base>`, with `spec.md § FR-030`, note 17, O44, and C36.
- Corroborated by: single reviewer

### PR-030: The cap refusal line wfctl prints still says to file and sign off, with no material-finding stop

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `wfctl/cli.py`, `_cap_line_under_auto_approve`: "on a blocker, any security
    finding, an open test-plan question, or a testing policy departure
    opening-a-change Step 1 lists, ask the user and file nothing. Otherwise file
    the unfixed findings, then run wfctl review agent-sign-off"
  - `spec.md § FR-005, FR-029`
  - `plan.md § Technical Context` Scale/Scope and Project Structure: `cli.py`
    changes one string in the mirror set
  - `test-plan.md § Obligations O43`, `§ Cases C35`: the two skill step lists only
- Finding: there is a third place that tells the agent what to do at the cap,
  and it is the one printed at the moment of the decision. It names its stop
  conditions as a list, and a material finding below blocker is not on it.
- Why it matters: an unattended agent that follows the printed line files a
  material WARNING and signs off over it. The skill step lists would hold the
  stop, so the two give different answers.
- Suggested response: none further. `spec.md § FR-029`, note 16, O45, C37, and
  T013 cover the line. See PR-033.
- Corroborated by: single reviewer

### PR-031: The filing sentence in both round-cap step lists keeps the old meaning of `accepted`

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `fanning-out-code-review` Step 1: "file an issue for each finding you
    accepted and didn't fix"
  - `opening-a-change` Step 1 item 2: "each other finding you accepted and
    didn't fix"
  - `spec.md § FR-027`: `accepted` means agreed and fixed
  - `plan.md § Design notes` item 15: adds a stop beside the existing ones
- Finding: under FR-027 the sentence selects nothing. The findings to file are
  the nonmaterial deferred ones.
- Why it matters: an agent can read it as filing nothing, or as `accepted`
  still allowing no fix.
- Suggested response: none further. Note 16, `spec.md § FR-029`, O43, C35, and
  T012 file the nonmaterial findings the agent did not fix.
- Corroborated by: single reviewer

### PR-032: The snapshot install block reads a variable set in another worktree's shell

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `quickstart.md`, the section on installing the snapshot in another
  worktree: `dest` is set "from this feature's worktree" and then read "in each idle
  worktree"; `test-plan.md § Obligations O34`
- Finding: in the other worktree's shell `$dest` is empty, and `wfctl
  state-dir` there names a different folder.
- Why it matters: the commands do not run as written. They fail visibly.
- Suggested response: none further. The block now sets `dest` again in the
  other worktree, from a full-path placeholder.
- Corroborated by: single reviewer

### PR-019: The snapshot section of `design.md` still gives the earlier install and identity steps

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence: `design.md § The snapshot` items 3 and 4: a bare `wfctl
  install-skills --from`, and "bundle hash from `doctor`"; `quickstart.md`:
  `uvx --from "$dest" wfctl`, the manifest's `content_hash`, and "`doctor`
  prints no hash"
- Finding: `quickstart.md` and `data-model.md` now name a source for the hash.
  `design.md` was not updated with them. It was MAJOR; the remainder is MINOR
  because the two artifacts an adopter follows are correct.
- Why it matters: following `design.md` gives a worktree without the Claude
  mirror of the new skill.
- Suggested response: none further. Items 3 and 4 now use the snapshot's own
  wfctl and the manifest's `content_hash`.
- Corroborated by: single reviewer

### PR-020: The implement wrapper does not grant `wfctl state-dir`, which the escalation path runs

- Priority: MINOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence: `commands/speckit.implement.md` `allowed-tools` has no
  `Bash(wfctl state-dir*)`; `spec.md § FR-023` appends to `$(wfctl
  state-dir)/session-summary.md`; `plan.md § Design notes` item 5: no grant is
  added
- Finding: the count's commands are now covered by the existing grants, and a
  deferral is not filed during implement. An escalated reassessment during
  implement still needs the state dir's path. It was MAJOR; the remainder is
  MINOR.
- Why it matters: this repository treats the wrapper's list as a ceiling on the
  turn.
- Suggested response: none further. `spec.md § FR-031`, note 17, C38, and T016
  add the grant.
- Corroborated by: single reviewer

### PR-001: TR-001, no case showed an upgrade with `--prune` equal to a fresh install

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Obligations O42`, `§ Cases C29`
- Finding: C29 compares the two trees on all five layers.
- Why it matters: a retired wrapper on one layer would have passed.
- Suggested response: none further.
- Corroborated by: testing review

### PR-002: TR-002, the reassessment obligation left out parts of FR-008

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Obligations O6, O40`, `§ Cases C6`
- Finding: all five parts, the no-risk rule, and US2 scenario 5 are traced.
- Why it matters: the reassessment could have taken on a risk.
- Suggested response: none further.
- Corroborated by: testing review

### PR-003: TR-003, FR-006's two instructions traced to no obligation

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Obligations O35`, `§ Cases C3`
- Finding: both instructions are traced.
- Why it matters: the count would have read nothing.
- Suggested response: none further.
- Corroborated by: testing review

### PR-004: TR-004, the count printed 0 when the base did not resolve

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence: `spec.md § FR-025`; `contracts/fix-commit-trailers.md § Count`;
  `test-plan.md § Cases C3, C31`
- Finding: the base is its own command, its failure means not counted, and the
  trunk is no longer hard-coded as `origin/main`.
- Why it matters: M2 would never have fired.
- Suggested response: none further.
- Corroborated by: testing review

### PR-005: TR-005, the attribution test did not compare `NOTICES.md` with the record

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Cases C30`
- Finding: C30 compares the two lists per upstream.
- Why it matters: a still-shipped skill could have lost its credit.
- Suggested response: none further.
- Corroborated by: testing review

### PR-006: TR-006, the by-name check covered `code-review` only

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Cases C13`
- Finding: all three rubrics are covered.
- Why it matters: #468's failure on another group.
- Suggested response: none further.
- Corroborated by: testing review

### PR-007: TR-007, no case put a user-written skill at a retired name

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Cases C16` setup (b)
- Finding: the case exists.
- Why it matters: `--prune` could have deleted the user's skill.
- Suggested response: none further.
- Corroborated by: testing review

### PR-008: TR-008, the disposition lists were only compared with each other

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Obligations O23`, `§ Cases C20`
- Finding: both lists are pinned to FR-003's five.
- Why it matters: both could have dropped one.
- Suggested response: none further.
- Corroborated by: testing review

### PR-009: TR-009, the carried practices had no obligation

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `spec.md § FR-027`; `test-plan.md § Obligations O37`, `§ Cases C32`
- Finding: the five practices are traced.
- Why it matters: deleting the copied skill could have lost them.
- Suggested response: none further.
- Corroborated by: testing review

### PR-010: TR-010, M4 in the testing review was shown only as text

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Obligations O41`, `§ Cases C34`
- Finding: a walkthrough covers it.
- Why it matters: the testing review might never have applied M4.
- Suggested response: none further.
- Corroborated by: testing review

### PR-011: TR-011, no trailerless or two-rule commit was run

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Cases C4`; the count now uses `git log --grep`
- Finding: both inputs are in C4.
- Why it matters: the trigger could have miscounted.
- Suggested response: none further.
- Corroborated by: testing review

### PR-012: TR-012, no caller carried the check of the `Corrects` name

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `spec.md § FR-028`; `plan.md § Design notes` item 9;
  `test-plan.md § Cases C33`
- Finding: `fanning-out-code-review` Step 4 carries the check.
- Why it matters: a renamed rule resets the count.
- Suggested response: none further.
- Corroborated by: testing review

### PR-013: TR-013, later commits staying out of the snapshot traced to no case

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Cases C21`
- Finding: C21 commits a marker after the snapshot and checks it is absent.
- Why it matters: a live-branch install would have passed.
- Suggested response: none further.
- Corroborated by: testing review

### PR-014: TR-014, one-way case references

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Cases`, the `Shows` column
- Finding: the references match both ways.
- Why it matters: a reader could miss an obligation.
- Suggested response: none further.
- Corroborated by: testing review

### PR-015: TR-015, existing tests that pin the retired skills were not named

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md`, "Changed existing tests"
- Finding: both are named with what they assert.
- Why it matters: a weakened check reads like a deletion.
- Suggested response: none further.
- Corroborated by: testing review

### PR-016: TR-016, issues #595 and #951 had no identity

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `test-plan.md § Inputs`
- Finding: both rows are present.
- Why it matters: a later edit would go unseen.
- Suggested response: none further.
- Corroborated by: testing review

### PR-017: TR-017, the record's count command had no `Reassessed` window

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence: `fix-commit-names-corrected-rule.md § Decision` and `§ Log`
- Finding: the record gives no command of its own and states the restart and
  the failed merge base.
- Why it matters: a reader of the record would have had a count that never
  restarts.
- Suggested response: none further.
- Corroborated by: testing review

### PR-018: A snapshot installed with the released `wfctl` mirrored the released skill set

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence: `quickstart.md`, `uvx --from "$dest" wfctl`; `test-plan.md § Cases
  C21`; `wfctl/cli.py` dropped-path check, which skips a layer installed from a
  source
- Finding: the snapshot's own wfctl runs the install, and the released
  `doctor` does not report the new mirror as dropped.
- Why it matters: the method would not have been model-invocable there.
- Suggested response: none further. `design.md` is covered by PR-019.
- Corroborated by: single reviewer

### PR-021: The `reviewing-security` edit had no paragraph to land on

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence: `spec.md § FR-010`; `plan.md § Design notes` item 11;
  `test-plan.md § Obligations O2`
- Finding: the file gets no edit.
- Why it matters: a reviewer would have read disposition rules.
- Suggested response: none further.
- Corroborated by: single reviewer

### PR-022: `code-review` Step 6's deferral rule contradicted materiality

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence: `spec.md § FR-028`; `plan.md § Design notes` item 10;
  `test-plan.md § Cases C33`
- Finding: the rule is replaced.
- Why it matters: two shipped files would have disagreed.
- Suggested response: none further.
- Corroborated by: single reviewer

### PR-023: How the escalation reaches In Flight was unspecified

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence: `spec.md § FR-023`; `data-model.md § Reassessment`;
  `test-plan.md § Cases C27`
- Finding: the line is appended at once, creating the heading or file.
- Why it matters: a restarted session could have started the count over.
- Suggested response: none further. See Assumptions challenged.
- Corroborated by: single reviewer

### PR-024: A redesign had no route to the design and records path

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence: `spec.md § FR-026`; `plan.md § Design notes` item 12;
  `test-plan.md § Obligations O39`
- Finding: the route is stated and tested.
- Why it matters: a redesign could have changed a record with only a trailer.
- Suggested response: none further.
- Corroborated by: single reviewer

### PR-025: `accepted` had two meanings

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence: `spec.md § FR-027`; `plan.md § Design notes` item 14
- Finding: the term is defined.
- Why it matters: it could have stood for taking a risk.
- Suggested response: none further. See PR-031 for two sentences that use it.
- Corroborated by: single reviewer

### PR-026: The edit list missed `fanning-out-code-review`'s description

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence: `plan.md § Design notes` item 9; `test-plan.md § Obligations O17`
- Finding: the description is listed.
- Why it matters: it triggers the skill.
- Suggested response: none further.
- Corroborated by: single reviewer

### PR-027: FR-024's steps in revise mode had nowhere to land

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence: `plan.md § Design notes` item 13
- Finding: a BLOCKER the check does not bear out goes to the user, and #1039
  owns the rest.
- Why it matters: the pass could have stalled with no explanation.
- Suggested response: none further.
- Corroborated by: single reviewer

### PR-028: FR-010 did not say which `plan-review` file

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence: `spec.md § FR-010`; `test-plan.md § Obligations O2`
- Finding: both name the command.
- Why it matters: C2 could have checked the method skill.
- Suggested response: none further.
- Corroborated by: single reviewer

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 to FR-005 | plan.md §Design notes 1, 3, 4, 14 | covered |
| FR-006, FR-022 | contracts §Grammar; plan.md §Design notes 5 | covered |
| FR-007, FR-025, FR-030 | contracts §Count; plan.md §Design notes 17 | covered |
| FR-008, FR-009, FR-026 | plan.md §Source Code, §Design notes 12 | covered |
| FR-010, FR-031 | plan.md §Project Structure, §Design notes 17 | covered |
| FR-011 to FR-015 | plan.md §Project Structure, §Design notes 9 | covered |
| FR-016, FR-017 | plan.md §Project Structure | covered |
| FR-018 | design.md §Level 3; test-plan.md C23 | covered |
| FR-019 | quickstart.md; design.md | covered |
| FR-020, FR-021 | plan.md §Project Structure, §Constraints | covered |
| FR-023 | spec.md; data-model.md | covered |
| FR-024 | plan.md §Design notes 13 | covered |
| FR-027, FR-028 | plan.md §Design notes 9, 10, 14 | covered |
| FR-029 | plan.md §Design notes 15, 16 | covered; PR-033 |
| SC-001 to SC-005 | test-plan.md C5, C7, C9, C10, C12 | covered |
| SC-006 | test-plan.md C18, C29 | covered |
| SC-007 | quickstart.md; test-plan.md C21 | covered |

## Assumptions challenged

- A reassessment line appended to In Flight survives end-session filling that
  section. `spec.md § FR-023` asserts it. The same session writes both, and no
  instruction tells it to keep an earlier line. Not verified.
- The core stays under about 150 lines while holding everything FR-027 and the
  plan's notes add. Stated as assumed in the layout record.
- The two-correction count covers only commits with a trailer. Stated, and held
  for the maintainer as E1.
- C28 compares the core's commands with the contract's. The contract is outside
  the repository, so the test can hold only a copy of its three lines.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- The count is three plain `git` commands with a stated failure reading, pinned
  to the contract by C28.
- Disposition rules stay out of the rubrics reviewers read.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
