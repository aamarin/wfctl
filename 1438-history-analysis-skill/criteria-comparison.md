# Our documents compared with the current criteria

Status: applied on 2026-12-29, after the maintainer approved #1371's procedure at `ba5eee4a`. This file keeps the differences as they were found on 2026-12-28, so its references to the older text are historical. The approved text added three things that aren't listed below: the question about AI help before 2023, the issue list for each project, and the developer deciding whether there's enough to analyze. The limit on a second run under "Details that depend on #1371's draft" belongs to #1305's evaluation, and the analysis skill doesn't have it.

Date: 2026-12-29. Compared with #1438, #1371, #1305, and #1302 as they read on GitHub that day, and with #1371's draft procedure at `0b7fd38e`.

Five of #1438's seven criteria changed on 2026-12-28 (2 to 6). Our design, spec, plan, test plan, and records still follow the older text. This file lists what differs. Nothing in those documents has been changed for it, because #1371's procedure hasn't passed its independent check, and the maintainer hasn't approved it.

The purpose, from #1302, is guidance that helps coding agents write software the developer can understand, maintain, debug, and extend on their own, even without AI. Old code is evidence of how they think, not a model for how to write code today.

## Architecture records

### `developer-confirms-run-preferences` (accepted, so any change needs the maintainer's acceptance)

| # | The record says | The current criteria say |
| --- | --- | --- |
| R1 | Only approved rules go in `SKILL.md`. An explanation stays a hypothesis unless the developer gives the reason in their own words | The developer can also approve a description of how they think. It's marked as their own statement, with its date, and names the confirmed preferences it explains |
| R2 | The developer approves the exact wording of a rule | Before that, they also say whether the preference still holds, and whether it came from the language, framework, or tools of the time. If it no longer holds, or they aren't sure, it stays in the report |
| R3 | A finished `SKILL.md` stays usable until a permission ends, private, client, or employer content turns up, or someone asks for deletion | It also stops being usable if a choice that counted turns out later not to count, such as code the developer finds out they didn't write. Content that may be private is enough too |

R1 and R2 also change the threat model. An agent could mark a description as approved, tie it to a preference nobody confirmed, or skip the question about whether a rule still holds.

The rest of the decision still matches: the developer approves in their own terminal, three choices are needed, each run is independent, and a finished `SKILL.md` stays usable in later sessions.

### `history-use-follows-permission` (proposed, on hold)

| # | The record says | The current criteria and draft procedure say |
| --- | --- | --- |
| P1 | A project with other contributors can be read if it's public, or if they agreed. Threat L1 lets one through on purpose | A project is left out if anyone else wrote anything in it, including a review or a comment. Agreement no longer matters |
| P2 | Private content deletes the run | Content that may be private does too. "Not sure" is enough |
| P3 | After a run, `discard` is for private content, an ended permission, or a request | It's also for a counted choice that turns out not to count |
| P4 | Commits are counted by period | Only changes from before January 1, 2023 are read. A sign of a coding agent before that date leaves out the whole project |
| P5 | Public and private projects can be in one run | Public ones come first. Private ones wait for a new run, after a run on the public ones found too little |

### `design/1438-history-analysis-own-folder` (proposed)

No difference. It decides where the files go, and none of that changed.

## Design, spec, plan, and data model

| # | Criterion | Difference | Where |
| --- | --- | --- | --- |
| S1 | 2, 3 | Contributor agreement and shared commits are still supported | FR-006, User Story 2 (scenarios 4 and 5), three edge cases, `contributors_agreed` in `data-model.md`, the refusal message in `contracts/commands.md` |
| S2 | 3 | Each project has its own AI start date, and the developer can add AI-assisted or unknown periods. There's no fixed cutoff, and an agent's sign doesn't leave out the project | FR-023, FR-060, `ai_since` and `include` in `data-model.md` |
| S3 | 2 | Uncertainty about private content doesn't delete the run | FR-015, FR-021 |
| S4 | 2 | Nothing covers authorship that's disproved after the run | FR-016, FR-065, `quickstart.md` |
| S5 | 4 | Complexity and the choice between an abstraction and a simpler version are missing. So are the names of ordinary variables and functions, and what a name distinguishes | FR-029, FR-037, the list of kinds in `design.md` and `data-model.md` |
| S6 | 5 | There's no example where an old framework dictated the code, and none that carries a preference over to a modern solution | FR-028, User Stories 4 and 5, the made-up example |
| S7 | 6 | The developer isn't asked whether a rule still holds, and can't approve a description of how they think | FR-032, FR-034 to FR-036, FR-038, the `SKILL.md` format in `data-model.md` |
| S8 | Purpose | The design and spec don't say that the guidance is for code the developer can maintain without AI, or that old code isn't a model for new code | The openings of `design.md` and `spec.md` |

## Test plan and validation case

1. **Cases that test the older rules:** C2, C4, C5, C14, C15, C34, C38, C39, C43, and C57. C5 expects a project with other contributors to be analyzed, which is now the opposite of the right result.
2. **Nothing tests these yet:** both sides of the cutoff, a project left out because of someone else's review or comment, a project left out because of an agent's sign, uncertainty about private content, authorship disproved after the run, the framework example and its modern version, complexity and abstraction, the question about whether a rule still holds, and descriptions of how the developer thinks.
3. **The independent case needs a different answer key.** Its list of things that aren't preferences includes a reviewer's request and a colleague's habit. Both need another person in the project, and that project would now be left out.
4. `wfctl scope check` reports that the issue changed. It also says that all 7 criteria are covered, but it compares with the older criteria, so that isn't evidence of coverage. We save the new scope when the test plan is updated.

## Details that depend on #1371's draft

These come from the procedure rather than from #1438's criteria, so they can still change:

1. **A missing pull request export leaves out the whole project.** Ours reports a gap and analyzes the rest of that project (FR-004, C2).
2. **A run with too few changes finishes with a report that says so.** The developer decides whether there are enough. Ours stops below three and leaves no report (FR-059, C14).
3. **Discarding a finished run doesn't allow another one.** At most two runs can send anything to a model, and the second is allowed only if something went wrong with the first. The new `discard` warning (FR-067) says that a new run can fail or find nothing. In the first evaluation, there might be no new run at all, so the warning has to say that too.
4. **The script's labels changed.** The table in `plan.md` has the ones from `b2cd1f10`.

## How we read two criteria

Both can be met without changing their wording:

1. Criteria 1 and 4 ask for Gerrit inputs, review explanations, and reviewer requests, but a review by someone else leaves the project out. In the made-up example, a project that's analyzed can hold only the developer's own comments. Another person's review or request tests that the project is left out.
2. Criterion 2 asks for a test of coauthors. That test now checks that the project is left out.

## What happens next

1. #1371's rules pass their independent check, and the maintainer approves them.
2. We update the design, spec, plan, data model, contracts, quickstart, and test plan from this list, and compare again with the approved text.
3. Both level-2 records go to the maintainer: the changed confirmation record, and the permissions record for its first acceptance.
4. The plan review runs after that.
