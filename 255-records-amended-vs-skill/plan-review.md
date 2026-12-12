# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 6f511dbbbcbad23d4cf405fdff496c226747243a | technical strategy |
| spec.md | ddbc19e1263222e8196685d445754b59cc900d55 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 1cf5ab66cc1d96a61d76fdece8699f1a7b0a135c | design-record index |
| docs/architecture/amended-record-needs-new-accept.md | 25919fbd17d0e8b28bf6cbe506aad6245be9b7fd | level-2 record the plan is written against (proposed) |
| docs/architecture/drawings/amended-record-needs-new-accept-state.svg | 4f411f8d1ec7ea203568740d6f58e60f5fa5a2b2 | the record's drawing |
| research.md | ced2c3ea32888a711579aef0c18c76cca834f556 | planning evidence |
| data-model.md | a643da90aecbbb84b296de6a6ff0a4a2bff7c655 | planning evidence |
| quickstart.md | 4b43bb6c2978e79b5250a9d5aaaef5bf67051a13 | planning evidence |
| contracts/guard-output.md | 25c7b4595f8f54285bfd3344ace72234aac62016 | contract |
| test-plan.md | 21e1484017d3d26b442448546e54f13d6d4cabc3 | test plan |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | accepted record (testing policy) |
| docs/architecture/a-rule-is-expressed-as-a-check.md | 81e9a7d67301935f73a6e3b97c9b06284310879f | accepted record |
| docs/architecture/agent-accepts-own-records.md | 09131260599bf83ff07b8bd7d64a0c6897d4d68c | accepted record |
| docs/architecture/records-hold-testing-policy.md | 6ba1d02ce4b0464ca34d6211769f565cc96872f7 | accepted record |
| docs/architecture/branch-contexts-select-records.md | 06dd5c4d9c75c78add625ea1a7ec738b5b37c17c | accepted record |
| docs/architecture/accept-supersedes-predecessor.md | 0da9a3721ea6a9b812c1a9d10108d03c69d981dc | accepted record |
| plan-review.plan.md | 44b9a1f6858078041b08ccb1ae64dbb0168cb8bc | base of this re-review |

## Review scope

- Re-review: the plan copy's identity equals the earlier report's `plan.md`
  row.
- Changed since the earlier report: `plan.md §Summary` (the threat-model
  sentence), `§Technical Context` (Performance Goals), `§Constitution Check`
  (the complexity gate), and `§Project Structure` (the `test_pre_open.py` and
  `test_threat_model_skills.py` lines). Inputs whose rows no longer match, each
  re-read in full with the whole of `plan.md` reviewed against it: `spec.md`,
  `design.md`, `research.md`, `data-model.md`, `test-plan.md`, and the record.
  The drawing, `quickstart.md`, the contract, and the six accepted records
  match. The constitution is still absent.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification
- Conditional lenses: security and trust boundaries applied, since the change
  tightens the record gate and widens which records the person-only
  `wfctl arch accept` takes. Risk and recovery: the change writes no state; the
  only new write is the existing accept on more records.
- Test plan: every row of its `Inputs` table matches the file it names
  (issue #255 not re-hashed).
- Existing code inspected: `wfctl/arch/_records.py` (`needs_reaccept`,
  `_log_entries`, `_every_log_entry`, `_section_bounds`),
  `wfctl/_record_gate.py` (`touched`, `_status`, `contradictions`,
  `unaccepted`, `refusal`), `tests/test_pre_open.py` (`SHIPPED`, the pinned
  check list), `tests/test_threat_model_skills.py` (the "needs a superseding
  record" assertion), and
  `wfctl/agents/skills/architecture-decisions/references/threat-model.md`
  (§Codes and markers, §When the control already has a threat model).
- Corpus checks, run with `uv run python` over every `*.md` directly under
  `docs/architecture/`: all 436 non-dated lines under a `## Log` heading are
  indented and sit directly under a dated line or its continuation; no
  continuation is unindented, none follows a blank line, and no dated line uses
  one space after the date. So R3's entry rule reads every hand-written entry
  in the corpus as one entry. A search of `wfctl/agents/` for "immutable",
  "isn't edited", and "never edited" finds the retired rule only in the four
  skills and one reference the plan names. `uv run wfctl arch check-accept
  amended-record-needs-new-accept` passes.
- Reviewers: the lenses above, run in sequence by one agent in a fresh context
- Plan copy: the worktree guard refuses `cp` into the spec folder, so
  `plan-review.plan.md` was written with the Write tool from the exact bytes
  read, after this review diffed the earlier copy as its base. Its identity
  was checked and equals the `plan.md` row above.

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 1

No BLOCKER findings identified in this review. PR-013 is fixed: FR-013, US3
scenario 2, SC-005, R7, the record's Consequences, and C16 now all keep added
codes on the supersede path, which agrees with FR-017, the record's Decision,
and `reviewing-security` step 2. PR-010, PR-014, PR-015, and PR-016 are fixed
as well, so every earlier finding is now fixed. The one new MINOR finding,
PR-017, is an edge of PR-014's fix: an indented line appended under the trunk's
last `Log` entry passes, while the same line under an earlier entry is a
rewritten `Log`, and no artifact says which outcome is meant.

## Findings

### PR-001: A record listed as awaiting the user's accept can't be accepted with `wfctl arch accept`

- Priority: BLOCKER
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md` FR-015; `research.md §R6`; `data-model.md §Outcomes`.
  - Record `§Decision` paragraph 3 and `§Must let through` L7.
  - `test-plan.md` O26, O27, C22, C23.
- Finding: Fixed in an earlier round, and unchanged since.
- Why it matters: The user can clear every refusal the gate prints.
- Suggested response: None.
- Corroborated by: requirements and traceability, adversarial implementation
  and verification

### PR-002: `opening-a-change` keeps telling the agent an unaccepted record is a proposed one, and has no entry for the new fix refusal

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md` FR-018; `research.md §R9`; record `§Consequences` bullet 2.
  - `plan.md §Project Structure`; `test-plan.md` O34, C15.
- Finding: Fixed in an earlier round, and unchanged since.
- Why it matters: The agent meets the new refusals at that step.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-003: The plan doesn't say whether an accepted record's threat model can be amended, and two skills still say it can't

- Priority: MAJOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `research.md §R7`; `spec.md` FR-013 and FR-017; record `§Decision`
    paragraph 4.
- Finding: Fixed. With PR-013 now fixed, the answer has no conflicting
  requirement left.
- Why it matters: The security bar has one rule in the spec, the record, and
  `reviewing-security`.
- Suggested response: None.
- Corroborated by: architecture and boundaries, security and trust boundaries

### PR-004: The plan rewrites `testing-strategy` and `software-design-decisions` without reconciling an accepted record or the level-3 gap

- Priority: MAJOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `spec.md` FR-019; `research.md §R8`; record `§Consequences` bullet 3.
- Finding: Fixed in an earlier round, and unchanged since.
- Why it matters: Neither skill allows an amendment where no check reads it.
- Suggested response: None.
- Corroborated by: architecture and boundaries

### PR-005: The `Log` comparison counts commented and undated lines that the other `Log` readers ignore

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md §R3`, `§R4`; `spec.md` FR-016; record T11 and T13;
    `test-plan.md` C24 and C25.
- Finding: Fixed in an earlier round, and unchanged since.
- Why it matters: The gate and the accept read the same words.
- Suggested response: None.
- Corroborated by: security and trust boundaries

### PR-006: "Decision text" names a different thing than the exported `decision_text`

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md §Key Entities`, `research.md §R3`, `data-model.md §Derived
    values`: "agreed text", named `agreed_text`.
- Finding: Fixed.
- Why it matters: An implementer won't reach for the lead-paragraph function.
- Suggested response: None.
- Corroborated by: adversarial implementation

### PR-007: SC-004 traces to one synthetic record, not the 35 records it names

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `spec.md` SC-004 now covers an entry "on one line or wrapped";
    `test-plan.md` C26 appends both forms to every record under the arch root.
- Finding: Fixed, now for the wrapped form too.
- Why it matters: The corpus is checked, not one fixture.
- Suggested response: None.
- Corroborated by: adversarial implementation and verification

### PR-008: Existing assertions that the change breaks aren't in the plan

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `plan.md §Project Structure` test tree; `test-plan.md` O33, C4, C14.
- Finding: Fixed.
- Why it matters: Each changed assertion is listed under the case that
  changes it.
- Suggested response: None.
- Corroborated by: adversarial implementation and verification

### PR-009: The test plan doesn't cover the retired wording, the refusal order, or the guard side of SC-003

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C7 (O31), C27 (O32), C14.
- Finding: Fixed.
- Why it matters: The contract's order and wording are tested.
- Suggested response: None.
- Corroborated by: adversarial implementation and verification

### PR-010: The plan's git-call count for the guard is too low

- Priority: MINOR
- Category: Assumption Challenge
- Status: fixed
- Evidence:
  - `plan.md §Technical Context` Performance Goals and `research.md §R5` Cost
    now give `touched` as 1 + 2n calls, `merge-base` twice, 6n reads in the
    two checks, and about 27 extra calls for n = 3.
  - `wfctl/_record_gate.py` `touched`: one `git diff --name-only`, then per
    record one `git diff` and one `git show`, which is the 1 + 2n the plan
    states.
- Finding: Fixed. The enumeration and the total now agree with each other and
  with the code.
- Why it matters: The stated budget is the figure a later change compares
  against.
- Suggested response: None.
- Corroborated by: architecture and boundaries

### PR-011: Deleting an accepted record is in neither threat model list

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - Record `§Accepts` T12; `spec.md §Edge Cases`; `data-model.md` state
    transitions.
- Finding: Fixed.
- Why it matters: The threat model's lists name the largest such change.
- Suggested response: None.
- Corroborated by: security and trust boundaries

### PR-012: Two smaller inconsistencies among the planning artifacts

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `contracts/guard-output.md`, last paragraph; `spec.md §Edge Cases`;
    `test-plan.md` O35 and C21.
- Finding: Fixed.
- Why it matters: The exact strings are settled.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-013: FR-013 lets an accepted record gain threat-model codes without a successor, and FR-017 says a changed threat model needs one

- Priority: BLOCKER
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md` FR-013 now requires the threat model reference to "keep sending
    a changed threat model, including codes added to its lists, to a
    superseding record", with the security reviewers' bar as the reason. US3
    scenario 2 says the same, and SC-005 no longer has a codes clause.
  - `spec.md` FR-017, record `§Decision` paragraph 4, and record
    `§Threat model, Defends against` paragraph 4 keep every change to the
    section on the supersede path.
  - `research.md §R7` now names the codes line in `threat-model.md §Codes and
    markers` and records adding codes only as an alternative it set aside, with the
    reason that it would need a carve-out in `reviewing-security` step 2.
  - Record `§Consequences` bullet 1 and `design.md §MVP Scope` item 1 say the
    reference keeps a changed threat model, codes included, on the supersede
    path.
  - `plan.md §Summary` and `§Project Structure` (`threat-model.md # item 2
    and the codes line`; `test_threat_model_skills.py` keeps the supersede
    assertion); `test-plan.md` O17 and C16 keep "needs a superseding record"
    and add the bar reason and the removal of "edits accepted text" and
    "immutable".
  - `wfctl/agents/skills/architecture-decisions/references/threat-model.md`
    line 162 ("edits accepted text, which needs a superseding record") and
    line 252 ("an accepted record is immutable") are the two sentences FR-013
    and SC-005 target, and the new wording keeps the substring C16 asserts.
- Finding: Fixed. The requirements, the record, the research, the plan, and
  the test plan now give one answer: an added code is a change to the threat
  model and goes to a superseding record, so the security reviewers' rule
  needs no second case.
- Why it matters: The codes line, C16, and the security reviewers now agree.
- Suggested response: None.
- Corroborated by: requirements and traceability, security and trust
  boundaries

### PR-014: A wrapped `Log` entry reads as an edit to the agreed text

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `spec.md` FR-016 and `§Key Entities`: an indented line directly under a
    dated line belongs to that entry, so a wrapped entry isn't an edit.
  - `research.md §R3` and `data-model.md §Derived values`: an entry is a dated
    line plus the indented lines directly under it, and the prefix check still
    reads every raw line, so a changed continuation of a trunk entry is a
    rewritten `Log`.
  - Record `§Must let through` L3 covers an entry "wrapped onto indented
    lines", and `§Consequences` bullet 5 says so.
  - `test-plan.md` O36, C26 (the wrapped form over the corpus), and C28.
  - Corpus check: every one of the 436 continuation lines under a `## Log`
    heading is indented directly under a dated line or its continuation.
- Finding: Fixed. A hand-written wrapped `implemented` or `retired` entry is
  no longer refused, and the rule reads the whole corpus. PR-017 notes one
  position the new rule leaves undefined.
- Why it matters: The refusal no longer sends the agent to an amendment nobody
  needed.
- Suggested response: None.
- Corroborated by: adversarial implementation and verification

### PR-015: Three accepted records still give "an accepted record isn't edited" as a reason

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - Record `§Consequences` bullet 4 names `records-hold-testing-policy.md`,
    `branch-contexts-select-records.md`, and
    `accept-supersedes-predecessor.md`, says their rules stand and that this
    branch leaves them unedited since each amendment would need its own
    accept, and names the one claim that no longer holds: that an older
    record can't gain a `governs` field.
  - `research.md §R8` records the same, and no longer cites
    `records-hold-testing-policy.md` as the testing policy's reason; FR-019
    gives the bar reason instead.
- Finding: Fixed, by the second of the two responses the earlier report
  offered. An agent reading `wfctl arch context` still sees the old reason in
  those three records, and the new record, once accepted, says which part of
  them no longer holds.
- Why it matters: The disagreement is now stated in a record rather than left
  for a reader to find.
- Suggested response: None.
- Corroborated by: architecture and boundaries

### PR-016: Small inaccuracies in the plan and the test plan

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `test-plan.md` O33 and C14: the pinned four-name list changes to the five
    names, and the two-name `SHIPPED` tuple gains `record-unlogged-edit`;
    `plan.md §Project Structure` says the same. `tests/test_pre_open.py` line
    105 holds the two-name tuple and line 205 the four-name list.
  - `test-plan.md §Assumptions`: "four skills and one skill reference".
  - `plan.md §Constitution Check`: names `amendment_problems`, `agreed_text`,
    `_amended_since_accept`, `needs_reaccept`, and `_record_changes`.
  - `spec.md §Validation Strategy` names `test_amendment_records.py` and
    `test_arch_accept.py`.
- Finding: Fixed. Each of the four statements now matches the plan.
- Why it matters: None of them now misleads an implementer.
- Suggested response: None.
- Corroborated by: requirements and traceability

### PR-017: An indented line appended under the trunk's last `Log` entry passes, and the same line under an earlier entry is a rewritten `Log`

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `spec.md` FR-016: "An indented line directly under a dated line belongs to
    that entry". FR-004: a fix problem "when the trunk's `Log` lines aren't
    the first lines of the branch's `Log`, unchanged and in order".
  - `research.md §R3` and `data-model.md §Derived values`: the agreed text
    leaves out each entry, a dated line plus the indented lines directly under
    it; the added lines are the head's raw lines after the base's, when the
    base's are a prefix.
  - `research.md §R3`: "a changed continuation line of a trunk entry is a
    rewritten `Log`"; `test-plan.md` O36 and C28 cover that case and a wrapped
    entry the branch appends, and nothing else about continuations.
  - Record `§Must keep catching` T6 ("A `Log` line the trunk had, changed or
    deleted on the branch") and `§Must let through` L3.
- Finding: Under the stated rules, a branch that appends an indented line
  directly after the trunk's last `Log` entry, such as under the user's last
  `accepted` line, keeps the trunk's lines as a prefix, leaves the agreed text
  unchanged (the line belongs to the trunk's entry), and adds no word, so it
  passes. The same line inserted under any earlier trunk entry breaks the
  prefix and is `log-rewritten`. Either way the branch has extended an entry
  the trunk already had, and no artifact says whether that is an append (L3)
  or a change to a trunk `Log` line (T6).
- Why it matters: An implementer has to pick an outcome, and the one the
  rules give by default depends on the entry's position. The risk is small:
  the agreed text is unchanged, a hand-written `accepted` line is already an
  accepted limit (S1), and the PR diff shows the line. But an extension of the
  user's `accepted` entry reads in the record as part of their accept.
- Suggested response: State the outcome in `research.md §R3` or `§R4`. For
  example, an added run that starts with an indented line extends a trunk
  entry and is `log-rewritten`, which matches T6 and the middle-entry case.
  Or say that it passes and why. Add the case beside C28 either way.
- Corroborated by: adversarial implementation and verification, security and
  trust boundaries

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | research.md §R2, §R3; data-model.md | covered |
| FR-002 | data-model.md `unlogged`; contract | covered |
| FR-003 | research.md §R3 | covered |
| FR-004 | research.md §R4; data-model.md `log-rewritten` | covered; PR-017 |
| FR-005 | data-model.md `edited-superseded`; contract | covered |
| FR-006 | research.md §R4, §R6; data-model.md `awaiting` | covered |
| FR-007 | contract, last line | covered |
| FR-008 | research.md §R3 | covered |
| FR-009 | data-model.md §Outcomes; research.md §R2 | covered |
| FR-010 | research.md §R2 | covered |
| FR-011 | research.md §R5; contract §Pre-open check names | covered |
| FR-012 | plan.md §Summary, §Project Structure | covered |
| FR-013 | plan.md §Summary, §Project Structure; research.md §R7 | covered |
| FR-014 | plan.md §Summary; record §Decision | covered |
| FR-015 | plan.md §Summary; research.md §R6; data-model.md | covered |
| FR-016 | research.md §R3, §R4; data-model.md §Derived values | covered; PR-017 |
| FR-017 | plan.md §Summary; research.md §R7 | covered |
| FR-018 | plan.md §Summary; research.md §R9 | covered |
| FR-019 | plan.md §Summary; research.md §R8 | covered |
| SC-001 | test-plan.md C1 to C7, C24, C25 | covered |
| SC-002 | test-plan.md C8 to C13, C22, C28 | covered |
| SC-003 | test-plan.md C14, C27 | covered |
| SC-004 | test-plan.md C26 | covered, one-line and wrapped |
| SC-005 | plan.md §Project Structure; test-plan.md C15, C16 | covered |

## Assumptions challenged

- The merge base `trunk...head` is the trunk's version of each record wherever
  the gate runs. Unchanged: it holds as far as the local trunk ref holds, as
  for `touched` today.
- No accepted record changes state when `needs_reaccept` widens (research R6).
  Checked against the corpus in the earlier round; no record has changed since.
- A hand-written `Log` entry is either one line or a dated line with indented
  continuations directly under it. Now explicit in FR-016 and R3, and checked:
  all 436 continuation lines in the corpus have that shape.
- Frontmatter fields other than `status` belong to the agreed text and no
  workflow edits one by accident. `_set_status` rewrites only the status line
  and appends one line, so the supersede and accept writes hold it.

## Reviewer disagreement

- None identified.

## Strengths worth preserving

- `research.md §R7` now records adding codes only as an alternative set aside
  with its cost, so the next author who wants it finds the reason it was
  turned down rather than a silent rule.
- The record's `§Consequences` bullet 4 names the three accepted records whose
  stated reason this branch retires, and the one claim in them that no longer
  holds, without amending them into three more accepts.
- `research.md §R3` keeps the prefix check reading raw lines while the agreed
  text drops wrapped entries, so a hand-wrapped append passes and a rewritten
  continuation of a trunk entry still fails.
- `research.md §R6` puts the gate's `awaiting` and the accept's
  `needs_reaccept` on one function, so the two can't drift again.
- The record's three lists and its drawing agree code for code, and
  `wfctl arch check-accept` passes on it.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
