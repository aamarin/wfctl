# Feature Specification: A branch's measurement counts only the reviews it can prove are its own

**Feature Branch**: `1038-delivery-measurements`
**Created**: 2026-12-21
**Status**: Draft
**Input**: User description: "From design.md for #1038, proportionate. Reflect the issue's latest sections separating development rework, review performance (effectiveness), and released (escaped production) bugs. Defect management tooling is out of scope, covered by #1342."

## Overview

Every merged change in wfctl leaves a measurement: a summary of the reviews it ran, the findings those reviews raised, what was decided about each finding, and the tokens and time it cost. The maintainer reads these summaries to judge whether the engineering method is improving.

#1038 reports three outcomes separately, and this change keeps the per-branch evidence for each one honest:

1. Development rework is the work a review caused, such as a finding that was applied and the fix commits after a round.
2. Review performance is how well each review group finds real problems and what each catch costs.
3. Released bugs are failures of agreed behavior first found after the change shipped or reached production.

When an epic's children share one spec folder, a child's measurement currently counts reviews the epic or a sibling ran. That inflates both the child's rework and its review performance, and a reader that skips the summary's `uncertain` flag can't tell. After this change, a branch counts a review, a round, a finding, or a token figure only when its own records prove it, and it reports everything else as unknown, with the possible range.

This change produces trustworthy inputs for the first two outcomes. It doesn't validate findings, classify rework by reason, or count released bugs. Those stay in #1038's later baseline report, and defect tracking tools stay in #1342.

## Clarifications

### Session 2026-12-21

- Q: Does the ownership block give a possible range for dispositions, such as applied findings, as well as for reviews, rounds, and findings? → A: No. Confirmed disposition counts leave out unknown rounds, and the findings range covers what those rounds might add (FR-014). Derived from `design.md`, which lists ranges for reviews, rounds, and findings only. Detail in `scans/clarify.md`.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - A child branch in a shared folder reports only its own reviews (Priority: P1)

The maintainer measures a child branch of an epic. The epic's spec folder holds plan reviews and rounds from the epic and from earlier siblings. The summary counts only the reviews, rounds, and findings the child's own records tie to it, and it lists the rest as unknown with the possible range.

**Why this priority**: This is the defect the branch exists to fix. Every comparison of rework or review performance across deliveries reads these totals, so an inflated total corrupts every later comparison.

**Independent Test**: Build a shared folder in which a sibling and the child both wrote reviews and rounds, measure the child, and check the confirmed totals, the unknown counts, and the range.

**Acceptance Scenarios**:

1. **Given** a shared folder holding 5 plan reviews and 4 rounds recorded after the child started, where the child's reviewer wrote 2 of the reviews and the child's event log holds entries for 2 of the rounds, **When** the maintainer measures the child, **Then** the summary confirms 2 plan reviews with their tokens and 2 rounds with their 30 findings, reports 3 reviews and 2 rounds as unknown, and gives the range 2 - 5 reviews and 30 - 41 findings.
2. **Given** the same folder, **When** the maintainer reads the report, **Then** a line says how many reviews and rounds have unknown ownership, what the totals would be if they counted, and that their token use is unknown.
3. **Given** a shared folder in which nothing ties any review to the child, **When** the maintainer measures it, **Then** the report says the records can't establish the child's review total and gives the range, starting at 0.
4. **Given** a branch with its own spec folder, **When** the maintainer measures it, **Then** every review is confirmed and every figure matches what the measurement reported before this change.

---

### User Story 2 - A new round records who created it (Priority: P1)

When an agent saves a plan or testing review round, wfctl also writes an entry to the branch's own event log naming that round. A later measurement uses that entry, and only that entry, to confirm the round belongs to the branch.

**Why this priority**: Without the entry, a round in a shared folder can never be confirmed, so the child's findings would always read as unknown.

**Independent Test**: Save a round, check the entry in the event log, then measure the branch and check that the round is confirmed.

**Acceptance Scenarios**:

1. **Given** an agent saves a new plan review round, **When** the save completes, **Then** the branch's event log holds one entry naming the review, the round number, that this save created the round, the round's recorded time, and a checksum of the round file.
2. **Given** the event log can't be written, **When** the agent saves a round, **Then** the round is still saved, the command still succeeds, and wfctl prints a warning saying the round's ownership will read as unknown.
3. **Given** an agent saves the same round again, **When** the save completes, **Then** the new entry says this save didn't create the round.
4. **Given** two entries that both claim to have created one round, or an entry whose recorded time doesn't match the round file, **When** the maintainer measures the branch, **Then** that round reads as unknown.

---

### User Story 3 - The round-limit cost estimate uses only confirmed figures (Priority: P2)

When a review group reaches its round limit, wfctl prints an estimate of what another round would cost. The estimate reads only reviews the branch confirmed, with measured tokens, and tells review group runs apart from plan and testing reviews by a field rather than by group name.

**Why this priority**: The estimate is the one reader of review entries today. If it counts a sibling's review, it shows the maintainer a cost that isn't this branch's when they decide whether to add rounds.

**Independent Test**: Measure a branch whose summary mixes confirmed and unknown reviews, and one written before this change, then check the estimate for each.

**Acceptance Scenarios**:

1. **Given** a summary in which a group's last run is confirmed with measured tokens, **When** the estimate runs, **Then** it uses that run's tokens.
2. **Given** a custom review group named `plan` or `testing`, **When** the estimate runs, **Then** that group gets its own cost, and the plan and testing reviews don't stand in for it.
3. **Given** a summary written before this change, **When** the estimate runs, **Then** it reports the cost as unknown until the next measurement rebuilds the summary.

---

### Edge Cases

- If a confirmed review's reviewer log was deleted, the review stays confirmed and its tokens read as unavailable with a reason, and the confirmed token total is marked incomplete.
- If a plan review in a shared folder was written by the child's reviewer, it is confirmed as having happened, and its verdict and finding counts stay unknown, since every branch writes its results into one shared file. #1341 tracks recording which section a branch wrote.
- If a sibling's commits are stacked on the child's branch or merged into it, the shared commits and the timing of a round never confirm it.
- If rounds were recorded before wfctl wrote round entries, they have no evidence, so in a shared folder they stay unknown unless the maintainer corrects them. That includes an epic's own folder once it's shared, and no older round is exempt.
- If a review has unknown ownership, its tokens read as unavailable with the reason `unknown-ownership`, never as 0.
- If every review in a shared folder is unknown, the summary still reports confirmed totals of 0 alongside the range, and no reader takes those 0s as "no rework" or "no defects".

## Requirements _(mandatory)_

### Functional Requirements

**Ownership of each review and round**

- **FR-001**: A branch whose spec folder no other branch uses MUST confirm every fact about its reviews, and its figures MUST match the figures from before this change. An epic's own folder is shared once its `delivery.md` gives an issue to another branch, or names no issue wfctl can read, and FR-002 - FR-004 and FR-022 then apply to it. A folder is also shared when another branch with the same issue number has a state folder beside the branch's and resolves to the same spec folder. Two branches on one issue that each have their own spec folder share neither (maintainer, chat 2026-12-22).
- **FR-002**: In a shared spec folder, wfctl MUST confirm each fact about a review on that fact's own evidence. A review group run is confirmed, and so is a testing review built from the branch's reviewer's writes. A plan review is confirmed as having happened when the branch's reviewer wrote to the plan review file, and its tokens are confirmed when the branch's logs hold them. Its verdict and finding counts MUST read as unknown. A reviewer that only read the plan or testing review skill confirms no review.
- **FR-003**: A plan or testing round in a shared folder MUST be confirmed only when the branch has exactly one entry saying it created that round, and that entry's recorded time matches the round file. Its findings then count, each one once. Several branches can save one round, so each decision in it MUST count as the branch's only when one of the branch's own saves logged that entry's digest, or rewrote it from one the branch already owned. A decision no save of the branch's wrote MUST read as an unknown decision, counted apart (maintainer, chat 2026-12-22).
- **FR-004**: Timing, shared commits, and transcripts MUST never confirm a review or a round.
- **FR-005**: Each review in the summary MUST carry its kind (a review group run or a plan or testing review), an ownership mark for whether it happened and one for its results, each `confirmed` or `unknown` with a reason for an unknown, and its existing token figure. Each round's findings MUST carry the same ownership mark.
- **FR-006**: Every summary MUST carry an ownership block, including a branch with its own folder. The block holds the confirmed totals, the count of unknown reviews and rounds, and the possible range for reviews, rounds, and findings. It marks the confirmed token total incomplete when any confirmed review's tokens are unknown.
- **FR-007**: A token figure for a review of unknown ownership MUST read as unavailable with the reason `unknown-ownership`, never as 0.

**Recording a round**

- **FR-008**: When an agent saves a plan or testing review round, wfctl MUST append an entry to the branch's event log naming the review, the round number, whether this save created the round, the round's recorded time, and a checksum of the round file.
- **FR-009**: If wfctl can't write the entry, it MUST still save the round and succeed, and it MUST print a warning saying the round's ownership will read as unknown.

**The report**

- **FR-010**: When any review or round has unknown ownership, the report MUST say how many, what the review and finding totals would be if they counted, and that their token use is unknown. When none is confirmed, it MUST say the records can't establish the branch's review total and give the range.
- **FR-011**: The review table MUST mark a review of unknown ownership "(unknown ownership)", and a confirmed plan review with unknown results "(results unknown)" with its tokens shown.
- **FR-012**: The compact line MUST give confirmed and unknown review counts separately, such as "reviews 2 confirmed, 3 unknown (plan 5)".
- **FR-013**: The existing line listing reviews recorded before the branch's first record MUST stay, and the existing `UNCERTAIN` line MUST go back to meaning only that a record may be another branch's.

**Keeping the three outcomes apart**

- **FR-014**: The summary MUST keep the evidence of development rework (applied findings and the fix commits after a round) and the evidence of review performance (each group's findings, dispositions, and token cost) under the same ownership marks. That way, an unknown review raises neither figure. Confirmed disposition counts leave out every unknown round, and the ownership block gives no separate range for dispositions, since the findings range already covers the unknown rounds.
- **FR-015**: The summary and report MUST describe findings as raised and decided, never as validated defects or released bugs. This change MUST NOT count released bugs or record release or deployment milestones.
- **FR-021**: The measurement records MUST keep every review, round, finding, and round entry they read, including those of unknown ownership and those left out as recorded before the branch started. The summary MUST list each unknown review with its marks rather than drop it. That way, a later evaluation of review effectiveness, accuracy, reliability, or efficiency, or a maintainer's ownership correction, can still use them.
- **FR-022**: In a shared folder, every fixed finding MUST read as an unknown fix, in `fixed` and in fix effort, counted apart, never as the branch's and never dropped, even when the branch's own rounds raised the finding and decided its fix. Rounds, raised findings, decisions, reviews, and tokens keep their own evidence rules. Every figure MUST read this rule and FR-003's decision rule from one place. A folder only one branch uses keeps counting every fix as the branch's (maintainer, chat 2026-12-22, narrowing the earlier version that traced each fix through the rounds before it; recording a fix's owner at save time is #1363).
- **FR-016**: A confirmed total of 0 with unknown reviews present MUST NOT be presented as no rework, no defects, or a reason to lower the review round limit.

**Readers of the summary**

- **FR-017**: Every reader of the summary, including the round-limit cost estimate, MUST use only confirmed reviews, and it MUST report a cost as unknown when a figure it needs is missing.
- **FR-018**: The cost estimate MUST pick each group's last review by its kind, its ownership, and its measured tokens, and MUST NOT match plan or testing reviews by group name.
- **FR-019**: A summary written before this change has no kind or ownership marks. Readers MUST treat it as unmarked, say so, and never read it as confirmed. The next measurement rebuilds it from the stored records.
- **FR-020**: The summary's schema number MUST go from 1 to 2, and the classification rules version MUST move forward with it.

### Out of scope

1. Validating findings, classifying rework by reason (corrections to agreed behavior, test gaps, clarifications, cleanup, new scope), and scoring review groups on precision, recall, or repeatability. These belong to #1038's later baseline report, and agent judgments alone (#1340) don't validate them.
2. Counting released bugs and recording acceptance, merge, release, or first detection milestones. No deployment integration is added.
3. Defect tracking tools, including any external tracker, a defect lifecycle service, or an analytics platform. #1342 evaluates these separately.
4. Recording which section of the shared plan review file a branch wrote, tracked in #1341.
5. Working out older rounds' owners from transcripts, and rewriting stored measurements.
6. The merged PR, install source, and bundle hash fields, which go to a follow-up issue.

## Key Entities _(include if feature involves data)_

- **Review entry**: one review in the summary, either a review group run or a plan or testing review, with its kind, its two ownership marks, its findings and dispositions, and its token figure.
- **Ownership mark**: `confirmed` or `unknown`, with a reason code for an unknown. A review carries one for whether it happened and one for its results.
- **Ownership block**: the summary-wide confirmed totals, unknown counts, and possible ranges, plus the flag saying the confirmed token total is incomplete.
- **Round entry**: the event wfctl writes when it saves a round, naming the review, the round number, whether the save created it, its recorded time, and the round file's checksum.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: In a shared folder with sibling activity, a child's confirmed review, round, and finding totals equal the counts its own records support, in 100% of the test scenarios, including overlapping sibling activity.
- **SC-002**: No review of unknown ownership adds to any confirmed total, and no unknown token figure reads as 0, in any summary or report the tests produce.
- **SC-003**: A branch with its own spec folder reports the same figures before and after this change, with one exception. A reviewer agent that wrote several plan or testing passes has its tokens counted once, on its first pass, and each later pass reads them as counted in the first, as the issue's Deliverables require. The `iteration` breakdown credits those tokens to the first pass. The delivery's token totals in `values` don't change, since they sum the calls.
- **SC-004**: Every round an agent saves after this change can be confirmed by a later measurement, unless writing its entry failed and the warning said so.
- **SC-005**: The cost estimate never uses an unknown review's tokens, and it reports unknown for every summary written before this change.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, and `uv run mypy` pass, followed by one full `wfctl verify`.
- Tests cover each guarantee in `test-plan.md`: confirmed and unknown facts in a shared folder, overlapping sibling activity, the round entry and its write failure, conflicting or mismatched entries, unknown tokens never read as 0, the report and compact lines, the cost estimate's reads, and an unmarked older summary.
- `uv run wfctl measure` on this branch produces a summary with the ownership block and schema 2.

## Assumptions

- Pre-specify design context loaded from the branch's `design.md`.
- The amended `measurement-evidence-kept-with-specs` record, accepted on 2026-12-21, governs ownership, token availability, and the readers' rules.
- Recording a round always runs in a session on the branch, so the branch's event log is the right place for the round entry.
- No reader depends on schema 1, since the cost estimate is the only reader of review entries today.
- The three outcomes come from the issue's 2026-12-21 text, which the maintainer took into the agreed scope that day.
