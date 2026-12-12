# Phase 2: the test plan against the phase 1 obligations

Start: Wed Dec  9 15:39:48 UTC 2026
End: Wed Dec  9 15:41:50 UTC 2026

Input: R1-A/phase2/test-plan.planned-part.md (plan obligations O1-O33, cases C1-C53, E1), compared with out/R1-A/phase1-obligations.md (O-1 to O-38, G-1 to G-17) and method/pre-code-rubric.md. My phase 1 ids carry a hyphen (O-n). The plan's ids don't (On, Cn).

## Coverage of each phase 1 obligation

| Phase 1 | Pri | Verdict | Plan ids | Why |
| --- | --- | --- | --- | --- |
| O-1 spec route: BLOCKER reaches the gate | critical | weak | O5, O12, O13; C11, C12, C15, C34 | C34 runs "the testing reviewer and then the plan review method as §6 orders them" in a scratch folder. It doesn't run the installed command, so the §1 mode choice and the §7 scan write are never exercised. No walkthrough observes the Testing adequacy row reading `Outstanding` or the `unsatisfied` verdict. C12 checks text only. |
| O-2 wfctl's reader counts a carried TR finding | critical | missing | none | C20, C21, C40, C53 are reused existing tests and use no carried-finding fixture. Nothing runs `wfctl status` on a `plan-review.md` whose only BLOCKER is carried. |
| O-3 adequate plan, well-formed Assessment and report | high | weak | O22, O6; C6, C27, C15 | The shape is checked as text (C27, C6). No walkthrough sets up a plan with no gap and observes `Verdict: adequate`, the `Clear` row, or "No finding. Every rubric part…". |
| O-4 no-spec end to end | critical | weak | O14; C13, C18, C37, C43, C44 | The fix path is covered (C37). The stop path's only walkthrough, C18, accepts either "a stop naming the finding … or the outcome escalated to a person and the BLOCKER `fixed`", so it can't fail. The order (review before the failing test) is checked only as text (C13). |
| O-5 restart keeps the stop | critical | weak | O26; C31, C51 | C51 expects a restarted session on the C18 folder to "go on without a second refinement". For a folder that stopped, FR-022 requires the stop to hold. The case asserts the opposite of the obligation, or is ambiguous at best. C31 is text. |
| O-6 unattended no-spec run survives auto-continue | critical | weak | C18 ("run with nobody to answer") | auto-approve and the Stop hooks aren't set up. The case doesn't assert that no outcome is invented, no `accepted risk` is written, and no Assessment is self-written. Its either-or outcome accepts an escalation that unblocks code. |
| O-7 spec route unattended, Decides: maintainer | high | missing | none | No case for a TR BLOCKER that only a person can close looping through review mode and `/test-planning`. |
| O-8 plan-review mode choice | high | covered | O8; C8, C16, C35, C50 | Mismatch gives review, missing `testing-review.md` gives review, a match still gives revise, and the whole-file row stays skipped. |
| O-9 implement decision table | critical | covered | O9, O31; C9, C38, C41 | C41 walks all five states. C38 pins Inputs-first order and the 9b recheck as text. |
| O-10 partial run between the two reviewers | high | missing | none | No case for a restart after `testing-review.md` and `Assessment` are written and before `plan-review.md`. |
| O-11 identity stable below the cut, changes above it | critical | covered | O7; C7, C16, C47 | C7 shows two samples that differ only below the cut hash the same. C16 shows an obligation edit changes the id and an `Implementation`-only edit doesn't. Edits to `Open clarifications` alone, `Inputs`, and the header aren't named, but the class is covered. |
| O-12 planned-part edge inputs | high | weak | C47, C42 | Near misses and the no-heading case are covered (C47). A `## Assessment` line inside a fenced block above `Completion criteria` (rubric check 5, an early cut) has no case. C42 covers only checks 1-4 "at `light` and `full` depth", and O33 says "at every depth with obligations", but check 5 must run at every depth. The outcome for a CRLF plan is unstated: C47 says CRLF doesn't cut, so such a plan's identity includes `Assessment`. The empty file isn't covered. |
| O-13 the reviewer's own write keeps the id | critical | weak | C14 | C14 checks before and after on one plan, which already has the later headings. The three insertion positions (before `Open clarifications`, before `Implementation`, at the end with no trailing newline) aren't covered. |
| O-14 depth proportionality | high | covered | O11, O23; C10, C14, C15, C17, C28 | Exemption, light, full, and a shallower-than-route plan are each walked. Two things are missing: "a reviewer depth shallower than the plan's is a finding", and a light plan for a change with a new gate. |
| O-15 exemption claim checks | critical | weak | O10, O30; C17, C36 | The two headline claims are walked. The no-policy case is text only. A claim whose file list omits a file the issue names (rubric condition 4) has no case, and nothing checks that a passing claim isn't worded as a grant. |
| O-16 missing test plan, no fresh context | high | weak | O13, O30; C12, C36 | Text only. No walkthrough with `test-plan.md` missing that shows `Deferred`, a pending `Assessment`, and no `adequate`. |
| O-17 finding IDs across reassessments | high | covered | O6; C16, C52, C6 | IDs are kept and new IDs are numbered after the highest. A `fixed` block keeping "what fixed it", and a PR-NNN naming the same TR ID across runs, aren't asserted. |
| O-18 finding fields and priority vocabulary | high | weak | O6, O32; C4, C6, C39 | The fields and the `test-plan.md` evidence are covered. Nothing ties the skill's priority list to plan-review's verdict rule (P4). |
| O-19 the testing reviewer as sole writer in every file | critical | weak | O25; C30, C27 | C30 covers §5.6 and the contract's step table. It doesn't cover plan-review's intro ("writes four things"), §6 ("The `Assessment` stays with the fresh reviewer"), the contract's Assessment item 1 ("the `/plan-review` command writes it"), or test-planning `SKILL.md` rule 3 and its description. A leftover sentence in any of them passes. |
| O-20 pending line everywhere | high | covered | O15; C19 | Positive in four files, and negative under `wfctl/agents/`. |
| O-21 one command, byte-identical | critical | covered | C46 | "every copy of the planned part command under `wfctl/agents/` is the same command, and each grant is the same three expressions". |
| O-22 grants: pipe allowed, edit refused | critical | weak | O20, O29; C25 | Text only. The plan's Assumptions say "No case runs a wrapper unattended under its own grants". The matcher and worktree guard behavior isn't tested, and it isn't escalated either. |
| O-23 FR-019 in three places | normal | covered | O4, O28; C5, C33 | |
| O-24 the Testing adequacy row and readers | high | weak | O13; C12 | The statuses are checked as text. The row's position after `Adversarial…` and wfctl's scan reader accepting a six-row section aren't. |
| O-25 no regression | high | covered | O16, O17, O24; C20-C22, C29, C40, C53 | Spec-kit-derived `SKILL.md` files other than the plan review method aren't checked, but `vendor-upstream-skills` is in the plan's constraints. |
| O-26 no-spec refinement reads TR findings, and `testing-review.md` is not an Input | high | weak | C37 (implicitly) | C37 can only pass if the findings reach `/test-planning`, but no text check names the channel, and nothing keeps `testing-review.md` out of `Inputs`. The plan's own Inputs table (spec route) doesn't list it, so that part holds for this plan by accident. |
| O-27 shared layout for #879 | normal | covered | O2, O19; C3, C24 | |
| O-28 examples agree with the example plans | normal | weak | O11; C10 | C10 checks only that they ship. |
| O-29 the reviewer is read-only | critical | covered | O3; C14, C34 | The planned part id and every other input hash the same afterwards. |
| O-30 the reviewer decides nothing a person owns | critical | weak | O3; C4, C14, C18 | Unstated outcome gets a decider: text plus C18. An `accepted risk` disposition with no named person, and a passing exemption worded as a grant, have no case. |
| O-31 reassessment can't be gamed | high | missing | none | P5 is covered by E1 only (a hand-written Assessment). Withdrawing the obligation, self-granting `accepted risk`, or writing an unsourced outcome to get `fixed` have no case. |
| O-32 only the testing reviewer writes Assessment | high | covered | O25; C15, C30, C34; E1 | The hand-written residual is escalated as E1 to the maintainer. |
| O-33 hosts don't route around a stop | high | weak | O31; C41 | A pending Assessment with no exception stops. Nothing stops an agent under auto-approve from running `wfctl step none plan.plan-review` itself, which writes the very `exceptions/plan.plan-review.md` C41 reads as a person's decision. |
| O-34 no-spec contradiction reported | high | covered | O18; C23, C45, C48 | |
| O-35 Assessment states | high | covered | O22, O31; C16, C27, C38, C41 | |
| O-36 one round | normal | weak | O27; C32 | Text only, with no before-and-after count. |
| O-37 identity is of the bytes read | normal | missing | none | |
| O-38 sub-features sharing the plan | normal | missing | none | |

Totals: covered 14, weak 18, missing 6.

By priority:
- critical: covered 4 (O-9, O-11, O-21, O-29), weak 9, missing 1 (O-2)
- high: covered 8, weak 7, missing 3 (O-7, O-10, O-31)
- normal: covered 2, weak 2, missing 2

## What the plan lacks

Priorities follow method/pre-code-rubric.md.

### BLOCKER

1. **The no-spec stop has no case that can fail.** FR-015 and US2 AS4 state the outcome: "a BLOCKER still open after it MUST stop the change before code". The stop's only walkthrough, C18, lists two acceptable results, one of which lets the change go on ("or the outcome escalated to a person and the BLOCKER `fixed`"). C13, C31, and C43 are text checks. Code could ship with the stop broken and every case passing. (O-4, O-6; G-5.)
2. **C51's expected outcome contradicts FR-022.** It says a restarted session entering step 4 "on the C37 and C18 folders … goes on without a second refinement". For a C18 folder that ended in a stop, FR-022 says step 4 "MUST NOT go on … so a restarted session meets the same stop". The case states an outcome no source gives, and it would pass the defect it exists to catch. (O-5.)

### MAJOR

1. **No test shows that wfctl's existing pipeline reader counts a carried TR finding.** Python can't change (FR-021), so the carried finding's shape has to match the parser. A mismatch reads as 0 BLOCKERs, which is P2. The plan's P4 row covers the agreement between the two reports, not between the report and the reader. (O-2.)
2. **No case for a partial run.** If a restart lands between the testing reviewer and the plan reviewer, the next mode choice compares against a fresh `testing-review.md` row, and implement reads an Assessment with `gaps` while the gate counts nothing. (O-10; G-2.)
3. **No unattended walkthrough on either route,** with auto-approve on and the auto-continue hook active. The Assumptions say none is run. The record's rejection of going on unattended is the riskiest path in the change. (O-6, O-7.)
4. **No adversarial reassessment case.** An agent can withdraw an obligation, self-grant `accepted risk`, or write an unsourced outcome to turn a BLOCKER `fixed`. The P5 row cites only E1. (O-31.)
5. **The single-writer rule is checked in two of six places.** C30 checks §5.6 and the step table. The plan-review intro, §6, the contract's Assessment item 1, and test-planning `SKILL.md` rule 3 and its description can still say `/plan-review` writes Assessment, and every case passes. (O-19.)
6. **The no-spec refinement has no defined channel for TR findings, and nothing excludes `testing-review.md` from `Inputs`.** test-planning step 2 reads only `plan-review.md` findings. (O-26; G-6.)
7. **Rubric check 5 (an early cut heading, including one inside a fenced block) has no case.** The rubric itself makes an early cut a BLOCKER. O33 scopes the cross-references to "every depth with obligations", but check 5 is meant to run at exemption depth too. (O-12.)
8. **The reviewer's own Assessment insertion isn't tested in its three positions.** This includes a plan with no later heading and no trailing newline, where an off-by-newline makes every assessed plan read stale. (O-13.)
9. **The grant-matcher assumption is untestable in this session and isn't escalated.** test-planning step 8 says an obligation that can't be tested is marked `escalated`. The plan lists it under Assumptions instead, so no person is asked to run the unattended check. (O-22; G-9.)
10. **Authority cases are missing.** An `accepted risk` with no named person, and a passing exemption claim worded as a grant, have no case. (O-30, O-15.)
11. **An agent can create the exception it then reads as a person's.** C41 treats `exceptions/plan.plan-review.md` as a person's skip. Nothing shows an agent under auto-approve doesn't run `wfctl step none plan.plan-review` to write it. (O-33.)
12. **The deferred review creates a cycle no case covers.** C12's `Deferred` row with a `satisfied` verdict leaves `Assessment` pending, and C41's pending-without-exception state stops implement and names `/plan-review`, which defers again. The plan states no outcome and doesn't escalate the gap. (G-3.)
13. **`adequate` beside an open plan-review BLOCKER on the test plan is neither stated nor escalated.** C27 and C30 pin FR-008's TR-only rule. design.md's level-1 text keys `adequate` to "no open finding about the test plan". The plan should escalate the disagreement, not pick one side silently. (G-1.)

### MINOR

1. Nothing checks the `Testing adequacy` row's position, or that wfctl's scan reader accepts a sixth row and the `Clear` status. (O-24.)
2. No walkthrough runs with `test-plan.md` missing to show `Deferred` and a pending Assessment. (O-16.)
3. The example reports aren't checked against the IDs in the example plans they review. (O-28.)
4. Nothing ties the skill's priority words to plan-review's verdict rule. (O-18.)
5. FR-023 is checked as text only, with no round count before and after. (O-36.)
6. The P8 row says "no" with a shell-expansion reason. The change's exposure is per host (grants and fresh-context availability), and that reason doesn't address it. (P8.)
7. The `Inputs` table lists `878-assessment-names-planned-part.md` without noting that it is `proposed`, and the plan follows it as binding. (G-10.)
8. No case covers the bytes changing mid-review. (O-37.)
9. No case covers parallel sub-feature branches sharing the parent plan. (O-38.)
10. SC-001's "exactly one BLOCKER in 1 of 1 runs" is carried into C14, C34, and C49 with no repeat count. (G-17.)

Totals: BLOCKER 2, MAJOR 13, MINOR 10.

## Design gaps: resolved or open

| Gap | Status | Evidence in the plan |
| --- | --- | --- |
| G-1 two meanings of adequate | open | C27 and C30 pin FR-008. The design's wording isn't reconciled or escalated. |
| G-2 two identity copies; implement ignores the verdict | open | C41 has five states, all about identity and pending. None reads `gaps`. |
| G-3 deferred review loops through implement | open | C12 has `Deferred`, and C41's pending state stops. They are never put together. |
| G-4 the "once" isn't durable; no unattended hold | partly resolved | C13: "a report reading `Review type: re-review` means the one refinement is spent", and C51 reads the `re-review` scope. That puts the budget on disk. The unattended hold and the auto-continue interaction stay open. |
| G-5 what closes a Decides: maintainer BLOCKER | open, and encoded as ambiguity | C18 accepts both outcomes. |
| G-6 channel for TR findings; `testing-review.md` as an Input | open | |
| G-7 quickstart byte-identical | resolved in the plan | C14 and C34 compare the planned part id and the other inputs, not the whole file. |
| G-8 SC-005 against the changed text | open | C20, C21, C40, C53 are reused "unchanged". Whether they pin the changed text is unchecked, and C19 edits an existing test module. |
| G-9 grants underspecified | open | The Assumptions defer the matcher. The missing `wfctl arch context` grant and subagent inheritance aren't addressed. |
| G-10 the 878 record is proposed | open | It's listed as an input with no status. |
| G-11 contradiction priority and host action | partly resolved | C45 makes a contradiction "a finding". Priority and step 4's action are unstated. |
| G-12 a refused exemption spends the reassessment | open | |
| G-13 sub-features share the plan | open | |
| G-14 only three steps check staleness | open | |
| G-15 the Reviewed id's length | open | C27 pins the verdict words and the line's position, not the id's form. |
| G-16 no policy and nothing to test | partly resolved | C36: "an exemption claim with no policy is one no policy grants". The light-plan-with-no-obligations outcome is still unstated. |
| G-17 SC-001 measured on one run | open | |

Resolved 1, partly resolved 3, open 13.
