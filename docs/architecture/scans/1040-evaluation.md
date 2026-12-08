# Evaluation scan for #1040

This is an `evaluation`, the kind of scan file written when a branch runs no pipeline step. It compares wfctl's plan review with its original goals, with what its own history shows, and with the plan-review techniques in 13 upstream projects and 10 published sources, one of which wasn't read. It marks each technique adopt, adapt, or reject, and proposes a method for the maintainer to accept, change, or reject under #1039. The coverage rows below come from the four research areas and the deliverables in #1040, and from the maintainer's comments on #1039 and #1040. They were written down before any source was read. Findings 5 to 10 and 13 name the alternatives they were chosen over, and finding 15 records where the maintainer put testing adequacy.

Nothing here changes the skill or wfctl's code. #1039 says skill changes wait until the maintainer accepts the method, so every change below is a proposal. None of them requires a second model, and none lets an agent waive a review: what an agent may accept stays within approved policy, and the rest goes to a person. Finding 6 proposes that the pipeline hold on two more cases the way it already holds on an open BLOCKER, and leaves to #100 both that call and how a person records a ruling. Whether any proposal finds more defects than the current skill is unknown. That's #1038's question, and finding 13 hands it the variants and the cases.

## Session 2026-12-08

- Verdict: satisfied
- Scope: the `plan-review` skill, its rubric, report format, and source notes, and the `/plan-review` command, at `c7a07390`. All 53 plan-review scan files on `specs-trunk`, holding 185 review runs. The #871 defect catalog. 13 upstream repositories pinned to a commit, and 10 articles and papers, cited by version, date, or journal issue, 9 of them read.
- Ran against: every plan review run in wfctl from 2026-09-27 to 2026-12-06, and the upstream sources as of 2026-12-08.
- Detail: this branch ran no pipeline step, so everything the evaluation established is in this file.

**wfctl's plan review is ahead of every upstream source on binding a review to its inputs and carrying findings across rounds, and behind several of them on three things.** It has no way to say a review was incomplete apart from a missing spec or plan, no disposition between `open` and `fixed`, and no required challenge of the plan's complexity against the problem it solves. Each of those three has a working model upstream, and each fits inside the current skill without a new step. Its history also shows something no upstream source can: in 185 runs over 53 features, two thirds of the BLOCKER and MAJOR findings came in the first run, and every run that records its reviewers was one agent applying the lenses in sequence. No report records an independent panel or a second model reviewing a wfctl plan. As a result, the question the issue opens with, whether several reviewers find different material defects, has no local evidence, and the only external evidence is one preprint on planted errors.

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
| K | Adversarial questions, filled from #1041's standard | Deferred: #1041's standard is proposed in PR #1051 and isn't accepted yet, so this branch leaves the slot (finding 11) |
| L | Worked examples of a localized change, a high-risk change, and a re-review | Resolved (finding 12) |
| M | Candidate variants, cases, and a budget for #1038 | Resolved as a proposal (finding 13) |
| N | Whether any variant finds more defects, and at what cost | Deferred: pending #1038 (finding 13) |
| O | The cost of each proposal, in rounds and in context | Resolved (finding 14) |
| P | Where plan review stops and #878's testing assessment starts | Resolved: the maintainer chose to move the assessment to #878 (finding 15) |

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

#### 2. Two thirds of the material findings come in the first run, and every recorded review was one agent

`specs-trunk` holds 53 plan-review scan files, with 185 review runs from 2026-09-27 to 2026-12-06. Between them, they hold 934 distinct findings: 25 BLOCKER, 219 MAJOR, and 690 MINOR. A finding is counted once, in the run where its ID first appears as open.

A feature ran a median of 3 reviews, and 21 of the 53 ran 4 or more. The longest was #622, with 12. The cap of 3 stops only an auto-approved run, so an attended run can go further, and so can one where a person turned auto-approve on again after the cap.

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

Every one of the 49 reports that records its reviewers says the lenses ran in sequence in one agent. 18 of them say that agent had a fresh context, and 31 don't say. The other 4 reports don't record their reviewers. So no report records an independent panel or a second model, though the history can't rule out that one ran.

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
| `obra/superpowers` | `22f0b463` | MIT | Had a subagent plan reviewer, cut its loop from 5 rounds to 3 in v5.0.4, and replaced it with the author's self-review checklist in v5.0.6. Plans now get that self-review and a person's review | Its release notes say the subagent loop "doubled execution time (~25 min overhead) without measurably improving plan quality", and that regression testing across 5 versions with 5 trials each showed identical quality scores with or without it (v5.0.6). The notes don't define the score or publish the data |

Two findings in that table bear on the maintainer's preliminary reading of gstack, and both readings hold at `ae798869`:

1. `plan-eng-review/sections/review-sections.md:550-551` says "Prefer completeness when a shortcut saves only CC+gstack minutes. Boil the ocean." The justification is the agent's effort, not the product's need. The same skill also asks for the minimum change and challenges scope creep, so completeness applies inside an accepted scope, but nothing in it tests that scope against a milestone or a non-goal.
2. `autoplan/SKILL.md:73` decides "routine questions via the 6 principles" and surfaces matters of taste at one final gate. It never decides alone when both reviewers say the user's stated direction is wrong (`:105`). Irreversibility isn't one of its criteria. Its bound is blast radius: fewer than 5 files and under a day.

gstack's README is candid about this: "The plan reviews have not shown a measured gain yet, and the tests so far left them little room to show one" (`README.md:131`). Its separate evaluation repository, `garrytan/gstack-evals`, reports +0.0 points for `plan-ceo-review` on Opus 5.5 and on GPT-6.1 Sol. The metric asks whether the review named the issue that later decided the plan, and the judge was checked only against labels other models made.

The published sources:

| Source | Version | What it found | Limits |
| --- | --- | --- | --- |
| Song, "When Does a Second Model Help? Cross-Model Review in LLM Verification", arXiv:2610.01471 | v2, 2026-10-06 | Over 30 artifacts with 150 planted errors, a top-tier second model wasn't significantly better than the same model in a fresh session. The two found partly different errors (Jaccard 41.2%). One same-model and one cross-model review caught 56.7% against 42.7% for two same-model reviews | One author, planted errors, preprint. Read at the abstract level |
| Vallecillos-Ruiz, Hort, Moonen, "Wisdom and Delusion of LLM Ensembles for Code Generation and Repair", arXiv:2510.21513 | v2, 2025-10-30 | Choosing an answer by consensus amplifies common wrong outputs. Choosing by diversity reaches up to 95% of the ensemble's ceiling | Code generation and repair, not review. Abstract only |
| Gloaguen et al., "Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?", arXiv:2602.11988 | v3, 2026-09-29 | Context files don't generally improve task success and raise inference cost by over 20%. Developer-written files did better than generated ones | Python repositories, issue resolution, four agent and model pairs. Says nothing about review skills |
| Kapoor et al., "AI Agents That Matter", arXiv:2407.01502 | v1 | Accuracy has to be reported with cost, against simple baselines. Retrying a strong model matched elaborate agents at a fraction of the cost | Code generation, where tests verify the answer. Plan review has no such check |
| Basili et al., "The empirical investigation of perspective-based reading", Empirical Software Engineering 1(2), 1996 | | Teams reading by assigned perspectives covered more of the document than with their usual technique | Abstract only. Later work found perspectives overlap less than expected, and multiple perspectives don't always beat one |
| Porter, Votta, Basili, IEEE TSE 21(6), 1995 | | Scenario-based inspection found more faults than checklists or ad hoc reading. Meetings added no detection | Abstract only. Student subjects. The 1997 replication by Fusaro et al. found no scenario advantage |
| Martin and Tsai, "N-Fold inspection", CACM 33(2), 1990 | | Independent teams inspecting the same document catch different faults | Not read; paywalled |
| OpenAI, "Harness engineering: leveraging Codex in an agent-first world" | 2026-02-11 | A short index file pointing to scoped docs worked better than one large instruction file. Agents review agents until satisfied | One team's account, no controlled measure |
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
| 10 | The reviewer reports whether its context was sufficient, and the run doesn't continue when it wasn't | multi-model-review `apply-review.md:27, 42-48` | Adapt (finding 6) | The skill has no incomplete outcome beyond a missing spec or plan | One report field, and sometimes one more run after retrieval |
| 11 | A claim the reviewer couldn't verify goes in its own list | superpowers task reviewer | Adopt (finding 6) | Separates "not checked" from "checked and clean" | One report section |
| 12 | A review that didn't complete is never recorded as clean | gstack `review-sections.md:1212, 1231` | Adopt | Matches #100's direction for inconclusive evidence | None |
| 13 | Check every input is readable before the review starts | compound `SKILL.md:39` | Adopt | Cheap, and makes an unreadable input visible | One check |
| 14 | A self-contained, compressed context package | multi-model-review | Reject for now | wfctl reviewers read the repository. A package is a second copy that drifts. Revisit only if a sandboxed outside reviewer is adopted | An assembly step |
| 15 | Read code only to verify a named claim | current skill; superpowers | Adopt (already) | Keeps the read bounded | None |
| 16 | A person sets each finding's disposition: a spec fix, a new open question, accepted risk, or out of scope | red-team `red-team.md:257-266` | Adapt (finding 7) | The only source that says who may accept a risk | A new disposition field, and a person's decision per BLOCKER not fixed and per security finding not fixed |
| 17 | A declined finding isn't raised again unless its evidence changed | BMAD `validate.md:16`; compound R29 | Adopt (finding 7) | wfctl's carried IDs already make this possible | One rule |
| 18 | Check a fix landed by fingerprinting the finding's text | compound R30 | Reject | wfctl re-checks each carried finding against hashed inputs, which is stronger | None |
| 19 | At the cap, rule on every open finding and record each ruling | superpowers `fix-loop.md:59-77` | Adapt (finding 10) | Nothing is dropped silently, which is what #905 already does for code review | One table |
| 20 | The reviewer or the author edits the plan until the findings clear | critique; compound; claude-foundry; gstack `autoplan`; OpenAI | Reject | Breaks the split between review and revision, and the loops have no cap | None |
| 21 | The reviewer lists what it set aside, and why | superpowers `code-reviewer.md:43-48` | Adapt (finding 7) | Gives a concern that belongs elsewhere, such as #878, a visible home | One report section |
| 22 | Challenge the plan's scope first: what already solves this, and what is the minimum change | gstack Step 0; foundry over-engineering lens; critique product lens | Adapt (finding 8) | Strengthens rubric lens 8 into a required question | No extra run, more reading of the product direction |
| 23 | Admit an addition only when the work goes wrong without it, or adding it later is expensive | compound `synthesis-and-presentation.md` 3.1b | Adopt (finding 8) | Turns the speculative-abstraction rule into a test | None |
| 24 | Prefer completeness when the agent's extra effort is small | gstack `review-sections.md:550-551` | Reject | Justifies work by agent effort, not product need, and gstack measured no gain | None |
| 25 | Read the plan's complexity table: each violation, why it's needed, and the simpler alternative rejected | Spec Kit `plan-template.md:106-113` | Adopt (finding 8) | It's already in the plan template, and no reviewer reads it today | None |
| 26 | Decide routine questions alone, and ask the user once at the end | gstack `autoplan` | Reject | Irreversibility isn't a criterion, and #874 owns when to ask | None |
| 27 | A decision is worth recording when it's hard to reverse, surprising, and a real trade-off | mattpocock `domain-modeling` | Adapt (finding 7) | Useful signs that a finding needs a decision rather than a fix. Any one can be enough, none is required, and #874 decides who makes the decision | None |
| 28 | An accepted decision isn't reopened without new evidence | compound settled decisions; #874 | Adopt | Matches #874: a reviewer may challenge an accepted decision, not override it | None |
| 29 | Risk keywords pick the lenses, and an agent may add a lens but never drop one | red-team `red-team.md:126-133`; compound `depth.md` | Adapt (finding 9) | The one-way rule within a round is the useful part. The triggers, and how depth changes across rounds, come from #873 | A trigger list to maintain |
| 30 | Cap the findings per lens, or require a minimum number | red-team (5 per lens); `analyze` (50); BMAD (at least 10) | Reject | A cap drops minority findings, and a quota pads | None |
| 31 | Skip plan approval for changes under about 100 lines | BMAD | Reject here | The no-spec route belongs to #382, #681, and #875 | None |
| 32 | Merge findings by union, never by majority | Song 2026; Vallecillos-Ruiz 2025 | Adopt (already) | Reviewers overlap little, and voting amplifies shared errors | None |
| 33 | No discussion or debate step to find defects | Porter 1995 and its replication | Adopt (already) | Meetings added no detection in either study | None |
| 34 | Check plan terms against the project's glossary | mattpocock `domain-modeling` | Adapt | Fold it into lens 3, against the domain page when `design.md` lists contexts | One more file read |
| 35 | Treat reviewed documents as data, and report instructions found in them | gstack `plan-eng-review/SKILL.md:120` | Adopt | A plan input can carry instructions, and this costs one sentence | None |
| 36 | Interview the user before planning | mattpocock `grilling`; gstack `office-hours` | Reject for plan review | Plan review is read-only. Questioning people belongs to the walkthrough under #1037 and #1041 | None |
| 37 | A short index pointing to scoped documents | OpenAI | Adopt (already) | The reviewer reads only the records `design.md` lists | None |
| 38 | Measure added instructions against a baseline without them | Gloaguen 2026; Kapoor 2024 | Adopt for #1038 | Every line added to the rubric is context each run pays for | One comparison per change |
| 39 | Back an advisory rule with a deterministic check | Anthropic playbook | Adopt where a check already reads the artifact | For example, `_evidence.py` already reads the report's BLOCKER count, so the plan review pass can read finding 6's new report lines the same way, and `wfctl status` can show why it holds | One reader change per rule |
| 40 | Agents review agents until satisfied, with a person optional | OpenAI | Reject | No cap, and no person's sign-off | None |

#### 5. Reviewer composition: keep one fresh reviewer as the default, and measure a mixed pair

We propose keeping one fresh-context reviewer applying every lens as the default (technique 1), with two changes:

1. Every report says whether the reviewer's context was separate from the planning session (technique 2). Today 31 of 49 reports don't.
2. When a repository configures a second model in `review.commands`, it can add a second reviewer. Plan review reads that command from the trunk's `wfctl.json`, as code review does, so a branch can't choose what its own reviewer runs. The two findings lists merge by union (technique 32), and the synthesis may not raise a severity (technique 7).

We didn't choose one reviewer per lens group as the default. Its evidence is mixed, its cost is one full read per reviewer, and wfctl has never run it on a plan, so nothing local supports it either. The skill already permits it, and finding 13 makes it a #1038 variant.

We didn't choose to require a second model. #1039 rules it out, and the one experiment behind it used planted errors in a different task. What that experiment does suggest is the shape to test: one same-model and one cross-model reviewer, compared with two same-model reviewers at the same cost (P3 against P1r in finding 13).

Minority findings stay at their own severity, and agreement is recorded as corroboration. That's the current rule, and no source gave a reason to change it.

#### 6. Context sufficiency: a reviewer that couldn't check something says so, and the verdict follows

The issue separates three things the report runs together today:

1. A requirement or decision that's missing from the artifacts. This is a `Missing Information` finding, as it is now.
2. An input the reviewer couldn't read, such as a design record `design.md` names that isn't there, or one it couldn't open.
3. A claim the reviewer couldn't verify, such as how an external tool behaves.

We propose three changes to the report:

1. A `Context` line, `complete` or `incomplete`, after `Reviewed inputs`. `incomplete` names each unreadable input. The reviewer checks every required input is readable before starting (technique 13).
2. A `## Claims not verified` section listing each claim the plan depends on and the reviewer couldn't check, with the check that would settle it (technique 11). A claim there isn't a finding and isn't a pass.
3. Each claim in that section is marked consequential when the plan's approach doesn't work if the claim is false, and minor otherwise. The reviewer also marks a claim `security` when it's about a trust boundary, authorization, or a security control, the same subject rule 3 of finding 7 uses for a finding. A `security` claim always counts as consequential. The reviewer sets both marks, not the planning agent, since the planning agent is the one that tries to settle the claim.

The report and the scan file then keep four things apart, since each answers a different question:

1. **Context** is `complete` or `incomplete`. It says whether the reviewer could read every required input.
2. **Claims** are verified or listed in `Claims not verified`. A plan can have complete context and still rest on a claim nobody checked, such as how an external tool behaves.
3. **The verdict** is `satisfied`, `unsatisfied`, or `inconclusive`. The command writes it into the scan file, not the report, since the skill keeps every verdict out of the report. Today the command derives it from open BLOCKERs and from a missing `spec.md` or `plan.md`. Under the proposal, an open BLOCKER makes it `unsatisfied`, whatever else holds. Otherwise, incomplete context or any unverified consequential claim makes it `inconclusive`, never `satisfied` (technique 12). Minor unverified claims are listed and leave the verdict alone. An `inconclusive` verdict isn't a BLOCKER finding. A BLOCKER names a defect the reviewer found, while `inconclusive` says the evidence wasn't enough to tell. The report keeps the two apart so a later look at how the method performs, under #1055, can count each one.
4. **Authorization to proceed** isn't the reviewer's to give. Today the pipeline proceeds when the review leaves no BLOCKER open, or when a plan sign-off accepts the plan as it is. #100 decides who may authorize going on past an `inconclusive` verdict, and #874 decides when the agent escalates to a person.

`inconclusive` is the third value the plan review command and `plan-review-severity` already define, though the record is still `proposed`, so no new value is added.

We propose that an `inconclusive` verdict holds the pipeline at plan review the way an open BLOCKER does. Today it doesn't. `_evidence.py` holds the plan review pass only while the report counts an open BLOCKER. It checks that the scan file has a `- Verdict:` line with one of the three values, but never acts on the value. Today's only `inconclusive` review, one missing `spec.md` or `plan.md`, holds anyway, since its report writes no counts. The causes this finding adds, incomplete context and unverified claims, would leave the BLOCKER count at 0, so the pass would read done and the pipeline would go on to tasks. Under the proposal:

1. The pass reads three more things from the report, next to the BLOCKER count it reads today: the `Context` line, the number of consequential claims in `Claims not verified`, and the number of open security findings that no person has ruled on. Any of them makes the pass read not done. A report from the changed skill that is missing the `Context` line or the `Claims not verified` section holds the pass too, the way a missing BLOCKER count does today. A report written before the change has neither, so the reader needs a way to tell the two apart, such as a format line the changed skill writes. Without one, every feature already past plan review would go back to it. A report without the format line is read as it is today, the way the scan reader already lets an older feature's scan pass. Reading the report rather than the scan file's verdict also avoids a second problem: the scan file holds every review's verdict, and today's check finds the first one, which is the oldest.
2. The command's mode table gets a row for this case that picks revise mode, as it does for an open BLOCKER. Like the BLOCKER rows, it runs section 1's input check first, so a retrieved input sends the next run to review mode. In revise mode, the planning agent tries to settle the verdict. It retrieves the missing input when it can, or investigates another approach. When it runs a check, it writes the check and its result into `plan.md`, so the next run has the result to read, and the changed plan sends that run to review mode. Each review run counts toward the cap of 3.
3. The reviewer can't run a check itself, since it's read-only. It marks a claim verified from evidence it can read within the bounds below, such as code in the repository. It may mark a non-security claim verified from the result the planning agent wrote into `plan.md`. A `security` claim needs evidence the planning agent didn't supply. That's either code the branch hasn't changed since it left the `main` trunk, or a source the reviewer obtained independently, such as a provider's official documentation retrieved from where the provider publishes it. Anything the planning agent supplied counts as its own account, since the reviewer can't tell it apart from the agent's assumptions: anything the branch added, such as a comment, a test, or a local copy of documentation, anything in the spec folder, which the agent commits to `specs-trunk` itself, and any source the agent cites, unless the reviewer retrieves it from its publisher. For example, if a plan adds a bank integration that relies on the bank's authorization contract, the reviewer can verify the claim from the bank's published API documentation without asking a person. The reviewer needs a read-only `git diff` against the trunk to tell unchanged code from changed code, which the command doesn't grant today. Which sources count as independent, and how the reviewer obtains them, is for #100 and #874 to set.
4. Some causes are outside what the planning agent can fix, such as an input it can't read, or a `security` claim that nothing but its own account supports. The command sends those to a person, as it already does for a finding whose cause is outside `plan.md`.
5. At the cap, the pass is still outstanding, so the existing cap check turns auto-approve off on the next resume, and a person rules on each claim still unverified. The agent gets no ruling at the cap, because the cap check runs before it could make one.

The same hold applies to a security finding that is still open and that no person has ruled on (rule 3 of finding 7). It reuses the hold, hand-back, and rerun loop wfctl already runs for an open BLOCKER, which `check-rework-loop.md` (#532) describes and is still proposed, so it adds no new kind of gate. It also follows `promised-evidence-blocks-on-silence.md`, which is still proposed: plan review is evidence the pipeline asks for, so an inconclusive result blocks rather than proceeds. Holding on the verdict is still #100's call, since #100 decides how every gate treats inconclusive evidence, so this proposal is an input to #100 rather than a change to make on its own. `wfctl status` shows why the pass holds, read from the same report lines, and the PR body names the verdict, so a held review doesn't read as an open BLOCKER (technique 39).

How a ruling is recorded, and how wfctl tells a person's ruling from the agent's, is also #100's to define. Today two commands get past the plan review pass, and any agent can run either one without the user's approval. A person records a ruling with the plan sign-off (`wfctl step sign-off`). Declaring that the pass doesn't apply (`wfctl step none plan.plan-review`) also clears it, and needs only a reason. So "only a person" in findings 7 and 10 has nothing enforcing it yet, and #100's answer has to cover both commands. For example, declaring the pass doesn't apply shouldn't clear an open BLOCKER, an `inconclusive` verdict, or an open security finding. The report and the dispositions file, both of which the planning agent can edit, hold the security marks, the dispositions, the `Context` line, and the `Claims not verified` list. A reviewer that ran in the planning session can leave a security mark off, and an agent can write wfctl's state folder directly. #100's answer has to cover all of these. Declaring that the whole change needs no spec (`wfctl spec none`) removes the plan step altogether, and its reason reaches a person only in the PR body. The answer shouldn't depend on one agent host's permission prompt, since wfctl supports several agents.

We didn't choose to leave the verdict advisory, showing it in `wfctl status` and the PR body and holding nothing. Under auto-approve, a run would then go on to tasks with a security claim nobody checked, which is what D66 below shows.

The reviewer retrieves what it can before reporting, within the bounds the skill already sets: the inputs the command names, the records `design.md` lists, and code only to verify a named claim (technique 15). It doesn't widen the read to look thorough. A claim it couldn't check isn't treated as proof of a defect or of a clean review.

D66 shows what this changes. The #407 plan depended on how Claude Code matches a rule ending in `:*`. Under this proposal, that dependency goes in `Claims not verified` unless the reviewer verified it from evidence it can read. The rule the plan adds doesn't work if the claim is false, so the claim is consequential, and the verdict is `inconclusive` even though every input was readable. The claim is about an `ask` rule, which is a security control, so the reviewer marks it `security`. No code in the repository shows how Claude Code matches the rule. Claude Code's documentation, retrieved by the reviewer from where Anthropic publishes it, settles the claim only if it says how a `*` in the middle of a rule is matched. Otherwise nothing the reviewer may accept settles the claim, and it goes to a person under item 4 above and rule 3 of finding 7, without spending more rounds. A copy of the documentation the planning agent supplies doesn't settle it, and neither does a check the agent runs, which could share the plan's wrong assumption about how Claude Code matches the rule. Running a command the rule should stop isn't a safe check either, since a broken rule lets the command run with nobody asked.

#### 7. Disposition: separate who found it from who decided what happens to it

The report keeps four fields apart: severity (BLOCKER, MAJOR, MINOR), category (the ten in the skill), status (`open` or `fixed`, set by the reviewer from evidence), and disposition (set by the agent or a person, never the reviewer). Disposition is the new field. It's empty until someone decides, and it records who set it, the agent or a person.

Dispositions don't go in the report. The reviewer rewrites the report on every review, a revise run may not touch it, and the cap counts every change to the report as a review, so a disposition written there would spend one of the 3 rounds. They go in a separate dispositions file in the spec folder, keyed by finding ID. The next review reads it, and the cap doesn't count changes to it. That file is new stored state, so the change that implements this finding decides its format. The dispositions are:

1. `fix`: the plan changes, and the next run checks it.
2. `needs decision`: the finding asks whether a decision behind the plan, or the plan's approach, should change, rather than asking for a local fix. Who makes the decision is #874's to set. The agent investigates the alternatives and decides when approved project guidance settles the question, and goes to a person when it doesn't, under the rules #874 sets. On a BLOCKER or a security finding, a decision that doesn't end in a fix goes to a person (rules 2 and 3 below). Signs that a person is needed include a choice that is hard to reverse, a surprising one, a real trade-off, a consequence for cost or architecture, and a business rule outside the agent's authority. Any one of them can be enough, and no one of them is required (technique 27).
3. `deferred #N`: the work goes to issue N. This is the disposition #467 calls `filed`.
4. `accepted risk`: someone accepts the risk, with a reason and a scope. An agent may accept a MINOR or a MAJOR within approved policy, except a security finding (rule 3 below).
5. `out of scope`: the concern belongs to another step or issue, named.
6. `rejected`: the finding is wrong. As #951 asks of code review, the rejection names the check that settled it.

Six rules go with it:

1. Related MINOR findings can share one disposition, such as `PR-031 - PR-036: accepted risk, wording only`, and one `deferred #N` issue can carry several of them. A security MINOR isn't grouped, since rule 3 gives its disposition to a person. The history has 690 MINOR findings, 74% of all 934, and a disposition per line or an issue per finding would replace extra review runs with paperwork.
2. The reviewer never sets a disposition and never marks a finding `fixed` because a disposition says so. An accepted BLOCKER stays `open` in the report, with its disposition in the dispositions file, so the record shows both, and the verdict stays `unsatisfied`. The agent may fix a BLOCKER or mark it `needs decision`. Every other outcome on a BLOCKER is a person's call, including `deferred #N` and `out of scope`. Today the person records it with the plan sign-off, which lets the pipeline move on, and finding 6 says why that isn't yet enough to show a person made the call. wfctl binds a sign-off to the whole of `plan.md`, not to one finding, so a later edit to the plan voids it. A record of acceptance per finding would be a new design decision, and it's left to the maintainer.
3. A security finding is one about a trust boundary, authorization, or a security control, whichever lens raised it. That covers every finding from lens 6, and a lens 5 finding about whether a destructive action is authorized. The agent may fix a security finding or mark it `needs decision`. A decision on it that doesn't end in a fix, and every other disposition, is a person's call, including `deferred #N`, `out of scope`, and `rejected`. Until a person settles it, the pipeline holds at plan review (finding 6). The rule is modelled on `wfctl review agent-sign-off`, which refuses whenever the security review group reports a finding in its latest run. This rule extends it from the security group to a security subject raised by any lens. So the rule can be checked, the reviewer marks each security finding as one, which is one more field in the report, and the disposition says who set it.
4. A finding with a disposition carries forward under its ID, and a later run doesn't raise it again unless its evidence changed (technique 17).
5. When an input changes, a re-review re-checks every finding whose evidence cites it, including dispositioned ones. A disposition on stale evidence is shown as stale.
6. The reviewer lists what it set aside as out of scope and why (technique 21), so a testing concern for #878 doesn't vanish.

This adds no approval authority. An agent's dispositions follow #874 and #873's approved policy, and a sign-off stays where it is.

#### 8. Challenging complexity: the plan justifies what it adds, against the problem it solves

The maintainer asked plan review to challenge the solution against the product problem, the current milestone, the non-goals, and the accepted architecture. Rubric lens 8 already asks whether a smaller design would do. It isn't one of the three required lenses, and the rubric files a speculative improvement it finds as an `Enhancement Suggestion`, so nothing makes the plan answer it.

We propose three changes:

1. Lens 8 runs on every review, and asks one question first: what is the simplest approach that meets the spec, within the milestone and the non-goals, and what does this plan add beyond it (technique 22)?
2. Each addition beyond that approach must point to a requirement, a known future need the repository has written down, or a cost that grows later, such as stored data, a public contract, or security (technique 23). One that points to nothing is a MAJOR `Scope Expansion` finding, not an `Enhancement Suggestion`. The planning agent then justifies it in the plan or removes it.
3. The reviewer reads the plan's complexity table (technique 25) and checks each row names a simpler alternative and why it was rejected.

The product problem, milestone, and non-goals come from #1044's artifacts once they exist. Until then, the reviewer reads `spec.md`'s scope and non-goals and the constitution, and says in the report that no product direction was available. We didn't choose gstack's default of completeness when effort is small (technique 24), because it justifies work by what it costs the agent, not by what the product needs.

#### 9. Review depth by risk is a hook for #873's policy, not a policy of its own

The skill already scales once: the security and reliability lens runs only when the plan touches one of the triggers the skill lists, such as a trust boundary, authorization, destructive operations, or irreversible migrations. #873 owns the shared policy for review depth, and it isn't accepted yet, so this branch defines no levels. It proposes one rule for whatever #873 decides: a trigger in the plan as it stands raises the depth, the agent can't remove a trigger that applies, and it may add one (technique 29).

How depth changes across rounds is #873's too. A revision can lower the risk. For example, if the reviewer challenges a new architectural boundary and the planning agent replaces it with a localized fix, the trigger the boundary set no longer applies to the current plan. Keeping the full depth for every later round would spend review on risk the plan no longer carries, which works against proportional rigor. Who confirms that the risk went down, and on what criteria, is for #873 to set.

A localized change already gets a lighter review from the re-review path, which reads only what changed and what refers to it. Whether that's light enough is a question for #873 and #696.

#### 10. Convergence: stop when the plan is enough, and return to design when one family keeps coming back

The maintainer's direction is to stop when the plan is sufficient and every blocking issue is resolved, to file worthwhile non-blocking improvements, and to return to design when new evidence changes the problem. The cap of 3 stays.

We propose three rules:

1. **Stop on sufficiency.** A run ends the review when its context is `complete`, every consequential claim is verified, every BLOCKER and every security finding is fixed or has a person's disposition, and every other MAJOR is fixed or has a disposition. A `fix` finding counts only once a run records it `fixed`, and a `needs decision` finding only once its decision is recorded. MINOR findings get a disposition, `deferred #N` or `accepted risk`, singly or as a group, rather than another run. In the history, 23 of 32 third runs found no new material finding. The pipeline holds only on an open BLOCKER, an `inconclusive` verdict, or an open security finding that no person has ruled on (finding 6). A MAJOR or MINOR finding without a disposition doesn't hold it unless it's a security finding, so the agent follows this rule, and a finding it left without one has no entry in the dispositions file.
2. **Reconsider the approach, not the instance.** When a run finds a new MAJOR or BLOCKER of the same kind as one an earlier run raised and a revision addressed, such as #622's new ways of writing a `gh` command, the reviewer says so in the finding, such as `Repeats PR-004, family P1`. The agent then marks the finding `needs decision`, which asks whether the approach holds, since the reviewer never sets a disposition (finding 7). Another revision that patches one more instance isn't the response. The agent investigates the alternatives and settles the approach itself when approved project guidance gives enough direction, and goes to a person when it doesn't, under the rules #874 sets. On a BLOCKER or a security finding, a decision that doesn't end in a fix goes to a person (rules 2 and 3 of finding 7). The reviewer uses the #871 families where one fits, and its own judgment where none does.
3. **At the cap, rule on everything still open.** Each open finding gets a disposition. Each consequential claim still unverified holds the pass, so the cap check turns auto-approve off and a person rules on it (finding 6). If #874 later lets the agent rule on some of these claims, the ruling has to come before the cap check runs, which changes the command's order. A claim the reviewer marked `security` follows rule 3 of finding 7, and only a person settles it. Every ruling is recorded (technique 19). Reaching the cap means asking why the review didn't converge. It doesn't allow moving on with an open BLOCKER, an open security finding, or an unverified security claim that no person has ruled on. The pipeline holds on each of them (finding 6), so at the cap the existing cap check turns auto-approve off, and a person decides.

A fourth round as policy is #1038's to evaluate, as the maintainer said. Common attempt limits are #867's.

#### 11. The adversarial question slot is left for #1041

Lens 3 already asks the reviewer to act as a competent implementer with only the durable artifacts and to find where two implementers would choose differently. #680 proposes adding a forward-running scenario lens. Both need questions, and #1037 says #1041 sets the standard for them, so this branch doesn't define a taxonomy.

The method has one slot for it: after the deterministic checks and before the lenses, the reviewer selects questions from #1041's standard for the plan's highest-risk decisions and behaviors, and answers each against the artifacts. An answer the artifacts can't give is a `Missing Information` finding. #1041's standard is proposed in PR #1051 and isn't accepted yet, so the slot stays empty until the maintainer accepts it.

#### 12. Worked examples

These walk three real features through the proposed method. The counts come from each feature's scan file.

**A localized change, #828.** The plan adds per-child timings to `wfctl verify`. Two runs found 12 MINOR findings and no BLOCKER or MAJOR. The first 7 were fixed, and a person signed off with 5 open. Under the proposal:

1. One fresh reviewer runs, and the report says so. The reliability half of the security lens applies, since the change runs in the worktree removal hook. No trigger asks for more.
2. Lens 8 asks whether a simpler approach records the same timings. The answer is in the plan, so there's no finding.
3. The 5 open MINOR findings get `deferred #N` or `accepted risk` with a reason, grouped where they're related, so the record says what happens to each one. The second run's verdict was `satisfied`, since today only an open BLOCKER fails it. Under the proposal it stays `satisfied` unless its context was incomplete or it left a consequential claim unverified, and its scan file doesn't record either one. The later sign-off covered a scope change to `plan.md` after run 2, and the proposal doesn't change that.

The proposal costs one more lens question and up to five dispositions, fewer where related findings share one, and it saves no run or sign-off here. What it adds is a decision on each open MINOR finding.

**A high-risk change, #622.** The plan adds a security review panel, and a check in the worktree guard that refuses to open or merge a PR until the panel has reviewed it. It ran 12 times: run 1 found 1 BLOCKER and 5 MAJOR, and new MAJOR findings about unmatched command forms kept appearing through run 10. Under the proposal:

1. The plan touches authorization and an outward action, so the security lens runs, as it does today. If `review.commands` names a second model, the repository can add a second reviewer, and the findings merge by union.
2. Lens 8 asks for the simplest approach that stops an unreviewed PR. Matching command text is one answer, and routing the PR through wfctl is another, which is what #900 now proposes. The plan has to say why it chose the first.
3. Run 2 records run 1's PR-004 fixed, finds PR-019, `gh pr new`, another form the pattern missed, and says it repeats PR-004's family. Under rule 2 of finding 10, the agent marks it `needs decision`, and the decision is whether text matching can cover every form. The agent compares text matching with routing the PR through wfctl first. PR-019 is about an authorization check, so it's a security finding, and accepting the gap isn't a fix, so under rule 3 of finding 7 it goes to a person. The maintainer either accepts the limit with its scope, which #622 did in the end, or changes the approach.
4. The cap of 3 holds for an unattended run, and everything open at run 3 gets a ruling.

The proposal costs a second reviewer, if one is configured, and one maintainer decision. If the reviewer applies rule 2 as intended, the decision comes at run 2 instead of after run 12. That is a prediction from reading the history, not a measured result, and the #622 case in finding 13 is how #1038 tests it.

**A re-review, #679.** The plan adds `review` as a pipeline step. Run 1 found 4 MAJOR and 11 MINOR. Run 2 recorded all 15 fixed and found 6 new MINOR. Run 3 found a new MAJOR in test fixtures that the revised plan relied on. Under the proposal:

1. The re-review works as it does today: diff the plan copy, re-read changed inputs, carry every ID.
2. Each run-2 MINOR gets a disposition or a fix, and a dispositioned one isn't raised again unless its evidence changes.
3. Run 3's MAJOR is about text the revision wrote, so it's a new finding, not a repeat, and rule 2 of finding 10 doesn't apply.
4. If the reviewer reads past the required inputs, it lists what it set aside, such as `tasks.md` (rule 6 of finding 7). `tasks.md` isn't a required input, so the `Context` line stays `complete`.

The proposal changes little here, and that is the point of this example. The re-review path already does most of what the issue asks for.

#### 13. What #1038 should compare, and what stays pending

Whether any proposal here finds more defects, or the same defects for less, isn't known. This file asserts no effectiveness result. #1038 owns the replay protocol, the reference set, and the cost measures, and this branch builds no second dataset.

These are the variants we propose for #1038's comparison. Each one changes one thing from the variant it's compared against, so a difference in results has one cause. The exception is P1, which bundles findings 6, 7, 8, and 10 because they change the report together:

| Variant | Change | Compared against | What it isolates |
| --- | --- | --- | --- |
| P0 | The current skill, unchanged | | The baseline |
| P0r | P0 run twice, findings merged by union | P0 | The retry baseline from Kapoor: a second run of the current skill |
| P1 | P0 with findings 6, 7, 8, and 10 | P0 | The report and rubric changes, with one reviewer |
| P1r | P1 run k times on the same model, findings merged by union, with k equal to the number of reviewers in the panel variant compared with it (P2 or P3) | P1 | More reviewers with no other change, which every panel has to beat at the same cost |
| P2 | P1 with one reviewer per lens group | P1r, with k equal to the number of lens groups | Splitting lenses across reviewers |
| P3 | P1 with a second reviewer on another model | P1r, with k = 2 | Model diversity |
| P4 | P1 with #1041's questions in the slot from finding 11 | P1 | The question standard, once it exists |

We didn't compare P3 with P0r, because the two differ in both the method and the reviewers' models, so a gain couldn't be traced to either one.

The cases should come from frozen plan artifacts on `specs-trunk`, which hold the plan each review read:

1. #407 and D66, #799 and D64, and #740 and D60, where a plan review ran and a defect still escaped. These are the only plan-stage cases with a known miss.
2. #622, where new material findings kept appearing late. This tests whether a variant finds them in run 1, and whether the reviewer flags the repeat that rule 2 of finding 10 acts on.
3. #679 and #680's missed loop, already on #1038's list.
4. At least two localized features with no known defect, such as #828, as controls for false alarms.
5. A sealed holdout, chosen by #1038, that no variant is tuned on.

The measures are #1038's: validated material findings per run, findings on controls, missed known defects, runs to sufficiency, and tokens and time where the host reports them. Missing token data is recorded as unknown, not estimated. The budget is three repeats per variant on the calibration cases, as #1038 proposes, before any holdout run. A maintainer-approved minimum effect is set before the holdout.

#### 14. What each proposal costs

#1039 asks for each recommendation's cost in rounds and context. No plan review has recorded tokens, so the costs below are counted in runs, reviewers, and reads, which is what the history can support. Every saving in the table is predicted from the history, not measured, and is marked so.

| Proposal | Rounds | Context per run | A person's time |
| --- | --- | --- | --- |
| Report says whether the reviewer was independent (finding 5) | None | One line | None |
| Optional second reviewer on another model (finding 5) | None | One more full read of every input | None |
| `Context` line, claims not verified, the pipeline holding on `inconclusive`, and the verdict shown in `wfctl status` and the PR body (finding 6) | Sometimes more runs after retrieval, within the cap of 3 | A readability check, one section, and two marks on each unverified claim | A ruling on each consequential claim still unverified at the cap, and on any cause the planning agent can't fix, such as an unreadable input or a `security` claim only its own account supports |
| Dispositions (finding 7) | Predicted fewer: MINOR findings stop driving runs. Writing a disposition spends no round, since the dispositions file sits outside the report the cap counts | A disposition per finding or per group of related MINOR findings, a mark on each security finding, and one more file the reviewer reads | One decision per BLOCKER not fixed, per security finding not fixed, and per `needs decision` finding #874 sends to a person |
| Lens 8 on every run, the addition test, the complexity table (finding 8) | None | The plan's complexity table, and #1044's artifacts once they exist | None |
| Depth triggers (finding 9) | None | Lenses the trigger adds | Set by #873 |
| Stop on sufficiency, reconsider a repeated family, rule at the cap (finding 10) | Predicted fewer: 23 of 32 third runs found nothing new | None | One decision per repeated family #874 sends to a person |
| Question slot (finding 11) | Unknown until #1041 | Unknown until #1041 | None in unattended runs |

Findings 5 and 9 add a full read or a lens, and both are optional or triggered. Findings 6, 7, and 8 add a section, a field, or a table read on every run. Findings 7 and 10 are the ones predicted to save runs. Whether the savings are real is #1038's to measure.

#### 15. Testing adequacy moves from the plan review command to #878

#1039 says the plan-review skill judges whether the plan is coherent, implementable, consistent with accepted decisions, and verifiable, and that #878 judges testing adequacy. The `/plan-review` command already grades `test-plan.md` with the verification lens and writes its `Assessment` section. That started with #877, before #878 had a design.

This branch leaves the rubric's verification lens as it is and adds no testing criteria. Whether the `Assessment` moved to #878's review or stayed where it is, with #878 extending it, was a boundary decision. #878's own scope says to extend the existing plan-review mechanism where appropriate. There were two options:

1. Keep the `Assessment` in `/plan-review`, and have #878 define its criteria.
2. Move the `Assessment` to #878's review once it exists, and leave plan review asking only whether the plan's behavior is verifiable.

The maintainer chose the second, so each skill has one job:

1. `plan-review` judges whether the plan is coherent, implementable, and verifiable.
2. `test-planning` sets the test obligations and scenarios.
3. #878's testing review judges whether the testing is adequate.

The `Assessment` stays in `/plan-review` until #878's review replaces it, so nothing changes at runtime on this branch.

### Sources

Every repository and file link below is pinned to the commit the evaluation read, so it shows the text as it was cited.

Repositories:

1. `tylerburleigh/claude-sdd-toolkit`, archived: https://github.com/tylerburleigh/claude-sdd-toolkit/tree/1916846fbe3155405fcb193283332a250db18efb
2. `foundry-works/foundry-mcp`: https://github.com/foundry-works/foundry-mcp/tree/2ec42d92a81c5e6c56c34a6322999792a0a1b7ed
3. `foundry-works/claude-foundry`: https://github.com/foundry-works/claude-foundry/tree/5a451cb9d4dd023d5999e8ebbeaa48582d119664
4. `arunt14/spec-kit-critique`: https://github.com/arunt14/spec-kit-critique/tree/907fa6bc0d0b1d77e0b2f54f93616615fce789e8
5. `ashbrener/spec-kit-red-team`: https://github.com/ashbrener/spec-kit-red-team/tree/4f749df9066ed0d4d7517034f10964a1903864cb
6. `formin/multi-model-review`: https://github.com/formin/multi-model-review/tree/5270ca3b2eb6e24b63d03a2480b34f5003f74e61
7. `nold-ai/specfact-cli`: https://github.com/nold-ai/specfact-cli/tree/fc07fc88fa58779c6f2fb26beed487aaaefa638f
8. `github/spec-kit`: https://github.com/github/spec-kit/tree/09a20b190d44cf8169f588fda7b266c465b7e5c7
9. `garrytan/gstack`: https://github.com/garrytan/gstack/tree/ae79886951bab583ace101569873e0e3decb12af
10. `EveryInc/compound-engineering-plugin`: https://github.com/EveryInc/compound-engineering-plugin/tree/fc5b828b43fbed47dc05e07dd9d1967b0b1bce13
11. `bmad-code-org/BMAD-METHOD`: https://github.com/bmad-code-org/BMAD-METHOD/tree/5b9138e610fb5f9d16e302b4be3f5f031f440864
12. `mattpocock/skills`: https://github.com/mattpocock/skills/tree/b2fb44151ea2afdfc7a15b5928eff495285e2dc4
13. `obra/superpowers`: https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7

Files cited by line:

1. gstack `plan-eng-review/sections/review-sections.md:550-551`: https://github.com/garrytan/gstack/blob/ae79886951bab583ace101569873e0e3decb12af/plan-eng-review/sections/review-sections.md#L550-L551
2. gstack `review-sections.md:1212` and `:1231`: https://github.com/garrytan/gstack/blob/ae79886951bab583ace101569873e0e3decb12af/plan-eng-review/sections/review-sections.md#L1212 and https://github.com/garrytan/gstack/blob/ae79886951bab583ace101569873e0e3decb12af/plan-eng-review/sections/review-sections.md#L1231
3. gstack `autoplan/SKILL.md:73` and `:105`: https://github.com/garrytan/gstack/blob/ae79886951bab583ace101569873e0e3decb12af/autoplan/SKILL.md#L73 and https://github.com/garrytan/gstack/blob/ae79886951bab583ace101569873e0e3decb12af/autoplan/SKILL.md#L105
4. gstack `plan-eng-review/SKILL.md:120`: https://github.com/garrytan/gstack/blob/ae79886951bab583ace101569873e0e3decb12af/plan-eng-review/SKILL.md#L120
5. gstack `README.md:131`: https://github.com/garrytan/gstack/blob/ae79886951bab583ace101569873e0e3decb12af/README.md#L131
6. compound `depth.md`, line 25 for the independence rule: https://github.com/EveryInc/compound-engineering-plugin/blob/fc5b828b43fbed47dc05e07dd9d1967b0b1bce13/skills/ce-doc-review/references/depth.md#L25
7. compound `ce-doc-review/SKILL.md:39`: https://github.com/EveryInc/compound-engineering-plugin/blob/fc5b828b43fbed47dc05e07dd9d1967b0b1bce13/skills/ce-doc-review/SKILL.md#L39
8. compound `synthesis-and-presentation.md`, section 3.1b: https://github.com/EveryInc/compound-engineering-plugin/blob/fc5b828b43fbed47dc05e07dd9d1967b0b1bce13/skills/ce-doc-review/references/synthesis-and-presentation.md#L19-L27
9. foundry-mcp `plan_review.py:182-226`: https://github.com/foundry-works/foundry-mcp/blob/2ec42d92a81c5e6c56c34a6322999792a0a1b7ed/src/foundry_mcp/core/prompts/plan_review.py#L182-L226
10. multi-model-review `apply-review.md`, line 27 for the field the reviewer reports and lines 42-48 for what happens when it says the context wasn't enough: https://github.com/formin/multi-model-review/blob/5270ca3b2eb6e24b63d03a2480b34f5003f74e61/commands/apply-review.md#L27 and https://github.com/formin/multi-model-review/blob/5270ca3b2eb6e24b63d03a2480b34f5003f74e61/commands/apply-review.md#L42-L48
11. red-team `red-team.md:126-133`: https://github.com/ashbrener/spec-kit-red-team/blob/4f749df9066ed0d4d7517034f10964a1903864cb/commands/red-team.md#L126-L133
12. red-team `red-team.md:257-266`: https://github.com/ashbrener/spec-kit-red-team/blob/4f749df9066ed0d4d7517034f10964a1903864cb/commands/red-team.md#L257-L266
13. BMAD `validate.md:16`: https://github.com/bmad-code-org/BMAD-METHOD/blob/5b9138e610fb5f9d16e302b4be3f5f031f440864/skills/method/bmad-agent-po/references/validate.md#L16
14. superpowers `fix-loop.md:59-77`: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/subagent-driven-development/references/fix-loop.md#L59-L77
15. superpowers `code-reviewer.md:43-48`: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/requesting-code-review/code-reviewer.md#L43-L48
16. compound `later-round-synthesis.md`, sections R29 (rejected-finding suppression) and R30 (fix-landed matching): https://github.com/EveryInc/compound-engineering-plugin/blob/fc5b828b43fbed47dc05e07dd9d1967b0b1bce13/skills/ce-doc-review/references/later-round-synthesis.md#L5 and https://github.com/EveryInc/compound-engineering-plugin/blob/fc5b828b43fbed47dc05e07dd9d1967b0b1bce13/skills/ce-doc-review/references/later-round-synthesis.md#L17
17. Spec Kit `plan-template.md:106-113`: https://github.com/github/spec-kit/blob/09a20b190d44cf8169f588fda7b266c465b7e5c7/templates/plan-template.md#L106-L113
18. superpowers `RELEASE-NOTES.md`, the v5.0.4 entry "Review Loop Refinements" for the cut from 5 rounds to 3, and the v5.0.6 entry "Inline Self-Review Replaces Subagent Review Loops" for the replacement and its reason: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/RELEASE-NOTES.md
19. gstack's evaluation repository, `garrytan/gstack-evals`, `README.md`, the Scorecard table's `plan-ceo-review` rows and its judge note, read at `7ffde489`: https://github.com/garrytan/gstack-evals/blob/7ffde489a8575fdc4eeee3d4a0bb9f64183cc4c3/README.md

Published sources:

1. Song, arXiv:2610.01471v2: https://arxiv.org/abs/2610.01471v2
2. Vallecillos-Ruiz, Hort, Moonen, arXiv:2510.21513v2: https://arxiv.org/abs/2510.21513v2
3. Gloaguen et al., arXiv:2602.11988v3: https://arxiv.org/abs/2602.11988v3
4. Kapoor et al., arXiv:2407.01502v1: https://arxiv.org/abs/2407.01502v1
5. Basili et al., 1996: https://doi.org/10.1007/BF00368702
6. Porter, Votta, Basili, "Comparing detection methods for software requirements inspections: a replicated experiment", 1995: https://doi.org/10.1109/32.391380
7. Fusaro, Lanubile, Visaggio, "A Replicated Experiment to Assess Requirements Inspection Techniques", Empirical Software Engineering 2(1), 1997. It's cited in Porter's row for its result and isn't counted among the ten published sources: https://doi.org/10.1023/A:1009742216007
8. Martin and Tsai, 1990, not read: https://doi.org/10.1145/75577.75587
9. OpenAI, Ryan Lopopolo, 2026-02-11: https://openai.com/index/harness-engineering/
10. Anthropic, Justin Young, 2025-11-26: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
11. Anthropic, Louis Claxton, 2026-08-21: https://claude.com/blog/the-ai-native-sdlc-playbook

### Follow-ups

No issue is filed from this branch. #1040 says implementation issues come only after the maintainer accepts the method. Once accepted, each finding from 5 to 10 is one change to the skill, its rubric, its report format, or the command, and the source notes take the source table from finding 3. Three techniques marked adopt or adapt belong to none of those findings, so each is a change of its own: 28 (an accepted decision isn't reopened without new evidence), 34 (plan terms checked against the glossary), and 35 (reviewed documents treated as data). Technique 39 goes with finding 6, which applies it to the verdict, and technique 38 goes to #1038 with finding 13.

Two proposals depend on #100. Finding 6's hold on an `inconclusive` verdict is #100's call, since #100 decides how every gate treats inconclusive evidence. The person-only rulings in findings 7 and 10 need #100 to define how a person's ruling is recorded so an agent can't produce it, covering both the plan sign-off and declaring the pass doesn't apply. The escalation criteria in findings 7 and 10 follow whatever #874 sets, and #100 and #874 set which outside sources count as independent evidence for a `security` claim (finding 6). Moving the `Assessment` out of `/plan-review` is part of #878 (finding 15).
