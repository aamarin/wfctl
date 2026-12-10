# Evaluation scan for #873

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. It evaluates the four method changes #1088's correction-cycle retrospective proposed (M1 - M4) and one independent reviewer per review group in place of the current panels, and it ends in the smallest reversible pilot that would test them. The coverage rows below were written before any evidence was read, and committed in `1908ab27`.

Nothing here changes a skill, a command, a gate, a review cap, freshness enforcement, or an approval rule. The pilot below needs none of those changes to run. Each change it might lead to is listed with its owner, and gets filed as its own issue only once the pilot's results support it.

## Session 2026-12-10

- Verdict: satisfied
- Scope: #1088's first retrospective (`1088-evaluation.md` on `main`) and its correction-cycle retrospective on branch `1088-correction-cycle-retro` at `c2c7a0cc`, which covers PR #1146 (R2-A) and the worktree guard case behind #1128 (R2-B). The scans for #1062, #1040, #1079, #881, and #1042 on `main`. The skills `fanning-out-code-review`, `code-review`, `receiving-code-review`, `reviewing-security`, `test-planning`, and `testing-review`, and wfctl's review range and round cap, all at `e1d965a7`. This repository's `review` key in `wfctl.json`, and the accepted records about review rounds, sign-off, freshness, and testing policy.
- Ran against: the R2-A and R2-B ledgers in the state repository under `wfctl/1088-correction-cycle-retro/retrospective/`, counted by severity and by how many reviewers reported each finding. The figures in finding 6 are from those ledgers as the reviewers reported them, not from validated defects.
- Detail: this branch ran no pipeline step, so everything the evaluation establishes is in this file.

The verdict is `satisfied` because every row has an answer, and the evaluation ends in a pilot the maintainer can accept or reject as written. The pilot answers the questions the evidence leaves open. The evaluation doesn't settle them.

The maintainer closed out #1088's current retrospective on 2026-12-10 ([comment](https://github.com/aamarin/wfctl/issues/1088#issuecomment-7598140339)): its findings are sufficient for #873, no further review panel runs for it, and its remaining acceptance criteria are deferred rather than satisfied.

### Coverage

| Row | What is checked | Status |
| --- | --- | --- |
| A | #1088's two retrospectives are read as inputs, and their stated limits are carried here as limitations rather than resolved | Resolved (finding 1) |
| B | M1, testing both directions of a rule a fix changes, against current skills and evidence | Resolved: piloted (finding 2) |
| C | M2, reassessing the approach after a second correction of the same rule | Resolved: piloted (finding 3) |
| D | M3, recording what a fix leaves out | Resolved: piloted (finding 4) |
| E | M4, checking every item of an obligation that lists several | Resolved: piloted (finding 5) |
| F | One independent Sonnet reviewer per group against the current panels, with the panel-size effect separated from the model effect where the evidence allows | Resolved: the evidence doesn't support replacing panels now, so the pilot runs it in parallel with the panels and never in their place (finding 6) |
| G | The issue's other two candidates, cumulative verification against the original objective and verification chosen by failure mechanism, are mapped to B - F or deferred with a reason | Deferred: both are outside the pilot, for the reasons in finding 7 |
| H | Where the stopping rule agrees with, or departs from, the maintainer's preference to stop per-round patching and reassess the branch | Resolved (finding 8) |
| I | A pilot proposal with its scope, comparison, evidence requirements, budget, and how it is reversed | Resolved (finding 9) |
| J | Every skill, configuration, or enforcement change the pilot needs is filed as its own issue, and none is made on this branch | Clear: the pilot needs none. The changes it could lead to are listed in finding 9, and each is filed only once its results support it |
| K | No change to review caps, freshness enforcement, approval authority, or private evidence exposure | Clear: this branch adds one scan file and a release note. The ledger figures are counts, and no private evidence is quoted |

### Findings

#### 1. #1088's evidence is sufficient to propose a pilot, but not to set policy

#1088 sampled 17 findings in its first cycle and 12 in its second, and an independent challenger read every material attribution. That is enough to name the mechanisms behind repeated corrections, and it is not enough to estimate a rate. The limits #1088 states stay limits here:

1. The second cycle samples 6 findings per case. It supports examples and mechanisms, not rates.
2. Both raters ran on the same model, and no one checked a ledger's deduplication independently.
3. Noncompliance stays unknown, since the attribution agents mostly didn't search session transcripts.
4. The reviewer ledgers don't record which model ran in each reviewer slot.
5. R2-A was frozen while its PR was open, and the first cycle's open items still stand: the rubric questions in finding 3, the recommendation in finding 8, and #1030's unprocessed runs.

We didn't extend the sample. The maintainer judged that another panel would cost tokens without changing the direction, and the pilot below collects the missing evidence prospectively instead.

#### 2. M1, testing both directions of a changed rule, is cheap and goes in the pilot

All 4 defects that a fix introduced in #1088's sample came from fixes that changed what a reader or guard accepts. Their tests covered the case the finding named and missed the case the fix broke. For example, `854aa59f` added tests showing that quoted text stays visible, and none showing that hidden text stays hidden.

`receiving-code-review` already asks the agent to test each fix and check for regressions. That instruction is generic, and nothing in it says that a rule that now accepts more input needs a test that it still rejects what it should. M1 makes that one step explicit. It costs one extra test per fix that changes an accept or reject rule, and a deterministic test run checks it. That's why it goes in the pilot without an independent review step of its own.

#### 3. M2, reassessing after a second correction of one rule, goes in the pilot

Both of #1088's second-cycle cases ended by replacing or removing the approach. R2-A replaced its hand-written Markdown reader with `markdown-it-py` after code run 8, and R2-B removed its guard changes. Patching one instance at a time didn't converge in either case. New findings kept arriving at about half the first run's rate through R2-A's 12th code run, and #622's family of text-matching findings ran 12 times.

The skills cap the rounds but have no rule for a mechanism that keeps recurring. `reviewing-security` warns about a finding repeated every round, and #1040 proposes "reconsider the approach, not the instance" for plan review only. A count of corrections to one rule is something an agent can observe without new authority, so M2 uses it as the trigger: after a second correction to the same rule, the agent stops patching and writes a short reassessment of the approach before the next fix. The reassessment decides whether to continue, redesign, or escalate. It never accepts the risk on its own.

#### 4. M3, recording what a fix leaves out, goes in the pilot

In two of #1088's sampled findings, a reviewer had named the missing forms before the fix, the fix handled only some of them, and nothing recorded the rest as open. The next round found them again. M3 asks each fix commit to name the forms or items it didn't address, as open findings in the review ledger. This costs a line per partial fix, and it gives M2 its count, since a recorded leftover is the next correction to the same rule.

#### 5. M4, checking every item of an obligation, goes in the pilot through `testing-review`

C-073's test couldn't fail for the items the change missed. That is one case in #1088's sample. #881 found the same pattern more often: most of its weak obligations had a test checking one sentence in one file while the rule had to hold in 4 or 5 places. M4 asks `testing-review` to check that a test covers each item of an obligation that lists several. In repositories that declare a testing group, the existing `testing-review` run applies it, so the pilot adds no review run.

#### 6. One reviewer per group missed about a third to a half of what the panel found

The two ledgers let us measure what one reviewer would have reported alone. Each count below is distinct findings above a nit, across all of a case's runs:

| Case and group | Reviewers | Findings | Reported by one reviewer only | Best single reviewer | BLOCKER or High reported by one reviewer only |
| --- | --- | --- | --- | --- | --- |
| R2-A code | 3 | 49 | 34 | 28 of 49 | 0 of 2 |
| R2-A security | 3 | 19 | 10 | 14 of 19 | 0 of 1 |
| R2-B code | 4 | 20 | 10 | 14 of 20 | 4 of 8 |
| R2-B security | 4 | 28 | 15 | 16 of 28 | 2 of 7 |

The best single reviewer found 57% - 74% of the panel's findings. In R2-B, 4 of the 8 code BLOCKERs were reported by one reviewer only when they first appeared, and the best code reviewer found 6 of the 8.

Three gaps keep this from being a verdict on single reviewers:

1. These are findings as reviewers reported them. Nobody validated which of the findings one reviewer reported are real defects.
2. A finding one reviewer missed in one round can appear in a later round. With a single reviewer, the review takes more rounds, and the ledgers can't show how many.
3. The ledgers don't record which model ran in each slot, and there is no data on Sonnet as a reviewer. As a result, the model effect can't be separated from the panel-size effect.

The evidence doesn't support replacing panels now. The 4-reviewer panels in R2-B do show diminishing returns, since the third and fourth slots each reported 3 findings that no other reviewer did, against 10 - 18 for the first two, counting nits. That's why the pilot runs one Sonnet reviewer in parallel with the existing panel and scores it against the panel, rather than using it in place of the panel.

#### 7. Cumulative verification and technique selection wait for other work

Cumulative verification judges the whole branch against the original objective, rather than only the commits since the last run. #1088 found that review scope doesn't explain the sampled repeats: R2-A reviewed every commit since the base on each run and still saw fix-introduced defects, and R2-B reviewed one commit per run. Nothing recorded shows that a cumulative pass catches what incremental runs miss. M2's reassessment is already a cumulative look at one rule, so the pilot tests that narrower form first. A standalone cumulative pass would be an added review group, and it can't replace incremental coverage without amending `review-covers-unreviewed-commits`.

Choosing a verification technique by failure mechanism and risk needs the shared risk assessment #873's comment of 2026-12-07 asks for, across planning, testing, and code review. Writing a scale here would create a separate one in a single skill, which that comment rules out. M1 and M4 are two specific cases of it, and the pilot covers both.

#### 8. M2 agrees with the maintainer's stopping preference, with two departures

The maintainer prefers to stop per-round patching when the same area keeps producing findings, and to reassess the whole branch against the issue's goal. M2 agrees on the action: stop patching, and reconsider the approach. It departs in two places:

1. **The trigger is one rule, not one area.** "The same area keeps producing findings" leaves it to judgment when to stop. A second correction to the same rule is countable, so an unattended agent can apply it, and two runs can't disagree on whether it fired.
2. **The reassessment covers the rule's approach first, and the whole branch only when the approach changes the branch's design.** Most repeats in #1088's sample were in one reader or one guard rule, and reassessing the whole branch for each would cost a review of everything.

Neither form lets the round cap accept material risk. A BLOCKER or security finding is still fixed or taken to the maintainer, as `agent-signs-off-at-round-cap` already requires.

#### 9. Pilot proposal

The pilot tests M1 - M4 and a parallel Sonnet reviewer on the next wfctl branches that run code or security review, and it changes no skill, configuration, gate, or record.

**Scope.** 4 - 6 wfctl branches that opt in through #1062's label and measurement convention, starting after the maintainer accepts this proposal on #873. A branch joins at its next review step and leaves when its PR merges.

**What a participating branch does.**

1. Its handoff points at a pilot convention file, `873-convention.md`, committed beside this scan when the pilot starts. The file carries the M1 - M4 instructions word for word, so every branch runs the same version, and the commit that adds it marks the pilot's start.
2. After each completed security or code run, the agent dispatches one Sonnet reviewer with the same skill, scope, and head as the panel. Its report goes in the branch's pilot note, not the run's reports folder, so wfctl doesn't count it and no gate sees it.
3. The pilot note records, for each run, the model in each panel slot, each fix that changed an accept or reject rule and the tests it added in both directions, each M2 trigger and its outcome, and each M3 leftover.

**Comparison.**

1. For the Sonnet reviewer, the coordinator validates the union of panel and Sonnet findings above a nit at each run, then scores two numbers against it: the Sonnet reviewer's recall, and the best single panel reviewer's recall from the same run. The first against the second shows the model effect at equal size, and the second against the full panel shows the panel-size effect.
2. For M1 - M4, the cohort is compared with R2-A, R2-B, and #1062's notes on fix-introduced findings per fix commit, rounds to a completed run, and repeats of the same rule. The cohort is too small for rates, so the comparison reports counts with denominators and names each case.

**Decision thresholds, set before the pilot runs.**

1. One Sonnet reviewer per group becomes a candidate default only if it found every validated BLOCKER or High finding and at least 70% of the validated findings above a nit, across at least 3 branches and 10 runs. Otherwise the panels stay, and the result says by how much the Sonnet reviewer fell short.
2. Each of M1 - M4 is proposed for adoption if the cohort shows no fix-introduced defect of the kind it targets, or fewer than the baseline per fix commit. A method that never triggers in the cohort is reported as untested, not as passing.

**Budget.** The Sonnet reviewer adds one reviewer per group per completed run. #1088's dry run recorded 90k - 122k tokens per reviewer by the reviewer's own count, so at most 2 groups, 4 rounds, and 6 branches is 48 reviews and about 6M tokens on Sonnet. Scoring uses `1062-measure.py` and one coordinating session per branch, with no new script. The pilot stops at 6 branches or 6M Sonnet tokens, whichever comes first, and the maintainer approves any extension.

**Evidence requirements.** The model in every panel slot, the validation status of each finding the comparison scores, tokens by model and role from `1062-measure.py`, and each M2 trigger with its outcome. A branch whose note lacks the slot models doesn't count toward the Sonnet threshold.

**Reversal.** Handoffs stop pointing at `873-convention.md`. No skill, configuration, gate, or record changed, so nothing else is undone, and the panels and their freshness rules ran unchanged throughout.

**What the pilot could lead to, each filed as its own issue only once the results support it.**

1. M1 and M3 in `receiving-code-review`, and M2's instruction there with its trigger.
2. M4 in `testing-review`.
3. One Sonnet reviewer per group with escalation by risk. That needs a configuration change to `review.groups` on the trunk, and a code change if wfctl is to choose the count by risk.
4. An amendment to `agent-signs-off-at-round-cap` stating that the cap doesn't authorize accepting material risk when M2 has fired and the reassessment is unresolved.

The pilot starts once the maintainer accepts this proposal on #873. Until then, review, freshness, and approval run as they do today.
