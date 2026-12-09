# Data model: PR descriptions lead with value and evidence

The feature adds no persistent state. It has four entities, and only one is
new code.

## PR template (repo file)

- Path wfctl seeds: `.github/pull_request_template.md`.
- Sections, in order: Summary (with Before / After under it), Capabilities
  delivered, Limitations and decisions, Validation, Engineering details,
  Related work. The shipped copy adds Type of Change. This repo's copy puts
  `Needs a spec?` and `Moves a boundary?` under Engineering details, outside
  any `<details>` block.
- Each section's guidance is an HTML comment. An optional section's comment
  holds a line starting `Omit this section when`, followed by the condition.
- Rules: a section holding a `change_sections` heading carries no marker
  (FR-005). Summary, Validation, and Related work carry none (FR-004).

## Omit marker

- A comment line inside a section, starting `Omit this section when`.
- Owned by the template. The skill reads it, and no check reads it.

## Visible text (derived, `_sections.visible`)

- Input: a PR body string. Output: the body with HTML comments and
  `<details>` blocks removed.
- Rules: an unclosed comment or `<details>` runs to the end of the body.
  Nested `<details>` close at the outermost `</details>`. `<details open>`
  counts as hidden. Tag names match in any case and with any attributes.
  Comments and tags inside fenced code are left alone. A block's `<summary>`
  text stays visible.
- Consumers: the five disclosure finders in `check_body_cmd`.

## Shipped-hash list (`wfctl/install/_pr_template.py`)

- `SHIPPED: dict[str, str]`, SHA-256 hex of the raw file bytes mapped to the
  release range, for example `"0.28.0 - 0.31.0"`.
- `CURRENT`: the hash of the template this wheel ships, kept apart from
  `SHIPPED` with no release label, since its release isn't cut yet. Doctor
  prints nothing when the repo's file matches it. When the shipped template
  changes, the old `CURRENT` moves into `SHIPPED` under the range that
  shipped it.
- `stock_release(repo_root) -> str | None`: the release range when the repo's
  template matches an older entry, otherwise `None`. It returns `None` for a
  missing, unreadable, or current file.
- Invariant: the hash of
  `wfctl/agents/configs/github/.github/pull_request_template.md` equals
  `CURRENT` (FR-016).
