# The evidence procedure

The text at `ba5eee4a`. Only the eight steps are rules. The rest is what the steps refer to.

### The procedure for the first evaluation (corrected, not yet approved)

**Don't use this procedure on a real history until the maintainer approves it.** It covers #1305's first evaluation: the developer's own projects that nobody else wrote in, up to the end of 2022, in one run. The maintainer chose that scope on 2026-12-28. "What the first evaluation leaves out" lists what waits for a later one, and what the reusable skill is still meant to do.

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

"Everything from the run" is its whole private folder, including a draft report or skill. The developer's original files are never changed. One line about the run is kept outside the folder: the date, the kind of reason, and whether anything was sent to a model.

**During a run, the deletion happens by itself,** as soon as the run notices the loss or the developer reports it. Pressing Ctrl-C also stops the run and deletes everything. After a run has finished, no program is running that could notice. The developer reports the problem with one command, which does three things:

1. It deletes the report and the skill.
2. It lists what can't be undone: what the model provider received, sessions that loaded the skill, code written with it, copies made elsewhere, and backups.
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

### What protects private content before a model reads it

**The protection depends mostly on the developer knowing what's in each source.** A script can point at likely problems, but nothing in the procedure decides whether a text is private. The maintainer acknowledged the risk that leaves on 2026-12-28, and hasn't accepted it for a real history.

| Safeguard | What it prevents | What it can't detect |
| --- | --- | --- |
| Only the developer's own projects are read, and they answer for each one at the start of the run | Reading a client's, an employer's, or a stranger's project | A wrong or forgotten answer, such as a client's module the developer forgot they pasted in |
| Agent transcripts are refused | Reading the place where content from other projects is most likely to be | The same content in a commit or a review comment |
| Only projects that nobody else wrote in are read, public or private | Using another person's work or words without their agreement | Someone the project doesn't name, such as a colleague who emailed a fix |
| Public projects come first | Sending private content when public history is enough | Private content that someone published by mistake |
| A script lists addresses, accounts, folders, file names, license headers, and likely secrets, and leaves out data files | Missing something marked, such as a client's name in a folder | Anything with no mark |
| The developer approves what's sent | Sending something they would recognize | Anything they don't notice in a long list |
| The run stops and deletes everything when private content turns up, or may have | Keeping it, or using it again | Content nobody recognizes. It also acts after the read, so a model may already have received the content |

The script in the fifth row hasn't been built. #1438 is designing it, and #1305 can't start without it.

These kinds of content can pass every safeguard:

1. Private code pasted into the developer's own project with nothing marking it, including a whole file they forgot about.
2. A description of someone else's private work in the developer's own words.
3. Personal information in ordinary text.

**Three risks are left, and each needs the maintainer's decision before real use:**

| Risk | What reduces it | Where it stands |
| --- | --- | --- |
| 1. A model provider receives private content that nobody recognized. It can't be taken back | The safeguards above. A run that reads only public projects has much less to expose | Acknowledged, not accepted |
| 2. Private content that nobody notices shapes a rule in the skill, or a published count or verdict | The developer reads each candidate's evidence before confirming it. Neither file holds copied text, or names another person, a client, or an employer | Not decided |
| 3. After a crash or a failed deletion, content stays on the machine until someone starts another run or fixes the problem | The next start's cleanup, and a private folder that isn't synced | The maintainer allowed the crash exception on 2026-12-28 and asked for this risk to be documented |

An earlier version had a fourth risk, which was content whose storage time ran out between runs. That can't happen now, because temporary evidence is deleted when the run ends.

## Finding 5's table of signs, which step 5 uses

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

## Known limits 24 to 29

24. **A new run can miss a warning that an earlier one saw.** Suppose the only sign of an agent was in a project that's then taken off the list. A copy of the same commit in another project could count in the next run, if the developer says they wrote it. Taking a project's forks and copies off the list with it makes this less likely. The rest depends on the developer's answer.
25. **Reporting private content costs the whole run,** so the developer has a reason not to report it. A small run makes that cost lower, and the developer should know the rule before they start.
26. **Repeated runs could pick a favorable result.** That's why only one restart is allowed, and why the report says what ended the first run.
27. **Nobody has tested whether an agent's session records can be kept in the run's folder.** Step 8 depends on it. #1438 has to test it, and a run can't start without it (step 1).
28. **What the run doesn't read can't warn anyone,** and it reads nothing from after 2022. A change left out by its date, or a project left out whole, could have shown that someone else wrote a piece, or that the developer later changed their mind. The report says how many changes and projects were left out. The run also can't show whether an old preference still holds, or whether it came from a tool or convention that has since gone. Only the developer can say.
29. **A date can't show what the developer used.** Copilot was available for 18 months before the cutoff, and code accepted from it usually leaves no mark in a commit. The run depends on the developer's answer in step 1, so if they're sure they didn't use it and they're wrong, that code can count as theirs.
