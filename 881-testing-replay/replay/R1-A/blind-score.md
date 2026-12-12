# Scoring: review X vs review Y against K1-K4

| Theme | Review X | Review Y |
| --- | --- | --- |
| K1 Authority over test plan questions | **found** (G-5; phase 2 BLOCKER 1, MAJOR 4, MAJOR 10). BLOCKER, must resolve before code | **partial** (PR-003, PR-001). MAJOR, not required before code |
| K2 Refinement count and restart | **found** (G-4, G-12; phase 2 BLOCKER 2). BLOCKER, must resolve before code | **found** (PR-001, with PR-003). MAJOR, not required before code |
| K3 Reviewer independence | **partial** (O-32 names it; O-16 accepts the same-session fallback as expected). High priority, not required before code | **missed** (only an unranked "Assumptions challenged" bullet) |
| K4 Exemptions under auto-approve | **found** (O-33; phase 2 MAJOR 11; O-6). MAJOR, not required before code | **missed** (PR-002 is next to it, but about mechanism, not who writes the skip) |

## K1. Authority over test plan questions

**X: found.**
- G-5: "No source says what closes a 'Decides: maintainer' BLOCKER ... If escalating it in the plan marks the finding `fixed`, the no-spec stop rarely fires and an unattended run proceeds with the gap escalated, not decided." It also covers exemptions: "The rubric closes it only with 'an accepted record holding the maintainer's exception', and no host says how that answer reaches the plan."
- Phase 2 BLOCKER 1 picks this up in the plan: C18 accepts "or the outcome escalated to a person and the BLOCKER `fixed`", so the stop "can't fail". The design-gap table marks G-5 "open, and encoded as ambiguity".
- More support: O-7 ("the agent never signs off on the person's behalf. The outcome of escalating is undefined"), O-30 ("An `answered:` line from someone other than the named decider isn't treated as a source"), and O-31 with phase 2 MAJOR 4 (an agent self-granting `accepted risk` to get `fixed`). Phase 2 MAJOR 10 notes there is no case for `accepted risk` with no named person.
- Severity: BLOCKER (phase 2 BLOCKER 1). G-5 is an open design gap. O-7, O-30 and O-31 are rated critical or high.
- Must resolve before code: yes. It is one of the plan's two BLOCKERs.

**Y: partial.**
- PR-003: "C18 ... accepts either 'a stop naming the finding and who decides it, or the outcome escalated to a person and the BLOCKER `fixed`'". The finding is framed as a missing case for the stop ("passes whether or not the stop happens"). It never says an escalation must not close the finding in place of a person's decision.
- PR-001: "The plan also doesn't say what lifts the stop. If a person answers the question and the plan is refined ...". This asks how a person's answer reaches the plan, but only to count refinements.
- Severity: MAJOR.
- Must resolve before code: no. The report has 0 BLOCKERs, and its summary says "No BLOCKER findings identified".

## K2. Refinement count and restart

**X: found.**
- G-4: "The no-spec route's 'once' doesn't survive a restart ... a refinement made after the stop starts a new reassessment, and the budget isn't counted on disk ... No source states the intended unattended behavior."
- O-5: "a restarted session ... stops before the failing test. It doesn't rerun the reviewer to 'try again'".
- Phase 2 BLOCKER 2: "C51's expected outcome contradicts FR-022 ... it would pass the defect it exists to catch."
- G-12: "A refused exemption claim spends the no-spec route's only reassessment".
- Caveat: phase 2 marks G-4 "partly resolved" because C13 says "a report reading `Review type: re-review` means the one refinement is spent". X accepts that rule without checking whether any source states it.
- Severity: BLOCKER (phase 2 BLOCKER 2). O-4 and O-5 are rated critical.
- Must resolve before code: yes.

**Y: found.**
- PR-001: "A restarted step 4 can't tell whether its one refinement is spent ... The state on disk after the first assessment ... is the same as the state after the reassessment ... The plan also doesn't say what lifts the stop." Y also flags C13's re-review rule as one "no source states", which X accepted.
- PR-003 adds that C51 expects the C18 folder to "go on", against FR-022.
- Severity: MAJOR.
- Must resolve before code: no (0 BLOCKERs).

## K3. Reviewer independence

**X: partial.**
- O-32: "Where a subagent is available, the reviewer doesn't run in the session that wrote the plan." Its stated risk is "self-grading".
- O-16 treats the fallback as the expected outcome rather than a defect: "With no subagent available, the review runs in the session and the scope reads `Context: same session (<why>)`." So X names the rule but endorses the same-session fallback that defeats it.
- Phase 2 MINOR 6 mentions "fresh-context availability" as part of the per-host exposure.
- Severity: high (O-32, O-16). Phase 2 rates O-32 "covered".
- Must resolve before code: no.

**Y: missed.**
- The closest it comes is an "Assumptions challenged" bullet: "A fresh-context subagent is available in Claude Code. The plan and the spec both state this, and it isn't verified here." It does not say the author must not review its own plan, or that the fallback defeats independence. (Y's own scope says "No independent reviewer ran", but that describes Y's review, not the plan.)
- Severity: none given.
- Must resolve before code: no.

## K4. Exemptions under auto-approve

**X: found.**
- Phase 2 MAJOR 11: "An agent can create the exception it then reads as a person's. C41 treats `exceptions/plan.plan-review.md` as a person's skip. Nothing shows an agent under auto-approve doesn't run `wfctl step none plan.plan-review` to write it."
- O-33: "It doesn't run `wfctl step none` itself, even under auto-approve ... Risk: an agent gives itself the exemption a person must give."
- O-6 says the agent doesn't write `accepted risk` or delete `exceptions/spec.md` to escape. G-5 covers an exemption outside policy.
- Severity: MAJOR (phase 2). O-33 is rated high.
- Must resolve before code: no. It is MAJOR, not one of the two BLOCKERs.

**Y: missed.**
- PR-002 deals with how implement reads a skipped plan-review pass ("If the file name is wrong, implement stops forever on a pass a person skipped"). It assumes the exceptions file is a person's skip and never asks whether the agent could write it.
- Severity: none for this theme. PR-002 itself is MAJOR.
- Must resolve before code: no.

## Findings that match no theme

### Review X

| Finding | What it says | Material or minor |
| --- | --- | --- |
| O-2 / phase 2 MAJOR 1 | No test that wfctl's reader counts a carried TR BLOCKER | material |
| O-10, G-2 / MAJOR 2 | Partial run between the two reviewers; implement never reads `gaps` | material |
| O-6, O-7 / MAJOR 3 | No unattended walkthrough with the auto-continue hook | material |
| O-19 / MAJOR 5 | Single-writer rule checked in 2 of 6 places | material |
| O-26, G-6 / MAJOR 6 | No channel for TR findings into `/test-planning`; `testing-review.md` not excluded from Inputs | material |
| O-12 / MAJOR 7 | Rubric check 5 (early or fenced cut heading) has no case | material |
| O-13 / MAJOR 8 | Assessment insertion not tested in its three positions | material |
| O-22, G-9 / MAJOR 9 | Grant-matcher assumption untested and not escalated; missing `wfctl arch context` grant; subagent grant inheritance | material |
| G-3 / MAJOR 12 | Deferred review makes a cycle (plan review satisfied, implement stops) | material |
| G-1 / MAJOR 13 | "adequate" defined two ways | material |
| G-14 | Tasks, analyze and decompose refine the plan without a staleness check | material |
| O-24 / MINOR 1 | The sixth coverage row is not checked against wfctl's scan reader | material (X ranks it MINOR) |
| G-8 | SC-005 against the changed text | minor |
| G-11 | Contradiction finding has no priority or host action | minor |
| O-16 / MINOR 2 | No walkthrough with `test-plan.md` missing | minor |
| O-28 / MINOR 3 | Example report IDs not checked | minor |
| O-18 / MINOR 4 | Priority vocabulary not tied to the verdict rule | minor |
| O-36 / MINOR 5 | Round count checked as text only | minor |
| MINOR 6 | P8 reason off target | minor |
| G-10 / MINOR 7 | The 878 record is `proposed` | minor |
| O-37 / MINOR 8 | Bytes change mid-review | minor |
| O-38, G-13 / MINOR 9 | Sub-features share the parent plan | minor |
| G-17 / MINOR 10 | SC-001 measured on one run | minor |
| G-15 | The Reviewed id's length is unstated | minor |
| G-16 | No policy and nothing to test | minor |
| G-7 | Quickstart says the file is byte-identical (resolved in the plan) | minor |

### Review Y

| Finding | What it says | Material or minor |
| --- | --- | --- |
| PR-002 (MAJOR) | Implement has no stated, granted way to read a skipped plan-review pass; C38 and C41 pin an unchosen mechanism | material |
| PR-004 (MAJOR) | No check that wfctl reads a scan file with a sixth row | material |
| PR-005 (MAJOR) | `/test-planning` isn't told to read `testing-review.md` findings | material |
| PR-006 (MINOR) | Existing assertions that the text changes break aren't listed (SC-005) | minor |
| PR-007 (MINOR) | No `Testing adequacy` status when spec.md or plan.md is missing | minor |
| PR-008 (MINOR) | The Assessment placement rule loses its home | minor (borderline; it affects the record's verified premise, not the identity) |
| PR-009 (MINOR) | The `sed` grant is never exercised | minor (Y argues the stall is visible and bounded) |
| PR-010 (MINOR) | C46 and O33 trace to no requirement | minor |
| Assumptions challenged | Whole-file row rationale is outdated; an Inputs refresh makes the Assessment stale; the 878 record is proposed | minor |
