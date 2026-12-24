# Evaluation scan for #1088

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. It runs the first retrospective of #1088 as a dry run on evidence that already exists: a rubric, a reproducible extraction and accounting, a checkpoint, and an attributed sample with an independent challenge. The coverage rows below were committed in `b364f626`, before the sample was attributed. They split the first deliverable in #1088's "First retrospective and coordination" section and its acceptance criteria into the questions they ask.

Nothing here changes a skill, a command, `wfctl.json`, a review cap, an approval rule, or a retention policy. The review reports, ledgers, packets, and attributions stay in the state repository. This file, the script, and the checkpoint carry counts, finding IDs, and commits, and findings 2, 3, 6, and 7 add a one-line description of some sampled code findings. Every one of those findings was fixed before its PR merged, F85 in the skill's text with a code check tracked in #1059, and none comes from a security group. The second write-up, R2, also lists six security findings by ID: S-001, S-003, S-024, S-025, S-033, and S-037. All six are recorded as fixed.

## Session 2026-12-09

- Verdict: satisfied
- Scope: cases R1-A (PR #1030, issue #878), R1-B (PR #1048, issue #880), and R1-C (PR #991, issue #988), frozen at state repository commit `0c11e395` and `main` at `02b536ee`. Skills were installed from `02b536ee` with wfctl 0.31.0, bundle `1b31f13503f4`, at 2026-12-09T15:24Z, before any evaluation ran.
- Ran against: [`1088-extraction.py`](1088-extraction.py) and [`1088-checkpoint.json`](https://github.com/aamarin/wfctl/blob/43e3fb25/docs/architecture/scans/1088-checkpoint.json), as it was then.
- Detail: the R1-C ledger, the rubric, the evidence packets, both attributions per finding, and the merged `attributions.json` are in the state repository under `wfctl/1088-retrospective-dry-run/retrospective/`.

The verdict is `satisfied` because the dry run produced each part of the first deliverable and every row below has an answer. It doesn't settle the acceptance criteria that need a person: the maintainer's disposition of the rubric questions in finding 3 and the recommendation in finding 8 is still outstanding, and the checkpoint lists it.

### Coverage

| Row | What is checked | Status |
| --- | --- | --- |
| A | The case inventory is frozen and posted on #1088 without classifications | Resolved: posted in [this comment](https://github.com/aamarin/wfctl/issues/1088#issuecomment-7556124740) (finding 1) |
| B | What the kept evidence can't answer is established before any new collection is proposed | Resolved (finding 2) |
| C | A versioned rubric gives five separate answers per defect and allows several causes, unknown, and not a defect | Resolved: rubric v1, with two questions for v2 (finding 3) |
| D | Two runs on the same frozen inputs give the same counts, and no defect is counted twice | Resolved (finding 4) |
| E | A checkpoint records the last completed cycle, the next due cycle, and outstanding work, and a fresh session resumes from it alone | Resolved: a fresh agent given only the checkpoint's path reproduced the digest the script printed before `234339fd` changed its output, and chose the right next step (finding 5) |
| F | An interrupted run keeps its unresolved findings and doesn't advance past unprocessed evidence | Resolved for ledgers in the `ledger-json` format, which list the runs they read. R1-A's and R1-B's older ledgers declare their range, and the script says it can't check them (finding 5) |
| G | A sample is attributed, challenged by a fresh-context agent, and both answers are kept | Resolved: 17 findings (finding 6) |
| H | The sample shows an issue-definition defect, a downstream design or implementation defect, a defect a review fix introduced, and an inconclusive attribution, or a labeled fixture stands in | Resolved from history, with no fixture (finding 6) |
| I | The "91 of 149 from earlier fixes" figure for #1030 is tested on a sample | Resolved for a sample of 4: the figure includes fixes that missed a sibling copy (finding 7) |
| J | The smallest automation is recommended, not built | Resolved (finding 8) |
| K | Effort and token use are reported against the #1062 pilot budget | Resolved: within one session (finding 9) |
| L | No private evidence reaches this repository or an outside service, no production skill or `wfctl.json` changes, and the challenger is blinded | Clear: the challenger saw neither the proposer's answers nor any earlier class (procedure steps 4 and 5). The repository gets counts, IDs, commits, and one-line descriptions of fixed code findings. The packets and attributions went to the state repository's private remote, which already holds the review records, and the agents ran on the same model API as every session. The diff touches only `docs/architecture/scans/` and `changes/` |

### Procedure, draft v0.1

A retrospective cycle runs these steps from a fresh session. The checkpoint says which step the last cycle reached, and the script checks the frozen inputs. The checkpoint moved to the private state repository on 2026-12-24, and "Session 2026-12-24" says where. The other paths and formats below are the dry run's.

1. Run `/start-session`, then `python3 docs/architecture/scans/1088-extraction.py --checkpoint <the checkpoint's path>`. Its first lines print the cycle, its status, the last completed cycle, the next due date, and the outstanding work. A cycle is due when today is on or after `next_due`, or when the checkpoint's status is `in-progress`.
2. Freeze the inputs. Run `wfctl store state`, then add each new case to the checkpoint with its PR, issue, branch, PR head, merge commit, and spec folder commit. Each case's `processed` range covers only the runs a ledger already holds.
3. Build a ledger for each unprocessed range: one row per distinct finding, counted in the run where it first appears, with no cause attached. Write it in the `ledger-json` format the script's docstring describes, with each finding's `id`, `group`, `first_run`, `first_head`, `reporters`, `repeats`, `severity`, `area`, `claim`, and `disposition`. It goes in the state repository under `wfctl/<the retrospective's branch>/retrospective/`, as a new file beside any earlier ledger for the same case, and gets its own entry in the case's `ledgers` list. Widen `processed` only once the ledgers cover the new runs.
4. Draw the sample with the strata in each ledger's `sample` list in the checkpoint: a name, the severities it draws from, the earlier classes it draws from (or `null` for any), and how many it takes (`n`, or `all`). Then write one evidence packet per case. A packet holds the finding, its revisions, and its disposition, and leaves out any earlier classification.
5. Give each packet and the rubric to two fresh-context agents, a proposer and a challenger, neither of which sees the other or an earlier classification. The coordinating session resolves each difference and records `agreed`, `resolved`, or `unresolved` with both answers kept.
6. Run `wfctl store state`, set `state_commit` to the new commit, and run the script twice. The two digests must match, and the script must report no missing attribution and no vocabulary error.
7. Write the cycle's section in this scan: patterns, proposals, and the owner of each, with every count given against its denominator.
8. After the maintainer records a disposition, set `status` to `complete`, `last_completed_cycle` to this cycle, and `next_due` to one month later, since #1062 runs two monthly cycles. An unresolved attribution stays in `outstanding` until a later cycle settles it.

### Findings

#### 1. The inventory covers three cases and leaves PFMS out

The inventory comment on #1088 names each case, its frozen revisions, and where its evidence is kept, so #881 and #1079 read cases from it instead of extracting their own. R1-C, PR #991, is the small ordinary change: 203 lines added, 3 code and 3 security runs, and the only case where a model other than Claude reviewed: Copilot stood in for both Codex slots in every run, as each relayed report and `events.jsonl` record. The inventory comment said its Codex reviewers ran, and a later progress comment on #1088 corrects it.

PFMS #1462 and #1446 aren't in this round, since using them needs the maintainer's authorization and this workstream doesn't have it. Adding one later means a case entry in the checkpoint and a ledger kept in the PFMS state location, with only counts and IDs here.

#### 2. What the kept evidence can and can't answer

| Question | Answerable | Where from, or why not |
| --- | --- | --- |
| What each review run reported | Yes, all three cases | `reviews/<group>/runs/` in the state repository: 27 + 29, 11 + 13, and 3 + 3 runs |
| Which distinct findings each run raised | Partly | R1-A's catalog covers code runs 1 - 22 only. R1-B's two ledgers cover every run. R1-C had none, so this branch built one |
| What each fix commit changed | Yes | Merge commits keep each branch's history |
| The issue as the work started | Yes | #878, #880, and #988 were last edited within a minute of creation |
| The plan or test plan as a given review read it | No | `specs-trunk` holds 1, 3, and 1 commits for the three folders, so intermediate versions are lost. A plan-review scan records each input's hash, not its text |
| Which skill version ran a review | No | Nothing before #1062's convention records the bundle hash, so only the date and install time can suggest it |
| Token use | R1-A measured; R1-B and R1-C recoverable | The session transcripts for all three are still on this machine, outside any durable store |
| R1-B's independent review report | No | Only its pin commit message, `2b2abe4c`, survives |
| CodeRabbit and the maintainer's methodology comments | Yes | On the PRs and issues, though no ledger includes them |

The lost plan versions cost this retrospective one attribution. Finding 6's unresolved case, F23, turns on whether the plan as reviewed named a state, and only the final plan is kept. Preserving it is #1042's question, and no new collection is proposed here.

#### 3. Rubric v1 gives five answers, and the sample raised two questions for v2

The rubric is `rubric-v1.md` in the state repository's retrospective folder, and it is the text both agents read. Each finding gets five separate answers:

1. Origin: one or more of issue definition, discovery, specification, architecture and design, planning and test planning, implementation, and a later review fix. It can also be unknown, or not a defect because it's invalid, a new requirement, or a duplicate.
2. Should have been detected: the earliest stage that had the information and a check that could find it.
3. Detected: where it was found, such as `code-review:run-12`.
4. Introduced by an earlier fix: the commit, `no`, or `unknown`. Text written by a fix isn't enough by itself.
5. Support: `supported`, `partial`, or `insufficient`.

The sample raised two questions the maintainer should settle before v2:

1. **Does the author's own walkthrough count as a review?** v1 lists "a walkthrough" as a source of findings a fix can answer. Both agents read R1-C's C-01 that way: commit `05879690` answered gaps the author's own walkthrough found before the first review run, so they attributed the untested rule it added to a review fix. If only a review step's findings count, C-01 is an implementation defect instead. We kept the agents' answer, since it follows the v1 text.
2. **Should "incomplete fix" be its own answer?** In F26 and F23, a fix corrected one copy of a rule and missed another. Both agents answered "not introduced by a fix", which is right under v1, but the answer hides that the fix was where the miss happened. R1-B's security ledger already marks this case as "incomplete fix of". A sixth answer, `fix_incomplete: <sha>`, would record it without counting it as fix-introduced.

#### 4. The extraction reproduces, and counts each finding once within a ledger

[`1088-extraction.py`](1088-extraction.py) reads every input with `git show` at the checkpoint's state commit, so nothing it reads can change under it. Two runs at `0c11e395` printed identical output, ending in the digest `f0eae60a8190850a582283f407f90588656e76e37f9a2680539d28c59257b7d1`. It reuses `1055-extraction.py`'s approach: frozen commits, stated inclusion rules, and expected output in the docstring.

The script fails when an ID repeats in a ledger, and for R1-A's catalog it also fails when one reviewer's item sits in two findings. All 296 of R1-A's report items belong to exactly one finding. It doesn't match findings across groups, so a defect both groups reported counts in each, and the output says so. R1-B's ledgers and R1-C's carry no per-report item IDs, so the check stops at finding IDs there.

The counts it reproduces:

1. R1-A: 149 distinct code findings (BLOCKER 7, WARNING 72, NIT 70) from runs 1 - 22.
2. R1-B: 104 distinct code findings (BLOCKER 1, WARNING 42, NIT 60, one ungraded gap) and 37 security items.
3. R1-C: 24 distinct code findings (WARNING 7, NIT 17), and no security finding in 12 reports.

R1-B's security ledger writes its severity column in five forms, such as `none (conf 2-3)`, and the script reports them as written instead of guessing a mapping. That is the same format drift #1055's finding 1 found in plan-review scans.

#### 5. The checkpoint stops a cycle from advancing past what it hasn't read, for ledgers that list their runs

[`1088-checkpoint.json`](https://github.com/aamarin/wfctl/blob/43e3fb25/docs/architecture/scans/1088-checkpoint.json) records the cycle, its status, the last completed cycle, the next due date, the state commit, each case's processed run range, the sample strata, and the outstanding work. It holds IDs and counts and no finding text, so it can be committed.

An interrupted cycle keeps its place in three ways:

1. The script prints each case's runs kept against runs processed. R1-A shows code runs 23 - 27 as unprocessed, since they came after #1030's case study, and security runs 1 - 29, since the case study never extracted the security group.
2. The script checks the processed range both ways. It fails when a ledger holds a finding from a run outside the range, so the checkpoint can't claim less than the ledgers hold. It also fails when a processed run isn't kept, or isn't in any ledger's list of runs read, so the checkpoint can't claim more. Only the `ledger-json` format lists those runs, which is why step 3 asks for it. For R1-A's and R1-B's older ledgers, the script prints that the range is declared and not checked. When the next cycle adds a `ledger-json` ledger beside an older one, the runs the new ledger lists are checked, and the rest are printed as declared. A `ledger-json` file can hold both groups, so the checkpoint lists R1-C's file once for each group, and a group the file holds that no entry reads is an error. A processed range for a group no ledger covers is an error too, and setting R1-A's security range to runs 1 - 29 in a copy of the checkpoint made the script stop with `processed runs 1-29 have no ledger`. Widening R1-C's code range to run 4 in a copy of the checkpoint made the script stop with `processed runs 4 aren't kept`.
3. An `unresolved` attribution stays in the attribution file and in `outstanding`, and the cycle's status stays `in-progress` until the maintainer's disposition.

A fresh-context agent tested the resume path. It was given only the checkpoint's path and told to follow the procedure it names, and it read nothing from this session. It reported the cycle, its status, and the due date correctly. It reproduced the digest exactly, `67e54b0b…`, which the script printed until `234339fd` changed its output lines, and listed R1-A's unprocessed runs and the unresolved F23, and chose step 3, a ledger for R1-A's new runs, as the next step. It also named four gaps in the procedure: the ledger format, the ledger's folder, where the sampling strata are defined, and the interval for the next due date. Steps 3, 4, and 8 above now answer all four.

#### 6. The attributed sample

The sample is 17 findings: 6 from R1-A, 4 from R1-B, and all 7 of R1-C's WARNINGs. Within each stratum, the script orders findings by the sha256 of their case and ID and takes the first n, so a second run draws the same sample. R1-A's strata follow its earlier text-provenance classes, so the sample can test them (finding 7). The two agents ran on `claude-opus-5-5`, each in a fresh context, with the same packet and rubric.

The proposer and the challenger agreed on all five answers for 9 of 17 findings. They agreed on whether a fix introduced the defect for all 17, and named the same commit for 16. They gave the same origin set for 11, and overlapping origins for 15. Of the other 8, the coordinating session resolved 7 and kept both answers, and one stays unresolved.

| Case | ID | Earlier class | Origin | Should detect | Detected | Introduced by a fix | Support | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1-A | F112 | iii-named | review-fix | code-review | code-review:run-15 | `f1e0e4f8` | partial | resolved |
| R1-A | F26 | iii/ii | architecture-design, implementation | implement-tests | code-review:run-2 | no | partial | resolved |
| R1-A | F23 | iii-named | disputed: planning-test-planning, architecture-design or specification, implementation | plan-review or specify-clarify | code-review:run-2 | no (both) | partial | unresolved |
| R1-A | F119 | iii-named | review-fix | code-review | code-review:run-17 | `6f771b1e` | partial | resolved |
| R1-A | F85 | ii | architecture-design, implementation | plan-review | code-review:run-12 | no | partial | resolved |
| R1-A | F02 | i | planning-test-planning | plan-review | code-review:run-1 | no | partial | agreed |
| R1-B | C-92 | fix-introduced | review-fix | code-review | code-review:run-10 | `b94f2bf8` | supported | agreed |
| R1-B | C-78 | fix-introduced | review-fix | code-review | code-review:run-9 | `4130fab7` | partial | agreed |
| R1-B | C-06 | initial | implementation | implement-tests | code-review:run-1 | no | supported | resolved |
| R1-B | C-03 | initial | planning-test-planning, implementation | test-planning | code-review:run-1 | no | partial | resolved |
| R1-C | C-01 | – | review-fix | implement-tests | code-review:run-1 | `05879690` | partial | agreed |
| R1-C | C-02 | – | implementation | implement-tests | code-review:run-1 | no | partial | agreed |
| R1-C | C-03 | – | issue-definition, discovery | test-planning | code-review:run-1 | no | partial | agreed |
| R1-C | C-04 | – | implementation | implement-tests | code-review:run-1 | no | supported | agreed |
| R1-C | C-11 | – | review-fix | code-review | code-review:run-2 | `16fba3ca` | supported | agreed |
| R1-C | C-18 | – | implementation | implement-tests | code-review:run-2 | no | partial | agreed |
| R1-C | C-23 | – | review-fix, discovery | code-review | code-review:run-3 | `16fba3ca` | partial | resolved |

The sample shows each kind the acceptance criteria ask for, from history:

1. **Issue definition.** R1-C's C-03: #988 asks for the PR body to carry a late case's escalation, and lists only the contract and the implement wrapper as the files that state the rule. The skill that writes the PR body was left out, and the test plan copied that list.
2. **Downstream design or implementation.** R1-A's F85, where the plan assumed only a person writes an exception file and nothing checks who did. Also R1-B's C-06, an input check the lock file had and the orphan record didn't.
3. **A review fix.** R1-B's C-92, where `b94f2bf8` asserted that a test can only narrow a folder's mode, and R1-C's C-11, a bullet `16fba3ca` added without the spec folder's location.
4. **Inconclusive.** R1-A's F23. The agents disagree on its origin, and the plan as reviewed is lost, so the artifacts can't settle it.

Of the 16 findings not left unresolved, 10 had an earlier stage that could have caught them: implementation tests for 6, plan review for 2, and test planning for 2. All 17 were found by code review. A review fix introduced 7 of them, and for 6 of those 7, code review was the earliest stage that could catch them.

#### 7. The "91 of 149" figure counts fixes that missed a sibling copy

The #1030 case study put 91 of 149 findings in text a fix wrote or a fix a reviewer named. Four of those 91 were drawn at random from the BLOCKER and WARNING findings. Two were introduced by the fix, F112 and F119. The other two, F26 and F23, predate the fix in the feature commits, and both agents found that the fix corrected one copy of a rule and missed another. The two findings drawn from other classes, F85 and F02, matched their earlier class.

Four findings can't give a rate. They do show that the heuristic's class includes incomplete fixes, so "91 introduced by fixes" overstates what the rubric counts as introduced by a fix. In R1-B, both sampled fix-introduced findings were confirmed. That ledger checked each finding's origin against the implementation's last commit rather than by blame alone, which may be why its class held up.

Estimating the rate for #1030 within about 15 percentage points, at 95% confidence, would mean attributing about 30 of the 91. At this sample's cost, that is roughly 10 more agent runs. We don't recommend it, because the pattern the 91 points at is already clear, and finding 3's `fix_incomplete` answer records the distinction going forward.

#### 8. Recommendation: keep the script and checkpoint, and build nothing else yet

The script is the smallest automation that meets the reproducibility criterion, and it already exists. The checkpoint is a JSON file it reads. Neither adds a wfctl command, a stored format wfctl reads, or a scheduler.

Three changes would make the next cycle cheaper, in this order:

1. **Keep the checkpoint in the state repository, read with `git show` at a commit.** As a file in this repository, each cycle's update needs a PR. The worktree guard refuses running a script on a file in the spec folder, which sits outside the worktree, so the spec folder doesn't work either. The ledgers and attributions already live in the state repository, and the script already reads them at a commit. Moving the checkpoint there means the script takes the state commit as an argument, since a checkpoint stored at a commit can't name that commit itself. The script's other reads stay as they are.
2. **Write ledgers in one format.** R1-A's catalog, R1-B's tables, and R1-C's JSON needed three parsers. If new ledgers use R1-C's `ledger-json` format, no new parser is needed. A parser for raw review reports isn't worth building, since report formats differ between groups and runs.
3. **Leave "when is it due" in the checkpoint.** The script prints `next_due` and the status at the top, and #1062 already decides the monthly cadence. A reminder in `/start-session` or a scheduler would add a runtime contract the pilot hasn't earned.

Further automation is justified only if a second cycle shows ledger building or sampling taking more than one session.

#### 9. Effort and token use

The cycle ran in one session on 2026-12-09, from 15:22 to 16:17 UTC, which includes about 37 minutes waiting at a permission prompt. #1062's budget is one session per retrospective, so this cycle is within it. The token figures come from the session transcripts and are measured, not estimated. They stop at 16:17, when this branch's own review panel started, since that panel is the cost of the change and not of the retrospective.

| Part | API calls | Output tokens | Cache reads | Cache writes |
| --- | --- | --- | --- | --- |
| Coordinating session | 324 | 88k | 13.71M | 269k |
| 8 subagents: 1 ledger, 6 attribution, 1 resume test | 548 | 107k | 8.67M | 876k |

Per subagent, that averages about 13,000 output tokens and 110,000 cache writes. For comparison, #1030's review panels used 1.95M output tokens across 141 reviewer agents.

### Follow-ups

1. The maintainer decides finding 3's two rubric questions and finding 8's recommendation. Until then, the checkpoint stays `in-progress`.
2. R1-A's code runs 23 - 27 and security runs 1 - 29 are next cycle's first input.
3. The worktree guard refused three read-only or tracker commands in this session: a `wfctl issue comment` whose quoted body contained apostrophes, a shell loop over state folders, and an inline GraphQL query with a variable. Each was refused as if it were one of the three person-only commands. That is outside #1088's scope, and the three cases are added to #917, which tracks the same false refusal.

## Session 2026-12-10

- Verdict: satisfied
- Scope: R2-A is PR #1146 (issue #1109), the PR body reader that #1145 follows up. R2-B is branch `937-guard-substitution-false-refusals` (PR #997), part of the worktree guard history that issue #1128 describes. #1128 is an issue and has no PR of its own.
- Ran against: [`1088-extraction.py`](1088-extraction.py) and [`1088-checkpoint.json`](https://github.com/aamarin/wfctl/blob/c2c7a0cc/docs/architecture/scans/1088-checkpoint.json) at `c2c7a0cc`, digest `71281593497dbf11f384a445ba174ec1130b0fd451adc1e12bfaad11d1c95697` on two runs.
- Detail: the ledgers, rubric v2, packets, both attributions per finding, and the merged `attributions.json` are in the state repository under `wfctl/1088-correction-cycle-retro/retrospective/`.

The verdict is `satisfied` because each of the 12 sampled findings has an attribution or a recorded unknown, and the findings that point at a method change are named. It doesn't settle anything the maintainer still has to decide.

We committed the coverage rows and the sample rule in `42fedd73`, before attributing any finding. For each case and review group, the sample is 3 findings graded above a nit (above a note for security), in the order of the sha256 of `<case>:<id>`. The draw ignores what any reviewer said about where a finding came from.

### Coverage

| Row | What is checked | Status |
| --- | --- | --- |
| A | Both cases' evidence is frozen where worktree cleanup can't remove it, and anything only one machine holds is named | Resolved: review runs and ledgers are in the state repository. The session transcripts are on one machine only |
| B | Each sampled finding is traced from requirement to finding, correction, verification, and the next review | Resolved: each attribution holds the chain |
| C | Each sampled finding has a rubric v2 attribution or a recorded unknown | Resolved: 11 attributed, 1 unresolved |
| D | Missing guidance, noncompliance, weak verification, design gaps, incomplete corrections, regressions, and review scope are answered separately | Resolved, except that noncompliance stays unknown (finding R2-4) |
| E | A fresh agent challenges each material attribution without seeing the proposal | Resolved, with one isolation limit (finding R2-7) |
| F | The assessment says which findings point at a method change and who owns each | Resolved (finding R2-5) |
| G | Model, role, stage, and token use are reported for #1038 where observable | Resolved (finding R2-6) |
| H | No delivery review panel is rerun, no skill or configuration changes, and private evidence stays private | Clear |

### Findings

#### R2-1. Most sampled defects came from the corrections

9 of the 12 sampled findings trace to a fix: the fix created the defect, left another instance of it, or both. The other 3 are a test that couldn't fail for the defect, and 2 ordinary defects that the first review run caught.

| Case | ID | Origin | Introduced by a fix | Incomplete fix | Mechanism both agents gave | Method change? | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R2-A | C-020 | implementation, review-fix | no | `53e6ba9b` | incomplete, regression, design gap | M2 | resolved |
| R2-A | C-045 | review-fix | `854aa59f` | yes | incomplete, regression, design gap | M1, M2 | resolved |
| R2-A | C-073 | implementation, planning-test-planning | no | no | weak verification | M4 | agreed |
| R2-A | S-001 | planning-test-planning | no | no | none | no | agreed |
| R2-A | S-024 | implementation, review-fix | no | yes | incomplete, regression | M3 | resolved |
| R2-A | S-025 | review-fix | `854aa59f` | `c10f2ad5` | incomplete, regression, design gap | M1, M2 | agreed |
| R2-B | C-008 | review-fix | `ed3d71a2` | no | regression | M1 | resolved |
| R2-B | C-009 | disputed | no | `62af1d52` | incomplete | M2 | unresolved |
| R2-B | C-016 | architecture-design, implementation | no | `9e738426` | incomplete, design gap | M2 | resolved |
| R2-B | S-003 | issue-definition, planning-test-planning | no | no | none | no | resolved |
| R2-B | S-033 | implementation, planning-test-planning | no | `5f02e4d6` | incomplete | M3 | resolved |
| R2-B | S-037 | review-fix | `5f02e4d6` | no | regression | M1 | agreed |

C-020 and S-024 each hold two instances, one older than any fix and one a fix created. Rubric v2 gives one `fix_introduced` answer per finding, so both read `no`. A later rubric should split such a finding.

C-009 is unresolved because the agents disagree on where it started. #938 asked the guard to stop applying some readings to a quoted heredoc, and one agent counts the defect against that request while the other counts it against the code.

#### R2-2. Both cases ended by replacing or removing the approach

R2-A replaced its hand-written Markdown reader with `markdown-it-py` at `899e0d6b`, after code run 8. R2-B removed the guard changes at `0ee6c3f2` and `077d7e33`, and the PR that merged changes the `worktree-handoff` skill instead.

Both agents gave a design gap for 4 of the 12 findings, and one agent gave it for 3 more. A design gap means patching one instance at a time doesn't converge.

#### R2-3. Review scope doesn't explain the sampled repeats

The two cases had opposite review scopes.

In R2-A, every run was missing one reviewer's report, so no run completed. wfctl therefore gave each new run every commit since the base, and code runs grew from 24 commits to 75. Defects that fixes introduced still appeared with the whole branch in scope.

In R2-B, security runs 2 - 12 each read one commit. No sampled attribution names review scope as a cause. The sample can't show that a narrow scope is safe, since 12 findings are too few and C-009 was open through those runs without either agent testing whether scope mattered.

#### R2-4. Noncompliance stays unknown

Neither agent found an instruction in force that artifacts show was skipped. That isn't evidence of compliance. The attribution agents mostly didn't search the session transcripts, and a permission check refused one challenger's search.

`receiving-code-review` asks to test each fix and verify no regressions. The sampled fixes added tests, and an independent review later read every one of them.

#### R2-5. Which findings point at a method change

The proposals below are for #873 and the maintainer to decide. This branch changes no skill or configuration.

1. **M1. Test both directions of a rule that a fix changes.** All 4 defects a fix introduced came from fixes that changed what a reader or guard accepts. Their tests covered the case the finding named and not the case the fix broke. For example, `854aa59f` added tests that quoted text stays visible, and none that hidden text stays hidden. Owner: `receiving-code-review`, using the case families in `test-planning`. This is our inference: neither agent classed it as missing guidance.
2. **M2. Reassess the approach after a second correction of the same rule.** This is the pattern behind R2-2. A count of corrections to one rule is something #873's pilot can observe without new authority. Owner: #873 for the trigger, `receiving-code-review` for the instruction.
3. **M3. Record what a fix leaves out.** In S-024 and S-033, a reviewer had named the missing forms before the fix, the fix took only some, and nothing recorded the rest as open. We checked both reports. Owner: `receiving-code-review`.
4. **M4. Check every item of an obligation that lists several.** C-073's test couldn't fail for the items the change missed. This is one case. Owner: `testing-review`.

S-001 and S-003 need no method change from this evidence. The first security run caught both.

#### R2-6. Cost and yield, for #1038

The token counts come from `1062-measure.py` in recovery mode, so the script assigns each stage by its rules and nobody recorded it.

| Case | Model calls | Output tokens, all stages | Output tokens, review | Output tokens, correction | Review runs |
| --- | --- | --- | --- | --- | --- |
| R2-A | 3,073 | 2.09M | 1.33M | 0.40M | 12 code, 12 security |
| R2-B | 2,175 | 1.52M | 1.21M | 0.19M | 8 code, 19 security |

R2-A's calls were 3,020 on `claude-opus-5-5` and 53 on `claude-sonnet-5-5`, and R2-B's were all on `claude-opus-5-5`. R2-A's interval ends while its PR was still open.

New findings above a nit kept arriving in late runs: 2 in R2-A's code run 12, 2 in its security run 12, and 1 in R2-B's security run 19. These are distinct findings as reviewers reported them, not validated defects.

This retrospective used one session. Up to 19:11 UTC, its 6 subagents used 163k output tokens and 13.0M cache reads on `claude-sonnet-5-5`, and the coordinating session used 34k output tokens and 6.5M cache reads.

#### R2-7. Limits

1. The sample is 6 findings per case. It supports examples and mechanisms, not rates.
2. Both raters are the same model. For R2-B, they also shared a temporary folder, where one overwrote the other's probe scripts. Those held test inputs and search patterns, and no classifications.
3. One agent built each case's ledger, and nothing checked its deduplication independently.
4. We checked the review scopes, the two narrower fixes in M3, and the tests behind `854aa59f` ourselves. The other claims about what a revision did rest on the agents' probes.
5. R2-A was frozen while its PR was open, so later runs are unprocessed.

### Follow-ups

1. The maintainer decides M1 - M4, and #873 reads them from the summary on #1088.
2. The earlier cycle's open items stand: the rubric questions in finding 3, the recommendation in finding 8, and #1030's unprocessed runs.

## Session 2026-12-24

- Verdict: satisfied
- Scope: the maintainer's decisions on the two rubric questions in finding 3 and the recommendation in finding 8, applied to the 29 findings scored in the two sessions above. #1062 owns this work now, since #1088 is closed.
- Ran against: [`1088-extraction.py`](1088-extraction.py), unchanged, and the moved checkpoint at state commit `2edcb0db`, digest `7a89e6f01d6705184df7218237cfc551608bdc96a8635ec561216ab0c11971ea` on two runs.
- Detail: rubric v3, the attributions, and the checkpoint are in the private state repository, under `wfctl/1062-first-retrospective/retrospective/`.

The verdict is `satisfied` because each decision is applied and the extraction still reproduces. Both raters' original answers are kept beside each change. The tables in the two sessions above stay as they were written, and this section says what changed.

### Coverage

| Row | What is checked | Status |
| --- | --- | --- |
| A | Whether the author's own walkthrough counts as review feedback | Resolved: it doesn't. A walkthrough that someone else runs still does |
| B | Whether an incomplete fix gets its own answer | Resolved: it does, as rubric v2 already had it |
| C | Where the checkpoint is kept | Resolved: in the private state repository. The script stays as it is |
| D | The changed answers are rated again by two fresh agents | Outstanding: F23 and F26 were read again from the kept rationale, so both are provisional |

### What changed

Three of the 29 findings changed:

| Case | ID | Before | Under rubric v3 |
| --- | --- | --- | --- |
| R1-C | C-01 | A review fix introduced it, `05879690` | An implementation defect, not introduced by a fix. The commit answered the author's own walkthrough, before the first review run |
| R1-A | F23 | v1 had no answer for an incomplete fix | An incomplete fix. `7ca56842` answered code review run 1, corrected one copy of the rule, and missed this one. The origin is still disputed |
| R1-A | F26 | v1 had no answer for an incomplete fix | An incomplete fix. `9b9f4196` and `046a9098` missed two copies. Both commits answered the delivery's own walkthroughs, so it isn't an incomplete review correction |

As a result:

1. In the first sample, a review fix introduced 6 of the 17 findings, not 7. Code review was the earliest stage that could catch all 6.
2. Across both samples, a fix introduced 10 of the 27 findings whose attribution is settled, not 11.
3. In the second sample, 9 of 12 findings still trace to a fix. None of those 12 came from a walkthrough.

### Where the checkpoint is

The checkpoint is `checkpoint.json` in the folder named above. The script's default still points to the old location, so pass the new one:

```bash
python3 docs/architecture/scans/1088-extraction.py --checkpoint ~/.local/state/wfctl/wfctl/1062-first-retrospective/retrospective/checkpoint.json
```

The script reads everything else from the state repository at the commit the checkpoint names, so the move doesn't change its inputs. To reproduce an earlier session's digest, use the checkpoint linked in that session.

### Still open

1. #1030's code runs 23 - 27 and security runs 1 - 29 have no ledger, so their findings aren't in either sample.
2. The origins of F23 and C-009 are disputed.
3. C-020 and S-024 each hold two instances, one older than any fix and one that a fix created. Splitting such a finding is proposed and not decided.

The checkpoint lists these for the second retrospective, due 2027-01-09.
