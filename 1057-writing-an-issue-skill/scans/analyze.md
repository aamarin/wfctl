# Analyze scan

## Session 2026-12-08

- Verdict: satisfied
- Scanned: spec.md, plan.md, tasks.md — all three present and read, with test-plan.md, research.md, data-model.md, and contracts/
- Findings: 6 · Critical: 0 · Acted on: 6 · Accepted: 0
- Detail: /home/pfms/wfctl-specs/1057-writing-an-issue-skill/checklists/analysis-report.md

### Coverage

| Pass | Status |
| --- | --- |
| A · Duplication | Clear |
| B · Ambiguity | Clear |
| C · Underspecification | Clear |
| D · Constitution alignment | Clear (no constitution.md; the plan's AGENTS.md gates were read) |
| E · Coverage gaps | Resolved (3 MEDIUM, tasks fixed) |
| F · Inconsistency | Resolved (1 MEDIUM and 2 LOW, spec and tasks fixed) |
| G · Design-record contradiction | Clear (2 records read) |
| Requirement-to-task coverage | 100% |

### Findings

- **F · Inconsistency, MEDIUM**: FR-001 said `tracker-check` refuses any `search` placeholder other than `{query}` and `{limit}`, while the code and the contract allow `{me}` on every verb, and research R3 makes `{query}` required.
  → Fixed: FR-001 now names `{query}` as required and `{limit}` and `{me}` as allowed. Decided against changing the contract instead, because `{me}` is allowed on every verb today and the spec was the one artifact that disagreed.
- **F · Inconsistency, LOW**: T010 added `{me}` to `ALLOWED["search"]`, which no other verb does.
  → Fixed: T010 adds only `{query}` and `{limit}`. Decided against leaving it, because an entry no other verb has would suggest `{me}` is special for search.
- **F · Inconsistency, LOW**: FR-003 said every line prints as given, while research R3 and the data model drop blank lines and keep at most `limit`.
  → Fixed: FR-003 now says each non-blank line, up to the limit.
- **E · Coverage gaps, MEDIUM**: no task wrote the opening lines the drawing record's Consequences ask of `choosing-a-drawing.md` and `drawing-style.md`.
  → Fixed: T025 now writes both.
- **E · Coverage gaps, MEDIUM**: no task covered a comment the host refuses, which the data model records with `report-block issue-comment`.
  → Fixed: T044 and T067 now name it.
- **E · Coverage gaps, MEDIUM**: no task or case tested a `--security-findings` value other than `on` or `off`, which the CLI contract makes a usage error.
  → Fixed: T039, O49, and C36 now test `--security-findings maybe`.

The two spec fixes changed `spec.md`, so the test plan was refined in the same run. O1 and O3 match the new wording, and the `spec.md` input row holds the new blob id. All 17 input rows matched before the fixes, and every planned obligation has a task.

### Filing

Nothing filed. Every finding was fixed in the artifacts.

### Deferred

None.
