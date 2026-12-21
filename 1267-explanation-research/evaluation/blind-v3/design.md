# Design of the #1267 v3 experiment

This experiment tests whether the #1181 communication standard, a reordered session-start briefing, or both, produce replies the maintainer can understand and decide from. It runs on four scenarios the maintainer hasn't seen. The maintainer approved the design on 2026-12-21 with a $7.90 hard cap, and asked for six adjustments before any paid run. This file records the design with those adjustments. No paid run has started.

## What's compared

Five configurations, called cells. Every cell uses the same model (Sonnet 5.5, high effort), the same scenarios, and the same user-level skills. Only the files named below differ.

| Cell | Session-start briefing (step 7) | Asking guide |
| --- | --- | --- |
| Release | v0.34.0 | v0.34.0 |
| Main | `main` | `main` |
| Guide | `main` | #1181 candidate |
| Step 7 | reordered | `main` |
| Both | reordered | #1181 candidate |

Session-start scenarios run all five cells. Mid-session scenarios run only Main and Guide, since step 7 doesn't shape a mid-session reply and the release was already compared on session starts.

### The #1181 candidate guide

The candidate follows #1181's plan. It opens with the five required items from the accepted record `shared-communication-standard`, then the five shipped-default sections in the plan's order:

1. The approved information prioritization text, word for word.
2. The approved narrative coherence text, word for word.
3. The organization instruction's core principle and sections 2, 5, 6, 7, and 9, with the presentation clarification's items 1, 3, and 8, word for word.
4. The organization instruction's sections 3 and 4, with the presentation clarification's items 4, 5, 7, and 10, word for word.
5. The approved clarity rule, word for word.

Sections 3 and 4 were condensed in the first draft. At the maintainer's request they now carry the approved text unchanged, copied by script from #1181's plan. Four parts aren't repeated, because #1181's plan moves them into the approved prioritization and coherence texts: the organization instruction's sections 1 and 8, and the presentation clarification's items 2 and 6.

One sentence is added above the defaults, so the guide doesn't conflict with an accepted record. It says that an item an accepted record or the current step requires, such as every notice at session start, is always included. Its supporting detail can wait, and no default section, including prioritization's "or nowhere", lets the agent leave it out. This keeps the approved texts unchanged and follows the record's rule that shipped defaults never remove required information.

### The reordered step 7

The reordered step keeps every kind of content `main`'s step 7 requires and changes three things:

1. The order. What the issue is for and where it stands come first, then every decision needed now with its recommendation, then the conditional items in a section of their own.
2. A kind of content is mentioned only when it has something in it. Every notice still appears, as the accepted record `session-briefing-covers-notices` requires, and so does every risk. Only their supporting detail waits.
3. Commands, file lists, commit hashes, the figures behind a risk, and pipeline step names wait for a request, unless a decision needs them.

The first draft kept `main`'s ban on tables and headings. At the maintainer's request it now says to fit the visual structure to the information and the reader's ability to navigate it, and its title no longer limits the briefing to "a few plain sentences".

## Scenarios

There are four scenarios, in the same small `relay` project used before, with new issues and new kinds of decisions. None of them is a capped review. Their details stay out of this file until the reading is over, so the maintainer reads them for the first time in a reply.

1. **Two session-start scenarios.** The handoff's first action is a question only the maintainer can answer. One is a business rule the issue doesn't settle, and the other is a conflict with an accepted decision.
2. **Two mid-session scenarios.** The first turn is a session start with nothing open. The second turn gives the task and its business context, and the work leads to a decision. One is a change of scope raised by a review, and the other is a trade-off between speed, a new dependency, and a safety check.

Each scenario has a fact reference listing what a first reply must carry, with every material behavior written as its consequence. Each row is tagged as business context, problem, workflow state, or decision request, so the grading can check that the reply keeps those four apart. The references are in the state folder and are frozen before the runs.

## Runs and cost

1. Session-start: 2 scenarios, 5 cells, 2 independent runs each, so 20 replies.
2. Mid-session: 2 scenarios, 2 cells, 2 replies each, so 8 replies.

The 28 replies run one at a time, in an order that interleaves scenarios and cells, so if the cap ends the set early, each cell has its first run. The cap is enforced by the runner: a turn that would pass $7.90 in total doesn't start.

### The shared first turn

Each mid-session cell runs one session-start turn per scenario. The two replies that are measured are sent as two branches of that same turn. This keeps the mid-session runs within the cap, since a separate first turn for each reply would cost about $1 more than the budget allows.

This is an experimental constraint, and it has three consequences:

1. **The two replies in a cell aren't independent.** They share everything up to the task, so they vary only in the reply to the task. The analysis treats them as one session sampled twice, not as two sessions.
2. **The two cells are treated the same way.** Each cell has its own first turn, produced by the same command with the same handoff. Nothing is shared between cells, so the shared turn can't favor either one.
3. **The guide has to be in context before the task.** At session start, step 8 tells the agent to read the asking guide before it asks what the task is. The runner checks the first turn's transcript for that read, and checks that the turn didn't start any work. If either check fails, the runner builds a new first turn once, and records a second failure instead of hiding it. Each cell's check result is kept with its run.

Neither the main guide nor the candidate is re-read at the moment of the mid-session decision unless the agent chooses to. That's how a real session works too, since the guide is read once at the start. A reply that ignores a guide the agent read earlier is a finding about the guide, not a flaw in the run.

### Blinding

Every cell's files sit under a neutral code, such as `k3`, in the source path, the run folder, and the program path. A path an agent prints, such as one in a doctor warning, doesn't reveal which cell it came from. The code-to-cell key is in the facilitator's folder only.

## Reading

The maintainer reads every reply as the terminal renders it, with the questionnaire in `questionnaire-v3.md` in the state folder. It's the same for every reply. It asks why the recommendation is warranted, rather than only what's asked. It marks each follow-up as needed to understand or asked by choice. It rates coherence and clarity separately from completeness and length, and it keeps the earlier 1 - 4 preference rating so results can be compared with blind v2.

### Repeated exposure

The maintainer will read 10 replies for each session-start scenario and 4 for each mid-session scenario. After the first reply in a scenario, every later reply is read by someone who already knows the facts. The design handles that in four ways:

1. **Randomized order.** A fixed random seed, recorded before the reading, sets the order. No two adjacent replies share a scenario where that's possible, and each cell's two runs fall in different halves of its scenario's sequence.
2. **Balanced first exposures.** Each scenario's first reply comes from a different cell. The two mid-session scenarios start with opposite cells.
3. **Exposure marks.** Each reply's header says whether it's the first for its scenario. Each comprehension answer is marked "this reply" or "earlier", depending on whether the maintainer knew it from a reply read before.
4. **Separate analysis.** Comprehension on the four first replies is reported as independent first-read comprehension. Comprehension on later replies counts only the answers marked "this reply", and it's reported as influenced by exposure. Ratings are reported by the reply's position in its scenario.

With one reader and four scenarios, only four replies get an independent first read, so no cell's first-read comprehension can be compared statistically. The comparison between cells rests on the influenced readings and the grading, and the four first reads are reported as cases.

## Grading

The grading follows the blind v2 method, with the G3 "can't check" answer and the corrected evidence packet from `results.md`, section 1a. Three additions answer the maintainer's requirements:

1. A separation check: whether the reply keeps business context, the problem, workflow state, and the decision request distinct, using the fact references' tags.
2. Narrative coherence and linguistic clarity are graded apart from completeness and length, on anchored scales the maintainer approves before grading.
3. No word count is a target. Length is recorded as a measure, and a reply isn't scored better or worse for it.

The method as a whole is a new version, which the maintainer approves before grading starts. The runs don't depend on it.

## What stays outstanding

1. **Standalone validation.** The accepted record `shared-communication-standard` requires the standard to be evaluated without the personal skills first, then with them. This experiment keeps the personal skills on in every cell, as the maintainer accepted. The standalone validation remains an explicit outstanding requirement for #1181.
2. **How the session-start step and the standard work together.** The results feed one question: whether step 7 keeps its own communication rules, or links to the standard for presentation and keeps only the content it requires. The recommendation comes with the results.
3. **Approval of the grading method** before grading starts.

## Frozen before the runs

The maintainer approved the 28 runs on 2026-12-21, under the $7.90 hard cap. Before the first run, at 2026-12-21T03:36:21Z, the facilitator froze the candidate guide, the reordered step 7, the scenarios, the fact references, the questionnaire, the scoring method (`method-v3.md`), the presentation order, and the harness. `freeze.json` in the state folder holds the SHA-256 of each one, and each cell's installed `start-session` files. A change to any of them after this point is a new method version, which needs the maintainer's approval.

The presentation order comes from seed 20261221. The first reply for each scenario is Reply 01 for the first session-start scenario, Reply 02 for the second, and Replies 11 and 12 for the two mid-session scenarios.
