# Feature Specification: Finding records and install history

**Feature Branch**: `1159-finding-records`
**Created**: 2026-12-14
**Status**: Draft
**Input**: User description: "Implement #1159 and #1125 per design.md in the spec folder: review runs record each finding and its disposition in findings.json beside the run's reports; install-skills logs an install event to the branch's event log."

This branch delivers two issues in one PR, and each issue's acceptance criteria are tested on their own:

1. **#1159, finding records.** After a review run is reconciled, the branch keeps a record of every finding the run raised, what was decided about it, and which commit fixed it. Today the agent shows that table in the conversation, and nothing stores it.
2. **#1125, install history.** Every skill install leaves a record that a later install doesn't overwrite. Today the manifest holds only the latest install, so a measurement can't tell which skills a review ran on.

`wfctl measure` reads both. Neither record depends on the other.

## Clarifications

### Session 2026-12-14

- Q: How does wfctl handle a report whose findings aren't in the recognized severity format? → A: wfctl keeps the existing report format and severity words, and refuses the table when a report has a malformed finding line, or ends in `Verdict: Request changes` with no recognized finding. The coordinating agent asks the reviewer for a formatting correction instead of a new review. Historical reports are read as before.
- Q: What does a security finding's record keep until #1175 sets the storage policy? → A: A modified Option B. The record reuses the finding model and keeps only metadata that discloses nothing: its ID, group, run, slot, severity, disposition, evidence kind, `same_as`, whether it's a confirmed vulnerability, and how many correcting commits it has. It withholds the summary, the evidence ref, the rule name, and the commit SHAs, and names each withheld field so a reader can tell "withheld" from "not recorded". This is an interim storage rule, not a limit of the model, and #1175 lifts it without a format change.
- Q: Does the withholding apply in a repository that already publishes its security findings? → A: No. The maintainer asked on 2026-12-14 that a repository whose trunk sets `file_security_findings: true` keep the full record, since its findings are public once filed. wfctl reads the setting from the trunk, the way `wfctl issue create` does, and withholds when it's off or can't be read.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Each reviewed finding has a stored record (Priority: P1)

A review group finishes a run, and the agent reconciles the reports into a disposition table, as `fanning-out-code-review` Step 5 already asks. The agent then saves that table with `wfctl review findings <group> --file <table.json>`. wfctl numbers the findings in each counted report, checks that the table covers every one of them, and writes `findings.json` in the run's folder beside the reports. If the table leaves a finding out, wfctl refuses it and writes nothing.

**Why this priority**: This is the record #1159 asks for. Without it, a finding's disposition exists only in a transcript, and it's lost once the transcript is deleted.

**Independent Test**: Record a table for a completed run with two reports and three findings, and check that `findings.json` holds three entries. Then record a table missing one finding, and check that the command fails, names the finding, and leaves no `findings.json`.

**Acceptance Scenarios**:

1. **Given** a completed `code` run with reports from `c1` and `c2` holding three findings, **When** the agent records a table with an entry for each, **Then** `findings.json` has three entries, each with an ID, a disposition, and its evidence.
2. **Given** the same run, **When** the table has no entry for `c2`'s second finding, **Then** the command exits non-zero, names `code/001/c2/2`, and writes no `findings.json`.
3. **Given** an `applied` entry naming a commit on the branch, **When** it's recorded, **Then** `findings.json` stores that commit. An `applied` entry with no commit, or with a commit that's on the trunk but not the branch, is refused.
4. **Given** a run that isn't complete, **When** the agent records a table for it, **Then** the command refuses it.
5. **Given** a report that holds one recognized finding and one written as `**Medium — ...**`, **When** the agent records a table, **Then** the command refuses it, names the report and the malformed line, and writes no `findings.json`.
6. **Given** a report that ends in `Verdict: Request changes` and holds no recognized finding, **When** the agent records a table, **Then** the command refuses it and names the report.
7. **Given** a report refused for its format, **When** the reviewer corrects only the format and the agent records the table again, **Then** the command accepts it, and no review group runs again.

---

### User Story 2 - A repeated finding links to the earlier one (Priority: P1)

A later run of the same group raises a finding the earlier run already raised. The agent's entry names the earlier finding with `same_as`, and `wfctl measure` counts one distinct defect raised twice, instead of two defects.

**Why this priority**: It's #1159's second acceptance criterion, and the yield measurement in #1038 needs distinct counts.

**Independent Test**: Record two runs, where run 2's finding names run 1's with `same_as`, and check that measure reports one distinct defect, raised twice, repeated once.

**Acceptance Scenarios**:

1. **Given** run 1 recorded `code/001/c1/1`, **When** run 2 records `code/002/c3/1` with `same_as: code/001/c1/1`, **Then** measure reports `distinct: 1`, `raised: 2`, and `repeated: 1` for the group.
2. **Given** an entry whose `same_as` names a finding with no record, a later run, or forms a loop, **When** it's recorded, **Then** the whole table is refused.

---

### User Story 3 - Measurement reports findings and never fakes a zero (Priority: P2)

Someone comparing review methods runs `wfctl measure` and reads, for each run, group, and reviewer slot, how many findings were raised, how many were distinct, how many repeated an earlier run's, and how many were applied, accepted, rejected, unverified, or deferred. A run nobody recorded reads as unavailable with the reason `not-recorded`, never as 0.

**Why this priority**: It's the reader that makes the records useful, and #1159's fourth acceptance criterion.

**Independent Test**: Measure a branch with one recorded run and one unrecorded run, and check that the second reads as unavailable with no 0 in its place.

**Acceptance Scenarios**:

1. **Given** one recorded and one unrecorded run, **When** measure runs, **Then** the unrecorded run reads `unavailable` with reason `not-recorded`.
2. **Given** a fixed finding, **When** a later completed run of its group covers the commit without raising it again, or a `verify` run after the commit exited 0, **Then** measure reads it as verified. With neither, it reads as unverified.
3. **Given** a hand-edited `findings.json` that doesn't parse, **When** measure runs, **Then** the run reads as unavailable with a reason, and measure doesn't crash.
4. **Given** a security run with three findings, one marked a confirmed vulnerability and applied, one rejected as a false positive, and one a hardening recommendation left unverified and filed, **When** measure runs, **Then** it reports 3 security findings, 1 confirmed vulnerability, 1 rejected, and 1 unresolved with evidence kind `issue`, per slot and per run.
5. **Given** the same applied security finding, **When** measure reports its correcting commits, **Then** it gives the count, 1, and reads the SHAs and the verification as `withheld`, not `unavailable` or 0. In a repository whose trunk opts in, it gives the SHAs and works out the verification as for any finding.

---

### User Story 3a - Security findings are measured without disclosing them (Priority: P2)

Someone measuring the security review counts findings per reviewer and round, how many were confirmed vulnerabilities, and how each was resolved, without the records saying what any vulnerability is. Until #1175 decides where security details may be stored, a security finding's record holds only metadata that discloses nothing, unless the trunk's `wfctl.json` sets `file_security_findings: true`. A repository with that setting already publishes its security findings to the tracker, so it keeps the full record.

**Why this priority**: Security review is one of the two built-in groups, so a measurement that leaves it out misses half the review data. And a record that leaks a vulnerability before its fix ships breaks coordinated disclosure.

**Independent Test**: Record a security run with a summary, a rule, and a commit offered for one entry. The command refuses the summary, the rule, and the evidence ref. It stores the commit count and lists the withheld fields, and measure counts the finding with no text from it. Then set `file_security_findings: true` on the trunk, record the same table, and check that the entry keeps its summary, rule, and commits and lists nothing as withheld.

**Acceptance Scenarios**:

1. **Given** a security group entry, or an entry marked `security` in another group, that carries a `summary`, an evidence `ref`, or a `rule`, **When** it's recorded, **Then** the table is refused, and the refusal names the field.
2. **Given** an applied security entry with a commit, **When** it's recorded, **Then** wfctl checks the commit is on the branch, stores the count of correcting commits instead of the SHAs, and lists `commits` among the entry's withheld fields.
4. **Given** a trunk whose `wfctl.json` sets `file_security_findings: true`, **When** a security entry with a summary, a rule, an evidence ref, and a commit is recorded, **Then** it's stored as given, with no `withheld` list.
5. **Given** a branch whose own `wfctl.json` sets `file_security_findings: true` while the trunk leaves it off, or a trunk wfctl can't read, **When** the same entry is recorded, **Then** it's refused as in scenario 1.
3. **Given** an entry with `vulnerability: "confirmed"`, **When** measure runs, **Then** it counts it as a confirmed vulnerability. An entry that gives no value reads as unknown, never as "not a vulnerability".

---

### User Story 4 - Each install leaves a lasting record (Priority: P2)

Every `wfctl install-skills` appends one `install` event per layer to the branch's event log, after the manifest is saved. The event holds the layer, the wfctl version, the bundle's content hash, the kind of source, and the source commit when there is one. `wfctl measure` lists every install in the measured interval with its hash, and dates each review run's bundle from the install before it.

**Why this priority**: It's #1125, and it lets a measurement say which skills a review ran on.

**Independent Test**: Run `install-skills` twice from two bundles with different hashes, and check that the event log holds both installs with their hashes and times.

**Acceptance Scenarios**:

1. **Given** two installs from bundles with different hashes, **When** the event log is read, **Then** it holds two `install` events for `base` with both hashes, versions, and times.
2. **Given** an install that fails before the manifest is saved, **When** the event log is read, **Then** it has no `install` event for that install.
3. **Given** one install seen only in a transcript and one install with an event, both in the interval, **When** measure runs, **Then** it lists both, and the first one's hash reads as unknown.
4. **Given** an install with `--from <path>`, **When** the event is written, **Then** its `source_kind` is `directory`, and no field holds the path.
5. **Given** an install on a detached HEAD, **When** it finishes, **Then** it writes no event and prints a warning naming the missing branch.

---

### User Story 5 - The review skill tells the agent to record the table (Priority: P3)

`fanning-out-code-review` Step 5 gains one step: after reporting the disposition table to the user, the agent records it with `wfctl review findings`. The skill names the command and the file shape.

**Why this priority**: Without the step, the command exists and nobody runs it. It ranks below the command because it's one added instruction.

**Independent Test**: Install the skills with `uv run wfctl install-skills`, follow Step 5 on a scratch run folder, and record a table.

**Acceptance Scenarios**:

1. **Given** an installed tree, **When** the agent follows Step 5, **Then** the command it names runs and writes `findings.json`.

---

### Edge Cases

- A report has no severity lines and ends in `Verdict: Approve`. wfctl reads it as a clean review, and the table needs no entry for that slot.
- A report has no severity lines and ends in `Verdict: Request changes`. The verdict says something is wrong and no finding says what, so the table is refused.
- A report uses one of the existing severity forms, such as `Severity: HIGH` or a table cell. The coverage check and the measurement number the same findings, because they share one parser.
- A report mentions a severity word in ordinary prose, a heading, a quoted `Blocker: none`, or a code block. None of these is a malformed finding, and the table isn't refused for them.
- A report was written before this change. Measurement reads it as before, and the format check runs only when a table is recorded.
- The agent re-records a run. The new table replaces the run's `findings.json`, so the agent can correct a mistake.
- An entry names a slot that has no report in the run, or a finding number past the last one. The table is refused.
- An entry is marked `security`, or the group is `security`, in a repository whose trunk doesn't opt in to filing security findings. It can't hold a summary, an evidence ref, or a rule, its commits are stored as a count, and measurement copies no summary or evidence ref from any record.
- A security finding is held for the maintainer because the repository doesn't allow filing. Its disposition is `unverified` with evidence kind `held`, and measure counts it as unresolved.
- A security finding duplicates another. It carries `same_as` like any finding, and counts once among confirmed vulnerabilities.
- A disposition of `escalated` is allowed only in a group that runs `testing-review`.
- A worktree has no branch when `post_create` runs `install-skills`. The install succeeds, writes no event, and warns.

## Requirements _(mandatory)_

### Functional Requirements

**Finding records (#1159)**

- **FR-001**: wfctl MUST provide `wfctl review findings <group> [--run N] --file <path>`, taking a JSON list of entries. `--run` defaults to the group's latest completed run.
- **FR-002**: Each entry MUST carry `slot`, `n`, `disposition`, and an `evidence` object with a `kind` and a `ref`, and MAY carry `same_as`, `rule`, `commits`, `summary`, and `security`.
- **FR-003**: wfctl MUST number the findings in each counted report by position among its severity lines, and a finding's ID MUST be `<group>/<run>/<slot>/<n>`, such as `code/001/c2/2`.
- **FR-004**: The command MUST refuse the whole table, and write nothing, when the run isn't complete, an entry names a finding wfctl didn't number, a numbered finding has no entry, or a disposition isn't one of `applied`, `accepted`, `rejected`, `unverified`, `deferred`, or `escalated`.
- **FR-005**: The command MUST refuse `escalated` outside a group that runs `testing-review`.
- **FR-006**: The command MUST refuse an `applied` or `accepted` entry that names no commit, and any commit that isn't on the branch, checking git rather than the table.
- **FR-007**: The command MUST refuse a `same_as` that names a finding with no record, a later run, a run of another group, or a loop.
- **FR-008**: A security finding is any entry in the `security` group or marked `security` in another group. Until #1175 sets a storage policy, the command MUST refuse a `summary`, an evidence `ref`, or a `rule` on a security finding, unless the trunk opts in (FR-008e).
- **FR-008a**: For a security finding in a repository that doesn't opt in, the command MUST check each correcting commit is on the branch, then store `commit_count` instead of `commits`.
- **FR-008b**: Each security finding's entry MUST list the fields wfctl withheld, as `withheld`, such as `["summary", "evidence.ref", "rule", "commits"]`. A reader reports a withheld field as `withheld`, never as unavailable or 0. The rule that decides which fields are withheld lives in one place, so #1175 can replace it without changing `findings 1`.
- **FR-008e**: A repository opts in when `wfctl.json` on the trunk sets `file_security_findings` to `true`, read the same way `wfctl issue create` reads it (`security-findings-filing-opt-in`). In an opted-in repository a security finding is stored like any other finding, with no `withheld` list. The branch's own `wfctl.json` is never read for this, and a trunk that can't be read counts as not opted in.
- **FR-008c**: Any entry MAY carry `vulnerability`, one of `confirmed` (a vulnerability someone could exploit), `weakness` (a hardening recommendation or defense-in-depth concern, not exploitable as reported), or `not-security` (the finding holds but isn't a security issue). An entry without it reads as unknown. The agent sets it from the check it already makes when resolving a finding, and wfctl stores it without judging it.
- **FR-008d**: `evidence.kind` MUST be one of a fixed list, so measurement can count dispositions by evidence: `test`, `check`, `code`, `issue`, `held`, `doc`, or `none`. `held` marks an unfixed security finding held for the maintainer, and `issue` a filed one. The plan fixes the final list from `resolving-engineering-findings`.
- **FR-009**: `findings.json` MUST hold `format: "findings 1"`, the run, each counted report's SHA-256, and the entries. A field nobody gave MUST be left out, never written as null or 0.
- **FR-010**: Recording a run again MUST replace its `findings.json`.
- **FR-011**: The severity parser MUST move from the measurement sources into the review context, so the coverage check and the measurement count findings with one rule.
- **FR-012**: `fanning-out-code-review` Step 5 MUST tell the agent to record the disposition table with `wfctl review findings` after reporting it.
- **FR-012a**: The command MUST refuse the whole table when a counted report holds a malformed finding line, even when the same report also holds recognized findings. A malformed finding line is one of these three:
  1. A line that opens like a finding, with a severity word from the existing vocabulary followed by a separator, but in a form the severity parser doesn't recognize, such as `**Medium — ...**`, `3. minor: ...`, or `Nit: ...`.
  2. A `Severity` field whose value isn't in the vocabulary, such as `Severity: important` or `Severity: Informational`.
  3. A `# Finding <n>` heading, which the security report format uses, with no severity line before the next heading.
  The refusal names the report and the line. Lines in code blocks, lines indented as code, and severity words inside backticks are never malformed.
- **FR-012b**: The command MUST refuse the table when a counted report ends in `Verdict: Request changes` and holds no recognized finding.
- **FR-012c**: The severity vocabulary and the recognized forms MUST stay the existing ones (BLOCKER, WARNING, and NIT for code; BLOCKER, MAJOR, and MINOR for plan and testing reviews; CRITICAL to LOW after `Severity:` for security). This branch adds no severity word, report format, or parser.
- **FR-012d**: The review skills MUST tell each reviewer to write every actionable finding in the recognized format, whether the verdict is Approve or Request changes.
- **FR-012e**: `fanning-out-code-review` Step 5 MUST tell the coordinating agent to check, while it reads the reports to reconcile them, for any concern written outside the recognized format. It adds no model call and no review pass.
- **FR-012f**: When a report is refused for its format, the coordinating agent MUST ask for a formatting correction of that report, and MUST NOT rerun the review. A correction changes only the format, and the coordinating agent checks that no finding was added, removed, or changed.

**Measurement of findings (#1159)**

- **FR-013**: `wfctl measure` MUST write a `finding` record for each entry, holding `id`, `group`, `run`, `slot`, `severity`, `disposition`, `evidence_kind`, `same_as`, `security`, `vulnerability`, `rule`, `commits`, `commit_count`, and `withheld`, and no summary or evidence ref. A field the entry withheld stays withheld in the record.
- **FR-013a**: The summary MUST report security findings separately: raised per slot and per run, confirmed vulnerabilities, and each disposition, with the evidence kind behind it.
- **FR-013b**: For effort, the summary MUST report each finding's correcting commit count, and for each run the effort measure already reports (tokens, review time, and the commits made before the next run). Token effort per finding isn't attributable until the stage classifier in #1180 ships, and reads as `unavailable` with reason `not-attributable`.
- **FR-014**: The summary MUST report, per run, per group, and per slot, the findings raised, distinct, and repeated, and the count of each disposition. A finding's reviewer MUST join to the model the run requested and the model the transcript observed.
- **FR-015**: A run with no `findings.json`, or one that doesn't parse, MUST read as unavailable with a reason, never as 0.
- **FR-016**: A correcting commit MUST read as verified when a later completed run of the same group covers it and no finding in that run has `same_as` pointing to the fixed finding, or when a `verify` event after the commit exited 0. Otherwise it reads as unverified. Verification is worked out at read time and never stored. A security finding's commits are withheld unless the trunk opts in, and a withheld finding's verification reads as `withheld`.

**Install history (#1125)**

- **FR-017**: `wfctl install-skills` MUST append one `install` event per layer to the branch's event log, after the manifest is saved.
- **FR-018**: The event MUST carry `layer`, `wfctl_version`, `content_hash`, `source_kind`, and `source_commit` when there is one, and MUST NOT carry a filesystem path.
- **FR-019**: An install that fails before the manifest is saved MUST write no event.
- **FR-020**: An install with no branch MUST write no event and print a warning naming the missing branch.
- **FR-021**: `wfctl measure` MUST list each install in the interval with its hash, report the hash as unknown only for an install seen only in a transcript, and date each review run's bundle from the install before it.

## Key Entities _(include if feature involves data)_

- **Finding**: one problem a reviewer raised in one report, identified by group, run, slot, and position. It carries the agent's disposition, its evidence, the correcting commits, and optionally the earlier finding it repeats.
- **Security finding**: a finding in the `security` group, or marked `security`. It uses the same model, and its record lists the fields wfctl withheld.
- **Confirmed vulnerability**: a security finding the agent marked `vulnerability: confirmed`. It's a property of the finding, not a separate record, so a false positive, a duplicate, or a hardening recommendation stays a security finding without counting as a vulnerability.
- **Finding record file (`findings.json`)**: the table for one run, beside that run's reports. It holds the format version, the run, a hash of each report it numbered, and one entry per finding.
- **Install event**: one line in the branch's event log for one layer's install, holding the version, the content hash, and the kind of source.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: For every recorded run, the count of finding entries equals the count of findings in its counted reports, and a table with even one missing entry is refused.
- **SC-002**: Someone comparing methods reads distinct, repeated, rejected, and fixed finding counts per group and per reviewer from `wfctl measure` alone, with no transcript open.
- **SC-003**: Every value nobody recorded reads as unavailable or unknown, and none reads as 0.
- **SC-004**: After any number of installs on a branch, every install's version and hash can be read back, and measure names the bundle each review run used.
- **SC-005**: Each issue's acceptance criteria pass with the other issue's code removed, since their tests live in separate files.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy`, followed by `wfctl verify`.
- New tests C1 to C10 and C16 for #1159, and C11 to C15 for #1125, as listed in `test-plan.md`, in separate test files per issue. Each case marked "Fails before" is seen failing first.
- C17: run `uv run wfctl install-skills`, follow `fanning-out-code-review` Step 5 on a scratch run folder, and record a table.
- `uv run wfctl doctor` and `uv run wfctl check config` stay clean.

## Assumptions

- Pre-specify design context loaded from `specs/1159-finding-records/design.md`.
- The maintainer chose both recommendations on 2026-12-14: `findings.json` in the run folder, and `install` events in the event log. The maintainer accepted both level-2 records on 2026-12-14.
- "Minimal stage and reviewer attribution" means a finding's review group and its reviewer slot. The token-stage classifier is out of scope and tracked in #1180.
- Reviewers start each finding with one severity line. Design.md lists how this is checked.
- The state directory exists, or can be created, when `post_create` runs `install-skills`.
- #696 reads `findings.json` and never writes it. Its owner agrees to that contract before implementation.
- Plan-review findings, PR comments, and where security findings are stored (#1175) are out of scope.
- Until #1175 ships, the security restriction applies in every repository that leaves `file_security_findings` off. This repository sets it to `true`, so its security findings keep the full record. Once #1175 ships, each project's policy decides which fields a record may keep.
- `vulnerability` records the agent's own classification. Judging whether the classification is right stays with #1088 and #871.

## Known limitation

wfctl can check that every recognized finding has a disposition. It can't check that a reviewer wrote every concern as a finding. A reviewer who approves and mentions a problem only in prose, such as "this name is a little misleading", leaves nothing for wfctl to number. The coordinating agent's check while reconciling (FR-012e) is the only guard against that, and it reads meaning, which no format check can.

The format rules were checked against the 7,323 review reports on the maintainer's machine on 2026-12-14. They flag 134 lines as malformed, and all but 6 are real findings in an unrecognized form, such as `**Medium — ...**`, `Severity: important`, or a `# Finding` heading with no severity. The 6 false positives are a security prompt one reviewer pasted into two reports, and a reviewer fixes them by rewording. No heading, ordinary prose, or code example was flagged.
