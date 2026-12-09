# Research: PR descriptions lead with value and evidence

The Technical Context has no NEEDS CLARIFICATION. Each entry below settles a
question the plan had to answer from the code.

## R1. Where the visibility rule goes in `check-body`

- Decision: Add `visible(body)` to `wfctl/_sections.py`. It removes HTML
  comments with the existing `_COMMENT` pattern, then removes every
  `<details>` block, nested blocks to the outermost closing tag, and an
  unclosed block to the end of the body. `check_body_cmd` computes the
  visible text once and passes it to `_section_findings`,
  `_exception_findings` (exception reasons and plan sign-off reasons),
  `_agent_accept_findings`, `_agent_sign_off_findings`, and
  `_pre_open_findings`. `_shape.body_findings` keeps the raw body, since the
  drawing rule isn't a disclosure.
- Rationale: `_sections.py` already owns comment stripping for the same
  reason, so the rule stays in one place. One call site changes, and the six
  finders listed in FR-012 all receive the same text. A `<details open>` tag
  counts as hidden too, as the spec's edge cases say.
- Tag matching: case-insensitive `<details` with any attributes, and
  `</details>`. A tag inside a fenced code block is quoted text, so the helper
  skips fenced lines for both comments and `<details>`, using
  `core.walk_markdown` the way `_section` does. Today's `_COMMENT` runs over
  fences, so `_section` keeps its own behavior and the new helper strips
  comments only outside fences.
- `<summary>` stays visible: GitHub shows a collapsed block's summary line, so
  the helper keeps the text of the `<summary>` element and removes the rest
  of the block.
- Not covered: markdown that renders nothing without being a comment, such as
  a link reference definition (`[//]: # (text)`). FR-012 names comments and
  `<details>` only, and the contract lists this as a known limit.
- Alternatives considered: changing each finder to strip on its own. We
  didn't choose it because six copies of the rule can drift, and the call site
  is the one place that sees every finder.

## R2. Where the shipped template hashes live

- Decision: A new module, `wfctl/install/_pr_template.py`, holds a mapping
  from SHA-256 of the raw bytes to the release range that shipped it, plus
  `stock_release(repo_root) -> str | None`. It's re-exported lazily from
  `wfctl/install/__init__.py`. The module's docstring says that a change to
  the shipped template moves the old `CURRENT` hash into `SHIPPED` under the
  release range that shipped it, and sets `CURRENT` to the new file's hash.
  C14 fails until both are done. A test also pins the 8 older hashes and
  their ranges literally, so a later edit can't drop or relabel one without
  a test change a reviewer sees.
- The 8 released versions, measured from the release tags:

  | Hash (first 12) | Releases |
  | --- | --- |
  | `8349a3d0bd30` | 0.15.0 - 0.16.0 |
  | `1d5b6c2fb3c5` | 0.17.0 |
  | `ea24e98e34a6` | 0.18.0 - 0.20.0 |
  | `9b0638045e50` | 0.21.0 |
  | `7dbc2917a7c8` | 0.22.0 |
  | `fb699f86c3fe` | 0.23.0 - 0.27.0 |
  | `4148435d3c5b` | 0.28.0 - 0.31.0 |
  | `dbdcfe08cbd1` | 0.32.0 |

  Releases before 0.15.0 shipped no template. The new template's hash is
  `CURRENT`, and a test fails when the shipped file's hash differs from it
  (FR-016), so the next template edit can't forget it.
- Rationale: The install context owns what `install-config` writes. A
  constant needs no file format and no packaging change.
- Alternatives considered: a data file under `wfctl/agents/configs/github/`.
  We didn't choose it because `install-config` copies that folder into the
  repo, so the hash list would land in every consumer.

## R3. Where doctor prints the line

- Decision: A reporter beside `_warn_missing_bootstrap` in `doctor_cmd`,
  before the "Nothing installed" gate, printed as a dim `ℹ` line in the style
  of `_report_unused_github_copy`. It never sets the exit code. It reads only
  `<repo_root>/.github/pull_request_template.md` and treats a missing,
  unreadable, or non-UTF-8 file as no line.
- Line text: `ℹ .github/pull_request_template.md is the PR template wfctl
  <range> shipped, unedited. A newer one leads with value and evidence.` and
  `update: <runner> install-config github --force` under it, where
  `<runner>` is `_runner(repo_root)`, as doctor's other repair lines print it,
  so a working-tree install prints `uv run wfctl`.
- Rationale: The record says doctor reports and never replaces, and a line
  outside the exit code keeps `/start-session` and CI green.
- Raw bytes, no line-ending normalization, as clarify derived from the
  record's "byte-identical".

## R4. How the skill finds optional sections

- Decision: `opening-a-change` Step 3 says to read each section's comment for
  a line starting `Omit this section when`, leave the section out when the
  condition holds, and answer every other section. The skill names no section
  and quotes no heading (FR-018). Where it routes a disclosure, it names the
  section's purpose first ("the section for limitations and decisions"), then
  the old name as a fallback ("Additional Context"), then the last section.
- Rationale: `test_skill_cross_references.py:1255` already forbids quoting
  the template's headings. Naming a purpose keeps older templates working.

## R5. Marker on a required section

- Decision: A test pins that this repo's template carries no omit marker in
  a section that holds a `change_sections` heading. `check config` doesn't
  gain a finding.
- Rationale: `template-marks-optional-sections` says a marker on a required
  heading has no effect on `check-body`, so a consumer's mistake there fails
  nothing. This repo's template is the one case the spec requires, and a test
  covers it.
- Alternatives considered: a `check config` finding. We didn't choose it
  because FR-013 keeps checks from gaining rules beyond visibility, and the
  record treats the marker as harmless.

## R6. Section names other tests pin

Tests that name the old sections change in the same commit as the text they
read: `test_install_config.py` (~430-484), `test_shape.py:137`,
`test_panel_stays_out_of_the_body.py`, `test_skill_cross_references.py:1255`,
`test_testing_review_post_code.py:503`, `test_testing_review_skill.py:958`,
and `test_test_planning_skill.py:1125-1132`. No Python code under `wfctl/`
matches on `Test Details` or `Additional Context`, so no check depends on
either heading.
