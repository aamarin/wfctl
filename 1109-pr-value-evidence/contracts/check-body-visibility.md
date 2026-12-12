# Contract: `wfctl check-body` counts only visible disclosures

`wfctl check-body <file>` keeps its arguments, output format, and exit codes.
One rule changes: each required disclosure is searched for in the visible
text only.

| Body places the disclosure | Finding |
| --- | --- |
| in visible text, including after a closed `<details>` block | none |
| only inside `<!-- ... -->` | the finder's existing "isn't in the body" line |
| only inside `<details>...</details>`, open or closed | the finder's existing line |
| after an unclosed `<details>` | the finder's existing line |
| inside a fenced code block that quotes `<details>` or `<!--` | none, since the fence isn't a tag |
| in a `<details>` block's `<summary>` line | none, since GitHub shows it |
| only inside `<DETAILS class="x">` or after an unclosed `<!--` | the finder's existing line |

Known limit: markdown that renders nothing without being a comment, such as a
link reference definition (`[//]: # (text)`), still counts as visible.

Applies to: design exception reasons, plan sign-off reasons, the agent
sign-off line, agent-accepted record slugs, pre-open subjects that need a
person, and `change_sections` headings.

Unchanged: the drawing rule (`_shape.body_findings`), which still reads the
raw body, so a drawing inside `<details>` is checked as before; the
verification finding; and every message's text. No new section or content is required
(FR-013).
