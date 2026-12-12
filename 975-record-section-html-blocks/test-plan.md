# Test plan: HTML blocks and frontmatter comments no longer end a record section

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| issue #975 | 4f863ef0585ccecb793da09ef696d2ac94e761d0 |
| issue #979 | e337beb30235eab691f131482dd84054bca3b7ea |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters behavior, so
each case marked `yes` under `Fails before` is committed failing before the
code that makes it pass. No exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #975, shape 1 | The walk reads every line of a `<script>`, `<pre>`, `<style>`, or `<textarea>` block as not prose, up to and including the line holding any of the four end tags. The opener matches in any case, at the margin only since security run 006 (O16), and a block that closes on its opening line holds that line only. | unit | planned | C1, C2, C3 |
| O2 | handoff, "Extend it to the other CommonMark HTML block kinds" | The walk reads a `<?…?>`, `<!X…>`, or `<![CDATA[…]]>` block the same way, closing on the first line holding `?>`, `>`, or `]]>`. | unit | planned | C4 |
| O3 | issue #975 | A `## ` line inside one of these blocks doesn't end a record's section, for both the section lookup that `accept` uses and the threat model reader. | unit | planned | C5, C6 |
| O4 | handoff, "Keep the #959 refusals intact" | Writing a Log entry into a Log that ends in an unclosed `<pre>` or `<script>` block is refused, and `check-accept` names the problem. | unit | planned | C7, C8 |
| O5 | handoff, "Keep the #959 refusals intact"; `agent-accepts-own-records` | A person's accept line inside a `<pre>` block under `## Log` still counts, so the agent can't accept that record. | unit | planned | C9 |
| O6 | issue #975, shape 2; security run 005; the maintainer's choice to narrow | A comment closes on the first line holding `-->`, as on `main`, even when a `<!--` follows it on that line, and a `--!>` inside a comment block closes nothing. The walk then shows lines GitHub hides, which is safe for the threat model check. Following the reopened comment is #1001. | unit | planned | C16, C17 |
| O7 | issue #979 | A YAML comment such as `## Log` or `## Boundary` inside a closed frontmatter block isn't a section, so `accept` writes its Log line below the frontmatter. | unit | planned | C10 |
| O8 | issue #979 | A YAML comment `## Threat model` inside a closed frontmatter block isn't the threat model section. | unit | planned | C11 |
| O9 | `_frontmatter_end`'s rule for an unclosed block | A record whose frontmatter never closes is read as it is today, so nothing above the body is skipped. | unit | reused | C12, C13 |
| O10 | `_shape`'s rule that only fenced blocks are drawings | A `<pre>` block in a PR body isn't grouped as a fenced drawing, as today. | unit | planned | C14 |
| O12 | security run 001, s1 and s2; the maintainer's choice to read every line | A person's accept or `superseded` line below the first `## Log` line counts for the agent-accept refusals, even when a fence line inside `<pre>` or an indented `~~~~` in the frontmatter would make the walk read it as code. | unit | planned | C18, C19 |
| O13 | code run 001, c1 and c2 | `has_threat_model` starts below a closed frontmatter block, the same line the section reader in `_threat_codes` starts on. An indented `~~~~` in the frontmatter doesn't hide the real heading, and a YAML comment `## Threat model` isn't one. | unit | planned | C20 |
| O14 | security run 005, the run's own verification | No fence and no HTML block other than a comment opens on a line inside a `<div>`-style HTML block (CommonMark kinds 6 and 7), which ends at the next blank line. Its lines stay prose. | unit | planned | C21, C22 |
| O15 | security runs 005 and 006 and code run 002, every reviewer | `has_threat_model` and the `_threat_codes` reader both find a heading GitHub shows after a `<pre>` line inside a `<div>` block, a `<!--` inside a quoted attribute, a fenced `<!--` after a lone tag or an incomplete `<search` tag, an indented `<div>` in a list item, a `<pre>` after `<source`, a lowercase `<!x`, a `<pre>` indented in a list item, a `<pre>` after a lone `</pre>`, `</script>`, or `<pre/>`, and a `<pre>` after a line holding only a no-break space. | unit | planned | C23 |
| O16 | security run 006, every reviewer | Where the walk can't match GitHub, it reads a line as `main` did: a fence opens inside a `<div>`-style block, a kind 1, 3, 4, or 5 block opens only at the margin, and a declaration opens only on an uppercase letter. | unit | planned | C24, C25, C26 |
| O11 | handoff, "Exercise it for real" | `wfctl doctor` and `wfctl arch check-accept` read a scratch record with each new block kind under `## Threat model` the same way. | walkthrough | planned | C15 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: tests/test_md.py, a `## ` line inside each of the four type 1 blocks isn't prose, including after a blank line | O1 | yes |
| C2 | new: tests/test_md.py, `<PRE class="x">` opens a block and `<preview>` doesn't, and `<pre>` closes on `</script>` | O1 | yes |
| C3 | new: tests/test_md.py, a one-line `<pre>x</pre>` closes on its own line, and four spaces of indent open nothing | O1 | yes |
| C4 | new: tests/test_md.py, `<?`, `<!DOCTYPE`, and `<![CDATA[` blocks hide a `## ` line until their end marker | O2 | yes |
| C5 | new: tests/test_arch_records.py, `_section_bounds` doesn't end `## Log` at a `## ` line inside a `<pre>` block | O3 | yes |
| C6 | new: tests/test_arch_threat_codes.py, a heading inside a `<script>` block doesn't end the threat model | O3 | yes |
| C7 | tests/test_arch_records.py::test_a_log_entry_is_not_written_into_an_unclosed_block, with `<pre>` and `<script>` openers added | O4 | yes |
| C8 | new: tests/test_arch_records.py, `check-accept` names a Log that ends in an unclosed `<pre>` block | O4 | yes |
| C9 | new: tests/test_arch_records.py, a person's accept inside a `<pre>` block still counts | O5 | |
| C10 | new: tests/test_arch_records.py, `_append_log` on a record with `## Log` in its frontmatter writes below the frontmatter, and the frontmatter is unchanged | O7 | yes |
| C11 | new: tests/test_arch_threat_codes.py, a `## Threat model` YAML comment in the frontmatter isn't the threat model section | O8 | yes |
| C12 | tests/test_arch_records.py::test_an_unterminated_frontmatter_reads_and_edits_consistently | O9 | |
| C13 | tests/test_arch_records.py::test_the_agents_check_reads_a_record_whose_frontmatter_never_closes | O9 | |
| C14 | tests/test_md.py::test_an_html_block_is_not_a_fenced_block, formerly `test_a_comment_is_not_a_fenced_block`, extended with a `<pre>` block | O10 | |
| C16 | new: tests/test_md.py, `<!-- a --> <!-- b` and `<!-- a` / `--> <!-- b` both close the comment, so the `## x` below is prose | O6 | yes |
| C17 | new: tests/test_md.py, a `--!>` inside a comment block doesn't close it | O6 | |
| C18 | new: tests/test_arch_records.py, a person's accept after `<pre>`, a fence line, `</pre>`, and a second fence line still counts, and so does its `superseded` line | O12 | yes |
| C19 | new: tests/test_arch_records.py, a person's accept and `superseded` line that `_append_log` writes count when the frontmatter holds an indented `~~~~` | O12 | yes |
| C20 | new: tests/test_arch_records.py, `has_threat_model` and the `_threat_codes` reader agree on a record whose frontmatter holds an indented `~~~~`, and on one whose frontmatter holds a `## Threat model` YAML comment | O13 | yes |
| C21 | new: tests/test_md.py, `<pre>`, `<script>`, `<?php`, and `<!DOCTYPE x` open nothing after `<div>`, `<DIV class="x">`, `<span title="a>b">`, or `</details>`, so the heading after the blank line is prose | O14 | yes |
| C22 | new: tests/test_md.py, a comment still opens inside a `<div>` block, a `<pre>` after the blank line opens again, and a blank line inside a comment ends the `<div>` block | O14 | |
| C23 | new: tests/test_arch_records.py, `has_threat_model` and `_threat_codes.has_threat_model` read the heading after each of the ten shapes in O15 | O15 | yes |
| C24 | new: tests/test_md.py, a fence after `<span>` opens, so the `<!--` inside it opens nothing and `## x` after the fence is prose | O16 | yes |
| C25 | new: tests/test_md.py, an indented `<pre>` in a list item and a top-level ` <?x` open nothing, and an indented comment still opens | O16 | yes |
| C26 | new: tests/test_md.py, `<!x` opens nothing and `<!X` opens a declaration | O16 | yes |
| C15 | walkthrough: a scratch record with each new block kind under `## Threat model`, run `uv run wfctl doctor` and `uv run wfctl arch check-accept <slug>` | O11 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C2, C3, C21: case, attributes, a `>` inside a quoted attribute, indent, a mismatched end tag, a closing tag, and the near miss `<preview>` |
| P2 silence reads as success | C8: an unclosed block is reported, not passed |
| P3 presence stands in for the condition | no: no file presence or count is read |
| P4 two components compute the same fact and disagree | C5, C6, C15, C20, C23: the section lookup, the threat model reader, `doctor`, and `check-accept` read the same record |
| P5 gate trusts an input the gated actor can change | C9, C18, C19: a record author can't hide a person's accept from the agent's check inside a `<pre>` block, behind a fence line the walk misreads, or behind a fence line in the frontmatter |
| P6 fallback inherits another's state | no: the change has no fallback |
| P7 shipped step can't be invoked | no: no skill or command changes |
| P8 second host behaves like the first | no: the walk runs the same on every host |
| P9 install leaves state behind | no: nothing is installed |
| P10 wrong value crashes | C3, C12: an unclosed block and an unclosed frontmatter read without a crash |
| P11 skill instructions contradict the code | no: no skill changes |

## Escalations

- E1  Answered. Issue #975 asked how GitHub renders a comment that reopens
      on its closing line. The maintainer approved a render through GitHub's
      markdown API, and for `## A` / `<!-- a` / `--> <!-- b` / `## Heading` /
      `text` it returned only `<h2>A</h2>`. The walk follows that reading
      (O6).
- E2  Answered. CommonMark's HTML block types 6 and 7, such as `<div>`
      and `<details>`, end at a blank line and GitHub renders their
      content. Their lines stay prose, so the readers that collect content
      keep the visible text. Security run 005 found that a `<pre>` line
      inside one opened a block that hid the heading after it, so the walk
      now tracks them only to open nothing but a comment inside (O14).
- E3  Answered. The maintainer chose to narrow the branch after security
      run 005. Comments close at the first `-->` line as on `main` (O6),
      and following a reopened comment, which the Log writer needs, moves
      to #1001.

## Assumptions

- GitHub strips `<script>` and `<style>` blocks and shows `<pre>` content as
  preformatted text, so a `## ` line inside any of them never renders as a
  heading. This follows the CommonMark spec and wasn't checked against
  GitHub's API.
- `_frontmatter_end` stays the one rule for where frontmatter ends, and the
  section lookups skip a block only when it has a closing line.

## Completion criteria

Every `planned` case passes, each case marked `yes` was seen failing first,
the walkthrough in C15 shows `doctor` and `check-accept` agreeing, and E1 and
E2 are answered or carried into the PR body.

## Assessment

Pending: no assessor runs before code on this route (#878).

## Open clarifications

None.

## Implementation

Coverage: branch, `uv run pytest -q --cov=wfctl --cov-branch --cov-report=term-missing tests/test_md.py tests/test_arch_sections.py tests/test_arch_threat_codes.py tests/test_arch_records.py tests/test_shape.py`, read against `git diff -U0 52631a4f -- wfctl/`

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_md.py::test_a_heading_inside_a_raw_html_block_is_not_prose | failed at 94a468fb, all four tags: `AssertionError: assert ['a', '<pre>'...'</pre>', ...] == ['a', 'b']`; passes at 08989636 |
| C2 | tests/test_md.py::test_a_raw_html_opener_matches_any_case_and_attributes_but_not_a_longer_name, tests/test_md.py::test_a_raw_html_block_closes_on_any_of_the_four_end_tags | failed at 94a468fb: `AssertionError: assert ['<pre>', '##...', '## after'] == ['## after']`; passes at 08989636 |
| C3 | tests/test_md.py::test_a_raw_html_block_on_one_line_closes_there_and_four_spaces_open_nothing | failed at 94a468fb: `AssertionError: assert ['<pre>x</pre>', '## after'] == ['## after']`; passes at 08989636 |
| C4 | tests/test_md.py::test_the_other_end_marker_html_blocks_hide_a_heading | failed at 94a468fb, all three kinds: `AssertionError: assert ['a', '<?php'...', '## after'] == ['a', '## after']`; passes at 08989636 |
| C5 | tests/test_arch_sections.py::test_a_heading_inside_a_pre_block_does_not_end_the_section | failed at 94a468fb: `AssertionError: assert '## not a heading' == '## Next'`; passes at 08989636 |
| C6 | tests/test_arch_threat_codes.py::test_a_heading_inside_a_script_block_does_not_end_the_threat_model | failed at 94a468fb on a marker warning for `I1`; passes at 08989636 |
| C7 | tests/test_arch_records.py::test_a_log_entry_is_not_written_into_an_unclosed_block | reused, changed for O4: `pre` and `script` openers added; both failed at 94a468fb: `Failed: DID NOT RAISE ValueError`; passes at 08989636. The `reopened-comment` opener added for the earlier O6 was removed at bcf796d4 with the narrowing (E3) |
| C8 | tests/test_arch_records.py::test_check_accept_names_a_log_that_ends_in_an_unclosed_pre_block | failed at 94a468fb: `AssertionError: assert False`; passes at 08989636 |
| C9 | tests/test_arch_records.py::test_a_persons_accept_inside_a_pre_block_still_counts | can't fail before: the `<pre>` lines were prose and read as entries; passes at 08989636 |
| C10 | tests/test_arch_records.py::test_a_log_heading_in_the_frontmatter_takes_no_log_entry, tests/test_arch_sections.py::test_a_comment_in_the_frontmatter_is_not_the_section | failed at 94a468fb: the entry landed under `# A` instead of the last line of the real Log, and `_section_bounds` returned the frontmatter line; passes at 08989636 |
| C11 | tests/test_arch_threat_codes.py::test_a_threat_model_comment_in_the_frontmatter_is_not_the_section | failed at 94a468fb: `AssertionError: assert not True`; passes at 08989636 |
| C12 | tests/test_arch_records.py::test_an_unterminated_frontmatter_reads_and_edits_consistently | reused, unchanged; passes at 08989636 |
| C13 | tests/test_arch_records.py::test_the_agents_check_reads_a_record_whose_frontmatter_never_closes | reused, unchanged; passes at 08989636 |
| C14 | tests/test_md.py::test_an_html_block_is_not_a_fenced_block | reused, changed for O10: renamed, `Line.comment` became `Line.html`, and a `<pre>` block was added with `html` true; can't fail before on the `<pre>` part, since `_shape` already read it as prose; passes at a1f42954 and 08989636 |
| C18 | tests/test_arch_records.py::test_a_persons_accept_after_a_fence_hidden_in_a_pre_block_still_counts | failed at 2cdc5ea0: `AssertionError: assert False`; passes at 76a276eb |
| C19 | tests/test_arch_records.py::test_a_persons_accept_counts_after_a_fence_line_in_the_frontmatter | failed at 2cdc5ea0: `AssertionError: assert False`; passes at 76a276eb |
| C20 | tests/test_arch_records.py::test_the_threat_model_check_reads_the_frontmatter_as_the_section_reader_does | failed at 6eb98412, both shapes: `AssertionError: assert False is True` and `assert True is False`; passes at 933e5b2f |
| C21 | tests/test_md.py::test_no_raw_html_block_opens_inside_an_html_block_that_ends_at_a_blank_line | failed at d7962ff0, all 20 cases: `AssertionError: assert '<div>' == '## x'`; passes at bcf796d4. Renamed at 50060680, and its four fence cases dropped, since a fence there opens as on `main` (O16). The `</pre>` and `<pre/>` openers, from code run 002, failed at a7f2d7fa: `AssertionError: assert '</pre>' == '## x'` and `assert '<pre/>' == '## x'`; pass at ce7f2394 |
| C22 | tests/test_md.py::test_a_comment_still_opens_inside_an_html_block_that_ends_at_a_blank_line, tests/test_md.py::test_an_html_block_that_ends_at_a_blank_line_ends_there | can't fail before: the walk tracked no `<div>` block, so it opened the comment and the `<pre>`. These pin that the fix stops at the blank line and still opens a comment; pass at d7962ff0 and bcf796d4 |
| C23 | tests/test_arch_records.py::test_the_threat_model_check_reads_a_heading_github_shows_after_html | the first two shapes failed at d7962ff0: `AssertionError: assert False`, and pass at bcf796d4. The next eight, added for security run 006 and each checked with GitHub's markdown API, failed at 50060680 with the same line and pass at d02dfa85. The last four, from code run 002 (a lone `</pre>`, `</script>`, or `<pre/>`, and a line holding only a no-break space), failed at a7f2d7fa with the same line and pass at ce7f2394 |
| C24 | tests/test_md.py::test_a_fence_opens_inside_an_html_block_that_ends_at_a_blank_line | failed at 50060680: `AssertionError: assert ['a', '<span>', '```'] == ['a', '<span>', '## x']`; passes at d02dfa85 |
| C25 | tests/test_md.py::test_a_raw_html_block_opens_only_at_the_margin | failed at 50060680: `AssertionError: assert ['- item'] == ['- item', '  <pre>', '## x']`; passes at d02dfa85 |
| C26 | tests/test_md.py::test_a_declaration_opens_only_on_an_uppercase_letter | failed at 50060680: `AssertionError: assert [] == ['<!x', '## x', '>']`; passes at d02dfa85 |
| C15 | walkthrough | ran at 08989636 with a scratch record holding `<pre>`, `<script>`, `<?x`, `<![CDATA[`, and a reopened comment between the threat model's lists, and `## Log` as a YAML comment in its frontmatter. `uv run wfctl doctor` gave no threat model warning, and `uv run wfctl arch check-accept` reported it would accept. With `<pre>` appended after the Log, `check-accept` refused it, naming the unclosed HTML block. The record was removed afterwards |
| C16 | tests/test_md.py::test_a_comment_block_closes_at_its_first_closing_line_even_when_it_reopens | failed at d7962ff0: `AssertionError: assert [] == ['## x']`; passes at bcf796d4. Replaces the reopen tests from 94a468fb, 680d64e2, and ae38bd69 |
| C17 | tests/test_md.py::test_a_bang_closer_does_not_end_a_comment_block | can't fail before: `main`'s rule closes only at `-->`; passes at d7962ff0 and bcf796d4 |

Two existing tests changed their expected message for O4, since the refusal now names HTML blocks:
`tests/test_arch_records.py::test_check_accept_names_a_log_that_ends_in_an_unclosed_block` and
`tests/test_arch_records.py::test_a_predecessor_the_mark_cannot_be_written_to_is_refused[unclosed-log]`.
Each expected "an unclosed comment or code block" and now expects "an unclosed comment, HTML block, or code block". Both pass at 08989636.

### Gaps

The analysis ran and found no uncovered decision in the changed lines. It ran again at 76a276eb for `_every_log_entry`, and tests/test_arch_records.py covers every branch of the rewritten reader. It ran again at bcf796d4 for the narrowed walk, and `wfctl/core/_md.py` has full branch coverage, 69 statements and 16 branches, from tests/test_md.py, tests/test_arch_records.py, tests/test_shape.py, tests/test_arch_sections.py, and tests/test_arch_threat_codes.py.
