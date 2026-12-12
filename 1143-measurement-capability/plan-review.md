# Plan Review Report

Review state: completed
Review type: re-review

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | c52ae6fc9157a0eba8b5cc541e1d3f780dcb1043 | technical strategy |
| spec.md | 2045ef5f195d23763f1b6ca45a90f92d75ab2a18 | requirements |
| .specify/memory/constitution.md | absent | constitution |
| design.md | 64a33a1c5f79a1ce1eb8b8d5876021034e59841a | design-record index |
| docs/architecture/design/1143-summary-derives-from-records.md | d3d2d4dd9e4bc957b7b0e1b77ae8a7330cbdeab8 | design record (proposed) |
| docs/architecture/measurement-evidence-kept-with-specs.md | 97e2865429261bd8c579c6a5a51719fd9c60eb18 | boundary record (proposed) |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/agent-facts-stay-per-context.md | 58d81f68e00a8bc29d8b2edabb4eb9c85a2caf7c | binding record |
| research.md | cb40cafa7f374b751c5771adca17250b51771b93 | planning evidence |
| data-model.md | ee071630db03ca2f45a35300d4b215acb88289a0 | data model |
| contracts/cli.md | 669dfd831e44a741d6025e986d1e2e65398170df | command contract |
| quickstart.md | 354ec5d997d5240cd2d4a921b3945340d5b0e796 | validation steps |
| measurement-contract.md | 4e40a61fd4a286b3c14d1926c16e71ceb094ff59 | storage and measurement contract |
| test-plan.md | b902957f04215634b87aeee4261893cc96fc5370 | test plan |
| testing-review.md | 0b6dd431fe4220735275a46c102808100800ccf5 | testing review |
| plan-review.plan.md | 0a543d1b4d3c05ccbda29fee76cf34e17611ca3b | base of this re-review |

## Review scope

- Changed since the earlier report: `plan.md` (two new sections),
  `research.md`, `data-model.md`, `contracts/cli.md`, `test-plan.md`, and
  `testing-review.md`. The new plan sections were reviewed with the parts that
  refer to them.
- Outcomes in `contracts/cli.md` and `data-model.md` that the planning agent
  chose under auto-approve, as `test-plan.md §Assumptions` says, were read as
  sources. No person has confirmed them.
- Lenses: requirements and traceability, architecture and boundaries,
  adversarial implementation, verification and testing adequacy, dependency and
  feasibility, scope
- Conditional lenses: security and reliability applied, since the feature reads
  agent logs that hold sensitive text, writes files that may be published to a
  public spec store, and keeps records that may be the only copy
- Existing code inspected: `docs/architecture/scans/1062-measure.py`
  (folder lookup, log reader, record write and read), the `gitBranch` values in
  this machine's wfctl log folders, and subagent tool calls that write
  `plan-review.md` or `testing-review.md`, which were found (`research.md R10`
  calls that link unchecked). Other code claims are carried from the earlier
  report.
- Reviewers: one agent, the lenses run in sequence

## Summary

BLOCKER: 7
MAJOR: 27
MINOR: 7

Twelve earlier findings are fixed: PR-001 to PR-007, PR-009, PR-022, PR-023,
PR-034, and PR-037. Four of those are new in this run (PR-022, PR-023, PR-034,
PR-037). The open BLOCKER findings are two outcomes the sources leave
unstated or contradict about runs and intervals (PR-039, PR-042), one about
opting out (PR-041), three test gaps over the new branch and method rules
(PR-043 to PR-045), and the handling of interrupted review passes (PR-048).

PR-001 to PR-021 carry TR-001 to TR-021, PR-034 to PR-037 carry TR-022 to
TR-025, and PR-038, PR-039, PR-041, PR-042 to PR-047 carry TR-034, TR-031,
TR-030, TR-026 to TR-029, TR-032, and TR-033. PR-048 to PR-053 are new from
this review.

## Findings

### PR-001: TR-001, a manual run on an unlabelled issue has two opposite outcomes

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations O16` and `§Cases C19`: a manual run collects
  - `contracts/cli.md §wfctl measure`: a branch that isn't enrolled prints `not enrolled`
  - `spec.md §FR-020`: collection happens for labelled issues or when a user runs the command
- Finding: The test plan and the command contract expect different results for
  the same run.
- Why it matters: A test written from C19 and a command written from the
  contract can't both pass, and neither says which interval a manual run on an
  unlabelled issue measures.
- Suggested response: Fixed. `contracts/cli.md` now says a run by hand collects
  with or without the label and gives an unlabelled branch one `recovery`
  interval, and `test-plan.md` O16 and C19 state exit 0, three files, and that
  interval. The second run is PR-034.
- Corroborated by: testing review

### PR-002: TR-002, no case covers time values, breakdowns, prompts, compactions, or overhead

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations O7`: token totals only
  - `spec.md §FR-009`; `measurement-contract.md §Time values`
- Finding: No case shows agent, waiting, or elapsed time, the breakdown by role,
  stage, model, and iteration, prompt and compaction counts, or the separate
  compaction and overhead rows.
- Why it matters: Correct token totals with no times or breakdown pass C8 and C9.
- Suggested response: Fixed by `test-plan.md` O35, O36, and O37 with C38, C39,
  and C40.
- Corroborated by: testing review

### PR-003: TR-003, review iterations are only checked for being listed

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations O12` and `§Cases C14, C15`
  - `spec.md §FR-014`, User Story 2 scenarios 3 and 5
- Finding: No case asserts the fields FR-014 requires for each iteration, each
  "why due" value, each ending, per-report findings, the `unavailable` elapsed
  time, or the empty list.
- Why it matters: A list of bare run numbers passes.
- Suggested response: Fixed by `test-plan.md` O38 with C41, C42, and C43. The
  values still without an assertion are PR-036.
- Corroborated by: testing review

### PR-004: TR-004, no case collects twice with the sources present

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Cases C4`: collects again only after the logs are removed
  - `data-model.md §Records file`: merge by `(kind, id)`
- Finding: Duplicated records and doubled totals pass every case.
- Why it matters: Automatic collection runs many times per branch.
- Suggested response: Fixed by `test-plan.md` C44 and C45 under O4.
- Corroborated by: testing review

### PR-005: TR-005, no case excludes another branch or calls outside the intervals

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Failure families P6`, `§Cases C25, C26`
  - `spec.md §FR-001`; `measurement-contract.md §Intervals`
- Finding: No fixture holds another branch's logs or events, or a call outside
  every interval.
- Why it matters: A reader that counts every call passes. PR-023 is the plan
  side of the same risk.
- Suggested response: Fixed by `test-plan.md` O39 with C46, which P6 now cites.
  The plan side stays open as PR-023.
- Corroborated by: testing review

### PR-006: TR-006, the #1155 case passes when everything reads unavailable

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations O11`, `§Cases C13`
  - `research.md R7`
- Finding: Session start and end, restart count, and outcome are never required
  to have a value.
- Why it matters: An implementation that produces none of them passes.
- Suggested response: Fixed. `test-plan.md` O11 and C13 require values from
  fixture events, and `not-attributable` only for the context split.
- Corroborated by: testing review

### PR-007: TR-007, a refused review value may still write a run

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations O30`, `§Cases C33`
  - `contracts/cli.md §wfctl review start`: a refused value writes no run and uses no round
- Finding: No case checks that, and none tries a negative count.
- Why it matters: A run that exits 1 can still count against the round cap.
- Suggested response: Fixed by `test-plan.md` O30 and C33. The exit code for a
  non-number is PR-037.
- Corroborated by: testing review

### PR-008: TR-008, the rebuild case runs while the other sources still exist

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases C3`; `spec.md §FR-004`
- Finding: A summary that reads run records, events, or git at summary time
  passes.
- Why it matters: The design record set that approach aside.
- Suggested response: Rebuild from a copy of the records file with every other
  source removed.
- Corroborated by: testing review

### PR-009: TR-009, empty and partly readable logs have no case and no stated outcome

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Failure families P3`, `§Cases C7`
  - `spec.md §FR-008`; `data-model.md §Records file`: the header holds a `skipped` count
- Finding: C7 has no empty or truncated log, and no source says what a log with
  some unreadable lines reads as.
- Why it matters: An empty log can read as a measured 0, and a damaged one as a
  complete total.
- Suggested response: Fixed. `data-model.md §Records file` states both
  outcomes, and `test-plan.md` C7, O40, and C47 show them. How the state reaches
  the records is PR-038.
- Corroborated by: testing review

### PR-010: TR-010, no case shows an observed zero reading as 0

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases C6, C7, C31`; issue #1143 §Scope item 4
- Finding: Code that treats 0 as missing passes.
- Why it matters: `--from-fixes 0` would read `unavailable`.
- Suggested response: Assert value 0 for that and one other observed zero.
- Corroborated by: testing review

### PR-011: TR-011, malformed scan lines, run fields, records, and label history have no case

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Failure families P10`, `§Cases C22, C24`
  - `data-model.md §Added to a review run's run.json`
- Finding: Hand-edited or wrongly typed input is untested.
- Why it matters: It can crash a collection or be summed as 0.
- Suggested response: Add a case for each, and cite C32 for the damaged line.
- Corroborated by: testing review

### PR-012: TR-012, no case reads a run written before the new fields

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases C16`; `data-model.md §Added to a review run's run.json`
- Finding: The older `run.json` shape has no fixture.
- Why it matters: Every branch reviewed before this change holds such runs.
- Suggested response: Add the fixture and assert `unavailable`.
- Corroborated by: testing review

### PR-013: TR-013, no case measures on an agent with no reader

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Failure families P8`, `§Cases C5, C16`; `research.md R2`
- Finding: Neither a manual nor an automatic collection runs as such an agent.
- Why it matters: It can crash or report 0.
- Suggested response: Add the case.
- Corroborated by: testing review

### PR-014: TR-014, the gate case doesn't put the spec folder inside the working tree

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases C21`; `spec.md §FR-022`
- Finding: Files written into an in-tree spec folder could change what `verify`
  and pre-open see.
- Why it matters: The default spec folder is inside the tree.
- Suggested response: Run C21 with it there.
- Corroborated by: testing review

### PR-015: TR-015, the limits the summary must state have no obligation

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Obligations`
  - `measurement-evidence-kept-with-specs.md §Consequences`; `measurement-contract.md §Validation against the existing baselines`
- Finding: Nothing checks that the summary says what it didn't collect or keep.
- Why it matters: Partial data can read as complete.
- Suggested response: Add an obligation and a case.
- Corroborated by: testing review

### PR-016: TR-016, outside reviewers, ambiguous links, and model changes have no case

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases C10, C35`; `measurement-contract.md §Models`
- Finding: Three required outcomes are untested.
- Why it matters: A slot can get another subagent's tokens and model.
- Suggested response: Extend C35 and C10.
- Corroborated by: testing review

### PR-017: TR-017, exit 1, bad recovery ranges, and compact lines have no case

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases C1`; `contracts/cli.md §wfctl measure`
- Finding: A manual run that writes nothing can exit 0.
- Why it matters: A reversed or malformed range can be accepted.
- Suggested response: Add the cases.
- Corroborated by: testing review

### PR-018: TR-018, the from-fixes instructions aren't exercised

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases C28, C30`; `plan.md §Project Structure`; `testing-policy.md §Rules`
- Finding: The walkthroughs check the reason only.
- Why it matters: Half of both instruction changes ships untried.
- Suggested response: Check the count on a second run.
- Corroborated by: testing review

### PR-019: TR-019, the report case checks order and not content

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases C2`; `spec.md §SC-002`
- Finding: Headings with empty tables pass.
- Why it matters: SC-002 has no trace.
- Suggested response: Assert each run's reason, findings, tokens, and time.
- Corroborated by: testing review

### PR-020: TR-020, C22 doesn't name O28

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Obligations O28`, `§Cases C22`
- Finding: The case's `Shows` cell lists only O19.
- Why it matters: A later edit can drop the tracker case.
- Suggested response: Add O28.
- Corroborated by: testing review

### PR-021: TR-021, the launch description assumption contradicts research R3

- Priority: MINOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Assumptions`; `design.md §Key Assumptions to Validate`; `research.md R3`
- Finding: Two documents still name the method R3 set aside.
- Why it matters: It points an implementer the wrong way.
- Suggested response: Restate from R3.
- Corroborated by: testing review

### PR-022: Plan and testing review iterations have no record shape, reviewer link, or saved method

- Priority: BLOCKER
- Category: Missing Information
- Status: fixed
- Evidence:
  - `spec.md §FR-014` and `§FR-009`: every plan and testing review iteration, with reviewers, tokens, time, findings, and cost by iteration
  - `measurement-contract.md §Review iterations`: plan review tokens come from "linked reviewer calls", its method is "saved when the run starts", and an interrupted pass is found from reviewer calls in the log
  - `data-model.md §Records file`: `review-run` is identified by group and run, with base, head, and commits
  - `research.md R3`: the link is by a report under `reviews/<group>/runs/<NNN>/`, checked on non-plan reviewers only, and launch descriptions are set aside
  - `plan.md §Project Structure`: the only plan review change is two scan lines, `Reason` and `From fixes`
  - Re-checked: the changed `data-model.md` still gives these passes no identity, link, or saved method
- Finding: A plan or testing review pass has no group, run number, head, or
  report under a run folder. The plan gives no record kind or identity for one,
  no way to link its reviewers' calls to it, no way to recognize an interrupted
  pass, and no point where its wfctl version, bundle hash, and trunk
  configuration are saved.
- Why it matters: Two of the four review types in FR-014 can't be built without
  inventing the mechanism. An implementer would either report them without cost
  or fall back to matching descriptions, which R3 set aside.
- Suggested response: Fixed. `plan.md §Plan and testing review passes`,
  `data-model.md §Records file`, and `research.md R10` now give each pass a
  `review-pass` record, an identity, a reviewer link by report write, a rule for
  an interrupted pass, and a source for its method. What those rules still get
  wrong is PR-045, PR-048, PR-051, and PR-052.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-023: Nothing keeps another branch's sessions out of a branch's records

- Priority: BLOCKER
- Category: Risk / Failure Mode
- Status: fixed
- Evidence:
  - `research.md R8`: each collection reads the branch's whole log folder, as the script does
  - `1062-measure.py`, `worktree_path` and `transcript_dir`: the folder comes from a worktree path, with a guess that a removed worktree sat beside this one, and no call is filtered by branch
  - `spec.md §FR-001` and User Story 1 scenario 2: one branch, in any repository that uses wfctl
  - `wfctl/core/_paths.py`, `resolve_spec_dir`: the main checkout is a supported place to work on a branch
  - `data-model.md §Records file`: a record is never dropped
  - Re-checked: `test-plan.md §Obligations O39` and `§Cases C46` now require
    that only the measured branch's calls count, and `plan.md` still names no
    way to tell them apart
- Finding: A Claude Code log folder belongs to a directory, not a branch. In a
  checkout where the user switches branches, or a path reused by a later
  worktree, the folder holds other branches' sessions, and every call inside an
  interval is counted. The sibling-directory guess also assumes wfctl's own
  worktree layout. Claude Code's records carry a `gitBranch` key, seen in this
  worktree's logs, and the plan doesn't use or mention it.
- Why it matters: The totals are wrong in an ordinary repository, and the wrong
  records are permanent.
- Suggested response: Fixed. `plan.md §Which calls belong to the branch` and
  `research.md R9` count a call only when its line's `gitBranch` is the measured
  branch, and say which log folders are read. What the filter still misses is
  PR-049 and PR-050, and its test gaps are PR-043, PR-044, and PR-046.
- Corroborated by: adversarial implementation, security and reliability

### PR-024: A newer read replaces a fuller record

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `data-model.md §Records file`: a newer read of the same identity replaces the record
  - `spec.md §FR-005`, `§SC-004`
  - `research.md R4`: the requested model comes from a separate `.meta.json` file
- Finding: Sources disappear one file at a time. If the `.meta.json` is gone but
  the log remains, the newer `call` has no requested model and replaces the one
  that did. A forked session's copy can likewise replace a record after the
  original file is deleted.
- Why it matters: A measured value becomes `unavailable` or changes, which
  SC-004 rules out. SC-004 as planned only tests deleting everything.
- Suggested response: State that a merge never replaces a known field with an
  empty one, and which copy of a call wins.
- Corroborated by: single reviewer

### PR-025: The records file's write safety and format compatibility are undefined

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md §Summary` and `§Project Structure` (`_records.py`): merge, read, write, with no locking or atomic replace
  - `data-model.md §Records file`: covers a damaged record line, not a damaged or newer header
  - issue #1143 §Scope item 3: version and compatibility rules for the records
  - `1062-measure.py`, `write_whole`: the script replaces the file atomically,
    and the plan states neither that nor a lock
- Finding: Review check, session end, pre-open, and a manual run can each
  read and rewrite the same file. Nothing says the write is atomic, what two
  concurrent collections do, or what an older wfctl does with a newer
  `measure-records` number or record kind.
- Why it matters: The file may be the only copy, so a lost update or a truncated
  write loses evidence for good.
- Suggested response: Require an atomic replace and a lock, and say that an
  unknown format is left untouched with a warning.
- Corroborated by: security and reliability

### PR-026: Stage and overhead rules are tied to wfctl's own toolchain and to the old script

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `1062-measure.py`, `VERIFY`: `pytest`, `ruff`, `mypy`, and `wfctl` verbs only
  - `1062-measure.py`, `MEASURE`: matches the old scripts' file names, not `wfctl measure`
  - `plan.md §Delivery order` item 1: match the script
  - `spec.md §FR-009`, User Story 1 scenario 2; issue #1143 §Scope item 1
- Finding: A promoted classifier would count another repository's test runs as
  implementation, and would count `wfctl measure` turns as delivery.
- Why it matters: Cost by stage is wrong outside wfctl, and the measurement
  overhead row stays empty.
- Suggested response: State in `plan.md` how verification is recognized from the
  repository's declared `verify` commands, that `wfctl measure` marks a
  measurement turn, and how the `rules` version records the difference from the
  script.
- Corroborated by: adversarial implementation

### PR-027: Whether the PR was opened has no source

- Priority: MAJOR
- Category: Dependency / Feasibility
- Status: open
- Evidence:
  - `spec.md §FR-012`: the summary states whether the PR was opened
  - `measurement-contract.md §Validation against the existing baselines`: "PR opened" is an `event`
  - the event names passed to `append_event` in `wfctl/`: none records a PR being created; `report-action` documents `push` and `issue-close`
  - `plan.md §Project Structure` (`_sources.py`): events, review runs, scans, git, install manifest
- Finding: The plan assumes an event that wfctl doesn't write, and lists no
  source that could answer.
- Why it matters: The outcome would always be missing, or an implementer would
  add a tracker read or a new event on their own.
- Suggested response: Name the source in `plan.md`, such as a tracker read of
  the branch's PR, or say it reads `unavailable` and have the maintainer accept
  that against FR-012.
- Corroborated by: requirements and traceability

### PR-028: Repositories that never opted in pay for the label check and can see warnings

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `research.md R5`: a backend without `label-events` gets a warning
  - `contracts/cli.md §Automatic collection`; `spec.md §FR-021`, `§FR-023`
  - `plan.md §Risks`: collection at `wfctl end` also runs from the restart
- Finding: To learn whether an issue is enrolled, every `review check`, `end`,
  and `pre-open` queries the tracker. A repository with a custom backend, no
  network, or no tracker would warn each time though nobody added the label. No
  time limit is set on the query.
- Why it matters: Measurement is opt-in, and a hanging query holds up `end` and
  the automatic restart.
- Suggested response: State the silent cases (no tracker, no verb, label never
  seen), how enrollment is decided cheaply, and a timeout.
- Corroborated by: security and reliability

### PR-029: What is stored and listed outside the intervals is unstated

- Priority: MAJOR
- Category: Missing Information
- Status: open
- Evidence:
  - `spec.md §FR-014`, User Story 2: every iteration on the branch
  - `measurement-contract.md §Intervals, cutoffs, and versions`
  - `1062-measure.py`, `--records` and `summarize`: all calls are written, and calls and events are filtered to the intervals at summary time
  - `data-model.md §Records file`
- Finding: The artifacts don't say whether records hold calls from before the
  label was added, or whether an iteration outside every interval is listed, and
  with what cost.
- Why it matters: One choice publishes usage from before opt-in into the spec
  folder. The other makes a later `--recover` impossible once logs are gone. An
  iteration outside an interval could also read as costing 0.
- Suggested response: State both in `plan.md` and `data-model.md`.
- Corroborated by: adversarial implementation, security and reliability

### PR-030: The promoted install reader copies log text into the records

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `1062-measure.py`, `INSTALLED` and `claude_code_records`: matches the phrase on any log line and stores the rest of the text as `source`
  - `data-model.md §Records file`, `install`: "source, never a path"
  - `spec.md §FR-024`, `§SC-005`
- Finding: The match isn't limited to install output. A message or tool result
  that contains `Installed from wfctl <version> —` puts whatever follows it into
  the records, including a path or a secret, and the file may be public.
- Why it matters: FR-024 forbids message text in any measurement file.
- Suggested response: Keep only an allowlisted origin kind, and state it in
  `data-model.md` and `plan.md`.
- Corroborated by: security and reliability

### PR-031: The summary's branch and head have no record to come from

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `data-model.md §Summary`: computed from records alone, with `branch` and `head`
  - `data-model.md §Records file`: no kind holds either
- Finding: A rebuild from the records can't fill them.
- Why it matters: The rebuild digest would differ unless a field is added.
- Suggested response: Add both to the `extraction` record.
- Corroborated by: single reviewer

### PR-032: "Previous run" isn't defined for the from-fixes count

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `spec.md §FR-025`; `data-model.md §Added to a review run's run.json`
- Finding: It isn't said that the previous run is the same group's, or what
  happens when that run never completed.
- Why it matters: The count can land on a different row.
- Suggested response: Say it is the same group's previous run.
- Corroborated by: single reviewer

### PR-033: The unmeasured-agent entries need an issue number

- Priority: MINOR
- Category: Architecture / Decision Conflict
- Status: open
- Evidence:
  - `research.md R2`: an entry saying nobody has measured it
  - `agent-facts-stay-per-context.md §Decision`: an unknown entry without an issue number fails the test
- Finding: The plan names no issue for Bob Shell, Copilot, or Codex.
- Why it matters: The completeness test would fail.
- Suggested response: Name the issue in `research.md R2`.
- Corroborated by: architecture and boundaries

### PR-034: TR-022, no source says what a second manual run on an unlabelled branch covers

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations O16`, `§Cases C19, C44`: C19 runs the manual command once
  - `contracts/cli.md §wfctl measure`: a run with no option collects the enrolled intervals, and a branch with none gets one `recovery` interval up to now
  - `data-model.md §Records file`: an `enrollment` record is identified by source and start
- Finding: No source says whether the interval the first run stored counts as
  enrolled on the second run, or what a plain run covers after `--recover`.
- Why it matters: A command that keeps the first run's end passes C19 and C44,
  and every later run reports the totals as of the first one.
- Suggested response: Fixed. TR-022 is fixed: `contracts/cli.md` makes the interval a
  run by hand creates open, and `test-plan.md` O41 and C48 require the second
  run to count later calls. A plain run after `--recover` is PR-042.
- Corroborated by: testing review

### PR-035: TR-023, the script comparison covers totals and not the breakdowns

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases C8, C9, C39`
  - issue #1143 §Acceptance criteria: the same summaries as `1062-measure.py` version 2; `spec.md §SC-001` names totals
- Finding: No case compares the role, stage, or model breakdowns with the
  script's.
- Why it matters: Calls assigned to other roles or stages give the same totals,
  so earlier baselines can't be compared by stage.
- Suggested response: C8 and C9 also compare the breakdowns the script's summary
  prints.
- Corroborated by: testing review

### PR-036: TR-024, plan review due values, what changed, and corrections have no asserted value

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases C41, C42`
  - `measurement-contract.md §Review iterations`: a plan review is due to being first, a changed input, or unchanged
- Finding: C41 asks only that each field is carried, and C42 lists no changed or
  unchanged plan review pass.
- Why it matters: Fields that are present and empty, or `unavailable`, pass.
- Suggested response: Assert what changed, corrections, and reviewers from the
  fixture, and add the two plan review passes.
- Corroborated by: testing review

### PR-037: TR-025, the exit code for a count that isn't a number has no source

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md §Obligations O30`: each refused value, a non-number included, exits 1
  - `contracts/cli.md §wfctl review start`: only a negative number is said to exit 1
  - `test-plan.md §Open clarifications E3`: the answer covers refusing and naming the allowed values
- Finding: C33 pins an exit code nobody decided.
- Why it matters: A `typer` option typed as an integer refuses a non-number with
  a usage error and exit 2, which would fail C33.
- Suggested response: Fixed. TR-025 is fixed: `contracts/cli.md` refuses a count that
  isn't a whole number with a non-zero exit, and `test-plan.md` O30 and C33
  require only that.
- Corroborated by: testing review

### PR-038: TR-034, nothing carries an empty or partly unreadable log into the records

- Priority: MAJOR
- Category: Missing Information
- Status: open
- Evidence:
  - `data-model.md §Records file`: an empty log makes values `unavailable` and a partly
    readable one `partial`; the header holds `skipped`; no record kind describes a log
  - `plan.md §Which calls belong to the branch`: a line with no `gitBranch` also makes values
    `partial`, and is not stored
  - `test-plan.md §Cases C47, C4`: the damaged log is collected once and never deleted
  - `spec.md §FR-008`, `§SC-004`
- Finding: The records file has to remember which logs were empty, damaged, or
  missing a branch name, and no record does. The one candidate is the header
  count, with no rule for merging it. No case collects again after a damaged log
  is deleted.
- Why it matters: A `partial` total can turn into `measured` on a later collection.
- Suggested response: In `data-model.md`, give each log read a record with its counts, or say
  how the header counts merge. C47 deletes the damaged log, collects again, and
  still reads `partial`.
- Corroborated by: testing review, adversarial implementation

### PR-039: TR-031, a run by hand that can't read the label history has no stated behavior

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `contracts/cli.md §wfctl measure`: a run by hand collects the enrolled intervals, or a new
    open `recovery` interval when there are none
  - `research.md R5`: a backend without the verb gets a warning and no automatic collection
  - `spec.md §FR-023`: an unreadable tracker skips that collection
  - `test-plan.md §Obligations O33`, `§Cases C36`: no run by hand with unreadable history
- Finding: When the tracker can't be read, or has no `label-events` verb, nothing
  says whether a run by hand uses the stored `enrollment` records, adds a
  `recovery` interval, or exits 1. Raised from MAJOR to the priority the testing
  review gave TR-031.
- Why it matters: In a repository with no `label-events` the command may not measure at all,
  or a tracker outage may add a permanent `recovery` interval over a labelled
  branch.
- Suggested response: The maintainer states the outcome, `contracts/cli.md` records it, and
  `test-plan.md` gains a case with a failing tracker and one with a backend that
  lacks the verb.
- Corroborated by: testing review, adversarial implementation, security and reliability

### PR-040: The plan review scan line has two names

- Priority: MINOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `measurement-contract.md §Review iterations`: why a plan review was started is a `Trigger` line in the scan section
  - `data-model.md §Added to a review run's run.json`, `plan.md §Project Structure`: a `Reason` line
- Finding: The maintainer's contract and the data model name different lines.
- Why it matters: A reader written from one misses what the wrapper writes from
  the other, and the reason reads `unavailable`.
- Suggested response: Change `measurement-contract.md` to `Reason`.
- Corroborated by: requirements and traceability

### PR-041: TR-030, the sources disagree on collecting after the label is removed

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `contracts/cli.md §Automatic collection`: collects when the issue "has had" the label
  - `spec.md §FR-020`, `§FR-021`, User Story 3 scenario 2: only for issues labelled `measure`
  - `test-plan.md §Obligations O16`: nothing is collected on an unlabelled issue, and no case
    removes the label
- Finding: One source keeps collecting after the label is removed and the others
  stop. Raised from MINOR to the priority the testing review gave TR-030.
- Why it matters: Removing the label is how a user opts out, and both readings pass C19,
  C20, and C25.
- Suggested response: The maintainer states which, `contracts/cli.md` or `spec.md` is changed to
  match, and `test-plan.md` gains a case that removes the label and runs the
  three commands.
- Corroborated by: testing review, security and reliability

### PR-042: TR-026, no source says what a plain run covers after `--recover`

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `contracts/cli.md §wfctl measure`: the open interval goes only to a branch with no
    enrolled interval
  - `measurement-contract.md §Records`: a `--recover` range is stored as an `enrollment`
  - `spec.md` User Story 4: a recovered range is one that wasn't enrolled
  - `test-plan.md §Obligations O41`, `§Cases C48`: two runs with no option
- Finding: When `--recover` is the first run on an unlabelled branch, nothing says
  whether that closed range counts as enrolled for the next plain run.
- Why it matters: A command that treats it as enrolled passes C48 and reads only the closed range for good.
- Suggested response: The maintainer states it, `contracts/cli.md` and `data-model.md` record
  it, and `test-plan.md` gains a recover, more work, plain run case.
- Corroborated by: testing review

### PR-043: TR-027, C46 doesn't put the other branch's calls in the same log folder

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `test-plan.md §Cases C46`: "a second branch's logs and events", folder not said
  - `plan.md §Which calls belong to the branch`; `research.md R9`: one directory holds several
    branches' sessions
- Finding: No case requires the `gitBranch` filter the plan depends on.
- Why it matters: A reader that counts every call in the folder passes, and records are never dropped.
- Suggested response: In `test-plan.md`, C46 puts both branches' lines in one folder, with one
  session file that changes `gitBranch`.
- Corroborated by: testing review

### PR-044: TR-028, no case covers a log line with no `gitBranch`

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `plan.md §Which calls belong to the branch`: such a line isn't counted, and values read
    `partial`
  - `research.md R9`: older versions' logs aren't checked for the key
  - `test-plan.md §Obligations O6, O40`, `§Cases`: no such line
- Finding: The plan's rule for a missing branch name has no obligation or case.
- Why it matters: A reader that drops those lines and reports `measured`, or 0, passes every case.
- Suggested response: In `test-plan.md`, add some lines and then all lines without `gitBranch`,
  and assert `partial` and then `unavailable`.
- Corroborated by: testing review

### PR-045: TR-029, no case gives a plan or testing pass the method of its own time

- Priority: BLOCKER
- Category: Verification Gap
- Status: open
- Evidence:
  - `plan.md §Plan and testing review passes` item 4
  - `spec.md` User Story 2 scenario 1: the method versions in use when it started
  - `test-plan.md §Obligations O13, O38`, `§Cases C41`: no method for a pass
- Finding: Nothing checks which method a plan or testing pass carries.
- Why it matters: A command that stamps each earlier pass with today's versions passes every case.
- Suggested response: In `test-plan.md`, change the bundle and the trunk's `wfctl.json` between
  two passes, assert each pass's values, and assert `unavailable` for a pass
  older than every record.
- Corroborated by: testing review

### PR-046: TR-032, no case covers which log folders are read

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `plan.md §Which calls belong to the branch`, second paragraph
  - `test-plan.md §Cases`: none
- Finding: The main checkout folder, a removed worktree, and the `inferred` mark are untested.
- Why it matters: A reader that looks only in the current folder reports a lower total.
- Suggested response: Add calls in both folders, and a removed worktree that reads `inferred`.
- Corroborated by: testing review

### PR-047: TR-033, no case links reviewers across two plan review passes

- Priority: MAJOR
- Category: Verification Gap
- Status: open
- Evidence:
  - `plan.md §Plan and testing review passes` item 2; `research.md R10`
  - `test-plan.md §Cases C41`: one iteration of each type
- Finding: No case has two plan passes, or a report write in the same minute as its section.
- Why it matters: A link that gives every reviewer to one pass passes C41.
- Suggested response: Add the two passes and the same-minute write, and check the real link in C30.
- Corroborated by: testing review

### PR-048: An interrupted pass is absorbed into the next one, and an unrecorded pass has no identity

- Priority: BLOCKER
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `plan.md §Plan and testing review passes` item 2: a write belongs to the first section
    stamped at or after it
  - `plan.md`, same section, item 3: interrupted means no section after it
  - `spec.md` §Edge Cases: an interrupted plan review is listed as unrecorded; `§FR-014`:
    unfinished iterations are listed
  - `data-model.md §Records file`: a `review-pass` is identified by type and timestamp; the
    timestamp of an unrecorded pass is not defined; a record is never dropped; `call` has no
    field that names a pass
- Finding: An interrupted pass is followed by another run, since the pipeline holds
  until the scan section exists. That later section is stamped after the
  interrupted reviewer's write, so item 2 gives the write and its tokens to the
  later pass and the interrupted one vanishes. A collection made before the
  later section exists (a session end between the report write and the section
  write) stores an unrecorded record with no defined identity, which is then
  kept beside the recorded one. A reviewer stopped before it wrote any report
  has no link at all. And a rebuild from records has no stored link between a
  call and its pass.
- Why it matters: A stated edge case is not met, one pass's cost includes another's, and the
  same review can be listed twice for good.
- Suggested response: In `plan.md` and `data-model.md`: give a section only the last report
  write before it, treat earlier writers as interrupted, identify an unrecorded
  pass by type and subagent so a later section can replace it, and store the pass
  on the call. Say what a reviewer stopped before any write reads as. Leaving
  that case unlisted would narrow the spec, which is the maintainer's choice.
- Corroborated by: requirements and traceability, adversarial implementation

### PR-049: The branch filter is stated for calls only

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md §Which calls belong to the branch`: "`_claude.py` counts a call only when"
  - `data-model.md §Records file`: `prompt`, `compaction`, `final-context`, `host`, `install`
  - `1062-measure.py`, `claude_code_records`: reads those from every line in the folder, and a
    `host` record carries no time
  - `test-plan.md §Obligations O39`: calls and events of the measured branch
- Finding: The plan now reads the main checkout's folder too, and states no branch
  rule for prompts, compactions, waiting time, or installed versions.
- Why it matters: Another branch's prompts and waits can enter the records and stay there.
- Suggested response: State in `plan.md` that the same rule covers every record read from a log.
- Corroborated by: adversarial implementation, security and reliability

### PR-050: A call logged under another branch name is dropped while totals read `measured`

- Priority: MAJOR
- Category: Risk / Failure Mode
- Status: open
- Evidence:
  - `plan.md §Which calls belong to the branch`: only a missing `gitBranch` reads `partial`
  - `spec.md §FR-008`: a total with any gap is `partial`
  - The logs in this machine's wfctl project folders (2026-12-12): 18 assistant lines carry
    `gitBranch` as `HEAD`, the value of a detached checkout
- Finding: Work done during a rebase, on a detached head, or by a subagent in its own
  worktree carries another name, so it is left out with no mark.
- Why it matters: Correction work during conflict resolution goes uncounted and the total looks whole.
- Suggested response: State in `plan.md` how `HEAD` lines and subagent worktree branches are
  treated, such as by the session's branch, or as making values `partial`.
- Corroborated by: adversarial implementation

### PR-051: Which scan sections make a plan pass and a testing pass is unstated

- Priority: MAJOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md §Plan and testing review passes` items 1 and 3
  - `data-model.md §Records file`: `review-pass` type `plan` or `testing`
  - `.agents/commands/plan-review.md` §7: the scan mode writes a section without running a
    review, and a section is written when the testing review did not run
- Finding: Item 1 makes every `## Review` section a plan pass, including one written
  with no reviewer. Nothing says when a section also yields a testing pass, or
  what timestamp that pass takes.
- Why it matters: The iteration list can hold reviews that never ran.
- Suggested response: Say that a section with no linked reviewer and a `Deferred` testing row
  adds no pass, or how each is listed.
- Corroborated by: adversarial implementation

### PR-052: A plan pass's method is taken from earlier records, which can be stale

- Priority: MAJOR
- Category: Assumption Challenge
- Status: open
- Evidence:
  - `plan.md §Plan and testing review passes` item 4: the latest `install` or `extraction`
    record before the pass
  - `measurement-contract.md §Review iterations`, Method row: "Collected, once saved at the
    start"
  - `research.md R10`: the review writes no method values
  - `measurement-contract.md §Validation`: installed skills can change mid-delivery
- Finding: The rule assumes nothing was reinstalled between the last record and the
  pass. A reinstall outside an agent session leaves no `install` record, so an
  old bundle hash is reported for a later pass.
- Why it matters: Comparisons by method version can use the wrong one.
- Suggested response: State the assumption, read `partial` when the next record shows another
  bundle, or save the values at the pass. The maintainer should see that this
  differs from the contract's saved-at-start wording.
- Corroborated by: requirements and traceability

### PR-053: The open recovery interval has no start and no rule against a label interval

- Priority: MINOR
- Category: Missing Information
- Status: open
- Evidence:
  - `contracts/cli.md §wfctl measure`: one open `recovery` interval, `end` null
  - `data-model.md §Records file`: `enrollment` identity is source and start
- Finding: No start is given, and nothing says which source applies when a label is
  added later and the two intervals overlap.
- Why it matters: A recovered measurement can look prospective, or the reverse.
- Suggested response: State the start and the precedence in `data-model.md`.
- Corroborated by: adversarial implementation

## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Project Structure, contracts/cli.md | PR-039, PR-042, PR-053 |
| FR-002, FR-003 | plan.md §Summary, `_render.py` | covered |
| FR-004 | design record, data-model.md §Summary | PR-031, PR-038, PR-048 |
| FR-005 | `_records.py` | PR-024, PR-025 |
| FR-006 | plan.md §Structure Decision, research.md R2 | PR-033 |
| FR-007, FR-008 | data-model.md §Records file, plan.md §Which calls belong to the branch | PR-038, PR-044, PR-050 |
| FR-009 | `_claude.py`, `_summary.py` | PR-026, PR-035, PR-048, PR-049 |
| FR-010 | research.md R3, R4 | PR-047 |
| FR-011 | `_sources.py`, plan.md §Plan and testing review passes | PR-045, PR-052 |
| FR-012 | `_sources.py` | PR-027 |
| FR-013 | research.md R7 | covered |
| FR-014, FR-017 | plan.md §Plan and testing review passes, data-model.md | PR-029, PR-036, PR-048, PR-051 |
| FR-015 | `_review.py`, contracts/cli.md | covered |
| FR-016 | plan-review.md wrapper | PR-040 |
| FR-018, FR-019 | data-model.md | covered |
| FR-020, FR-021, FR-023 | `_enrollment.py`, research.md R5 | PR-028, PR-039, PR-041 |
| FR-022 | plan.md §Technical Context | covered |
| FR-024 | data-model.md §Records file | PR-030 |
| FR-025 | `_review.py`, data-model.md | PR-032 |
| SC-001, SC-004 | plan.md §Delivery order, §Risks | PR-024, PR-035, PR-038 |
| SC-002 | `_render.py` | PR-019 |
| SC-003, SC-005 | plan.md §Technical Context | PR-030, PR-044 |
| SC-006 | quickstart.md step 5 | covered |

## Assumptions challenged

- A call's `gitBranch` names the branch the work was for. Implicit in
  `research.md R9`, and untrue on a detached head (PR-050).
- A report write is followed by its own pass's section. Stated in
  `plan.md §Plan and testing review passes`, and untrue after an interrupted
  pass (PR-048).
- Nothing is reinstalled between a method record and a later pass (PR-052).
- wfctl records when a PR is opened. Stated in `measurement-contract.md`, and no
  such event was found (PR-027).

## Reviewer disagreement

- `design.md §Key Assumptions to Validate` links a reviewer's calls to its slot
  from the launch description, and `research.md R3` sets that aside for the
  report write. The testing review and this review read R3 as the later
  decision.

## Strengths worth preserving

- `plan.md §Which calls belong to the branch` filters by a key the log lines
  carry, and marks a guessed folder `inferred`.
- `design record §Decision` computes the summary from records alone, so a
  deleted log doesn't overwrite a measured total with nothing.
- `plan.md §Structure Decision` keeps the reader apart from the summary.
- `plan.md §Delivery order` gives four steps that are each usable alone.

## Source freshness

This review describes only the content identities listed under
`## Reviewed inputs`. When `spec.md`, `plan.md`, a binding design record, or a
material planning artifact changes, this report no longer describes the current
plan, and a new review is needed before it counts as current evidence.
