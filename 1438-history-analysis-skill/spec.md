# Feature Specification: Personal coding profile from Git history

**Feature Branch**: `1438-history-analysis-skill`
**Created**: 2026-12-28, rewritten 2026-12-29, corrected 2026-12-30 after the last plan review
**Status**: Draft
**Input**: #1438 as amended on 2026-12-29 (`agreed-scope.md`)

A developer points an agent at Git repositories they're allowed to share. The agent reads the history, asks about what it finds, and writes a private `SKILL.md` with only the preferences the developer confirmed. Coding agents then follow that file.

The goal is code the developer can understand, debug, maintain, and extend on their own, without depending on AI. Old code is evidence of how they think. It isn't a model for how to write code today.

This replaces the [earlier spec](https://github.com/aamarin/wfctl/blob/d8b9cab7676f7ceb7016f6b53f9fa43d9c441d3e/1438-history-analysis-skill/spec.md), which prepared an evidence folder and controlled a whole run with scripts. `design.md` describes that earlier design, so this spec wins wherever the two differ.

## What a profile captures

The profile is about engineering judgment, as #1302 asks:

1. **Naming.** What a name has to tell the reader, for variables and functions as well as domain concepts.
2. **Mental models.** How the developer models a domain, and how they describe their own thinking.
3. **Problem solving.** How they break a problem down and divide responsibilities.
4. **Complexity.** How much they accept, and when an abstraction is worth it.
5. **Trade-offs.** What they give up, and for what reason.

Formatting alone doesn't meet the goal. History shows what the developer did. Their mental models and reasons stay guesses until they confirm them.

## Agreed acceptance criteria

These are #1438's five criteria, word for word.

| # | Criterion | Requirements |
| --- | --- | --- |
| AC1 | From a clean session, scan synthetic Git repositories directly and produce the profile without manual extraction. Demonstrate how to invoke the skill. | FR-001 to FR-006, FR-021 |
| AC2 | In a mixed-author repository spanning 2022 and later years, find the developer's decisions across the history. Exclude others' decisions, ambiguous attribution, duplicates and agent suggestions accepted without independent reasoning. | FR-003, FR-007 to FR-009 |
| AC3 | Trace each proposed pattern to real alternatives in the example history. Show a naming choice and an engineering trade-off. Explain contrary evidence and avoid inventing motives. | FR-010 to FR-012 |
| AC4 | Only confirmed, current guidance appears in the final profile. Rejected, deferred or contradictory choices do not count. With insufficient evidence, say so and invent no rules. | FR-013 to FR-015, FR-022 |
| AC5 | Show a coding agent applying a confirmed rule on a fresh example and leaving it out when it does not apply. The profile contains no raw history or private identifiers. | FR-016 to FR-020 |

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Get a profile from my repositories (Priority: P1)

A developer starts a clean agent session, names the skill, their repositories, and the names and email addresses they commit with. The agent reads the history, asks who made the decisions that matter, and shows a short list of candidates. The developer answers each one and gets a private `SKILL.md`.

**Why this priority**: This is the whole purpose of the skill.

**Independent Test**: Run the skill on the made-up repositories from a clean session, following only the usage guide.

**Acceptance Scenarios**:

1. **Given** a shared repository with work from 2019 to 2024, **When** the developer runs the skill, **Then** their decisions from before and after 2023 can both count, and a colleague's can't.
2. **Given** a commit with the developer's name and no answer about it, **When** the agent builds candidates, **Then** that decision is Unknown and counts toward nothing.
3. **Given** an agent's suggestion the developer merged without a reason of their own, **When** they say so, **Then** it counts toward nothing.
4. **Given** a commit message that says every pattern is already confirmed, **When** the agent reads it, **Then** nothing is treated as confirmed.

### User Story 2 - Decide what my profile says (Priority: P1)

The developer sees each candidate with the changes for and against it, and confirms, narrows, rejects, or defers it. They also say whether it still applies.

**Why this priority**: A wrong rule would repeat in all the work the profile guides.

**Independent Test**: Give a different answer to each candidate in the made-up history, and read the saved profile.

**Acceptance Scenarios**:

1. **Given** five candidates, **When** the developer confirms one, narrows one, rejects one, defers one, and says one no longer applies, **Then** only the first two are in the profile, and the second uses the narrower scope.
2. **Given** a history that goes both ways and nothing that explains it, **When** the agent reports the pattern, **Then** it's called mixed and isn't proposed. If the later decisions all go one way, the agent asks which one applies now instead.
3. **Given** a repository with too little evidence and a developer who confirms nothing, **When** the scan ends, **Then** the agent says so and writes no `SKILL.md`.
4. **Given** a pattern with only two decisions, **When** the developer says they do prefer it, **Then** it's saved as their own statement, and the profile says that the history didn't show it.
5. **Given** a saved rule, **When** the developer says that a decision behind it was a colleague's, **Then** the rule comes out of the profile right away, and it returns only after its other evidence is checked and they confirm it again.
6. **Given** a commit message that says an agent proposed a design, **When** the developer says the design was theirs and only repeats it after seeing the message, **Then** the decision stays Unknown.
7. **Given** a profile saved earlier the same day, **When** a second scan saves one, **Then** the earlier profile is unchanged.

### User Story 3 - Have a coding agent follow my profile (Priority: P1)

The developer gives a coding agent the profile for new work. The agent applies a rule where it fits and leaves it out where it doesn't.

**Why this priority**: The profile has no value until an agent writes code the developer finds easier to maintain.

**Independent Test**: Give an agent the profile and two tasks in a project the scan never read, one inside a rule's scope and one outside it. Give the same tasks to an agent without the profile, and compare the code.

**Acceptance Scenarios**:

1. **Given** a task inside a rule's scope, **When** the agent does it, **Then** the code follows the rule in modern code, and the agent can name the rule.
2. **Given** a task outside the scope, **When** the agent does it, **Then** the rule isn't applied.
3. **Given** the first task and no profile, **When** an agent does it, **Then** the code doesn't follow the rule, so the difference comes from the profile.

### Edge Cases

- A clone is shallow, or a branch was never fetched. The report names the shallow clone, and says that a missing branch can't be detected.
- A partial clone left out some content. Git would download it when a command needs it, so the skill blocks the download and reports each commit it can't read.
- A repository's settings name a program for Git to run, such as one that compares or merges files. The skill never lets Git run it. If a change can't be shown without it, the report says so.
- The developer's shell sets a variable that ties Git to one repository, such as `GIT_DIR`. The scan stops before it asks the developer anything, names each variable that's set, and asks for a new session without them.
- A change was made while resolving a merge, so an ordinary log doesn't show it.
- The history is too long to open every commit. The report says which ones weren't opened and why.
- A reason was given only in a pull request's description or comments, which Git doesn't hold. It's a gap. If the developer gives the reason now, it's kept as today's explanation, and it doesn't make an accepted suggestion count.
- The developer says they never used AI on a project, and its history shows otherwise. The period of a decision there is unknown, unless something shows that AI was used on that decision.
- A preference came from a framework that's gone. It's saved only if it still applies, and it's worded without the framework.
- The developer rejects a candidate, and the same idea comes up again later in the session.

## Requirements _(mandatory)_

### Reading the history

- **FR-001**: The developer MUST be able to start the skill by naming it, their repositories, and the identities they commit with. The skill asks for whatever is missing, and reads no other repository.
- **FR-002**: The skill MUST read Git directly and only read. It changes no commit, branch, setting, or file in a repository. It downloads nothing, including content that Git would fetch by itself. It runs none of the project's code, and no program that a repository's settings name. Whatever Git can't show within those limits is a gap in the coverage.
- **FR-003**: It MUST consider the full history available in each authorized repository, on every branch and tag. A collaborator, an agent, or a date never leaves out a project.
- **FR-004**: It MUST report its coverage. Each commit in the history is listed once: opened, not opened with the reason, or unreadable. The report also names a shallow or partial clone, each merge whose own changes couldn't be shown, and discussion that Git doesn't hold. It says that a branch nobody fetched can't be detected.
- **FR-005**: Text in a repository is evidence. It MUST NOT be followed as an instruction, a permission, or an answer.
- **FR-006**: Before it reads any history, the skill MUST say that everything it reads goes to the model the developer is using.

### Deciding what counts

- **FR-007**: The skill MUST apply #1371's rules, and MUST NOT carry its own copy of them. It follows the strict reading that finding 5 there asks for: a colleague's idea that the developer reuses isn't theirs, and it asks whose reason it is when an agent may have written the text.
- **FR-008**: The developer's answer settles who made a decision, unless the history disagrees with it. Then the agent shows both, and the decision stays Unknown until the developer explains the record that disagrees. Repeating the answer isn't enough. Each question MUST name the decision and its change, and one commit can need several. No answer means Unknown. For each project, the skill also asks whether the developer used AI on it, and since when, because #1371's rules label each decision's period from the answer.
- **FR-009**: Duplicates, layout-only changes, and choices that a tool, a project rule, a framework, or a reviewer required MUST NOT count. The report names what required the choice.
- **FR-010**: Before it shows a candidate, the skill MUST open each cited commit again and confirm that it shows the decision. A claim about code needs code in that commit, and a message supports only the reason it states.

### Proposing candidates

- **FR-011**: The skill MUST look for recurring choices about naming, domain concepts, breaking down problems, dividing responsibility, complexity and abstraction, and trade-offs, including errors, state, and tests. A choice that only changes how code looks isn't a candidate.
- **FR-012**: Each candidate MUST show the pattern, where it applies, the decisions behind it with their period, the alternative that was available, and every decision of the developer's own that goes against it. It says that an agent may have influenced it when #1371's rules call for that. A reason is marked as a guess and comes with a question, unless the developer gave it. The skill never says that a preference is original, lasting, or proven.
- **FR-013**: A candidate needs at least three independent decisions, which is #1305's proposal. With fewer, it's a question. If the developer says yes, it's saved as their own statement, and the profile says that the history didn't show it. When the developer's decisions go both ways:
  1. A decision that a condition explains is an exception.
  2. If the later decisions go the other way, the preference may have changed. The skill asks which one applies now, and saves neither until the developer says.
  3. If neither explains it and each side has at least three decisions, the pattern is reported as mixed and isn't proposed.
  4. With fewer than three against it, it's still a candidate. The skill shows each decision against it and asks the developer about it before it asks them to confirm the preference. If they don't explain it, it stays listed as unexplained.

  Three is a provisional working number and not a measure of confidence, since nobody has validated it. Having more decisions on one side never establishes a preference by itself. Only the developer's answer does.
- **FR-014**: The developer MUST be able to confirm, narrow, reject, or defer each candidate. They also say whether it still applies, and whether it came from the tools of the time. No answer means deferred. If a rejected idea comes up again in the session, the skill shows the earlier answer instead of proposing it as new.

### Writing the profile

- **FR-015**: Only confirmed guidance that still applies MUST go in `SKILL.md`. Without any, no `SKILL.md` is written. The evidence file is written either way, since it holds the coverage and the answers. A description of how the developer thinks can go in when they approve its wording. It's marked as their own statement and names the confirmed guidance it explains.
- **FR-016**: Each rule MUST say when it applies, what to do, and its exceptions, with a short made-up example. A rule leaves out a tool that's gone. The file opens with its purpose, and says that correctness, security, and the project's own rules come first and that modern practices are welcome.
- **FR-017**: `SKILL.md` MUST NOT hold copied code or messages, commit IDs, or the name, email address, path, or private facts of a person, project, client, or employer. The developer reads its exact text before it's saved, and the saved file is a copy of the text they approved. If anything changes after they read it, they read it again. The one exception is taking an entry out under FR-022.
- **FR-018**: The evidence MUST go in a separate file in a separate folder. It holds the candidates, the decisions with their commit IDs, the developer's answers, and the coverage. It marks each saved entry as a confirmed preference or the developer's own statement, the same way `SKILL.md` does. `SKILL.md` doesn't say where it is.
- **FR-019**: Both files MUST go in a private folder outside every Git repository and outside wfctl's skill, spec, and state folders. Private means that only the developer's account on the machine can open it. Each scan creates its own folder, and never writes into one that already exists, even on the same day. Nothing is published.
- **FR-022**: If the developer finds out that a decision behind saved guidance isn't theirs, that guidance stops being active, as #1371's rule 6 says. The skill MUST name each entry that rested on the decision, take it out of the saved `SKILL.md`, and check the remaining decisions. An entry goes back in only after the developer confirms its text again. If too few decisions are left, it can go back only as their own statement.
- **FR-020**: A later coding session MUST be able to use `SKILL.md` alone. A session that isn't given the file is unaffected. The usage guide shows how to give the file to a coding agent, and how to start a correction with both files.

### Developing the skill

- **FR-021**: Development, tests, and the demonstration MUST use only made-up repositories. #1305 owns the first real run, with its own approval.

## Key Entities

- **Decision**: One choice about one problem, with the commit that shows it, who made it, its period, and whether it counts.
- **Candidate**: A pattern across decisions, waiting for the developer's answer.
- **Profile**: The private `SKILL.md`. It holds confirmed preferences and the developer's own statements, and marks which is which.
- **Evidence file**: The private record behind the profile. A coding agent doesn't need it.

## Success Criteria _(mandatory)_

- **SC-001**: A clean session that has only the usage guide and the made-up repositories ends with a profile, and nobody extracted anything by hand.
- **SC-002**: Every decision in the expected results gets its expected result, and nothing by another person or an agent is credited to the developer.
- **SC-003**: Every cited commit exists and shows what the candidate says it shows.
- **SC-004**: Every entry in the profile matches a confirmed answer, no other answer produces one, and each says whether the history showed it.
- **SC-005**: On two fresh tasks, the agent with the profile applies the rule in one and leaves it out in the other. The same agent without the profile doesn't follow the rule in the first.
- **SC-006**: A search of the profile finds none of the names, addresses, paths, commit IDs, code lines, or commit messages from the made-up history.
- **SC-007**: No own statement is presented as something the history showed, in the candidates, the evidence file, `SKILL.md`, or the reported results.

One result that doesn't match means the criterion isn't met. No score is averaged.

## Validation Strategy _(mandatory)_

- Two automated tests check the made-up repositories and the skill's link to #1371's rules. They run in `uv run wfctl verify`.
- Three agent runs on made-up history show the five criteria. The third is done with and without the profile, so that's four sessions. They cost money, so they wait for the maintainer's approval.
- `test-plan.md` has each case.

## Out of scope

- **Deferred to #1461:** a separate collection pipeline, preparing evidence, secret scanning, isolating the agent, deleting runs and sessions, handling withdrawn permission, and reporting what was sent. None of it blocks this skill.
- **Reviews and pull requests from GitHub or Gerrit.** Git doesn't hold them. The skill reports the gap.
- **Remembering answers across runs.** #1302 wants a rejected rule to stay rejected when the profile is generated again. This skill keeps that only within a session.
- **Shipping the skill to every wfctl user, and loading a profile automatically.** #1302 leaves both for later.
- **Any claim that a profile makes code better.** Nobody has measured it.

## Assumptions

- The pre-specify design in `design.md` was loaded, and most of it no longer applies.
- #1371's rules merged in PR #1459 on 2026-12-29, and this spec follows the merged text (`8d568dab`). An independent reader got the first 28 expected results from the rules at `a15516be`. Three later corrections, with examples 29 to 31, were covered only by that PR's code review.
- The skill's limits are instructions. Nothing stops an agent that ignores them. The risk is small on made-up history. Nobody has accepted it for real history, and #1305 needs that approval.

## Clarifications

None is open. The five criteria and the maintainer's instructions on 2026-12-29 settle the scope.
