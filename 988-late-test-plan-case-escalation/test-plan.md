# Test plan: A late test-plan case that can't meet the testing policy reaches the maintainer

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| issue #988 | 7375b5e91998d52069f12676bd474a3ef366f927 |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| docs/architecture/implementation-evidence-in-test-plan.md | b74a415b6f957fdfd450f98b7aa252009ac2271e |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters what the
shipped skill text tells an implementing agent to do, so each new case commits
its failing test before the text that makes it pass, and no exemption is
claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #988, gap 1 | If the policy asks for a separate failing commit, a `yes` case that arrives after its code gets an `Escalations` entry for the maintainer, and the PR body names it | unit | planned | C1, C5 |
| O2 | issue #988, gap 2 | If the replay fails on a missing import, name, file, or fixture instead of an assertion, the row records the error, says it isn't evidence, and the case gets an `Escalations` entry for the maintainer | unit | planned | C2, C5 |
| O3 | issue #988, gap 3 | If the code behind a late case spans several commits, the row names the first commit of that code | unit | planned | C3, C4, C5 |
| O4 | issue #988, the fix | `implementing-the-plan.md`, `plan-contract.md`, and `speckit.implement.md` each carry the rules in O1 to O3 | unit | planned | C1, C2, C3 |
| O5 | testing-policy.md, Rules | Each new case's test fails before the text that makes it pass | unit | planned | C1, C2, C3 |
| O6 | AGENTS.md, Definition of done | An implementing agent can follow the installed skill for one late case from start to finish | walkthrough | planned | C5 |
| O7 | walkthrough C5 | A late case in both situations gets one `Escalations` entry that says both, and the wrapper says the missing-name row replaces `failed before` | unit | planned | C6, C7 |
| O8 | code panel run 001 (c1, c2, c3) | A late case's row names its entry as `escalated as <E id>`, before `passes at`, in all three files | unit | planned | C8 |
| O9 | code panel run 001 (c1, c2, c4) | The contract and the wrapper list every replay error that isn't evidence: a missing import, name, file, or fixture | unit | planned | C9 |
| O10 | code panel run 001 (c1, c2) | The contract's `Escalations` definition covers a late case's entry | unit | planned | C10 |
| O11 | code panel run 001 (c1, c2) | `opening-a-change`, which writes the PR body, says to name each late case's entry in the body | unit | planned | C11, C12 |
| O12 | code panel run 002 (c1, c2) | `opening-a-change` finds the test plan with `wfctl feature-paths` and reads only its `Case evidence` rows | unit | planned | C12 |
| O13 | code panel run 002 (c2) | Both late-case situations name their entry in the PR body, in all three files | unit | planned | C13 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: the reference, the contract, and the implement wrapper each send a late case under a separate-commit policy to `Escalations` for the maintainer and to the PR body | O1, O4, O5 | yes |
| C2 | new: the reference, the contract, and the implement wrapper each say what to record when the replay fails on a missing name, and escalate it | O2, O4, O5 | yes |
| C3 | new: the reference, the contract, and the implement wrapper each name the first commit of the code for a late case whose code spans several commits | O3, O4, O5 | yes |
| C4 | tests/test_test_planning_skill.py::test_a_yes_case_added_after_its_code_has_a_row_form | O3 | |
| C5 | walkthrough: install the skills with `uv run wfctl install-skills`, then follow the installed reference for a late case under wfctl's policy, once with an assertion failure at the replay and once with a missing name | O1, O2, O3, O6 | |
| C6 | new: the reference, the contract, and the wrapper each give a late case in both situations one entry | O7 | yes |
| C7 | new: the wrapper says the missing-name row form is recorded instead of `failed before` | O7 | yes |
| C8 | new: the reference, the contract, and the wrapper each name the entry before `passes at` | O8 | yes |
| C9 | new: the contract and the wrapper each list a missing import, name, file, or fixture | O9 | yes |
| C10 | new: the contract's `Escalations` section mentions a late case | O10 | yes |
| C11 | new: `opening-a-change` names a late case's `Escalations` entry for the body | O11 | yes |
| C12 | new: the `opening-a-change` bullet names `wfctl feature-paths` and `Case evidence` | O11, O12 | yes |
| C13 | new: the reference, the contract, and the wrapper each name the entry in the PR body in either situation | O13 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C1, C2, C3: each assertion reads the file with its whitespace flattened, so rewrapping a line doesn't break it |
| P2 silence reads as success | C1: the gap is a late case that reaches nobody, and C1 checks that it reaches `Escalations` and the PR body |
| P3 presence stands in for the condition | no: nothing counts or checks a file's presence |
| P4 two components disagree | C1, C2, C3: each checks all three files, which drifted apart because the contract and the wrapper never carried the policy sentence |
| P5 gate trusts an input the actor can change | no: no gate changes |
| P6 fallback inherits another's state | no: no fallback |
| P7 shipped step can't be invoked | no: no step or command is added or renamed |
| P8 second host behaves like the first | no: every agent host reads the same text |
| P9 install leaves state behind | no: no installed path is added or renamed |
| P10 hand-edited value crashes | no: no code reads a value |
| P11 instructions contradict the code | C5: the walkthrough follows the installed text and checks that it agrees with itself and with the contract |

## Escalations

- E1  C6, C7, and C2's added assertion came after their text. The walkthrough
      (C5) found the gaps, and the fixes went into 44fcaad0 and 05879690
      before any test pinned them, so none has the separate failing commit
      wfctl's testing policy asks for. Each was replayed at the parent of
      its first commit and failed there on an assertion. Decides: maintainer.
      Held: the rows stand as recorded until the maintainer answers at the PR.

## Assumptions

- wfctl's testing policy grants no exemption for a late case, so the skill
  escalates one instead of claiming an exemption. Whether the policy should
  grant one is the maintainer's decision, made in the policy and not in this
  change.
- Step 4 of `design-passes` points at the reference for the row forms and
  doesn't restate the late-case rule, so it needs no change.

## Completion criteria

- C1, C2, and C3 fail on the text before the change and pass after it.
- C4 passes with its expectation changed for O3.
- C5 runs on the installed tree and shows that both late-case paths end in an
  `Escalations` entry where the issue asks for one.
- C8 to C11 fail before their fix and pass after it, and C6 and C7 fail at
  their replay.
- E1 is answered at the PR.

## Assessment

Pending: no assessor runs before code on this route (#878).

## Open clarifications

None.

## Implementation

Coverage: none: the change edits no Python under `wfctl/`; decisions read from the diff

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_test_planning_skill.py::test_a_late_case_the_policy_cant_take_reaches_the_maintainer | failed at b589cba0 in all three files: `AssertionError: assert '`Escalations` entry for the maintainer' in '...'` in the reference, and `assert 'separate failing commit' in '...'` in the contract and the wrapper; passes at 39965fda |
| C2 | tests/test_test_planning_skill.py::test_a_late_replay_that_fails_on_a_missing_name_is_escalated | failed at b589cba0 in all three files: `AssertionError: assert 'no failure about the behavior before <commit>' in '...'`. f7bf1ea8 added an assertion on each file's escalation wording, which 44fcaad0 added, so that assertion came after its text; replayed at b589cba0, the parent of 44fcaad0, the test failed before 44fcaad0 on the same row-form assertion, which runs first, so the replay doesn't show the added assertion failing on its own; came after its code when the code panel found the test checked only the row form; escalated as E1; passes at 39965fda |
| C3 | tests/test_test_planning_skill.py::test_a_late_case_names_the_first_commit_of_its_code | failed at b589cba0 in all three files: `AssertionError: assert 'the first commit of that code' in '...'`; passes at 39965fda |
| C4 | tests/test_test_planning_skill.py::test_a_yes_case_added_after_its_code_has_a_row_form | reused, changed for O3: expected "naming the commit that holds the code" in the reference, now expects it absent; passes at 39965fda |
| C5 | walkthrough: installed the skills and followed the installed reference and implement wrapper for a late case under wfctl's policy, once with an assertion failure at the replay and once with a missing name | ran at 44fcaad0: both paths reached an `Escalations` entry. It found four gaps: the first commit's parent was called the only one with none of the code, no rule covered a case in both situations, no example entry was shown, and the wrapper didn't say the missing-name row replaces `failed before`, which 05879690 fixed. The skills weren't reinstalled after that fix, so the second reading was of the old text. Ran again at 39965fda on a reinstalled tree: the reference, the wrapper, and `opening-a-change` read in order, and this plan's own E1 reached the body step through `wfctl feature-paths` and its `Case evidence` rows |
| C6 | tests/test_test_planning_skill.py::test_a_late_case_in_both_situations_gets_one_entry | failed before 05879690 in all three files: `AssertionError: assert 'one entry that says both' in '...'`, replayed at 44fcaad0 with the test taken from the branch; came after its code when the walkthrough found the gap; escalated as E1; passes at 39965fda |
| C7 | tests/test_test_planning_skill.py::test_the_wrapper_says_the_missing_name_row_replaces_failed_before | failed before 05879690: `AssertionError: assert '`no failure about the behavior before <commit>: <error>` instead' in '...'`, replayed at 44fcaad0 with the test taken from the branch; came after its code when the walkthrough found the gap; escalated as E1; passes at 39965fda |
| C8 | tests/test_test_planning_skill.py::test_a_late_case_row_names_its_entry_before_passes_at | failed at f7bf1ea8 in all three files: `AssertionError: assert '`escalated as <E id>`, before `passes at`' in '...'`; passes at 39965fda |
| C9 | tests/test_test_planning_skill.py::test_a_summary_lists_every_replay_error_that_isnt_evidence | failed at f7bf1ea8 in the wrapper: `AssertionError: assert 'a missing import, name, file, or fixture' in '...'`. The contract's half passed there, since the contract already had the list; passes at 39965fda |
| C12 | tests/test_test_planning_skill.py::test_opening_a_change_says_where_the_test_plan_is | failed at 449b1358: `AssertionError: assert '`wfctl feature-paths`' in '...'`; passes at 39965fda |
| C13 | tests/test_test_planning_skill.py::test_both_late_case_situations_reach_the_pr_body | failed at 449b1358 in all three files: `AssertionError: assert 'In either situation, name the entry in the PR body' in '...'`; passes at 39965fda |
| C10 | tests/test_test_planning_skill.py::test_the_contract_lists_a_late_case_under_escalations | failed at f7bf1ea8: `AssertionError: assert 'late case' in '...'`; passes at 39965fda |
| C11 | tests/test_test_planning_skill.py::test_opening_a_change_names_a_late_case_entry_in_the_body | failed at f7bf1ea8: `AssertionError: assert '`Escalations` entry for a late case' in '...'`; passes at 39965fda |

### Gaps

The analysis ran and found no uncovered decision in the changed lines. The
change edits skill text and tests, and adds no code with a branch.
