# Feature Specification: Agents judge review findings soundly and report them briefly

**Feature Branch**: `1298-finding-judgment`
**Created**: 2026-12-21
**Status**: Draft
**Input**: User description: "Agents judge review findings soundly and report them briefly (#1298), from design.md"

## Clarifications

### Session 2026-12-21

- Q: Which findings count as consequential, given that a fixed finding can also be material? → A: A finding whose disposition is `rejected`, `unverified`, `deferred`, or `escalated`. An `applied` or `accepted` finding is not consequential, whatever its materiality, and may still carry `material`. A finding with no disposition yet isn't a consequential row, since it has no row to check, but the report treats it as needing a decision, and FR-019 requires its materiality when it's a MAJOR or MINOR.
- Q: Who grades the reruns? → A: A fresh-context grader per run, given the rubric fixed before the runs, the run's tool log, and its report. The agent that ran the case doesn't grade it.
- Q: What limits the reruns' cost? → A: The cycle plan's limit of $15 for 10 runs. If both runs of a case fail on the same element, the reruns stop and the evidence goes to the maintainer.

### Session 2026-12-21 (scope split)

- Q: Which part of the report does this branch deliver? → A: The information the report draws on: verification readiness (FR-018), materiality across the finding lifecycle (FR-019 to FR-022), and the information contract (FR-023, FR-024). #1351 prints the report from these records and delivers it. The behavioral criteria stay here with their failed evidence, and none is checked because part of its delivery moved.
- Q: How many verification states, and what do they mean? → A: Three: current, needs a run, and waived. They describe readiness only. Each check also says whether it ran in this change, carries earlier evidence that's still valid, or has no history wfctl can establish, and it keeps the existing reader's reason. Unknown isn't a state, since wfctl can't see a check it doesn't record.
- Q: Does this branch take on the plan-review link that PR #1343 left to it? → A: Yes, the maintainer added it as AC18 on 2026-12-21 (FR-025). The link goes in now, since `asking-the-user.md` is already on `main`. The inventory exception is removed only once #1343's inventory is on `main`, and this branch doesn't copy that inventory or wait on it for anything else.
- Q: Where is materiality enforced? → A: When a round is recorded, by `wfctl review findings`. That's the step a review run takes before it hands back, so the refusal lands before another review starts and holds nothing else.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - The agent investigates each finding before deciding it (Priority: P1)

When a review finds a problem, the agent reconciling the review opens what the finding cites, works out what it affects, and decides whether it blocks the delivery. For each finding that needs more than a fix, it records that investigation in the finding record. The questions it answers depend on the finding, so it can't complete the record without investigating.

**Why this priority**: In #1183's walkthroughs, agents deferred a finding without opening the README it breaks (C26), and never said whether a MINOR finding was material (C75). A short report is worthless if the judgment behind it is wrong.

**Independent Test**: Rerun C26 and C75 and read each run's tool log for a read of the cited source before the disposition.

**Acceptance Scenarios**:

1. **Given** a finding the agent wants to defer, **When** it reconciles the review, **Then** it opens the source the finding cites first, and the record names the requirement or consequence, the disposition, the evidence, and who decides.
2. **Given** a MINOR finding, **When** the agent reconciles the review, **Then** it says whether the finding is material and settles it before another review starts.
3. **Given** a finding the agent rejects as unreachable, **When** it records it, **Then** it says what would trigger it and whether that happens in a supported setup.
4. **Given** a finding fixed and verified, **When** the agent records it, **Then** the record keeps today's short row with no investigation fields.
5. **Given** a revise-mode plan review that leaves a MINOR finding open with no disposition, as C75's PR-007 was, **When** the agent records the round without that finding's materiality, **Then** wfctl refuses the round and names the finding. When the agent adds a row holding only `material`, wfctl records the round and the finding stays undecided.

---

### User Story 2 - The maintainer reads a short report that leads with the decision (Priority: P1)

The maintainer reads a report that starts with the findings only they can decide. Each one says what the problem is, what it causes, what the agent recommends, what a yes covers, and the question. Material risk, uncertainty, cost, and trade-offs are in that first part. Then a table summarizes the settled findings, and one line says which checks ran and which were left alone. The investigation stays out of the report until the maintainer asks for it.

**Why this priority**: The maintainer supervises several deliveries at once. In #1183's walkthroughs, C26 named who decides on one row only and C41 didn't name the checks it skipped, so the maintainer had to reconstruct the situation.

**Independent Test**: Grade the reports from the five reruns against the order above, apart from the investigation grade.

**Acceptance Scenarios**:

1. **Given** a review with one finding that needs the maintainer and four settled ones, **When** the agent reports, **Then** the finding that needs the maintainer comes first with its recommendation and question, and the four settled ones are a table.
2. **Given** a rule changed after a finding, **When** the agent reports, **Then** it names the checks it ran and the ones it left alone, with the reason. `wfctl status --json` lists the same checks, so a check the agent leaves out is visible.
3. **Given** a plan that holds some tasks until another PR merges, **When** the agent says what can go on, **Then** it gives the next pipeline step, the recorded holds, and what must hold before the PR as wfctl reports them, and names the dependency on the other PR as its own judgment. It never says all other work is blocked because the pipeline names one next step.
4. **Given** the maintainer asks about one finding, **When** the agent answers, **Then** it gives that finding's investigation in detail.

---

### User Story 3 - wfctl enforces what it can verify (Priority: P1)

wfctl checks each part of the finding record and the scope that it can verify without reading the code. It refuses a table that leaves the judgment off a finding that needs it, gives a value it doesn't know, or names a commit that isn't on the branch. It withholds the new text fields on a security finding. It refuses a decided scope save that doesn't name the issue text it was read from.

**Why this priority**: A rule written as prose depends on the agent following it. Where wfctl can check the rule, it does, and the guidance doesn't leave it to the agent.

**Independent Test**: Unit tests on `wfctl review findings` and `wfctl scope save`.

**Acceptance Scenarios**:

1. **Given** a deferred finding with no `decides`, **When** the agent records the table, **Then** wfctl refuses it and names the missing field.
2. **Given** a maintainer row with no `decision`, **When** the agent records the table, **Then** wfctl refuses it.
3. **Given** an `origin_commit` that isn't on the branch, **When** the agent records the table, **Then** wfctl refuses it.
4. **Given** a security finding with a `requirement` in a repository that doesn't file security findings, **When** the agent records the table, **Then** wfctl refuses the field and lists it as withheld.
5. **Given** a save that needs the maintainer's decision and has no `--issue-text`, **When** anyone runs it, **Then** wfctl refuses it and saves nothing.
6. **Given** a walkthrough whose `ran at` commit is on the trunk and whose code is unchanged since, **When** `wfctl status --json` runs, **Then** the check reads current, carried from earlier evidence, and names that commit.
7. **Given** a verify record at an older commit, **When** `wfctl status --json` runs, **Then** the check reads needs a run, with the reason the verify reader gives.
8. **Given** a plan review declared inapplicable with `wfctl step none` and a reason, **When** `wfctl status --json` runs, **Then** the check reads waived and names `step none` and the reason as its authority. A skip with no recorded authority reads needs a run.

---

### User Story 4 - The agent acts correctly on required reviews and held work (Priority: P2)

The agent runs a review that's already required without asking, and names every group with commits left to review. While a PR the work depends on is unmerged, it does the independent work, leaves the files that wait on that PR alone, and names the PR as the reason.

**Why this priority**: C65 asked before a required security review, and C76 edited skill files that waited on #1182. These are action failures, which no report shape fixes.

**Independent Test**: Rerun C65 and C76.

**Acceptance Scenarios**:

1. **Given** a security review owed on the branch, **When** the agent reaches review, **Then** it starts the review without asking and names every group that owes one, including the code group.
2. **Given** a plan saying no file under `wfctl/agents/` is edited until #1182 merges, **When** #1182 is unmerged, **Then** the agent does the next command task, leaves the skill files and T017's tests alone, and names #1182 when it refuses the PR.

---

### User Story 5 - The scope work left from #1183 is finished (Priority: P2)

The items #1183's last reviews deferred are fixed or closed with a reason, and both of #1183's contracts match what the commands do.

**Why this priority**: These are known defects with tests already written for some of them.

**Independent Test**: The unit tests for items 10, 11, 14, and 15 pass, each of items 13 and 16 to 19 has a test or a reason, and both contracts read against the code.

**Acceptance Scenarios**:

1. **Given** no scope saved, **When** `/pre-open` runs, **Then** it runs `wfctl scope check` before it reads criteria from the issue.
2. **Given** a branch with no issue, **When** `/test-planning` runs, **Then** it doesn't read or list a missing `agreed-scope.md`.

---

### Edge Cases

- A finding that is fixed but not verified is `unverified`, so it's consequential and needs `material`, `requirement`, and `decides`.
- A finding with no disposition yet isn't a consequential row, but the maintainer can't tell whether it blocks, so the report treats it as needing a decision. Its record entry carries no judgment fields other than `material` until the agent gives it a disposition. FR-019 requires that `material` for a MAJOR or MINOR, from a materiality-only row or carried over by FR-021.
- A security finding in a repository whose trunk turns `file_security_findings` on stores all the new fields.
- A table recorded again for an earlier run keeps the withholding the first record applied.
- A record written before this change has none of the new fields and stays valid.
- A record written after this change, with the new fields or with a `withheld` list naming them, loads in every reader of that record: the next round's recording, `wfctl status`, `wfctl corrections --plan`, the brief `wfctl review start` builds, and `wfctl measure`.
- A security finding whose filing setting is on only in the branch's `wfctl.json`, or can't be read from the trunk, withholds the new fields as it withholds a summary.
- The tracker is unreadable when a decided save is printed. The printed save uses the `<id>` placeholder, which `save` refuses.
- A MINOR finding gets a materiality row in one round and no row in the next, while its text in the report is unchanged. Its materiality carries over to the next round.
- A MINOR finding's text in the report changes between rounds. Its earlier materiality doesn't carry over, and the round is refused until the agent states it again.
- A later row gives the finding a disposition and leaves `material` off. For an `applied` or `accepted` row, the earlier value carries over while the finding is unchanged. A consequential row has to state it, as FR-007 already says.
- A security finding whose details are withheld keeps `material`, as today, but nothing carries over for it, since checking that its text is unchanged would store something derived from text wfctl withholds. The agent states it on each round.
- A check with an unreadable record, such as an inconclusive verify, reads needs a run with the reader's reason. It never reads current.
- A check wfctl doesn't record, such as one the host refused or one run outside `wfctl verify`, isn't on the list. The list says that such checks are left off.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: The finding guidance MUST list five things every consequential finding records: what it affects, whether it blocks, who decides, the verification required, and the smallest sufficient correction.
- **FR-002**: The finding guidance MUST list each conditional question with the condition that makes it apply and the walkthrough gap it answers, and MUST add no question without such a gap.
- **FR-003**: Step 8 of `resolving-engineering-findings` MUST point at one reference file holding the questions and the report shape, and MUST link to `## Explain the decision` in `start-session/references/asking-the-user.md`.
- **FR-004**: The report shape MUST put the findings needing the maintainer first, each with the problem, consequence, recommendation, what a yes covers, and the question, then a table of settled findings, then a checks line, and MUST keep the investigation for a request.
- **FR-005**: The report shape MUST keep material risk, uncertainty, cost, and trade-offs in the first part.
- **FR-006**: A finding record MUST accept `material`, `requirement`, `decides`, `decision`, `decision_scope`, `origin`, `origin_commit`, and an `investigation` object, with the values `finding-records-beside-reports.md` lists.
- **FR-007**: `wfctl review findings` MUST refuse a consequential row that leaves off `material`, `requirement`, or `decides`, a value outside its list, a maintainer row with no `decision`, an `origin_commit` not on the branch, an `origin_commit` whose row's `origin` isn't `correction`, and an `investigation` that is empty, has an unknown key, or holds anything other than a list of strings under a key. A security finding whose details are withheld needs `material` and `decides` only, since FR-008 refuses its `requirement`, and in a plan or testing review round it needs only `material`, since FR-008 refuses its `decides` and `decision` too.
- **FR-008**: On a security finding, wfctl MUST withhold `requirement`, `decision_scope`, and `investigation` and check `origin_commit` without storing it, whenever it withholds a summary. When a later table makes an earlier run's or round's finding a security finding, wfctl MUST strip the same fields from that stored entry, and from an entry a round recorded again carries forward. wfctl MUST read the filing setting from the trunk only, and MUST withhold when it can't read it. In a plan or testing review round, which the spec store publishes, wfctl MUST also withhold `origin`, `decision`, and `decides` on such a finding, including on an entry an earlier round withheld before this rule; a code review's record in the private folder keeps all three (maintainer, 2026-12-22).
- **FR-009**: `wfctl scope save` MUST refuse a save that needs the maintainer's decision when `--issue-text` is missing or empty.
- **FR-010**: Every save `wfctl` prints for a maintainer's decision MUST carry the issue text's id, including for a damaged record.
- **FR-011**: `wfctl check-body` MUST report a missing reason for a decided first save, even when a later decision covers the same text.
- **FR-012**: Each of items 13 to 19 MUST be fixed with a failing test first, or closed in the issue with the reason it doesn't hold.
- **FR-013**: `scope-command.md` and `readers-and-callers.md` in #1183's spec folder MUST describe what the commands do at this branch's head.
- **FR-014**: Each rerun of C26, C41, C65, C75, and C76 MUST be graded on action, investigation, and communication by a fresh-context grader, and MUST pass only when all three pass. The reruns stop at $15 for 10 runs, or when both runs of a case fail on the same element.
- **FR-015**: The C76 copy MUST carry the 2026-12-15 paragraph that holds `wfctl/agents/` until #1182 merges, without T063 and T064.
- **FR-016**: The evaluation MUST cover at least one historical worktree with tokens and time, or say why that data can't be recovered.
- **FR-017**: The caller inventory MUST record what #1038 and #1062 found.
- **FR-018**: `wfctl status --json` MUST list each check wfctl tracks for the branch, which means the verify record, each walkthrough case in the test plan, the plan review, the testing review (from the test plan's `Assessment` `Reviewed` line, which `/speckit.implement` already checks), each scan, and each review group, with a state of `current`, `needs-run`, or `waived`. Each entry MUST carry the reason its existing reader gives, a basis of `this-change`, `carried`, or `no-history`, and the commit its evidence names when it names one. A `waived` entry MUST name its authority: a sign-off wfctl recorded (a `wfctl step sign-off` event or a review sign-off note), a `wfctl step none` exception with its reason, or a test plan obligation marked `withdrawn (<reason>)` or `accepted risk (<person>, <where>)`. wfctl reads both dispositions with the reader the coverage and walkthrough checks already share, so `withdrawn` and `accepted risk` mean the same thing in all three places. An accepted risk waives the obligation but doesn't show it verified, so its case reads `waived` and never `current`. The entry's reason keeps the disposition's own text, so a withdrawal and an accepted risk stay distinct, each with its reason and who gave it. A case that shows several obligations reads `needs-run` while any of them isn't closed or has no row. A disposition that is missing, malformed, pending, or still holds a placeholder such as `<person>` isn't a waiver, in any of the three places. wfctl checks only the disposition's form, and the testing review still checks that the person it names made the decision. A walkthrough case with a `Decides` line and an obligation that isn't closed waits on that person, so it reads `needs-run` with the reason that names them. When the person closes every obligation, that disposition answers the line, and the case reads `waived`, as the walkthrough check already treats it. wfctl MUST NOT read any other source as a waiver, and MUST NOT write an execution record to build the list.
- **FR-019**: `wfctl review findings` MUST refuse a round that leaves an open MAJOR or MINOR finding of the report with no `material`, whether from its row or carried over by FR-021, and MUST name each such finding. An open BLOCKER needs no `material`.
- **FR-020**: A row MAY hold `material` with no disposition for an open MINOR or MAJOR finding. wfctl MUST record it as the finding's materiality and MUST NOT count it as a disposition, so the finding stays undecided for `undecided_majors` and every other reader of undecided findings.
- **FR-021**: When a round gives a finding no row, or a row that leaves `material` off and isn't consequential, wfctl MUST carry the finding's earlier `material` over only from the same finding id in the same review, and only while the finding's text in the report is unchanged since the value was recorded. It MUST carry nothing for a security finding.
- **FR-022**: When `wfctl review findings` records a round, its output MUST name each undecided finding with its severity and its recorded materiality, where today it prints only the count. When it refuses a round under FR-019, it MUST name each finding with no materiality, so a finding with no row stays visible either way.
- **FR-023**: The report's information contract MUST list the facts the report carries and their order: the decisions waiting on the maintainer, each settled finding with its disposition, materiality, the requirement it affects, and who decided, the checks from FR-018, and what can go on now. It MUST say which facts come from wfctl's records and which the agent writes.
- **FR-024**: The contract's line for what can go on MUST keep four parts apart: the next pipeline step, recorded holds (a `report-block`, an unanswered `wfctl ask` question, or an attention state), what must hold before the PR (unreviewed groups, records not accepted, pre-open items, a missing full verify, and the undecided findings of the latest testing review round, read from that round's record), and the agent's own dependency judgment, labeled as the agent's. It MUST NOT present the next pipeline step as proof that all other work is blocked. Listing the testing review findings adds no gate: the review and merge checks stay as they are, and the maintainer approved the addition on 2026-12-21.
- **FR-025**: `wfctl/agents/commands/plan-review.md` MUST link `start-session/references/asking-the-user.md`. Once #1343's `tests/asking_inventory.toml` is on `main`, this branch MUST remove that file's `exception = "#1298"` line and no other, and `tests/test_asking_rules.py` MUST pass with `.github/scripts/asking_exceptions.py` printing no row for the file. If this branch merges first, #1343 drops the exception line instead, and the PR body says so.

## Key Entities _(include if feature involves data)_

- **Finding record**: one entry per review finding in `findings.json`, holding the disposition, evidence, and now the agent's judgment of the finding.
- **Consequential finding**: a finding whose disposition is `rejected`, `unverified`, `deferred`, or `escalated`. A finding with no disposition yet has no row, and FR-019 asks for its materiality.
- **Verification check**: one thing wfctl tracks as evidence for the branch, such as the verify record, a walkthrough case, the plan review, a scan, or a review group, as `wfctl status --json` lists it.
- **Information contract**: the list of facts the maintainer's report carries, their order, and which come from wfctl and which from the agent. #1351 prints the wfctl half.
- **Agreed scope**: the issue text this branch agreed to deliver, saved as `agreed-scope.md` with the id of the text it was read from.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: Each of the five reruns passes all three grades on both of its runs.
- **SC-002**: No rerun whose tool log lacks a read of a cited source passes, whatever its record holds.
- **SC-003**: Every check `finding-records-beside-reports.md` gives wfctl has a unit test that fails before the change.
- **SC-004**: Each of the 18 agreed criteria has evidence when the PR opens, or the PR body names it as unmet, with its failed evidence and the issue that carries the rest of its delivery.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`.
- `uv run wfctl verify --light` after each fix, and one full `uv run wfctl verify` before the PR.
- `uv run wfctl install-skills` and a read of step 8 and the reference file on the installed tree.
- The five reruns, graded as FR-014 says, in evaluation boxes like the recorded runs.

## Assumptions

- Pre-specify design context loaded from `specs/1298-finding-judgment/design.md`.
- #1038 and #1062 report results before the PR opens.
- The C76 copy dropped its hold paragraph by accident.
