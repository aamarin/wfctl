# PR descriptions lead with value and evidence

Contexts: design-method, evidence-and-derivation, install-and-drift, consumer-repo

Mode: auto-approve was on for this brainstorm. Every gate below was answered
into this document and the records, and the maintainer approves them at the PR.

## Problem Statement

A PR description tells the maintainer what problem the change solves, what it
delivers, what was verified, and what is still unmet or waiting on a decision,
in that order. Engineering detail follows, sized to the change. A small fix
reads in under a minute, and a result such as #1085's 8 of 15 against a target
of 13 of 15 sits beside the capability it qualifies, not at the bottom.

## Recommended Direction

Rewrite the PR template around the seven sections #1109 lists, let the
template mark which sections a change can leave out, and keep every disclosure
a check requires where the reader can see it.

1. The template owns the sections and their order. A section the project only
   wants when it applies carries a line in its comment that starts
   `Omit this section when`. `opening-a-change` leaves such a section out when
   its condition holds, and answers every unmarked section as it does today
   (`template-marks-optional-sections.md`).
2. `opening-a-change` reports the evidence the change's own methods produced.
   It never collects a metric, runs a benchmark, or does research only to fill
   a section. A table in the skill says when each kind of evidence belongs in
   the body (the issue's conditional-reporting table).
3. `wfctl check-body` counts a required disclosure only where the reader sees
   it. Text inside an HTML comment or a collapsed `<details>` block doesn't
   count. This keeps a limitation or an agent's decision from being hidden in
   Engineering details.
4. `wfctl doctor` reports a PR template that is still an unedited copy of an
   older shipped template and prints the command that updates it. It never
   replaces the file (`doctor-flags-stock-pr-template.md`).

## Level 1: Behavior

### The new section order

Both the shipped template and this repository's template use this order. This
repository's copy adds its two required sections under Engineering details,
outside the collapsed part.

```
## Summary                     always: problem, outcome, value
### Before / After             omit when the change has no structure to draw
## Capabilities delivered      omit when Summary already names the one capability
## Limitations and decisions   omit when nothing is unmet, risky, or waiting on the reviewer
## Validation                  always: what was verified, what wasn't
## Engineering details         omit when there's nothing beyond the diff
  ### Needs a spec?            (this repo only, required by change_sections, visible)
  ### Moves a boundary?        (this repo only, required by change_sections, visible)
  <details> alternatives, supporting evidence </details>
## Related work                always: Closes #N, related issues, follow-ups, deployment actions
```

The current Checklist and Documentation checkbox lists are removed, since each
box restates something Validation or the diff already shows. Deployment Notes
moves into Related work as "deployment actions", included only when a reader
has to act. Additional Context is removed. Its two jobs move to Limitations and
decisions (open questions, decisions left to the reviewer) and Related work
(follow-ups and findings turned up in passing, with whether each was filed).

The shipped template keeps a Type of Change section, as today, since other
projects have no release-note category to carry that answer. It gets an omit
marker. The test pinning the difference between the two copies stays.

### What the reader sees, by kind of change

A localized bug fix, such as a one-line off-by-one in `check-body`:

```
## Summary
check-body missed a required section when it was the last heading in the body.
It now finds it, so a PR that answers the section no longer fails the check.

## Validation
A new test covers a body whose last heading is the required one. It failed
before the fix and passes after it. The full suite passes.

## Engineering details
### Needs a spec?
No. It fixes the section scan's end-of-body case and moves no boundary.
### Moves a boundary?
No. ...

## Related work
- Closes #N
```

Before / After, Capabilities delivered, and Limitations and decisions are left
out because each one's omit condition holds. That's 4 sections, where today's
template asks for 13.

A cross-boundary capability with a measurable target, such as #1085:

```
## Summary
...
## Capabilities delivered
- Issues are checked for duplicates before filing ...
## Limitations and decisions
- Duplicate detection found 8 of 15 known duplicates, against a target of 13 of 15.
  The target is unmet, and #NNNN tracks it.
- The agent accepted `record-x` under auto-approve.
## Validation
...
```

The unmet target is the first line of the second section a reader meets, not
the last line of Additional Context.

A research or verification evaluation keeps its result and its limits in
Limitations and decisions and Validation, and puts the method, effort, and
supporting tables under Engineering details in a collapsed block. Research
effort and token cost appear only because the evaluation measured them.

### States the skill and the check pass through

```
template has omit markers, condition holds        → section left out
template has omit markers, condition doesn't hold → section answered
template has no markers (an older seed)           → every section answered, N/A where empty
section is in change_sections                     → always answered; check-body enforces it
required disclosure in visible text               → check-body passes it
required disclosure only inside <details>         → check-body reports it missing
required disclosure only inside <!-- -->          → check-body reports it missing
no template in the repo                           → skill states the default shape, now the seven sections
```

Each line is true in its state. The one that needs care is the older seed. An
agent there answers every section, which is the current behavior, so nothing a
project relied on changes until the project adopts the new template.

### What existing installs see

```
$ wfctl doctor
✓ base: skills current (wfctl 0.33.0)
ℹ PR template: .github/pull_request_template.md is the template wfctl 0.31.0 shipped,
  unedited. The current one leads with value and evidence.
  update: wfctl install-config github --force
```

A template that matches no shipped version prints nothing, since the project
edited it. This repository's own template is edited, so doctor is silent here.
The line is informational and doesn't change doctor's exit code.

### Level-3 consequences of each behavior

| Behavior | What it requires underneath |
|---|---|
| Sections can be left out | Omit markers in both templates; a test that no `change_sections` heading carries one |
| Disclosures stay visible | check-body strips comments and `<details>` blocks before the disclosure finders search |
| Unmet criteria near the top | Template order; a test pinning the order in both copies |
| Existing installs learn of the update | A hash list of every shipped template, and a test that the current one is on it |
| No new evidence obligations | No check-body rule names an evidence section; a test that a 4-section body passes |

## Level 2: Architecture

- `docs/architecture/template-marks-optional-sections.md` governs
  design-method and consumer-repo.
- `docs/architecture/doctor-flags-stock-pr-template.md` governs
  install-and-drift and consumer-repo.

Both are accepted by the agent under auto-approve, and the maintainer reviews
them at the PR.

evidence-and-derivation moves no boundary, as recorded with `wfctl arch none`:
"check-body gains one rule, that a required disclosure counts only where the
reader sees it, outside HTML comments and collapsed details blocks; it stays
the same command reading the same artifacts, so no boundary moves".

## Level 3: Design

| checked | assumed |
|---|---|
| `check-body` keys on no heading except `change_sections` (`wfctl/cli.py`, `_section_findings`); the other finders search the whole body | GitHub renders a `### heading` inside `<details>` correctly when a blank line follows `<summary>` |
| Only `_sections.py` strips HTML comments (`_COMMENT`, line 42); the exception, sign-off, agent-accept, and pre-open finders search the raw body | No consumer relies on hiding a required disclosure in a comment |
| `install-config` is seed-once with no manifest entry, and refuses an existing file without `--force` (`cli.py` 8071-8078) | Hashing raw bytes is stable enough; a CRLF checkout of an unedited template would read as edited |
| 8 distinct shipped template versions exist across the 40 release tags | |
| `test_skill_cross_references.py:1255` forbids the skill from quoting the template's heading lines | |
| "Additional Context" and "Test Details" are named in `opening-a-change`, `test-planning/references/plan-contract.md`, two test-planning examples, and three test files | |

The CRLF assumption is falsified by a Windows checkout with `core.autocrlf`.
Normalizing line endings before hashing removes it, and the plan decides that.

The renamed sections mean the skills that name "Additional Context" or
"Test Details" as a fallback name the new section first and keep the old name
as a second choice, since repositories on older templates still have it.

## Software design decisions

No level-3 record. Each context's structural choice was settled by its
level-2 record or had no credible alternative, as recorded with
`wfctl step none brainstorm.software-design` for design-method,
install-and-drift, and evidence-and-derivation.

## Key Assumptions to Validate

- [ ] The #1085 and #1101 bodies, rewritten in the new shape, put every
      unmet criterion in the first two sections. Validated by rewriting both
      during implement and comparing them against the originals.
- [ ] A small change's body passes `check-body` with 4 sections. Validated by
      a body-check test.
- [ ] An agent reading an older template answers every section. Validated by
      running the skill against the 0.31.0 shipped template.

## MVP Scope

1. Both templates rewritten, with omit markers and the new order.
2. `opening-a-change` Step 3, Step 4, and the drawing section updated: omit
   markers, the evidence table, where each disclosure goes, and the default
   shape with no template.
3. `check-body` visible-text rule, with tests for comments and `<details>`.
4. The doctor line and the hash list, with install tests.
5. The fallback section names updated in `test-planning` and its examples.
6. The three example bodies (a bug fix, a cross-boundary capability, an
   evaluation) written against #1085, #1101, and one more, for the maintainer
   to review.

## Not Doing (and Why)

- SVG publishing for Before / After. #1090 owns it, and the text template
  doesn't need it.
- Architecture visualization. #1108 owns it.
- Changes to testing policy (#623), formal verification policy (#1079), review
  authority, or workflow stages. #1109 excludes them. The one exception is a
  wording amendment the maintainer asked for during clarify:
  `testing-policy.md` now asks for exemption claims in the PR body's
  validation or testing section instead of naming Test Details, and every
  requirement it sets is unchanged.
- Automatic replacement of an unedited template. It would rewrite a committed
  file without the user asking (`doctor-flags-stock-pr-template.md`).
- A check that unmet criteria appear near the top. Whether a criterion is
  unmet isn't visible in any artifact check-body reads, so the rule stays in
  the template and the skill.

## Open Questions

- The test plan decides whether the three example bodies are committed as
  skill examples or kept in the spec folder for the maintainer's review.
- #1090 may edit `opening-a-change/SKILL.md` at the same time. The second branch
  to merge rebases.
