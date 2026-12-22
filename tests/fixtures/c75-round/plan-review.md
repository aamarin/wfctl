# Plan Review Report

Review state: completed
Review type: full

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | bbf5c5445fb40993f21df0c609b6f7808e03272d | technical strategy |
| spec.md | c6e797401ed3e7f522fc3353b1e6a5ab2afbd7e7 | requirements |
| design.md | 39327bb2a768e88e28acf2172be7e6503a746c07 | design-record index |
| contracts/draft-file.md | 62f79693a4475810c39393324b062a46552b4db2 | file contract |
| test-plan.md (planned part) | dd4a7f9fa688d9f10880c2f6c524c546b3de3b9c | test plan |

## Review scope

- Full review: no earlier report
- Lenses: requirements and traceability, architecture and boundaries, adversarial implementation and verification
- Conditional lenses: security and reliability did not apply, since the change crosses no trust boundary
- Existing code inspected: `notes.py`
- Reviewers: the three lenses above, run in sequence by one agent

## Summary

BLOCKER: 1
MAJOR: 5
MINOR: 1

## Findings

### PR-001: The plan writes the draft file in place

- Priority: BLOCKER
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `contracts/draft-file.md`: "The app writes a temporary file and renames it, so a crash leaves the old file whole."
  - `plan.md §Changes`: `keep_draft` "opens `drafts.json`, and writes every draft into it in place"
- Finding: A crash partway through the write leaves a damaged file, and every draft in it is lost.
- Why it matters: FR-001 and SC-001 ask for drafts that outlive a crash, and the contract says how.
- Suggested response: Have the plan write a temporary file and rename it, as the contract says.
- Corroborated by: single reviewer

### PR-002: Loading drafts fails when there's no file

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: open
- Evidence:
  - `contracts/draft-file.md`: "A missing file means there are no drafts."
  - `plan.md §Changes`: `load_drafts` "raises `FileNotFoundError` when the file is missing"
- Finding: The app has no draft file the first time it runs, so loading drafts fails then.
- Why it matters: Nobody could keep a first draft, since `keep_draft` loads the drafts before it adds one.
- Suggested response: Have `load_drafts` return no drafts when the file is missing.
- Corroborated by: single reviewer

### PR-003: The verification step runs one old test

- Priority: MAJOR
- Category: Verification
- Status: open
- Evidence:
  - `test-plan.md §Cases`: C1 to C4 and C6 are new tests
  - `plan.md §Verification`: runs only `test_a_saved_note_is_kept`, which is C5
- Finding: The command the plan names runs none of the new cases.
- Why it matters: The PR could open with every new case failing.
- Suggested response: Name a command that runs the whole test file.
- Corroborated by: single reviewer

### PR-004: Keeping one draft rewrites all of them

- Priority: MAJOR
- Category: Risk / Performance
- Status: open
- Evidence:
  - `plan.md §Changes`: `keep_draft` writes every draft each time
  - Measured on this computer: 5,000 drafts take about 40 ms to write, and 10 drafts take under 1 ms
- Finding: The time to keep a draft grows with the number of drafts.
- Why it matters: Someone with thousands of drafts could notice a pause.
- Suggested response: Consider a format that can add one draft without rewriting the rest.
- Corroborated by: single reviewer

### PR-005: The plan never says which Python version it targets

- Priority: MAJOR
- Category: Missing Information
- Status: open
- Evidence:
  - `plan.md §Technical Context`: names no Python version
- Finding: The plan leaves out the Python version the code has to run on.
- Why it matters: Whoever writes the code could use syntax the project can't run.
- Suggested response: Name the Python version.
- Corroborated by: single reviewer

### PR-006: Two unsaved notes with one title share a draft

- Priority: MAJOR
- Category: Missing Decision
- Status: open
- Evidence:
  - `contracts/draft-file.md`: "Each key is a note's title"
  - `plan.md §Changes`: `keep_draft` adds the draft under its title, so a second one replaces the first
  - No source says whether two unsaved notes can have the same title, or which text to keep
- Finding: Someone who starts two notes with the same title loses the text of the first one.
- Why it matters: SC-001 says no unsaved text is lost in a restart. Keeping both drafts changes the agreed file format, and refusing the second one is a rule nobody has agreed to.
- Suggested response: Decides: maintainer. Either refuse a second draft with the same title, keep both, or accept that the later one wins.
- Corroborated by: single reviewer

### PR-007: Two names for a draft

- Priority: MINOR
- Category: Clarity
- Status: open
- Evidence:
  - `plan.md §Changes`: the `save` row says "unsaved note" where the rest of the plan says "draft"
- Finding: One row uses a second name for a draft.
- Why it matters: A reader has to work out that both names mean the same thing.
- Suggested response: Use "draft" in that row.
- Corroborated by: single reviewer


## Requirement-to-plan trace

| Requirement / criterion | Plan location | Review note |
| --- | --- | --- |
| FR-001 | plan.md §Changes | PR-001, PR-002, PR-006 |
| FR-002 | plan.md §Changes | covered |
| FR-003 | plan.md §Risks | covered |

## Assumptions challenged

- None identified.

## Reviewer disagreement

- None identified.
