# Testing review: An issue or PR filed through wfctl can carry a new SVG drawing

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 21b7ae83ac4a3fbb3944516130d5eccd0b81b955 | test plan |
| design.md | fc231461e544e69999394f8d886356338e12c7b9 | design |
| spec.md | 917f1eb50fd5225e71893360f8d3b95308d544ca | requirements |
| plan.md | 3768dfce145b47eb7cc9870e7a0125b8ca493e20 | plan |
| research.md | 9ab22a9c2cc9f6937d9d9358d036afaa3f35d4b9 | research |
| data-model.md | d8fba8169ae4160e63aa29c215ba9cd39c9b0241 | data model |
| quickstart.md | a9b156cb39db2918016fba460c48516aa4d9d7a4 | quickstart |
| contracts/cli.md | cf6524eb63206f26dc15bf2c8bac8ad8a25732ad | CLI contract |
| docs/architecture/backend-tracker-attaches-drawings.md | 5f0976bf74762fbf455af524fc56f9a7464b5ea9 | design record |
| docs/architecture/design/1090-attach-after-write.md | 20caad057e03d84360a0676633fb7061597a82ec | design record |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 | testing policy |
| issue #1090 | 75fafe062f47a20e6332fdeb80d8afa7d30949dd | issue |

Every identity matches the `Inputs` table in the plan.

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 330f60051e7878399b3f4cd370f2c85b0d81f1b9
- Context: fresh
- Rubric: every part

## Findings

### TR-001 · BLOCKER · fixed

- About: FR-004, E1
- Evidence: the earlier plan had no obligation for a backend that maps `attach` but not `content`. test-plan.md § Obligations has O23 (source "E1 answered (maintainer, chat 2026-12-09); FR-004") and § Cases has C25, where the fake's `create` never runs for `issue create --attach`, `issue attach`, and `change attach`. The `answered:` line under `Open clarifications` comes from the maintainer.
- Why it matters: the outcome has a case, so code that uploads a drawing it can't read back fails C25.
- Response: fixed by O23, C25, and the maintainer's E1 answer.

### TR-002 · MAJOR · fixed

- About: O3, C3
- Evidence: test-plan.md § Cases C3 asserts "the drawing rule's text for a new SVG names no table, mermaid, or ASCII fallback", as well as naming `--attach`.
- Why it matters: a skill that still names a fallback form fails C3.
- Response: fixed by the C3 change.

### TR-003 · MAJOR · fixed

- About: P1, C7, C8
- Evidence: test-plan.md § Cases C7 runs the targets `./drawing.svg`, `drawing.svg`, and an absolute path, a dropped alt text, and a URL ending in `drawing.svg` that reports `shown`. P1 cites C7.
- Why it matters: both the literal-target and the lookalike-URL implementations fail.
- Response: fixed by the C7 change.

### TR-004 · MAJOR · fixed

- About: O4, C4, C24, P4
- Evidence: test-plan.md § Cases C24 covers the 10 MB boundary, the alt text rules, `#` in the path, zero and two references, valid PNG, GIF, and JPEG, a leading comment or `DOCTYPE`, and a relative reference. C4 runs over the four attaching commands.
- Why it matters: each boundary named in data-model.md has a case.
- Response: fixed by C4, C5, C24. The narrower gap, a `.svg` holding text that isn't SVG, was TR-010 and is now fixed.

### TR-005 · MAJOR · fixed

- About: contracts/cli.md rules 1 to 4
- Evidence: test-plan.md § Obligations O24 and § Cases C26 cover `--body-file` on `create` and `edit`, each usage error with exit 2 and an empty fake log, and `edit --attach` with no body.
- Why it matters: a usage error that runs a backend verb or exits 1 fails C26.
- Response: fixed by O24 and C26.

### TR-006 · MAJOR · fixed

- About: O25, C27
- Evidence: test-plan.md § Cases C27 covers an `attach` timeout, a `content` that exits 1, and a `content` timeout after `create`, each asserting the item, the code, and the `retry:` line. O19 and C20 cover the non-zero exit.
- Why it matters: a dropped issue id or retry command after the write fails a case.
- Response: fixed by O25 and C27.

### TR-007 · MINOR · fixed

- About: O10, C11
- Evidence: test-plan.md § Cases C11 asserts that a failed attach after `create` appends `issue-create` and no attach action.
- Why it matters: suppressing the `issue-create` log fails C11.
- Response: fixed by the C11 change.

### TR-008 · MINOR · fixed

- About: O22, C6, C7
- Evidence: test-plan.md § Cases C6 shows `O5, O22` and C7 shows `O6, O22`.
- Why it matters: the cross-references agree both ways.
- Response: fixed by the `Shows` cells.

### TR-009 · MINOR · fixed

- About: O4, FR-016
- Evidence: the maintainer's `answered:` line under `Open clarifications` says a `#` in the file path or alt text is refused as `invalid` before any upload, spec.md FR-016 states it, and C24 covers both.
- Why it matters: the outcome has a source and a case.
- Response: fixed by the maintainer's answer, named in O4's source and case C24.

### TR-010 · MAJOR · fixed

- About: O4, C5, P3
- Evidence: data-model.md says an SVG "must start with `<svg`" after leading whitespace, a declaration, comments, and a `DOCTYPE`. test-plan.md § Cases C5 now covers an empty `.svg`, "a non-empty `.svg` holding plain text", and a `.png` with SVG text, each refused as `invalid`.
- Why it matters: a suffix-and-size check for SVG now fails C5.
- Response: fixed by the C5 change.

### TR-011 · MAJOR · fixed

- About: O13, C14, FR-013
- Evidence: spec.md FR-013 requires `attach` for both sections, `content` for PRs, and the first-line statement. test-plan.md § Obligations O13 and § Cases C14 now state all three.
- Why it matters: a skill that omits the `content` row or the first-line statement fails C14.
- Response: fixed by the O13 and C14 change.

### TR-012 · MINOR · fixed

- About: O12, C13
- Evidence: contracts/cli.md maps GitHub's `changes.content`. test-plan.md § Obligations O12 now says it "maps `changes.content` to `gh pr view` printing the title, a blank line, and the body", and C13 checks "both `attach` entries and `changes.content` as O12 states".
- Why it matters: a `github.json` with no `changes.content` fails C13.
- Response: fixed by the O12 and C13 change.

### TR-013 · MINOR · open

- About: O25, FR-008, C15, C27
- Evidence: spec.md FR-008 says that "when the issue was written and the attach then reported anything but `shown`, the output MUST name the issue and print the ... retry". data-model.md says `edit --attach` "runs the same steps with `edit` in place of `create`". test-plan.md § Cases C27 starts "after a successful `create`", C6 uses `create`, and C15 covers only the success order of `edit` then `attach`. No case has `edit --attach` with a failing `attach`.
- Why it matters: an implementation that prints the retry line and the id only on the `create` path passes every planned case.
- Response: add to C15 or C27 an `edit --attach` run whose `attach` exits 1, asserting `failed`, the given id, and the `retry:` line.

## Disagreements

test-plan.md § Escalations still lists E1 as held with "No source says", while spec.md Edge Cases and the maintainer's `answered:` line give the outcome, and O23 and C25 carry it. The `answered:` line settles it, so this isn't a gap.
