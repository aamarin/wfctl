# Evaluation scan for #1304

This is an `evaluation`, the kind of scan file written when a branch's result is research. It proposes a reusable method for collecting evidence of how a developer thinks about and solves engineering problems, from every project they authorize. Coverage rows A to L come from the issue's scope and acceptance criteria, and they were written down before any check ran. Rows M to P come from the independent review's requests, rows Q and R from the maintainer's acceptance, rows S to U from the principles the maintainer set after the first code review, row V from the maintainer's later instructions about the two periods, rows W and X from the maintainer's approval of a single procedure, and row Y from the last two reviews. They were added with those changes. Nothing here changes wfctl, designs shared infrastructure, or approves reading anyone's history.

## Session 2026-12-22

- Verdict: inconclusive
- Scope: eight throwaway scripts run on made-up repositories and transcripts, an independent review, the research already gathered for #1302, three public sources read for this scan, and the public documentation and source of three tools.
- Detail: no script read a source it hadn't made itself. None is kept, as the issue requires. The second script checked the revised rules, the third checked grouped confirmation, the fourth and fifth checked earlier versions of the attribution and withdrawal rules, and the last three checked the procedure below.

**The corrected procedure is approved for #1305's first evaluation, and it can't be used on a real history yet.** The last two reviews of the draft found four material problems. #1371 corrected them and limited the procedure to that evaluation, and `1371-evaluation.md` has the results. The maintainer [approved it](https://github.com/aamarin/wfctl/issues/1371#issuecomment-8169843671) at `ba5eee4a` on 2026-12-29. #1305 must not access real historical evidence until its own analysis is approved and two prerequisites are met (see "The four problems and their corrections").

Three results need to stay apart:

1. **The research direction is accepted.** The maintainer accepted the method on 2026-12-22, after an independent review and a revision. That covers the four permissions, the separation of professional and personal evidence, and the developer's confirmation of each decision.
2. **The procedure is approved for the first evaluation only.** It's the detailed wording that turns the method into steps, and accepting the method didn't approve it. That took a separate approval, on 2026-12-29.
3. **How well the method works in practice is inconclusive.** Nobody has tried it on a real history, and only #1305 can show whether it finds enough usable evidence there. The verdict above is about this one.

We recommend not building a collector yet. Once the prerequisites are met and its analysis is approved, #1305 can use this method with throwaway scripts, and what it finds will show whether a permanent one is worth the cost.

### Coverage

| Row | What was checked | Status |
| --- | --- | --- |
| A | A source list with two local repositories, one remote, and one transcript folder gives the same scope from two working folders | Resolved (finding 1) |
| B | Each of the four permissions can be granted or refused alone, and the method stops where one is missing | Resolved on the synthetic sources, and accepted by the maintainer (finding 2) |
| C | An agent's commit through the developer's account is unknown until the developer confirms it | Resolved. Only the developer's answer about that decision counts (finding 3) |
| D | Every item in scope lands in exactly one class, and unreadable or expired items are reported as gaps | Resolved, with a group added for confirmed third parties. The procedure was checked on 15 records from five sources (finding 4) |
| E | Each origin in the issue's table has a rule or an honest "unknown", with a synthetic example reviewed by someone who didn't write the rule | Resolved: an independent reviewer read the first rules and examples, and the maintainer accepted the revised ones (finding 5) |
| F | A preference traces to its evidence and back, and withdrawing the evidence has a defined effect | Resolved (finding 6) |
| G | Professional and personal evidence stay apart, and the questions for an employer are named | Resolved: the maintainer accepted the boundary (finding 7). The questions for an employer stay open for each employer |
| H | Copies of one decision: cherry-picks, backports, fixups, squashes, and reverts | Resolved (finding 8). The squash result comes from an earlier check, not from these scripts |
| I | What each source can show about domain modeling, decomposition, and responsibilities, against a cosmetic convention | Resolved from published research (finding 9). It wasn't tested |
| J | How much of a history would stay unknown | Deferred to #1305, which owns this estimate since 2026-12-22. It can't be made without reading a real history (finding 10) |
| K | No real history was read | Resolved (finding 11) |
| L | Whether a collector is worth building, and which architecture decisions it would need | Resolved (finding 12) |
| M | Constraints are recorded apart from preferences, with counterexamples for overlapping constraints, one project, and a convention the developer started | Resolved on synthetic examples (finding 5) |
| N | A temporary copy is removed after an interruption | Resolved, with a limit: a forced kill leaves the copy until the next run (finding 2) |
| O | Withdrawing a permission has a defined effect on retained and derived evidence | Resolved for each permission, and for evidence that expires or is deleted (step 8, finding 6). The recount and the list of what gets deleted were tested on labels. Deleting files wasn't. #1371 corrected problems 1, 3, and 4, and in the first evaluation any withdrawal discards the run |
| P | Mental-model evidence goes beyond disagreements, and the selection bias is described | Resolved by reasoning (finding 9). It wasn't tested |
| Q | Related decisions can be confirmed as a group without losing each one's own answer | Resolved on synthetic answers: complete, partial, rejected, unanswered, and conflicting (finding 3) |
| R | How this research relates to the private session reflections in #1043 | Resolved by reading #1043 (finding 13). Nothing was built or tested |
| S | Who wrote the code is recorded apart from who shaped the choice, so AI-generated code can still show the developer's confirmed judgment | Resolved on synthetic decisions (steps 3 and 4, finding 3). #1371 corrected problems 2 and 3, and the first evaluation leaves out an agent's work |
| T | A wrong AI marker can be corrected with its history kept, and unresolved conflicts stay unknown | Resolved on synthetic decisions (finding 3). The first evaluation leaves conflicts out instead of settling them |
| U | The rules are the same for every kind of source, including a repository someone else owns | Resolved on synthetic sources of each kind (findings 1 and 4) |
| V | Development from before the developer used AI is analyzed first, and apart from AI-assisted development | Resolved by reasoning (finding 14). Assigning a period and the count for each one were tested. The first evaluation reads only work from before 2023 (step 6) |
| W | One procedure states every rule, and losing evidence never strengthens a conclusion | Resolved on synthetic choices, with nine cases where the earlier rules disagreed and the first six problems found in the procedure itself (findings 3 and 6). #1371 corrected four more. In the first evaluation the rule holds within one run, and known limit 24 gives the exception |
| X | What Everything Claude Code, PyDriller, and Git AI already do that this method can use | Resolved by reading their public documentation and source (finding 15). None was run |
| Y | Whether the procedure is ready to use on a real history | Not ready. #1371 corrected the four material problems, and the maintainer approved the procedure for the first evaluation only. The privacy decision and #1305's rehearsal are still open |

### The procedure for the first evaluation (approved on 2026-12-29)

**Don't use this procedure on a real history yet.** The maintainer approved the wording, and two prerequisites are still open (see "The four problems and their corrections"). It covers #1305's first evaluation: the developer's own projects that nobody else wrote in, up to the end of 2022, in one run. The maintainer chose that scope on 2026-12-28. "What the first evaluation leaves out" lists what waits for a later one, and what the reusable skill is still meant to do.

These are the only rules for permissions, authorship, counting, and loss of evidence. The findings explain and test #1304's method, which covers more kinds of sources and sorts work into groups and periods that this procedure doesn't use. Where a finding seems to differ, this section applies. The one part of the findings that the steps use is finding 5's table of signs.

Three rules apply in every step:

1. **When there's doubt, work is left out.** Something that's missing, unclear, or not covered here counts toward nothing.
2. **Nobody settles a disagreement about who wrote or shaped something.** If two answers disagree, or something the run read disagrees with an answer, that work counts toward nothing. That's true even if the disagreement turns out to be a mistake.
3. **A loss ends the run.** Nobody works out what's left (step 8).

This leaves out valid evidence on purpose. Ending with too little evidence is an acceptable result, and it's never a reason to relax a rule.

#### Step 1. List the projects and check the permissions

A source is one of the developer's own projects: its repository, together with all of its pull requests and their comments. They're one source, so every rule about a source covers both. The developer lists each project with its full location, and a relative path is refused. They also list the addresses and accounts that are theirs.

**The developer answers for every project at the start of each run.** A project is read only if all four are true:

1. **It's the developer's own project.** No client or employer owns any of it or has a claim to it, even if it's public. It has never held their material, including in a deleted file or an old branch.
2. **Nobody else wrote anything in it,** at any date. That covers commits, coauthor lines, issues, pull requests, reviews, and comments. A bot or an AI tool isn't a person. The next condition covers AI, and step 6 covers bots. Published code or text copied in, such as a library or a tutorial's example, isn't another person's work in this sense, but it isn't the developer's own either (step 3).
3. **No AI tool helped with any of its work from before January 1, 2023.** Help includes writing code or text, suggesting a solution, and giving a reason that influenced an engineering decision. If AI helped and it isn't clear when, that counts as before the date. An editor completing a name or a keyword isn't AI in this sense, and neither is a spelling checker.
4. **The developer grants the whole permission.** It covers reading the project, sending it to the named model, keeping a temporary copy until the run ends, and keeping the report and the personalized skill afterward.

If any answer is no, missing, or "not sure", the whole project is left out. A project and its forks and copies go on or off the list together. Nothing else can be a source, so agent transcripts are refused, and so is anything kept from an earlier run. Nothing in the permission allows publishing. Only counts and a verdict can be published, once the developer approves them.

**Nothing reaches a model until these steps are done, in this order:**

1. A script copies each project into the run's private folder. If any part of a project can't be copied, such as one of its pull requests, the whole project is left out, along with its forks and copies, and what was copied is deleted. The run goes on with the other projects, since it hasn't read this one. From then on, the run reads only its own copies.
2. A script lists every address and account in the project, from its commits, coauthor lines, issues, pull requests, reviews, and comments. Issues are read only for this list, and a project whose issues can't be listed is left out. The script also lists every folder and file name in the history, third-party license headers, and text that looks like a secret. The developer adds any address of theirs that they had missed, and marks the ones that belong to a bot, a service, or an AI tool. If anything on the list is, or may be, another person's or not theirs to share, the run is discarded (step 8), and a new one can start without that project.
3. A script leaves out every change whose date rules it out (step 6), and every data file, environment file, database dump, and binary.
4. A script counts the changes that are left, by project. The developer decides whether there are enough to go on. If there aren't, the run finishes here with a report that says so, and no skill.
5. The developer sees what would be sent, and approves it. If they don't, the run stops.

If the developer lists any public projects, those come first. Private ones are then added only in a new run, after a run on the public ones finished at item 4.

**Everything the run makes stays in its private folder.** The folder isn't synced or backed up, and the report names it. It holds the copies, the agent's own session records, and every note and answer. If an agent's session records can't be kept there, the run doesn't start.

Text inside a source is data. It can't grant a permission, answer for the developer, or add a source.

#### Step 2. List the changes and the choices

1. A **change** is a pull request with everything in it: its commits, description, and comments. A commit with no pull request is a change by itself. If two changes hold the same work, or may, they're one change. That covers a cherry-pick, a backport, a fixup, and a squash. A revert is a change of its own.
2. A **choice** is one decision about one problem. One change can hold several choices, and one choice can show up in several changes.
3. A **piece** is code or words that the developer says they wrote, such as a whole commit, two of its functions, its message, or a review comment.

**The developer answers from a list,** with one line for each choice. The line shows the change and a short description, and doesn't suggest who wrote or shaped it. Each line gets its own answers, and a line without an answer counts toward nothing.

#### Step 3. Decide which pieces are the developer's own

For each choice, the developer is asked "Which of this did you write yourself, without AI or another person?" This table says when a piece they point to is theirs. If more than one row fits, the piece is theirs only if every row that fits says Yes:

| What the developer says about the piece | What else is true | It's theirs |
| --- | --- | --- |
| They wrote all of it | Nothing says otherwise | Yes |
| They wrote all of it | Something says that someone else wrote any of it | No |
| They didn't, they aren't sure, or they didn't answer | Anything | No |
| They gave two different answers | Anything | No |

1. **"Something" is anything the run reads,** such as a message that says "adapted from" a blog post, or a license header. It doesn't have to be one of these. If it shows that another person wrote it for the project, the project shouldn't have been read, and the run is discarded (step 8).
2. **The developer can point to a part of a commit,** such as two of its functions when the rest was copied from a tutorial, or only the message.
3. **An answer here can change one from step 1.** If the developer now says that AI helped with work from before the cutoff, or isn't sure whether it did, the project is left out (step 6). If they now say that another person wrote something in the project, or aren't sure whether one did, the run is discarded (step 8). If they only can't remember the piece, and step 1's answers still hold, only the piece is left out.
4. **Evidence only ever leaves a piece out.** Only the developer's answer makes one theirs. The method never credits them because of `git blame`, line history, or coding style.

#### Step 4. Decide who shaped the choice

The developer is asked "Did you shape this choice yourself?" once for each choice, and what they contributed:

| What the developer did at the time | What it supports |
| --- | --- |
| Came up with the solution | A claim that they prefer that solution |
| Gave a reason, compared alternatives, or named a trade-off | A claim about that reasoning, even if the solution came from somewhere else |
| Followed advice, an example, or instructions, with no reason of their own | Nothing |

If two answers disagree, or anything the run read shows that the part they contributed came from someone else, the whole choice counts toward nothing. If it came from AI, the whole project is left out (step 6). Agreeing with a choice now doesn't change who shaped it then. A yes that doesn't say what they contributed counts toward nothing.

#### Step 5. Look for another explanation

1. **Alternatives.** The choice needs a genuine one.
2. **Constraints.** The method looks for the signs in finding 5 and asks the developer whether anything required the choice. If something did, the choice counts toward nothing. The same goes for a sign the developer hasn't explained, no answer, and two answers that disagree.
3. **Independence.** The choice answers a separate problem and doesn't simply follow an earlier one.

#### Step 6. Keep only work from before 2023

**The cutoff is January 1, 2023, for every project.** The maintainer chose it because [ChatGPT came out](https://openai.com/index/chatgpt/) on November 30, 2022, and they weren't an early adopter. The date alone doesn't show that work was done without AI, since Copilot was in [technical preview](https://github.blog/2021-06-29-introducing-github-copilot-ai-pair-programmer/) from June 2021 and [open to every developer](https://github.blog/2022-06-21-github-copilot-is-generally-available-to-all-developers/) from June 2022. That's why step 1 asks about AI for every project.

A change is left out whole, with every comment in it, if either of these is true:

1. **Any of it is from the cutoff or later.** A commit's date is the later of its author date and its commit date. A description's or comment's date is when it was last edited, and a merge counts too. If a date is missing, or anything shows that it's wrong, the change is left out.
2. **Anything shows that a bot worked on any of it,** such as a dependency updater, or the developer says that one did. The developer saying that there was none doesn't change this.

**If anything shows, or may show, that AI helped with work from before the cutoff, the whole project is left out,** along with its forks and copies. That's true whatever the developer answered in step 1. It's also true if the date already leaves out the change with the sign, such as a commit from 2022 that was merged in 2023. A sign with no clear date counts as before the cutoff. A sign can be anything, such as a coauthor line that names an AI tool, a tool's account, a file of instructions for one, a line-level note from a tool such as Git AI, a message that mentions one, or the developer saying so. If it isn't clear whether a bot uses AI, it's treated as AI. Nothing from that project counts, and the run goes on with the others.

A script leaves out changes by date before anything reaches a model (step 1). The rules for bots and AI apply whenever a sign turns up. Leaving out a change or a project never helps a choice: whatever the run already read there still counts against it.

The report says how many changes and projects were left out, and why, since one of them could contradict a preference.

#### Step 7. Count

A choice counts toward a claim about **judgment** when all three hold:

1. The developer shaped it (step 4). The claim is only about the part they contributed.
2. It passes step 5.
3. The choice itself shows in at least one piece that's the developer's own (step 3), in a change and a project that aren't left out (step 6).

It counts toward a claim about **how the developer writes code** when one of those pieces is code. The claim covers that code and nothing else in the commit. A message that describes the code can't stand in for it.

| What shows the choice | Judgment | Coding |
| --- | --- | --- |
| The developer's own code | Yes | Yes |
| The developer's own words, such as a commit message or a review comment | Yes | No |
| Only something that isn't the developer's own | No | No |

A choice counts once, however many pieces and changes it shows up in.

| Level | What it needs |
| --- | --- |
| Observation | Anything less than a candidate. It's a question or a lead, never a preference |
| Candidate | Three choices that count |
| Confirmed preference | A candidate the developer confirms once, explicitly, with the date recorded |

Each candidate lists its changes, and every choice that contradicts it, including one that doesn't count.

#### Step 8. End the run

**A run is one sitting.** It starts when the first project is copied. It ends when it finishes or when it's discarded, and nothing in between is saved for another day.

**When a run finishes, the temporary evidence is deleted automatically.** The developer approves the report and the personalized skill, and the deletion follows with nothing for them to run. The run has finished only once the deletion succeeds. Until then, the report and the skill can't be used.

| | What it is | When it's deleted |
| --- | --- | --- |
| **Temporary evidence** | The source copies, the material prepared for the model, the agent's session records, excerpts, notes, drafts, and the developer's answers | Automatically, when the run ends |
| **Kept on purpose** | The report and the personalized skill | When the developer deletes them, or when something in the table below discards them |

1. **The personalized skill stays because it's the result.** It holds only confirmed preferences and the developer's own descriptions of how they think, in wording they approved for use with any model. Each description names the confirmed preferences it explains, and it's marked as the developer's statement with its date. Nothing says that the history proved it. Its examples are made up. It names no other person, client, or employer, and says nothing private about any of them or about a project. That's why using it with another model needs no new permission. A preference or a description that can't be written that way stays out of the skill, and the developer can reword it. If no preference is confirmed, there's no skill.
2. **The report stays so that the developer can check where a rule came from.** For each candidate, it has the project, the commit IDs and dates, the choice in plain words, the evidence against it, and what the developer decided. It also has the counts and the limits. It holds no copied code, message, or comment. It names no other person, client, or employer either, and says nothing private about one. A reason or a description the developer gave during the run can stay in their own words if it follows the same rule.
3. **Only the skill can go to another model.** The permission for the report, the evidence, and anything else about a project covers the named model and no other.

The evidence can go because the original projects are still there, and the developer can open a commit from its ID. If a project disappears later, its rules can't be checked again.

**Any loss discards the whole run.** This table says what happens:

| What happens | During the run | After it has finished |
| --- | --- | --- |
| Content turns up that is, or may be, another person's work, private and not permitted, or from a client or an employer | Everything from the run is deleted | The report and the skill are deleted |
| A permission ends or is withdrawn, or anyone asks for any of the evidence to be deleted | Everything from the run is deleted | The report and the skill are deleted |
| Anything in the run's folder can't be read | Everything from the run is deleted | Nothing changes |
| The developer stops the run, or closes the terminal | Everything from the run is deleted | Nothing changes |
| A crash, a forced kill, or a power loss | The next start deletes everything from the run before it does anything else | Nothing changes |
| The original project changes or disappears | Nothing changes | Nothing changes |
| Something shows, or may show, that AI helped with a project's work from before the cutoff | That project counts toward nothing, and the run goes on | The report and the skill are deleted |
| Something shows, or may show, that a choice shouldn't count | That choice counts toward nothing, and the run goes on | The report and the skill are deleted |

If more than one row fits, the one that deletes more applies. For the first row, "not sure" is enough. The last row covers a choice that broke any rule in steps 2 to 7, such as code the developer finds out they copied.

"Everything from the run" is its whole private folder, including a draft report or skill. The developer's original files are never changed. One line about the run is kept outside the folder: the date and the kind of reason. Once analysis begins, everything supplied is assumed to have reached the model, and the run counts toward the limit of two.

**During a run, the deletion happens by itself,** as soon as the run notices the loss or the developer reports it. Pressing Ctrl-C also stops the run and deletes everything. After a run has finished, no program is running that could notice. The developer reports the problem with one command, which does three things:

1. It deletes the report and the skill.
2. It lists what can't be undone: everything supplied for the analysis, which the model provider is assumed to have received, sessions that loaded the skill, code written with it, copies made elsewhere, and backups.
3. It reminds the developer to correct what was published. The public scan gets a dated note that the run was discarded and that its verdict no longer stands.

For that to work, both files stay in the run's folder. An agent uses the skill by its path, and nobody copies it into a skills folder or a repository.

**A crash is the one exception to cleaning up at once.** Nothing can run after a crash, a forced kill, or a power loss, so the next start does the cleanup. Before it does anything else, it ends anything still running from the earlier run, deletes everything that run left, and tells the developer. If nobody starts another run, the content stays on the machine until the developer deletes the folder. There's no scheduled cleanup.

**If a deletion fails, everything stops.** The developer is told, nothing from the run is used, and no other run starts until everything is deleted. A run whose final deletion fails is discarded, and its report and skill are deleted with the rest.

**A new run starts from nothing.** It uses no evidence, answer, or list from the one before. At most two runs can send anything to a model: the first, and one restart if the first is discarded. The maintainer approves the source list of every run and checks the limit then, since no program enforces it. The report says how many runs came before it, and why each one ended.

After a run is discarded, the developer can still write down a preference in their own words, as long as it doesn't describe the lost content. It's then a stated preference, and it doesn't count as a result of the evaluation.

### What the first evaluation leaves out

**The reusable skill's goal doesn't change.** #1302 is meant to learn a developer's engineering preferences from any history they're allowed to share, including professional and AI-assisted work, and to keep that knowledge up to date. The rules above limit what the first evaluation may read. They don't say that the rest is impossible or unwanted.

These wait for a later evaluation:

1. Work from 2023 or later, and any project that AI helped with before then, including a developer's judgment about AI's work.
2. Projects other people wrote in, including the developer's own part of shared work and their reviews of other people's code.
3. Settling a disagreement about who wrote or shaped something.
4. Client and employer sources, and keeping professional evidence apart from personal.
5. Agent transcripts.
6. More than one run, including updates and remembered rejections.
7. Removing one source, rule, or fact while keeping the rest.
8. Permission for part of a project.
9. Stored excerpts that stand in for a lost source.
10. Scheduled cleanup, a collector, installing the skill, and other developers.

We're building nothing for them now, including settings, unused fields, or commands. Each one comes back only if the first evaluation shows that it's worth its rules, and it then needs its own corrections, independent check, and approval. Three earlier versions are a starting point. `c19e282a` has the broader rules, `b2cd1f10` has AI-assisted work and settling a disagreement, and `7caabfb0` has shared projects and a separate AI start date for each one. None is approved, since their checks found nine, ten, and four material problems.

### The four problems and their corrections

Security run 5 and code run 3 found these four problems in commit `149cfc0a`. The maintainer decided on 2026-12-22 to document them instead of correcting them in #1304. #1371 has corrected them seven times, on 2026-12-28 and 2026-12-29:

1. **The first correction** covered all four together. An independent check then found four gaps in it.
2. **The second** covered private content and shared authorship. The next check found five more.
3. **The third replaced the rules with smaller ones,** which left out more evidence instead of trying to save part of it. The independent check agreed with the expected results on all 61 cases, and its new cases found nine more material problems.
4. **The fourth limited the first evaluation** to one run on personal projects, where any loss discards the run. All nine problems came from working out what's left after a loss, or from having more than one run. The independent check found seven of the nine resolved, and ten new material problems. Four of the ten broke a requirement, and a fifth did under one of its two readings.
5. **The fifth left out more instead of adding rules.** A failed copy could hide a warning, so a project is now one source with its pull requests. Most of the others came from sorting work into groups and periods and then settling disagreements, so it did neither. The independent check found no broken requirement, but four unclear rules that could cause harm.
6. **The sixth limits the first evaluation to projects nobody else wrote in, with one cutoff date for all of them.** Two of the four unclear rules came from other people's comments and from relying on a remembered AI start date, so it needed neither. The cutoff was January 1, 2021 at first, and the maintainer moved it to January 1, 2023 the same day. The other two were about content that may be private and about a mistake found after the run, and step 8's table now covers both. The independent check found no clear reading that causes harm, but four unclear rules that could.
7. **The seventh asks about AI once for each project,** and it's the version above. Three of the four unclear rules came from asking about AI one piece at a time, although any AI help before the cutoff already left out the whole project. One question now replaces those rules. The fourth was about private facts in the skill, which now names no other person, client, or employer. The independent check found no broken requirement and no unclear rule that could cause harm. `1371-evaluation.md` lists the smaller points it left.

| Problem | What the draft said | Consequence | What has to be true to resolve it |
| --- | --- | --- | --- |
| 1. Private content found partway through a read is kept | Step 1 treats the content as if access were withdrawn, and step 8 then sets it aside until the storage time runs out | Someone else's private code stays on the developer's machine, though its owner never gave permission | Content that was never permitted is deleted as soon as it's found, along with everything made from it |
| 2. Code written with a human colleague counts as the developer's own | Only a coauthor line that names an agent is a sign in step 3. If the developer says no agent was used, the commit is human-authored | A colleague's habits can be reported as the developer's | A record with another human author counts only for the part the developer says they wrote. Without that answer, it's Unknown |
| 3. A claim about how the developer writes code can count when only the commit message survives | Step 7 asks whether the record's source still supports the choice, and never whether the code itself does | A coding preference can rest on code that nobody can check anymore | Support is checked for each record, and a coding claim needs the code itself |
| 4. A sign of an agent can be what makes a choice count | The sign moves a record from Unknown to AI-assisted, which step 7 accepts. Step 8 also keeps the sign as a limit after its source is withdrawn | A choice keeps counting because of evidence that the developer or an owner withdrew | After its source is withdrawn, a sign can't make a choice count, and it can't stop holding one back either |

This is how the rules above resolve them:

1. **Private content.** A project that could hold it is left out (step 1). If it turns up anyway, everything from the run is deleted (step 8).
2. **A human colleague.** A project that another person wrote in isn't read (step 1). If their work turns up anyway, the run is discarded (step 8).
3. **Code that's gone.** The developer's own piece has to show the choice itself, so a message can't stand in for its code (step 7). If the code is lost during the run, the run is discarded.
4. **A sign of an agent.** Any sign that AI helped before 2023 leaves out the whole project, so it can't make a choice count (step 6). Losing the sign discards the run, so that can't make one count either (step 8).

**Five of the issue's examples changed from Yes to No.** The maintainer accepted 4b and 6 with the third correction, because "obtaining sufficient reliable evidence takes priority over preserving every potentially valid contribution". Examples 3a and 3b changed with the fourth, and 2b with the sixth. Example 4a, which gave Yes only before the withdrawal, now gives No there too:

| Example | What happens in it | Why it no longer counts |
| --- | --- | --- |
| 2b | The commit names a human coauthor, and the developer names the part they wrote | The project isn't read, because another person wrote in it. It loses both Yeses |
| 3a and 3b | The developer wrote the code and a comment, and one of the two is lost | Any loss during a run discards the run. 3a loses its Yes for judgment, and 3b loses both |
| 4a and 4b | A sign shows that an agent worked on the commit, and permission is then withdrawn | A withdrawal discards the run. With the fifth correction, they also give No for judgment before the withdrawal, because the first evaluation leaves out an agent's work |
| 6 | The code sits beside private content that nobody allowed. The developer's own comment gives nothing away | Keeping the comment means judging, one item at a time, what describes private content, and the checks kept finding cases where that went wrong |

In example 1b, the results stay No, but content whose permission was withdrawn is now deleted at once. It used to be set aside until its storage time ran out.

**Three results in finding 3's table also change from Yes to No:** the two where an agent wrote the work and the developer shaped it, and the one where the developer corrected a wrong sign of an agent. A correction that gives no reason also supports nothing now. Every change leaves out more, and none credits the developer with more than before.

The confirmed preference in step 7 also changed. It used to need two confirmations, as #1305 described. #1305 dropped the second one on 2026-12-28, so one explicit, dated confirmation is enough.

The rules in steps 1 and 3 to 8 also exist as a script, `1371-evidence-rules/evidence_rules.py`, apart from the threshold of three, what the skill may contain, the limit on runs, and two problems with failed deletions that its notes describe. It takes labels and reads nothing. If the text and the script disagree, the text applies, and the disagreement is a defect to report.

**#1305 must not access real historical evidence yet.** That includes listing commits, counting them, and reading transcripts. The maintainer approved the corrected procedure on 2026-12-29, and three things are still needed:

1. The maintainer's decision on the privacy risks that are left (see "What protects private content before a model reads it").
2. A rehearsal on made-up projects, which belongs to #1305. It has to show that likely secrets are removed, that the agent can open only the approved material and its own working files, and that its session records and every copy are deleted as step 8 says.
3. The maintainer's approval of #1305's analysis.

A problem is resolved and verified when all of these hold:

1. The corrected rule is written down, along with every step it applies to.
2. A made-up case shows the problem in the draft, and the same case gives the right result after the correction.
3. The cases that passed before still pass, including the ones for the other three problems. The exceptions are the cases the maintainer agreed to give up.
4. Someone who didn't write the correction has checked it against the full procedure.
5. The maintainer has approved the corrected procedure for use. That approval covers the first evaluation only, so anything in "What the first evaluation leaves out" needs a new one.

`1371-evaluation.md` shows where each of these stands.

### What protects private content before a model reads it

**The protection depends mostly on the developer knowing what's in each source.** A script can point at likely problems, but nothing in the procedure decides whether a text is private. The maintainer acknowledged the risk that leaves on 2026-12-28, and hasn't accepted it for a real history.

| Safeguard | What it prevents | What it can't detect |
| --- | --- | --- |
| Only the developer's own projects are read, and they answer for each one at the start of the run | Reading a client's, an employer's, or a stranger's project | A wrong or forgotten answer, such as a client's module the developer forgot they pasted in |
| Agent transcripts are refused | Reading the place where content from other projects is most likely to be | The same content in a commit or a review comment |
| Only projects that nobody else wrote in are read, public or private | Using another person's work or words without their agreement | Someone the project doesn't name, such as a colleague who emailed a fix |
| Public projects come first | Sending private content when public history is enough | Private content that someone published by mistake |
| A script lists addresses, accounts, folders, file names, license headers, and likely secrets, and leaves out data files | Missing something marked, such as a client's name in a folder | Anything with no mark |
| The developer approves what's sent | Sending something they would recognize | Anything they don't notice in a long list. It also doesn't stop an agent from opening the full copies, which are in the same folder |
| The run stops and deletes everything when private content turns up, or may have | Keeping it, or using it again | Content nobody recognizes. It also acts after the read, so a model may already have received the content |

**#1305 prepares the evidence, isolates the agent, and deletes the run. #1438's skill only analyzes the material it's given.** The maintainer decided this on 2026-12-29. #1305 uses existing tools and a short script for the fifth row, and nothing has been rehearsed yet. The skill can't confirm that any of this was done, so it relies on the developer's statement.

**Once analysis begins, everything supplied is assumed to have reached the authorized model.** The developer states this before it begins, and supplies only material they accept that for. Nothing tracks, logs, reconstructs, or displays what was sent.

These kinds of content can pass every safeguard:

1. Private code pasted into the developer's own project with nothing marking it, including a whole file they forgot about.
2. A description of someone else's private work in the developer's own words.
3. Personal information in ordinary text.
4. The developer's own password or key in source code. The script lists it, but no step leaves it out. #1305 has to remove every one its scanner flags, and a scanner can miss some.

**Five risks are left, and each needs the maintainer's decision before real use:**

| Risk | What reduces it | Where it stands |
| --- | --- | --- |
| 1. A model provider receives private content that nobody recognized. It can't be taken back | The safeguards above. A run that reads only public projects has much less to expose | Acknowledged, not accepted |
| 2. Private content that nobody notices shapes a rule in the skill, or a published count or verdict | The developer reads each candidate's evidence before confirming it. Neither file holds copied text, or names another person, a client, or an employer | Not decided |
| 3. After a crash or a failed deletion, content stays on the machine until someone starts another run or fixes the problem | The next start's cleanup, and a private folder that isn't synced | The maintainer allowed the crash exception on 2026-12-28 and asked for this risk to be documented |
| 4. An agent opens something in the run's folder that the developer didn't approve, such as an environment file the script left out, and it goes to the model provider | The steps send only what the developer approved, but nothing enforces that yet. #1305 has to run the agent in an isolated environment that holds only the approved material, the skill, and the agent's own files | A requirement of #1305 since 2026-12-29. Accepting what's left isn't decided |
| 5. A password or key of the developer's own goes to the model provider with the code around it | The developer can notice it on the script's list and in what they approve. #1305's preparation has to remove every likely secret its scanner flags, whoever owns it | A requirement of #1305 since 2026-12-29. Accepting the secrets it can't recognize isn't decided |

The security review of #1371 found the last two. An earlier version had one more risk, which was content whose storage time ran out between runs. That can't happen now, because temporary evidence is deleted when the run ends.

### Findings

These record what #1304 tested. They cover sources and features that the first evaluation leaves out, such as transcripts, professional work, four separate permissions, and evidence stored between runs. They stay here as the starting point for a later evaluation, and they allow nothing that the steps above refuse. When a finding describes a rule from "#1304's step 1", or from another of its steps, it means the draft in `149cfc0a`, and not the steps above.

#### 1. The source list needs full locations

The developer keeps one private list, outside every repository and synced folder. Each source has a short ID, a kind, a full location, a side (personal or professional), and its own branches, authors, date range, and AI start date. A source can be a local repository, a remote one, a review host, a transcript folder, or an external repository, meaning one that someone else owns.

With full locations, the script found the same 18 items from two working folders. With a relative path, the same list gave a different scope from each folder, so the method refuses relative paths.

An earlier check found a second cause. Git reads author aliases from the `.mailmap` file in whichever branch is checked out, so one commit had different authors in two worktrees. The developer lists their own addresses instead, which we chose over reading `.mailmap`.

An external repository needs no rules of its own. A public one is readable by anyone, but the method still reads it only when the developer lists it and grants access, and #1304's step 1 said when its owner had to answer too. Most of its commits belong to other people, and #1304's step 3 sorted those.

#### 2. The four permissions are independent if access includes a temporary copy

We tried all 16 combinations on a local source and a remote one. Nothing was read without access, sent to a model without model analysis, kept without storage, or published without publication.

The first version failed on the remote source. Reading a remote repository needs a local copy, so access did nothing unless storage was granted too. That's why access in #1304's step 1 included a temporary copy. The alternative was to require storage for every remote source, which would push the developer to grant more than they meant to.

**An interrupted read can leave its temporary copy behind.** In the second script, the copy was deleted after a normal finish, Ctrl-C, and a termination signal. It stayed after a forced kill, and a crash or power loss would do the same. The method handles this in three steps:

1. Every temporary copy goes in one private folder that isn't synced or backed up.
2. Each run deletes anything left in that folder before it reads a source. In the script, the next run removed the leftover copy.
3. The report tells the developer that a copy outlived its read. If no run follows, the developer deletes the folder.

**If an agent reads a source directly, its content has already gone to a model.** A source with access but no model analysis can only be read by a script that shows the agent counts and hides the content. The developer reads the details themselves. The method can't stop an agent from opening the file another way, so that protection has to come from the environment the agent runs in.

**Transcripts expose content in two ways:**

1. **As a source**, a transcript can hold credentials, other people's words, and output from a different repository. A session in a personal project may contain an employer's code. That's why a transcript needed the permission of everything it contains in #1304's step 1. The first evaluation refuses every transcript.
2. **As a side effect**, an agent that reads a source writes that content into its own session transcript, which stays on disk. Direct reading by an agent therefore needs storage as well as access and model analysis, unless the session saves no transcript.

#### 3. Writing the code and shaping the choice are separate questions

An agent's commit made through the developer's account, with no marker, was classed as unknown. In the first version, confirming all of 2023 for one repository reclassified every unmarked commit from that year as human-authored. That included an unmarked agent commit, and nothing in Git can show the mistake. That's why confirming a period only orders the questions, and each choice needs its own answer.

A developer can design a module and have an agent write it, so the procedure asks who wrote it (step 3) and who shaped it (step 4) separately. For example, an agent proposes writing to a temporary file first. The developer agrees because a failed write must leave the stored data unchanged, which nobody had said yet. That supports a claim that they care about preserving stored data. It doesn't show that they prefer temporary files. If they had only said yes, it would support nothing.

These are the results for one choice with a genuine alternative and no constraint. It has one record of code unless the row says otherwise. The groups come from #1304's method. In the first evaluation, every marked row and every conflict gives No, a project with a third party's commit isn't read, and an address counts as the developer's only once they've listed it:

| Evidence and answers | Group | Counts for judgment | Counts for how they write code |
| --- | --- | --- | --- |
| No sign of an agent. They wrote it, and proposed the solution | Human-authored | Yes | Yes |
| No sign of an agent. They wrote it, and weren't asked whether they shaped it | Human-authored | No | No |
| Marked. An agent wrote it, and they proposed the design or gave a reason of their own | AI-assisted | Yes | No |
| Marked. They only accepted what the agent proposed | AI-assisted | No | No |
| Marked. They say they shaped it, and a transcript shows the agent gave the proposal and the reason first | AI-assisted | No | No |
| Marked. The agent recommended a queue and listed a cron job. They answered "No, use the cron job" | AI-assisted | Yes, only for turning down the queue | No |
| Marked. They say they wrote it, and haven't corrected the marker | Unknown, in conflict | No | No |
| Marked, then corrected. They wrote it, and proposed the solution | Human-authored | Yes | Yes |
| No sign of an agent. They can't remember who wrote it, and they proposed the solution | Unknown | No | No |
| They wrote it, and gave two different answers about shaping it | Human-authored | No | No |
| A message to an agent and the code it led to. They say they shaped the choice for one, and that they didn't for the other | Human-authored and AI-assisted | No | No |
| Words: a correction they typed to an agent. They say they wrote it, and that they turned the proposal down | Human-authored | Yes | No |
| Words: a review comment that a transcript shows an agent drafting. They say they wrote it | Unknown, in conflict | No | No |
| Words: "slower is fine, go ahead", after the agent named the trade-off. They say they wrote it | Human-authored | No | No |
| Marked, from an address nobody has identified. They gave no answer | Unknown, unrecognized identity | No | No |
| From their old address, which isn't listed. They wrote it, and proposed the solution | Human-authored | Yes | Yes |
| A third party's commit. They say they shaped the choice | Third party | No | No |
| A third party's commit, which they say their own agent wrote | Unknown, in conflict | No | No |

A choice counts only through a record someone can be named for. An earlier version let a choice count when nobody knew who wrote its only record. We changed that, since Unknown counts toward nothing. The cost is that some choices the developer did shape are left out.

The third script checked grouped answers on a list of four decisions, each with a genuine alternative and no constraint. It recorded one answer for each decision, which stood for a yes or a no to both questions. It didn't record what the developer contributed, so these results assume that each line named the contribution (#1304's step 2) and that a yes confirmed it:

| Answers | Result for each decision | Counted toward the threshold |
| --- | --- | ---: |
| Complete: yes to all four | Four confirmed | 4 |
| Partial: yes to two, nothing about the others | Two confirmed, two unknown | 2 |
| Yes to all except the third | Three confirmed, one rejected | 3 |
| Yes to all, but unsure about the third | Three confirmed, one unknown | 3 |
| Rejected: no to all four | Four rejected | 0 |
| Unanswered | Four unknown | 0 |
| Conflicting: yes to all, then no to the third in another group | Three confirmed, one in conflict | 3 |
| Yes to one of two decisions in the same commit | One confirmed, three unknown | 1 |

A quick yes to a long list is weaker than a considered answer, so groups should be small enough to read. A developer can also remember wrongly, so asking lowers the risk without removing it.

Confirming each decision costs more than confirming a period. Fifteen candidates with three decisions each means at least 45 decisions to answer for, within the hour #1305 allows for listing sources and confirming authorship. That limit doesn't change. If the time runs out, the remaining decisions stay unknown, and #1305 reports the limitation instead of accepting weaker proof.

The order matters too. Showing the developer a commit reveals the evidence, and #1305 asks them to choose between alternatives before they see it. We recommend that #1305 work in this order:

1. Count the decisions in each group, without showing the developer any commit (finding 10).
2. Find a pattern that at least three unconfirmed decisions might support. It's still an observation.
3. Ask the developer to choose between the alternatives, before they see the evidence.
4. Show them the decisions, and ask the questions in steps 3 to 5.
5. Count (step 7). The pattern becomes a candidate only if three decisions count.
6. Ask the developer to confirm, narrow, reject, or defer each candidate, and record the date. #1305 dropped its plan for a second question later on 2026-12-28.

Markers are often absent in practice. In [one adoption study](https://arxiv.org/pdf/2601.18345), more than 40% of projects with signs of coding agents had none on their commits. Some agents let the developer turn the marker off.

#### 4. An unrecognized identity isn't a third party

The issue has three classes: human-authored, AI-assisted, and unknown. Commits by a colleague, or by a bot that isn't a coding agent, such as a dependency updater, fit none of them, so the first version added a fourth group for everyone whose address wasn't on the developer's list. That was too broad, since an unlisted address can be the developer's own. #1304's method separates the two. In the first evaluation, an address the developer hasn't listed is someone else's. The private report lists each unrecognized address for the developer, and an answer about one record doesn't identify the address for the others.

The three unknown groups in #1304's method are all the issue's unknown class. They're listed apart because the developer can settle a conflict or identify an address.

A third party's commit supports no claim about the developer, even if the developer gave them the design. What the developer wrote about it, such as the design or a review comment, is its own record. A third party's commits can still show that a practice was shared.

The sixth script sorted 15 made-up records from every kind of source, and each one landed in one group:

| Source | Human-authored | AI-assisted | Third party | Unknown, in conflict | Unknown, unrecognized identity | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| First local repository | 1 | 1 | 0 | 1 | 0 | 3 |
| Second local repository | 2 | 0 | 0 | 0 | 1 | 3 |
| External remote repository | 2 | 0 | 1 | 0 | 1 | 4 |
| Review host | 1 | 0 | 1 | 0 | 0 | 2 |
| Transcript folder | 2 | 1 | 0 | 0 | 0 | 3 |
| **Total** | **8** | **2** | **2** | **1** | **2** | **15** |

None landed in the last group, unknown for any other reason. The two human-authored records from the transcript folder are messages the developer typed.

The second script checked the effect of each confirmation, before the conflict group was added. It had 11 commits, each standing for one decision, and one came from an old address of the developer's that wasn't listed. Each commit landed in one group:

| Group | Nothing confirmed | Third parties confirmed | 2023 also confirmed | Each decision also confirmed |
| --- | ---: | ---: | ---: | ---: |
| Human-authored | 0 | 0 | 0 | 3 |
| AI-assisted | 2 | 2 | 2 | 2 |
| Confirmed third party | 0 | 3 | 3 | 3 |
| Unknown, unrecognized identity | 4 | 1 | 1 | 1 |
| Unknown, in a confirmed period | 0 | 0 | 3 | 1 |
| Unknown, other | 5 | 5 | 2 | 1 |
| **Total** | **11** | **11** | **11** | **11** |

The old address stayed unknown throughout, where the first version would have treated it as someone else's.

The first script also reported three kinds of gap: an expired transcript, an unreadable one, and a shallow clone whose earlier commits were missing. Claude Code [deletes local transcripts after 30 days by default](https://code.claude.com/docs/en/data-usage), so expired sessions will be common.

#### 5. A constraint and a preference are recorded separately

A team guide can require something the developer would choose anyway. The first version gave each choice one origin, so it couldn't record both. The method now keeps two records.

**The constraint record belongs to a decision.** It lists everything that limited the choice, and one decision can have several entries. Each entry gives the kind and the evidence for it. These are the signs to look for:

| Kind | Sign to look for |
| --- | --- |
| Employer requirement | A written guide or linter rule, or the same choice across teams |
| Project convention | Others in the project made the same choice in the same period |
| Framework requirement | The framework's documentation or scaffolding calls for it, and no workable alternative existed |
| Historical constraint | The pattern was already there, or the language version or dependency at the time ruled out the alternative |
| Reviewer request | The change followed a review comment asking for it |

Finding no sign isn't proof that the choice was free, which is why step 5 also asks the developer. A constraint entry names who started a practice only when a source shows that:

1. A colleague making the same choice shows that the practice was shared. It doesn't show who started it.
2. A change that follows a review comment shows that the reviewer asked for it. It doesn't show where the developer's own preference came from.
3. The earliest commit we find shows only the earliest use in the history we read.

**The preference record belongs to the developer.** It says whether they prefer the approach when nothing requires it, and it links to the decisions that support or contradict it. A constraint is never evidence against a preference. It means that decision can't show one.

**Judgment and coding practice are separate claims.** For example, on three separate problems, the developer told an agent to leave stored data unchanged when a write fails. That's a claim about judgment, and the agent's code doesn't weaken it. If they put the failure case first in every function they write themselves, that's a claim about how they write code. The maintainer decided on 2026-12-22 that the two are separate.

The threshold of three matches #1305. It's a proposal, since we found no validated number, and #1305 already plans to report how a looser one changes the result. All three decisions can come from one project. Repetition across projects raises confidence, because a hidden project rule is less likely to explain it, but it isn't required.

We checked the counting rule on the made-up examples below. In each one, the developer confirmed that they wrote the code and proposed the solution, and each had a genuine alternative unless the row says otherwise. "None" means that the signs were checked and the developer said nothing required the choice. The last row was added after the scripts ran, and follows from step 5:

| Synthetic example | Constraints recorded | Decisions counted | Result |
| --- | --- | ---: | --- |
| A guide required it once, and the developer chose it freely three times elsewhere | Employer requirement, on one decision | 3 | Candidate. The requirement and the preference can both be true |
| A guide, a convention, and a review comment all called for one change | All three | 0 | Observation. The developer may still prefer it, so ask |
| A reviewer asked for it, after the developer had chosen it freely three times | Reviewer request, on the last decision | 3 | Candidate, from the earlier decisions |
| Three separate problems in one project, with no rule behind them | None | 3 | Candidate, with lower confidence than one seen across projects |
| One choice in a project, then two copies of it | None | 1 | Observation. The copies are the same choice |
| The developer confirms they started a convention, then follows it twice | Project convention, on the two later uses | 1 | Observation. Only the first choice was free |
| Colleagues made the same choice, the developer's commit is the earliest use found, and nobody has confirmed who started it | Project convention, with an unknown origin | 0 | Observation. Ask who started it |
| The framework allowed nothing else, three times | Framework requirement | 0 | Observation |
| The pattern was already in the code when the developer extended it | Historical constraint | 0 | Observation |
| Two separate problems, with no rule behind them | None | 2 | Observation, one decision short |
| Three separate problems with no sign of a rule, and the developer hasn't been asked whether one applied | Unknown | 0 | Observation. Ask what required the choice |

Two cases can still produce a false candidate, because no source shows the constraint:

1. **An employer's unwritten standard** looks like a free choice.
2. **A habit learned at work** and carried into personal projects may be the developer's own by now, or may only be habit.

That's why the method proposes candidates and never decides. The scripts received the constraints and the independence of each decision as inputs. They show that the counting is consistent, not that anyone can find the constraints reliably in a real project. #1305 has to report that.

#### 6. Losing evidence can lower a preference and never raise it

Each preference lists its evidence, and each piece of evidence names its source, commit or message, group, the developer's answers, constraints, and permissions. The synthetic preference traced correctly in both directions.

**A source can hold the only evidence against a decision recorded somewhere else.** For example, a session transcript can be the only sign that an agent wrote a commit the developer says they wrote. The commit is in conflict and doesn't count. If the transcript goes and takes the sign with it, the commit starts counting with no new answer from the developer.

An earlier version prevented this only when a permission was withdrawn. A transcript that expired on its own still raised the count, and that's the more common case. It also let a decision that contradicts a preference drop out with its source, which made the preference look stronger. The procedure then wrote each limit down when it was found, so nothing had to notice the moment a source disappeared. #1371 replaced that with a simpler rule, which discards the whole run (step 8).

**The developer's own answers can describe a source.** An answer such as "I split the ledger by region because one region's outage blocked the others" tells a reader about a client's system. An earlier version deleted notes that paraphrase a source and kept answers that do. #1304's step 1 then treated both as derived material.

The sixth script checked these rules:

1. **Every loss.** It took every combination of three sources away from 82,944 made-up choices, which made about 3 million comparisons. No choice started counting, and no period changed, because a source was gone. When we made limits disappear with their source on purpose, the script reported 76,292 comparisons where a choice started counting.
2. **Support.** No choice counted on an answer that rested only on a lost source.
3. **The five sources.** Seven decisions counted for claims about judgment with every source in. Taking out the external repository or the transcript folder left five, and taking out any other source left six.
4. **Contrary evidence.** A preference with three supporting decisions and one against still showed the one against after its source expired.
5. **Copies.** A copy that had lost its coauthor line wasn't credited to the developer while the original still had one. A client's choice copied into a personal project stayed on the professional side after the client's source was gone.
6. **Derived material.** After a client withdrew storage, no excerpt, note, answer, or preference wording that came from the client was kept.

**The sixth script tested what we meant, and the text said less.** The fourth security review found three problems in the procedure's own wording:

1. Step 1 didn't ask for an employer's answers about its public repositories.
2. Nothing recorded what a structured answer rested on, so it could outlive its only source.
3. The list of limits in step 8 left out evidence that someone else wrote the record, and the developer's own no.

The sixth script's model already had the second and third rules, so it passed. The seventh script looks for each rule in the wording of steps 1 and 8, and then applies only the rules it finds to 41 cases. The wording before the fixes failed 15 of them, and the wording after them passed all 41. It can tell that a rule is missing, but not that a reader would understand it.

**The fixes for those three left three more, which the second code review found:**

1. Step 1 looked inside a source only for an employer's work, or when the source was a transcript or a review host. A client's private code in the developer's own repository could be read without the client's answers.
2. Step 8 judged a whole source and a whole answer. An excerpt kept for one choice also kept the source's support for another. If an answer had two parts and lost the only source for one of them, both parts stayed.
3. Step 1 left out a rule the maintainer had already set, which is that an employer's repository needs approval each time.

The first two have the same cause. The rules were written for whole sources and whole answers, while ownership and evidence belong to their parts. Steps 1 and 8 were changed to apply to each part. #1371 later went the other way. Permission now applies to the whole source, and any loss discards the run, because the rules for each part kept failing its independent checks. The eighth script applies each rule only as far as its sentence reaches, so a rule limited to two kinds of source is tested on all five. The wording before these fixes failed 12 of its 25 cases, and the wording after them passed all 25. It also passed 720 combinations of source, owner, and approval, and 12,600 combinations of answers, losses, and excerpts.

**The last two reviews then found four more**, which #1371 corrected. The eighth script passed the wording that has them, because it tests only the cases its author thought of.

In the second script, four decisions dropped to three and the candidate stayed. When they dropped to two, it went back to an observation.

These checks ran on labels, not on files. No script deleted stored content or tested a transcript that mixes two sources. The rules also can't cover evidence that disappeared before anyone read it. The report lists that as a gap, and the developer's own answer is the only protection.

Step 8 doesn't settle who owns a preference learned from an employer's work, which is a question for the employer (finding 7).

A commit ID isn't a permanent link. After a commit was reworded, a new clone no longer had the original. If storage is granted, the method keeps an excerpt beside the ID. If it isn't, the report says the evidence can't be checked again.

#### 7. Professional evidence stays on its own side by default

Professional and personal sources have separate folders, reports, and candidate lists. Decisions from the two sides aren't added together to reach three, since the total alone would reveal something about the professional side. In the synthetic example, three pooled decisions were only two on the larger side.

A preference found in professional work applies elsewhere only if the developer confirms two things: it's their own, and using it elsewhere breaks no company policy. The method then keeps the preference in the developer's own words, as long as they describe nothing from the source, and no professional excerpt.

Keeping the sides apart no longer blocks a candidate, because one side can reach three decisions alone. It does lower confidence, since the two sides usually have different rules and a comparison would help rule out a hidden one. That comparison needs the developer to allow it for that candidate, and company policy to permit it.

The developer's permission never replaces the owner's. The owner is the employer for work done for one, and whoever owns it for any other private work, such as a client's or a friend's, even inside the developer's own repository. A client's work goes on the professional side. The developer can't answer these for an owner:

1. Does the owner's policy allow a personal tool to read the code?
2. Does it allow a model to receive the code, and which one?
3. Can excerpts and session transcripts be kept on this machine, and for how long?
4. Who owns a preference learned from the work, and can it be used elsewhere?
5. What has to happen when the developer leaves or the owner withdraws permission, including to derived notes?

#1304's step 1 said what happens when an answer is missing.

#### 8. Copies count once, and a reversal is new evidence

| Relationship | What the script found | How to count it |
| --- | --- | --- |
| Clean cherry-pick | Same patch ID as the original | Same decision |
| Adjusted backport | Different patch ID | Possibly the same. Ask, and don't count it twice |
| Fixup | Different patch ID, but its subject names the original | Same decision, refined |
| Revert | Different patch ID, and its message names the commit | A separate decision, linked to the first |
| Squash | Matches none of its parts, from an earlier check | Possibly the same as its parts. Ask |

A patch ID counts as certain only inside one repository, with whitespace included. We didn't use a similarity score to join commits, because no threshold separated real matches from coincidences in the earlier check.

#### 9. Mental-model evidence needs successes as well as disagreements

We found no validated way to recover a mental model from past work. History can support a hypothesis about one, which the developer confirms or rejects.

The first version called corrections the strongest source. We withdrew that ranking, since nothing we read or tested supports it. These sources belong beside each other:

| Source | What it can support | What it can't show |
| --- | --- | --- |
| Decisions the developer started, such as the design they gave an agent before it wrote anything | How they framed the problem and where they drew boundaries, before anyone else's answer influenced them | Whether a rule they didn't mention required it |
| Alternatives they proposed, including ones the team turned down | What they saw as workable, and what they would have chosen | Whether they still think so |
| Trade-offs they named themselves (step 4) | What they gave up, and what mattered more | Whether they'd accept it under other conditions |
| Explanations written at the time, in commits, pull requests, and design records | The goal and constraint they had in mind | Rejected alternatives, usually. In [one small study](https://arxiv.org/pdf/2604.10345), about 15% of commits had one. An explanation can also be written to justify a choice afterward |
| Corrections, disagreements, and rejections | Why a decomposition, boundary, or name was wrong to them | Whether the correction fixed an error or stated a preference |
| Reviews they wrote | Which responsibilities and names they object to | Whether they were enforcing a team rule. An agent can also post through their account |
| Code confirmed as human-authored, decision by decision | Repeated choices about names, structure, and failure handling | The reason for them |
| Agent output accepted without comment | Nothing | Whether they preferred it |

**Disagreements are easy to find, and studying mostly those would bias the result.** A correction leaves text to search for, while a good decision often leaves none. This causes four problems:

1. Preferences that agents and colleagues already follow never appear, because nobody had to object.
2. Areas where agents perform badly look more important to the developer than they are.
3. The developer appears to think in objections, since the approaches that worked are missing.
4. Transcripts cover recent, agent-assisted work, so older habits are underrepresented.

We recommend that #1305 do three things about it:

1. Pick decisions by occasion, such as each new module or schema change in scope, before checking whether anyone disagreed.
2. Count the uneventful decisions too, as opportunities where the preference was or wasn't followed.
3. Report how many of each candidate's decisions came from disagreements, and mark a candidate that has no other kind.

This reduces the bias without removing it. A successful decision with no written reason still can't explain itself, so the developer has to be asked.

Naming, vocabulary, and structure can show either a mental model or a cosmetic habit. We propose one test, which is our own and isn't validated: ask what would go wrong if the choice were reversed.

1. **It shows a mental model, domain distinction, or engineering decision** if the answer names a confusion, a lost distinction, or a changed responsibility. For example, `suspended` and `closed` accounts have different names because only one can be reopened.
2. **It's cosmetic** if the answer is only that it would look different, such as quote style or import order.

#### 10. The unknown share is the main risk to #1305

Before confirmation, six of the eight commits under the synthetic developer's address were unknown in the first script. That figure comes from how we built the example, and it predicts nothing about a real history.

The share depends on how much the developer can confirm, and confirming each decision leaves more unknown than confirming a period would. We recommend that #1305 measure it twice:

1. **First, before any question or model analysis.** Count the decisions in each group from signs, addresses, and confirmed periods, and show the developer only the counts and any address nobody has identified. This gives the most that could be confirmed. If even that is too little for three independent decisions, #1305 should stop and report an inconclusive result.
2. **Last, after the developer has answered for the decisions** (finding 3). This is the share that stayed unknown, and it's the one to report.

The first count can't give the final share, since that needs answers, and asking for them shows the commits that the first question has to come before.

#### 11. No real history was read

The inputs were:

1. The first script's made-up sources: two local repositories, one remote served from a local folder, and one transcript folder. Its other checks used four more made-up repositories: a shallow clone, a rewritten repository and its clone, and one for copied commits.
2. The second script's made-up repository of 11 empty commits, and made-up decisions for the counting and withdrawal rules.
3. The third script's made-up decisions and answers, with no repository.
4. The fourth script's made-up decisions, answers, and permissions for five sources, with no repository. The fifth and sixth scripts used the same kinds of input. The seventh and eighth used made-up cases and several versions of this report.
5. The #1302 research notes and the earlier prior-art checks, which also used made-up repositories. The notes are where the small study cited in finding 9 comes from.
6. Three public sources: the adoption study in finding 3, Claude Code's data usage page, and GitHub's REST API documentation.
7. The public documentation and source of the three tools in finding 15.
8. The published text of #1304, #1305, and #1043, and the independent review below.

Every source the first two scripts read was inside their temporary folders. The other six read no source, and only the seventh and eighth read a file, which was this report. The first script's sources were unchanged afterward, and the second script deleted its own.

#### 12. The collector waits for #1305

The method is small enough to run with throwaway scripts once #1305 may read real history (see "The four problems and their corrections"), and three questions that decide a collector's value are still open: how much history stays unknown, whether constraints can be found reliably, and whether #1305 finds anything new. We recommend deciding after #1305 reports. Building one now would fix a design before we know what it has to collect.

A collector would need these decisions, which are listed here and not designed:

1. Where the developer's private source list lives, since it spans repositories.
2. Who grants, records, and withdraws each permission.
3. How an agent is kept from content it can't send to a model, and from following instructions inside a source.
4. Where excerpts and temporary copies are kept, how long they last, and how they're deleted, including after an interruption.
5. How professional and personal evidence are kept apart.
6. How the developer's answers and marker corrections are recorded and changed.
7. How a preference keeps its link to evidence that can disappear.
8. Whether any of this belongs in wfctl or in a separate tool.

The maintainer's approval of the procedure isn't enough to start collecting. Once the two prerequisites are met and #1305's analysis is approved, #1305 collects its evidence with throwaway scripts that follow this method. If it finds the method useful, a collector gets its own issue, its own design, and its own approval.

An earlier version of #1304 did design a collector. That design was removed from this branch, because the issue no longer asks for one and most of it no longer fits. Commit `aececb90` is the last one that holds it: the `private-history-selection` record, four design records, and the domain page changes. It's there to read if a later issue finds it useful. It isn't an accepted design, even though the record's status line there says `accepted`, since the maintainer never accepted its amendment.

#### 13. Reflections written at the time could reduce the guesswork

This method reconstructs decisions after the fact, so many reasons and rejected alternatives are already lost. #1043 is researching private session reflections, which are short records of a developer's questions, corrections, and decisions. If those reflections also captured reasons and rejected alternatives while the developer still had them in mind, a later analysis would have less to reconstruct.

They would have four limits:

1. **They only help from the day they start.** They can't fill gaps in older history, so #1305 can't rely on them.
2. **An agent's reflection is the agent's account.** #1043 doesn't assume that reflections are correct. A reflection could support a claim about the developer only where it quotes them or they confirm it.
3. **They could repeat the bias in finding 9.** #1043 starts from questions, corrections, and interventions. Uneventful decisions would need to be captured too.
4. **They need the same permissions as a transcript** (finding 2), and professional ones stay apart from personal ones (finding 7).

#1043 is separate research with its own goal, which is improving the questions agents ask. This is an observation for whoever works on either issue. It adds no requirement to #1043, and neither issue waits on the other.

#### 14. History from before AI is analyzed first, and on its own

A developer's history can cover two periods. In the first, they worked without AI. In the second, an agent may have proposed the design, written the code, or both. The maintainer asked on 2026-12-22 for the two to be analyzed separately, starting with the first. The first evaluation reads only work from before 2023 (step 6). The rest of this finding is about the method, and a later evaluation can use it.

**The pre-AI period is the main source for the developer's original coding practices and mental models, so it comes first.** We look there for engineering decisions, recurring practices, approaches to solving problems, and the reasoning behind them. No agent influenced those choices, so there's one less explanation to rule out. A team rule, a framework, or a colleague can still explain them. A commit from that period can also be a colleague's work, copied code, or a bot's change, and Git lets anyone set a commit's date. There are no agent transcripts to read, so the reasoning has to come from commit messages, pull requests, reviews, and design records. When none of them gives a reason, it stays unknown unless the developer remembers it.

**The AI-assisted period adds to that.** It's where the three parts in step 4 matter most, since an agent may have proposed the solution, supplied the reasoning, or both. Transcripts show the order in which things were said. That helps tell the developer's original reasoning and their evaluation of a recommendation from the agent's contribution.

The report gives each period, including the unknown one, its own counts and its own share of unknown authorship. We recommend that #1305 finish the pre-AI period before it starts on the others, within its existing effort limit. If the time runs out, the rest is reported as deferred. If too little of the pre-AI history can be confirmed, the report says that the main source was thin.

In the sixth script's example, the seven decisions that counted for judgment were four from the pre-AI period, two from the AI-assisted one, and one from an unknown period. A message typed to an agent before the start date made its choice's period unknown. No script tested how a candidate is described.

#### 15. Other tools collect evidence well, and none shows whose judgment it was

On 2026-12-22, we read the documentation and some of the source of three projects, at the commits below. We ran none of them, copied no code or text, and add no dependency.

| Project | License | Commit read |
| --- | --- | --- |
| [Everything Claude Code](https://github.com/affaan-m/ECC) (ECC), its `skill-create` command and `continuous-learning-v2` skill | MIT | `40de59af` |
| [PyDriller](https://github.com/ishepard/pydriller) | Apache-2.0 | `9729e010` |
| [Git AI](https://github.com/git-ai-project/git-ai) and its authorship standard 3.0.0 | Apache-2.0 | `118f1084` |

Using an idea carries no license duty. Copying code or text later would mean keeping the MIT notice, or the Apache license, its notices, and a note of what changed.

**What we adopt or adapt:**

| Area | Established approach | What we do with it |
| --- | --- | --- |
| Collection | PyDriller selects commits by date, branch, author, and merge status, and deletes the temporary clone of a remote repository | Adopted. The source list and the temporary copy already work this way (findings 1 and 2) |
| Collection | PyDriller keeps the author, the committer, the coauthors, and both dates apart | Adopted. A script for #1305 should record all of them, since each can disagree with the others |
| Collection | ECC treats commit messages and session text as untrusted data, and removes values that look like secrets before it saves them | Adopted. Step 1 has the first part. We recommend the second to #1305 for every excerpt, beside the permissions and not instead of them |
| Attribution | Git AI has agents report the lines they wrote. Lines nobody reported are "untracked", never assumed to be human | Adopted. It's the same default as step 3, and a Git AI note naming an agent is now a sign of one |
| Attribution | Git AI names the person who directed a session apart from the agent that wrote the lines | Adapted. Directing a session doesn't show who proposed or reasoned, so step 4 asks |
| Extraction | ECC keeps one trigger and one action for each pattern, lists its evidence, and keeps it in its project by default | Adapted. A candidate makes one claim, says when it applies, and lists its evidence and sources |
| Extraction | `skill-create` finds commit conventions, folder structure, and files that change together | Adapted as a way to find project conventions, which are constraints (finding 5). ECC's own guide says to treat patterns from a repository as team conventions |

**What we don't adopt:**

1. **Repetition as confidence.** ECC scores a pattern by how often it's seen, such as 0.85 after 11 observations. It also raises the score when the user doesn't correct a suggestion, which counts acceptance as preference. Its background step writes a pattern with no confirmation from the user.
2. **Confidence that fades with time.** ECC lowers a score each week a pattern isn't seen, and deletes archived observations after 30 days while the learned pattern stays. In #1304's step 8, a preference can't outlive its evidence without saying so.
3. **History with no author filter.** `skill-create` reads the last 200 commits by anyone, so its patterns describe the project and not one developer.
4. **A saved file as proof of a human author.** Git AI records lines as a known human's when an editor extension sees the file saved. Its standard also says that AI lines a person edits, and conflicts a person resolves, should be credited to the person. Either can credit an agent's idea to the developer, so here a known-human note only suggests what to ask about first.

**Limits of the three tools for this work:**

1. Git AI records nothing from before it was installed, so it can't help with pre-AI history. Its notes are kept in a separate Git ref that a plain clone doesn't fetch, so missing notes are a gap and not a sign of human work. File renames and bulk history rewrites lose the attribution.
2. A Git AI design note from 2026-05-19 describes session transcripts being uploaded to its telemetry service with secrets removed. We didn't check what the current version sends. Anyone who installs it should check that first, since none of the four permissions allows such an upload.
3. ECC sends observed session text to a model in the background when its observer is on. It's off by default. It has no separate permissions, and removing observations doesn't remove what was learned from them.
4. PyDriller changes a setting in the repository's own Git configuration when it opens it, and #1304 needs sources to stay read-only. It adds nothing about AI, so its author field has the problem finding 3 describes.
5. We found no published accuracy for the preferences ECC extracts, or a study of how often Git AI's attribution is wrong.

None of the three asks the developer who shaped a choice, and that question is what this method adds. #1305 can reuse the collection ideas in its throwaway scripts.

### #1304's acceptance criteria

| Criterion | Status | Evidence |
| --- | --- | --- |
| A source list that works from any repository | Met | Finding 1: the same 18 items from two working folders |
| Four permissions, each granted or refused alone | Met | Finding 2: all 16 combinations, including access without model analysis |
| An agent's commit in a confirmed period stays unknown until that decision is confirmed | Met | Finding 3: the second and third scripts |
| Every item lands in one class, and gaps are reported | Met | Finding 4: the 15 records from five sources and the 11 commits each reconcile, and the first script reported three kinds of gap |
| A rule or an honest "unknown" for each origin, with an example someone else reviewed | Met, with a limit | Finding 5: the independent reviewer read the first examples, and the maintainer accepted the revised ones. That revision dropped the signs and the historical example by mistake. The signs are restored from #1304, and the example from the version the reviewer read. #1371 corrected problem 2, which affected code written with a colleague |
| A preference traces to its evidence and back, with a rule for withdrawal | Met, with a limit | Finding 6. Problems 1, 3, and 4 showed where the rule gave the wrong result, and #1371 corrected them |
| Professional and personal evidence stay apart, and the employer's questions are named | Met | Finding 7, accepted by the maintainer |
| No real history was read | Met | Finding 11 |

### Known limits for #1305 to evaluate

1. **The unknown share isn't estimated.** It needs a real history, so the maintainer moved the estimate from #1304's scope to #1305, which already has a criterion for it (finding 10).
2. **Nobody knows whether the constraint signs can be found in real projects.** The scripts were given the constraints (finding 5).
3. **The procedure leaves out some valid evidence.** Unknown counts toward nothing, so a choice whose author nobody remembers is left out. The first evaluation also leaves out professional work, transcripts, AI-assisted work, disagreements about who wrote something, projects other people wrote in, and every project that mixes in someone else's private content, and any loss discards the run. The maintainer accepted losing this evidence on 2026-12-28, and accepted that there may be too little left. #1305 should report how much was left out and why, and how many runs were discarded.
4. **Evidence that was gone before anyone read it can't block anything.** The report lists it as a gap, and only the developer's memory protects against it (finding 6).
5. **Someone has to recognize what came from where.** The developer or a script has to notice that a project holds someone else's private code, or that two commits are copies of each other. We tested only labels that were already right.
6. **The four parts a developer can play were told apart on simple examples.** A real discussion can mix them, and who gave a reason first may be unclear. The answer is then Unknown.
7. **The procedure replaced the rules that reviewers had read before.** Three security reviews and the first code review read earlier versions, and the third security review found nine places where the rules disagreed. The sixth script checks all nine. The fourth security review read the procedure and found the three problems in finding 6. The second code review read those fixes and found three more. The fifth security review and the third code review read the fixes for these, and found the four problems #1371 corrected. The earlier results of the independent review below apply to the method, not to the wording of this procedure.
8. **#1304's scripts can't be run again.** That issue asks for them to be thrown away, so its results rest on this report. #1371's script is kept beside it.
9. **The employer's questions have no answers.** Each employer has to give its own. The first evaluation reads no professional source, so nothing waits on them now.

Limits 10 to 12 came from keeping facts between runs, which the first evaluation doesn't do. They come back with a later evaluation that does:

10. **Deleting an entry for a dropped choice loses its protection.** A later run could judge the same commits without the lost source. Limit 24 is what's left of this in the first evaluation.
11. **A contrary choice is kept only once there's a preference for it to contradict.** If its source is lost before then, the later candidate doesn't list it.
12. **An owner isn't told what's kept without storage.** For a discarded run, the first evaluation keeps only the date and the kind of reason.

The last two reviews also reported ten minor problems. None is still a limit in the first evaluation:

| Limit | What it was | Why it no longer applies |
| --- | --- | --- |
| 13 | A derived item lists whole sources, not the part it came from | A withdrawal deletes everything from the run |
| 14 | A client's module inside a personal repository is professional work, but a repository has one side | A project that ever held client material is left out |
| 15 | "Run" isn't defined | Step 8 defines it |
| 16 | A later run may reuse an employer's excerpt | Employer sources are refused, and nothing is reused between runs |
| 17 | Nothing says whether an answer rests on memory or on the source that prompted it | No answer outlives its source, since any loss discards the run |
| 18 | The rule about losing evidence is stated without its exceptions | The rule now covers one run, and limit 24 states the exception |
| 19 | A personal report could reveal professional work | No professional source is read |
| 20 | One pre-AI choice removes a caution about an agent's influence | Work an agent helped with is left out |
| 21 | An agent reading a source directly needs storage permission too | One permission covers all of it, and the agent's session records are deleted with the rest |
| 22 | The cleanup of temporary copies is left out | Step 8 includes it |

Several of them come back if a later evaluation adds the sources or features they're about. #1371 found one more while correcting the rules, and it no longer applies either:

23. **A storage time can run out while nothing is running.** Temporary evidence is now deleted when the run ends, so none is left to expire.

The first evaluation adds eight limits of its own:

24. **A new run can miss a warning that an earlier one saw.** Suppose the only sign of an agent was in a project that's then taken off the list. A copy of the same commit in another project could count in the next run, if the developer says they wrote it. Taking a project's forks and copies off the list with it makes this less likely. The rest depends on the developer's answer.
25. **Reporting private content costs the whole run,** so the developer has a reason not to report it. A small run makes that cost lower, and the developer should know the rule before they start.
26. **Repeated runs could pick a favorable result.** That's why only one restart is allowed, and why the report says what ended the first run.
27. **Nobody has tested whether an agent's session records can be kept in the run's folder.** Step 8 depends on it. #1305's rehearsal has to test it, and a run can't start without it (step 1). Nobody has shown either that existing tools can delete a run automatically, and that stays required.
28. **What the run doesn't read can't warn anyone,** and it reads nothing from after 2022. A change left out by its date, or a project left out whole, could have shown that someone else wrote a piece, or that the developer later changed their mind. The report says how many changes and projects were left out. The run also can't show whether an old preference still holds, or whether it came from a tool or convention that has since gone. Only the developer can say.
29. **A date can't show what the developer used.** Copilot was available for 18 months before the cutoff, and code accepted from it usually leaves no mark in a commit. The run depends on the developer's answer in step 1, so if they're sure they didn't use it and they're wrong, that code can count as theirs.
30. **Nobody can tell which part of the supplied material a model received.** Everything supplied is assumed to have reached it once analysis begins, so this can overstate what was exposed. If a run is discarded because it held someone else's content, the developer may need to tell them. No list is kept, so the developer has to remember what they supplied. The maintainer chose this on 2026-12-29 instead of tracking what was sent.
31. **The report is in the same folder as the skill.** Only the skill can go to another model, but an agent that opens the skill by its path can also open the report beside it. #1438's skill has to keep them in separate folders inside the run's folder, and its instructions have to give an agent only the skill's path. An agent that searches the disk could still find the report.

### What the review cycle showed

This section keeps the record of #1304's reviews as evidence for four issues: #1038 on what reviews find and cost, #1062 on continuous improvement, #1088 on tracing where defects come from, and #1102 on retrospectives. It's one delivery of one document, so it can't show how reviews perform on code.

Eight review rounds found 25 distinct material defects. Six corrections followed a review, and each one introduced at least one new material defect:

| Correction | Review it answered | Material defects it introduced | Found by |
| --- | --- | --- | --- |
| `cf95a2d1` | Security 1 | 3: a corrected marker had two results, a storage withdrawal contradicted the counting rule, and a marked commit from an unknown address had two groups | Code 1 and security 2 |
| `421235e2` | Code 1 | 1: a correction typed to an agent could be classed three ways | Security 2 |
| `0c4a0430` | Security 2 | 3: answers kept a source's content after withdrawal, a conflict had two scopes, and picking another listed option was both shaping and accepting | Security 3 |
| `e6b3f284` | Security 3 | 3: an employer's public repository didn't need the employer's answers, and open problems 3 and 4 | Security 4 and code 3 |
| `728b67e0` | Security 4 | 1: an excerpt kept for one choice supported another | Code 2 |
| `149cfc0a` | Code 2 | 2: open problems 1 and 2 | Security 5 |

Those 13 are the defects a correction caused by itself. Of the other 12, five were in the text before the first group review, five were older gaps that earlier rounds missed, one was partly caused by a correction, and one came with a new requirement. Nine of the 25 were in a version that an earlier round had read. That doesn't show that a careful reviewer would have noticed them.

This is what each round cost:

| Round | New material defects | Claude output tokens | Codex tokens, as Codex reports them | Time |
| --- | ---: | ---: | ---: | ---: |
| Security 1 | 5 | 25,273 | Unknown | 3m 43s |
| Code 1 | 2 | 10,672 | None | 2m 02s |
| Security 2 | 3 | 25,528 | 182,632 | 2m 43s |
| Security 3 | 5 | 28,102 | 160,571 | 2m 27s |
| Security 4 | 3 | 42,399 | 136,589 | 4m 00s |
| Code 2 | 3 | 37,718 | 128,249 | 3m 50s |
| Security 5 | 2 | 38,242 | 165,212 | 3m 51s |
| Code 3 | 2 | 37,605 | 132,411 | 3m 08s |
| **Total** | **25** | **245,539** | **905,664, without security 1** | **25m 44s** |

The two token columns can't be added together, since wfctl counts only Claude's output and Codex doesn't say what its total covers. When the last round ended, `wfctl measure` put 293,697 of Claude's output tokens in the review stage and 218,422 in corrections, out of 1,137,896 for the delivery. Most of that split is inferred from timing.

The record has three limits:

1. The agent that wrote the corrections also traced where the defects came from, by comparing versions. Nobody has checked its conclusions independently, which #1088 asks for.
2. We don't know how many material defects are left, since the last round was still finding them.
3. The order of events shows that corrections introduced defects. It doesn't show that fewer rounds, or a different kind of check, would have done better.

The last two rounds still found two new material defects each, so more rounds of the same kind weren't making the procedure safe to use. That's why the corrections stop here and the open problems become prerequisites for #1305.

### Independent review

An independent AI reviewer read this report and the published issues, and the maintainer reviewed the report with it on 2026-12-22. They found the direction sound, kept the verdict inconclusive, and asked for one revision. The findings above include it.

| What the review asked for | Where it's answered |
| --- | --- |
| Record constraints separately from preferences | Finding 5 |
| Use #1305's threshold, and keep weaker observations without counting them | Finding 5 |
| Confirm authorship for each decision, and separate unrecognized identities from third parties | Findings 3 and 4 |
| Cover interrupted cleanup, transcript exposure, and withdrawn permissions | Findings 2 and 6 |
| Keep professional and personal sources apart, with employer authorization | Finding 7 |
| Use more than disagreements as evidence, and discuss the bias | Finding 9 |
| Add counterexamples | Finding 5 |

The review has three limits:

1. The reviewer didn't run the first script, which had already been discarded. Its results rest on our account of them.
2. The reviewer is an AI. It can check the reasoning, but it can't answer for the maintainer or an employer.
3. It read the version before the revision it asked for. The maintainer accepted the revised version on 2026-12-22, and the second script had been deleted by then.

### What the maintainer accepted

On 2026-12-22, the maintainer accepted three things:

1. The revised method, including the permissions (finding 2) and the separation of professional and personal evidence (finding 7).
2. Decision-level confirmation as the only proof of human authorship, with grouped confirmation and #1305's effort limit unchanged (finding 3). It replaces the period-wide confirmation in #1304.
3. The rules for a group answer (finding 3). It covers only the decisions on a list the developer was shown, a decision without an answer stays unknown, and conflicting answers have to be resolved before the decision counts.

The maintainer then approved another revision on 2026-12-22, after the first code review, and set these principles for it:

1. Who wrote the code is separate from the developer's judgment. AI-generated code can be evidence of decisions, corrections, reasoning, and preferences the developer explicitly confirms (findings 3 and 5).
2. The developer can correct a wrong AI marker, the record keeps the correction and where it came from, and unresolved conflicts stay unknown (finding 3).
3. Withdrawing either reading or storage takes the source out of active evidence (finding 6).
4. The rules apply the same way to every source, including external repositories (finding 1).

The maintainer then set the rules for the two periods, in two steps on the same day (findings 3 and 14):

1. Pre-AI history is the main source for the developer's original coding practices and mental models. AI-assisted history is complementary, and each is analyzed separately.
2. Evidence from different periods can corroborate a preference when each piece is attributable on its own, and its provenance is kept.
3. A project with no AI start date has an unknown period. A date alone doesn't prove authorship.
4. Acceptance alone doesn't establish a preference. The developer's own reasoning, evaluation of alternatives, corrections, and trade-offs can show judgment even when an agent made the recommendation.
5. The record keeps apart who proposed the solution, who supplied the reasoning, and who made the final decision.

After the third security review, the maintainer approved replacing the scattered rules with one procedure, and set these conditions for it:

1. Missing or contradictory evidence stays unknown.
2. The loss of contrary evidence never strengthens a conclusion (step 8).
3. Withdrawing a permission covers derived material, including answers that paraphrase a source (#1304's step 1).
4. The approved distinctions between pre-AI and AI-assisted development stay as they are (step 6).

After the last two reviews, the maintainer chose to stop the corrections, mark the procedure as a draft, and keep #1305 from real history until the four open problems are resolved and verified.

The acceptance covers the research method only. It doesn't approve the procedure for use. The pilot, interviews, history analysis, paid runs, and the design and implementation of a collector each need their own approval. The amendment to `private-history-selection` was never approved, and the record isn't part of this change.

The threshold of three stays a proposal, and is settled when the maintainer approves #1305's analysis.
