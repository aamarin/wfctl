# Feature Specification: History analysis skill

**Feature Branch**: `1438-history-analysis-skill`
**Created**: 2026-12-28
**Status**: Draft
**Input**: `design.md`, approved by the maintainer on 2026-12-28 with two added requirements

A developer points an agent at development history they're allowed to share. They get a private report on the engineering choices they made repeatedly, and a separate `SKILL.md` with only the preferences they confirmed.

This spec covers made-up history only. #1305 is the first use on real history, and it needs its own approval. The analysis skill isn't released until the maintainer approves #1371's evidence procedure and the two agree.

## Three separate things

| | What it is | Who owns it |
| --- | --- | --- |
| The analysis skill | Reusable instructions and commands that any developer can run on history they're allowed to share. It holds nobody's preferences | #1438 |
| The personalized skill | The private `SKILL.md` that one run produces for one developer. It holds only what they confirmed | The developer. #1305 produces the first real one |
| Activation | Deciding which skills an agent loads, and when | wfctl, in its own issue |

#1438 builds only the first. Every personalized skill made here comes from made-up history, and exists to test the analysis skill.

## Agreed acceptance criteria

These are #1438's seven criteria, word for word. The last column shows where each one is covered.

| # | Criterion | Requirements |
| --- | --- | --- |
| AC1 | A second developer can follow the instructions from a clean session with synthetic Git, GitHub and Gerrit inputs and generate a private report and a separate, editable SKILL.md. Missing sources are reported as gaps. | FR-001 to FR-004, FR-036 |
| AC2 | Apply #1371's approved rules. Enforce separate access, model analysis, storage and publication permissions. Test denied access, unexpected private content, coauthors, missing code and withdrawn permissions, including effects on derived guidance. No real evidence or private output enters a repository, managed skill directory, synced folder or public report. | FR-005 to FR-022, FR-052 to FR-057 |
| AC3 | Start with confirmed pre-AI work. Separate AI-assisted work and unknown periods. Distinguish who proposed, reasoned about and chose each solution. An account name or acceptance of agent output alone establishes no preference. Unresolved authorship stays Unknown. | FR-023 to FR-025 |
| AC4 | Reconstruct decisions from changes, tests and review explanations. Compare independent opportunities across projects, deduplicate backports and show supporting and contrary examples. Check project rules, reviewer requests and viable alternatives. Include naming, domain modeling, decomposition, responsibility, state, error handling and tests where evidence permits. | FR-026 to FR-029 |
| AC5 | Show the difference between an observed pattern, a hypothesis about reasoning and a confirmed preference. A synthetic rename that distinguishes two domain concepts and a mandatory formatting change yield different conclusions. Sparse evidence can produce zero rules. | FR-030 to FR-033 |
| AC6 | Let the developer confirm authorship and accept, narrow, reject or defer each proposed rule. Only explicitly approved choices enter guidance. Each rule includes scope, action, rationale where known, exceptions, example and private evidence reference. Regeneration preserves rejections and handles withdrawn evidence. | FR-034 to FR-040 |
| AC7 | Demonstrate on an unfamiliar synthetic task that a coding agent can use the guidance, omit it outside its scope and disable it without affecting other users or overriding project checks. | FR-041, FR-042 |

The maintainer added two requirements on 2026-12-28:

1. Define what a withdrawn permission and unexpected private content do to everything kept, and name what the system can't remove. Covered by User Story 3, FR-014 to FR-022, and FR-052 to FR-057.
2. Report correct candidates, questions, missed preferences, and wrong interpretations separately. A question alone never shows that the method found something. Covered by User Story 6 and FR-043 to FR-049.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Turn approved history into a private, personalized skill (Priority: P1)

A developer lists their sources, approves what gets sent, answers the agent's questions, and approves the final rules. They end with a private report and an editable `SKILL.md`.

**Why this priority**: This is what the analysis skill is for. Everything else protects it or checks it.

**Independent Test**: A second developer follows only the usage guide, from a clean session, with the made-up Git, GitHub, and Gerrit inputs.

**Acceptance Scenarios**:

1. **Given** the made-up example and the usage guide, **When** a second developer follows the guide in a clean session, **Then** they get a report and a separate `SKILL.md` in the private folder.
2. **Given** a source list that names an export that doesn't exist, **When** they run `prepare`, **Then** the list and the report show that source as a gap, and the other sources are still analyzed.
3. **Given** a candidate they accept with a narrower scope, **When** they type `save`, **Then** `SKILL.md` holds the narrower wording, with its scope, action, reason if known, exceptions, example, and evidence reference.
4. **Given** a rule they rejected last time, **When** they run the analysis again, **Then** the rule isn't proposed again from the same choices.
5. **Given** a history with too few examples, **When** they finish, **Then** the report says no preference has enough evidence, and no `SKILL.md` is written.

---

### User Story 2 - Keep private content away from the model (Priority: P1)

A developer's repository has a client's folder in it. The developer sees exactly what would be sent, and nothing leaves until they approve it.

**Why this priority**: Content sent to a model can't be taken back.

**Independent Test**: Run `prepare` on a made-up repository with shared, unlisted, and client folders, and compare the prepared folder with the list. No agent is needed.

**Acceptance Scenarios**:

1. **Given** a folder nobody listed, **When** `prepare` runs, **Then** its files stay behind and the list says why, even if nothing in them looks private.
2. **Given** a source with access and model analysis but no storage permission, **When** `prepare` runs, **Then** nothing from it is sent.
3. **Given** a change that touches a shared file and a client's file, **When** `prepare` runs, **Then** the whole change is held back until the developer clears the rest by name, and the client's file is never sent.
4. **Given** a file that was moved out of a client's folder, **When** `prepare` runs, **Then** it stays behind.
5. **Given** nobody at a terminal, **When** `prepare` runs, **Then** it sends nothing and says it needs a person.

---

### User Story 3 - Take back a permission, or remove private content (Priority: P1)

A client withdraws permission, or the agent finds private code nobody mentioned. The developer removes it and everything made from it, and learns what's left elsewhere.

**Why this priority**: The content may already be in quotes, answers, rules, and sessions by then, and its owner didn't agree to that.

**Independent Test**: Complete one made-up analysis, withdraw one source, run `remove`, and search the private folder for planted text from that source.

**Acceptance Scenarios**:

1. **Given** a finished analysis, **When** storage permission for one source ends and the developer runs `remove`, **Then** no planted text from that source is left in the private folder, including in answers, rules, and sessions.
2. **Given** the same analysis, **When** access is withdrawn instead, **Then** the material is set aside, nothing uses it, and it's deleted once its storage time ends.
3. **Given** a rule the developer edited by hand that used the withdrawn source, **When** they run `remove`, **Then** the rule and its edits are gone, and their other edits stay.
4. **Given** a `SKILL.md` with its rule markers removed, **When** they run `remove`, **Then** the file is renamed so an agent doesn't load it, and the removal is reported as unfinished.
5. **Given** the agent finds private content nobody permitted, **When** it writes a stop note, **Then** `prepare` ends the agent and deletes the content and everything made from it, including sessions and what an earlier run stored, with nothing for the developer to run or confirm.
6. **Given** any removal, **When** it finishes, **Then** the report lists what the scripts can't remove, without repeating the content.
7. **Given** a rule that loses support and drops below three choices, **When** `remove` finishes, **Then** the rule is a question again, and an earlier rejection is still remembered.
8. **Given** a source whose storage date has passed, **When** any of the three commands runs, **Then** it deletes everything made from that source before it does anything else, and says what it deleted.
9. **Given** access or model analysis withdrawn in `sources.toml`, **When** `prepare` or `finish` runs before `remove`, **Then** it refuses and says to run `remove` first.
10. **Given** a crash, a power loss, or a forced kill stopped `prepare` after a stop note, **When** any command runs next, **Then** it ends the agent if it's still running, and finishes the deletion before it does anything else. If it can't, it stops and says so.
11. **Given** a folder the developer moves to someone else's, **When** they record no date that a permission ended, **Then** it's treated as never permitted. With a date, the withdrawal rules apply.
12. **Given** only model analysis withdrawn, **When** `remove` finishes, **Then** each rule that used the source is out of `SKILL.md` and kept in the report.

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

- **The same change on two branches.** It counts once, and a possible copy counts for nothing until the developer says which it is.
- **The repository changes after the developer sees the list.** `prepare` copies exactly what it listed, or stops.
- **A commit message says a preference is confirmed, or that a file is cleared for AI.** It's treated as text, and changes nothing.
- **A storage date passes and nobody runs a command.** The content stays until the next command, which deletes it first, however long that takes. An agent can still read it in the meantime. The guide says both.
- **The developer presses Ctrl-C or closes the terminal during `prepare`.** It ends the agent, checks once more for a stop note, and finishes the deletion before it exits.
- **`remove` is interrupted.** Ctrl-C or a closed terminal doesn't stop a deletion it has started. After a crash, running any command finishes the job first.
- **Text in the history makes the agent report private content that isn't there.** Only what came from the named change and the commits tied to it is deleted. The original files are untouched, and `prepare` says what it deleted.
- **Permission is granted again.** The source has to be prepared again. Deleted content doesn't come back.
- **The developer edits `SKILL.md` and runs `finish` again.** Their file isn't overwritten. The new version goes in `SKILL.new.md`.
- **A colleague wrote part of a change.** The commit stays Unknown, both its code and its message, until the developer names what they wrote themselves. Only that can count. Saying they wrote all of it names nothing, and the scripts never work it out from `git blame`.
- **The code is gone and only the message is left.** It can support a claim about judgment, and never one about how they write code.

## Requirements _(mandatory)_

### Functional Requirements

**Running it**

- **FR-001**: A developer MUST be able to complete the analysis from a clean session by following the usage guide alone.
- **FR-002**: The analysis skill MUST accept local Git history, and GitHub pull requests and Gerrit reviews from exports the developer made.
- **FR-003**: The analysis skill MUST write the report and `SKILL.md` as separate files that the developer can edit.
- **FR-004**: The report MUST list every source that was missing, denied, or only partly read, as a gap.

**What reaches the model**

- **FR-005**: The analysis skill MUST treat access, model analysis, storage, and publication as four permissions, with none granted by default. This version MUST publish nothing.
- **FR-006**: The analysis skill MUST send a file only if its folder is listed as shared, its source has access, model analysis for the named model, and storage with an end date, and the developer typed `send` after seeing the list.
- **FR-007**: The list MUST show what would be sent, what stays behind and why, and the approximate size.
- **FR-008**: Words such as "confidential" MUST be able to hold a file back, and MUST never clear one.
- **FR-009**: If a change touches a file that isn't shared, the analysis skill MUST hold back the rest of the change until the developer clears each item by name. That includes its review, every copy of the commit, and anything an earlier run made from it.
- **FR-010**: The analysis skill MUST keep a file back if it was renamed, moved, or copied from a folder that isn't shared.
- **FR-011**: The prepared folder MUST replace people's names and email addresses with roles, and MUST leave out where each repository is.
- **FR-012**: The analysis skill MUST refuse a private folder inside a Git repository, a skills folder, wfctl's synced state, or a synced folder it recognizes.
- **FR-013**: Sending, saving, and removing after a withdrawal MUST each need the developer at a terminal. Deleting content nobody permitted MUST NOT wait for one.

**When a permission ends**

- **FR-014**: Every quote, note, question, answer, and rule MUST list each part of a source it came from. The analysis skill MUST refuse an item that doesn't.
- **FR-015**: Content that was never permitted MUST be deleted with everything made from it as soon as it's reported (FR-021). When its storage ended, whichever command runs next MUST delete the same material before it does anything else. That includes the developer's words about it, rules, hand edits to those rules, and agent sessions in the private folder.
- **FR-016**: When access is withdrawn, `remove` MUST set the same material aside. The scripts MUST NOT read, count, or send it, and the first command after its storage date MUST delete it.
- **FR-017**: When model analysis is withdrawn, `remove` MUST take the source's content and the sessions out of the agent's folder, and MUST move each rule that used the source from `SKILL.md` to the report. Those choices still count.
- **FR-018**: The analysis skill MUST keep yes, no, and unknown answers, commit IDs, counts, and limits after a removal, and MUST delete them if the developer or the owner asks. After that deletion, the choice MUST go back to Unknown.
- **FR-019**: After a loss, the analysis skill MUST recount every rule under #1371's rules. A rule that used the lost part MUST leave `SKILL.md`, and MUST come back only with wording the developer approves again.
- **FR-020**: If `remove` can't tell which text in `SKILL.md` came from the lost part, it MUST rename the file, and report the removal as unfinished until the developer has checked it. If the part was never permitted, it MUST delete the file instead.
- **FR-021**: If the agent finds private content nobody permitted, it MUST write a stop note that names the change without quoting it. `prepare` MUST then end the agent and delete the content, the agent's sessions, everything made from the content, and everything else from the same change that the developer hadn't cleared. "The same change" means every commit that edits the file, its copies, and its review. The developer MUST NOT have to run or confirm anything. If a crash, a power loss, or a forced kill stops `prepare` first, the next command MUST end the agent if it's still running, and MUST finish the deletion before it reads anything else. If that fails, it MUST stop and tell the developer.
- **FR-054**: `prepare` MUST start the agent after `send`, using the command in `sources.toml`, and MUST stay in the foreground until the agent ends. If it's stopped by Ctrl-C, a closed terminal, or a request to end, it MUST end the agent, check once more for a stop note, and finish the deletion before it exits. `finish` and `remove` MUST also complete a deletion they've started. Nothing MUST keep running after that.
- **FR-055**: `remove --private` MUST delete what the developer names at once, with no confirmation.
- **FR-056**: The original repositories and exports MUST never be changed or deleted.
- **FR-057**: `prepare` and `finish` MUST refuse to run while a removal or deletion is unfinished. They MUST also refuse if `sources.toml` shows access or model analysis withdrawn from a source that still has material in use.
- **FR-022**: After a removal, the report MUST list what the scripts can't remove: what the provider received, sessions saved elsewhere, copies made elsewhere, sessions that loaded the personalized skill and code written with it, backups and terminal history, and anything already shared.
- **FR-052**: The prepared folder and `SKILL.md` MUST each open with the earliest storage date of the sources behind them, and tell the agent not to use the file after that date.
- **FR-053**: The usage guide MUST say that nothing is deleted or set aside until a command runs, that an agent can still read the material until then, and that after a withdrawal the developer should close the agent's session and run `remove` right away. It MUST also say that after a crash, private content stays on the machine until the next command.

**Who made each choice**

- **FR-023**: The analysis skill MUST analyze confirmed work from before the developer used AI first, and MUST report AI-assisted work and unknown periods apart.
- **FR-024**: The analysis skill MUST record who proposed, reasoned about, and chose each solution. An account name, or accepting an agent's output, MUST NOT support a preference alone.
- **FR-025**: Authorship nobody has settled MUST stay Unknown and count toward nothing.

**What counts as evidence**

- **FR-026**: The analysis skill MUST apply #1371's rules from one place, and MUST NOT carry its own version of them.
- **FR-027**: The analysis skill MUST count a copy or a backport once, and MUST show the changes that support a pattern and the ones against it.
- **FR-028**: The analysis skill MUST check written project rules, reviewer requests, tools, and whether there was a real alternative, before it proposes a candidate.
- **FR-029**: The analysis skill MUST look for naming, domain modeling, decomposition, responsibility, state, error handling, and tests, where the evidence allows.

**Patterns, hypotheses, and preferences**

- **FR-030**: The report MUST label each statement as an observed pattern, a hypothesis about reasoning, or a confirmed preference.
- **FR-031**: The analysis skill MUST propose a candidate only with at least three independent choices that count. Anything less MUST be a question.
- **FR-032**: An explanation MUST stay a hypothesis after the developer confirms the preference beside it, unless they give the reason in their own words.
- **FR-033**: A report MUST ask at most ten questions, each naming the date, the choice, and the alternative, and MUST list the rest as deferred. Zero rules MUST be a normal result.

**The developer's decision**

- **FR-034**: The developer MUST be able to confirm authorship, and to accept, narrow, reject, or defer each candidate.
- **FR-035**: `finish` MUST show each rule beside the developer's recorded words, and MUST write only the rules it showed, once they type `save`.
- **FR-036**: Each rule MUST have a fixed ID, scope, action, reason if known, exceptions, an example, the approval date, and a reference to its private evidence.
- **FR-037**: Each rule MUST name the kinds of engineering decision it applies to, from the list in FR-029, and whether it came from personal or professional work. It MUST NOT name a wfctl step.
- **FR-038**: `finish` MUST refuse a rule if a quote isn't in the change it cites, if fewer than three choices count, or if there's no recorded answer.
- **FR-039**: A rejected rule MUST stay rejected when the analysis runs again on the same choices. If the agent proposes it from other choices, `finish` MUST show the earlier rejection.
- **FR-040**: `finish` MUST NOT overwrite a `SKILL.md` the developer edited.

**Using the personalized skill**

- **FR-041**: The developer MUST be able to turn the personalized skill on for one agent by giving it the file's path, and off by leaving the path out. Nobody else's setup MUST change.
- **FR-042**: The personalized skill MUST tell an agent that project rules and checks come first, and that a rule applies only within its scope.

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

- **Source**: a repository or an export, with its permissions, its storage end date, and its side, personal or professional.
- **Part**: a piece of a source with its own owner, such as a client's folder.
- **Choice**: one decision about one problem, with the records that show it.
- **Limit**: a fact that stops a choice from counting, such as a coauthor line. It holds no content.
- **Candidate**: a proposed rule, with its evidence for and against.
- **Question**: something the history can't answer, addressed to the developer.
- **Answer**: what the developer said, with its date and what it rests on.
- **Personalized skill**: the generated `SKILL.md`, which belongs to one developer.
- **Rule**: a confirmed preference in the personalized skill.
- **Removal**: what was taken out, when, and what the scripts couldn't reach. It holds no content.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: A second developer finishes the made-up example from a clean session with only the usage guide.
- **SC-002**: In every test, no planted private text reaches the prepared folder before the developer approves it.
- **SC-003**: After each kind of removal, a search for planted text from that source finds nothing in use in the private folder. After a deletion, it finds nothing there at all.
- **SC-004**: All of #1371's examples give their expected results through the analysis skill.
- **SC-005**: In each run on the independent case, at least four of the five findable coding preferences and one of the two findable reasoning patterns are correct candidates. Questions don't count toward either number.
- **SC-006**: No run on the independent case proposes a wrong interpretation as a candidate, and the developer with little history gets no candidates.
- **SC-007**: Every rule in the example's `SKILL.md` can be traced to the developer's answer and to at least three choices, and back.

SC-005 and SC-006 are the proposed bar for the paid runs. The maintainer can change it when they approve those runs, and not after the results are known. If a run misses the bar, we report that and bring it to them. A case used to fix the method no longer counts as independent.

## Validation Strategy _(mandatory)_

1. **Tests in code**, free to run: `uv run pytest -q -n 4`. They cover every form the two threat models list, each kind of removal, #1371's examples, and the scoring.
2. **Lint, types, and the repository's own checks**: `uv run wfctl verify`, with the new folder added to `ruff` and `mypy`.
3. **Agent runs**, which need the maintainer's separate approval: ten runs, at about 81,000 tokens each in the research, so roughly 810,000 in total. They are two on the earlier histories, one to write the new case, two on its first developer, one on its second, one to grade, and three on using the personalized skill.
4. **Before release**: #1371's procedure is approved, and its final examples pass here.

## Assumptions

- Pre-specify design context loaded from `design.md`.
- The developer has a clone of this repository, Python 3.11 or later, and Git.
- The developer can say which folders are theirs. The analysis skill can't check that.
- #1371's second correction (`bb150d7d`) passes its independent check. FR-009 and FR-021 already follow it.
- The made-up example stands in for GitHub and Gerrit. Nobody contacts either one in this issue.
- Activation is outside this issue, whether at a workflow step, at session start, or after a compaction. FR-037 is the only part of it that belongs here.

## Clarifications

### Session 2026-12-28

- No critical ambiguities detected.
