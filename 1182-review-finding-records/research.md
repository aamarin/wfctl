# Research

## R1. Reading a report

- Decision: read headings under `## Findings`, outside fences, with one pattern per review. For a plan review, read the first `- Priority:` and `- Status:` lines under each heading, and take the first word of `Status`.
- Rationale: checked on 2026-12-15 against 69 plan reviews and 19 testing reviews in the spec store. Every report has a `## Findings` section, no ID repeats, no finding lacks a field, and one heading (`### PR-001 to PR-012`) names more than one finding.
- Alternatives considered: the severity-line parser code review uses. It doesn't read IDs or status, and it counts a word quoted in a fence.

## R2. Checking the report's own counts

- Decision: refuse a plan review whose `BLOCKER`, `MAJOR`, or `MINOR` line under `## Summary` disagrees with the open findings listed.
- Rationale: BLOCKER and MAJOR agree in all 69 reports. MINOR disagrees in 4. A disagreement means a finding is missing or a number is wrong, and either one needs correcting before the round is recorded.
- Alternatives considered: ignoring the counts. A finding written as a paragraph would then go unrecorded with nothing to show it.

## R3. Where status shows the gap

- Decision: a readiness line.
- Rationale: `/plan-review` section 1 matches the pass's annotation, and `done` with an annotation has no row. No gate reads the readiness lines.
- Alternatives considered: in `1182-undecided-findings-readiness-line.md`.

## R4. Matching a round to a pass

- Decision: by time. A round belongs to the last pass of its type that started at or before it was recorded.
- Rationale: passes have no report hash, and a report can be recorded only until the next pass overwrites it. The instructions record a round after its scan section is written, so the section's time always comes first. A damaged file has no recorded time, so its modification time stands in. The worst a wrong match does is show the reason on another pass, since a readable round always wins.
- Alternatives considered: matching by position. One unrecorded round would shift every later one.

## R5. Identity of `test-plan.md`

- Decision: hash the planned part, as `testing-review/SKILL.md` does.
- Rationale: the testing reviewer writes `Assessment` after the review, so the whole file's hash always differs from the one reviewed.
