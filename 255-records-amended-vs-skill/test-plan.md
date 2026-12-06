# Test plan: An amended record needs a new accept

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 1cf5ab66cc1d96a61d76fdece8699f1a7b0a135c |
| spec.md | af4103303067949dbc917f4e48824d76a9b52224 |
| plan.md | 6f511dbbbcbad23d4cf405fdff496c226747243a |
| research.md | c60489b67feec8867cbec9a389702c3382e3b346 |
| data-model.md | a643da90aecbbb84b296de6a6ff0a4a2bff7c655 |
| quickstart.md | 4b43bb6c2978e79b5250a9d5aaaef5bf67051a13 |
| contracts/guard-output.md | 25c7b4595f8f54285bfd3344ace72234aac62016 |
| issue #255 | 27f1657ac1a63e3aa84887d980fcc30d1cdcd59a |
| docs/architecture/amended-record-needs-new-accept.md | 25919fbd17d0e8b28bf6cbe506aad6245be9b7fd |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| docs/architecture/a-rule-is-expressed-as-a-check.md | 81e9a7d67301935f73a6e3b97c9b06284310879f |
| docs/architecture/agent-accepts-own-records.md | 09131260599bf83ff07b8bd7d64a0c6897d4d68c |
| docs/architecture/records-hold-testing-policy.md | 6ba1d02ce4b0464ca34d6211769f565cc96872f7 |

## Policy

- docs/architecture/testing-policy.md. The change alters behavior (the record
  gate refuses new cases, and the skill under `wfctl/agents/` changes), so no
  exemption applies. Each case marked `yes` commits its failing test before the
  code. The skill change also needs `uv run wfctl install-skills` and a
  walkthrough of the installed skill.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-002, US2 scenario 1, record T1 | A branch that edits an accepted trunk record's text with no new `Log` line gets a fix problem naming the record, and the guard refuses `gh pr create` | unit | planned | C1 |
| O2 | FR-002, US2 scenario 2, record T2 | The same edit with a new `Log` line that isn't `amended` gets the same fix problem | unit | planned | C2 |
| O3 | FR-003, US2 scenario 3, record T3 | An edit to a frontmatter field other than `status` gets the same fix problem | unit | planned | C3 |
| O4 | FR-006, US1 scenario 1, record T4 | An `amended` line with no `accepted` line after it is a person problem, listed as `<slug> (amended, not accepted since)` | unit | planned | C4 |
| O5 | FR-006, US1 scenario 2, record T5 | An `amended` line followed by a `Log` line that isn't `accepted` is the same person problem | unit | planned | C5 |
| O6 | FR-004, US2 scenario 4, record T6 | A branch that changes or deletes a `Log` line the trunk had gets a fix problem saying the `Log` only grows | unit | planned | C6 |
| O7 | FR-005, US2 scenario 5, record T7 | A text edit to a record the branch also marks superseded or retired gets a fix problem | unit | planned | C7 |
| O8 | US4 scenario 1, record L1 | A branch whose only change to a trunk record is the supersede an accept writes (status and one `Log` line) passes both checks | unit | planned | C8 |
| O9 | US1 scenario 3, record L2 | An edit with an `amended` line followed by an `accepted` line passes both checks | unit | planned | C9 |
| O10 | US4 scenario 2, SC-004, record L3 | Appending a `Log` line to an accepted record, with no other change, passes both checks | unit | planned | C10 |
| O11 | FR-009, US4 scenario 3, record L4 | A record the branch adds, accepted and then edited on the branch, gets no new problem | unit | planned | C11 |
| O12 | FR-008, US4 scenario 4, record L5 | A change to line endings or trailing spaces only passes both checks | unit | planned | C12 |
| O13 | US4 scenario 5, record L6 | A redraw-only change passes both checks, as today | unit | reused | C13 |
| O14 | FR-007, US1 scenario 4 | The person list's last line asks a person to accept each amended record and to accept or reject each proposed one | unit | planned | C4 |
| O15 | FR-011, SC-003 | The pre-open step records the same problems the guard prints for the same branch | integration | planned | C14 |
| O16 | FR-012, US3 scenario 1, SC-005 | The installed `architecture-decisions` skill says when an accepted record can be amended, that the `amended` line says what changed and why, that the user accepts it again, and that a changed decision is a new record | unit, walkthrough | planned | C15, C18 |
| O17 | FR-013, US3 scenario 2, SC-005 | The threat model reference still sends codes added to an accepted record to a superseding record, gives the security reviewers' bar as the reason, and no longer says "edits accepted text" or "immutable" | unit | planned | C16 |
| O36 | FR-016, SC-004, record L3 | A `Log` entry wrapped onto indented lines under its dated line, appended to an accepted record, passes both checks; a changed continuation line of a trunk entry, or an indented line added under the trunk's last entry, is a rewritten `Log` | unit | planned | C28 |
| O18 | FR-010 | A git error while reading the record at the merge base refuses, and doesn't read as no change | unit | planned | C17 |
| O19 | testing-policy.md | The branch commits `changes/255.<category>.md` and passes `wfctl verify` | integration | planned | the `release-note` check in `wfctl verify` |
| O21 | FR-009 | A record that's proposed at the merge base and edited on the branch gets no fix problem, and stays on the unaccepted list while it's proposed | unit | planned | C19 |
| O22 | FR-006, clarification 1 | A trunk record whose `Log` already ends in `amended`, touched by a branch that appends an `implemented` line only, passes both checks | unit | planned | C20 |
| O23 | FR-009, clarification 2 | An accepted trunk record set back to `proposed` and edited gets the unlogged-edit fix problem and is listed as proposed | unit | planned | C21 |
| O24 | contracts/guard-output.md, research R5 | The pre-open step records the new problems under the check name `record-unlogged-edit`, between `record-contradiction` and `record-unaccepted`, each with the record's slug as its subject | unit | planned | C14 |
| O25 | research R2, FR-009 | A record missing at the merge base is told apart from a git error: `git ls-tree` with empty output means added on the branch, and a failing call refuses | unit | planned | C11, C17 |
| O26 | FR-015, record L7, research R6 | `wfctl arch accept` accepts an accepted record whose `Log` reads `amended` then `implemented`, and refuses one whose `amended` line already has an `accepted` line after it | unit | planned | C22 |
| O27 | FR-015, P4 | Every record the gate lists as `(amended, not accepted since)` is one `needs_reaccept` reads as amended, for `amended` last and `amended` followed by `implemented` or `redrawn` | unit | planned | C23 |
| O28 | FR-016, record T11 | An `accepted` line inside an HTML comment after the `amended` line leaves the record listed as awaiting | unit | planned | C24 |
| O29 | FR-016, record T13 | Prose added under `## Log` that isn't a dated line, with no `amended` line, is the unlogged fix problem | unit | planned | C25 |
| O30 | SC-004 | Every record under the repository's arch root, with one `implemented` line appended, gives no problem from `amendment_problems` | unit | planned | C26 |
| O31 | FR-005, contracts/guard-output.md | A retired record edited on the branch reads `marks it retired` | unit | planned | C7 |
| O32 | contracts/guard-output.md, SC-003 | One refusal with a contradiction, an unlogged edit, and an awaiting amendment prints the three blocks in that order, and the pre-open step records the same problems | integration | planned | C14, C27 |
| O33 | FR-007, contracts/guard-output.md | The existing assertions on the old last line and on the pinned four-name pre-open check list change to the new line and the five check names, and the two-name `SHIPPED` tuple of record checks gains `record-unlogged-edit` | unit | planned | C4, C14 |
| O34 | FR-017, FR-018, FR-019 | The installed `architecture-decisions` skill says an amendment doesn't change the threat model; `opening-a-change` has an entry for the unlogged-edit refusals and an amended case; `testing-strategy` and `software-design-decisions` keep the supersede path with a reason other than "an accepted record isn't edited" | unit, walkthrough | planned | C15, C18 |
| O35 | contracts/guard-output.md, clarification 2 | A record proposed at the head with an added `amended` line is listed once, as `(proposed)` | unit | planned | C21 |
| O20 | record Accepts S1, T8 - T10, T12 | The check lets through a hand-written `accepted` line, a renamed or cherry-picked trunk record, a second edit after the user's accept, and a deleted record | — | withdrawn (accepted by the record's threat model; the PR diff shows each, and no test can fail on a form the control promises to let through) | — |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: tests/test_record_gate.py, an accepted trunk record whose Decision the branch edits with no `Log` line is one fix problem, and `refusal` names it | O1 | yes |
| C2 | new: tests/test_record_gate.py, the same edit with an `implemented` line is the same fix problem | O2 | yes |
| C3 | new: tests/test_record_gate.py, a `governs` edit on an accepted trunk record is the same fix problem | O3 | yes |
| C4 | new: tests/test_record_gate.py, an edit with an `amended` line and nothing after it is one person problem reading `(amended, not accepted since)`, and the refusal's last line asks a person to accept each amended record; the two existing tests that assert the old last line change to the new one | O4, O14, O33 | yes |
| C5 | new: tests/test_record_gate.py, `amended` followed by `implemented` is the same person problem | O5 | yes |
| C6 | new: tests/test_record_gate.py, deleting an earlier `amended` line from the trunk's `Log` is a fix problem | O6 | yes |
| C7 | new: tests/test_record_gate.py, parametrized over `superseded` and `retired`: a Decision edit beside the new status and its `Log` line is a fix problem whose text names the status | O7, O31 | yes |
| C8 | new: tests/test_record_gate.py, the supersede that `wfctl arch accept` writes on a trunk record passes both checks | O8 | |
| C9 | new: tests/test_record_gate.py, an edit with `amended` then `accepted` passes both checks | O9 | |
| C10 | new: tests/test_record_gate.py, an `implemented` line appended to an accepted trunk record passes both checks | O10 | |
| C11 | new: tests/test_record_gate.py, a record the branch adds as accepted and edits in a later commit gets no problem | O11 | |
| C12 | new: tests/test_record_gate.py, an accepted trunk record rewritten with CRLF line endings and trailing spaces passes both checks | O12 | |
| C13 | tests/test_record_gate.py::test_a_redraw_alone_does_not_contradict_the_branchs_no_boundary_answer | O13 | |
| C14 | new: tests/test_pre_open.py, a branch with an unlogged edit to an accepted record records the fix problem under `record-unlogged-edit` in the pre-open result, with the record's slug as its subject, and `refusal` on the same branch names the same record; the pinned four-name check list changes to the five names, and `SHIPPED` gains `record-unlogged-edit` beside the two record checks | O15, O24, O32, O33 | yes |
| C15 | new: tests/test_amendment_skill.py, that the installed `architecture-decisions` skill names the `amended` line, the user's accept, a new record for a changed decision, and a new record for a changed threat model, and no longer says the body is never edited; that `opening-a-change` names the unlogged-edit refusal and an amended record; and that `testing-strategy` and `software-design-decisions` no longer give "an accepted record isn't edited" as the reason | O16, O34 | yes |
| C16 | tests/test_threat_model_skills.py, the assertion on "needs a superseding record" kept, with added assertions that the codes line names the security reviewers' bar and that "edits accepted text" and "immutable" are gone from the reference | O17 | yes |
| C17 | new: tests/test_record_gate.py, a git failure reading the record at the merge base refuses | O18 | yes |
| C19 | new: tests/test_record_gate.py, a proposed trunk record edited on the branch is listed only as proposed, with no fix problem | O21 | |
| C20 | new: tests/test_record_gate.py, a trunk record ending in `amended` gets an `implemented` line on the branch and passes both checks | O22 | |
| C21 | new: tests/test_record_gate.py, an accepted trunk record set to `proposed` and edited is one fix problem and one person problem; with an `amended` line added too, the person problem is still the one `(proposed)` line | O23, O35 | yes |
| C22 | new: tests/test_arch_accept.py, `wfctl arch accept` on an accepted record whose `Log` ends `amended`, `implemented` writes an `accepted` line; on one ending `amended`, `accepted`, `implemented` it refuses as already accepted | O26 | yes |
| C23 | new: tests/test_amendment_records.py, parametrized over the `Log` tails `amended`, `amended implemented`, and `amended redrawn`: `amendment_problems` reports `awaiting` and `needs_reaccept` on the head text is true, for each | O27 | yes |
| C24 | new: tests/test_amendment_records.py, an `amended` line then `<!-- - 2026-12-06  accepted    — … -->` is `awaiting` | O28 | yes |
| C25 | new: tests/test_amendment_records.py, an undated sentence added under `## Log` with no `amended` line is `unlogged` | O29 | yes |
| C26 | new: tests/test_amendment_records.py, every `*.md` directly under the arch root, read from the working tree, with `- 2026-12-06  implemented — #255` appended to its `Log`, and again with an entry wrapped onto an indented second line, gives an empty tuple | O30, O36 | |
| C28 | new: tests/test_amendment_records.py, a wrapped `implemented` entry appended to an accepted record gives no problem; a changed continuation line of a trunk entry is `log-rewritten`; and an indented line added under the trunk's last entry, its `accepted` line, is `log-rewritten` | O36 | yes |
| C27 | new: tests/test_record_gate.py, one branch with a contradiction, an unlogged edit, and an awaiting amendment: `refusal` prints the contradiction block, then the unlogged block, then the unaccepted list | O32 | yes |
| C18 | walkthrough: `uv run wfctl install-skills`, then read the installed `architecture-decisions`, `references/threat-model.md`, `opening-a-change`, `testing-strategy`, and `software-design-decisions` and check each command and record they name exists | O16, O34 | |
| C29 | new: tests/test_amendment_records.py, a branch that deletes an accepted record's `## Log` heading is `log-rewritten` (supplemental, from the gap analysis) | O6 | |
| C30 | new: tests/test_amendment_records.py, a branch that deletes an accepted record's frontmatter is `unlogged` (supplemental, from the gap analysis) | O3 | |
| C31 | new: tests/test_amendment_records.py, parametrized over six line separators: a `governs` field written after one on the `status` line is `unlogged` (from security review round 1, s3) | O3 | yes |
| C32 | changed: tests/test_amendment_records.py, the T7 and L1 cases gain a `rejected` parameter, and a new case shows an `amended` line on a record the branch ends gives no problem (from security review round 2, s2 and s3) | O7, O31 | yes |
| C33 | new: tests/test_record_gate.py, the trunk amends and re-accepts a record after the branch point and the branch appends a line, and the guard lets the PR through (from code review round 1, c2) | O10 | no |
| C34 | new: tests/test_status_facts.py, an amended record with no `accepted` line after it leaves "architecture accepted" unmet with "(amended, not accepted since)", and one accepted again reads met (from code review round 1, c1) | O4, O27 | yes |
| C36 | new: tests/test_amendment_skill.py, `architecture-decisions` names the guard's base and `rejected`, and both skills say to run `check-accept` before asking for the accept (from code review round 3, c1 and c2) | O16, O34 | yes |
| C37 | new: tests/test_amendment_records.py, an indented dated entry appended to the trunk's `Log`, with or without a blank line before it, gives no problem, and an indented `amended` line waits for the accept (from code review rounds 2 and 3, c1 and c2) | O10, O4 | yes |
| C35 | new: tests/test_status_facts.py, a trunk record set back to `proposed` and amended reads `(proposed)`, and a record that isn't UTF-8 on both sides reads `(unreadable)` without crashing `wfctl status` (from code review round 2, c1 and c2) | O35, O18 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C5 and C12: a `Log` line written with one space or with trailing spaces still reads as its word, and editor noise isn't an edit. C28: a hand-written entry wrapped onto indented lines is still one entry |
| P2 silence reads as success | C17: a git error reading the merge base refuses instead of reading as no change |
| P3 a presence or count stands in for the condition | C6: a `Log` that has more lines than the trunk's but lost one of them still fails |
| P4 two components compute the same fact and disagree | C14: the pre-open step and the guard run the same functions and record the same problem. C22 and C23: the gate's `awaiting` and the accept's `needs_reaccept` call one function, and every record the gate lists, the accept takes. C24: the added words come from `_log_entries`, as every other `Log` reader's do |
| P5 a gate trusts an input the gated actor can change | C1 and C7: the base text comes from git at the merge base, not from the working tree the agent edits |
| P6 a fallback inherits state that belongs to something else | no: the check has no fallback, and a record missing at the merge base is a new record, as `touched` already treats it (C11) |
| P7 a shipped step can't be invoked by the agent told to run it | C18: the skill's commands exist in the installed tree |
| P8 a second host behaves like the first | no: the check reads git output only, with no host or shell difference |
| P9 an install leaves state behind | no: the change adds no installed file, and the skill reinstalls over the same paths |
| P10 a hand-edited value crashes code that promises not to | C17 and C3: an unreadable or edited frontmatter refuses with a message instead of a crash |
| P11 a skill contradicts the environment, the code, or itself | C15 and C18: no changed skill says an accepted record is never edited while the code accepts amendments, `opening-a-change` has an entry for each new refusal, and the threat model rule agrees with `reviewing-security` step 2 |

## Escalations

- E1, for the maintainer: C22 came after its code. The accept change it shows
  (`needs_reaccept` reading the same rule as the gate) landed in e57afaad with
  the phase 2 comparison, and C22 was written in phase 3, so it was committed
  in 4986684f, after that code. The policy asks for a failing commit before
  the code and has no exemption for a late case. A replay at e57afaad's parent
  shows it failing on an assertion, so the behavior it checks is new.
- E2, for the maintainer: C36 came after its skill text. Three review fixes
  changed skill wording with no test first: 95ca1910 (the guard's base),
  bdc7da72 (`rejected` among the ending statuses), and f75f682b (run
  `check-accept` before asking for the accept). The code review, round 3,
  caught it, and C36 was committed in 5a28b1c8. The policy asks for a
  failing commit first and gives no exemption under `wfctl/agents/`. A
  replay against the skill text at 95ca1910's parent fails both new tests on
  their phrase assertions. The code review, round 4, also named 6d488b89,
  which corrected the `wfctl arch accept` help text with no test; it changes
  wording only, and no test holds it.

## Assumptions

- The three-dot merge base `trunk...head` that `touched` uses is the right base
  for the comparison too, in the guard and in the pre-open step.
- Frontmatter fields other than `status` belong to the agreed text. No
  existing workflow edits one on an accepted record without meaning to. C26
  covers the corpus for a `Log` append, not for a frontmatter edit.
- The plan names four skills and one skill reference that change. Any other skill that still says an
  accepted record isn't edited is found by a search for "immutable",
  "isn't edited", and "never edited" during implement.

## Completion criteria

- Every `planned` case passes, and each case marked `yes` was seen failing
  first, in a commit before its code.
- C18's walkthrough ran on the installed tree.
- `wfctl verify` passes at HEAD, including the release note check.

## Assessment

gaps

- PR-017: An indented line appended under the trunk's last `Log` entry passes, and the same line under an earlier entry is a rewritten `Log`; no artifact states the intended outcome, and C28 covers only a changed continuation line and an appended wrapped entry.

Reviewed: plan.md 6f511dbbbcbad23d4cf405fdff496c226747243a on 2026-12-06T19:46Z

## Open clarifications

None.

## Implementation

Coverage: branch, `uv run pytest --cov=wfctl --cov-branch --cov-report=term-missing` on `tests/test_amendment_records.py`, `tests/test_record_gate.py`, `tests/test_pre_open.py`, and `tests/test_arch_accept.py`, read against `git diff -U0 $(git merge-base origin/main HEAD) -- wfctl/`

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_record_gate.py::test_an_unlogged_edit_to_an_accepted_record_is_refused_with_the_fix[no log line] | failed at 4986684f: `AssertionError: assert (0, '') == (2, '✗ 604-x ...t instead.\n')`; passes at a054fb2f |
| C2 | tests/test_record_gate.py::test_an_unlogged_edit_to_an_accepted_record_is_refused_with_the_fix[a log line that is not amended] | failed at 4986684f: `AssertionError: assert (0, '') == (2, '✗ 604-x ...t instead.\n')`; passes at a054fb2f |
| C3 | tests/test_record_gate.py::test_an_unlogged_edit_to_an_accepted_record_is_refused_with_the_fix[governs] | failed at 4986684f: `AssertionError: assert (0, '') == (2, '✗ 604-x ...t instead.\n')`; passes at a054fb2f |
| C4 | tests/test_record_gate.py::test_an_amendment_waits_for_the_users_accept[amended last], with the changed last line in test_a_proposed_record_holds_both_the_create_and_the_merge and test_one_refusal_names_a_contradiction_and_an_unaccepted_record | failed at 4986684f: `AssertionError: assert (0, '') == (2, '✗ 604-x ... PR opens.\n')`, and the two changed tests failed on the old last line; passes at a054fb2f |
| C5 | tests/test_record_gate.py::test_an_amendment_waits_for_the_users_accept[amended then implemented] | failed at 4986684f: `AssertionError: assert (0, '') == (2, '✗ 604-x ... PR opens.\n')`; passes at a054fb2f |
| C6 | tests/test_record_gate.py::test_a_rewritten_trunk_log_is_refused | failed at 4986684f: `AssertionError: assert (0, '') == (2, '✗ 604-x ...fter them.\n')`; passes at a054fb2f |
| C7 | tests/test_record_gate.py::test_an_edit_beside_a_supersede_or_retire_is_refused[superseded] and [retired] | failed at 4986684f: `AssertionError: assert (0, '') == (2, '✗ 604-x ...d and Log.\n')`, both parameters; passes at a054fb2f |
| C8 | tests/test_record_gate.py::test_an_ordinary_change_to_an_accepted_record_passes[the accept's supersede] | can't fail before: shows behavior the change keeps; passes at a054fb2f |
| C9 | tests/test_record_gate.py::test_an_ordinary_change_to_an_accepted_record_passes[amended then accepted] | can't fail before: shows behavior the change keeps; passes at a054fb2f |
| C10 | tests/test_record_gate.py::test_an_ordinary_change_to_an_accepted_record_passes[a log line appended] | can't fail before: shows behavior the change keeps; passes at a054fb2f |
| C11 | tests/test_record_gate.py::test_a_record_the_branch_adds_and_edits_after_the_agents_accept_passes | can't fail before: shows behavior the change keeps; passes at a054fb2f |
| C12 | tests/test_record_gate.py::test_line_endings_and_trailing_spaces_alone_pass | can't fail before: shows behavior the change keeps; passes at a054fb2f |
| C13 | tests/test_record_gate.py::test_a_redraw_alone_does_not_contradict_the_branchs_no_boundary_answer | reused, unchanged; passes at a054fb2f |
| C14 | tests/test_pre_open.py::test_an_unlogged_edit_is_recorded_as_the_guard_prints_it, with the changed check list in test_a_proposed_record_under_auto_approve_goes_in_the_pr_body and `SHIPPED` | failed at 4986684f: `AssertionError: ✓ pre-open: nothing found at 7ff6e0d, recorded`, and the changed list failed with `assert ['record-cont...ort-approval'] == [...]`; passes at a054fb2f. test_stale_a_check_that_shipped_after_the_run changed for O33: its result now lists `record-contradiction` and `record-unlogged-edit`, so the missing check it names is still `record-unaccepted` |
| C15 | tests/test_amendment_skill.py (three tests) | failed at ba223e06: `assert '## Amending an accepted record' in "..."`, `assert '**An accepted record edited without its `Log`.**' in "..."`, and `assert "An accepted...isn't edited" not in '...'`; passes at a054fb2f |
| C16 | tests/test_threat_model_skills.py::test_the_reference_gives_each_list_item_a_code_and_its_drawing_a_marker | reused, changed for O17: added the bar, "edits accepted text", and "immutable" assertions, and kept "needs a superseding record"; failed at ba223e06: `assert 'the bar the security reviewers judge against' in "..."`; passes at a054fb2f |
| C17 | tests/test_record_gate.py::test_a_git_failure_reading_the_merge_base_refuses | failed at 4986684f: `assert 0 == 2`; passes at a054fb2f |
| C18 | walkthrough at 714c509c | `uv run wfctl install-skills` installed the five files byte-identical to `wfctl/agents/`. Each names `wfctl arch accept`, `wfctl arch agent-accept`, `wfctl doctor`, `git log`, `references/threat-model.md`, or `drawing-style.md`, and all exist; `drawing-style.md` sits in `design-levels/references/`, unchanged by this branch. `uv run wfctl doctor` reported both layers current |
| C19 | tests/test_record_gate.py::test_a_proposed_trunk_record_edited_on_the_branch_is_only_listed_as_proposed | can't fail before on the behavior: a proposed record already got only its `(proposed)` line; it failed at 4986684f only on the person list's new last line; passes at a054fb2f |
| C20 | tests/test_record_gate.py::test_a_trunk_record_already_ending_in_amended_passes_an_appended_line | can't fail before: shows behavior the change keeps; passes at a054fb2f |
| C21 | tests/test_record_gate.py::test_an_accepted_record_set_back_to_proposed_and_edited[no amended line] and [amended line] | failed at 4986684f: `AssertionError: assert (2, '✗ 604-x ... PR opens.\n') == (2, '✗ 604-x ... PR opens.\n')`, both parameters; passes at a054fb2f |
| C22 | tests/test_arch_accept.py::test_an_amendment_followed_by_another_log_line_is_still_accepted and test_an_amendment_accepted_before_a_later_log_line_refuses | failed before e57afaad: `assert result.exit_code == 0` (`assert 1 == 0`) for the first test, replayed at 736b1211 with the test from the branch; the second passes there, since it shows behavior the change keeps; came after its code; escalated as E1; passes at a054fb2f |
| C23 | tests/test_amendment_records.py::test_every_awaiting_record_is_one_the_accept_takes (three tails) | failed at 736b1211: `AssertionError: assert () == ('awaiting',)`, each tail, against a committed stub returning today's empty result; passes at a054fb2f |
| C24 | tests/test_amendment_records.py::test_an_accepted_line_inside_a_comment_does_not_clear_the_amendment | failed at 736b1211: `AssertionError: assert () == ('awaiting',)`; passes at a054fb2f |
| C25 | tests/test_amendment_records.py::test_prose_added_under_the_log_is_an_edit | failed at 736b1211: `AssertionError: assert () == ('unlogged',)`; passes at a054fb2f |
| C26 | tests/test_amendment_records.py::test_appending_a_log_entry_to_any_record_here_has_no_problem | can't fail before: every record already gave no problem, which is what it shows; passes at a054fb2f |
| C27 | tests/test_record_gate.py::test_one_refusal_orders_a_contradiction_an_unlogged_edit_and_an_amendment | failed at 4986684f: `AssertionError: assert (2, '✗ 604-x ...oundary.md\n') == (2, '✗ 604-x ... PR opens.\n')`; passes at a054fb2f |
| C28 | tests/test_amendment_records.py::test_a_wrapped_log_entry_is_one_entry_not_an_edit, test_a_changed_continuation_line_of_a_trunk_entry_is_a_rewritten_log, and test_a_line_added_under_the_trunks_last_entry_is_a_rewritten_log | the two `log-rewritten` tests failed at 736b1211: `AssertionError: assert () == ('log-rewritten',)`; the wrapped-entry test can't fail before, since it shows behavior the change keeps; passes at a054fb2f |
| C29 | tests/test_amendment_records.py::test_a_branch_that_deletes_the_log_heading_rewrote_the_log | can't fail before: supplemental, added after the code in a054fb2f; passes at a054fb2f |
| C30 | tests/test_amendment_records.py::test_a_branch_that_deletes_the_frontmatter_edits_the_agreed_text | can't fail before: supplemental, added after the code in a054fb2f; passes at a054fb2f |
| C31 | tests/test_amendment_records.py::test_a_field_hidden_on_the_status_line_is_an_edit (six separators) | failed at bd247c83: `AssertionError: assert () == ('unlogged',)`, all six; passes at 64d8c7e4 |
| C33 | tests/test_record_gate.py::test_a_trunk_amendment_after_the_branch_point_is_not_the_branchs_edit | passes at a1d30042; fails with the gate reading the trunk's tip in place of the merge base (`assert (2, '✗ 604-x ...') == (0, '')`), so it pins the base |
| C34 | tests/test_status_facts.py::test_an_amended_record_not_accepted_since_holds_the_branch and test_an_amended_record_accepted_again_reads_met | failed at 7fbc3987: `assert 'met' == 'unmet'`; the accepted-again case passed there, since it shows behavior the change keeps; passes at ac8389fe |
| C36 | tests/test_amendment_skill.py::test_architecture_decisions_names_the_guards_base_and_every_ending_status and test_both_skills_say_to_check_an_amendment_before_asking_for_the_accept | failed before 95ca1910 (replayed against that commit's parent skill text): `assert 'its copy at the commit where the branch left the trunk' in ...` and `assert 'Run `wfctl arch check-accept <slug>` before you ask the user' in ...`; escalated as E2; passes at 5a28b1c8 |
| C37 | tests/test_amendment_records.py::test_an_indented_dated_entry_is_a_new_entry_not_a_wrapped_line (two gaps) and test_an_indented_amended_entry_still_waits_for_the_accept | failed at 02b3eced: `amendment_problems` returned `('log-rewritten',)` for all three, against `()` and `('awaiting',)`; passes at 106ab908 |
| C35 | tests/test_status_facts.py::test_a_trunk_record_set_back_to_proposed_and_amended_reads_proposed and test_a_record_that_is_not_utf8_on_both_sides_reads_unreadable | failed at 7bcbc81d: `'a-decision (amended, not accepted since)' == 'a-decision (proposed)'`, and `wfctl status --json` printed no JSON after a `UnicodeDecodeError`; passes at 36ed9229 |
| C32 | tests/test_amendment_records.py::test_a_text_edit_beside_a_supersede_or_retire_is_refused[rejected] and test_an_amended_line_on_an_ended_record_waits_for_nobody (three statuses) | failed at 5ca6a7d6: `('unlogged',)` for the rejected edit and `('awaiting',)` for each ended record, against `()` and `('edited-superseded',)`; test_a_supersede_alone_has_no_problem[rejected] passed there, since it shows behavior the change keeps; passes at 12f5d2e9 |

The review fix in 64d8c7e4 changed one line, `_normalized`, to split at every line boundary. The tests in `tests/test_amendment_records.py`, `tests/test_record_gate.py`, `tests/test_pre_open.py`, and `tests/test_arch_accept.py` pass at 64d8c7e4. The gap analysis over that line found no new branch.

The unit cases at 736b1211 ran against a stub `amendment_problems` committed with them, which returned `()`, the result the gate gave every record before this change, so each failure is an assertion about the behavior rather than an import error. Likewise `unlogged_edits` was a stub returning `[]` at 4986684f.

The quickstart ran at 995c0e43 on scratch commits, since dropped: steps 1, 2, 4, and 5 printed what it says. Step 3 needs the user's accept and wasn't run; C9 covers the state it leaves.

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | wfctl/arch/_records.py `agreed_text`, the branch for a record with no frontmatter | supplemental case C30 |
| G2 | wfctl/arch/_records.py `agreed_text` and `_log_lines`, the branches for a record with no `## Log` heading, and the trailing-blank-line trim it reaches | supplemental case C29 |

The changed lines in `wfctl/_record_gate.py` and `wfctl/evidence/_pre_open.py` have no branch a test didn't take.
