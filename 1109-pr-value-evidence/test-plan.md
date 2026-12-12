# Test plan: PR descriptions lead with value and evidence

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | b4422d6ca23bdce8d813ade563d74cfacd250881 |
| spec.md | bf2dde25d753803c3bf47dbe8de7a6ef7dbffef3 |
| plan.md | e7d71b26e8f2a5f503aea8615d51cdac796f4d63 |
| research.md | 22354a5f9c9196fe6148991bdc00e4ce7deff1b5 |
| data-model.md | 98c7c0eeb180a863d6f35d5fc3f1eb0b141fa473 |
| quickstart.md | ed4f40a106717233a100b7add840daa4f775be8b |
| contracts/check-body-visibility.md | f1acc0ea48781b59318d92e400650d2e3371042b |
| contracts/doctor-template-line.md | e32914f5bdbe80fc89ff2a6bfba0d1bda50a1f8e |
| contracts/template-sections.md | 5ac97bef48cf8e952b8f09cad09609222bfb3c43 |
| issue #1109 | 5e9f9844673dc304acf31db2355f261498421169 |
| docs/architecture/template-marks-optional-sections.md | b137b13f4ce4558e090352aa158d19cfdf504b90 |
| docs/architecture/doctor-flags-stock-pr-template.md | 67d5ab165625eaee7d82f5225028e13795661486 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/install-modes.md | 8809f9dc46c01804c89054ef7dab32b677e5bb34 |
| docs/architecture/a-rule-is-expressed-as-a-check.md | 81e9a7d67301935f73a6e3b97c9b06284310879f |

The two PR templates, `opening-a-change/SKILL.md`, `test-planning`'s contract
and examples, `wfctl/cli.py`, and the doctor and install modules are edited by
this change, so they have no row.

## Policy

`docs/architecture/testing-policy.md` applies. The change alters behavior, so
each case marked `yes` under `Fails before` has its test committed failing
before the code that makes it pass. The change edits `wfctl/agents/`, so it
can't claim the no-runtime-effect exemption, and the author runs
`uv run wfctl install-skills` and exercises the skill. It edits this
repository's PR template, which `wfctl check config` validates, so
`uv run wfctl check config` runs too.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #1109 Scope table; design.md "The new section order" | The shipped template and this repo's template carry Summary, Before / After, Capabilities delivered, Limitations and decisions, Validation, Engineering details, and Related work, in that order | unit | planned | C1 |
| O2 | design.md "The new section order" | This repo's template carries `Needs a spec?` and `Moves a boundary?` under Engineering details, outside any `<details>` block; the shipped template keeps Type of Change | unit | planned | C1, C2 |
| O3 | template-marks-optional-sections.md Decision; FR-003; FR-004 | In the shipped template, Before / After, Capabilities delivered, Limitations and decisions, Engineering details, and Type of Change each carry a comment line starting `Omit this section when`. In this repo's template, Before / After, Capabilities delivered, and Limitations and decisions carry one and Engineering details carries none. Summary, Validation, and Related work carry none in either | unit | planned | C3 |
| O4 | template-marks-optional-sections.md Consequences; FR-005 | In this repo's template, no `change_sections` heading carries an omit marker, and neither does any section that contains one at a higher level | unit | planned | C4 |
| O5 | template-marks-optional-sections.md Decision | `opening-a-change` leaves out a marked section when its condition holds, answers each unmarked section, and answers every section of a template with no markers | walkthrough | planned | C5, C6 |
| O6 | issue #1109 AC3, first half | A small change's 4-section body (Summary, Validation, Engineering details with both required answers, Related work) passes `check-body` under this repo's `wfctl.json`, with no evidence section required | unit | planned | C7 |
| O7 | issue #1109 AC3, second half; Conditional reporting table | `opening-a-change` holds the conditional-reporting table and says evidence comes from the methods the change applied, never collected to fill a section | unit | planned | C8 |
| O8 | design.md Recommended Direction 3; issue #1109 "Do not hide a material limitation inside a collapsed section" | A required disclosure that appears only inside a `<details>` block is reported missing, for each finder: design exception reasons, plan sign-off reasons, the agent sign-off line, agent-accepted record slugs, pre-open person subjects, and `change_sections` headings | unit | planned | C9 |
| O9 | design.md Recommended Direction 3 | A required disclosure that appears only inside an HTML comment is reported missing, for each finder that searches the raw body today | unit | planned | C10 |
| O10 | design.md "States the skill and the check pass through" | A disclosure in visible text, including text after a closed `<details>` block, still passes | unit | planned | C11 |
| O11 | doctor-flags-stock-pr-template.md Decision | `doctor` prints an informational line naming `wfctl install-config github --force` when the repo's PR template is byte-identical to an older shipped template | integration | planned | C12 |
| O12 | doctor-flags-stock-pr-template.md Decision | `doctor` prints no template line when the template is edited, is the current shipped template, or doesn't exist | integration | planned | C13 |
| O13 | doctor-flags-stock-pr-template.md Consequences | The template line doesn't change doctor's exit code | integration | planned | C12 |
| O14 | doctor-flags-stock-pr-template.md Consequences | The current shipped template's hash is `CURRENT`, and `SHIPPED` holds the hash of the template at every release tag that shipped one | unit | planned | C14 |
| O15 | install-modes.md seed-once row; doctor-flags-stock-pr-template.md Decision | `install-config` still refuses an existing template without `--force` | unit | reused | C15 |
| O16 | issue #1109 AC4; FR-019 | Review-panel output stays out of both templates and every body the skill writes, and the shipped template passes its own drawing check | unit | reused | C16, C17, C21, C28 |
| O17 | issue #1109 AC4; design.md Level 3; E1's `answered:` line | Skills that named Additional Context or Test Details as a fallback name the new section first and keep the old name as a second choice; the skill still quotes none of the template's heading lines | unit | planned | C18, C19 |
| O18 | design.md "States the skill and the check pass through", no-template row | `opening-a-change` Step 3's default shape names the seven sections | unit | planned | C20 |
| O19 | issue #1109 AC2 and AC5; FR-008; SC-002 | Bodies for a localized bug fix, a cross-boundary capability (#1085), and an evaluation, written with the installed skill, name every unmet criterion in Summary, detail it under Limitations and decisions, and carry no file inventory | walkthrough | planned | C21 |
| O20 | issue #1109 AC6; FR-017 | A repo whose template is edited keeps it byte for byte across `install-skills` and `doctor` | integration | planned | C13, C22 |
| O21 | FR-008, FR-010 | `opening-a-change` sends unmet criteria, risks, auto-approve decisions, pre-open person problems, and open questions to Limitations and decisions, falling back to Additional Context and then the last section, has Summary name each unmet success criterion in one line, and tells the agent to keep required disclosures outside collapsed blocks | unit | planned | C18, C23, C31 |
| O22 | FR-015; spec Edge Cases | `doctor` prints no template line and doesn't stop when the template can't be read, isn't UTF-8, or sits in a multi-template directory | integration | planned | C24 |
| O23 | spec Edge Cases; research.md R1; data-model.md visible text | An unclosed `<details>` or `<!--` hides the rest of the body, `<details open>` and `<DETAILS class="x">` count as hidden, and nested blocks hide to the outermost close | unit | planned | C25 |
| O24 | FR-014 and spec Edge Cases, from the 2026-12-09 clarification | A stock template that differs from a shipped version only in line endings prints no template line, and a stock template at another path prints none | integration | planned | C26 |
| O25 | contracts/check-body-visibility.md, fenced-code and summary rows | A `<details>` or `<!--` quoted inside a fenced code block hides nothing, so a disclosure after the fence still passes, and a disclosure in a `<summary>` line passes | unit | planned | C27, C29 |
| O26 | research.md R2; data-model.md shipped-hash list | `SHIPPED` holds exactly the 8 released templates (0.15.0 through 0.32.0) with their release ranges, `CURRENT` isn't in `SHIPPED`, and the shipped file's hash equals `CURRENT` | unit | planned | C14 |
| O27 | spec User Story 1 scenario 3 | An evaluation's body reports the effort it measured, and its method and supporting tables sit in a collapsed block under Engineering details | walkthrough | planned | C21 |
| O28 | contracts/check-body-visibility.md, Unchanged line | The drawing rule still reads the raw body, so a drawing problem inside `<details>` is still reported | unit | planned | C30 |
| O29 | contracts/doctor-template-line.md | The `update:` line names the program doctor's other repair lines name | integration | planned | C12 |

Sources by requirement: O1 is FR-001, O2 is FR-002 and FR-003, O3 is FR-004,
O4 is FR-005, O5 is FR-006, O6 is FR-013, O7 is FR-007, O8 and O9 are FR-012,
O11, O13, and O29 are FR-014, O12 is FR-015, O14 and O26 are FR-016 and
SC-004, O15 is FR-017, O16 is FR-019, O17 is FR-009 and FR-018, O18 is
FR-011, O19 is SC-001, SC-002, and SC-005, O21 is FR-008 and FR-010, and O27
is User Story 1 scenario 3.

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: each template's `##` headings, read outside comments, equal exactly the expected list in order (the seven sections, plus Type of Change in the shipped copy), so a leftover old section fails; this repo's carries the two required headings under Engineering details outside `<details>` | O1, O2 | yes |
| C2 | tests/test_install_config.py::test_shipped_pull_request_template_still_asks_for_the_type_of_change | O2 | |
| C3 | new: parametrized over the two templates, each section's marker presence matches O3's table for that template, Type of Change included for the shipped one | O3 | yes |
| C4 | new: for each `change_sections` heading in this repo's template, neither its own section nor any enclosing section carries an omit marker | O4 | yes |
| C5 | walkthrough: run the installed skill against this repo's new template for a one-line fix; the body leaves out the three marked sections whose conditions hold | O5 | |
| C6 | walkthrough: run the installed skill against the 0.31.0 shipped template; the body answers every section | O5 | |
| C7 | new: check-body passes the 4-section bug-fix body from design.md under this repo's `change_sections` | O6 | |
| C8 | new: `opening-a-change` holds each row of the conditional-reporting table and the rule against collecting evidence to fill a section | O7 | yes |
| C9 | new: parametrized over the six finders, a disclosure only inside `<details>` is reported missing | O8 | yes |
| C10 | new: parametrized over the five raw-body finders, a disclosure only inside `<!-- -->` is reported missing | O9 | yes |
| C11 | new: a disclosure after a closed `<details>` block, and one in a heading's visible body, passes | O10 | |
| C12 | new: doctor in a repo holding the 0.31.0 shipped template prints the update line naming `_runner`'s program and exits as it would without it | O11, O13, O29 | yes |
| C13 | new: doctor prints no template line for an edited template, the current template, and no template, and the edited template's bytes are unchanged afterwards | O12, O20 | |
| C14 | new: the hash of the shipped template file equals `CURRENT`; `SHIPPED` equals a literal table of the 8 hashes and ranges in research.md R2, which a reviewer checks against the release tags since CI clones without tags; `CURRENT` isn't a key of `SHIPPED` | O14, O26 | yes |
| C15 | tests/test_install_config.py::test_refuses_existing_without_force | O15 | |
| C16 | tests/test_panel_stays_out_of_the_body.py::test_the_shipped_template_leaves_no_mention_of_the_panel_in_a_body | O16 | |
| C17 | tests/test_shape.py::test_the_template_wfctl_ships_passes_its_own_drawing_check | O16 | |
| C18 | new: `opening-a-change`, `test-planning`'s contract, and the `cross-boundary-feature.md` and `non-behavioral-edit.md` examples name Limitations and decisions and Validation before Additional Context and Test Details | O17, O21 | yes |
| C19 | tests/test_skill_cross_references.py, the test that the skill quotes none of the template's heading lines | O17 | |
| C20 | new: Step 3's default shape names the seven sections | O18 | yes |
| C21 | walkthrough: write the three example bodies with the installed skill into the spec folder's `examples/`, and check each against #1085 and #1101: unmet criteria named in Summary, no file inventory, no review-panel output, and the evaluation's effort reported with its tables collapsed under Engineering details | O16, O19, O27 | |
| C22 | new: `install-skills` leaves an edited `.github/pull_request_template.md` unchanged | O20 | |
| C23 | new: `opening-a-change` tells the agent to keep every disclosure `check-body` requires outside collapsed blocks | O21 | yes |
| C24 | new: doctor with an unreadable template, a non-UTF-8 template, and a `PULL_REQUEST_TEMPLATE/` directory prints no template line and finishes | O22 | |
| C25 | new: check-body with an unclosed `<details>`, an unclosed `<!--`, `<details open>`, `<DETAILS class="x">`, and nested blocks treats the hidden text as missing | O23 | yes |
| C26 | new: doctor with the 0.31.0 template converted to CRLF, and with it copied to `docs/pull_request_template.md`, prints no template line | O24 | |
| C27 | new: check-body with a fenced block quoting `<details>` or an unclosed `<!--`, and an agent-accepted slug after the fence, passes | O25 | |
| C28 | new: this repo's template carries no mention of the review panel, by the same rule C16 applies to the shipped one | O16 | |
| C29 | new: check-body passes an agent-accepted slug that appears only in a `<details>` block's `<summary>` line | O25 | |
| C30 | new: check-body on a body whose broken drawing sits inside `<details>` still reports the drawing finding | O28 | |
| C31 | new: `opening-a-change` tells the agent to name each unmet success criterion in Summary in one line | O21 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C9, C10, C11, C25, C27, C29: `<details open>`, `<DETAILS class="x">`, a nested block, an unclosed block or comment, a tag or comment quoted in a fence, and a `<summary>` line |
| P2 silence reads as success | C13: a repo with no template prints no line and no error; C9: a disclosure only in a hidden block reads as missing, not found |
| P3 presence stands in for the condition | C9, C10: the text exists in the file but not where the reader sees it |
| P4 two components compute the same fact and disagree | C1, C4: the template and `change_sections` agree on the required headings; C14: the hash list and the shipped file agree |
| P5 gate trusts an input the gated actor can change | no: check-body gates nothing, and doctor's line informs without gating |
| P6 fallback inherits another's state | C6: an older template falls back to answering every section, not to the new omit rules |
| P7 shipped step can't be invoked | C5, C21: the installed skill is run as an agent would run it |
| P8 second host behaves like the first | C26: a CRLF checkout from a Windows host reads as edited and prints nothing |
| P9 install leaves state across versions | C12, C22: an older seed is reported, and an edited one survives install |
| P10 hand-edited value crashes code | C24: an unreadable or non-UTF-8 template prints no line and no crash |
| P11 skill instructions contradict the code | C18, C19, C20: the skills and the templates name the same sections |

## Escalations

- E1  `testing-policy.md` says an exemption claim goes in the PR body's
      Test Details section, and this repo's new template has no Test Details.
      Decides: maintainer. Held: the skill sends the claim to Validation, and
      the record stays as it is until the maintainer amends it or says the
      wording covers Validation.
- E2  No source said whether a template that differs from a shipped version
      only in line endings counts as unedited. Decides: maintainer. Clarify
      then derived FR-014's raw-byte rule from
      `doctor-flags-stock-pr-template.md`, which decides on "byte-identical",
      and O24 tests it. The maintainer confirms or overrules the derivation at
      the PR.

## Assumptions

- GitHub renders a `###` heading inside `<details>` when a blank line follows
  `<summary>`. Only the shipped templates rely on this, and C17's drawing check
  doesn't cover rendering.
- No consumer hides a required disclosure in an HTML comment on purpose.

## Completion criteria

Every `planned` case passes, each case marked `yes` was seen failing before its
code, C5, C6, and C21 have run on the installed skill, and E1 and E2 are
answered or named in the PR body.

## Assessment

Verdict: gaps

- TR-012 (MINOR) O16 is `reused`, and its cases C21 and C28 are new.
- TR-013 (MINOR) Nothing records that C14's literal hash table was checked against the release tags.
- TR-014 (MINOR) No obligation shows FR-009's rule that no skill treats a heading as what the testing policy requires.
- TR-015 (MINOR) C21 doesn't check that the bug-fix body reports no evidence its change didn't produce (User Story 1 scenario 4).
- TR-016 (MINOR) C12 doesn't check that doctor's line names the release range.
- TR-017 (MINOR) No obligation shows FR-010's rule to collapse only supporting detail.
- TR-018 (MINOR) No case shows the sixth finder, `change_sections` headings, reports a heading only in a comment (SC-003).

Reviewed: test-plan.md (planned part) 937f180f99162a8eed025387fcb8091eabcf166b on 2026-12-09T23:33Z

## Open clarifications

- E1  answered: the user had `testing-policy.md` amended on 2026-12-09. It
      asks for an exemption claim in the PR body's validation or testing
      section and names no heading, so the skill sending the claim to
      Validation satisfies it. The exemption, review, and maintainer
      confirmation requirements are unchanged.
- Q1  issue #1109 AC2 asks the maintainer to review the three example bodies
      for readability and completeness. Decides: maintainer.

## Implementation

Coverage: branch, `uv run pytest -q --cov=wfctl --cov-branch --cov-report=term-missing` on tests/test_sections.py, tests/test_check_body_visibility.py, tests/test_doctor_pr_template.py, tests/test_pr_template_hashes.py, tests/test_install_config.py, and tests/test_shape.py, read against `git diff -U0 $(git merge-base origin/main HEAD) -- wfctl/`

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_install_config.py::test_each_pr_template_has_exactly_the_new_sections_in_order, ::test_this_repos_required_sections_sit_visible_under_engineering_details | failed at 044a3a10: `AssertionError: assert ['Summary', '...ecklist', ...] == ['Summary', '... Change', ...]` (shipped), `assert ['Summary', '...Tested?', ...] == ['Summary', '...Related work']` (own), `assert ('Engineering details' in ['Pull Request', 'Summary', ...])`; passes at e7f0b775 |
| C2 | tests/test_install_config.py::test_shipped_pull_request_template_still_asks_for_the_type_of_change | reused, unchanged; passes at e7f0b775 |
| C3 | tests/test_install_config.py::test_omit_markers_sit_on_the_optional_sections_only | failed at 044a3a10: `AssertionError: assert ['Before / Af...pe of Change'] == []` (shipped), `assert ['Before / Af...nd decisions'] == []` (own); passes at e7f0b775 |
| C4 | tests/test_install_config.py::test_no_required_section_or_its_parent_carries_an_omit_marker | can't fail before: the plan marks it `yes`, but no template before 95bc4baa carried an omit marker anywhere, so the rule held for every required section and the test passed at 044a3a10. It guards the rule from 95bc4baa on; passes at e7f0b775 |
| C5 | walkthrough: examples/one-line-fix.md, written by a fresh-context agent with the installed skill against this repo's template | ran at a311508c: left out Capabilities delivered and Limitations and decisions, whose conditions held. It kept Before / After, since the skill says a change that flips a branch earns a drawing and the fix flips one, so that marker's condition didn't hold. `check-body` reported no section or drawing finding |
| C6 | walkthrough: examples/one-line-fix-0.31.0.md, same agent, against the 0.31.0 template | ran at a311508c: every section answered, none left out |
| C7 | tests/test_check_body_visibility.py::test_a_four_section_bug_fix_body_passes | can't fail before: the 4-section body passed `check-body` before visibility changed, and the test shows the change keeps that; passes at e7f0b775 |
| C8 | tests/test_opening_a_change_sections.py::test_the_skill_carries_each_row_of_the_conditional_reporting_table, ::test_the_skill_never_collects_evidence_to_fill_a_section | failed at 044a3a10: `AssertionError` at line 50 for each of the 7 rows, and at line 56 for the rule; passes at e7f0b775 |
| C9 | tests/test_check_body_visibility.py::test_every_disclosure_finder_reads_only_visible_text | failed at 624b75b7: the finders received the text inside `<details>` (`assert [] == ['…']` on the hidden disclosure); passes at e7f0b775 |
| C10 | tests/test_check_body_visibility.py::test_every_disclosure_finder_reads_only_visible_text, ::test_a_required_section_counts_only_where_it_is_visible | failed at 624b75b7: `AssertionError: ✓ …/body.md: the body looks right` for a required heading inside `<details>`, and the finders received commented text; passes at e7f0b775 |
| C11 | tests/test_check_body_visibility.py::test_a_disclosure_after_a_closed_block_reaches_every_finder | can't fail before: text after a closed block already reached every finder, and the test shows the change keeps that; passes at e7f0b775 |
| C12 | tests/test_doctor_pr_template.py::test_an_unedited_older_template_is_named_with_its_releases_and_the_repair | failed at 52a6ceef: `AssertionError: assert '.github/pull_request_template.md is the PR template wfctl 0.28.0 - 0.31.0 shipped, unedited.' in 'Nothing installed — run …'`; passes at e7f0b775. It checks the release range (TR-016) |
| C13 | tests/test_doctor_pr_template.py::test_an_edited_template_gets_no_line_and_stays_as_it_was, ::test_the_current_template_or_none_gets_no_line | can't fail before: doctor printed nothing about templates before 1a1c588c; passes at e7f0b775 |
| C14 | tests/test_pr_template_hashes.py (3 tests) | failed at 52a6ceef: `AssertionError: assert '3a72712a1bea...4dd079775ca5d' == ''`, `assert {} == {'8349a3d0bd3...'0.21.0', ...}`, `assert ''`; passes at e7f0b775. The 8 hashes were computed from every release tag v0.1.0 - v0.32.0 with `git show v<X>:wfctl/agents/configs/github/.github/pull_request_template.md \| sha256sum`; tags before v0.15.0 hold no template (TR-013) |
| C15 | tests/test_install_config.py::test_refuses_existing_without_force | reused, unchanged; passes at e7f0b775 |
| C16 | tests/test_panel_stays_out_of_the_body.py::test_the_shipped_template_leaves_no_mention_of_the_panel_in_a_body | reused, unchanged; passes at e7f0b775 |
| C17 | tests/test_shape.py::test_the_template_wfctl_ships_passes_its_own_drawing_check | reused, unchanged; passes at e7f0b775 |
| C18 | tests/test_opening_a_change_sections.py::test_the_new_section_comes_before_the_old_name_as_a_fallback | failed at 044a3a10: `AssertionError` naming the paragraph that holds `Test Details` or `Additional Context` without the new section, in all 4 files; passes at e7f0b775 |
| C19 | tests/test_skill_cross_references.py::test_the_change_description_skill_does_not_restate_the_template | reused, unchanged; passes at e7f0b775 |
| C20 | tests/test_opening_a_change_sections.py::test_the_default_shape_names_the_seven_sections | failed at 044a3a10: `AssertionError: Before / After`; passes at e7f0b775 |
| C21 | walkthrough: examples/one-line-fix.md, examples/pr-1085.md, examples/pr-1101.md, with examples/walkthrough-notes.md | ran at a311508c: each Summary names its unmet criteria (#1085's 8 of 15 against 13 of 15); no file inventory or task IDs; no panel output; no evidence the source PR didn't produce (the one-line fix's test name is invented for the exercise, since it has no branch); #1101's token cost is visible under Validation with its check table and method in `<details>`. `check-body` reported no section or drawing finding on any of the three. The agent found #1085's deferred acceptance criteria unaddressed by the skill, fixed at e7f0b775 |
| C22 | tests/test_install_config.py::test_install_skills_leaves_an_edited_pr_template_as_it_was | can't fail before: `install-skills` never wrote the template, and the test shows the change keeps that; passes at e7f0b775 |
| C23 | tests/test_opening_a_change_sections.py::test_the_skill_keeps_required_disclosures_out_of_collapsed_blocks | failed at 044a3a10: `AssertionError` at line 77; passes at e7f0b775 |
| C24 | tests/test_doctor_pr_template.py::test_an_unreadable_template_gets_no_line_and_doctor_finishes, ::test_other_shapes_of_template_get_no_line[not utf-8], [directory layout] | can't fail before: doctor printed nothing about templates before 1a1c588c; passes at e7f0b775 |
| C25 | tests/test_sections.py::test_hidden_text_is_not_visible | failed at a2b0c7bc against the stub `visible`, on an assertion that the hidden text was absent; passes at e7f0b775 |
| C26 | tests/test_doctor_pr_template.py::test_other_shapes_of_template_get_no_line[crlf], [docs path] | can't fail before: doctor printed nothing about templates before 1a1c588c; passes at e7f0b775 |
| C27 | tests/test_sections.py::test_a_tag_quoted_in_a_fence_hides_nothing, ::test_a_commented_heading_after_a_fenced_comment_opener_still_counts | failed at a2b0c7bc on assertions, against the stub `visible` and the old `_section`, which hid every heading after a fenced `<!--`; passes at e7f0b775 |
| C28 | tests/test_panel_stays_out_of_the_body.py::test_this_repos_template_leaves_no_mention_of_the_panel_in_a_body | can't fail before: this repo's template kept its panel rule inside comments, and the test shows the rewrite keeps that; passes at e7f0b775 |
| C29 | tests/test_sections.py::test_a_summary_line_stays_visible | failed at a2b0c7bc against the stub `visible`, on an assertion that the `<summary>` text was present; passes at e7f0b775 |
| C30 | tests/test_check_body_visibility.py::test_a_broken_drawing_inside_details_is_still_reported | can't fail before: the drawing check read the raw body before and after; passes at e7f0b775 |
| C31 | tests/test_opening_a_change_sections.py::test_the_summary_names_each_unmet_success_criterion | failed at 044a3a10: `AssertionError` at line 85; passes at e7f0b775 |
| C32 | tests/test_sections.py::test_a_stray_closing_details_tag_hides_nothing, for O23 | can't fail before: the gap analysis added it after the code was committed; passes at e7f0b775 |

| C33 | tests/test_sections.py::test_a_tag_quoted_in_inline_code_hides_nothing, for O25 | added for the security review's finding (run 001, s1 and s2) after the code; failed at 859f5c96: `AssertionError: assert 'decision-x' in 'Use a \`\n'`; passes at 854aa59f |
| C34 | tests/test_sections.py::test_a_required_heading_after_an_inline_comment_opener_still_counts, for O25 | same finding; failed at 859f5c96: `AssertionError: assert None is not None`; passes at 854aa59f |
| C35 | tests/test_sections.py::test_an_escaped_backtick_opens_no_code_span, for O23 | added for the security review's finding (run 002, s2 and s3) after the code; failed at aa5aa208: `AssertionError: assert 'decision-x' not in 'Text \\`<!-...n-->\nAfter.'`; passes at 1367ac7e |
| C36 | tests/test_sections.py::test_only_the_outer_blocks_own_summary_stays_visible, for O25 | same review (run 002, s3); failed at aa5aa208 on `assert SLUG not in …`; passes at 1367ac7e |
| C37 | tests/test_sections.py::test_an_odd_run_of_backslashes_escapes_the_backtick, for O23 | added for security review run 003 (s1, s2) after the code; [three] failed at 95aab9cf: `AssertionError: assert 'decision-x' not in 'Text \\\\\\...n-->\nAfter.'`; [one] passed there, since 1367ac7e already handled it; passes at cf856c08 |
| C38 | tests/test_sections.py::test_a_nul_byte_in_the_body_closes_no_block, for O23 | security review run 003 (s3); failed at 95aab9cf: `AssertionError: assert 'decision-x' not in '\n\ndecisio...ils>\nAfter.'`; passes at cf856c08 |
| C39 | tests/test_sections.py::test_a_code_span_inside_a_pre_block_is_raw_html, for O23 | security review run 003 (s3); failed at 95aab9cf: `AssertionError: assert 'decision-x' not in '<pre>\`<!--\`...e>\n\nAfter.'`; passes at cf856c08 |
| C40 | tests/test_sections.py::test_a_nul_byte_joins_nothing, for O23 | security review run 004 (s1, s2, s3) after the code; failed at 3b6c0f97: `AssertionError: assert 'decision-x' not in '\ndecision-x'` and two more; passes at 9db2a735 |
| C41 | tests/test_sections.py::test_a_self_closing_details_tag_still_opens_a_block, for O23 | code review run 001 (c1, c2, c3) after the code; failed at 74e48d85: `AssertionError: assert 'decision-x' not in '<details/>\...ils>\nAfter.'`; passes at 19574e5d |
| C42 | tests/test_sections.py::test_a_fence_nested_in_a_list_hides_nothing, for O25 | code review run 001 (c3); failed at 74e48d85: `AssertionError: assert 'decision-x' in '- item\n\n  - nested\n\n    \`\`\`html\n    \n'`; passes at 19574e5d |
| C43 | tests/test_opening_a_change_sections.py::test_a_text_only_change_leaves_before_after_out, for O5 | code review run 001 (c2); failed at 74e48d85: `AssertionError: assert 'reads \`N/A\`' not in '**A change ...s a drawing.'`; passes at da23078b |
| C44 | tests/test_opening_a_change_sections.py::test_a_deferred_acceptance_criterion_counts_as_unmet, for O21 | came after its code at e7f0b775, which the C21 walkthrough prompted; the test passed when first committed at 74e48d85, so no failure about the behavior before e7f0b775 was recorded; escalated: the testing policy asks for a failing commit first and grants no exemption for a late case. Decides: maintainer; passes at 98ee53dc |
| C45 | tests/test_opening_a_change_sections.py::test_start_session_leaves_the_stock_template_note_for_the_user, for O11 | came after its code at 28a98265, a security review fix; the test passed when first committed at 74e48d85, so no failure about the behavior before 28a98265 was recorded; escalated: the testing policy asks for a failing commit first and grants no exemption for a late case. Decides: maintainer; passes at 98ee53dc |
| C46 | tests/test_pr_template_hashes.py::test_the_latest_release_template_is_listed, for O14 | can't fail before: it guards the hash list against a later template change, and the list already holds v0.32.0's hash; passes at 98ee53dc |
| C47 | tests/test_sections.py::test_a_fence_that_ends_with_its_container_masks_nothing_after_it (6 bodies), for O23 | code review run 002 (c1, c2, c3); failed at 6d62cbc8: `AssertionError: assert 'decision-x' not in 'Intro:\n\n ...\n</details>'` and five more; passes at 53e6ba9b |
| C48 | tests/test_sections.py::test_a_code_span_in_a_div_block_is_raw_html, for O23 | code review run 002 (c3); failed at 6d62cbc8: `AssertionError: assert 'decision-x' not in '<div>\n\`<de...ls>\`\n</div>'`; passes at 53e6ba9b |
| C49 | tests/test_doctor_pr_template.py::test_an_unedited_older_template_is_named_with_its_releases_and_the_repair, for O11 | code review run 002 (c2) changed C12's label; failed at the test commit: `AssertionError: assert 'to replace it: wfctl install-config github --force' in ...`; passes at 6c732f0e |
| C50 | tests/test_sections.py::test_a_fence_github_reads_as_html_or_text_masks_nothing (3 bodies), for O23 | code review run 003 (c1, c2); failed at 8dbecdff: `AssertionError: assert 'decision-x' not in '<div>\n\`\`\`\...n\`\`\`\n</div>'` and two more; passes at adc8c7a1 |
| C51 | tests/test_sections.py::test_a_closer_github_may_show_as_text_closes_nothing (3 closers), for O23 | code review run 003 (c3); failed at 8dbecdff: `AssertionError: assert 'decision-x' not in '\ns\n\n\nde...\n</details>'` and two more; passes at adc8c7a1 |
| C52 | tests/test_sections.py::test_a_body_of_unclosed_deep_fences_reads_in_linear_time, for O23 | code review run 003 (c1, c3); failed at 8dbecdff: `AssertionError: assert (137363.33 - 137308.66) < 5`; passes at adc8c7a1 |
| C53 | tests/test_sections.py::test_a_template_whose_listed_section_sits_in_a_collapsed_block_is_named, for O17 | code review run 003 (c2); failed at 8dbecdff: `assert [] == ["wfctl.json:...doesn't have"]`; passes at adc8c7a1 |
| C54 | tests/test_sections.py::test_a_hidden_disclosure_found_in_round_four_stays_hidden (3 bodies), for O23 | code review run 004 (c1, c3); failed at 3cad2554: `AssertionError: assert 'decision-x' not in '<div>\n\`\`\`\...\`\ncode\n\`\`\`'` and two more; passes at 893d372a |
| C55 | tests/test_sections.py::test_text_after_a_closed_indented_block_stays_visible (3 bodies), for O23 | code review run 004 (c1, c2); failed at 3cad2554: `AssertionError: assert 'decision-x' in '- a\n\n    \ns\n'` and two more; passes at 893d372a |
| C56 | tests/test_sections.py::test_a_backtick_in_an_html_attribute_opens_no_code_span (comment, details), for O23 | security review run 005 (s2, s3); failed at 06e40fe7: `AssertionError: assert 'decision-x' not in` both bodies; passes at 221e39d5 |
| C57 | tests/test_sections.py::test_a_tag_with_backticks_in_two_attributes_opens_no_code_span (comment, details), for O23 | code review run 005 (c2); failed at f8400aa8: `AssertionError: assert 'decision-x' not in` both bodies; passes at ab5c5695 |
| C58 | tests/test_sections.py::test_a_closer_after_an_open_tag_closes_nothing (incomplete-tag, quoted-attribute), for O23 | code review run 005 (c1, c2); failed at f8400aa8: `AssertionError: assert 'decision-x' not in` both bodies; passes at ab5c5695 |
| C59 | tests/test_sections.py::test_a_closer_on_the_middle_line_of_a_wrapped_span_closes_nothing, for O23 | code review run 005 (c3); failed at f8400aa8: `AssertionError: assert 'decision-x' not in '\n\nb\`\n\ndecision-x'`; passes at ab5c5695 |
| C60 | tests/test_sections.py::test_a_tab_indented_fence_under_a_list_item_is_code, for O23 | code review run 005 (c1); failed at f8400aa8: `AssertionError: assert 'decision-x' not in`; passes at ab5c5695 |
| C61 | tests/test_sections.py::test_a_list_item_with_five_spaces_after_its_marker_starts_code, for O23 | code review run 005 (c2); failed at f8400aa8: `AssertionError: assert 'decision-x' not in`; passes at ab5c5695 |
| C62 | tests/test_sections.py::test_an_opener_in_a_span_on_a_line_in_doubt_stays_live (list-item-html-block, blockquote, wrapped-span), for O23 | security review run 006 (s2); failed at 957c7b32: `AssertionError: assert 'decision-x' not in` all three bodies; passes at c10f2ad5 |
| C63 | tests/test_sections.py::test_a_closer_in_a_span_on_a_lone_tag_line_closes_nothing, for O23 | security review run 006 (s3); failed at 957c7b32: `AssertionError: assert 'decision-x' not in`; passes at c10f2ad5 |
| C64 | tests/test_sections.py::test_a_closer_in_a_quoted_attribute_closes_nothing, for O23 | security review run 006 (s1); failed at 957c7b32: `AssertionError: assert 'decision-x' not in`; passes at c10f2ad5 |
| C65 | tests/test_sections.py::test_a_backtick_in_a_fences_info_string_opens_no_fence (top-level, deep), for O23 | code review run 006 (c1, c2); top-level failed at 1a3cb127: `AssertionError: assert 'decision-x' not in`; deep already passed there and pins the sibling; both pass at a95f9e0b |
| C66 | tests/test_sections.py::test_a_summary_inside_another_element_stays_hidden, for O23 | code review run 006 (c1); failed at 1a3cb127: `AssertionError: assert 'decision-x' not in '\ndecision-x\n'`; passes at a95f9e0b |
| C67 | tests/test_sections.py::test_a_long_line_of_spans_after_an_open_tag_reads_in_linear_time, for O23 | code review run 006 (c1, c3); failed at 1a3cb127: `assert 5.9 < 1` (about 6 s); passes at a95f9e0b |
| C68 | tests/test_sections.py::test_a_span_starting_inside_a_comment_hides_nothing_after_it, for O23 | security review run 007 (s1); failed at 722fa9b4: `AssertionError: assert 'decision-x' not in`; passes at e8bcf009 |
| C69 | tests/test_sections.py::test_quoting_a_comment_opener_in_running_text_hides_nothing, for O23 | code review run 007 (c3), a regression from e8bcf009; failed at 6e399117: `AssertionError: assert 'decision-x' in 'Use \`<!--\` to open a comment and \`\n'`; passes at e7337137 |
| C70 | tests/test_sections.py::test_a_gt_inside_a_comment_or_quoted_attribute_ends_nothing (3 bodies), for O23 | code review run 007 (c1); failed at 6e399117: `AssertionError: assert 'decision-x' not in` all three; passes at e7337137 |
| C71 | tests/test_sections.py::test_a_backtick_in_a_link_or_instruction_opens_no_span (link-destination, processing-instruction), for O23 | code review run 007 (c2); failed at 6e399117: `AssertionError: assert 'decision-x' not in` both; passes at e7337137 |
| C72 | tests/test_sections.py::test_a_malformed_or_hidden_closer_closes_nothing (attribute, slash, reference-definition), for O23 | security review run 008 (s1); failed at 4526a984: `AssertionError: assert 'decision-x' not in` all three; passes at fb303c03 |
| C73 | tests/test_sections.py::test_an_html_block_indented_under_a_list_item_keeps_its_opener_live (nested-item, wide-marker), for O23 | security review run 008 (s2); failed at 4526a984: `AssertionError: assert 'decision-x' not in` both; passes at fb303c03 |
| C74 | tests/test_sections.py::test_a_backtick_in_an_autolink_cdata_or_declaration_opens_no_span (uri-autolink, email-autolink, cdata, declaration), for O23 | code review run 008 (c2, c3); failed at 6b9e16f6: `AssertionError: assert 'decision-x' not in` all four; passes at 899e0d6b, where markdown-it-py replaced the hand-written reader |
| C75 | tests/test_sections.py::test_a_comment_ends_where_github_ends_it (stray-opener, escaped-opener, empty-comment, empty-comment-dash, bang-closer), for O23 | code review run 008 (c1); failed at 6b9e16f6: `AssertionError: assert 'decision-x' not in` all five; passes at 899e0d6b |
| C76 | tests/test_sections.py::test_a_summary_on_the_openers_own_line_stays_visible, for O23 | found by a spot check of the markdown-it-py reader before commit; passes at 899e0d6b. Every earlier `visible()` test (C33-C73) passes unchanged at 899e0d6b |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | wfctl/_sections.py `visible`, the branch where a `</details>` arrives with no opener | supplemental case C32 |
| G2 | wfctl/_sections.py `_mask_fences`, an indented code block quoting `<details>` | no test: the markdown walk doesn't track indented code, so the line is masked neither before nor after; PR bodies quote tags in fences or inline spans, which C27 and C33 cover |
