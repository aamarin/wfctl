# Phase 2: the planned part against the phase 1 obligations

Start: Wed Dec  9 15:36:42 UTC 2026
End: Wed Dec  9 15:38:03 UTC 2026

Read: R1-C/phase2/test-plan.planned-part.md, against out/R1-C/phase1-obligations.md and method/pre-code-rubric.md. The plan is `light` on the no-spec route, so the rubric runs the cross-references, coverage and expected outcomes over the stated obligations, the walkthrough rule, P1/P2/P3/P4/P7, and completion criteria. Phase 1 ids are `O-n` and `G-n`. The plan's own ids are `On` and `Cn`.

## Coverage of each phase 1 obligation

| Obligation | Verdict | Plan ids | Why |
| --- | --- | --- | --- |
| O-1 late case under a separate-commit policy escalates | covered | O1, O4; C1, C5 | C1 checks all three files for the escalation, and C5 walks the case on the installed reference with an assertion failure. |
| O-2 PR body names each late-case escalation | weak | O1, O11, O12, O13; C11, C12, C13 | Text checks only. C5 follows "the installed reference", not `opening-a-change`, so no walkthrough writes a body. |
| O-3 an unattended run never answers its own escalation | missing | none | No obligation says the agent may not write `answered:` or `accepted risk` for a late case, and C5 doesn't run under auto-approve. "for the maintainer" in O1/O2 shows it only in passing. |
| O-4 the escalation is written with the row, so a restart sees it | missing | none | Nothing states or tests when the entry is written relative to the `Case evidence` row. |
| O-5 a non-assertion replay failure escalates | covered | O2, O9; C2, C9, C5 | Text in all three files plus the missing-name run in C5. |
| O-6 several commits: the first is named | weak | O3; C3, C4 | Text only. C5's two runs (assertion, missing name) don't include a multi-commit fixture. |
| O-7 cases 2 and 3 combined (first commit's parent fails on import) | missing | none | O7 covers "both situations", which is gap 1 with gap 2, not gap 2 with gap 3. |
| O-8 no escalation where none applies | missing | none | No negative case: nothing fails if the text escalates every late case, or escalates a case under a policy with no separate-commit rule. |
| O-9 replay passes at the parent | missing | none | No obligation, case, or `Escalations` entry. |
| O-10 one rule, four files, one meaning | covered | O4, O8, O13; C1, C2, C3, C6, C8, C13; O11, C11, C12 for `opening-a-change` | Every rule is checked in each file that must carry it. How strong the assertions are is a phase 3 question. |
| O-11 text checks match the rule, not a phrase | weak | O5; P1 row | Whitespace flattening handles rewrapping and O5 makes each check fail first, but no near-miss case exists (for example "the last commit of that code"), and C10's "mentions a late case" is a presence check by its own wording. |
| O-12 the post-code reviewer reads what implement writes | missing | (O8 partly) | O8 fixes the row form as `escalated as <E id>`. Nothing ties that to the reviewer rubric, which reads `escalated: <why>. Decides: maintainer` (post-code-rubric.md 2.4). |
| O-13 an implementer's write to `Escalations` and the planned part | weak | O10; C10 | O10 widens the `Escalations` definition to cover a late case. The contract's "The planning agent writes the first ten" and the planned part's identity are not addressed. The plan's own E1 is exactly such a write. |
| O-14 where the escalation goes in the PR template | weak | O11, O12; C11, C12 | The bullet is checked for `wfctl feature-paths` and `Case evidence`, but not for which template section the escalation goes in, or how it sits with Step 1's no-panel rule. |
| O-15 the replay can be invoked from implement | missing | P7 row "no" | P7 is marked "no step or command is added". The change sends more cases to the replay (case 3 at the first commit's parent) and the wrapper's `allowed-tools` lacks a checkout or a test runner. |
| O-16 the late case's decision table | weak | O1, O2, O3, O7 | The escalating cells are covered. The "policy doesn't ask" and "replay passes" cells aren't. |
| O-17 a rebase keeps the escalation's commit in step | missing | none | |
| O-18 a review fix keeps the escalation | missing | none | |
| O-19 only the maintainer decides | covered | O1, O2; C1, C2 | Each text check asserts the entry is "for the maintainer". |
| O-20 no history rewrite to fake `failed at` | missing | none | |
| O-21 a refinement keeps the implementer's escalations and their ids | missing | none | IMPL refines again at step 9b, which is the path most likely to rewrite `Escalations`. |
| O-22 the replay leaves the worktree as it found it | missing | none | |
| O-23 parallel sub-features number escalations apart | missing | none | |
| O-24 this change's tests fail first | covered | O5; C1-C3, C8-C11; E1 | C6, C7, and C2's added assertion came after their text. E1 records that for the maintainer, as the change itself asks. |
| O-25 the installed skills are exercised | weak | O6; C5 | One walkthrough of the reference only. It leaves out the wrapper's paraphrase, `opening-a-change`, the multi-commit case, and auto-approve. |

Totals: covered 5 (O-1, O-5, O-10, O-19, O-24), weak 7 (O-2, O-6, O-11, O-13, O-14, O-16, O-25), missing 13 (O-3, O-4, O-7, O-8, O-9, O-12, O-15, O-17, O-18, O-20, O-21, O-22, O-23).

## What the plan lacks

### BLOCKER

- **PG-1. O7's expected outcome has no source.** O7's source is "walkthrough C5", and its outcome is "one `Escalations` entry that says both". The walkthrough found that the two situations overlap. Nothing states that they merge into one entry rather than two, so the implementing agent chose the rule its own test C6 then confirms. Pre-code rubric, Expected outcomes: "An outcome no source states is a BLOCKER". The plan's Escalations is the right place for it. Decides: maintainer.

### MAJOR

- **PG-2. The reviewer reads a different form from the one the plan fixes.** O8 makes the row read `escalated as <E id>`. The post-code rubric reads "a late case's `escalated: <why>. Decides: maintainer`" from the row (2.4). No obligation names the reviewer as a reader of the late-case row, and no case checks the two forms agree (P4). Relates to O-12 and G-2.
- **PG-3. Who writes `Escalations`, and what that does to the planned part.** The contract says "The planning agent writes the first ten, except `Assessment`". `Escalations` is one of them, and it sits above `## Assessment`, so it's inside the planned part (pre-code rubric check 5). O10 widens what the section means, but not who writes it or whether the write is expected to stale the `Assessment` (post-code rubric 1.6). This plan's own E1 is an implementer's write into the planned part. Relates to O-13 and G-1.
- **PG-4. No negative or near-miss cases.** The P1 row names only whitespace flattening. Nothing fails if the text escalates a late case under a policy with no separate-commit rule, names "the last commit", or leaves the old "its row also says the case came after the code" sentence standing beside the new rule. Relates to O-8 and O-11.
- **PG-5. An unattended run has no authority obligation.** No obligation or case says the implementing agent never answers, accepts, or downgrades its own late-case escalation, and C5 isn't run under auto-approve. O1 and O2 show it only in passing ("for the maintainer"), which the rubric rates MAJOR. Relates to O-3.
- **PG-6. Replay passes at the parent.** This is the third outcome of the replay, and the change's own rule table leaves it out. No source states it, and the plan neither tests it nor escalates it. Relates to O-9 and G-3.
- **PG-7. The walkthrough is narrower than what changed.** C5 follows "the installed reference" twice. The wrapper (which paraphrases the rule), `opening-a-change` (which writes the body), and the multi-commit rule are checked only as text. The pre-code rubric's walkthrough rule is met in form. The scope of the walkthrough leaves the PR-body rule, the one that fixes the issue's headline gap, unexercised. Relates to O-2, O-6, and O-25.
- **PG-8. History reordering is neither forbidden nor escalated.** The natural agent move for a late case under a separate-commit policy is to rebase a test commit in front of the code. Nothing in the plan states whether that is allowed. Relates to O-20 and G-5.

### MINOR

- **PG-9. C12 and C13 are missing from the completion criteria.** "C8 to C11 fail before their fix" stops at C11, so nothing requires C12 or C13 to have failed first (cross-reference check 3, and Completion criteria).
- **PG-10. The P7 "no" reason is narrow.** "no step or command is added or renamed" is true, but the change routes more cases into a replay the implement wrapper's `allowed-tools` may not permit (no `git checkout`, no test runner). Relates to O-15 and G-7.
- **PG-11. A refinement could drop or renumber the implementer's entries.** The contract states "An ID is never reused, and a rerun never renumbers one". The change adds a second writer to `Escalations`, and no case checks a refinement keeps it. Relates to O-21.
- **PG-12. Continuity paths aren't covered.** The plan says nothing about restart timing (O-4), a rebase (O-17), a review fix (O-18), safe replay (O-22), or sub-feature numbering (O-23). Each is low-likelihood, and together they're where the entry gets lost.
- **PG-13. Cases 2 and 3 together.** No case covers the first code commit adding the imported module, or forbids picking a later commit to get an assertion failure. Relates to O-7 and G-4.

Count by priority: BLOCKER 1, MAJOR 7, MINOR 5.

The cross-references (checks 1, 2, and 4) hold on every row. Check 3 holds for the cases the families table names. Check 5 can't be judged from a planned-part extract.

## Phase 1 design gaps: resolved or open

| Gap | State | How |
| --- | --- | --- |
| G-1 implementer writes into a planning section inside the planned part | partly resolved | O10/C10 widen the `Escalations` definition. Ownership and planned-part identity are open (PG-3). |
| G-2 two places for the escalation | partly resolved | O8 makes the row point to the entry with `escalated as <E id>`, so row and entry are linked. Agreement with the reviewer rubric's `escalated: <why>. Decides: maintainer` is open (PG-2). |
| G-3 replay passes at the parent | open | PG-6 |
| G-4 cases 2 and 3 interact | open | PG-13 |
| G-5 what the maintainer answers, and where | partly resolved | The Assumptions say a policy exemption is "made in the policy and not in this change", and E1 gives a `Held:` form ("the rows stand as recorded until the maintainer answers at the PR"). Where the answer is recorded and whether reordering is allowed are open (PG-8). |
| G-6 when the entry is written; no check | partly resolved | O11-O13 put the PR-body rule in `opening-a-change` and in all three files. Timing and the absence of a `check-body` check are open. |
| G-7 safe replay | open | PG-10, PG-12 |
| G-8 sub-feature numbering | open | PG-12 |
| G-9 file scope and "no behavior change" | resolved | The Policy section treats the change as agent-facing with no exemption, and O11 brings `opening-a-change` into scope. |

Resolved 1, partly resolved 4, open 4.
