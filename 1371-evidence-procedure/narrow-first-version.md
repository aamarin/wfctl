# Proposal: a narrower first evaluation

- Status: adopted for #1371 and #1438 on 2026-12-28, except that content no longer waits on the machine after a run. "What stays on disk" has the rule that replaced it. The procedure isn't accepted for use, and no real history was read.
- Applies to: #1305's first evaluation. #1302's long-term goal, learning engineering preferences from any history the developer may share, doesn't change.

## Solo projects from before 2021, approved last on 2026-12-28

Where the rest of this file differs, this list applies:

1. A project is read only if nobody else wrote anything in it, comments included. That replaces the rules for contributors and shared commits.
2. The cutoff is January 1, 2021, for every project. That replaces each project's AI start date.
3. A sign of a coding agent before the cutoff leaves out the whole project, because its dates can't be trusted.
4. Content that may be private discards the run, the same as content that is.
5. If a choice that counted turns out after the run not to count, the report and the skill are deleted.

## Changes approved later on 2026-12-28

The independent check of the first text for this scope found ten material problems. The maintainer then approved leaving more out. Where the rest of this file differs, this list applies:

1. A repository and its pull requests are one source, and the whole project is left out if any of it can't be copied.
2. Only work from before the developer used AI is read. A project with no AI start date is left out, and there's no fallback to AI-assisted commits.
3. If anything disagrees with the developer about who wrote something, it's left out, and nobody settles it. A sign of an agent leaves out the whole change.
4. The skill goes to another model only if it holds nothing but confirmed preferences approved for that use. The permission for the report, the evidence, and private project information doesn't extend to another model.
5. If the final deletion fails, the run is discarded.
6. Contributors to a private project also agree to the report and the skill that stay.
7. Too little evidence is an acceptable result.

AI-assisted and professional history stay part of the long-term goal, and nothing is built for them now.

## The proposal in short

The first evaluation reads only the developer's personal projects, in one run. When the run finishes, only the report and the personalized skill stay. If a permission ends, evidence disappears, or private content turns up that nobody permitted, everything from the run is deleted.

We recommend it. It answers the question that matters now, which is whether history can produce useful, accurate, and personal guidance for reasonable effort. It also removes the part of the procedure that caused most of the problems in the three independent checks. All nine material problems from the last check come from keeping part of the evidence, or from having more than one run.

It has three costs:

1. One surprise deletes all the work from the run, including finished guidance.
2. Personal projects may show how the developer writes code better than why they chose it.
3. A model can still receive private content that nobody noticed. Narrower sources make that less likely, but don't rule it out.

## How the first evaluation works

1. **List the sources.** The developer lists personal projects with no client or employer material, now or in their Git history. That includes a personal project an employer has a claim to.
2. **Give one permission per source.** Reading, model analysis, temporary storage during the run, and keeping the report and the skill afterward are all granted, or the source stays off the list. Only counts and a verdict can be published, once the developer approves them.
3. **Copy and count.** A script copies each source at a fixed commit into the run's private folder. It counts the commits that could qualify, by project and period, before any model sees them. If there are too few, the evaluation stops there.
4. **Approve what's sent.** The developer sees what would go to the model and approves it.
5. **Analyze and confirm.** This follows steps 2 to 7 of the current procedure, with the changes below. The developer confirms who made each choice, then accepts, narrows, rejects, or defers each candidate.
6. **Finish.** The developer approves the final report and skill. The temporary evidence is then deleted automatically, and only those two files stay.

The run works from its own copy, so a later change to the original repository doesn't count as lost evidence. A source that can't be read when the run starts comes off the list first.

**Pre-AI work comes first.** The run covers commits from before the developer used AI on each project. If the count shows too few, the maintainer can add AI-assisted commits before anything is sent, and the report keeps the two periods apart. Agent transcripts stay out, because they're the likeliest place for someone else's content to hide.

## When the run is discarded

Any of these discards the whole run, whether it's still going or finished:

1. A permission for any source ends or is withdrawn.
2. During the run, its copy of any source, or any evidence it cites, can't be read.
3. Private content turns up that nobody permitted, or a source turns out to hold client or employer material.
4. A crash, a forced kill, or a power loss interrupts the run. The next start ends anything still running and deletes what's left before it does anything else, as already agreed.

**During a run, the deletion happens by itself,** and the developer has nothing to run or confirm. If it fails, everything stops until it succeeds, and the developer is told.

Discarding deletes the run's folder: the copies, notes, answers, candidates, report, guidance, every dated version of it, and the agent's own sessions. The original repositories are never touched. Only the date and the kind of reason are kept, so that the final report can say how many runs were discarded.

**This changes an earlier decision.** Before this, content whose permission was withdrawn was set aside until its storage date, and content nobody permitted was deleted at once. Here, both are deleted at once. The reason recorded still says which one it was.

A new run starts from nothing. We propose at most one restart, with the maintainer approving its source list. The report has to say that it was a second attempt, because the developer remembers what the first one showed. A run that stopped before anything was sent to a model showed nothing, so it doesn't use up the restart, and the report still counts it.

## What stays on disk

| | What it is | When it's deleted |
| --- | --- | --- |
| **Temporary evidence** | The source copies, the material prepared for the model, the agent's sessions, excerpts, notes, draft candidates, and the developer's answers | Automatically, when the run finishes or is stopped |
| **Kept on purpose** | The report and the personalized skill | When the developer deletes them, or the run is discarded |

**Two files need to stay, and nothing else does:**

1. **The personalized skill,** because it's the result. It holds only the rules the developer approved, in the wording they approved. Its examples are made up, not copied from a source.
2. **The report,** so that the developer can check where a rule came from. For each candidate, it has the project, the commit IDs and dates, the choice in plain words, the evidence against it, and what the developer decided. It also has the counts and limits. It holds no copied code, message, or comment, and no other person's name.

The evidence itself can go because the original repositories are still there. The developer can open a commit from its ID. If a repository disappears later, its rules can't be checked again, and the report says so.

**This removes the question about storage dates.** Temporary evidence never outlives the run, so nothing expires while nothing is running (known limit 23).

A run is one sitting. Ctrl-C, or closing the terminal before the end, stops the run, and everything from it is deleted. The crash exception stays as it was approved: after a crash, a forced kill, or a power loss, the next start finishes the deletion before it does anything else. Until then, the content stays on the machine. There's no scheduled cleanup.

The run is finished only once the deletion succeeds. If it fails, the developer is told, and the files aren't ready to use until it's fixed.

## If private content is found after the report

The same rule applies, because any part of the report or the guidance could rest on that content. Keeping the rules that look unaffected would bring back the judgment that failed the checks.

1. **Stop using the guidance.** The developer runs one command that deletes the report and the skill. The evidence is already gone. Nothing is running by then, so no program can notice the content for them, and reporting it is what starts the deletion.
2. **Say what can't be undone.** The command lists it: what the model provider received, sessions that loaded the guidance, code written with it, copies made elsewhere, and backups.
3. **Correct what was published.** The public scan holds only counts and a verdict. It gets a dated note that the run was discarded and its verdict no longer stands.

For this to work, both files have to stay in the run's folder. An agent uses it by its path, and nobody copies it into a skills folder or a repository.

The developer can still write down a preference in their own words, as long as it doesn't describe the private content. It's then a stated preference, and it doesn't count as a result of this evaluation.

## Projects with other contributors

**We can keep them, and the authorship rules barely change.** The rule for shared commits gave the right result in all 61 cases of the last check. The one gap came from deleting a single fact, which this version doesn't allow.

Whether a project can be read depends on who owns what's in it:

| Project | Can it be read? |
| --- | --- |
| Public, owned by the developer, with or without other contributors | Yes. The maintainer's rule from 2026-12-22 needs no separate approval for it once the analysis is approved |
| Private, and only the developer contributed | Yes, with the developer's explicit approval |
| Private, with other contributors | Only if each of them agrees to the reading, the named model, and the temporary copy. Otherwise it's left out |
| Holds client or employer material, even if it's public | No |

What counts in a project that can be read:

| Work | Counts? |
| --- | --- |
| A commit that names only the developer, who confirms that they wrote all of it | Yes |
| A commit that names the developer and someone else | Only the part the developer names. Everything else stays Unknown |
| A commit that names only the developer, who says or suspects that someone else wrote part of it | The same as the row above. If they aren't sure, it stays Unknown |
| Someone else's commit | No. It can show that a practice was shared, so that it isn't credited to the developer |
| The developer's own review comment on someone else's commit | For judgment only |

**One question has to change.** The procedure asks "Did you write this without an agent?" When a contributor's pull request is squashed or applied by hand, the commit can name only the developer. The question should be "Did you write all of this yourself, without an agent or another person?"

Pull request discussions follow the same table. They're worth including, because a small project's commit messages often leave out the reason. Other people's names are replaced with roles. The report copies nothing from a source, and it can quote only what the developer said during the run.

## What protects content before a model receives it

These run in order, and none of them needs a model:

1. **The source list.** The developer answers for each project: who owns it, who contributed, and whether it ever held client or employer material, including in deleted files. They answer when the run starts.
2. **Public projects first.** Their content is already public, so sending it exposes little. Private projects are added only if the public ones don't have enough history.
3. **A check on this machine.** It lists every author address, folder, and file name in the history, along with third-party license headers and strings that look like secrets. Git's own commands cover most of this.
4. **Less content.** Data files, environment files, database dumps, and binaries stay behind, since engineering decisions are in code, tests, and documents.
5. **The developer's approval.** Nothing is sent until they've seen the list and approved it.

**None of these can detect** private code pasted in with no marking, a description of someone else's private work, personal information in ordinary text, content a contributor had no right to add, or a wrong answer from the developer. The run is discarded once someone notices, but the model provider already has the content.

That's the main risk the maintainer has to accept before the real run. They acknowledged it on 2026-12-28 and haven't accepted it. If the first run uses only public projects, there's much less to accept.

## Will there be enough evidence?

**Probably enough to decide whether to continue, and not enough to prove the method works in general.** Nobody has counted, because even a count has to wait until #1371 closes. This is a judgment and not a measurement.

| In its favor | Against it |
| --- | --- |
| A candidate needs three separate decisions, and they can all come from one project | Older commits are harder to remember, and anything the developer can't confirm stays Unknown |
| Personal projects have fewer team rules, so more choices were free | Personal projects often have few reviews and short messages, so reasons will be thin |
| Pre-AI work has no agent influence to rule out | Old habits may not match how the developer works today |

We expect more about naming, structure, error handling, and tests than about reasoning. One developer's personal projects also can't show whether the method works on team code or for other people.

The count in step 3 is the inexpensive test. It gives the most that could qualify, before the developer spends time confirming anything.

**How we'd judge the result:**

| Question | What we'd record |
| --- | --- |
| Accurate? | How many candidates the developer accepts, narrows, and rejects. A few plausible rules with no evidence are mixed in, and the developer is told that some are. If those get accepted as often, acceptance means little. They never enter the guidance |
| Personal? | For each accepted rule, whether the developer calls it their own or something any good engineer would do |
| Useful? | One new task, done with and without the guidance. The developer says which result they'd rather maintain before they know which is which. One pair is a demonstration, not proof, and it's a paid run with its own approval |
| Reasonable effort? | The developer's time against #1305's three-hour limit, and the cost of the agent runs |

| Result | What we'd recommend |
| --- | --- |
| Accurate, personal, and useful | Plan the next evaluation, and pick one deferred capability to add |
| Accurate, but mostly generic | Stop, since general guidance costs less |
| Often rejected, or no better than the made-up rules | Fix the method on synthetic data or stop. Don't add sources |
| Too few decisions qualify | Inconclusive. Decide whether one more kind of source is worth its rules |
| Discarded twice | Stop. Choosing safe sources is the problem to solve |

## Does it hold up against the known problems?

The agent that wrote this proposal worked these through by hand. Nobody else has checked them.

**The nine material problems can't occur in this scope:**

| Problem | Why it can't occur |
| --- | --- |
| M1 and M8: another source still holds the private content, or is checked too late | Everything from every source is deleted together |
| M2: content added after the developer answered | One run, at fixed commits, with the answers given at its start |
| M3 and M4: withdrawn content is kept too long, or has two results | It's deleted at once |
| M5: deleting one fact makes a choice count | Nothing is deleted on its own. A request to delete evidence discards the run |
| M6, M7, and M9: a lost record strengthens a choice, an answer outlives its source, or a copy has two results | Any loss discards the run |

**The 61 cases from the last check:**

| What happens | Cases |
| --- | ---: |
| Can't come up, because the case needs a transcript, a client's or an employer's source, or an earlier run | 29 |
| The run is discarded | 18 |
| Decided by the rules we keep, with the same result as before | 14 |

Six of the 18 discarded cases used to give a Yes: A5, A6, the first choice in C15, D1, D4, and E9. In each one, the source was gone and a stored excerpt stood in for it.

**This version adds three problems of its own:**

1. **A restart can forget a warning.** Suppose the only sign of an agent was in a project that's then removed. A copy of the same commit in another project could count in the next run, if the developer says they wrote it. To reduce this, a project and its forks and copies go on and off the list together. The rest depends on the developer's answer.
2. **Reporting private content costs the whole run,** so there's a reason not to report it. Keeping the run small helps, and the developer should know the rule before they start.
3. **Repeated runs could pick a favorable result.** That's why there's at most one restart, and the report counts discarded runs.

## Acceptance criteria that would change

**#1371:**

| Criterion | Change |
| --- | --- |
| Private content is deleted, and withdrawn content follows step 8 (1a, 1b) | Either one discards the run. In 1b, the content is deleted at once instead of set aside |
| A coding claim needs its code (3a, 3b) | The rule stays, but lost code now discards the run. 3a loses its Yes for judgment, and 3b loses both |
| A choice never counts after a withdrawal (4a to 4c) | It holds within a run. A new run starts without that source, and keeps no list of dropped choices. These examples, and 8 to 10, use a transcript, which this version refuses, so they need a different source |
| Examples 5 to 10, and the five statements | Every result stays No. "Losing a source never makes a choice start counting" holds within a run, and not between runs |
| Nothing that worked breaks | The agreed exceptions grow to include 3a and 3b |
| Limits 13 to 22 | Several no longer apply, such as those about employers and mixed sources. Each still gets a reason |
| The maintainer approves the procedure | The approval covers this scope only. Anything outside it needs a new one |
| New | A client's or an employer's source, a transcript, or evidence from an earlier run is refused |

The criteria on shared commits, on the check being able to fail, on the independent check, on the list of safeguards, and on reading no real history stay as they are.

**#1305:** its criteria mostly stay. These parts change:

1. The AI-assisted part, transcripts, and professional sources are deferred. AI-assisted commits come in only as described above.
2. The dated copy of the guidance is the skill itself. If the run is discarded later, a later evaluation loses its baseline.
3. The report adds the number of discarded runs, the effort, and the four questions above.

**#1438:** two criteria get smaller. Withdrawn permission deletes the run instead of updating the guidance. Keeping a rejection when the skill is generated again is deferred, and so is #1302's criterion for it.

## What it means for each issue

**#1371** would rewrite steps 1 and 8, change the question in step 3, and remove what steps 2 to 7 say about earlier runs and the professional side. The script and its tests shrink to match. It then needs one independent check on made-up data, which needs its own approval. The current text stays in Git at `c19e282a` as the starting point for a broader procedure.

**#1305** stays blocked until #1371 closes, #1438 is ready, and the maintainer approves the analysis, the source list, and the remaining risk. Approving this proposal does none of that.

**#1438** would get simpler. It could drop shared folders inside a source, holding back and clearing changes by name, setting content aside, removing one source at a time, and tracking which rule came from which source for removal. It would need three commands: prepare, finish, and discard. Its permissions record is still proposed, so it can be rewritten before anyone accepts it. Two questions stay open there: whether an agent's sessions can be kept in the run's folder, which hasn't been tested, and what happens if the developer starts the agent without the prepare command.

## Deferred

1. Client and employer sources, and keeping professional evidence apart.
2. Agent transcripts.
3. More than one run, including updates, remembered rejections, and lists of dropped choices.
4. Removing one source, one rule, or one fact while keeping the rest.
5. Permission for part of a repository.
6. Stored excerpts that stand in for a lost source.
7. Gerrit, unless #1438 keeps it for its made-up example.
8. Scheduled cleanup, a collector, installing the guidance, and other developers.

We'd build nothing for these now, including settings, unused fields, or commands that wait for them. Each one comes back only if the first evaluation shows it's worth its rules.

## What the maintainer decided on 2026-12-28

1. **#1371 adopts this scope,** including its criteria, rules, script, and tests. "Preserve the distinction between the initial evaluation scope and the long-term capabilities of the reusable skill."
2. **Content past its storage date doesn't wait for the next command.** "Prefer deleting temporary evidence automatically when the run completes. Distinguish temporary evidence from the intentionally retained report and personalized skill." The crash exception stays, with no scheduled cleanup.
3. **#1438 follows this scope.** "Defer support for professional history, mixed sources, and evidence reuse across runs. Avoid building infrastructure for those capabilities prematurely."

The independent check of the rewritten text needs its own approval.

The remaining privacy risk and the real source list are decided later, with #1305's own approval.
