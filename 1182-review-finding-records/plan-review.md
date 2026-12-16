# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | 8530a935599ccec2cafe87c796a2a101af279409 | technical strategy |
| spec.md | adb1511408d3e386cc83c5979a411b639b8cd1fe | requirements |
| design.md | fb2218b0a4c3766cb6e2188b90b312b1f88479a8 | design-record index |
| research.md | bbe596a6279d2c9d571a9c9dab426d070a6a83d1 | planning evidence |
| data-model.md | 5faf2afbe45b216b2cf1de9cd778b7ae5d71fa1d | data model |
| contracts/round-records.md | 429964464bf963536eba867167b27a551d9ef0ea | contract |
| quickstart.md | d0da706a6daee112cdc2cde469eebf2aa5df4151 | walkthrough |
| scans/clarify.md | 4f9acb59738779102abe921f9a52725fbc99e056 | planning evidence |
| test-plan.md | 10265138b0e9411fe3fac8fd26fd04331775b400 | test plan |
| testing-review.md | 8ca46f666ffa972fda23a257d81481800c68773b | testing review |
| docs/architecture/finding-records-beside-reports.md | bfa1aa83df44ba69853f61570b8b6918e81b8784 | accepted record |
| docs/architecture/design/1182-round-records-follow-report.md | 437c95b544dca7a4c14c29945017ee9e42a4617a | design record, proposed |
| docs/architecture/design/1182-undecided-findings-readiness-line.md | bbc2562f29d8e09eb2381a735f30de947cbcc01e | design record, proposed |
| docs/architecture/readiness-is-not-a-step-state.md | 13b04260a9091492fd9444c4bf86284cd33c8026 | architecture record, proposed |
| plan-review.plan.md | 8530a935599ccec2cafe87c796a2a101af279409 | base of this re-review |
| .specify/memory/constitution.md | absent | constitution |

## Review scope

- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation and verification, risk, dependency and
  feasibility, scope and simplicity
- Conditional lenses: security and reliability applied, since the records hold
  security findings in a folder wfctl pushes
- Changed since the earlier report: nothing in `plan.md`, so its diff is empty
- Changed inputs, each read in full with the whole plan reviewed against it:
  `test-plan.md` and `testing-review.md`. Every other input matches its earlier
  identity
- Existing code inspected: none beyond what the earlier reviews read
- Testing findings: PR-034 carries TR-025 at the testing review's priority
- Reviewers: the lenses above, run in sequence by one agent

## Summary

BLOCKER: 0
MAJOR: 0
MINOR: 1

No BLOCKER findings identified in this review. PR-001 to PR-033 are fixed. The
one open finding, PR-034, is carried from the testing review and asks for one
detail in a test case.

## Findings

### PR-001: No case runs the disposition rules on a round

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations`: FR-012 appears only in O2, which covers `escalated` alone, and FR-010 only in O11, which covers the accepted `doc` fix
  - `spec.md §FR-010` and `§FR-012`: a fix names a commit or `doc` evidence, and the other disposition rules apply unchanged
- Finding: In the first review: Carried from TR-001. No case shows a round refusing a fix with neither a commit nor `doc` evidence, or any other disposition rule FR-012 keeps.
- Why it matters: A recorder that stores `applied` with `code` evidence and no commit passes every case, and the record then counts a fix nobody can trace.
- Suggested response: Fixed by `test-plan.md` O22, C33, and C34, which run the disposition rules on a round.
- Corroborated by: testing review

### PR-002: No case identifies `test-plan.md` by its planned part

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C17 and C19: both use a plan edit
  - `spec.md §FR-011`: `test-plan.md` is identified by its planned part
  - `research.md §R5`: the whole file's hash always differs from the one reviewed
- Finding: In the first review: Carried from TR-002. No obligation or case records a fix to `test-plan.md`.
- Why it matters: Code that hashes the whole file passes every case, accepts an unchanged test plan as a fix, and refuses the identity the skill tells the agent to compute.
- Suggested response: Fixed by `test-plan.md` O23, C35, and C36, which use the planned part for both reviews.
- Corroborated by: testing review

### PR-003: No obligation covers recording over a damaged round file

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Failure families` P10: names C24 and C27 only, which cover measurement and status
  - `spec.md §Edge Cases`: a round file that no longer parses makes recording refuse
- Finding: In the first review: Carried from TR-003. Recording reads the latest round to number, keep, and link entries, and no case damages that file first.
- Why it matters: Code that treats the damaged file as absent and overwrites it loses the stored decisions and passes every case.
- Suggested response: Fixed by `test-plan.md` O24 and C37, with P10 listing C37.
- Corroborated by: testing review

### PR-004: O6 checks at unit level that nothing is written

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O6 and cases C9 to C11: level `unit`
  - `plan.md §Structure`: `read_findings` refuses and `record_round` writes
  - `spec.md §FR-005`: a refusal writes nothing
- Finding: In the first review: Carried from TR-004. A unit test of the reader cannot see a file being written or the command's own refusal.
- Why it matters: The recorder could write a partial round, or the command print a traceback, with every case passing.
- Suggested response: Fixed by `test-plan.md` O25 and C38, at integration level.
- Corroborated by: testing review

### PR-005: O10 and C16 leave out two kinds of link

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O10 and case C16: accept only a link to an earlier ID
  - `spec.md §FR-009`: `same_as` names another ID of the same review, in this round or an earlier one
- Finding: In the first review: Carried from TR-005. No case names an unknown ID or the other review's ID, and none links within one round.
- Why it matters: A dangling link could be stored, or a duplicate inside one round refused, with every case passing.
- Suggested response: Fixed by `test-plan.md` O10 and C16. PR-031 covers the narrower gap this left.
- Corroborated by: testing review

### PR-006: No case has three rounds

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C14 and C15: two rounds each
  - `spec.md §FR-008`: the entry links to the latest earlier one
- Finding: In the first review: Carried from TR-006. With two rounds, the first earlier entry and the latest are the same one.
- Why it matters: Code that always links to round 1 passes.
- Suggested response: Fixed by `test-plan.md` C14, which now has three rounds.
- Corroborated by: testing review

### PR-007: No obligation covers a report overwritten after recording

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O14 and case C22: say nothing about the overwritten report
  - `spec.md §Edge Cases`: such a round still counts in measurement
  - `wfctl/evidence/_measure/_sources.py`, `finding_records`: marks a table `partial` when a report changed
- Finding: In the first review: Carried from TR-007. The existing reader gives the opposite answer for code review.
- Why it matters: Reusing the rule unchanged makes every round but the last read as partial.
- Suggested response: Fixed by `test-plan.md` O14 and C22, and by `plan.md §Measurement` item 4, which counts an overwritten round as measured.
- Corroborated by: testing review

### PR-008: No case mixes recorded and unrecorded rounds

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C22 and C23: all rounds recorded, or none
  - `spec.md §User Story 4`: its independent test has one of each
  - `research.md §R4`: rounds match passes by time
- Finding: In the first review: Carried from TR-008. Matching a round to its pass is not shown.
- Why it matters: Code that matches by position passes both cases and credits round 2's counts to an unrecorded first pass.
- Suggested response: Fixed by `test-plan.md` O26 and C39. PR-029 covers a damaged file beside a readable one.
- Corroborated by: testing review

### PR-009: No status case has a round file from an earlier report

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C26 and C27: no file, or an unreadable one
  - `spec.md §FR-017`: a report with no matching round counts every open MAJOR as undecided
- Finding: In the first review: Carried from TR-009. No case records round 1, changes the report, and reads status before round 2 is recorded.
- Why it matters: Code that reads the latest round without comparing its hash reads `met` from old decisions.
- Suggested response: Fixed by `test-plan.md` C27 and P6.
- Corroborated by: testing review

### PR-010: C20 does not test where the opt-in is read from

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Failure families` P5 and case C20: only contrast two trunk settings
  - `docs/architecture/finding-records-beside-reports.md §Must keep catching` W9 and W10
  - `spec.md §FR-013`
- Finding: In the first review: Carried from TR-010. No case turns the setting on from the branch or makes the trunk unreadable.
- Why it matters: A report form that reads the branch's setting, or stores details when the trunk read fails, passes C20.
- Suggested response: Fixed by `test-plan.md` C20 and P5.
- Corroborated by: testing review

### PR-011: No check covers SC-005

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Assumptions` and `§Completion criteria`: neither cites SC-005
  - `spec.md §SC-005`: the command reads at least 87 of the 88 stored reports
- Finding: In the first review: Carried from TR-011. The stored reports are assumed to represent the formats, and nothing runs the shipped reader over them.
- Why it matters: A reader that refuses a form real reviewers use passes the fixtures.
- Suggested response: Fixed by `test-plan.md` O27 and C40, and by `quickstart.md §Stored reports (SC-005)`.
- Corroborated by: testing review

### PR-012: The walkthrough covers one review round only

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C30: one round of `/plan-review`
  - `plan.md §Instructions` items 1 and 4: recording after a revise run, and the no-spec route
- Finding: In the first review: Carried from TR-012. Neither the recording after a revise run nor the no-spec route is exercised.
- Why it matters: An agent could skip the step that records decisions, or be unable to follow it, and the walkthrough passes.
- Suggested response: Fixed by `test-plan.md` C29 and C30, and by `quickstart.md §Walkthrough` steps 6 and 7.
- Corroborated by: testing review

### PR-013: No fixture holds a fixed finding with no disposition

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C22 and C26
  - `spec.md §Clarifications`: such a finding counts as fixed
- Finding: In the first review: Carried from TR-013. The cases do not say their fixtures hold one.
- Why it matters: The clarified answer might not be shown.
- Suggested response: Fixed by `test-plan.md` C22 and C26.
- Corroborated by: testing review

### PR-014: C18 does not name the outside paths it tries

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C18 and `§Failure families` P1
- Finding: In the first review: Carried from TR-014. The forms are left open, and a `ref` with no identity is not listed.
- Why it matters: A test of one form could miss the others.
- Suggested response: Fixed by `test-plan.md` C18 and P1.
- Corroborated by: testing review

### PR-015: C22 does not name the measurement keys

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C22
  - `data-model.md §Round file`: the group is the report's file name
- Finding: In the first review: Carried from TR-015. The case does not say that a custom group named `testing-review` stays separate.
- Why it matters: The reason for the key is shown only by luck.
- Suggested response: Fixed by `test-plan.md` C22.
- Corroborated by: testing review

### PR-016: C23 and C32 do not address the changed reason

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C23 and C32
  - `plan.md §Measurement` item 3: the reason becomes `not-recorded`
- Finding: In the first review: Carried from TR-016. An existing test asserts `no-run-folder`, which the contract changes.
- Why it matters: A test listed as reused fails once the contract is met.
- Suggested response: Fixed by `test-plan.md` C23 and C32.
- Corroborated by: testing review

### PR-017: The completion criteria omit the reused tests and checks

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Completion criteria`
  - `spec.md §Validation Strategy`
- Finding: In the first review: Carried from TR-017. C32, `uv run wfctl verify`, and `uv run wfctl doctor` are not listed.
- Why it matters: A reader cannot tell that they have to pass.
- Suggested response: Fixed by `test-plan.md §Completion criteria`.
- Corroborated by: testing review

### PR-018: Escalations omits the record file's location

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Escalations`: "None."
  - `design.md §Open Questions`: the maintainer decides the name and location
- Finding: In the first review: Carried from TR-018. The open decision is not listed.
- Why it matters: If the maintainer picks another place, C12 and the walkthrough check the wrong path.
- Suggested response: Fixed by `test-plan.md §Escalations` E1.
- Corroborated by: testing review

### PR-019: A security fix made by a plan edit has no accepted form

- Priority: BLOCKER
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §FR-010`: `applied` and `accepted` name a commit or `doc` evidence whose ref is `<file> <identity>`
  - `spec.md §FR-013`: a security finding follows the existing withholding rule
  - `docs/architecture/finding-records-beside-reports.md §Consequences`: when wfctl withholds, it refuses the evidence ref
  - `wfctl/evidence/_findings.py`, `_rule_problems`: reports a problem for any withheld field that is given, and for `applied` with no commit
  - `plan.md §wfctl/evidence/_findings.py` item 2: adds only a switch that lets a `doc` ref stand in for a commit
- Finding: In the first review: While the trunk has not opted in, which is the default, an `applied` security finding fixed in the plan is refused with its ref and refused without it. The plan does not say which rule yields. For commits, the existing rule takes the SHAs, checks them, and stores a count. Nothing equivalent is stated for a document identity, and `data-model.md §Entry` only says the ref is absent when withheld.
- Why it matters: The choice is a disclosure rule. One guess leaves the fix unrecordable, and another stores the identity of the fixed plan beside a security mark, which the accepted record avoids for commit SHAs.
- Suggested response: Fixed by `spec.md §FR-013`, `plan.md §wfctl/evidence/_findings.py` item 2, and the contract's rule 4: the identity is checked and only the kind `doc` is stored. A later recording leaves the finding out and keeps its decision.
- Corroborated by: requirements and traceability, security and reliability

### PR-020: Test plan fixes have no recording step before their report is overwritten

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §Instructions` item 1: records after the scan section, and after a revise run edits the plan
  - `wfctl/agents/commands/plan-review.md §1` and `§4` item 6: a BLOCKER citing only the test plan chooses a review, which runs `/test-planning` first
  - `wfctl/agents/commands/plan-review.md §6`: the testing reviewer then rewrites `testing-review.md`
  - `spec.md §FR-019`
- Finding: In the first review: The usual fix for a testing finding happens inside the next review run, between `/test-planning` and the testing reviewer. Neither recording point falls there. The no-spec route has the same order, where one refinement is followed by a reassessment. A revise run that declines every BLOCKER and edits nothing also has no recording point.
- Why it matters: By the scan section, the report has changed, so the fix can no longer be recorded on the round that raised it. That round reads undecided and the next shows `fixed` with no disposition, so testing review corrections go missing from the yield counts.
- Suggested response: Fixed by `spec.md §FR-019` and `plan.md §Instructions` items 1 and 4, which add a second recording point before a reviewer overwrites a report, on both routes, covering a run that declined every finding.
- Corroborated by: adversarial implementation and verification

### PR-021: A plan review round cannot recognize an unchanged test plan

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `spec.md §FR-011`: the identity is not the one the report lists, and `test-plan.md` is identified by its planned part
  - `wfctl/agents/commands/plan-review.md §4` item 6 and `.agents/skills/plan-review/SKILL.md §2`: the plan review report records `test-plan.md` by its whole-file hash
  - `plan.md §wfctl/_plan_review.py`: `reviewed_identities` returns the report's rows as written
- Finding: In the first review: In a plan review report, the `test-plan.md` row is the whole file, so the planned part never equals it. In a testing review report, the row is named `test-plan.md (planned part)`, so a lookup by file name finds nothing. The plan defines neither mapping.
- Why it matters: Every testing finding is carried into the plan review, and its fix cites the test plan. wfctl would store an unedited test plan as the fix, which FR-011 exists to refuse.
- Suggested response: Fixed by `spec.md §FR-011` and `plan.md §wfctl/_plan_review.py`: both reviews compare with the planned-part row of `testing-review.md`.
- Corroborated by: requirements and traceability, adversarial implementation and verification

### PR-022: A damaged round file has no time to match it to a pass

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `contracts/round-records.md §Measurement`: a file that does not parse reads `unavailable` with `unparsable`
  - `plan.md §Measurement` item 3 and `research.md §R4`: a round matches a pass by `recorded_at`
  - `wfctl/evidence/_measure/_sources.py`, `finding_records`: skips a table with no time, after falling back to `run.json`
  - `wfctl/evidence/_measure/_records.py`, `_UNTIMED` and `merge`: an untimed `finding-table` reads back as a damaged line, and a stored record stays when no new one replaces it
- Finding: In the first review: A round has no `run.json`, so an empty or truncated file gives no time. Following the existing reader skips it, and storing it without a time makes the records file report a damaged line.
- Why it matters: If an earlier collection stored the round, skipping the file leaves those counts reading as measured, against FR-015. If it did not, the pass reads `not-recorded` instead of the contract's reason.
- Suggested response: Fixed by `plan.md §Measurement` item 3 and `research.md §R4`: a damaged file takes its modification time, a readable round wins, and its stored findings leave the group totals.
- Corroborated by: adversarial implementation and verification

### PR-023: The command wrapper is not granted the recording command

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: fixed
- Evidence:
  - `wfctl/agents/commands/plan-review.md` frontmatter: `allowed-tools` lists no `wfctl review findings`
  - `tests/test_plan_review_skill.py`, `test_the_command_is_granted_every_command_it_tells_the_agent_to_run`: the list is a ceiling on the whole turn, checked against a fixed set of grants
  - `plan.md §Instructions` item 1: adds the instruction and names no grant
- Finding: In the first review: The plan tells the agent to run a command the wrapper does not allow, and the existing test would not notice because its list is written by hand.
- Why it matters: An unattended `/plan-review` stops at a permission prompt or skips the recording, so User Story 6 fails on the route it is written for.
- Suggested response: Fixed by `plan.md §Instructions` items 1 and 4, which add the grant to the wrapper, the design passes, and the test's list.
- Corroborated by: adversarial implementation and verification, dependency and feasibility

### PR-024: The allowed-values table drops a bad field instead of refusing it

- Priority: MINOR
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `plan.md §Measurement` item 2: `status` goes through the same table of allowed values
  - `wfctl/evidence/_measure/_sources.py`, `_finding`: leaves out a field whose value is not allowed and keeps the entry
  - `contracts/round-records.md §Measurement`: `invalid-entry`
- Finding: In the first review: An entry with an unknown `status` would count as neither open nor fixed, and one with an unknown `disposition` would read as undecided. The contract calls the round unavailable.
- Why it matters: A hand-edited file gives wrong counts marked as measured.
- Suggested response: Fixed by `plan.md §Measurement` item 2, which makes the whole round `invalid-entry`.
- Corroborated by: single reviewer

### PR-025: A bare `same_as` ID can name two entries

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md §FR-009`: the ID may be in this round or an earlier one
  - `contracts/round-records.md §Table`: `same_as` is a bare ID such as `PR-004`
  - `wfctl/evidence/_measure/_summary.py`, `_counts`: a link to the same run is a duplicate, and one to an earlier run is a repeat
- Finding: In the first review: A re-review carries every earlier finding forward, so `PR-004` is usually in both this round and the last. The artifacts do not say which entry the link stores.
- Why it matters: The distinct count is the same either way, but the split between repeated and duplicate findings changes.
- Suggested response: Fixed by `spec.md §FR-009` and `contracts/round-records.md §Evidence for a document fix`: the latest earlier round wins.
- Corroborated by: single reviewer

### PR-026: The readiness line reads a step state

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: fixed
- Evidence:
  - `plan.md §Status`: the line asks the `plan_review` reader whether the pass is `done`
  - `docs/architecture/readiness-is-not-a-step-state.md §Decision` (proposed): no fact is derived from any step state
  - `wfctl/_evidence.py`, `facts`: its docstring repeats the constraint and fixes the count at four
  - `tests/test_report_verbs.py`: asserts four facts, and the plan does not list the file
- Finding: In the first review: The plan and its design record cite that separation as support, but do not say the new line departs from this part of it. The cited record is still proposed, so nothing binding is broken.
- Why it matters: The next reader of `facts` finds a stated rule the code no longer follows.
- Suggested response: Fixed by `plan.md §Status` and the readiness design record: the line reads no step state. The docstring and both tests are listed to change.
- Corroborated by: architecture and boundaries

### PR-027: Counts across rounds are not defined

- Priority: MINOR
- Category: Missing Information
- Status: fixed
- Evidence:
  - `contracts/round-records.md §Measurement`: `findings.groups` gains both reports "with the same counts"
  - `wfctl/evidence/_measure/_summary.py`, `_findings` and `_security`: sum every entry of a group, and key security counts by `slot`, which a round entry lacks
  - `plan.md §Measurement` item 4
- Finding: In the first review: Summed over rounds, a finding left undecided in round 1 and decided in round 2 still adds one undecided. The contract does not say whether that is intended, whether `by_disposition` includes `fixed` findings, or what the per-slot security key is for a round.
- Why it matters: A reader could take the total for the findings still undecided now.
- Suggested response: Fixed by `spec.md §FR-020`, `plan.md §Measurement` item 4, and `contracts/round-records.md §Measurement`, which define the totals and leave rounds out of the per-slot security counts.
- Corroborated by: single reviewer

### PR-028: No case covers a document fix when no row names the file

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O12 and O23, and cases C17, C18, C35, and C36: each has a reviewed identity to compare with
  - `spec.md §FR-011`: if no row names the file, wfctl checks only that the identity is current
- Finding: In the earlier review: Carried from TR-019. The second outcome of FR-011 has no obligation or case.
- Why it matters: Code that crashes or refuses there passes every case, and a fix to an unlisted spec folder file can't be recorded.
- Suggested response: Fixed by `test-plan.md` O29 and C43, which store a current identity for an unlisted file and refuse a stale one.
- Corroborated by: testing review

### PR-029: No case has a damaged and a readable round in one window

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C24 and C39: neither has both files in one window
  - `plan.md §Measurement` item 3 and `research.md §R4`: a readable round in the same window wins
- Finding: In the earlier review: Carried from TR-020. The rule that limits a wrong match by modification time is not shown.
- Why it matters: Code that takes the latest file reads a recorded pass as unavailable, and every case passes.
- Suggested response: Fixed by `test-plan.md` O30 and C44, which put a damaged file in a recorded pass's window. PR-034 covers the narrower gap this left.
- Corroborated by: testing review

### PR-030: O28 and C41 show one outcome of FR-020

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O28 and case C41: undecided in round 1, then decided
  - `spec.md §FR-020` and `contracts/round-records.md §Measurement`: `fixed` and `undecided` count each ID once, by its latest recorded round
- Finding: In the earlier review: Carried from TR-021. No case has a finding `fixed` in two rounds, or one decided in round 1 and undecided in round 2.
- Why it matters: Code that adds up `fixed` over rounds, or treats a decision in any round as final, passes.
- Suggested response: Fixed by `test-plan.md` O28 and C45, which cover a later undecided round and a finding carried `fixed` through two rounds.
- Corroborated by: testing review

### PR-031: C16 does not link to an ID both rounds have

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations` O10 and case C16
  - `spec.md §FR-009`: the link names the latest earlier round when both have the ID
- Finding: In the earlier review: Carried from TR-022. O10 states which entry wins, and C16 does not name that state.
- Why it matters: A fixture where only one round has the ID would not show which entry the link names.
- Suggested response: Fixed by `test-plan.md` C16, which links to the earlier round when both have the ID.
- Corroborated by: testing review

### PR-032: No status case is read before the pass is done

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases` C26 and C27
  - `spec.md §FR-017` and `docs/architecture/design/1182-undecided-findings-readiness-line.md §Decision`: the answer is the same while the pass is `done` and before
- Finding: In the earlier review: Carried from TR-023. C26 reads the line while the pass is done, and C27 names no pass state.
- Why it matters: Code that still reads the step state could pass.
- Suggested response: Fixed by `test-plan.md` C27, whose unmet reading is the same before the pass is done.
- Corroborated by: testing review

### PR-033: C35 does not take its identity from the skill's command

- Priority: MINOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Failure families` P4 and case C35
  - `spec.md §FR-011`: wfctl compares its own planned part with the row the reviewer computed
- Finding: In the earlier review: Carried from TR-024. P4 lists only C2 and C26, and C35 does not say where its expected identity comes from.
- Why it matters: A test that uses wfctl's own function can't show that the two agree.
- Suggested response: Fixed by `test-plan.md` C35 and P4, which compare with the skill's own command.
- Corroborated by: testing review

### PR-034: C44 does not order the two files' times

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases` C44: a damaged file "modified inside a recorded pass's window", with no order between the two files
  - `plan.md §Measurement` item 3: a pass takes the latest round in its window, a damaged file takes its modification time, and a readable round wins over it
- Finding: Carried from TR-025. The case does not say that the damaged file's time is later than the readable round's.
- Why it matters: If the fixture's damaged file is the earlier one, code that only takes the latest file passes, and the rule O30 states isn't shown.
- Suggested response: Say that the damaged file's modification time is later than the readable round's `recorded_at`.
- Corroborated by: testing review

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §_rounds.py items 1 and 3 | covered |
| FR-002 | plan.md §Command | covered |
| FR-003 | plan.md §_rounds.py item 2 | covered |
| FR-004 | plan.md §_rounds.py item 2 | covered |
| FR-005 | plan.md §_rounds.py item 1 | covered |
| FR-006 | plan.md §Ownership, round number | covered |
| FR-007 | plan.md §_rounds.py item 2 | covered by `data-model.md` |
| FR-008 | plan.md §_rounds.py item 2 | covered |
| FR-009 | plan.md §_rounds.py item 2 | covered by the contract |
| FR-010 | plan.md §_findings.py item 2 | covered |
| FR-011 | plan.md §_plan_review.py | covered |
| FR-012 | plan.md §_findings.py | covered |
| FR-013 | plan.md §_findings.py item 2 | covered |
| FR-014 | plan.md §Measurement | covered |
| FR-015 | plan.md §Measurement items 2 and 3 | covered; PR-034 |
| FR-016 | plan.md §Measurement item 2 | covered |
| FR-017 | plan.md §Status | covered |
| FR-018 | plan.md §Status | covered |
| FR-019 | plan.md §Instructions | covered |
| FR-020 | plan.md §Measurement item 4 | covered |
| SC-001 | plan.md §_rounds.py item 3 | covered |
| SC-002 | plan.md §_rounds.py item 2 | covered |
| SC-003 | plan.md §Status | covered |
| SC-004 | plan.md §Measurement item 3 | covered |
| SC-005 | plan.md §Risks item 1 | covered by `quickstart.md` |

## Assumptions challenged

- The agent records a round before the next one overwrites its report. Explicit
  in `spec.md §Assumptions`, now supported by two recording points, and to be
  checked by the walkthrough.
- A file's modification time is good enough to place a damaged round. Explicit in
  `research.md §R4`, which bounds the harm of a wrong match. C44 shows
  the bound once PR-034 is answered.
- The record file's location is the maintainer's decision. Explicit in
  `spec.md §Assumptions` and `test-plan.md §Escalations`, and still open.

## Reviewer disagreement

- None identified. The stored report counts now agree at 88, with 69 plan
  reviews and 19 testing reviews.

## Strengths worth preserving

- `plan.md §_rounds.py` gives the recorder and the status line one report parser,
  so they cannot disagree about which findings a report holds.
- wfctl builds the entries from the report, so a finding the agent skipped is
  still recorded.
- The readiness line reads only the report and the round file, so it gives the
  same answer before and after the pass finishes.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
