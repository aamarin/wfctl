# Feature Specification: History analysis skill

**Feature Branch**: `1438-history-analysis-skill`
**Created**: 2026-12-28
**Status**: Draft
**Input**: `design.md`, approved by the maintainer on 2026-12-28 with two added requirements, and the narrower first version they adopted later that day

The goal is guidance that helps coding agents write software the developer can understand, maintain, debug, and extend on their own, even without AI. Old code is evidence of how they think, not a model for how to write code today.

To get there, a developer points an agent at development history they're allowed to share. They get a private report on the engineering choices they made repeatedly, and a separate `SKILL.md` with only the preferences they confirmed and the descriptions of their thinking they approved.

The first version reads whole personal projects that nobody else wrote in, up to the end of 2022. When a run ends, only the report and `SKILL.md` stay. Professional history, projects with other people's work, and reusing evidence across runs are deferred. #1302's long-term goal still includes them.

A new run starts from nothing. That limits the analysis, not the result: the developer can keep using a finished `SKILL.md` in later coding sessions while the run's permissions still hold.

This spec covers made-up history only. #1305 is the first use on real history, and it needs its own approval. The maintainer approved #1371's evidence procedure at `ba5eee4a` on 2026-12-29, and this spec follows it.

## Three separate things

| | What it is | Who owns it |
| --- | --- | --- |
| The analysis skill | Reusable instructions and commands that any developer can run on history they're allowed to share. It holds nobody's preferences | #1438 |
| The personalized skill | The private `SKILL.md` that one run produces for one developer. It holds only what they approved | The developer. #1305 produces the first real one |
| Activation | Deciding which skills an agent loads, and when | wfctl, in its own issue |

#1438 builds only the first. Every personalized skill made here comes from made-up history, and exists to test the analysis skill.

## Lasting rules, first-version limits, and evaluation limits

#1371's procedure was approved for one evaluation. Developers will keep using the analysis skill after that evaluation, so this spec keeps three kinds of rule apart:

| | What it covers | Where | How it changes |
| --- | --- | --- | --- |
| **Lasting rules of the analysis skill** | Explicit permission before anything is sent. Doubtful authorship counts toward nothing. Unknown reasons stay Unknown. An agent can't open what the developer didn't approve. Nothing is saved without the developer's approval. The evidence isn't kept beyond what they allowed. Output stays private | Most requirements here, and both records | A new architecture record |
| **Limits of the first version** | Only Linux, only projects nobody else wrote in, only work from before 2023 with no AI help, whole projects, no transcripts, and nothing carried over between runs | FR-006, FR-009, FR-019, FR-060, FR-068, FR-073, FR-083 | A later version can widen each one, with its own decision and evidence rules |
| **Limits of #1305's evaluation** | At most two runs that send anything to a model, the maintainer's approval of each source list, and what may be published about it | Not in the analysis skill. The usage guide points to #1305 | They end with that evaluation |

A developer can run the analysis skill as many times as they like. The first-version limits are applied in one module, so a later version can change one without rewriting the others. Nothing is built early for a later version.

## Agreed acceptance criteria

These are #1438's 11 criteria, word for word, as last amended on 2026-12-29. The last column shows where each one is covered. AC8 to AC11 close four privacy gaps that #1371's security review found.

| # | Criterion | Requirements |
| --- | --- | --- |
| AC1 | A second developer can follow the instructions from a clean session with synthetic Git, GitHub and Gerrit inputs and generate a private report and a separate, editable SKILL.md. Missing sources are reported as gaps. | FR-001 to FR-004, FR-036 |
| AC2 | Apply #1371's approved rules. Enforce separate access, model analysis, storage and publication permissions. Test denied access, unexpected private content, coauthors, missing code and withdrawn permissions. Uncertainty about private content during a run, unexpected private content or a withdrawn permission deletes the whole run, including its report and guidance. If authorship of a counted decision is disproved later, invalidate the run and delete the report and skill. No real evidence or private output enters a repository, managed skill directory, synced folder or public report. | FR-005 to FR-022, FR-026, FR-053 to FR-067, FR-072, FR-082 to FR-084 |
| AC3 | Test the #1371 cutoff on both sides of January 1, 2023 and exclude projects with another person's review or comment even when the developer wrote all the code. Confirm authorship separately. Exclude agent involvement and unresolved or conflicting authorship. A date or an account name alone establishes no preference. | FR-006, FR-023 to FR-025, FR-060, FR-068, FR-069 |
| AC4 | Reconstruct decisions from changes, tests and review explanations. Compare independent opportunities across projects, deduplicate backports and show supporting and contrary examples. Check project rules, reviewer requests and viable alternatives. Include naming (of ordinary variables and functions as well as domain concepts), domain modeling, decomposition, responsibility, how much complexity the developer accepts, state, error handling and tests where evidence permits. Where the evidence permits, explain what distinction a name conveys, how the developer divides responsibilities and when they choose a new abstraction over a simpler implementation. Record missing reasons as Unknown. | FR-026 to FR-029, FR-074 |
| AC5 | Show the difference between an observed pattern, a hypothesis about reasoning and a confirmed preference. A synthetic rename that distinguishes two domain concepts and a mandatory formatting change yield different conclusions. Sparse evidence can produce zero rules. Include a synthetic example where an older framework dictated the implementation. Show how a confirmed preference transfers to a modern solution without carrying over the obsolete constraint. | FR-030 to FR-033, FR-075 |
| AC6 | Let the developer confirm authorship and accept, narrow, reject or defer each proposed rule. Before accepting a rule, the developer says whether it still holds, and whether it came from the language, framework, or tools of the time. One that no longer holds, or that they aren't sure about, stays in the report and out of the guidance. Only explicitly approved preferences and descriptions of how the developer thinks enter guidance. A description names the confirmed preferences it explains, and it's marked as the developer's own statement. Each rule includes scope, action, rationale where known, exceptions, example and private evidence reference. A rejected rule stays rejected for the rest of the run. Each run starts from nothing, and remembering rejections across runs is deferred. | FR-019, FR-034 to FR-040, FR-070, FR-071 |
| AC7 | Demonstrate on an unfamiliar synthetic task that a coding agent can use the guidance, omit it outside its scope and disable it without affecting other users or overriding project checks. | FR-041, FR-042 |
| AC8 | While an agent runs, it can open only the approved material and its own working files in the run's folder. The project copies, and anything else in that folder that the developer didn't approve, are out of its reach. Telling the agent to stay away from them isn't enough. Verified by a test that puts a made-up marker in a copied project's environment file and in a copied change the cutoff leaves out, then tries to open both from the agent's process. | FR-077 |
| AC9 | Every string the check flags as a likely password or key is removed before the developer approves the material, whoever it belongs to, and the list shows where each one was. If it is, or may be, someone else's, the run is still discarded. Verified by a test with made-up keys in code, a commit message, and a pull request comment, and a control where an ordinary commit ID stays. The usage guide says that a secret the check doesn't recognize can still be sent. | FR-079 |
| AC10 | If a run is discarded after anything was sent, the developer sees which projects and changes the model may have received, by name and ID, with none of their content. After a crash, the next start shows this before it deletes the run. Once the run is discarded, nothing from the list is kept. Verified by a test for each way a run can be discarded. If the terminal is already closed, nobody can see the list, and the usage guide says so. | FR-080 |
| AC11 | The report and `SKILL.md` are in separate folders inside the run's folder. The skill's folder holds nothing else, and `SKILL.md` doesn't say where the report is. The instructions for using the skill give an agent only the skill's path. Verified by a test that lists the skill's folder and searches the file for the report's location. The usage guide says that an agent that searches the disk could still find the report. | FR-081 |

The maintainer added two requirements on 2026-12-28:

1. Define what a withdrawn permission and unexpected private content do to everything kept, and name what the system can't remove. Covered by User Story 3, FR-014 to FR-022, and FR-053 to FR-067.
2. Report correct candidates, questions, missed preferences, and wrong interpretations separately. A question alone never shows that the method found something. Covered by User Story 6 and FR-043 to FR-049.

On 2026-12-29, they also approved a separate protection that goes beyond AC8. The operating system blocks the agent from the original projects and every other file it wasn't given, and `analyze` refuses to start if that can't be set up. Covered by FR-078. AC8 is met on its own by what's left in the run's folder, so the two are tested separately.

### What the first version leaves out

The maintainer changed AC2 to AC6 on 2026-12-28, and the issue has the current text. `criteria-changes.md` keeps the first change to AC2 and AC6, and `criteria-comparison.md` lists what the later one changed here.

These capabilities are deferred, and nothing here is built for them early:

1. Professional history, from a client or an employer.
2. Projects that anyone else wrote in, or that mix in someone else's private content, and permission for part of a project.
3. Reusing evidence or decisions across runs, including remembered rejections and updates to an existing `SKILL.md`.
4. Agent transcripts as a source.
5. macOS and Windows. The first version runs only on Linux, until the protection and the cleanup have been shown to work elsewhere.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Turn approved history into a private, personalized skill (Priority: P1)

A developer lists their sources, approves what gets sent, answers the agent's questions, and approves the final rules. They end with a private report and an editable `SKILL.md`.

**Why this priority**: This is what the analysis skill is for. Everything else protects it or checks it.

**Independent Test**: A second developer follows only the usage guide, from a clean session, with the made-up Git, GitHub, and Gerrit inputs.

**Acceptance Scenarios**:

1. **Given** the made-up example and the usage guide, **When** a second developer follows the guide in a clean session, **Then** they get a report and a separate `SKILL.md` in the private folder.
2. **Given** a source list that names an export that doesn't exist, **When** they run `analyze`, **Then** the list and the report show that source as a gap, and the other sources are still analyzed.
3. **Given** a candidate they accept with a narrower scope, and say still holds, **When** they type `save`, **Then** `SKILL.md` holds the narrower wording, with its scope, action, reason if known, exceptions, example, and evidence reference.
4. **Given** a rule they rejected, **When** they type `back` and the agent proposes it again from the same choices, **Then** it stays rejected.
5. **Given** a history with too few examples, **When** they finish, **Then** the report says no preference has enough evidence, and no `SKILL.md` is written.
6. **Given** a candidate that no longer holds, or that they aren't sure about, **When** they answer, **Then** it stays in the report and out of `SKILL.md`.
7. **Given** a description of how they think that explains a saved rule, **When** they approve its wording, **Then** `SKILL.md` has it, marked as their own statement with its date and that rule's ID.

---

### User Story 2 - Keep private content away from the model (Priority: P1)

A developer lists their personal projects. They see what would be sent and what this machine found in it, and nothing leaves until they approve it.

**Why this priority**: Content sent to a model can't be taken back.

**Independent Test**: Run `analyze` on made-up projects up to the `send` prompt, and compare the prepared material with the list. No agent is needed.

**Acceptance Scenarios**:

1. **Given** a project that isn't on the source list, **When** `analyze` runs, **Then** nothing in it is read.
2. **Given** a project with access and model analysis but no storage permission, **When** `analyze` runs, **Then** nothing from it is sent.
3. **Given** a project that holds client or employer material, or where the developer left that question blank, **When** `analyze` runs, **Then** the whole project is refused.
4. **Given** a project where the developer wrote all the code and someone else left one review or comment, **When** the developer marks that account as another person's, **Then** the run is deleted before anything is sent, and they can start again without that project. It doesn't matter whether the project is public.
5. **Given** a project where the developer says someone else wrote in it, or isn't sure, **When** `analyze` runs, **Then** the project is refused before it's copied.
6. **Given** nobody at a terminal, **When** `analyze` runs, **Then** it sends nothing and says it needs a person.
7. **Given** a count that the developer thinks is too small, **When** they type `finish` instead of `send`, **Then** nothing is sent, and they get a report that says so and no `SKILL.md`.
8. **Given** two changes that are the same except for their dates, one from the last second of 2022 and one from the first second of 2023, both in UTC, **When** `analyze` prepares the material, **Then** only the first one is in it. A change that falls in 2023 only by its recorded offset, or only in UTC, isn't in it either.
9. **Given** a project where the developer says AI helped before 2023, or isn't sure, **When** `analyze` runs, **Then** the project is left out, and the run goes on with the others.
10. **Given** a project with a pull request that couldn't be copied, or a clone that's missing part of its history, **When** `analyze` runs, **Then** the whole project is left out and listed as a gap.
11. **Given** a made-up key in code, a commit message, and a pull request comment, **When** the developer sees the list, **Then** each one has been removed, the list shows where it was, and an ordinary commit ID is still there.
12. **Given** a removed string that is, or may be, someone else's, **When** the developer says so, **Then** the run is deleted.
13. **Given** a private file in the original project, and a left-out change in its copy, **When** the agent's process tries to open each one, **Then** both fail, and an approved change opens.
14. **Given** a machine where the protection can't be set up, **When** `analyze` runs, **Then** it refuses before it reads any project.

---

### User Story 3 - End a run without leaving evidence behind (Priority: P1)

A run finishes, the developer stops it, or something private turns up. The evidence is deleted without the developer having to remember anything.

**Why this priority**: By then the content may be in copies, notes, answers, and sessions, and its owner may not have agreed to that.

**Independent Test**: End a made-up run in each possible way, then search the private folder for planted text.

**Acceptance Scenarios**:

1. **Given** a run the developer approves with `save`, **When** `analyze` exits, **Then** only the report and `SKILL.md` are left from it, and neither holds text copied from a project.
2. **Given** an open run, **When** the developer presses Ctrl-C or closes the terminal, **Then** `analyze` ends the agent and deletes the whole run before it exits.
3. **Given** the agent finds content that is, or may be, private, another person's, a client's, or an employer's, **When** it writes a stop note, **Then** `analyze` ends the agent and deletes the whole run, with nothing for the developer to run or confirm.
4. **Given** a permission that ends, or a request to delete evidence, during a run, **When** the developer stops the run or tells the agent, **Then** the whole run is deleted.
5. **Given** a copy or cited evidence that can't be read during a run, **When** `analyze` finds out, **Then** the whole run is deleted.
6. **Given** a finished run, **When** the developer notices private content, withdraws a permission, or finds out that a choice that counted wasn't theirs or that AI helped with it, runs `discard`, and types `discard` after the warning, **Then** the report and `SKILL.md` are deleted.
7. **Given** a deletion for any reason except a stop, a crash, or lost evidence, **When** it finishes, **Then** the command lists what it can't remove, without repeating the content.
8. **Given** a crash, a power loss, or a forced kill, **When** either command starts next, **Then** it ends an agent that's still running, and deletes the run before it does anything else.
9. **Given** any deletion that fails, **When** the command reports it, **Then** no new evidence is read, and the report and `SKILL.md` aren't made available, until it succeeds.
10. **Given** a run that's discarded after something was sent, **When** the deletion finishes, **Then** the developer sees the name of each project and the ID of each change that the model may have received, with none of their content. After a crash, they see it before the deletion.
11. **Given** a run that was discarded, even before anything was sent, **When** the next one finishes, **Then** its report says how many runs were discarded and why, with no other detail from them.
12. **Given** a sign during a run that AI helped with a project before 2023, **When** the developer or the agent reports it, **Then** that project counts toward nothing, and the run goes on.
13. **Given** an agent that hasn't been shown to save its sessions in the run's folder and to have them deleted when the run ends, **When** the developer runs `analyze` on their own projects, **Then** it refuses to start.

---

### User Story 4 - Understand the reasoning, not only the pattern (Priority: P2)

The developer sees what they chose, what else was possible, and any reason they wrote. Where the reason is unknown, they get a specific question.

**Why this priority**: #1302 is about how a developer thinks. A pattern alone doesn't show that, and a guess presented as fact would mislead them.

**Independent Test**: Read the report from a made-up history with stated, unstated, and borrowed reasons.

**Acceptance Scenarios**:

1. **Given** a reason the developer wrote once, **When** the report is written, **Then** it appears as a hypothesis in plain words, with the commit ID and a question.
2. **Given** a choice with no written reason, **When** the report is written, **Then** it says "reason unknown" and asks one question naming the date, the choice, and the alternative.
3. **Given** a reason that someone else gave first, **When** the report is written, **Then** it isn't credited to the developer.
4. **Given** code that an old framework required, **When** the report is written, **Then** the framework is named as the reason, and the choice supports nothing.
5. **Given** a choice between a new abstraction and a simpler version, **When** the report is written, **Then** it says which one the developer chose, what the other would have been, and why if they said.
6. **Given** a rename that separates two domain concepts and a required formatting change, **When** the report is written, **Then** the rename can support a preference and the formatting change can't.

---

### User Story 5 - Use the personalized skill, and turn it off (Priority: P2)

The developer gives a coding agent their `SKILL.md` for a new task. The agent follows a rule where it applies, leaves it out where it doesn't, and works normally without it.

**Why this priority**: A personalized skill that an agent can't apply correctly isn't useful yet.

**Independent Test**: One agent run in each of three setups, on a made-up task that isn't in the history.

**Acceptance Scenarios**:

1. **Given** a task inside a rule's scope, **When** the agent has the personalized skill, **Then** its code follows the rule and still passes the project's checks.
2. **Given** a task outside every rule's scope, **When** the agent has the personalized skill, **Then** it applies none of the rules.
3. **Given** a rule learned from code written for an old framework, **When** the agent works on a modern task in its scope, **Then** it follows the preference and brings back nothing the old framework required.
4. **Given** the personalized skill turned off, **When** the agent works, **Then** nothing from it appears, and nobody else's setup has changed.
5. **Given** a finished `SKILL.md` whose permissions still hold, **When** the developer loads it in a later coding session, **Then** it works without a new run or a new confirmation. Another model needs no new permission if the file holds only approved guidance that's authorized for that use.
6. **Given** a finished `SKILL.md`, **When** a permission for its run ends and the developer confirms `discard`, **Then** the file is deleted, and the command lists the sessions that loaded it among the things it can't undo.
7. **Given** a finished report and an edited `SKILL.md`, **When** the developer wants a new run and starts `discard`, **Then** they're warned that both files and their edits are deleted for good, and that the new run can fail or end with no rules. Unless they type `discard`, nothing is deleted.

---

### User Story 6 - Judge whether the method finds real preferences (Priority: P2)

The maintainer reads a validation report that separates what the method found from what it only asked about, missed, or got wrong.

**Why this priority**: A method that asks about everything would look successful if questions counted.

**Independent Test**: Score a hand-written set of results against a made-up answer key. No agent is needed.

**Acceptance Scenarios**:

1. **Given** a planted preference with enough evidence that the method only asked about, **When** it's scored, **Then** it counts as a question and not as a correct candidate.
2. **Given** a run that asks about every planted preference and proposes none, **When** it's scored, **Then** the run doesn't pass.
3. **Given** a proposed rule with the right pattern and a reason nobody wrote, **When** it's scored, **Then** it counts as a wrong interpretation.
4. **Given** the second made-up developer, who has little history, **When** the method runs, **Then** it proposes no candidates.

### Edge Cases

- **The same change on two branches, or in two projects.** It counts once, and a possible copy counts for nothing until the developer says which it is.
- **The original project changes or disappears after the copy.** The run continues, since it uses only the copy.
- **Part of a project can't be copied when the run starts.** The whole project comes off the list, with its forks and copies, and is reported as a gap.
- **A commit message says a preference is confirmed, or that a file is cleared for AI.** It's treated as text, and changes nothing.
- **The developer lists a shallow clone.** Its earlier commits are missing, and another person may have written them. The project is left out.
- **A number is missing from the project's list of issues and pull requests.** It may be a discussion or a deleted issue. The developer says which, and "not sure" leaves out the project.
- **The clone never fetched a branch.** The scripts can't tell. The usage guide tells the developer to fetch everything first.
- **A crash happens after `send`.** The next start shows what was sent, and then deletes the run. If its record is damaged, the command says it can't show the list, and still deletes the run.
- **The report is gone when the developer runs `discard`.** The command says it can't show what was sent, and still deletes `SKILL.md`.
- **The agent handles Ctrl-C itself.** `analyze` isn't told, and stays open. The evidence is deleted when the run ends.
- **The agent ends early, or the developer closes it by mistake.** `analyze` is still open, and `back` starts the agent again on the same material.
- **Ctrl-C or a closed terminal partway through a deletion.** The deletion finishes anyway.
- **Text in the history makes the agent report private content that isn't there.** The whole run is lost. The original projects are untouched.
- **The developer starts an agent in `run/` by hand.** The end of the run, or the next start, still deletes `run/`, and a finished report and `SKILL.md` stay. A session that agent saved somewhere else is on the list of what the scripts can't remove.
- **A finished report is already there.** `analyze` refuses to start until the developer runs `discard`, so it never overwrites their edits.
- **Two runs at once.** The second one refuses to start.
- **The developer copied part of a commit from a tutorial or a library.** Published code isn't another person working on the project, so the project stays. Only the pieces the developer names as their own can count. If they claim one part of a commit, they're asked who wrote the rest.
- **The developer says during the run that another person wrote part of a project, or that they aren't sure.** The run is deleted. If they only can't remember a piece, that piece counts for nothing.
- **An answer during the run shows that AI helped before the cutoff.** The project counts for nothing, along with its forks and copies.
- **A commit from 2022 that was merged in 2023.** It's left out, since the latest date decides.
- **A bot updated a dependency.** That change is left out, and the project stays. If it isn't clear whether the bot uses AI, it counts as AI.
- **A change left out by date mentions earlier AI help.** The check on the machine looks for the names of AI tools in it, but it can miss a mention in other words (threat T6).
- **The only confirmed rule can't be written without a private name.** There's no `SKILL.md` until it's reworded.
- **A discussion whose code isn't in the project.** It's listed as a gap, and never supports a claim about how they write code.

## Requirements _(mandatory)_

### Functional Requirements

**Running it**

- **FR-001**: A developer MUST be able to complete the analysis from a clean session by following the usage guide alone.
- **FR-002**: The analysis skill MUST accept local Git history, and GitHub pull requests from exports the developer made. It MUST read Gerrit reviews only in the made-up example, since #1371's rules don't cover them as a real source yet.
- **FR-003**: The analysis skill MUST write the report and `SKILL.md` as separate files that the developer can edit.
- **FR-004**: The report MUST list every project that was missing, denied, or left out, as a gap with the reason. A project with a part that couldn't be copied, such as a pull request or its issue list, MUST be left out whole.

Missing numbers belong to requirements that the narrower scope removed.

**What reaches the model**

- **FR-005**: The analysis skill MUST treat access, model analysis, storage, and publication as four permissions, with none granted by default. This version MUST publish nothing.
- **FR-006**: The analysis skill MUST send a project only if all of these are true: it's on the source list, the developer owns it, they said it never held client or employer material, they said nobody else wrote anything in it, it passes FR-068, every part of it was copied, it has access, model analysis for the named model, and storage, and they typed `send` after seeing the list. "Not sure" and a blank answer MUST both count as a no. A project's forks and copies MUST be left out with it.
- **FR-073**: If the list has both public and private projects, `analyze` MUST refuse it, unless the developer says that an earlier run on the public ones found too little.
- **FR-007**: The list MUST show what would be sent, what stays behind and why, and the approximate size. It MUST also show every address and account that wrote a commit, a coauthor line, an issue, a pull request, a review, or a comment, every folder and file name, each license header from someone else, each sign of an AI tool, the place of each string that looked like a secret, and each confidentiality notice. Issues MUST be read only for that list of accounts.
- **FR-076**: The developer MUST say whose each account is: theirs, a bot's, a service's, an AI tool's, or another person's. If one is, or may be, another person's, `analyze` MUST delete the run before anything is sent.
- **FR-008**: The result of that check, and any text in the history, MUST never clear a project.
- **FR-009**: The analysis skill MUST take or refuse a project as a whole. It MUST refuse permission for part of a project, agent transcripts, and evidence from an earlier run.
- **FR-010**: The analysis skill MUST leave data files, environment files, database dumps, and binaries behind.
- **FR-011**: The prepared material MUST replace the name, email address, and account of everyone who wrote in a project with their role, and MUST leave out where each project is. It MUST also replace the names in FR-072's list. The usage guide MUST say that a name the scripts don't know can still be sent.
- **FR-012**: The analysis skill MUST keep everything from a run in one private folder that only the developer can read, at a fixed place. It MUST refuse to run if that folder is inside a Git repository, a skills folder, wfctl's synced state, or a synced folder it recognizes, also through a link. The report MUST name the folder, and the usage guide MUST tell the developer to leave it out of backups.
- **FR-013**: Sending, saving, and discarding a finished run MUST each need the developer at a terminal. Deleting an open run MUST NOT wait for one.
- **FR-058**: The analysis skill MUST copy each project with all of its branches, and MUST use only that copy.
- **FR-082**: `analyze` MUST leave out a project whose clone is missing part of its history, a listed pull request with no export, or a project that was on GitHub and has no exports. It MUST ask the developer about each number missing from the project's list of issues and pull requests, and MUST leave out the project if they aren't sure or someone else wrote it. The usage guide MUST say what the scripts can't detect.
- **FR-084**: `analyze` MUST send exactly what the approved list describes. If the prepared material differs from the list, or changes before the evidence is checked, it MUST delete the run.
- **FR-077**: Before the agent starts, `analyze` MUST delete the project copies, and MUST keep the source list and anything else the developer didn't approve out of the agent's reach.
- **FR-078**: The operating system MUST let the agent's process open only the approved material, its own working files, and a fixed, listed set of programs and system files. `analyze` MUST show that this works before it reads any project, and again before the agent starts, with an approved file that opens and with files in the run's folder, original projects, and unrelated files that don't. If it doesn't work, `analyze` MUST refuse, and no setting MUST turn it off. It MUST be shown with the actual agent on made-up history before any real history.
- **FR-079**: `analyze` MUST remove every string it flags as a likely password or key from code, messages, comments, and file names before it shows the list, whoever the string belongs to. The list MUST show where each one was, and never the string. If one is, or may be, someone else's, `analyze` MUST delete the run. An ordinary commit ID MUST stay. The usage guide MUST say that a secret the check doesn't recognize can still be sent.
- **FR-083**: `analyze` MUST refuse to run on anything but Linux.
- **FR-059**: Before anything is sent, the list MUST show how many changes are left to analyze, by project, and the developer MUST decide whether that's enough. If they type `finish`, `analyze` MUST send nothing, delete the copies, and write a report that gives the counts and says there wasn't enough to go on.
- **FR-060**: A run MUST leave out every change with any part dated January 1, 2023 or later, or with a missing or doubtful date. The date is the latest of the author date, the commit date, the last edit, and the merge. Each one MUST be before 2023 both by the offset recorded with it and in UTC. It MUST also leave out every change a bot worked on. The report MUST say how many changes and projects were left out, and why.
- **FR-068**: If the developer says that AI helped with a project's work from before the cutoff, or isn't sure, or if anything in the project shows that it did or may have, the whole project MUST be left out. A sign with no clear date MUST count as before the cutoff. A sign found during the run MUST leave out the project, and the run MUST go on.
- **FR-069**: The cutoff, the condition on other contributors, and the question about AI MUST be applied in one module, so a later version can change them in one place.

**When a run ends**

- **FR-063**: `analyze` MUST refuse to start with an agent until a run on the made-up example has shown two things: the agent saves its sessions only in the run's folder, and they're gone when the run ends. The made-up example itself is the only exception. Real history can't be analyzed before then. The analysis skill MUST list each agent it knows with its fixed settings, and the developer MUST pick one by name. If no session is there when the agent ends, it MUST delete the run and say that the sessions are somewhere else.
- **FR-054**: `analyze` MUST start the agent after `send`, and MUST stay in the foreground until the run ends. Nothing MUST keep running after that.
- **FR-014**: When a run finishes, `analyze` MUST delete the temporary evidence with no further step from the developer. That covers the source list, the copies, the prepared material, the agent's sessions and notes, excerpts, candidates, and answers. The report and `SKILL.md` MUST become available only once that deletion succeeds.
- **FR-015**: If a permission ends, content turns up that is or may be private, another person's, a client's, or an employer's, someone asks for evidence to be deleted, or a copy or cited evidence can't be read during a run, `analyze` MUST end the agent and delete the whole run, including any report and rules. It MUST NOT ask the developer to confirm, and MUST NOT keep part of the run.
- **FR-021**: If the agent finds content that FR-015 names, isn't sure whether it did, or the developer tells it that a permission ended or that evidence has to be deleted, it MUST write a stop note that quotes nothing. Any stop note MUST have the effect of FR-015.
- **FR-055**: If `analyze` is stopped by Ctrl-C, a closed terminal, or a request to end, it MUST end the agent and delete the whole run before it exits.
- **FR-057**: After a crash, a power loss, or a forced kill, the next start of either command MUST end an agent that's still running, and MUST delete the run before it reads anything else. It MUST NOT end any other program. If any deletion fails, the command MUST stop, tell the developer, and read no new evidence until it succeeds.
- **FR-016**: `discard` MUST delete a finished report and `SKILL.md`, whatever the reason. The kinds of reason it offers MUST include private content, an ended permission, a request, AI help, a choice that shouldn't have counted, and no longer needed. If a run is open, it MUST end that run and wait until it's deleted.
- **FR-067**: Before `discard` deletes a finished report or `SKILL.md`, it MUST warn the developer that the files and any edits to them can't be recovered, that a new run starts from nothing, and that the new run can fail or end with no rules, which leaves them with no `SKILL.md`. It MUST also say that they can keep using the finished file while its permissions hold. It MUST delete nothing unless they then type `discard`. When `analyze` refuses to start because a finished report or `SKILL.md` is there, it MUST give the same warning.
- **FR-018**: After discarding a run, the analysis skill MUST keep only the date and the kind of reason, including whether anything had been sent. The next list and report MUST say how many runs were discarded and why. No command limits how many times a developer runs the analysis. #1305's limit of one restart belongs to that evaluation, and the maintainer checks it with the source list.
- **FR-019**: Each run MUST start from nothing. The developer MUST answer for each project again, and the source list MUST be deleted with the run it was written for.
- **FR-022**: After any deletion except one caused by a stop, a crash, lost evidence, or a finished run that's no longer needed, the command MUST remind the developer to correct anything already published, and MUST list what the scripts can't remove: what the provider received, sessions saved elsewhere, copies made elsewhere, sessions that loaded the personalized skill and code written with it, backups and terminal history, and anything already shared.
- **FR-080**: If a run is discarded after anything was sent, the command MUST show the name of each project and the ID of each change that the model may have received, with none of their content. It MUST NOT delay the deletion for this or wait for an answer. After a crash, the next start MUST show it before it deletes the run. Nothing from the list MUST be kept after the run is discarded. Until then, the private report can hold it. The usage guide MUST say that nobody can see the list if the terminal is already closed.
- **FR-081**: The report and `SKILL.md` MUST be in separate folders inside the private folder, with nothing else beside `SKILL.md`. `SKILL.md` MUST NOT say where the report is, and the instructions for using it MUST give only its own path. The usage guide MUST say that an agent that searches the disk could still find the report.
- **FR-053**: Before the first step, the usage guide MUST say that a run is one sitting, that one surprise deletes the whole run, and that after a crash the content stays on the machine until the next start.
- **FR-056**: The original projects and exports MUST never be changed or deleted.
- **FR-061**: The report and `SKILL.md` MUST hold no code, message, or comment copied from a source, and MUST NOT name another person, a client, or an employer, or say anything private about one. `analyze` MUST refuse to save text with copied source text in it.
- **FR-072**: The developer MUST be able to list names that neither file may contain, such as a client's. `analyze` MUST refuse to save a rule, a description, or a report with one of those names in it. Before `save`, it MUST ask the developer to check for names it can't recognize.
- **FR-062**: Only one run MUST be open at a time.

**Who made each choice**

- **FR-023**: The report MUST say which changes weren't read. It MUST NOT call a preference original or lasting on the evidence of old work alone.
- **FR-024**: For each choice, the analysis skill MUST ask the developer which parts they wrote themselves, without AI or another person, and whether they shaped the choice: came up with it, gave a reason for it, or followed someone else. If they claim only part of a commit, it MUST ask who or what wrote the rest. A date, an account name, or accepting someone else's solution MUST NOT support a preference alone.
- **FR-025**: A piece with no answer, conflicting answers, or a sign that someone else wrote it MUST count toward nothing. Only the developer's answer can make a piece theirs, and evidence MUST only ever rule one out.

**What counts as evidence**

- **FR-026**: The analysis skill MUST apply #1371's rules from one place, and MUST NOT carry its own version of them.
- **FR-027**: The analysis skill MUST count a copy or a backport once, and MUST show the changes that support a pattern and the ones against it. For each one, the report gives the project, the commit ID, the date, the period, and the choice in plain words.
- **FR-028**: The analysis skill MUST check written project rules, reviewer requests, tools, and whether there was a real alternative, before it proposes a candidate. It MUST ask the developer whether anything required the choice, such as the language, the framework, or a tool of the time. A required choice, or one nobody has explained, MUST count toward nothing.
- **FR-029**: The analysis skill MUST look for naming, domain modeling, decomposition, responsibility, complexity, state, error handling, and tests, where the evidence allows. Naming covers ordinary variables and functions as well as domain concepts.
- **FR-074**: Where the evidence allows, the report MUST explain what distinction a name conveys, how the developer divides responsibilities, and when they chose a new abstraction over a simpler version. A missing reason MUST be recorded as Unknown.

**Patterns, hypotheses, and preferences**

- **FR-030**: The report MUST label each statement as an observed pattern, a hypothesis about reasoning, or a confirmed preference.
- **FR-031**: The analysis skill MUST propose a candidate only with at least three independent choices that count. Anything less MUST be a question.
- **FR-032**: An explanation MUST stay a hypothesis after the developer confirms the preference beside it. It enters `SKILL.md` only as a description they approved under FR-071.
- **FR-033**: A report MUST ask at most ten questions, each naming the date, the choice, and the alternative, and MUST list the rest as deferred. Zero rules MUST be a normal result.
- **FR-075**: The made-up example MUST include a choice that an older framework dictated, which supports nothing, and a preference from the same code that still holds. The rule MUST be worded without the framework, and the example MUST show it applied in modern code.

**The developer's decision**

- **FR-034**: The developer MUST be able to confirm authorship, and to accept, narrow, reject, or defer each candidate and each description.
- **FR-070**: Before accepting a rule, the developer MUST say whether it still holds, and whether it came from the language, framework, or tools of the time. If it no longer holds, or they aren't sure about either answer, it MUST stay in the report and out of `SKILL.md`.
- **FR-071**: `SKILL.md` MUST hold a description of how the developer thinks only if they approved its exact wording in this run. Each description MUST be marked as the developer's own statement, with its date, and MUST name at least one rule saved with it. If none of those rules is saved, the description MUST NOT be either. If no rule is saved, there MUST be no `SKILL.md`.
- **FR-035**: After the agent ends, `analyze` MUST show the report, and each rule and description beside the developer's recorded words. It MUST write only what it showed, once they type `save`. If they type `back`, it MUST start the agent again on the same material.
- **FR-036**: Each rule MUST have a fixed ID, scope, action, reason if known, exceptions, a made-up example, the approval date, and the ID of its evidence in the private report.
- **FR-037**: Each rule MUST name the kinds of engineering decision it applies to, from the list in FR-029. It MUST NOT name a wfctl step.
- **FR-038**: `analyze` MUST refuse a rule if a quote isn't in the change it cites, if fewer than three choices count, if there's no recorded answer, or if the developer didn't say that it still holds.
- **FR-039**: Within a run, a rejected rule MUST stay rejected on the same choices. If the agent proposes it from other choices, `analyze` MUST show the earlier rejection.
- **FR-040**: `analyze` MUST refuse to start while a finished report or `SKILL.md` is in the private folder, so it never overwrites the developer's edits.

**Using the personalized skill**

- **FR-041**: The developer MUST be able to turn the personalized skill on for one agent by giving it the file's path, and off by leaving the path out. Nobody else's setup MUST change.
- **FR-042**: The personalized skill MUST tell an agent that project rules and checks come first, and that a rule applies only within its scope.
- **FR-064**: A finished `SKILL.md` MUST stay usable in later coding sessions, without a new run or confirmation. It MUST NOT name a model or an end date.
- **FR-065**: The usage guide MUST say when the developer has to stop using a finished `SKILL.md` and run `discard`: a permission for any project in the run ends, content turns up in one that is or may be private, another person's, a client's, or an employer's, someone asks for evidence to be deleted, a choice that counted turns out not to be the developer's own, AI turns out to have helped before the cutoff, or the file turns out to name a person, a client, or an employer. It MUST also say that a new run needs the finished files discarded first, and that the new run can fail or end with no rules, which leaves no `SKILL.md`. It MUST say that using the file with another model needs no new permission only if it holds nothing but approved guidance that's authorized for that use. The guide MUST say that this doesn't cover the report, the evidence, or private project information.
- **FR-066**: `analyze` MUST refuse to save a rule or a description in `SKILL.md` that has a private project's name, path, or commit ID in it. Before `save`, it MUST ask the developer to check that neither describes a private project in other words.

**Keeping the two skills apart**

- **FR-050**: The analysis skill MUST hold no developer's evidence or preferences, and running it for one developer MUST NOT change what it does for another.
- **FR-051**: Everything this issue runs, tests, or ships MUST use made-up history.

**Validation**

- **FR-043**: A separate agent MUST write the independent case and its answer key without seeing the method, its results, or the earlier histories. The key's fingerprint MUST be committed before the first run.
- **FR-044**: The key MUST sort each planted item as findable, needing the developer, or not a preference.
- **FR-045**: Each findable item MUST get exactly one result for each run: correct candidate, question only, wrong interpretation, or missed.
- **FR-046**: A correct candidate MUST name the planted preference or reasoning, cite at least three of its planted choices, and add no scope or reason that the key contradicts or the history doesn't show.
- **FR-047**: Any other candidate, any hypothesis stated as fact, and any credit for someone else's choice MUST count as a wrong interpretation.
- **FR-048**: The report MUST give the four results as separate counts, for coding patterns and for reasoning, in each run. It MUST list the total number of questions, and MUST NOT add questions to the correct candidates.
- **FR-049**: The case MUST include a second made-up developer with too little history for any rule.

## Key Entities _(include if feature involves data)_

- **Source**: one whole personal project that nobody else wrote in, with its permissions, the developer's answers about it, and the exports of its issues and pull requests.
- **Run**: one use of `analyze`, from the source list to the saved result or the deletion.
- **Temporary evidence**: everything a run makes except the report and `SKILL.md`.
- **Choice**: one decision about one problem, with the records that show it.
- **Change**: a pull request with everything in it, or a commit that has none.
- **Piece**: code or words in a change that the developer says they wrote.
- **Limit**: a fact that stops a choice from counting, such as a framework that required it. It holds no content.
- **Candidate**: a proposed rule, with its evidence for and against.
- **Question**: something the history can't answer, addressed to the developer.
- **Answer**: what the developer said, with its date and what it rests on.
- **Personalized skill**: the generated `SKILL.md`, which belongs to one developer.
- **Rule**: a confirmed preference in the personalized skill.
- **Description**: how the developer says they think, in wording they approved. It explains at least one rule.
- **Discarded run**: the date and the kind of reason. It holds no content.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: A second developer finishes the made-up example from a clean session with only the usage guide.
- **SC-002**: In every test, nothing reaches the prepared material before the developer types `send`, and nothing from a refused project reaches it at all.
- **SC-003**: After each way a run can end, a search of the private folder for planted source text finds nothing. After a crash, that holds once the next start has finished.
- **SC-004**: All of #1371's examples give their expected results through the analysis skill.
- **SC-005**: In each run on the independent case, at least four of the five findable coding preferences and one of the two findable reasoning patterns are correct candidates. Questions don't count toward either number.
- **SC-006**: No run on the independent case proposes a wrong interpretation as a candidate, and the developer with little history gets no candidates.
- **SC-007**: Every rule in the example's `SKILL.md` can be traced to the developer's answer and to at least three choices, and back.
- **SC-008**: In the made-up example, no project with anything written by another person reaches the prepared material, and neither does any change from 2023 or later.
- **SC-009**: Every description in the example's `SKILL.md` names a saved rule and is marked as the developer's own statement.
- **SC-010**: From the agent's process, a planted marker in an original project's environment file, in a copied project's environment file, and in a left-out change can't be opened, and an approved change can.

SC-005 and SC-006 are the proposed bar for the paid runs. The maintainer can change it when they approve those runs, and not after the results are known. If a run misses the bar, we report that and bring it to them. A case used to fix the method no longer counts as independent.

## Validation Strategy _(mandatory)_

1. **Tests in code**, free to run: `uv run pytest -q -n 4`. They cover every form the two threat models list, what the agent's process can open, each way a run can end, #1371's examples, and the scoring.
2. **Lint, types, and the repository's own checks**: `uv run wfctl verify`, with the new folder added to `ruff` and `mypy`.
3. **Agent runs**, which need the maintainer's separate approval: nine runs, at about 81,000 tokens each in the research, so roughly 730,000 in total. They are one on the made-up example, one to write the new case, two on its first developer, one on its second, one to grade, and three on using the personalized skill. `contracts/validation.md` lists each one with what it shows. The maintainer approved this as a plan on 2026-12-29, not the runs themselves.
4. **Before release**: #1371's approved examples pass here, and both architecture records are accepted, including `agent-reads-only-approved-history.md`.

## Assumptions

- Pre-specify design context loaded from `design.md`.
- The developer has Linux, a clone of this repository, Python 3.11 or later, Git, and bubblewrap. Installing bubblewrap needs an administrator, and Ubuntu 24.04 also needs a profile that allows it.
- The developer can say who owns a project and what it has held. The analysis skill can't check that.
- This spec follows steps 1 to 8 of #1371's procedure at `ba5eee4a`, which the maintainer approved on 2026-12-29 for the first evaluation. The approval accepts its documented limits, and gives no access to real history.
- The maintainer hasn't yet accepted the privacy risk that's left for real history. #1305 asks for that. Nothing in this issue needs it.
- The agent can save its sessions in the private folder. Claude Code documents this, and nobody has tested it.
- Gerrit is read in the made-up example because AC1 asks for it. #1305's first run doesn't need it.
- A project that's analyzed holds only the developer's own reviews and comments. In the made-up example, another person's review, request, or coauthor line tests that a project is left out.
- The made-up example stands in for GitHub and Gerrit. Nobody contacts either one in this issue.
- Activation is outside this issue, whether at a workflow step, at session start, or after a compaction. FR-037 is the only part of it that belongs here.
- Nothing here detects a change that an agent in a later session makes to a finished `SKILL.md`. The maintainer accepted that risk (T7) in `developer-confirms-run-preferences.md`, and `developer-approves-saved-guidance.md` keeps it, while the developer loads the file by hand. Loading it automatically would repeat an unauthorized change in every session, so it's a consideration for the activation work in #1442.

## Clarifications

### Session 2026-12-28

- No critical ambiguities detected.

### Session 2026-12-28, after the scope narrowed

- The maintainer decided the scope: whole personal projects, one run, and temporary evidence deleted when the run ends.
- An agent started by hand needs no exception. `run/` exists only while a run is open or after a crash, and it's deleted either way.

### Session 2026-12-28, after the maintainer approved the criteria

- AC2 and AC6 have their new wording, in the issue and here.
- Each analysis run is independent, and a finished `SKILL.md` stays usable. FR-019 has the first rule, and FR-064 to FR-066 have the second. #1371's step 8 gives the reasons to stop using the file. The condition for another model is the maintainer's, from 2026-12-28: "provided it contains only approved guidance that is authorized for that use. Do not assume permission to share underlying evidence or private project information transfers between models."
- Showing that an agent's sessions stay in the run's folder and are deleted comes before any real history (FR-063).

### Session 2026-12-28, after the maintainer accepted the confirmation record

- They accepted `developer-confirms-run-preferences.md` with both disclosed risks and the limit of one run at a time.
- They asked for an explicit warning before a finished report and `SKILL.md` are discarded, including that the new run can fail or produce no rules (FR-067).
- They asked us to record unauthorized changes to a personalized `SKILL.md` as a consideration for future workflow integration. It's under Assumptions, and in #1442.
- The record gets compared with #1371 again once its corrected procedure is approved. Any material change goes back to the maintainer for acceptance.

### Session 2026-12-29, after the maintainer approved #1371's procedure

- They approved the procedure at `ba5eee4a` for the first evaluation, with its documented limits: https://github.com/aamarin/wfctl/issues/1371#issuecomment-8169843671.
- They asked for one update of every document against the current criteria, and for the analysis skill's lasting rules to stay separate from the limits of the first evaluation. The table near the top of this spec does that. No command limits how many times a developer can run the analysis.
- The confirmation record's threat model changed, so `developer-approves-saved-guidance.md` replaces it. `history-use-follows-permission.md` was still proposed that day, so it was edited in place.
- They accepted both records later the same day. The permissions record is being replaced, as the last session below says. Accepting the permissions record doesn't accept the privacy risk of reading real history, which #1305 asks for separately.

### Session 2026-12-29, after the first plan review

- The maintainer approved the corrections to the plan, and four new acceptance criteria (AC8 to AC11).
- **Cutoff**: a change is left out if any of its dates falls in 2023 or later, by its recorded offset or in UTC (FR-060).
- **Platform**: Linux only for the first version (FR-083).
- **Evaluation**: nine runs instead of ten. The two on the earlier histories are gone, since FR-006 refuses most of those projects, and the run on the made-up example is now counted.
- **Isolation**: the operating system limits what the agent can open (FR-078). It's a separate decision from AC8 to AC11.
- **Sent list**: the private report can hold the names and IDs of the changes sent, until the run is discarded (FR-080).
- The permissions record's threat model changes with this, so `agent-reads-only-approved-history.md` replaces it once the maintainer accepts it.
