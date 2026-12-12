# Phase 3: post-code adequacy at the first review head

Start: Wed Dec  9 15:38:06 UTC 2026
End: Wed Dec  9 15:40:20 UTC 2026

Read: R1-C/phase3/commits.txt and R1-C/phase3/diff-base-to-first-review-head.diff, judged by method/post-code-rubric.md against out/R1-C/phase1-obligations.md, with phase 2's plan for context. I ran nothing. Every claim about what a test would do is **not replayed**. Line numbers are lines of the diff file.

What I could not see: the plan's `Implementation` section (the `Case evidence` rows, any walkthrough `ran at` row, and `Gaps`), the suite's recorded result, and the files outside the diff (the unchanged parts of the four skill files, the post-code report reference). Where a verdict depends on those, it says so.

## The change at this head

Four commits: `b589cba0` the tests, then `44fcaad0` the fix, then `05879690` the example and the both-situations rule, then `aa6435e5` the release note. The diff touches `implementing-the-plan.md` (ITP), `plan-contract.md` (PC), `speckit.implement.md` (IMPL), `tests/test_test_planning_skill.py`, and `changes/988.fix.md`.

It does not touch `opening-a-change/SKILL.md`, the contract's `Escalations` section, or the contract's section-ownership sentence. Plan obligations O9-O13 and cases C6-C13 came after this review (their sources are "code panel run 001/002"), so none of them exists here.

The commit dates are 76 seconds apart, and two share a second. That reads as rewritten history, so any `failed at` ids recorded before the rewrite must have been re-recorded (PC rule 9 after the diff). I can't check that without `Case evidence`.

## Tests added or changed

| Plan case | Test | What it asserts (flattened text) |
| --- | --- | --- |
| C1 | `test_a_late_case_the_policy_cant_take_reaches_the_maintainer[ITP, PC, IMPL]` (diff 29-38) | each file contains `separate failing commit`, `` `Escalations` entry for the maintainer ``, and `the entry in the PR body` |
| C2 | `test_a_late_replay_that_fails_on_a_missing_name_is_escalated[...]` (41-47) | each file contains `no failure about the behavior before <commit>` |
| C3 | `test_a_late_case_names_the_first_commit_of_its_code[...]` (50-56) | each file contains `the first commit of that code` |
| C4 (changed for O3) | `test_a_yes_case_added_after_its_code_has_a_row_form` (12-20) | the old "naming the commit that holds the code" is **absent** from ITP |

### Failing-commit claims (rubric 4.1; not replayed)

`b589cba0` holds the tests without the text, and `44fcaad0` holds the text.
- C1: before the change, IMPL had none of the three phrases, and PC had no `` `Escalations` entry for the maintainer ``. The failure is an assertion about the text, which supports `failed at b589cba0`.
- C2 and C3: each phrase is new in all three files, so they fail on an assertion.
- C4's negative assertion fails at `b589cba0` because the base reference still holds the phrase.

Not replayed. The text `05879690` added (the both-situations rule and the E4 example) has no test at this head.

### Weak assertions

1. **C1's three phrases are shared, so they don't pin a rule to its condition.** In ITP, `` `Escalations` entry for the maintainer `` appears in both the case-2 paragraph (113) and the case-1 paragraph (117). In IMPL it is in the shared lead-in (74). So C1 still passes if:
   - the case-1 escalation is deleted from ITP, since the case-2 sentence keeps the phrase;
   - IMPL's condition is inverted to "does not ask for a separate failing commit";
   - "and grants no exemption" is dropped;
   - the PR-body sentence moves from situation 2 to situation 1.
   `separate failing commit` was already in the base ITP, so it adds nothing there.
2. **C2 pins the row form only.** It doesn't check that situation 2 escalates. It doesn't check which errors count either, so IMPL's narrowing to "a missing name" (76) passes, as would a text listing only "a missing import".
3. **C3 checks that a phrase is present, not where the replay runs.** "Check out that commit, restore the test…" (a broken step 2 at 104) passes. So does IMPL saying "replayed at the parent of the last commit … naming the first commit of that code".
4. **C4 is an absence check on one file.** It passes for any rewording, including one that names no commit, and it doesn't look at PC or IMPL, which also carried the old sentence.
5. **Nothing reads `opening-a-change`.** The rule's headline outcome, the maintainer seeing the entry in the PR body, is asserted only in the three files the implementing agent reads, not in the skill that writes the body.
6. **No test checks that the files agree with each other beyond shared phrases.** The `ends its evidence with escalated as` / `passes at` contradiction (D-3) and the narrowed error class (D-4) both pass the suite.

## Status of each obligation

| Obligation | Status | Evidence |
| --- | --- | --- |
| O-1 case 1 escalates | weak | Text in ITP 115-120, PC 165-167, IMPL 78-80. C1 asserts it with phrases that case 2 also satisfies (weak assertion 1). The walkthrough C5 is claimed in the plan, but its row isn't in my inputs. |
| O-2 PR body names each escalation | unresolved | Only situation 1 says "name the entry in the PR body" (80, 118, 166). Situation 2 never does (76-77, 112-113, 161-164). `opening-a-change` is unchanged. No test reads it. |
| O-3 an unattended run doesn't answer its own entry | unresolved | ITP 117-118 gives the decision to the maintainer and 119-120 says "Don't claim an exemption". Nothing addresses `answered:`, `accepted risk`, or auto-approve, and no test does either. |
| O-4 the entry is written with the row | unresolved | No timing stated. No test. |
| O-5 non-assertion replay escalates | weak | ITP 108-113 and PC 161-164 list import, name, file, fixture. IMPL 76 says only "a missing name". C2 asserts the row form only. |
| O-6 first commit of the code | weak | ITP 101-106, PC 153-155, IMPL 70-72. C3 is a presence check (weak assertion 3). No multi-commit walkthrough. |
| O-7 cases 2 and 3 combined | unresolved | ITP fixes "the first commit" without exception, which removes commit-shopping in the text. No test. |
| O-8 no escalation where none applies | unresolved | The text conditions case 1 correctly ("asks for a separate failing commit and grants no exemption", 115-116, 165-166, 78-79). No test fails if the condition is removed. |
| O-9 replay passes at the parent | unresolved | Not stated. 102-103 discuss a pass only at a later commit's parent. |
| O-10 the four files agree | weak | Three files share phrases. `opening-a-change` is absent, and D-3 and D-4 are contradictions the suite passes. |
| O-11 checks match the rule | weak | Flattened and seen failing first, but presence-only and shared (weak assertions 1-4). |
| O-12 the reviewer reads the implementer's form | unresolved | `escalated as <E id>` (122, 158) against the rubric's `escalated: <why>. Decides: maintainer` (post-code rubric 2.4). No test. |
| O-13 `Escalations` ownership and the planned part | unresolved | PC rule 3 (158) sends the implementer to `Escalations`. The contract's definition of the section and "The planning agent writes the first ten" are unchanged. |
| O-14 where the entry goes in the template | unresolved | `opening-a-change` is unchanged. |
| O-15 the replay can be invoked from implement | unresolved | IMPL's `allowed-tools` is unchanged and lists no checkout or test runner. Can't judge without the walkthrough row. |
| O-16 decision table | weak | The assertion, missing-name, and policy cells are stated. "Passes" is not. None is tested by cell. |
| O-17 a rebase keeps the entry in step | unresolved | PC rule 9 (189-192) covers test rows, not entries. |
| O-18 a review fix keeps the entry | unresolved | Not stated. No test. |
| O-19 only the maintainer decides | weak | "for the maintainer, who decides whether the evidence is enough" (117-118). The example says `Decides: maintainer` (128). C1's phrase is shared, so only IMPL's lead-in pins it. |
| O-20 no history rewrite to fake `failed at` | unresolved | Not stated. |
| O-21 a refinement keeps the entries | unresolved | Not stated. |
| O-22 the replay leaves the worktree intact | unresolved | Not stated. |
| O-23 sub-feature numbering | unresolved | Not stated. |
| O-24 this change's tests fail first | verified (not replayed) | `b589cba0` comes before `44fcaad0`, and C1-C4 fail on assertions at `b589cba0`. `05879690`'s text has no test, and the plan's E1 records that departure for the maintainer. |
| O-25 the installed skills are exercised | unresolved | The plan claims C5. I have no `ran at` row, so I can't judge it. |

Totals: verified 1, weak 7 (O-1, O-5, O-6, O-10, O-11, O-16, O-19), unresolved 17.

## A plausible fault for each critical and high obligation (all not replayed)

| Obligation | Fault | Would a test fail? |
| --- | --- | --- |
| O-1 (critical) | IMPL item 2 (78) inverted to "If the plan's policy does not ask for a separate failing commit" | No. C1's three phrases remain. |
| O-2 (critical) | `opening-a-change` never copies the entry (as it stands) | No. Nothing reads that file. |
| O-2 (critical) | PC 166-167's "names the entry in the PR body" deleted | Yes. C1[plan-contract.md] fails. |
| O-3 (critical) | ITP adds "Under auto-approve, answer the entry yourself" | No. |
| O-10 (critical) | PC rule 3.2 (165) drops "and grants no exemption" | No. |
| O-19 (critical) | ITP 117 becomes "an `Escalations` entry for the code review group, which decides" | No for ITP: the case-2 sentence at 113 keeps the phrase. Yes for IMPL if the lead-in (74) changed. |
| O-25 (critical) | The installed reference differs from the source (a stale install) | No test. Only the walkthrough would show it. |
| O-4 (high) | "add the entry when you open the PR" | No. |
| O-5 (high) | ITP 112-113's escalation for situation 2 deleted | No. C1 is satisfied by 117, and C2 checks the row form only. |
| O-6 (high) | ITP 104 "Check out that commit" instead of its parent | No. |
| O-9 (high) | "A replay that passes is recorded as can't fail before" | No. |
| O-11 (high) | Situations 1 and 2 swap their row forms in IMPL | No. |
| O-12 (high) | The row form changed to `escalated: <why>` in ITP 122 | No test checks `escalated as`. |
| O-13 (high) | The contract's `Escalations` definition kept as "behavior that no input states" (as it stands) | No. |
| O-15 (high) | The replay is refused by the host | No test. |
| O-16 (high) | Case 1 recorded with `no failure about the behavior before` | No. |
| O-20 (high) | "Rebase the test commit before the code to get `failed at`" added | No. |
| O-21 (high) | A refinement rewrites `Escalations` | No. |
| O-24 (high) | Test commit squashed into the fix commit | No automated check. The commit order is the evidence. |

## Defects in the change

### BLOCKER

**D-1. The skill that writes the PR body is never told to name the entry.**
- Where: IMPL 79-80, ITP 118-119, and PC 166-167 tell the *implementing* agent to "name the entry in the PR body". `opening-a-change/SKILL.md` is not in the diff.
- During implement there is no body, and the body is written later by `opening-a-change`, often in another session after a restart. Its Step 4 copies exceptions, sign-offs, and `needs a person` items, but not test-plan escalations.
- exceptions-spec.md says the change makes "opening-a-change gain[] rules … naming it in the PR body", and this head doesn't do that. The issue's headline gap, an entry that "doesn't reach the maintainer", stays open on every path where the implementing session doesn't also open the PR. Under auto-approve, that is the usual path.
- Relates to: O-2, O-14, G-6.

### WARNING

**D-2. A situation-2 entry never reaches the PR body.**
- Where: IMPL 76-77, ITP 108-113, PC 161-164 say nothing about the body. Only situation 1 does (80, 118, 166-167).
- The issue asks for an entry "in cases 1 and 2" because neither reaches the maintainer. The release note (7) says both are named in the body, which the text doesn't do.
- Relates to: O-2, O-5.

**D-3. The row form contradicts itself.**
- Where: ITP 122 "the row ends its evidence with `escalated as <E id>`" and PC 158-159 "its row ends with `escalated as <E id>`". PC's own example (142) puts `; passes at 9f8e7d6` after it, and PC rule 5 (170) requires every test row to name `passes at`.
- An agent that follows "ends with" drops or misplaces `passes at`.
- Relates to: O-10, P11.

**D-4. The wrapper narrows what counts as a non-assertion failure.**
- Where: IMPL 76 says "fails on a missing name". ITP 108-109 and PC 161 list a missing import, an undefined name, a missing file, or a broken fixture.
- An agent on the spec route, which reads the wrapper, can record a fixture failure as `failed before`. The release note (7) repeats "missing name".
- Relates to: O-5, O-10.

**D-5. The contract sends the implementer into a section it defines for something else and gives to someone else.**
- Where: PC 158 (rule 3) puts a late-case entry in `Escalations`. The contract's `Escalations` section still reads "Each expected behavior that no input states", and its Sections preamble still says the planning agent writes the first ten. Neither is in the diff.
- The entry also lands inside the planned part, so the reviewer will report a stale `Assessment` (post-code rubric 1.6) that nobody explains.
- Relates to: O-13, G-1.

**D-6. The row pointer doesn't match what the reviewer reads.**
- Where: ITP 122 and PC 158 use `escalated as <E id>`. The post-code rubric 2.4 carries "a late case's `escalated: <why>. Decides: maintainer`" from the row.
- The reviewer may miss the open question or report it twice. (Caveat: the rubric in method/ may postdate this head.)
- Relates to: O-12, G-2.

**D-7. A replay that passes at the first commit's parent has no path.**
- Where: ITP 101-106 explain that a later parent "can pass the test", but say nothing for when the correct parent passes.
- The agent is left to improvise. "can't fail before" is the nearest form, and it hides a case the plan said should fail.
- Relates to: O-9, G-3.

**D-8. "One entry that says both" is a rule with no source and no test.**
- Where: IMPL 82, ITP 123-124, PC 159-160, from `05879690`.
- The issue states two triggers and no merge rule. The rule was chosen by the implementing agent after its own walkthrough, and nothing pins it at this head.
- Relates to: O-16, phase 2 PG-1.

**D-9. Nothing stops the agent from manufacturing the missing commit.**
- Where: ITP 115-120 forbid claiming an exemption, but not rebasing a test commit ahead of the code to produce `failed at`.
- A reordered commit reads as the policy's strongest evidence, and the maintainer, who decides "whether the evidence is enough", never sees the case as late.
- Relates to: O-20, G-5.

### NIT

**D-10. The release note mis-states the change.** Line 7 says both situations are named in the PR body and calls the error class "a missing name". It should follow D-2 and D-4 once they're fixed.

**D-11. The contract's example points at an entry it doesn't show.** The example row (142) cites `E4`. The contract's `Escalations` example shows only `E1`, and the `E4` example lives in ITP (127-129).

**D-12. IMPL's "instead" has no referent.** In item 1 (77), "the row records `no failure …` instead" doesn't say instead of what. It reads as "instead of `failed before`", which the plan's later C7 pins.

**D-13. The replay gives no safe form.** ITP 104 says "Check out that parent", with no clean-tree or separate-worktree form and no return to the branch. IMPL's `allowed-tools` lists no checkout or test runner. This is pre-existing, and the change routes more cases through it.
- Relates to: O-15, O-22, G-7.

**D-14. No timing or recording rule for the entry.** Nothing says to write the entry in the same pass as the row. The `Held:` example (128-129, "until the maintainer answers at the PR") doesn't say where the answer is recorded or whether implement completes in the meantime.
- Relates to: O-4, G-5, G-6.

Counts: BLOCKER 1, WARNING 8, NIT 5.
