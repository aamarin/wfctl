# Evaluation scan for #881

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. #881 asks whether the extra cost of planning tests up front buys better results than the review wfctl ran before #878. This round answers that for one past change, #1030, by running both methods today on the same frozen inputs with the same model and scoring both against the same key.

Nothing here changes a skill, a command, a review group, or a gate. The result describes one past change. It doesn't show that the methodology will do better on the next one.

## Session 2026-12-09

- Verdict: inconclusive
- Scope: case R1-A (PR #1030, issue #878) from [#1088's frozen inventory](https://github.com/aamarin/wfctl/issues/1088). R1-B (PR #1048), R1-C (PR #991), and the PFMS cases are out of this round.
- Ran against: R1-A's spec folder at `specs-trunk` `e9ca275e`, its base `52631a4f`, and the head its first code review read, `d2e233bb`. The plan-first method came from the skills installed from this branch at `02b536ee` (wfctl 0.31.0). The current method is the `plan-review` skill and command at `52631a4f`, before #878 changed them.
- Detail: the inputs, both methods' reports, the old method's files, and the grader's scores are in this branch's spec folder under `replay/R1-A/`, stored on `specs-trunk`.

The verdict is `inconclusive` because #1088 hasn't published its defect classifications, so the scoring uses the four material themes from the [#1030 case study](https://github.com/aamarin/wfctl/issues/1062#issuecomment-7528129153) as an interim key. Against that key, the plan-first method found 3 of the 4 themes and part of the fourth, and rated 2 of them as blocking. The current method found 1 and part of another, and rated none as blocking. The plan-first method used at most 1.5 times the current method's tokens, and 1.7 times its time before code. Either run is a small fraction of what #1030's review panels spent.

### Coverage

| Row | What is checked | Status |
| --- | --- | --- |
| A | The replay changes no installed skill and enables no review group | Resolved: the skills were reinstalled at the maintainer's request at 15:24Z, before any evaluator ran. The current method ran from copies of its files, not from an install |
| B | Case ids, frozen revisions, and defect identities come from #1088 | Resolved for the case and revisions. Outstanding for the defect identities, which #1088 hasn't published |
| C | Evaluators are blinded to the known findings | Resolved for R1-A, with the limits in finding 4 |
| D | One focused case from each repository where authorized evidence exists | Resolved for wfctl. Outstanding for PFMS, which needs the maintainer's authorization |
| E | One small ordinary case for proportionality | Outstanding: R1-C's test plan carried findings from its code review, so it has to be rerun (finding 5) |
| F | The current pre-code review against scenarios derived from the objectives, risks, and design before reading the test plan, including missing requirements and interactions | Resolved for R1-A against the interim key (findings 1 and 2) |
| G | Post-code adequacy against the same obligations, including weak assertions and fault evidence | Resolved as analysis for the plan-first method only. No fault was replayed (finding 2) |
| H | Material defects found, missed, and unsupported, with the stage that found each | Outstanding: found and missed are scored against the interim key, and unsupported findings wait on #1088's classifications |
| I | Reviewer effort and actual resource use | Resolved for both methods (finding 3) |
| J | Historical results kept apart from claims about future changes | Resolved (finding 6) |
| K | Limits, and what the original acceptance criteria still need | Resolved (findings 4 and 7) |
| L | Coordination with #1088, #1079, #1038, and #873 | Outstanding: #1088's inventory is used, #1079 hasn't posted its model, the cost figures go to #1038, and nothing has been exchanged with #873 on the budget |

### Findings

#### 1. The plan-first method found more of the themes, and rated the two it found in full as blocking

Each method ran once, as a Claude Opus 5.5 subagent with a fresh context, on the same inputs: the approved spec, design, plan, research, data model, contracts, the two accepted records, the testing policy, the pre-change copies of the files #878 edits, and the test plan's planned part.

The two methods differ in what they read first:

1. **Current method.** The plan review at `52631a4f` reads everything at once and reviews the plan and test plan against the spec.
2. **Plan-first method.** The evaluator first derives what the change has to show from the design, without the test plan. Only after writing that list does it read the test plan and report what the plan misses.

A third subagent scored both reports against the key. It saw them as review X and review Y, and wasn't told which method wrote which.

| Theme in #1030's review | Findings it took in #1030 | Current method | Plan-first method |
| --- | --- | --- | --- |
| 1. Who may answer a test plan question that needs a person, and how the answer reaches the plan | 20, in runs 12 - 21 | Partial, MAJOR (PR-001, PR-003) | Found, BLOCKER (G-5, phase 2 BLOCKER 1) |
| 2. How many refinements a plan gets on the no-spec route, and how a restarted session counts them | 16, over 14 runs | Found, MAJOR (PR-001, PR-003) | Found, BLOCKER (G-4, G-12, phase 2 BLOCKER 2) |
| 3. Keeping the plan's author from reviewing their own plan | 12, in runs 12 - 18, including 3 of the 7 BLOCKERs | Missed | Partial, high (O-32 asks for a fresh context, and O-16 accepts the same-session fallback) |
| 4. An agent writing its own exemption under auto-approve | 5, in runs 21 and 22 | Missed | Found, MAJOR (O-33, phase 2 MAJOR 11) |

The current method's report had 0 BLOCKERs, 5 MAJORs, and 5 MINORs. A MAJOR doesn't stop a plan from being broken into tasks, so none of its findings would have stopped #878 before code. The plan-first method rated themes 1 and 2 as BLOCKERs, which stop the change until the plan is fixed.

Outside the key, the grader judged 12 of the plan-first method's other findings and 3 of the current method's as material, meaning they would change behavior or let a defect through. Whether each one is real waits on #1088's classifications.

The scan at `e6f6ba16` scored themes 3 and 4 as missed by the plan-first method. The blind grader scored theme 3 as partial and theme 4 as found. For theme 4, O-33 and phase 2's MAJOR 11 say an agent under auto-approve can run `wfctl step none plan.plan-review` and write the exception it then reads as a person's decision.

#### 2. Neither method caught theme 3 in full, because the spec contradicts the design

The approved spec's Edge Cases allow the reviewer to run in the same session when the host can't start a fresh-context reviewer, and FR-010 and FR-014 ask for a fresh context only "where the host allows one". The design and the accepted record `pre-code-testing-review` both say the testing reviewer runs in a fresh context, with no fallback. The plan-first method took the spec's fallback as intended behavior (O-16). The current method reviews the plan against the spec and didn't question it either.

This means neither method checks the spec against the design and the accepted records, and that contradiction is where theme 3 came from. Planning up front from the spec inherits the spec's mistakes.

After code, at the first review head, the plan-first method judged 5 of its 38 obligations `verified`, 23 `weak`, and 10 `unresolved`. Most weak ones are the same pattern: a test checks one sentence in one file while the rule has to hold in four or five. The current method has no after-code step, so it has no figure to compare. No fault was replayed, so these are analysis and not evidence.

#### 3. The plan-first method used at most 1.5 times the current method's tokens

| Run | Tokens | Tool calls | Time | Source |
| --- | --- | --- | --- | --- |
| Current method | 168,247 | 86 | 4.8 min | [tool] the harness's subagent usage, in `replay/R1-A/usage.md` |
| Plan-first, before code (derive, then review the test plan) | not reported separately | not reported separately | 8.3 min | [tool] the reports' start and end lines |
| Plan-first, all three phases | 250,326 | 115 | 13.3 min (12.9 min by the reports' start and end lines) | [tool] the harness's subagent usage, in `replay/R1-A/usage.md` |
| Blind grader | 82,332 | 15 | 1.0 min | [tool] the harness's subagent usage, in `replay/R1-A/usage.md` |

The harness reports one figure for the whole plan-first run, so its before-code share is somewhere under 250,326 tokens, and 1.5 times is an upper bound. By time, the plan-first method took 1.7 times as long before code and 2.8 times as long overall. Against that, #1030's security and code review panels spent 1.95M output tokens across 141 reviewer agents, according to the case study. The two figures aren't the same unit, since the harness counts all tokens and the case study counts output only. Even so, either method's run is a small fraction of what the late review rounds cost, so the question is which method stops the change before code. #1038 is where this measurement belongs.

#### 4. Limits on the comparison

1. **One run per method.** The same model can rate the same theme differently on another run. #878's own plan review at the time rated theme 2 MINOR, where today's run of the same method rated it MAJOR.
2. **The method postdates the case.** The plan-first rubric comes from the install at `02b536ee`, and #1030 wrote parts of it. For example, its rule that an agent-accepted record doesn't close an exemption finding came out of #1030's review, which may help it on theme 4.
3. **Every input is the stored copy.** The spec folder has one commit on `specs-trunk`, made during implementation, so no earlier copy exists. The spec and plan already carry the fixes from #878's own plan review (PR-001 to PR-011), and the test plan carries the fixes from its testing review, including C44's fresh context and the rewritten C18. Both methods read the same copies, so the comparison between them holds. But both reviewed a plan already revised against findings like theme 1's and theme 3's, and the current method re-reviewed a plan fixed against its own earlier findings.
4. **The case is named in the inputs.** An evaluator could have looked the change up. Each was told to read only its input folder, and that was an instruction, not a sandbox.
5. **The key is a theme list.** #1088's defect identities may split or merge these themes.

#### 5. R1-C is dropped from this round

R1-C's stored test plan names "code panel run 001" and "run 002" as the source of obligations O8 to O13. Its stored no-spec reason was also revised after review. Both evaluator inputs therefore carried findings from the code review they were meant to predict, so no result from R1-C counts as blinded evidence. The test plan is in R1-C's spec folder on `specs-trunk` at `054f75d2`. The three R1-C reports stay under `replay/R1-C/` as a record of the run, and none of their results count. The staging was mine. R1-C has to be rerun with those rows removed before it can measure proportionality.

#### 6. What the replay does and doesn't show

The replay shows that, for #1030, the plan-first method raised more of the themes that drove the late review rounds, and rated two of them high enough to stop the change before code. The current method raised fewer and stopped nothing. To do so, the plan-first method used at most 1.5 times the tokens and 1.7 times the time before code.

It doesn't show that the methodology will shorten the next change's review. One case ran once per method, and the scoring key is interim. A claim about future changes needs a prospective run under #1062's pilot, with the gap rated before code and the review rounds counted after.

#### 7. What the acceptance criteria still need

1. Score both methods against #1088's defect classifications once they're published, and count the findings with no support.
2. Run each method more than once on R1-A to see how much the ratings vary.
3. Rerun R1-C with the review-sourced rows removed, for the proportionality case.
4. Run R1-B (#1048), which tests isolated mutation.
5. Decide whether the PFMS cases are authorized for this pilot. That's the maintainer's decision.
6. Replay at least one weak assertion as a real mutation in an isolated worktree, as #880 designed, so a fault claim becomes evidence.

### Follow-ups

Rows B, E, H, and L stay open until #1088 publishes its classifications and R1-C is rerun. Row D waits on the maintainer's decision about PFMS. The next session scores R1-A against #1088's classifications and updates this file's verdict.
