# Feature Specification: An issue or PR filed through wfctl can carry a new SVG drawing

**Feature Branch**: `1090-issue-svg-attach`
**Created**: 2026-12-09
**Status**: Draft
**Input**: `design.md` in this folder, written by brainstorm, and issue #1090.

## Clarifications

### Session 2026-12-09

- Q: Which file types can be attached? → A: The four image types GitHub lists for attachments: SVG, PNG, GIF, and JPEG. Video is refused, since it can't carry alt text. Basis: GitHub's attachment docs, `gh help issue create` ("Video renders as a player and has no alt text"), and FR-003's alt-text check, derived unattended.
- Q: How many drawings does one command attach? → A: One. `--attach` and `--alt` take one file and its alt text, and a second drawing is attached with a second `wfctl issue attach`. Basis: `design.md` states every command with one file, and the issue format has one Visualization section, derived unattended.
- Q: Does the agent have to pass the body file to `attach`? → A: No. `--body-file` is optional. Without it, wfctl reads the item's current body and uses that. Basis: the retry in FR-008 has to work for a restarted session that no longer has the body file, derived unattended.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - File an issue with a new drawing (Priority: P1)

An agent filing an issue through the `writing-an-issue` skill draws a new SVG in the repository's drawing style. It files the issue with the drawing attached, and the drawing shows in the issue body where the skill placed it, with its alt text. Today the skill falls back to a table, mermaid, or ASCII, because wfctl can't carry the file.

**Why this priority**: This is the gap the issue reports, and every other story reuses its checks and its outcome codes.

**Independent Test**: File a test issue with `wfctl issue create --attach` against GitHub, open it, and check that the drawing shows inline with its alt text.

**Acceptance Scenarios**:

1. **Given** a body that references `./drawing.svg` and a valid SVG with alt text, **When** the agent runs `wfctl issue create --attach drawing.svg --alt "…"`, **Then** the issue is filed, the body shows the uploaded drawing in place of the reference, and wfctl reports `shown`.
2. **Given** a tracker backend with no `attach` verb, **When** the agent runs `wfctl issue create --attach`, **Then** wfctl reports `unsupported` and files nothing.
3. **Given** a file that fails a check, **When** the agent runs `wfctl issue create --attach`, **Then** wfctl reports `invalid` with the check that failed and files nothing.
4. **Given** the issue was filed and the upload then fails, **When** the command ends, **Then** wfctl reports `failed`, names the issue, and prints the command that retries the attach.
5. **Given** the backend's upload exits 0 but the body still references the local file, **When** wfctl reads the body back, **Then** it reports `not-shown` and names the issue.

---

### User Story 2 - Add a drawing to an existing issue (Priority: P2)

An agent adds a drawing to an issue that already exists, either while editing its body or on its own. This also retries an attach that failed after filing.

**Why this priority**: It's the recovery path for scenario 1.4, and the `writing-an-issue` skill edits issues as well as filing them.

**Independent Test**: Against a fake backend, run `wfctl issue edit --attach` and `wfctl issue attach`, and check the order of backend calls and the outcome codes.

**Acceptance Scenarios**:

1. **Given** an existing issue, **When** the agent runs `wfctl issue edit <id> --body-file body.md --attach drawing.svg --alt "…"`, **Then** wfctl checks the file, writes the body, attaches the drawing, and reports `shown`.
2. **Given** an issue filed without its drawing, **When** the agent runs `wfctl issue attach <id> drawing.svg --alt "…" --body-file body.md`, **Then** the drawing is attached and wfctl reports `shown`.

---

### User Story 3 - Add a drawing to a PR (Priority: P3)

After the agent opens a PR, it adds a drawing to the PR body with `wfctl change attach`. The same checks and outcome codes apply.

**Why this priority**: The maintainer chose one operation for issues and PRs, and the PR side needs only the verb. The instruction in `opening-a-change` that tells the agent to use it lands after #1109.

**Independent Test**: Against a fake backend, run `wfctl change attach` and check that it runs the PR section's verb. On GitHub, attach a drawing to this branch's PR and open it.

**Acceptance Scenarios**:

1. **Given** an open PR and a backend that maps `attach` for PRs, **When** the agent runs `wfctl change attach <id> drawing.svg --alt "…" --body-file pr-body.md`, **Then** the drawing shows in the PR body and wfctl reports `shown`.
2. **Given** a backend that maps `attach` for issues only, **When** the agent runs `wfctl change attach`, **Then** wfctl reports `unsupported`.

---

### Edge Cases

- The file is missing, empty, not an SVG, PNG, GIF, or JPEG, or over 10 MB. wfctl reports `invalid` and calls no backend.
- The alt text is empty. wfctl reports `invalid`, since a drawing with no alt text is unreadable to a screen reader and the issue asks for meaningful alt text.
- The body never references the file. wfctl reports `invalid`, since the tracker would otherwise append the drawing to the end of the body instead of where it belongs.
- The backend maps `attach` but not `content`, so wfctl can't read the body back. wfctl reports `unsupported` before the upload, because issue #1090 asks that visibility be verified for a supported destination and that an unsupported one be reported.
- No tracker is configured, or its config can't be read. wfctl reports `no-tracker` or `bad-config`.
- The upload doesn't finish in time. wfctl reports `timeout` and names the issue, since the upload may still have landed.

## Requirements _(mandatory)_

### Functional Requirements

- **FR-001**: The tracker config MUST accept an `attach` verb in its issue section and in its PR section, filled with the item's id, the file, the alt text, and the body file.
- **FR-002**: `wfctl issue attach`, `wfctl change attach`, and the `--attach` and `--alt` options on `wfctl issue create` and `wfctl issue edit` MUST run that verb, one file per command. `wfctl issue attach` and `wfctl change attach` MUST take an optional `--body-file`, and without it MUST use the item's current body.
- **FR-003**: Before any backend call, wfctl MUST check that the file exists, isn't empty, is an SVG, PNG, GIF, or JPEG whose content matches its type, and is 10 MB or smaller, that the alt text holds no newline or `]`, that the body holds exactly one reference to the file, that the alt text isn't empty, and that the body references the file. A failed check MUST report `invalid` and name the check.
- **FR-004**: Before any backend call, wfctl MUST check that the backend maps `attach` in the section the command needs, and `content` to read the body back. A missing verb MUST report `unsupported`.
- **FR-005**: `wfctl issue create --attach` and `wfctl issue edit --attach` MUST run the checks in FR-003 and FR-004 before writing anything, so a refused attach files or changes nothing.
- **FR-006**: After the backend's upload exits 0, wfctl MUST read the body back and report `shown` only when the body no longer references the local file and still holds the alt text. Otherwise it MUST report `not-shown`.
- **FR-007**: A backend that exits non-zero MUST be reported as `failed`, and one that doesn't answer in time as `timeout`.
- **FR-008**: When the issue was written and the attach then reported anything but `shown`, the output MUST name the issue and print the `wfctl issue attach` command that retries it.
- **FR-009**: Every outcome other than `shown` MUST exit non-zero.
- **FR-010**: A successful attach MUST be logged as the `issue-attach` or `change-attach` action.
- **FR-011**: The GitHub backend MUST map `attach` for issues and for PRs.
- **FR-012**: The `writing-an-issue` skill MUST send a new SVG drawing to `--attach`, and MUST no longer send it to a fallback form.
- **FR-013**: The `scaffold-tracker` skill MUST list `attach` for both sections and `content` for PRs, and MUST say that `create` prints the new item's reference as its first line, so the author of a custom backend knows what `attach` relies on.
- **FR-014**: `wfctl issue create` and `wfctl issue edit` MUST take `--body-file`, which reads the body from a file and can't be given together with `--body`. A relative reference in the body resolves against the body file's folder.
- **FR-015**: A usage error MUST exit 2 and run nothing: `--attach` without `--alt` or the reverse, `--body` together with `--body-file`, and `edit --attach` with no body.
- **FR-016**: A file path or alt text containing `#` MUST be refused as `invalid` before any backend call, since the tracker's attach syntax uses `#` to separate the two.

## Key Entities _(include if feature involves data)_

- **Drawing**: a local image file with its alt text. The body references it by its local path until the upload replaces the reference.
- **Attach outcome**: one of `shown`, `invalid`, `not-shown`, `unsupported`, `no-tracker`, `bad-config`, `failed`, or `timeout`, with the item's id when the item was written.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: An issue filed through wfctl with a new SVG shows the drawing inline on GitHub on the first try, confirmed by opening one test issue.
- **SC-002**: In 100% of the refused cases (a missing verb, or a file that fails a check), no issue is filed or changed.
- **SC-003**: In 100% of the cases where the issue was written and the drawing didn't show, the output names the issue and gives the retry command.
- **SC-004**: The `writing-an-issue` skill names no fallback form for a new SVG.

## Validation Strategy _(mandatory)_

- `uv run pytest -q`, with the new cases in `test-plan.md` against a fake backend.
- `uv run ruff check wfctl/ tests/` and `uv run mypy`.
- `uv run wfctl tracker-check` on the GitHub backend.
- `uv run wfctl install-skills`, then the attach commands the edited skills name, run as an agent would.
- One test issue filed through `wfctl issue create --attach` and opened on GitHub, and one drawing attached to this branch's PR.

## Assumptions

- Pre-specify design context loaded from `design.md` in this folder.
- GitHub renders an attached SVG inline and keeps its alt text, as test issue #1113 showed.
- GitHub's 10 MB image limit applies to SVG.
- A dangling local reference renders as a broken image on GitHub, so an issue left without its drawing shows that it's missing.
- The maintainer confirmed in chat on 2026-12-09 that a backend with `attach` but no `content` is refused as `unsupported` before anything is filed, and that a `#` in the file path or alt text is refused as `invalid`.
