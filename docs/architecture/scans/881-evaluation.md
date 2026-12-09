# Evaluation scan for #881

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. It runs #881's first bounded historical replay, which asks whether the testing methodology wfctl ships now would have found #1030's material defects earlier, and at lower cost, than the review that ran. The coverage rows below come from the issue's "Initial validation and coordination (2026-12-09)" section, and were written before any evaluator result came back.

Nothing here changes a skill, a command, a review group, or a gate. The results describe two past changes. They don't show that the methodology will do better on the next one.

## Session 2026-12-09

- Verdict: inconclusive
- Scope: cases R1-A (PR #1030, issue #878) and R1-C (PR #991, issue #988) from [#1088's frozen inventory](https://github.com/aamarin/wfctl/issues/1088). R1-B (PR #1048) and the PFMS cases are out of this round.
- Ran against: R1-A's spec folder at `specs-trunk` `e9ca275e`, its base `52631a4f`, and the head its first code review read, `d2e233bb`. R1-C's spec folder at `054f75d2`, the same base, and its first review head `aa6435e5`. The method references came from the skills installed from this branch's working copy at `02b536ee` (wfctl 0.31.0, bundle `1b31f13503f4`). The manifest records the `base` and `claude` layers as installed at 2026-12-09T15:29:50Z and the `codex` layer at 15:24:46Z. This session ran the 15:24Z install and not the later one, and both left the same bundle. Both came before the evaluator inputs were copied at 15:32Z.
- Detail: each evaluator's three reports are in this branch's spec folder under `replay/`, and `wfctl store specs` saves them to `specs-trunk`.

The verdict is `inconclusive` because #1088 hasn't published its defect classifications yet, so the scoring below uses the themes from the [#1030 case study](https://github.com/aamarin/wfctl/issues/1062#issuecomment-7528129153) as an interim key. Against that key, a blinded evaluator working from #878's approved design found 2 of the 4 material themes that kept #1030's review going, and rated both as blocking. It missed the other 2, including the one behind 3 of the 7 BLOCKERs. Before #878's code started, its own review had left one of those two themes as a single MINOR finding and hadn't raised the other. The small case's result is weaker, since its test plan already carried findings from its code review (finding 4).

### Coverage

| Row | What is checked | Status |
| --- | --- | --- |
| A | The replay changes no installed skill and enables no review group | Resolved: skills were reinstalled at the maintainer's request at 15:24Z, before any evaluator ran, and nothing else changed |
| B | Case ids, frozen revisions, and defect identities come from #1088 | Resolved for the cases and revisions. Outstanding for the defect identities, which #1088 hasn't published |
| C | Evaluators are blinded to the known findings | Resolved for R1-A, with the limits in finding 1. Outstanding for R1-C, whose test plan carried code review findings into phases 2 and 3 (finding 4) |
| D | One focused case from each repository where authorized evidence exists | Resolved for wfctl (R1-A). Outstanding for PFMS, which needs the maintainer's authorization |
| E | One small ordinary case for proportionality | Outstanding: R1-C ran, but only its first phase was blinded, and its scoring waits on #1088 (finding 4) |
| F | The existing pre-code review against scenarios derived from the objectives, risks, and design before reading the test plan, including missing requirements and interactions | Resolved for R1-A against the interim key, separating the review before code from the testing review that ran during implementation (findings 2 and 3) |
| G | Post-code adequacy against the same obligations, including weak assertions and fault evidence | Resolved as analysis. No fault was replayed (finding 3) |
| H | Material defects found, missed, and unsupported, with the stage that found each | Outstanding: found and missed are scored against the interim key (finding 2), and unsupported findings wait on #1088's classifications |
| I | Reviewer effort and actual resource use | Resolved for the evaluators. The comparison with #1030's panels is limited by units (finding 5) |
| J | Historical results kept apart from claims about future changes | Resolved (finding 6) |
| K | Limits, and what the original acceptance criteria still need | Resolved (findings 1 and 7) |
| L | Coordination with #1088, #1079, #1038, and #873 | Outstanding: #1088's inventory is consumed, #1079 has posted nothing yet to compare, the cost figures go to #1038, and nothing has been exchanged with #873 on the budget |

### Findings

#### 1. How the replay ran, and how far the blinding holds

Each case had one evaluator, a Claude Opus 5.5 subagent with a fresh context. The evaluator worked in three phases, and the inputs for each phase were withheld until the one before it had written its report:

1. **Derive.** The evaluator read the approved spec, design, plan, research, data model, contracts, the two accepted records, the testing policy, and the pre-change versions of the skill files the change edits. From those, it listed the scenarios, boundaries, interacting rules, state transitions, authority rules, and concurrency cases the change has to show, plus any gap in the design itself. R1-C had no spec, so its evaluator read the issue and the recorded no-spec reason instead.
2. **Pre-code.** The evaluator then read the test plan's planned part and reported what the plan covered, covered weakly, or missed.
3. **Post-code.** Last, it read the diff from the base to the head the first review read, and judged each obligation `verified`, `weak`, or `unresolved`. For each critical or high obligation, it named a plausible fault and whether a test would fail on it, marked `not replayed`.

The evaluator was told not to use git, `gh`, the network, or any file outside its input folder. It didn't receive the #1055 or #1062 evaluations, the case study, the review reports, or any issue or PR comment. Withholding the files enforced the phase order. The rest of the blinding was an instruction, not a sandbox.

Three things weaken the blinding:

1. **The method postdates the case.** The rubric and the technique list come from the install at `02b536ee`, and #1030 wrote parts of them. For example, the pre-code rubric's rule that an agent-accepted record doesn't close an exemption finding came out of #1030's review. R1-C's evaluator noticed that its method might postdate the change. The skill's `SKILL.md`, which states the independence and authority rules most directly, was left out.
2. **The test plan is the stored copy.** The spec folder has one commit on `specs-trunk`, made after implementation, so no earlier copy exists. The spec, design, and plan were last written before the first feature commit at 19:25Z. R1-A's stored planned part hashes to `b17f493b`, the version #878's testing review read at 20:11Z, so phase 2 judged the plan as revised during implementation, after that review's findings. R1-C's stored plan is worse, as finding 4 explains.
3. **The case is named in the inputs.** An evaluator could have looked the change up. Nothing in either report quotes a later finding.

#### 2. Against the interim key, the blinded derivation found 2 of the 4 material themes before code

The case study lists five themes that kept producing findings after run 10. The fifth is wording and line wrapping, which isn't scored here as a material defect. The other four:

| Theme in #1030's review | Where #1030's review found it | Blinded evaluator | #878's review before code (19:25Z) | #878's testing review during implementation |
| --- | --- | --- | --- | --- |
| 1. Who may answer a test plan question, and how the answer reaches the plan | 20 findings in runs 12 - 21 | Found before code: design gap G-5 says no source states what closes a BLOCKER that names the maintainer. At the first review head, defect D-1 (BLOCKER) shows that an escalation closes it, and D-3 that an agent can write the plan review skip that only a person may write | Nothing open: PR-010 (MINOR) noted that FR-015's "who decides" had no case, and it was fixed by 19:17Z | Not raised |
| 2. How many refinements a plan gets, and how a restarted session counts them | 16 findings over 14 runs | Found before code: G-4 says the no-spec route's single refinement doesn't survive a restart. The phase 2 BLOCKERs say no case observes the stop, and C51 expects the opposite of FR-022 | PR-015 (MINOR, open): nothing says what lifts the no-spec stop or how a restarted session knows its refinement was spent | TR-005 (MAJOR), still open when the first code review ran |
| 3. Keeping the plan's author from reviewing their own plan | 12 findings in runs 12 - 18, including 3 of the 7 BLOCKERs | Missed: O-16 took the design's same-session fallback as intended behavior, and O-32 asks for a fresh context only "where a subagent is available" | Not raised | TR-001 (BLOCKER) required a fresh context, and a new case, C44, closed it. The fallback wasn't questioned |
| 4. Exemption records under auto-approve | 5 findings in runs 21 and 22 | Missed | Not raised | Not raised |

The same evaluator also raised 2 of the 4 design gaps from the maintainer's methodology comment on #1030, and part of a third. It found freshness treated as adequacy (G-2, D-4: implement never reads `Verdict: gaps`) and a ticket standing in for a person's decision (D-1, D-2). It asked for walkthroughs of the installed skills at the obligation level, but couldn't judge whether they ran, since the plan's `Implementation` section was withheld. It missed the same-session fallback, as in theme 3.

Theme 3 shows a limit of deriving from the approved design. When the design states a wrong rule as intended behavior, an evaluator who derives obligations from it inherits the rule. No review before the first code review questioned the fallback, and it took a person reading the design to name it.

#### 3. Before code, #878's review left the two themes the evaluator found at MINOR or unraised

#878's review before code was two plan review rounds, at 19:09Z and 19:17Z, plus clarify and analyze. The second round closed all 6 MAJORs and left 4 MINORs open, and one of them, PR-015, is theme 2. Nothing on theme 1 was open. The testing review that #878 was building didn't exist until 19:27Z, so it first ran during implementation, at 20:02Z. It raised 18 findings, including TR-005 (MAJOR) on theme 2, and the plan's `Assessment` read `gaps` with four MAJORs open when the first code review ran. In #1030, theme 2 then took 16 findings over 14 review runs to settle.

The blinded evaluator rated both themes as BLOCKERs from the approved design, and connected theme 2 to the restart and stop behavior FR-022 requires. It also found gaps in the design, not only in the tests: G-2, G-4, and G-5 are missing rules, which a test plan can't fix by adding cases. This is the difference #881 asked about, missing requirements and interactions as well as missing tests.

Post-code, at the first review head, the evaluator judged 5 of its 38 obligations `verified`, 23 `weak`, and 10 `unresolved`. Most weak ones are the pattern the case study describes: a test pins one sentence in one file while the same rule has to hold in four or five. One fault it names would pass every test. A copy of the planned part command that drifts in its first expression isn't collected by the test that compares the copies, so two hosts could compute different identities for the same plan. That claim is `not replayed`.

This means the evaluator found theme 2 earlier and at a higher severity than #878's review did, and found theme 1 where #878's review had nothing open. Detection alone wouldn't have saved the review rounds, though. #878's testing review rated theme 2 MAJOR before the first code review, and the loop happened anyway. Deriving the obligations first helps only if a BLOCKER-level design gap stops the change before code.

#### 4. On the small case, only the first phase was blinded

R1-C's test plan on `specs-trunk` was stored at 22:06Z, after the first review head at 21:17Z and after the fixes that followed it. Its obligations O8 to O13 name "code panel run 001" or "run 002" as their source, and they describe what that review found. The evaluator read them in phase 2, before it judged the code in phase 3, so phases 2 and 3 weren't blinded. The evaluator flagged this itself in its phase 3 report.

Phase 1 was blinded, since it read only the issue, the no-spec reason, the testing policy, and the pre-change files. Its O-2 says the PR body has to name each late case's escalation, in both situations the issue lists. That is the requirement behind the two fixes the first two review runs made, `16fba3ca` ("carry it to the PR body") and `70061dd2` ("name both situations there"). The requirement comes from the issue itself, whose first gap says nothing "names it in the PR body". So the defects were an incomplete first implementation of the issue, and the blinded derivation named the missing requirement before reading any test plan.

Nothing else from R1-C counts as blinded evidence. That covers phase 2's coverage counts, phase 3's 1 BLOCKER and 8 WARNINGs, and the seven WARNINGs no fix commit matches. A clean proportionality figure needs R1-C rerun with O8 to O13 and their cases removed from the plan. The evaluator spent 131,098 tokens and about 7 minutes on a change that adds 110 lines and removes 21, and whose real review took 6 runs. Whether that is proportionate depends on the token count of those runs, which no record here gives.

#### 5. What the evaluators cost, and why it doesn't compare directly with #1030's panels

| Case | Tokens | Tool calls | Agent time | Source |
| --- | --- | --- | --- | --- |
| R1-A | 250,326 | 115 | 13.3 min over three phases | [tool] the harness's subagent usage |
| R1-C | 131,098 | 50 | 7.0 min over three phases | [tool] the harness's subagent usage |
| Coordinating session, up to the scan | 40,741 output, 5.46M cache reads | 218 model calls | about 30 minutes of wall clock, including waiting | [tool] this session's transcript |

The case study gives #1030's review panels as 1.95M output tokens across 141 reviewer agents. The harness's subagent figure counts all tokens, not only output, so the two figures aren't the same unit. The comparable figure would be the evaluator's own output tokens, which the harness doesn't report separately. #1038 is where this measurement belongs.

#### 6. What the replay does and doesn't show

The replay shows that, for #1030, a fresh evaluator working from the approved design raised two of the four themes that drove the late review rounds before any code, and rated them as blocking. It shows that #878's review before code had left one of those themes as a MINOR finding and hadn't raised the other, and that the testing review during implementation rated the first one MAJOR without stopping the change.

It doesn't show that the methodology would shorten the next change's review. One evaluator ran once per case, the method postdates both cases, and the scoring key is a theme list, not #1088's defect identities. A claim about future changes needs a prospective run under #1062's pilot, with the gap rated before code and the review rounds counted after.

#### 7. What the acceptance criteria still need

1. Score both cases against #1088's defect classifications once they're published, and count the evaluator findings with no support.
2. Rerun R1-C with the review-sourced rows removed from its test plan, so its phases 2 and 3 are blinded.
3. Run R1-B (#1048), which tests isolated mutation, the part of the methodology this round couldn't exercise.
4. Decide whether the PFMS cases are authorized for this pilot. That's the maintainer's decision.
5. Compare theme 2's state rules with #1079's model, once #1079 posts it.
6. Replay at least one weak assertion as a real mutation in an isolated worktree, as #880 designed, so a fault claim is evidence and not analysis.

### Follow-ups

Rows B, C, D, E, H, and L stay open until #1088 publishes its classifications and the maintainer decides on PFMS. The next session scores both cases against #1088's ledger and updates this file's verdict.
