# Plan Review Report

## Reviewed inputs

| Artifact | Content identity | Role |
| --- | --- | --- |
| plan.md | d449107b097b38091734df9bcb05c95f9db24b22 | technical strategy |

## Findings

### PR-001: A failed write destroys the user's existing file

- Priority: BLOCKER
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §4 The write`: opens PATH and writes each row to it
  - `spec.md FR-005`: leave PATH as it was
- Finding: Section 4 writes straight to PATH, so a write that fails partway leaves a cut-off file where the user's file was. The failure path doesn't give the result the spec requires.
- Why it matters: FR-005 requires that PATH stays as it was, and the plan can't meet it.
- Suggested response: Write to a temporary file and move it over PATH, in `plan.md §4`.
- Corroborated by: single reviewer

### PR-002: A missing folder has no exit code or message

- Priority: MAJOR
- Category: Requirement / Plan Mismatch
- Status: fixed
- Evidence:
  - `plan.md §3 A missing folder`: stops, with no exit code
  - `spec.md FR-004`: exit 2, and name the folder on standard error
- Finding: Section 3 says the command stops. The failure path doesn't give the result the spec requires, as in PR-001.
- Why it matters: A script that checks for exit 2 reads a missing folder as something else.
- Suggested response: State exit 2 and the message in `plan.md §3`.
- Corroborated by: single reviewer

### PR-003: Nothing in the test plan shows FR-005

- Priority: BLOCKER
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` Obligations: none traces FR-005 or US1 AS3
  - `test-plan.md` Cases: none makes a write fail
- Finding: No obligation or case covers a write that fails partway, so the code could ship without showing FR-005.
- Why it matters: A failed export could destroy the user's file, and every test would pass.
- Suggested response: Add an obligation for FR-005 and a case that makes a write fail partway.
- Corroborated by: single reviewer

### PR-004: C4 can't show all of O4

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C4: a plain payee only
  - `test-plan.md` O4: a comma, a quote, a newline, or a leading `=`
- Finding: C4 reads back a plain payee, so the quoting isn't tested.
- Why it matters: A payee with a comma could shift the columns and pass.
- Suggested response: Have C4 use each kind of payee.
- Corroborated by: single reviewer

### PR-005: The header row is not named

- Priority: MAJOR
- Category: Verification Gap
- Status: fixed
- Evidence:
  - `test-plan.md` C4: a plain payee only
  - `test-plan.md` O4: a comma, a quote, a newline, or a leading `=`
- Finding: C4 reads back a plain payee, so the quoting isn't tested.
- Why it matters: A payee with a comma could shift the columns and pass.
- Suggested response: Have C4 use each kind of payee.
- Corroborated by: single reviewer
