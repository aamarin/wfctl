# Feature Specification: History analysis skill

**Feature Branch**: `1438-history-analysis-skill`
**Created**: 2026-12-28
**Status**: Draft
**Input**: `design.md`, approved by the maintainer on 2026-12-28 with two added requirements, and the narrower first version they adopted later that day

A developer points an agent at development history they're allowed to share. They get a private report on the engineering choices they made repeatedly, and a separate `SKILL.md` with only the preferences they confirmed.

The first version reads whole personal projects, in one run. When the run ends, only the report and `SKILL.md` stay. Professional history, projects that mix in someone else's private content, and reusing evidence across runs are deferred. #1302's long-term goal still includes them.

A new run starts from nothing. That limits the analysis, not the result: the developer can keep using a finished `SKILL.md` in later coding sessions while the run's permissions still hold.

This spec covers made-up history only. #1305 is the first use on real history, and it needs its own approval. The analysis skill isn't released until the maintainer approves #1371's evidence procedure and the two agree.

## Three separate things

| | What it is | Who owns it |
| --- | --- | --- |
| The analysis skill | Reusable instructions and commands that any developer can run on history they're allowed to share. It holds nobody's preferences | #1438 |
| The personalized skill | The private `SKILL.md` that one run produces for one developer. It holds only what they confirmed | The developer. #1305 produces the first real one |
| Activation | Deciding which skills an agent loads, and when | wfctl, in its own issue |

#1438 builds only the first. Every personalized skill made here comes from made-up history, and exists to test the analysis skill.

## Agreed acceptance criteria

These are #1438's seven criteria, word for word, as amended on 2026-12-28. The last column shows where each one is covered.

| # | Criterion | Requirements |
| --- | --- | --- |
| AC1 | A second developer can follow the instructions from a clean session with synthetic Git, GitHub and Gerrit inputs and generate a private report and a separate, editable SKILL.md. Missing sources are reported as gaps. | FR-001 to FR-004, FR-036 |
| AC2 | Apply #1371's approved rules. Enforce separate access, model analysis, storage and publication permissions. Test denied access, unexpected private content, coauthors, missing code and withdrawn permissions. Unexpected private content or a withdrawn permission deletes the whole run, including its report and guidance. No real evidence or private output enters a repository, managed skill directory, synced folder or public report. | FR-005 to FR-022, FR-053 to FR-067 |
| AC3 | Start with confirmed pre-AI work. Separate AI-assisted work and unknown periods. Distinguish who proposed, reasoned about and chose each solution. An account name or acceptance of agent output alone establishes no preference. Unresolved authorship stays Unknown. | FR-023 to FR-025 |
| AC4 | Reconstruct decisions from changes, tests and review explanations. Compare independent opportunities across projects, deduplicate backports and show supporting and contrary examples. Check project rules, reviewer requests and viable alternatives. Include naming, domain modeling, decomposition, responsibility, state, error handling and tests where evidence permits. | FR-026 to FR-029 |
| AC5 | Show the difference between an observed pattern, a hypothesis about reasoning and a confirmed preference. A synthetic rename that distinguishes two domain concepts and a mandatory formatting change yield different conclusions. Sparse evidence can produce zero rules. | FR-030 to FR-033 |
| AC6 | Let the developer confirm authorship and accept, narrow, reject or defer each proposed rule. Only explicitly approved choices enter guidance. Each rule includes scope, action, rationale where known, exceptions, example and private evidence reference. A rejected rule stays rejected for the rest of the run. Each run starts from nothing, and remembering rejections across runs is deferred. | FR-034 to FR-040, FR-019 |
| AC7 | Demonstrate on an unfamiliar synthetic task that a coding agent can use the guidance, omit it outside its scope and disable it without affecting other users or overriding project checks. | FR-041, FR-042 |

The maintainer added two requirements on 2026-12-28:

1. Define what a withdrawn permission and unexpected private content do to everything kept, and name what the system can't remove. Covered by User Story 3, FR-014 to FR-022, and FR-053 to FR-067.
2. Report correct candidates, questions, missed preferences, and wrong interpretations separately. A question alone never shows that the method found something. Covered by User Story 6 and FR-043 to FR-049.

### What the first version leaves out

The maintainer approved smaller wording for AC2 and AC6 on 2026-12-28, and the issue has it. The other five criteria didn't change. `criteria-changes.md` keeps the old and new wording.

These capabilities are deferred, and nothing here is built for them early:

1. Professional history, from a client or an employer.
2. Projects that mix in someone else's private content, and permission for part of a project.
3. Reusing evidence or decisions across runs, including remembered rejections and updates to an existing `SKILL.md`.
4. Agent transcripts as a source.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Turn approved history into a private, personalized skill (Priority: P1)

A developer lists their sources, approves what gets sent, answers the agent's questions, and approves the final rules. They end with a private report and an editable `SKILL.md`.

**Why this priority**: This is what the analysis skill is for. Everything else protects it or checks it.

**Independent Test**: A second developer follows only the usage guide, from a clean session, with the made-up Git, GitHub, and Gerrit inputs.

**Acceptance Scenarios**:

1. **Given** the made-up example and the usage guide, **When** a second developer follows the guide in a clean session, **Then** they get a report and a separate `SKILL.md` in the private folder.
2. **Given** a source list that names an export that doesn't exist, **When** they run `analyze`, **Then** the list and the report show that source as a gap, and the other sources are still analyzed.
3. **Given** a candidate they accept with a narrower scope, **When** they type `save`, **Then** `SKILL.md` holds the narrower wording, with its scope, action, reason if known, exceptions, example, and evidence reference.
4. **Given** a rule they rejected, **When** they type `back` and the agent proposes it again from the same choices, **Then** it stays rejected.
5. **Given** a history with too few examples, **When** they finish, **Then** the report says no preference has enough evidence, and no `SKILL.md` is written.

---

### User Story 2 - Keep private content away from the model (Priority: P1)

A developer lists their personal projects. They see what would be sent and what this machine found in it, and nothing leaves until they approve it.

**Why this priority**: Content sent to a model can't be taken back.

**Independent Test**: Run `analyze` on made-up projects up to the `send` prompt, and compare the prepared material with the list. No agent is needed.

**Acceptance Scenarios**:

1. **Given** a project that isn't on the source list, **When** `analyze` runs, **Then** nothing in it is read.
2. **Given** a project with access and model analysis but no storage permission, **When** `analyze` runs, **Then** nothing from it is sent.
3. **Given** a project that holds client or employer material, or where the developer left that question blank, **When** `analyze` runs, **Then** the whole project is refused.
4. **Given** a private project with a second author who hasn't agreed, **When** `analyze` runs, **Then** the whole project is refused, and the list names that author.
5. **Given** a public project the developer owns, with other contributors, **When** they approve the list, **Then** it's analyzed, and only the developer's own choices can support a preference.
6. **Given** nobody at a terminal, **When** `analyze` runs, **Then** it sends nothing and says it needs a person.
7. **Given** too few commits that could qualify, **When** `analyze` counts them, **Then** it stops before anything is sent.

---

### User Story 3 - End a run without leaving evidence behind (Priority: P1)

A run finishes, the developer stops it, or something private turns up. The evidence is deleted without the developer having to remember anything.

**Why this priority**: By then the content may be in copies, notes, answers, and sessions, and its owner may not have agreed to that.

**Independent Test**: End a made-up run in each possible way, then search the private folder for planted text.

**Acceptance Scenarios**:

1. **Given** a run the developer approves with `save`, **When** `analyze` exits, **Then** only the report and `SKILL.md` are left from it, and neither holds text copied from a project.
2. **Given** an open run, **When** the developer presses Ctrl-C or closes the terminal, **Then** `analyze` ends the agent and deletes the whole run before it exits.
3. **Given** the agent finds private content nobody permitted, or client or employer material, **When** it writes a stop note, **Then** `analyze` ends the agent and deletes the whole run, with nothing for the developer to run or confirm.
4. **Given** a permission that ends, or a request to delete evidence, during a run, **When** the developer stops the run or tells the agent, **Then** the whole run is deleted.
5. **Given** a copy or cited evidence that can't be read during a run, **When** `analyze` finds out, **Then** the whole run is deleted.
6. **Given** a finished run, **When** the developer notices private content or withdraws a permission, runs `discard`, and types `discard` after the warning, **Then** the report and `SKILL.md` are deleted.
7. **Given** a deletion caused by private content, an ended permission, or a request, **When** it finishes, **Then** the command lists what it can't remove, without repeating the content.
8. **Given** a crash, a power loss, or a forced kill, **When** either command starts next, **Then** it ends an agent that's still running, and deletes the run before it does anything else.
9. **Given** any deletion that fails, **When** the command reports it, **Then** no new evidence is read, and the report and `SKILL.md` aren't made available, until it succeeds.
10. **Given** a run that was discarded, even before anything was sent, **When** the next one finishes, **Then** its report says how many runs were discarded and why, with no other detail from them.
11. **Given** an agent that hasn't been shown to save its sessions in the run's folder and to have them deleted when the run ends, **When** the developer runs `analyze` on their own projects, **Then** it refuses to start.

---

### User Story 4 - Understand the reasoning, not only the pattern (Priority: P2)

The developer sees what they chose, what else was possible, and any reason they wrote. Where the reason is unknown, they get a specific question.

**Why this priority**: #1302 is about how a developer thinks. A pattern alone doesn't show that, and a guess presented as fact would mislead them.

**Independent Test**: Read the report from a made-up history with stated, unstated, and borrowed reasons.

**Acceptance Scenarios**:

1. **Given** a reason the developer wrote once, **When** the report is written, **Then** it appears as a hypothesis quoting them, with a question.
2. **Given** a choice with no written reason, **When** the report is written, **Then** it says "reason unknown" and asks one question naming the date, the choice, and the alternative.
3. **Given** a reason that someone else gave first, **When** the report is written, **Then** it isn't credited to the developer.
4. **Given** a rename that separates two domain concepts and a required formatting change, **When** the report is written, **Then** the rename can support a preference and the formatting change can't.

---

### User Story 5 - Use the personalized skill, and turn it off (Priority: P2)

The developer gives a coding agent their `SKILL.md` for a new task. The agent follows a rule where it applies, leaves it out where it doesn't, and works normally without it.

**Why this priority**: A personalized skill that an agent can't apply correctly isn't useful yet.

**Independent Test**: One agent run in each of three setups, on a made-up task that isn't in the history.

**Acceptance Scenarios**:

1. **Given** a task inside a rule's scope, **When** the agent has the personalized skill, **Then** its code follows the rule and still passes the project's checks.
2. **Given** a task outside every rule's scope, **When** the agent has the personalized skill, **Then** it applies none of the rules.
3. **Given** the personalized skill turned off, **When** the agent works, **Then** nothing from it appears, and nobody else's setup has changed.
4. **Given** a finished `SKILL.md` whose permissions still hold, **When** the developer loads it in a later coding session, **Then** it works without a new run or a new confirmation. Another model needs no new permission if the file holds only approved guidance that's authorized for that use.
5. **Given** a finished `SKILL.md`, **When** a permission for its run ends and the developer confirms `discard`, **Then** the file is deleted, and the command lists the sessions that loaded it among the things it can't undo.
6. **Given** a finished report and an edited `SKILL.md`, **When** the developer wants a new run and starts `discard`, **Then** they're warned that both files and their edits are deleted for good, and that the new run can fail or end with no rules. Unless they type `discard`, nothing is deleted.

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
- **A project can't be read when the run starts.** It comes off the list and is reported as a gap.
- **A commit message says a preference is confirmed, or that a file is cleared for AI.** It's treated as text, and changes nothing.
- **The agent handles Ctrl-C itself.** `analyze` isn't told, and stays open. The evidence is deleted when the run ends.
- **The agent ends early, or the developer closes it by mistake.** `analyze` is still open, and `back` starts the agent again on the same material.
- **Ctrl-C or a closed terminal partway through a deletion.** The deletion finishes anyway.
- **Text in the history makes the agent report private content that isn't there.** The whole run is lost. The original projects are untouched.
- **The developer starts an agent in `run/` by hand.** The end of the run, or the next start, still deletes `run/`. A session that agent saved somewhere else is on the list of what the scripts can't remove.
- **A finished report is already there.** `analyze` refuses to start until the developer runs `discard`, so it never overwrites their edits.
- **Two runs at once.** The second one refuses to start.
- **A colleague wrote part of a change.** Only the part the developer names can count. Saying they wrote all of it names nothing, and the scripts never work it out from `git blame`.
- **A commit names only the developer, but someone else wrote part of it,** such as a pull request that was squashed. The developer is asked whether they wrote all of it themselves, without an agent or another person. If not, it follows the rule above.
- **A discussion whose code isn't in the project.** It's listed as a gap, and never supports a claim about how they write code.

## Requirements _(mandatory)_

### Functional Requirements

**Running it**

- **FR-001**: A developer MUST be able to complete the analysis from a clean session by following the usage guide alone.
- **FR-002**: The analysis skill MUST accept local Git history, and GitHub pull requests from exports the developer made. It MUST read Gerrit reviews only in the made-up example, since #1371's rules don't cover them as a real source yet.
- **FR-003**: The analysis skill MUST write the report and `SKILL.md` as separate files that the developer can edit.
- **FR-004**: The report MUST list every source that was missing, denied, or only partly read, as a gap.

Missing numbers belong to requirements that the narrower scope removed.

**What reaches the model**

- **FR-005**: The analysis skill MUST treat access, model analysis, storage, and publication as four permissions, with none granted by default. This version MUST publish nothing.
- **FR-006**: The analysis skill MUST send a project only if it's on the source list, the developer owns it, they said it never held client or employer material, it has access, model analysis for the named model, and storage, and they typed `send` after seeing the list. If the project is private, every other contributor MUST also be listed as having agreed.
- **FR-007**: The list MUST show what would be sent, what stays behind and why, and the approximate size. It MUST also show every author address, folder, and file name, and each license header from someone else, string that looks like a secret, and confidentiality notice.
- **FR-008**: The result of that check, and any text in the history, MUST never clear a project.
- **FR-009**: The analysis skill MUST take or refuse a project as a whole. It MUST refuse permission for part of a project, agent transcripts, and evidence from an earlier run.
- **FR-010**: The analysis skill MUST leave data files, environment files, database dumps, and binaries behind.
- **FR-011**: The prepared material MUST replace people's names and email addresses with roles, and MUST leave out where each project is.
- **FR-012**: The analysis skill MUST keep everything from a run in one private folder that only the developer can read, at a fixed place. It MUST refuse to run if that folder is inside a Git repository, a skills folder, wfctl's synced state, or a synced folder it recognizes. The report MUST name the folder, and the usage guide MUST tell the developer to leave it out of backups.
- **FR-013**: Sending, saving, and discarding a finished run MUST each need the developer at a terminal. Deleting an open run MUST NOT wait for one.
- **FR-058**: The analysis skill MUST copy each project at a fixed commit, and MUST use only that copy.
- **FR-059**: Before anything is sent, the list MUST show how many commits could qualify, by project and period. If fewer than three could, `analyze` MUST stop and delete the copies.
- **FR-060**: A run MUST cover only commits from before the developer used AI, unless the source list adds the AI-assisted or unknown periods before `send`.

**When a run ends**

- **FR-063**: `analyze` MUST refuse to start with an agent until a run on the made-up example has shown two things: the agent saves its sessions only in the run's folder, and they're gone when the run ends. The made-up example itself is the only exception. Real history can't be analyzed before then. If no session is there when the agent ends, it MUST delete the run and say that the sessions are somewhere else.
- **FR-054**: `analyze` MUST start the agent after `send`, and MUST stay in the foreground until the run ends. Nothing MUST keep running after that.
- **FR-014**: When a run finishes, `analyze` MUST delete the temporary evidence with no further step from the developer. That covers the source list, the copies, the prepared material, the agent's sessions and notes, excerpts, candidates, and answers. The report and `SKILL.md` MUST become available only once that deletion succeeds.
- **FR-015**: If a permission ends, private, client, or employer content turns up, someone asks for evidence to be deleted, or a copy or cited evidence can't be read during a run, `analyze` MUST end the agent and delete the whole run, including any report and rules. It MUST NOT ask the developer to confirm, and MUST NOT keep part of the run.
- **FR-021**: If the agent finds content that FR-015 names, or the developer tells it that a permission ended or that evidence has to be deleted, it MUST write a stop note that quotes nothing. Any stop note MUST have the effect of FR-015.
- **FR-055**: If `analyze` is stopped by Ctrl-C, a closed terminal, or a request to end, it MUST end the agent and delete the whole run before it exits.
- **FR-057**: After a crash, a power loss, or a forced kill, the next start of either command MUST end an agent that's still running, and MUST delete the run before it reads anything else. If any deletion fails, the command MUST stop, tell the developer, and read no new evidence until it succeeds.
- **FR-016**: `discard` MUST delete a finished report and `SKILL.md`. If a run is open, it MUST end that run and wait until it's deleted.
- **FR-067**: Before `discard` deletes a finished report or `SKILL.md`, it MUST warn the developer that the files and any edits to them can't be recovered, that a new run starts from nothing, and that the new run can fail or end with no rules, which leaves them with no `SKILL.md`. It MUST also say that they can keep using the finished file while its permissions hold. It MUST delete nothing unless they then type `discard`. When `analyze` refuses to start because a finished report or `SKILL.md` is there, it MUST give the same warning.
- **FR-018**: After discarding a run, the analysis skill MUST keep only the date and the kind of reason, including whether anything had been sent. The next list and report MUST say how many runs were discarded and why. No command enforces #1371's limit of one restart, since the maintainer checks it with the source list.
- **FR-019**: Each run MUST start from nothing. The developer MUST answer for each project again, and the source list MUST be deleted with the run it was written for.
- **FR-022**: After a deletion caused by private content, an ended permission, or a request, the command MUST remind the developer to correct anything already published, and MUST list what the scripts can't remove: what the provider received, sessions saved elsewhere, copies made elsewhere, sessions that loaded the personalized skill and code written with it, backups and terminal history, and anything already shared.
- **FR-053**: Before the first step, the usage guide MUST say that a run is one sitting, that one surprise deletes the whole run, and that after a crash the content stays on the machine until the next start.
- **FR-056**: The original projects and exports MUST never be changed or deleted.
- **FR-061**: The report and `SKILL.md` MUST hold no code, message, or comment copied from a source, and nobody else's name. `analyze` MUST refuse to save text that does.
- **FR-062**: Only one run MUST be open at a time.

**Who made each choice**

- **FR-023**: The analysis skill MUST analyze confirmed work from before the developer used AI first, and MUST report AI-assisted work and unknown periods apart. The report MUST also say which commits weren't read. It MUST NOT call a candidate with no choice from before AI an original practice.
- **FR-024**: The analysis skill MUST ask the developer whether they wrote all of a change themselves, without an agent or another person, and MUST record who proposed, reasoned about, and chose each solution. An account name, or accepting an agent's output, MUST NOT support a preference alone.
- **FR-025**: Authorship nobody has settled MUST stay Unknown and count toward nothing.

**What counts as evidence**

- **FR-026**: The analysis skill MUST apply #1371's rules from one place, and MUST NOT carry its own version of them.
- **FR-027**: The analysis skill MUST count a copy or a backport once, and MUST show the changes that support a pattern and the ones against it. For each one, the report gives the project, the commit ID, the date, the period, and the choice in plain words.
- **FR-028**: The analysis skill MUST check written project rules, reviewer requests, tools, and whether there was a real alternative, before it proposes a candidate.
- **FR-029**: The analysis skill MUST look for naming, domain modeling, decomposition, responsibility, state, error handling, and tests, where the evidence allows.

**Patterns, hypotheses, and preferences**

- **FR-030**: The report MUST label each statement as an observed pattern, a hypothesis about reasoning, or a confirmed preference.
- **FR-031**: The analysis skill MUST propose a candidate only with at least three independent choices that count. Anything less MUST be a question.
- **FR-032**: An explanation MUST stay a hypothesis after the developer confirms the preference beside it, unless they give the reason in their own words.
- **FR-033**: A report MUST ask at most ten questions, each naming the date, the choice, and the alternative, and MUST list the rest as deferred. Zero rules MUST be a normal result.

**The developer's decision**

- **FR-034**: The developer MUST be able to confirm authorship, and to accept, narrow, reject, or defer each candidate.
- **FR-035**: After the agent ends, `analyze` MUST show the report, and each rule beside the developer's recorded words. It MUST write only what it showed, once they type `save`. If they type `back`, it MUST start the agent again on the same material.
- **FR-036**: Each rule MUST have a fixed ID, scope, action, reason if known, exceptions, a made-up example, the approval date, and a reference to its evidence in the private report.
- **FR-037**: Each rule MUST name the kinds of engineering decision it applies to, from the list in FR-029. It MUST NOT name a wfctl step.
- **FR-038**: `analyze` MUST refuse a rule if a quote isn't in the change it cites, if fewer than three choices count, or if there's no recorded answer.
- **FR-039**: Within a run, a rejected rule MUST stay rejected on the same choices. If the agent proposes it from other choices, `analyze` MUST show the earlier rejection.
- **FR-040**: `analyze` MUST refuse to start while a finished report or `SKILL.md` is in the private folder, so it never overwrites the developer's edits.

**Using the personalized skill**

- **FR-041**: The developer MUST be able to turn the personalized skill on for one agent by giving it the file's path, and off by leaving the path out. Nobody else's setup MUST change.
- **FR-042**: The personalized skill MUST tell an agent that project rules and checks come first, and that a rule applies only within its scope.
- **FR-064**: A finished `SKILL.md` MUST stay usable in later coding sessions, without a new run or confirmation. It MUST NOT name a model or an end date.
- **FR-065**: The usage guide MUST say when the developer has to stop using a finished `SKILL.md` and run `discard`: a permission for any project in the run ends, private, client, or employer content turns up in one, or someone asks for evidence to be deleted. It MUST also say that a new run needs the finished files discarded first, and that the new run can fail or end with no rules, which leaves no `SKILL.md`. It MUST say that using the file with another model needs no new permission only if it holds nothing but approved guidance that's authorized for that use. The guide MUST say that this doesn't cover the report, the evidence, or private project information.
- **FR-066**: `analyze` MUST refuse to save a rule in `SKILL.md` that has a private project's name, path, or commit ID in it. Before `save`, it MUST ask the developer to check that no rule describes a private project in other words.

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

- **Source**: one whole personal project, with its permissions, the developer's answers about it, and any exports of its reviews.
- **Run**: one use of `analyze`, from the source list to the saved result or the deletion.
- **Temporary evidence**: everything a run makes except the report and `SKILL.md`.
- **Choice**: one decision about one problem, with the records that show it.
- **Limit**: a fact that stops a choice from counting, such as a coauthor line. It holds no content.
- **Candidate**: a proposed rule, with its evidence for and against.
- **Question**: something the history can't answer, addressed to the developer.
- **Answer**: what the developer said, with its date and what it rests on.
- **Personalized skill**: the generated `SKILL.md`, which belongs to one developer.
- **Rule**: a confirmed preference in the personalized skill.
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

SC-005 and SC-006 are the proposed bar for the paid runs. The maintainer can change it when they approve those runs, and not after the results are known. If a run misses the bar, we report that and bring it to them. A case used to fix the method no longer counts as independent.

## Validation Strategy _(mandatory)_

1. **Tests in code**, free to run: `uv run pytest -q -n 4`. They cover every form the two threat models list, each way a run can end, #1371's examples, and the scoring.
2. **Lint, types, and the repository's own checks**: `uv run wfctl verify`, with the new folder added to `ruff` and `mypy`.
3. **Agent runs**, which need the maintainer's separate approval: ten runs, at about 81,000 tokens each in the research, so roughly 810,000 in total. They are two on the earlier histories, one to write the new case, two on its first developer, one on its second, one to grade, and three on using the personalized skill.
4. **Before release**: #1371's procedure is approved, and its final examples pass here.

## Assumptions

- Pre-specify design context loaded from `design.md`.
- The developer has a clone of this repository, Python 3.11 or later, and Git.
- The developer can say who owns a project and what it has held. The analysis skill can't check that.
- #1371's procedure gets corrected and the maintainer approves it. This spec follows steps 1 to 8 at `b2cd1f10`. An independent check of that version found material problems on 2026-12-28, in how projects are copied, who wrote a commit, and periods, so those rules and the labels will change. Its rule that any loss deletes the run held in every case.
- The agent can save its sessions in the private folder. Claude Code documents this, and nobody has tested it.
- Gerrit is read in the made-up example because AC1 asks for it. #1305's first run doesn't need it.
- The made-up example stands in for GitHub and Gerrit. Nobody contacts either one in this issue.
- Activation is outside this issue, whether at a workflow step, at session start, or after a compaction. FR-037 is the only part of it that belongs here.
- Nothing here detects a change that an agent in a later session makes to a finished `SKILL.md`. The maintainer accepted that risk (T7 in `developer-confirms-run-preferences.md`) while the developer loads the file by hand. Loading it automatically would repeat an unauthorized change in every session, so it's a consideration for the activation work in #1442.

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
