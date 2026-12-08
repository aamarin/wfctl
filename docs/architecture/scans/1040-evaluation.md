# Evaluation scan for #1040

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. It compares wfctl's plan review with its original goals, with what its own history shows, and with the plan-review techniques in 13 upstream projects and 10 published sources, one of which wasn't read. It marks each technique adopt, adapt, or reject, and proposes a method for the maintainer to accept, change, or reject under #1039. The coverage rows below come from the four research areas and the deliverables in #1040, and from the maintainer's comments on #1039 and #1040. They were written down before any source was read. Findings 5 and 8 name the alternatives they were chosen over, and findings 6, 7, 9, and 10 record none.

Nothing here changes the skill. #1039 says skill changes wait until the maintainer accepts the method, so every change below is a proposal, and none of them adds a gate, a required second model, or waiver authority. Whether any proposal finds more defects than the current skill is unknown. That's #1038's question, and finding 13 hands it the variants and the cases.

## Session 2026-12-08

- Verdict: satisfied
- Scope: the `plan-review` skill, its rubric, report format, and source notes, and the `/plan-review` command, at `c7a07390`. All 53 plan-review scan files on `specs-trunk`, holding 185 review runs. The #871 defect catalog. 13 upstream repositories pinned to a commit, and 10 articles and papers, cited by version, date, or journal issue, 9 of them read.
- Ran against: every plan review run in wfctl from 2026-10-23 to 2026-12-07, and the upstream sources as of 2026-12-08.
- Detail: this branch ran no pipeline step, so everything the evaluation established is in this file.

**wfctl's plan review is ahead of every upstream source on binding a review to its inputs and carrying findings across rounds, and behind several of them on three things.** It has no way to say a review was incomplete, no disposition between `open` and `fixed`, and no required challenge of the plan's complexity against the problem it solves. Each of those three has a working model upstream, and each fits inside the current skill without a new step. Its history also shows something no upstream source can: in 185 runs over 53 features, two thirds of the BLOCKER and MAJOR findings came in the first run, and every run was one agent applying the lenses in sequence. No independent panel or second model has ever reviewed a wfctl plan. As a result, the question the issue opens with, whether several reviewers find different material defects, has no local evidence at all, and the only external evidence is one preprint on planted errors.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| A | The current skill compared with #501's original goals: what was kept, what changed on purpose, and what was deferred | Resolved (finding 1) |
| B | What wfctl's plan reviews found, by round, who ran them, and which escaped defects they missed | Resolved (finding 2) |
| C | Each upstream source pinned to a revision, read at the instruction level, with its implicit policy and its evidence | Resolved: four papers (Song, Vallecillos-Ruiz, Basili, Porter) were read at the abstract level only, and Martin and Tsai wasn't read since it's paywalled (finding 3) |
| D | Every technique marked adopt, adapt, or reject, with its source, reason, and cost | Resolved (finding 4) |
| E | Reviewer composition | Resolved as a proposal (finding 5) |
| F | Context sufficiency and an incomplete-review outcome, under #100 | Resolved as a proposal (finding 6) |
| G | Finding disposition, under #467, #951, and #874 | Resolved as a proposal (finding 7) |
| H | Challenging the plan's complexity against the problem, milestone, and non-goals | Resolved as a proposal (finding 8) |
| I | Review depth by risk, consumed from #873 | Deferred: #873 has no accepted policy yet, so this branch names only the hook (finding 9) |
| J | Convergence and the round cap | Resolved as a proposal (finding 10) |
| K | Adversarial questions, filled from #1041's standard | Deferred: #1041's branch has no commits yet, so this branch leaves the slot (finding 11) |
| L | Worked examples of a localized change, a high-risk change, and a re-review | Resolved (finding 12) |
| M | Candidate variants, cases, and a budget for #1038 | Resolved as a proposal (finding 13) |
| N | Whether any variant finds more defects, and at what cost | Deferred: pending #1038 (finding 13) |
| O | The cost of each proposal, in rounds and in context | Resolved (finding 14) |
| P | Where plan review stops and #878's testing assessment starts | Outstanding: the maintainer's decision (finding 15) |

### Findings

#### 1. The skill kept #501's method, and three of the original goals are still open

#501 brought in a candidate skill and kept most of it. These parts are in the skill today:

1. The reviewer is read-only. It writes a report and a byte copy of `plan.md`, and never edits, approves, or revises.
2. The report records the content identity of every input the review read, using `git hash-object`.
3. A re-review diffs the plan copy against `plan.md`, re-reads every input whose identity changed, and carries each finding forward under its `PR-NNN` ID as `open` or `fixed`.
4. Deterministic checks run before the lenses.
5. Severity (BLOCKER, MAJOR, MINOR) is separate from the ten categories.
6. Optional independent reviewers merge by evidence, keep minority findings, and never let a vote outrank evidence.
7. The round cap and the sign-off belong to the command, not to the reviewer.

Two departures were deliberate. QUESTION stopped being a grade, and a missing answer is now a `Missing Information` finding graded by what it blocks (`plan-review-severity`). The revision run lives in the command rather than the skill, so the skill stays read-only (`plan-review-boundaries`). The skill implements both, though both records are still `proposed`.

Three of the original goals are still open:

1. **Freshness covers only `plan.md`.** The report records every input's identity, and the command checks them before choosing review or revise. However, `wfctl status` marks the pass stale only when `plan.md` changes, so an edit to `spec.md` or a design record after a clean review leaves the pass reading done. This gap is described in #502, and this branch adds no identity mechanism of its own.
2. **The only incomplete outcome is a missing `spec.md` or `plan.md`.** A review that couldn't read a design record, or couldn't verify a claim about an external tool, still reports `satisfied` when it finds no BLOCKER. Finding 6 proposes the change.
3. **A finding is either open or fixed.** A MAJOR the planning agent chose not to address and a MAJOR nobody read look the same in the report. Finding 7 proposes the change.

The command also does something the issue's boundaries give to another issue. Since #877, `/plan-review` grades `test-plan.md` with the verification lens and writes its `Assessment` section. #1039 puts testing adequacy with #878. Finding 15 covers this.

#### 2. Two thirds of the material findings come in the first run, and every review so far was one agent

`specs-trunk` holds 53 plan-review scan files, with 185 review runs from 2026-10-23 to 2026-12-07. Between them, they hold 934 distinct findings: 25 BLOCKER, 219 MAJOR, and 690 MINOR. A finding is counted once, in the run where its ID first appears as open.

A feature ran a median of 3 reviews, and 21 of the 53 ran 4 or more. The longest was #622, with 12. The cap of 3 stops only an auto-approved run, so an attended run, or one a person signed off, can go further.

New material findings fall off after the first run:

| Run | Runs at this index | New BLOCKER | New MAJOR | Runs with no new BLOCKER or MAJOR |
| --- | --- | --- | --- | --- |
| 1 | 53 | 12 | 150 | 6 |
| 2 | 48 | 6 | 30 | 26 |
| 3 | 32 | 2 | 11 | 23 |
| 4 and later | 52 | 5 | 28 | 36 |

The first run found 162 of the 244 BLOCKER and MAJOR findings, which is 66%. The 82 found later are concentrated: #622, #544, and #432 account for 33 of them. A sample of 12 later findings showed two kinds:

1. **Defects in the revision.** In #679, the third run found a MAJOR in test fixtures that the revised plan now relied on. The first two runs couldn't have found it, because the text it was about didn't exist yet.
2. **New instances of one defect family.** #622's plan adds a check that refuses to open or merge a PR by matching the command's text. Its first run already found two MAJOR findings where another way of writing a command got past a check: the refusal of a person-only command (PR-003), and the open or merge check (PR-004). Runs 2, 5, 6, 7, 8, 9, and 10 each found more: `gh pr new`, `gh -R <repo> pr merge`, a capitalized `GH`, `gh extension exec stack merge`, a backtick inside the verb, and a two-word alias. This is the family the #871 catalog calls P1, a check that matches text and misses another way of writing the same thing. Each revision patched the instances found, and the plan kept the approach. #622 shipped with disguised merges recorded as a known limit, and #900 now proposes routing PRs through wfctl instead. In my judgment, the review found the right problem in its first run, and the method gave it no way to question the approach. Finding 10 proposes a rule for this.

Every one of the 49 reports that records its reviewers says the lenses ran in sequence in one agent. 18 of them say that agent had a fresh context, and 31 don't say. No report records an independent panel or a second model.

None of the files records tokens or time. The cost of a run is unknown, and #696's one measurement, 67,000 - 70,000 tokens per code reviewer on a one-commit round, is for code review, not plan review.

The #871 catalog names the introducing issue for only 21 of its 66 escaped defects. Ten of those trace to a feature that had a spec folder, and three of the ten had a plan review:

1. D60, S3, from #740. The SVG edge check resolved font size and links differently from browsers.
2. D64, S3, from #799. The reviewer skill learned the trunk's name with `ls-remote` but never fetched it, so a single-branch clone had no trunk ref.
3. D66, S1, from #407. An ask rule ending in `:*` had its middle `*` read literally by Claude Code, so it never asked before a command it was meant to stop.

None of the three final reports mentions the mechanism behind the defect. D66 and D64 both rest on how an external tool behaves, which is what the rubric's dependency lens asks about ("Does the plan depend on an API, command, … or library behavior that has been verified?"). Three cases are not a recall figure, and #1038 owns that measurement. They do show that a verification question in the rubric isn't the same as a verification the reviewer ran.

This history describes what the method produced. It can't say what the method missed, apart from the three defects above, and it can't say whether a different method would have found the late findings in the first run.

#### 3. No upstream source has shown a measured gain from its plan review

Each repository was read at a pinned revision, at the level of its instructions rather than its README. "Evidence" is what the source publishes about its own effectiveness, wherever it publishes it, which for gstack is its README.

| Source | Revision | Licence | What its plan review does | Evidence |
| --- | --- | --- | --- | --- |
| `tylerburleigh/claude-sdd-toolkit` | `1916846f`, archived | none | Sends one prompt to several vendors' CLIs, then one more model call writes a consensus label | None |
| `foundry-works/foundry-mcp` | `2ec42d92` | MIT | Runs one or more models on the plan, and a synthesis that may not raise any reviewer's severity | None |
| `foundry-works/claude-foundry` | `5a451cb9` | not stated | The author revises and reruns until no critical or high finding remains, with no cap, and then a person approves | None |
| `arunt14/spec-kit-critique` | `907fa6bc` | MIT | One agent role-plays a product lens and an engineering lens, and then may edit the spec and plan once the user agrees | None |
| `ashbrener/spec-kit-red-team` | `4f749df9` | MIT | Picks 3 - 5 lenses by risk keywords, runs one subagent per lens on the spec, and the maintainer sets each finding's disposition | One case from its own author: 25 findings, 19 judged meaningful |
| `formin/multi-model-review` | `5270ca3b` | MIT | Builds a self-contained package for an outside reviewer, which reports whether its context was sufficient. Code diffs only | None on detection |
| `nold-ai/specfact-cli` | `fc07fc88` | Apache-2.0 | Indexes artifacts by identity and reports orphaned, dangling, and changed links. No reviewer | None |
| `github/spec-kit` | `09a20b19` | MIT | `analyze` checks consistency after tasks exist. The plan template asks the author to justify each complexity violation | None |
| `garrytan/gstack` | `ae798869` | MIT | `plan-eng-review` asks for a scope challenge first and defaults to completeness when the extra effort is small. `autoplan` decides routine questions itself | Its own evaluation found no measured gain from the plan reviews |
| `EveryInc/compound-engineering-plugin` | `fc5b828b` | MIT | `ce-doc-review` picks reviewers by document content, admits a finding only by its consequence, and tracks dispositions across rounds | Scripted tests of how findings are routed, not of what they find |
| `bmad-code-org/BMAD-METHOD` | `5b9138e6` | MIT | The plan's author reviews its own plan and records open questions for a person. No standalone plan reviewer | None on plan review |
| `mattpocock/skills` | `b2fb4415` | MIT | `grilling` interviews the user over a tree of decisions. No plan reviewer | None |
| `obra/superpowers` | `22f0b463` | MIT | Had a plan reviewer, cut it from 5 rounds to 3, and later removed it. Plans now get the author's self-review and a person's review | None, and no stated reason for the removal |

Two findings in that table bear on the maintainer's preliminary reading of gstack, and both readings hold at `ae798869`:

1. `plan-eng-review/sections/review-sections.md:550-551` says "Prefer completeness when a shortcut saves only CC+gstack minutes. Boil the ocean." The justification is the agent's effort, not the product's need. The same skill also asks for the minimum change and challenges scope creep, so completeness applies inside an accepted scope, but nothing in it tests that scope against a milestone or a non-goal.
2. `autoplan/SKILL.md:73` decides "routine questions via the 6 principles" and surfaces matters of taste at one final gate. It never decides alone when both reviewers say the user's stated direction is wrong (`:105`). Irreversibility isn't one of its criteria. Its bound is blast radius: fewer than 5 files and under a day.

gstack's README is candid about this: "The plan reviews have not shown a measured gain yet, and the tests so far left them little room to show one" (`README.md:131`). Its separate evaluation repository reports +0.0 points for `plan-ceo-review` on one model, with a metric that asks whether the review named the issue that later decided the plan.

The published sources:

| Source | Version | What it found | Limits |
| --- | --- | --- | --- |
| Song, "When Does a Second Model Help? Cross-Model Review in LLM Verification", arXiv:2610.01471 | v2, 2026-10-06 | Over 30 artifacts with 150 planted errors, a top-tier second model wasn't significantly better than the same model in a fresh session. The two found partly different errors (Jaccard 41.2%). One same-model and one cross-model review caught 56.7% against 42.7% for two same-model reviews | One author, planted errors, preprint. Read at the abstract level |
| Vallecillos-Ruiz, Hort, Moonen, "Wisdom and Delusion of LLM Ensembles", arXiv:2510.21513 | v2, 2025-10-30 | Choosing an answer by consensus amplifies common wrong outputs. Choosing by diversity reaches up to 95% of the ensemble's ceiling | Code generation and repair, not review. Abstract only |
| Gloaguen et al., "Evaluating AGENTS.md", arXiv:2602.11988 | v3, 2026-09-29 | Context files don't generally improve task success and raise inference cost by over 20%. Developer-written files did better than generated ones | Python repositories, issue resolution, four agent and model pairs. Says nothing about review skills |
| Kapoor et al., "AI Agents That Matter", arXiv:2407.01502 | v1 | Accuracy has to be reported with cost, against simple baselines. Retrying a strong model matched elaborate agents at a fraction of the cost | Code generation, where tests verify the answer. Plan review has no such check |
| Basili et al., "The empirical investigation of perspective-based reading", Empirical Software Engineering 1(2), 1996 | | Teams reading by assigned perspectives covered more of the document than with their usual technique | Abstract only. Later work found perspectives overlap less than expected, and multiple perspectives don't always beat one |
| Porter, Votta, Basili, IEEE TSE 21(6), 1995 | | Scenario-based inspection found more faults than checklists or ad hoc reading. Meetings added no detection | Abstract only. Student subjects. The 1997 replication by Fusaro et al. found no scenario advantage |
| Martin and Tsai, "N-Fold inspection", CACM 33(2), 1990 | | Independent teams inspecting the same document catch different faults | Not read; paywalled |
| OpenAI, "Harness engineering" | 2026-02-11 | A short index file pointing to scoped docs worked better than one large instruction file. Agents review agents until satisfied | One team's account, no controlled measure |
| Anthropic, "Effective harnesses for long-running agents" | 2025-11-26 | File-based handoff and end-to-end verification before marking work done | No plan review, no quantitative result |
| Anthropic, "The AI-native SDLC playbook" | 2026-08-21 | A skill is an advisory control, and anything non-negotiable needs a deterministic check behind it. Plans are reviewed before code. AI findings don't approve or block | Guidance, no measurement |

Popularity and feature overlap aren't evidence, and none is used as such below. The only measured results on reviewer composition are Song's planted-error experiment and the older human-inspection studies, and neither tested plan review by agents.

#### 4. Each technique, and what we do with it

A technique is one reusable unit of a source's method, as #1040's adoption criteria describe. Each verdict was checked against the maintainer's criteria: justify complexity against the problem, act within approved policy and escalate what policy can't resolve, scale rigor with risk, reuse decisions, keep review independent, and keep rounds bounded. "Already" means the current skill does it, and the verdict keeps it.

| # | Technique | Source | Verdict | Reason | Cost |
| --- | --- | --- | --- | --- | --- |
| 1 | One fresh-context reviewer applies every lens | current skill; compound `lite`; superpowers builder check | Adopt (already) | It's the only composition with local history, and Song found a fresh same-model session no worse than a top-tier second model | One reviewer, one full read of the inputs |
| 2 | A reviewer that ran in the planning session says it wasn't independent | compound `depth.md:25` | Adopt | 31 of 49 reports don't say whether the context was fresh | One required line |
| 3 | One reviewer per lens group, in parallel | red-team; BMAD; compound full depth; Basili 1996 | Adapt: a #1038 variant, not the default | The perspective evidence is mixed, and every reviewer pays the full read | N reviewers, each reading the whole plan |
| 4 | A second reviewer from another model | gstack outside voice; multi-model-review; Foundry; Song 2026 | Adapt: an optional, measured variant, configured through `review.commands` | One preprint shows a gain from mixing models. #1039 rules out requiring it | One more reviewer and an external CLI |
| 5 | Confidence from agreement: a single-model finding drops a level, or a consensus label | claude-foundry; sdd-toolkit | Reject | Agreement is corroboration, not proof. In claude-foundry, demotion lets a lone HIGH finding leave the loop. Consensus amplifies shared errors | None |
| 6 | Hide findings below a self-reported confidence score | multi-model-review (below 70); compound (0 and 25) | Reject | The score is uncalibrated, and the hidden band is where a real minority finding sits | None |
| 7 | Synthesis may not raise any reviewer's severity, and a cross-cutting pattern goes in its own section | foundry-mcp `plan_review.py:182-226` | Adopt | Matches the skill's rule against inventing a BLOCKER, and gives a pattern somewhere to go | One report section |
| 8 | Re-grade each finding after the review, apart from the reviewer | BMAD triage | Reject | The plan's author would grade findings about its own plan | None |
| 9 | Withhold the author's rationale or the requirements from the reviewer | BMAD edge-case lens; Song 2026 | Reject | A plan is judged against its spec. Song's gain is an untested point estimate for weaker models | None |
| 10 | The reviewer reports whether its context was sufficient, and the run doesn't continue when it wasn't | multi-model-review `apply-review.md:42-48` | Adapt (finding 6) | The skill has no incomplete outcome beyond a missing spec or plan | One report field, and sometimes one more run after retrieval |
| 11 | A claim the reviewer couldn't verify goes in its own list | superpowers task reviewer | Adopt (finding 6) | Separates "not checked" from "checked and clean" | One report section |
| 12 | A review that didn't complete is never recorded as clean | gstack `review-sections.md:1212, 1231` | Adopt | Matches #100's direction for inconclusive evidence | None |
| 13 | Check every input is readable before the review starts | compound `SKILL.md:39` | Adopt | Cheap, and makes an unreadable input visible | One check |
| 14 | A self-contained, compressed context package | multi-model-review | Reject for now | wfctl reviewers read the repository. A package is a second copy that drifts. Revisit only if a sandboxed outside reviewer is adopted | An assembly step |
| 15 | Read code only to verify a named claim | current skill; superpowers | Adopt (already) | Keeps the read bounded | None |
| 16 | A person sets each finding's disposition: fix, needs a decision, accepted risk, or out of scope | red-team `red-team.md:260-266` | Adapt (finding 7) | The only source that says who may accept a risk | New statuses, and a question to a person per accepted BLOCKER |
| 17 | A declined finding isn't raised again unless its evidence changed | BMAD `validate-checks.md:15-16`; compound R29 | Adopt (finding 7) | wfctl's carried IDs already make this possible | One rule |
| 18 | Check a fix landed by fingerprinting the finding's text | compound R30 | Reject | wfctl re-checks each carried finding against hashed inputs, which is stronger | None |
| 19 | At the cap, rule on every open finding and record each ruling | superpowers `fix-loop.md:59-77` | Adapt (finding 10) | Nothing is dropped silently, which is what #905 already does for code review | One table |
| 20 | The reviewer or the author edits the plan until the findings clear | critique; compound; claude-foundry; gstack `autoplan`; OpenAI | Reject | Breaks the split between review and revision, and the loops have no cap | None |
| 21 | The reviewer lists what it set aside, and why | superpowers `code-reviewer.md:43-48` | Adapt (finding 7) | Gives a concern that belongs elsewhere, such as #878, a visible home | One report section |
| 22 | Challenge the plan's scope first: what already solves this, and what is the minimum change | gstack Step 0; foundry over-engineering lens; critique product lens | Adapt (finding 8) | Strengthens rubric lens 8 into a required question | No extra run, more reading of the product direction |
| 23 | Admit an addition only when the work goes wrong without it, or adding it later is expensive | compound `synthesis-and-presentation.md` 3.1b | Adopt (finding 8) | Turns the speculative-abstraction rule into a test | None |
| 24 | Prefer completeness when the agent's extra effort is small | gstack `review-sections.md:550-551` | Reject | Justifies work by agent effort, not product need, and gstack measured no gain | None |
| 25 | Read the plan's complexity table: each violation, why it's needed, and the simpler alternative rejected | Spec Kit `plan-template.md:108-113` | Adopt (finding 8) | It's already in the plan template, and no reviewer reads it today | None |
| 26 | Decide routine questions alone, and ask the user once at the end | gstack `autoplan` | Reject | Irreversibility isn't a criterion, and #874 owns when to ask | None |
| 27 | A decision is worth recording when it's hard to reverse, surprising, and a real trade-off | mattpocock `domain-modeling` | Adapt (finding 7) | A clear test for when a finding needs a maintainer decision rather than a fix | None |
| 28 | An accepted decision isn't reopened without new evidence | compound settled decisions; #874 | Adopt | Matches #874: a reviewer may challenge an accepted decision, not override it | None |
| 29 | Risk keywords pick the lenses, and an agent may add a lens but never drop one | red-team `red-team.md:126-133`; compound `depth.md` | Adapt (finding 9) | The one-way rule is the useful part. The triggers come from #873 | A trigger list to maintain |
| 30 | Cap the findings per lens, or require a minimum number | red-team (5 per lens); `analyze` (50); BMAD (at least 10) | Reject | A cap drops minority findings, and a quota pads | None |
| 31 | Skip plan approval for changes under about 100 lines | BMAD | Reject here | The no-spec route belongs to #382, #681, and #875 | None |
| 32 | Merge findings by union, never by majority | Song 2026; Vallecillos-Ruiz 2025 | Adopt (already) | Reviewers overlap little, and voting amplifies shared errors | None |
| 33 | No discussion or debate step to find defects | Porter 1995 and its replication | Adopt (already) | Meetings added no detection in either study | None |
| 34 | Check plan terms against the project's glossary | mattpocock `domain-modeling` | Adapt | Fold it into lens 3, against the domain page when `design.md` lists contexts | One more file read |
| 35 | Treat reviewed documents as data, and report instructions found in them | gstack `plan-eng-review/SKILL.md:120` | Adopt | A plan input can carry instructions, and this costs one sentence | None |
| 36 | Interview the user before planning | mattpocock `grilling`; gstack `office-hours` | Reject for plan review | Plan review is read-only. Questioning people belongs to the walkthrough under #1037 and #1041 | None |
| 37 | A short index pointing to scoped documents | OpenAI | Adopt (already) | The reviewer reads only the records `design.md` lists | None |
| 38 | Measure added instructions against a baseline without them | Gloaguen 2026; Kapoor 2024 | Adopt for #1038 | Every line added to the rubric is context each run pays for | One comparison per change |
| 39 | Back an advisory rule with a deterministic check | Anthropic playbook | Adopt where a check already reads the artifact | For example, `_plan_review.py` could read the context field from finding 6. No new gate | One reader change per rule |
| 40 | Agents review agents until satisfied, with a person optional | OpenAI | Reject | No cap, and no person's sign-off | None |

#### 5. Reviewer composition: keep one fresh reviewer as the default, and measure a mixed pair

We propose keeping one fresh-context reviewer applying every lens as the default (technique 1), with two changes:

1. Every report says whether the reviewer's context was separate from the planning session (technique 2). Today 31 of 49 reports don't.
2. When a repository configures a second model in `review.commands`, it can add a second reviewer. The two findings lists merge by union (technique 32), and the synthesis may not raise a severity (technique 7).

We didn't choose one reviewer per lens group as the default. Its evidence is mixed, its cost is one full read per reviewer, and wfctl has never run it on a plan, so nothing local supports it either. The skill already permits it, and finding 13 makes it a #1038 variant.

We didn't choose to require a second model. #1039 rules it out, and the one experiment behind it used planted errors in a different task. What that experiment does suggest is the shape to test: one same-model and one cross-model reviewer, compared with two same-model reviewers at the same cost.

Minority findings stay at their own severity, and agreement is recorded as corroboration. That's the current rule, and no source gave a reason to change it.

#### 6. Context sufficiency: a reviewer that couldn't check something says so, and the verdict follows

The issue separates three things the report runs together today:

1. A requirement or decision that's missing from the artifacts. This is a `Missing Information` finding, as it is now.
2. An input the reviewer couldn't read, such as a design record `design.md` names that isn't there, or one it couldn't open.
3. A claim the reviewer couldn't verify, such as how an external tool behaves.

We propose three changes to the report:

1. A `Context` line, `complete` or `incomplete`, after `Reviewed inputs`. `incomplete` names each unreadable input. The reviewer checks every required input is readable before starting (technique 13).
2. A `## Claims not verified` section listing each claim the plan depends on and the reviewer couldn't check, with the check that would settle it (technique 11). A claim there isn't a finding and isn't a pass.
3. When the context is `incomplete`, the verdict is `inconclusive`, never `satisfied` (technique 12). An open BLOCKER still makes the verdict `unsatisfied`, whatever the context. `inconclusive` is the third value the plan review command and `plan-review-severity` already define, though the record is still `proposed`, so no new value is added. Today the command's only `inconclusive` exit, for a missing spec or plan, stops without handing back, which holds the pipeline at plan review. Applying that here would add a gate, so this proposal doesn't. Whether an `inconclusive` review holds the pipeline is #100's decision, and until it decides, the command records the verdict and goes on as it does for any other verdict.

The reviewer retrieves what it can before reporting, within the bounds the skill already sets: the inputs the command names, the records `design.md` lists, and code only to verify a named claim (technique 15). It doesn't widen the read to look thorough. A claim it couldn't check isn't treated as proof of a defect or of a clean review.

D66 shows what this changes. The #407 plan depended on how Claude Code matches a rule ending in `:*`. Under this proposal, that dependency goes in `Claims not verified` unless the reviewer ran a check, and the planning agent or a person sees it before tasks are written.

#### 7. Disposition: separate who found it from who decided what happens to it

The report keeps four fields apart: severity (BLOCKER, MAJOR, MINOR), category (the ten in the skill), status (`open` or `fixed`, set by the reviewer from evidence), and disposition (set by the agent or a person, never the reviewer). Disposition is the new field, and it's empty until someone decides:

1. `fix`: the plan changes, and the next run checks it.
2. `needs decision`: the finding needs a maintainer decision, recorded through #874. A finding qualifies when the choice is hard to reverse, surprising, and a real trade-off (technique 27).
3. `deferred #N`: the work goes to issue N. This is #467's `filed`, using the same name for the same thing.
4. `accepted risk`: someone accepts the risk, with a reason and a scope. An agent may accept a MINOR or a MAJOR within approved policy. Only a person may accept a BLOCKER.
5. `out of scope`: the concern belongs to another step or issue, named.
6. `rejected`: the finding is wrong. As #951 asks of code review, the rejection names the check that settled it. Only a person may reject a BLOCKER.

Four rules go with it:

1. The reviewer never sets a disposition and never marks a finding `fixed` because a disposition says so. An accepted BLOCKER stays `open` with its disposition beside it, so the record shows both. The verdict stays `unsatisfied`. The person records the acceptance with the existing plan sign-off, which is what lets the pipeline move on. wfctl binds a sign-off to the whole of `plan.md`, not to one finding, so a later edit to the plan voids it. A record of acceptance per finding would be a new design decision, and it's left to the maintainer.
2. A finding with a disposition carries forward under its ID, and a later run doesn't raise it again unless its evidence changed (technique 17).
3. When an input changes, a re-review re-checks every finding whose evidence cites it, including dispositioned ones. A disposition on stale evidence is shown as stale.
4. The reviewer lists what it set aside as out of scope and why (technique 21), so a testing concern for #878 doesn't vanish.

This adds no approval authority. An agent's dispositions follow #874 and #873's approved policy, and a sign-off stays where it is.

#### 8. Challenging complexity: the plan justifies what it adds, against the problem it solves

The maintainer asked plan review to challenge the solution against the product problem, the current milestone, the non-goals, and the accepted architecture. Rubric lens 8 already asks whether a smaller design would do. It isn't one of the three required lenses, and the rubric files a speculative improvement it finds as an `Enhancement Suggestion`, so nothing makes the plan answer it.

We propose three changes:

1. Lens 8 runs on every review, and asks one question first: what is the simplest approach that meets the spec, within the milestone and the non-goals, and what does this plan add beyond it (technique 22)?
2. Each addition beyond that approach must point to a requirement, a known future need the repository has written down, or a cost that grows later, such as stored data, a public contract, or security (technique 23). One that points to nothing is a MAJOR `Scope Expansion` finding, not an `Enhancement Suggestion`. The planning agent then justifies it in the plan or removes it.
3. The reviewer reads the plan's complexity table (technique 25) and checks each row names a simpler alternative and why it was rejected.

The product problem, milestone, and non-goals come from #1044's artifacts once they exist. Until then, the reviewer reads `spec.md`'s scope and non-goals and the constitution, and says in the report that no product direction was available. We didn't choose gstack's default of completeness when effort is small (technique 24), because it justifies work by what it costs the agent, not by what the product needs.

#### 9. Review depth by risk is a hook for #873's policy, not a policy of its own

The skill already scales once: the security and reliability lens runs only when the plan touches a trust boundary or irreversible state. #873 owns the shared policy for review depth, and it isn't accepted yet, so this branch defines no levels. It proposes two rules for whatever #873 decides:

1. Depth goes up by a trigger the agent can't remove, and the agent may add one (technique 29). Lowering depth below what a trigger set needs a person.
2. Depth never drops across rounds of one feature. A re-review of a high-risk plan stays at its depth.

A localized change already gets a lighter review from the re-review path, which reads only what changed and what refers to it. Whether that's light enough is a question for #873 and #696.

#### 10. Convergence: stop when the plan is enough, and return to design when one family keeps coming back

The maintainer's direction is to stop when the plan is sufficient and every blocking issue is resolved, to file worthwhile non-blocking improvements, and to return to design when new evidence changes the problem. The cap of 3 stays.

We propose three rules:

1. **Stop on sufficiency.** A run ends the review when its context is `complete`, every BLOCKER is fixed or accepted by a person, and every MAJOR is fixed or has a disposition. A `fix` finding counts only once a run records it `fixed`, and a `needs decision` finding only once its decision is recorded. MINOR findings get a disposition, `deferred #N` or `accepted risk`, rather than another run. In the history, 23 of 32 third runs found no new material finding.
2. **Escalate the approach, not the instance.** When a run finds a new MAJOR or BLOCKER of the same kind as one an earlier run raised and a revision addressed, such as #622's new ways of writing a `gh` command, the finding is marked `needs decision` and asks whether the approach holds. Another revision that patches one more instance isn't the response. The rule uses the #871 families where one fits, and the reviewer's judgment where none does.
3. **At the cap, rule on everything still open.** Each open finding gets a disposition, and the ruling is recorded (technique 19). Reaching the cap means asking why the review didn't converge. It doesn't allow moving on with a BLOCKER no person has accepted.

A fourth round as policy is #1038's to evaluate, as the maintainer said. Common attempt limits are #867's.

#### 11. The adversarial question slot is left for #1041

Lens 3 already asks the reviewer to act as a competent implementer with only the durable artifacts and to find where two implementers would choose differently. #680 proposes adding a forward-running scenario lens. Both need questions, and #1037 says #1041 sets the standard for them, so this branch doesn't define a taxonomy.

The method has one slot for it: after the deterministic checks and before the lenses, the reviewer selects questions from #1041's standard for the plan's highest-risk decisions and behaviors, and answers each against the artifacts. An answer the artifacts can't give is a `Missing Information` finding. #1041's branch had no commits when this was written, so the slot is empty until it does.

#### 12. Worked examples

These walk three real features through the proposed method. The counts come from each feature's scan file.

**A localized change, #828.** The plan adds per-child timings to `wfctl verify`. Two runs found 12 MINOR findings and no BLOCKER or MAJOR. The first 7 were fixed, and a person signed off with 5 open. Under the proposal:

1. One fresh reviewer runs, and the report says so. The reliability half of the security lens applies, since the change runs in the worktree removal hook. No trigger asks for more.
2. Lens 8 asks whether a simpler approach records the same timings. The answer is in the plan, so there's no finding.
3. The 5 open MINOR findings each get `deferred #N` or `accepted risk` with a reason, so the record says what happens to each one. The second run's verdict was already `satisfied`, since only an open BLOCKER fails it. The later sign-off covered a scope change to `plan.md` after run 2, and the proposal doesn't change that.

The proposal costs one more lens question and five dispositions, and it saves no run or sign-off here. What it adds is a decision on each open MINOR finding.

**A high-risk change, #622.** The plan adds a security review panel, and a check in the worktree guard that refuses to open or merge a PR until the panel has reviewed it. It ran 12 times: run 1 found 1 BLOCKER and 5 MAJOR, and new MAJOR findings about unmatched command forms kept appearing through run 10. Under the proposal:

1. The plan touches authorization and an outward action, so the security lens runs, as it does today. If `review.commands` names a second model, a second reviewer runs, and the findings merge by union.
2. Lens 8 asks for the simplest approach that stops an unreviewed PR. Matching command text is one answer, and routing the PR through wfctl is another, which is what #900 now proposes. The plan has to say why it chose the first.
3. Run 2 records run 1's PR-004 fixed and finds PR-019, `gh pr new`, another form the pattern missed. Rule 2 of finding 10 marks it `needs decision`, and the decision is whether text matching can cover every form. The maintainer either accepts the known limit with its scope, which #622 did in the end, or changes the approach.
4. The cap of 3 holds for an unattended run, and everything open at run 3 gets a ruling.

The proposal costs a second reviewer, if one is configured, and one maintainer decision. It moves the decision from after run 12 to run 2.

**A re-review, #679.** The plan adds `review` as a pipeline step. Run 1 found 4 MAJOR and 11 MINOR. Run 2 recorded all 15 fixed and found 6 new MINOR. Run 3 found a new MAJOR in test fixtures that the revised plan relied on. Under the proposal:

1. The re-review works as it does today: diff the plan copy, re-read changed inputs, carry every ID.
2. Each run-2 MINOR gets a disposition or a fix, and a dispositioned one isn't raised again unless its evidence changes.
3. Run 3's MAJOR is about text the revision wrote, so it's a new finding, not a repeat, and rule 2 of finding 10 doesn't apply.
4. If the reviewer reads past the required inputs, it lists what it set aside, such as `tasks.md` (rule 4 of finding 7). `tasks.md` isn't a required input, so the `Context` line stays `complete`.

The proposal changes little here, and that is the point of this example. The re-review path already does most of what the issue asks for.

#### 13. What #1038 should compare, and what stays pending

Whether any proposal here finds more defects, or the same defects for less, isn't known. This file asserts no effectiveness result. #1038 owns the replay protocol, the reference set, and the cost measures, and this branch builds no second dataset.

These are the variants we propose for #1038's comparison, each changing one thing from the one before:

| Variant | Change | What it isolates |
| --- | --- | --- |
| P0 | The current skill, unchanged | The baseline |
| P0r | P0 run twice, findings merged by union | The retry baseline from Kapoor: whatever a panel adds has to beat this at the same cost |
| P1 | P0 with findings 6, 7, 8, and 10 | The report and rubric changes, with one reviewer |
| P2 | P1 with one reviewer per lens group | Splitting lenses across reviewers |
| P3 | P1 with a second reviewer on another model | Model diversity, against P0r at equal calls |
| P4 | P1 with #1041's questions in the slot from finding 11 | The question standard, once it exists |

The cases should come from frozen plan artifacts on `specs-trunk`, which hold the plan each review read:

1. #407 and D66, #799 and D64, and #740 and D60, where a plan review ran and a defect still escaped. These are the only plan-stage cases with a known miss.
2. #622, where new material findings kept appearing late. This tests whether a variant finds them in run 1 and whether rule 2 of finding 10 fires.
3. #679 and #680's missed loop, already on #1038's list.
4. At least two localized features with no known defect, such as #828, as controls for false alarms.
5. A sealed holdout, chosen by #1038, that no variant is tuned on.

The measures are #1038's: validated material findings per run, findings on controls, missed known defects, runs to sufficiency, and tokens and time where the host reports them. Missing token data is recorded as unknown, not estimated. The budget is three repeats per variant on the calibration cases, as #1038 proposes, before any holdout run. A maintainer-approved minimum effect is set before the holdout.

#### 14. What each proposal costs

#1039 asks for each recommendation's cost in rounds and context. No plan review has recorded tokens, so the costs below are counted in runs, reviewers, and reads, which is what the history can support.

| Proposal | Rounds | Context per run | A person's time |
| --- | --- | --- | --- |
| Report says whether the reviewer was independent (finding 5) | None | One line | None |
| Optional second reviewer on another model (finding 5) | None | One more full read of every input | None |
| `Context` line, unreadable inputs, claims not verified (finding 6) | Sometimes one more run, after retrieval | A readability check and one section | None |
| Dispositions (finding 7) | Fewer: MINOR findings stop driving runs | One field per finding | One decision per accepted BLOCKER or `needs decision` |
| Lens 8 on every run, the addition test, the complexity table (finding 8) | None | The plan's complexity table, and #1044's artifacts once they exist | None |
| Depth triggers (finding 9) | None | Lenses the trigger adds | Lowering depth below a trigger |
| Stop on sufficiency, escalate a repeated family, rule at the cap (finding 10) | Fewer: 23 of 32 third runs found nothing new | None | One decision per escalated family |
| Question slot (finding 11) | Unknown until #1041 | Unknown until #1041 | None in unattended runs |

Findings 5 and 9 add a full read or a lens, and both are optional or triggered. Findings 6, 7, and 8 add a section, a field, or a table read on every run. The ones that save runs are findings 7 and 10. Whether the savings are real is #1038's to measure.

#### 15. Testing adequacy is in the plan review command today, and #1039 puts it with #878

#1039 says the plan-review skill judges whether the plan is coherent, implementable, consistent with accepted decisions, and verifiable, and that #878 judges testing adequacy. The `/plan-review` command already grades `test-plan.md` with the verification lens and writes its `Assessment` section. That started with #877, before #878 had a design.

This branch leaves the rubric's verification lens as it is and adds no testing criteria. Whether the `Assessment` moves to #878's review or stays where it is, with #878 extending it, is a boundary decision. #878's own scope says to extend the existing plan-review mechanism where appropriate. These are the options for the maintainer:

1. Keep the `Assessment` in `/plan-review`, and have #878 define its criteria. This changes nothing until #878 lands.
2. Move the `Assessment` to #878's review once it exists, and leave plan review asking only whether the plan's behavior is verifiable.

The first option needs no change now, and it's where things stay until the maintainer decides.

### Follow-ups

No issue is filed from this branch. #1040 says implementation issues come only after the maintainer accepts the method. Once accepted, each finding from 5 to 10 is one change to the skill, its rubric, its report format, or the command, and the source notes take the source table from finding 3. Four techniques marked adopt or adapt belong to none of those findings, so each is a change of its own: 28 (an accepted decision isn't reopened without new evidence), 34 (plan terms checked against the glossary), 35 (reviewed documents treated as data), and 39 (an advisory rule backed by a deterministic check).
