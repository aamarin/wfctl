# Evaluation scan for #1057

This scan records the baseline for the `writing-an-issue` skill: where the issues we file today fall short, and what that costs downstream. It also records the upstream comparison the skill's method draws on. The coverage rows below were named on 2026-12-08, before any part of the study reported. The per-item tables behind every count are in `1057-baseline-data.md` beside this file.

## Session 2026-12-08

- Verdict: satisfied
- Scanned: `specs-trunk` at `7b5bcc06`, `main` at `d4fa45ae`, the #871 defect catalog, GitHub issues and PRs as of 2026-12-08, PFMS #1335 and #1415 with their comments as of 2026-12-08, PR #1053 at `04cbbd51`, PR #1060 at `d86e11a4`
- Detail: `docs/architecture/scans/1057-baseline-data.md`

The verdict means the baseline is complete enough to design the skill from. Row G is deferred, and the outcome evaluation in normal development is the part #1055 carries.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| A | Clarify questions on `specs-trunk`, each traced to whether the originating issue could have answered it | Resolved (finding 2) |
| B | Escaped defects from the #871 catalog, each traced to the issue that started the work that introduced it | Resolved: 45 of 66 attempted, 31 traced to an issue (finding 3) |
| C | Scope and rework between a sample of issues and the PRs that delivered them | Resolved: 40 of 239 PRs (finding 4) |
| D | Issues that agents filed: provenance, context, acceptance criteria, and what happened to them | Resolved: 36 issues (finding 5) |
| E | Duplicate issues, and whether a search before filing would have found the original | Resolved (finding 6) |
| F | Issues improved by a drawing added after filing | Resolved (finding 7) |
| G | Review yield, rework, and cost measurements from #1038 | Deferred: #1038 has no measurements yet, only its protocol |
| H | PFMS issues #1335 and #1415 | Resolved (finding 10) |
| I | Which sections and checks the skill needs, from rows A to F and H | Resolved as a proposal (finding 9) |

### Findings

#### 1. How the study ran, and what it can support

The study follows the method #1040 used for plan review and the retrospective rubric in #1055's evaluation (PR #1060, finding 4). Four agents each read one source of evidence and classified every problem they found by its cause:

1. (a) Missing context: the issue left out something the author knew or could have known.
2. (b) Unclear scope: the issue said two things about what's included, or bundled work that had to be split.
3. (c) Lost decision: something was decided earlier, the issue didn't carry it, and it was decided again.
4. (d) Insufficient requirements: the issue didn't state a behavior, constraint, or case that the downstream problem violated, and that case was knowable when the issue was written.
5. (e) Not the issue's job: a detail the spec or the code should settle.
6. (u) Unknown.

Each problem counts against the issue only when the evidence shows the issue's text shaped it. In my judgment that rule makes the counts below a floor rather than a ceiling, since a gap that the specify step filled silently leaves nothing to find.

The evidence has three limits that apply to every finding:

1. All 740 issues are authored by one GitHub account, which the maintainer and the agents share. Whether an agent or a person wrote an issue is inferred from its phrasing.
2. Most issues in this repository were written by a maintainer who writes long, evidence-rich issues. A repository with several authors would likely show more problems.
3. Each slice had one classifier and no second reader, so there's no agreement figure. #871 measured 24 of 25 agreement for its own rubric, which is the closest comparison.

#### 2. Clarify rarely asks what the issue should have said

The 70 features with a clarify scan asked 187 questions. Four of them, about 2%, trace to a gap in the originating issue. Counting all six unknowns as gaps gives at most 10, about 5%. The other 177 asked what a spec settles: edge and failure behavior (about 50), functional scope (38), interaction and output wording (23), and the data model (19).

The four that trace to the issue:

1. #699 said in its title that the issue body prints "only on a branch's first session", and in its Scope that the body hides "when the branch has a handoff". Clarify asked which one applies.
2. #628 said design passes run on "every change", while the accepted design-passes record sends only the route that bypasses Spec Kit there.
3. #627 made `review` a required check on `main` without saying how a release PR passes it, though `release.py` had shipped in #571 about eleven days earlier.
4. #109 used "drawing" in its title and "diagram slot" in its body, beside a third word, "sketch", in `design-levels`.

This shows that the issues here rarely leave a question for clarify, but it doesn't show that they never fall short. Clarify reads the spec, not the issue, so a gap the specify step already filled never reaches it.

#### 3. Escaped defects are where an issue's gaps cost the most

The #871 catalog lists 66 defects that reached `main`. We traced the work that introduced 45 of them, and 31 of those started from an issue. The other 14 came from the initial commit or early work with no issue.

| Of the 31 traced to an issue | Count |
| --- | --- |
| (d) Insufficient requirements | 17 |
| (a) Missing context | 2 |
| (e) Not the issue's job | 11 |
| (u) Unknown | 1 |

19 of the 31 had a gap in the issue, but only 8 of the 19 rest on medium or high confidence: D17, D38, D41, D48, D49, D50, D58, and D61. The other 11 are cases where the issue is silent on something it could plausibly have named. The severe defects lean the same way: 6 of the 8 traced S1 defects are (d).

The gaps fall into four patterns. Each lines up with a failure family the #871 catalog already names:

1. **The issue describes one layout or environment.** #365 says "The spec root is a worktree: `specs-trunk`, checked out beside the project" and never mentions the default layout, where the spec root is the `main` checkout. The fix then let an agent commit to `main` from a worktree (D50, S1). D41 and D55 follow the same pattern for the guard. This is the catalog's P4 (two components disagree) and P8 (agent-specific install).
2. **The issue doesn't say who controls an input.** #637 declares the `review` key in `wfctl.json` without saying which copy wfctl reads. Since the agent can edit the branch's copy, it could choose its own reviewers (D58, S1). D51, D53, D54, and D61 follow the same pattern. This is P5, and it's the gap #799 later closed by requiring a threat model before code.
3. **The issue's "done when" covers the happy path only.** #27 says "the specs are not in the worktree, teardown does not touch them, and there is nothing to rescue", treating "outside the worktree" as durable. Specs that were never pushed were lost (D48, S1). D39 and D52 are the same shape. This is P2 (missing evidence treated as success).
4. **The issue names an example where it means a class.** #40 says "Ignored **folders** that the repository lists under `save_on_remove`", so a listed file was deleted silently (D49, S1). #181 says "the four attribute flags" for a sidebar that has six fields, and the skill inherited the four (D17).

A spec existed for 16 of the 21 defects the catalog traces, D49, D39, and D43 among them, so the spec doesn't reliably catch a gap the issue starts with. In my judgment the issue's framing carries into the spec: a spec that refines one layout rarely asks about the other.

The counter-examples matter as much. #120 named the exact case its defect later violated (D20), and 11 defects were code or environment slips no issue would carry. The skill can make an author ask these four questions, but it can't make the code honor the answer.

#### 4. An unverified premise is the most common issue defect in delivered work

A sample of 40 of the 239 merged PRs that close an issue (every sixth by merge date) found a problem in 14 issues. 9 of those are problems in the issue's text, and 26 issues had none.

| Class | Count |
| --- | --- |
| (a) Missing context | 2 |
| (b) Unclear scope | 3 |
| (c) Lost decision | 1 |
| (d) Insufficient requirements | 3 |
| (e) Not the issue's job | 5 |
| No problem found | 26 |

The largest group is a premise nobody tested:

1. #364 asserted how two permission systems behave. Four probes later, a comment said "Re-scope: the premise this issue opened with is refuted", and PR #379 ran to 15 commits.
2. #240 was implemented and reviewed, then held: "the 'zero steps' premise does not hold, and the flip authorizes unattended issue creation." The decision it conflicted with, that tracker writes are outward-facing (#131), wasn't in the issue.
3. #545 asked for a rule in `conversation-response-shape`, a skill that had already left wfctl's bundle in #485. PR #550 says that half "is left undone on purpose".

Two smaller patterns follow. Bundled issues had to be split afterward: #35 sat 27 days with two of its three items obsolete, and #649 became #655, #656, and #657. Corrections also arrive as comments rather than body edits. Only 2 of the 40 issues were edited at all, so the body often disagrees with what shipped. #1055's evaluation (finding 8) reaches the same point from the other side: it asks how an issue carries a maintainer's later direction, and routes that question here.

#### 5. Follow-ups that agents file lack acceptance criteria and go stale

A sample of 36 issues that agents likely filed, spread across the four sources and July to December, shows provenance is strong and completion is weak:

| Source | Sampled | Names its origin | Has acceptance criteria |
| --- | --- | --- | --- |
| Review findings left unfixed | 12 | 12 | 4 |
| Analyze findings | 5 | 4 | 1 |
| Delivery issues from decompose | 10 | 9 | 10 |
| Session-born new work | 9 | 8 | 4 |

Decompose issues carry acceptance criteria because the delivery template requires them. Review and analyze follow-ups are prose problem statements, and most say what's wrong but not when it's fixed. 24 of the 36 are still open, and 17 of those have been open more than 30 days. #171 says "Candidate fixes, none chosen" and has been open 94 days. #408 says "settling this is a human's call", cites only a scan path, and has been open 81 days. Both leave a decision open without saying who makes it. #429 and #807 each bundle two findings in one issue.

Open doesn't mean wrong, since the maintainer may have deprioritized these. Still, an issue that names no done condition and no decision owner can't be picked up by another agent without asking.

#### 6. Every duplicate was findable, and wfctl can't search

15 pairs of the 740 issues are duplicates, about 2%. They were closed by comment ("Folded into", "Superseded by"), since none carries GitHub's duplicate state. In all 15, the original was open when the duplicate was filed. Seven were caught within a day, for example #131: "Filing this separately was the wrong call". Eight waited weeks, and five of those closed in one triage sweep on 2026-10-20.

An agent can't check for a duplicate through wfctl today. The tracker config has no search verb, and `wfctl issue list` returns at most 20 open issues assigned to the current user, which #296 describes. Duplicate detection in the skill therefore needs a tracker capability first.

#### 7. Drawings are common in issues, and nothing ties a missing one to a downstream problem

121 of the 740 issues carry an ASCII diagram from the start, and 9 carry mermaid. A drawing was added after filing in four recent epics: #1055 (7 minutes later), #871 (3 hours), #1037 (9 hours), and #623. None of the slices found a downstream problem caused by a missing drawing. The baseline neither supports nor refutes a default drawing, and the targeted checks (finding 9) are where the skill's drawing guidance gets tested.

#### 8. No upstream skill is suitable to vendor, and four techniques are worth adopting

Each candidate was read at the instruction level on 2026-12-08:

| Candidate | Path and revision | License | Tracker coupling | Decision |
| --- | --- | --- | --- | --- |
| n8n `create-issue` | `.agents/skills/create-issue/SKILL.md` at `83852f9358d4` | Sustainable Use License, not open source | Linear, Notion, and `gh`, with n8n's labels | Adapt the idea of its metadata guardrails, such as never setting urgent priority or automation-owned labels; copy nothing |
| Matt Pocock `to-tickets` | `skills/engineering/to-tickets/SKILL.md` at `255351f0a1d3`; the `to-issues` skill the issue names doesn't exist | MIT | Configurable through a setup skill | Adopt the sizing rule: each issue fits one fresh context and can be verified alone. Reject its decomposition, which `speckit-delivery-plan` owns |
| tomzx `create-issue` | `skills/create-issue/SKILL.md` at `8bf95a57c08c` | MIT | GitHub only | Adopt duplicate search before any investigation, and Must/Should acceptance criteria with a split signal past about five Musts |
| anyoneanderson `spec-to-issue` | `skills/spec-to-issue/SKILL.md` at `53f3f1c38122` | MIT | GitHub only, with a fixed `.specs/` layout | Adopt its selection rule, "Keep information only whose removal would change an implementation decision or completion judgment", and its rule that the repository's template wins |
| thatjuan `capture-issues` | `skills/engineering/capture-issues/SKILL.md` at `dbe3549e59f0`; the path in the issue is wrong | None found | GitHub only | Reject: no license, and it files without confirmation and embeds file paths that go stale |

We didn't choose to vendor or fork any of them. Two can't be copied under their licenses, and the three MIT skills are each tied to one tracker, sibling skills, or a spec layout that competes with wfctl's. None of them carries what the baseline asks for: the four requirement questions in finding 3, the premise check in finding 4, or wfctl's tracker abstraction. The skill is first-party, and it credits the MIT sources where it adopts their technique. It borrows no wording.

#### 9. What the skill needs, from the evidence

These are proposals for the skill's design. Each names the finding it comes from, and the targeted check that would show it works.

1. **Mark each premise as verified or assumed (finding 4).** Before filing, the author checks every claim about how the system behaves today, and every file or skill the issue asks to change still exists in this repository. A claim left unchecked is labeled as an assumption. Check: replay #364 and #545 and confirm the draft flags the premise.
2. **Four requirement questions, scaled to the change (finding 3).** For a change to a guard, stored state, or an input that someone can edit, the issue names every layout and agent it runs in, who controls each input, what happens when the thing it depends on is absent or fails, and the whole class rather than the example. A small bug answers none of them. Check: replay #365, #637, and #27, and a trivial bug as a negative control.
3. **Follow-ups carry a done condition and a decision owner (finding 5).** A review or analyze follow-up states when it's fixed, holds one finding, and says who decides an open choice. Check: replay #171 and #807.
4. **Search before filing (finding 6).** This needs a `search` verb in the tracker configs, which #1057 adds beside the skill. A repository whose tracker config predates the verb reports search as unsupported, and the skill says so in the draft instead of skipping the check. Check: replay #131 against #127.
5. **Carry direction into the body (findings 4 and 10, and #1055).** When a comment changes an issue's scope, premise, or dependencies, the body gets a dated summary of the change, so the body and the delivered work agree. Check: replay PFMS #1415 and confirm the body names the prerequisites and the changed priority.
6. **Keep drawings proportional (finding 7).** The skill shares drawing selection with `opening-a-change`, and the targeted checks show a drawing that adds information for each issue type, or a recorded reason for none.

The outcome evaluation in normal WFCTL and PFMS development measures these against this baseline, through #1055's periodic review. A longer issue isn't evidence of a better one, so that review counts the downstream problems in findings 3 to 6, not the length or the sections of new issues.

#### 10. The two PFMS issues show the same gap between body and comments

PFMS is private, so this finding and its data section describe the shape of each issue and leave its subject out. Both issues are open with no PR, so neither has a downstream outcome to trace yet. Both use the section format that `speckit-delivery-plan` gives delivery issues (Context, Entry Points, Acceptance Criteria, Verification), and neither body has been edited since it was filed.

PFMS #1335 is an enhancement that does most of what proposals 1, 2, and 6 ask for. It opens with a before-and-after ASCII drawing, cites the issue behind its premise, and its acceptance criteria cover the data that already exists as well as the new case. That makes it a candidate for the drawing check and a negative control for the requirement questions.

PFMS #1415 is a research issue whose direction now lives in its comments. Three comments, about 43,600 characters in all, carry the research and a later change of direction:

1. The body says "Depends on: None". The first comment names one open issue as a prerequisite and two more that must be resolved first.
2. One acceptance criterion asks for the simplest option that meets a freshness target. The third comment sets cost and data integrity as the priority instead and drops the earlier hourly proposal.

This means a reader who opens only the body gets no prerequisites and an outdated priority, which is the same gap finding 4 found in wfctl. The third comment also shows what proposal 5 and the research check need. It states that nothing in it is an accepted decision and that no code changes or new issues are requested yet. The skill's research guidance should ask for that statement in the body.

### Follow-ups

1. The `search` verb for the tracker configs, from finding 6 and proposal 4, is part of #1057. The maintainer decided on 2026-12-08 that it goes in the existing mapping from wfctl's verbs to each tracker's commands, rather than in the skill.
2. Row G stays open, and closes when #1038 records its first measurements.
3. The maintainer reviews this baseline and the upstream comparison before the skill's method is finalized, as #1057's acceptance criteria require.
