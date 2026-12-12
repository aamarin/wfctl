# Test plan: Warn about an accepted record an accepted record supersedes, and refuse a threat model that names no threat

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| issue #978 | 3103ed756c40108e59fba4f69f6c35351b49271d |
| issue #960 | dc6e5644bbd23df84ffa24a977b49520b37f8142 |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| docs/architecture/accept-supersedes-predecessor.md | 0da9a3721ea6a9b812c1a9d10108d03c69d981dc |
| docs/architecture/security-change-needs-threat-model.md | 58068e67722e9e3867845671684dc44a966f967d |
| docs/architecture/design/960-threat-model-names-a-threat.md | at 060d7838 |

## Policy

`docs/architecture/testing-policy.md` applies. Both fixes change behavior, so
each commits a failing test before the code that makes it pass, and no
exemption is claimed.

## Route change at code review

The first #978 fix took the issue's first option: `in_force` left out an
accepted record that another record superseded. Code reviewers c1, c2, and c4
found that `accept-supersedes-predecessor.md` considered that option and
turned it down, since the older file would still say `accepted` to every other
reader. The user chose the issue's second option instead: `arch context` stays
as it is, and doctor warns about the pair and prints the edit that marks the
older record superseded, checking each link of a chain on its own. Commit
cebc664b reverts the first fix and its tests, and the obligations below
replace O1 to O6 and O15 of the earlier plan.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #978, option 2; the user's choice at code review; security review s1 | Doctor warns on an accepted record that an accepted record supersedes, asks the maintainer to make the edit, and prints its new status and the `Log` line to add | unit | planned | C1 |
| O2 | the user's choice: each link on its own | In a chain of three accepted records, the first and the second each get a warning naming their own successor | unit | planned | C2 |
| O3 | issue #978, "another accepted record" | A successor that is proposed, rejected, superseded, or retired raises no warning | unit | planned | C3 |
| O4 | `validate`'s self-reference rule | A record that supersedes itself raises no pair warning | unit | planned | C4 |
| O5 | the user's choice: leave `arch context` as it is | `in_force` keeps both records of an accepted pair | unit | planned | C5 |
| O6 | `validate`'s replaced-policy skip (#890) | The shape check still skips a replaced testing policy, and the pair warning is its one finding | unit | changed | C6 |
| O7 | issue #960 Shape, design record 960 | Doctor warns on a proposed record whose threat model lists nothing under `Must keep catching` or `Accepts` | unit | planned | C7 |
| O8 | issue #960 Shape, design record 960 | Accept refuses the same record, whether its drawing is an SVG or a fence | unit | planned | C8 |
| O9 | design record 960 | A threat model with items only under `Accepts`, or only under `Must keep catching`, passes | unit | planned | C9 |
| O10 | issue #960 Shape: accepted records aren't reported | An accepted record with both lists empty gets no warning and no refusal | unit | planned | C10 |
| O11 | design record 960, Verification | No record in this repository gets the new problem | unit | planned | C11 |
| O12 | issue #960 | `wfctl arch check-accept` prints the refusal and exits 1 | integration | planned | C12 |
| O13 | design record 960, Decision | The threat model guide tells a record that removes a control to list what it gave up under `Accepts` | unit | planned | C13 |
| O14 | testing-policy.md, Rules | Each new behavior's test fails before its fix | unit | planned | C1, C2, C6, C7, C8, C12, C13, C16, C19, C20, C21, C22 |
| O16 | code review c1, c2, c3 | A list marker with no text, such as `1.` or `-`, names no threat | unit | planned | C16 |
| O17 | Markdown's empty-marker rule, which `read_items` already reads codes by | An item whose text starts on the line under its marker names a threat | unit | planned | C17 |
| O18 | design record 960, Verification | A record with no drawing is still refused for naming no threat | unit | planned | C18 |
| O19 | security review s2, s3, s4 | An item whose only text is an HTML comment names no threat, whether the comment is under the marker, on its line, or runs across lines | unit | planned | C19 |
| O20 | security review s1, s2 | An empty marker whose text is a nested list names a threat | unit | planned | C20 |
| O21 | code review c2 | A nested marker with nothing after it names no threat | unit | planned | C21 |
| O22 | code review c1, c2 | Text after a closed comment names a threat, including a comment the walker hides and CommonMark's `<!-->` and `<!--->` | unit | planned | C22 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: doctor warns on the older of two accepted records and prints the edit | O1, O14 | yes |
| C2 | new: each link of an accepted chain gets its own warning | O2, O14 | yes |
| C3 | new: a successor that isn't accepted raises no pair warning, for four statuses | O3 | |
| C4 | new: a record that supersedes itself raises no pair warning | O4 | |
| C5 | new: `in_force` keeps both records of an accepted pair | O5 | |
| C6 | changed: tests/test_arch_records.py::test_an_accepted_policy_an_accepted_revision_supersedes_is_not_an_error | O6, O14 | yes |
| C7 | new: doctor warns on a proposed threat model with only `Must let through` items | O7, O14 | yes |
| C8 | new: accept blockers include the same problem, for an SVG drawing and for a fence | O8, O14 | yes |
| C9 | new: a threat model with only `Accepts` items, or only `Must keep catching` items written as bullets, gets no such problem | O9 | |
| C10 | new: an accepted record with both lists empty gets no warning and no blocker | O10 | |
| C11 | new: no record in this repository gets the empty-threat-model problem | O11 | |
| C12 | new: `wfctl arch check-accept` on a proposed record with an empty threat model prints the refusal and exits 1 | O12, O14 | yes |
| C13 | new: the threat model guide's removal sentence names `Accepts` | O13, O14 | yes |
| C16 | new: a marker with no text names no threat, numbered, with a trailing space, and bulleted | O16, O14 | yes |
| C17 | new: an item whose text starts on the next line names a threat | O17 | |
| C18 | new: a record with no drawing is refused for naming no threat | O18 | |
| C19 | new: an item holding only a comment names no threat, in three forms | O19, O14 | yes |
| C20 | new: an empty marker whose text is a nested list names a threat | O20, O14 | yes |
| C21 | new: a nested marker with no text names no threat, in seven forms | O21, O14 | yes |
| C22 | new: text after a closed comment names a threat, in three forms | O22, O14 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C9, C16, C17, C19, C20: bulleted items, an empty marker in three forms, text under the marker, a comment in three forms, a nested list, empty nested markers in seven forms, and three comment closings |
| P2 silence reads as success | C1, C7, C8: a pair doctor didn't report, and a section with no items, are the silences this change stops reading as success |
| P3 presence stands in for the condition | C7, C16: a list heading with no item, or a marker with no text, reads as unmet |
| P4 two components disagree | C5, C6: `arch context` and doctor agree that both records are accepted, and the shape skip and the pair warning name the same record |
| P5 gate trusts an input the actor can change | no: accept reads the record the user is about to approve, the same input as before |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | C12: the refusal is exercised through the command a person runs |
| P8 second host behaves like the first | no: nothing host-specific changes |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | C3, C4: a `supersedes` naming a record that isn't accepted, or itself, doesn't crash or warn |
| P11 instructions contradict the code | C13: the guide and the check agree on the removal case |

## Escalations

- E2  No source says what happens when two accepted records supersede each
      other. Decides: maintainer, at the PR. Held: doctor warns on both,
      since each pair is checked on its own. Following both edits would leave
      neither record in force, so the maintainer picks which one stays.
- E5  Under the rule the user chose, only an accepted successor counts and
      each pair is checked on its own. So with `first` accepted, `second`
      superseded, and `third` accepted, doctor says nothing about `first`, and
      `arch context` still prints it. Code reviewer c1 raised it. Decides:
      maintainer, at the PR. Held: the user's rule.
- E4  Whether the #960 refusal changes a security control, which would need a
      threat model under `security-change-needs-threat-model.md`. Reviewers s3
      and c4 said it does. Decides: maintainer, at the PR. Held: it doesn't,
      since the refusal is a format check beside the drawing and threat-code
      checks in `accept_blockers`, and who can accept a record doesn't change.

E1 (the `replaced` label) and E3 (which successors count) belonged to the
first #978 fix, and the revert retired both.

## Assumptions

- The design gate reads `accept_problems`, so a proposed record with an empty
  threat model also blocks the design gate. That matches accept.

## Completion criteria

- Every `planned` and `changed` case passes, and each case marked `yes` was
  seen failing first.
- E2, E4, and E5 are answered at the PR or tracked as issues.

## Assessment

Pending: no assessor runs before code on this route (#878).

## Open clarifications

None.

## Implementation

Coverage: branch, `uv run pytest --cov=wfctl.arch --cov-branch --cov-report=term-missing tests/test_arch_records.py tests/test_arch_accept.py tests/test_arch_threat_codes.py tests/test_threat_model_skills.py`, read against `git diff -U0 $(git merge-base origin/main HEAD) -- wfctl/`

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_arch_records.py::test_an_accepted_record_an_accepted_record_supersedes_is_a_warning | failed at 73cf2dd2: `AssertionError: assert [] == [('old', 'is ...d  — by new')]`; passes at 921eb070. The maintainer wording failed at c03c543d: `AssertionError: assert [('old', 'is ...d  — by new')] == [('old', 'is ...d  — by new')]`; passes at b7c09d5f |
| C2 | tests/test_arch_records.py::test_each_link_of_an_accepted_chain_gets_its_own_warning | failed at 73cf2dd2: `AssertionError: assert [] == ['first', 'second']`; passes at 921eb070 |
| C3 | tests/test_arch_records.py::test_a_successor_that_is_not_accepted_raises_no_pair_warning[proposed], [rejected], [superseded], [retired] | can't fail before: shows behavior the change keeps; passes at 921eb070 |
| C4 | tests/test_arch_records.py::test_a_record_that_supersedes_itself_raises_no_pair_warning | can't fail before: shows behavior the change keeps; passes at 921eb070 |
| C5 | tests/test_arch_records.py::test_arch_context_keeps_both_records_of_an_accepted_pair | can't fail before: shows behavior the change keeps; passes at 921eb070 |
| C6 | tests/test_arch_records.py::test_an_accepted_policy_an_accepted_revision_supersedes_is_not_an_error | failed at 73cf2dd2: `AssertionError: assert [] == [('warning', ...persedes it')]`; passes at 921eb070 |
| C7 | tests/test_arch_threat_codes.py::test_a_proposed_threat_model_that_names_no_threat_warns_and_is_refused[svg], [fence]; also test_a_threat_model_with_no_list_headings_names_no_threat for a section with prose only | failed at 7622ee96: `assert [] == ["the threat model lists nothing under 'Must keep catching' or 'Accepts'"]`, all three; passes at e8536dd1 |
| C8 | tests/test_arch_threat_codes.py::test_a_proposed_threat_model_that_names_no_threat_warns_and_is_refused[svg], [fence] | the same test as C7 asserts the blocker after the warning, so at 7622ee96 it stopped at the warning assertion; the blocker assertion first ran at e8536dd1 and passes there |
| C9 | tests/test_arch_threat_codes.py::test_a_threat_model_naming_one_threat_in_either_list_passes[accepts-only], [catch-only-bulleted] | can't fail before: shows behavior the change keeps; passes at e8536dd1 |
| C10 | tests/test_arch_threat_codes.py::test_an_accepted_threat_model_that_names_no_threat_is_not_reported | can't fail before: shows behavior the change keeps; passes at e8536dd1 |
| C11 | tests/test_arch_threat_codes.py::test_no_record_in_this_repository_names_no_threat | can't fail before: shows behavior the change keeps; passes at e8536dd1 |
| C12 | tests/test_arch_threat_codes.py::test_check_accept_refuses_a_threat_model_that_names_no_threat | failed at 7622ee96: `AssertionError: ✓ a would be accepted — dry run, nothing written.` / `assert 0 == 1`; passes at e8536dd1 |
| C13 | tests/test_threat_model_skills.py::test_the_reference_sends_a_removed_controls_forms_to_accepts | failed at 7622ee96: `AssertionError: assert 'A change th...and says so.' not in '# The threa...ete example.'`; passes at e8536dd1 |
| C16 | tests/test_arch_threat_codes.py::test_a_list_marker_with_no_text_names_no_threat[numbered], [trailing-space], [bulleted] | failed at 73cf2dd2: `assert [] == ["the threat ...or 'Accepts'"]`, all three; passes at 060d7838 |
| C17 | tests/test_arch_threat_codes.py::test_an_item_whose_text_starts_on_the_line_under_its_marker_names_a_threat | can't fail before: shows behavior the change keeps; passes at 060d7838 |
| C18 | tests/test_arch_threat_codes.py::test_a_record_with_no_drawing_is_still_refused_for_naming_no_threat | can't fail before: the refusal already read no drawing at e8536dd1; passes at 060d7838 |
| C19 | tests/test_arch_threat_codes.py::test_an_item_holding_only_a_comment_names_no_threat[under-marker], [same-line], [multi-line] | failed at c03c543d: `assert [] == ["the threat ...or 'Accepts'"]`, all three; passes at b7c09d5f |
| C20 | tests/test_arch_threat_codes.py::test_an_empty_marker_whose_text_is_a_nested_list_names_a_threat | failed at c03c543d: `assert ["the threat ...or 'Accepts'"] == []`; passes at b7c09d5f |
| C21 | tests/test_arch_threat_codes.py::test_a_nested_marker_with_no_text_names_no_threat, all seven parameters | failed at 27c62336: `assert [] == ["the threat ...or 'Accepts'"]`, all seven; passes at 9fd1c2db |
| C22 | tests/test_arch_threat_codes.py::test_text_after_a_closed_comment_names_a_threat[comment-the-walker-hides], [short-comment], [short-comment-dash] | failed at 27c62336: `assert ["the threat ...or 'Accepts'"] == []`, all three; passes at 9fd1c2db |

The #960 fix also changed a fixture in `tests/test_pipeline_threat_baseline.py`.
Its security record's threat model listed no item, so after e8536dd1 the
record no longer answered the architecture pass, and 11 tests there failed on
`assert 'pending' == 'in_progress'`. The fixture now lists one form under
`Must keep catching`, and the 26 tests pass.

### Gaps

The analysis ran at 9fd1c2db and found no uncovered decision in the changed
lines. `wfctl/arch/_threat_codes.py` has 100% branch coverage. None of the
uncovered lines or partial branches in `wfctl/arch/_records.py` falls in a
changed hunk.
