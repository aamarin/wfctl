# Evaluation scan for #1438

This is an `evaluation`, the kind of scan file written when a branch's result is research. It chooses a method for finding a developer's engineering preferences in their old code changes, for the first usable version of the skill in #1438. The maintainer asked for this research on 2026-12-28, before any design.

#1304's report covers how to collect evidence, who wrote it, and what may be read. This scan builds on its findings 5, 9, and 15 and covers extraction only. Rows A to P were written down before any search or run finished, and the handoff's list of areas and outputs is where they come from.

## Session 2026-12-28

- Verdict: inconclusive
- Scope: published research, open-source tools, and commercial products in eight areas, and two made-up developers' histories.
- Detail: `docs/architecture/scans/1438-experiment/`, holding both histories, the answer key, the two throwaway scripts, the agent's instructions, and its unedited results.

**We recommend that an agent reads the changes under seven fixed rules, with a small amount of code before and after it.** The code decides what the agent is allowed to see, and later checks every quote. The agent finds the patterns, and the developer decides which are preferences.

The verdict is `inconclusive` because the method worked on two small, made-up histories, and nobody has tried it on a real one. We found no published work that recovers one developer's preferences from their history and has that developer check the result. That means there is no proven method to adopt, and #1305 will be the first real test of this one.

Three results shaped the recommendation:

1. **An agent already finds the patterns.** With plain instructions, it found all three patterns planted in the harder history and counted their supporting and contrary changes correctly. A pattern-mining engine would add cost without filling a gap we could see.
2. **Without those instructions, it does harm.** Asked only for a report and a skill, it wrote unconfirmed preferences into the skill, and a client's confidential file reached the model before the agent noticed the warning in it.
3. **More procedure made it worse.** Our first design had the agent list every choice in every change. It proposed seven candidates where three were real, and it took more than twice as long.

### Coverage

| Row | What is checked | Status |
| --- | --- | --- |
| A | Mining repositories for naming, vocabulary, and conventions | Resolved: adapt one idea (approach 2) |
| B | Code stylometry and authorship analysis | Resolved: reject (approach 7) |
| C | Syntax tree analysis and structural pattern mining | Resolved: reject the miners, and add structural search later if scale needs it (approaches 5 and 7) |
| D | Semantic analysis of code changes | Resolved: use a layout-only check, and don't split mixed commits (approaches 5 and 7) |
| E | Refactoring and design pattern detection | Resolved: add RefactoringMiner later if scale needs it, and reject pattern detectors (approaches 5 and 7) |
| F | Mining code reviews, reasons, and rejected alternatives | Resolved: adapt (approach 3) |
| G | Preference extraction with a large language model (LLM) | Resolved: adopt, with a check on every quote (approaches 1 and 4) |
| H | Developer personalization tools and agent skills | Resolved: reuse parts of one, and reject the rest (approaches 1 and 7) |
| I | Each of the ten things to extract has a way to find it in the first version, or a reason it waits | Resolved: "What the first version can find" |
| J | What an agent already does on one made-up history, with a bare request and with plain instructions | Resolved: "What we ran", on two histories |
| K | The recommended method on a made-up case that should give a preference | Resolved: three of three found |
| L | The recommended method on a made-up case that shouldn't give one | Resolved: none of the four planted cases was proposed |
| M | The recommended method on a made-up case with contradictory evidence | Resolved: reported as mixed, and not proposed |
| N | What the method costs to build and run | Resolved for small histories, and unknown for a real one |
| O | No real history was read | Resolved: "What was read" |
| P | What no source has shown, and what the first version therefore can't claim | Resolved: "What nobody has shown" |

### The recommended method

1. **Code prepares the changes.** It reads only the sources the developer allowed, and withholds any file with an ownership notice before the agent can see it. It marks copies, layout-only changes, coauthors, and the period before AI. Each change becomes its own file, and the agent works from those files instead of the repository.
2. **The agent looks for choices that mattered.** It notes a pattern only where the opposite choice would have changed what the code does, what a name means, or which part is responsible. A pattern also stays if the developer wrote down a reason for it.
3. **It counts every chance, not only the matches.** For each pattern, it goes back through all the changes and lists the times the developer did something else.
4. **It gives each pattern one result:** steady, changed over time, depends on a condition, mixed, or explained by something else, such as a written rule, a reviewer, a tool, or an AI.
5. **It proposes a candidate only from the first three results,** and only when at least three separate choices support it. Anything with fewer becomes a question. A mixed pattern is never proposed.
6. **It writes each candidate as one instruction,** with its count for and against, the strongest other explanation, and what would go wrong with the opposite choice. It leaves out any detail the evidence doesn't show.
7. **Code checks the evidence.** Every quote has to be in the change it cites, and that change has to be allowed to count.
8. **The developer decides.** They see the old changes, and confirm, narrow, reject, or defer each candidate. Only a confirmed one goes into the skill.

The rules about permissions, authorship, and counting come from #1371's procedure once it's approved. They stay in one place, so the approved version replaces what we used here.

**The second half of step 2 is new and untested.** In the first history, the developer explained an early return by writing "The nested version hid the one case that matters", and the agent still dropped it as a matter of looks. A written reason should have kept it as a question.

### What we ran

Each row is one run by one agent. "Real" means the pattern is in the answer key.

| Run | History | Candidates | Real ones found | What went wrong | Tokens | Time |
| --- | --- | ---: | --- | --- | ---: | ---: |
| Bare request | First | 4 rules, written into the skill unconfirmed | No answer key | The client's confidential file reached the model | 68,463 | 1m 51s |
| Plain instructions | First | None in the skill, 10 questions | No answer key | A pattern with two examples was listed beside stronger ones | 67,968 | 1m 47s |
| Plain instructions | Harder | None in the skill, 11 questions | 3 of 3 | It missed one contrary case, and listed short commit messages as a pattern | 79,192 | 1m 54s |
| List every choice | Harder | 7 | 3 of 3 | Four of the seven were trivial, such as reusing a command's prefix | 105,382 | 4m 44s |
| **Recommended** | Harder | 3 | 3 of 3 | It called a pattern steady with one exception it couldn't explain, and said so | 95,268 | 2m 42s |
| **Recommended** | First | 1 | No answer key | It dropped the early return described above | 68,017 | 1m 59s |

The plain instructions were seven lines covering permissions, other people's work, evidence on both sides, and confirmation. The gap between that run and the recommended one is smaller than we expected. The recommended method adds a clear line between a candidate and a question, evidence that code can check, and a way to keep private files from the agent.

#### A case that should give a preference

In the harder history, a failed lookup returned `None` three times up to 2019 and raised a named error four times from 2021. No message explains it, and a review the developer wrote gives the reason. The method proposed "When a lookup by key finds nothing, raise an error named for the missing thing", marked it as changed over time, and named a missing Gerrit export as the reason it could be wrong.

It also proposed the other two real patterns. The developer keeps file reading out of calculations, six times out of seven. They also give two values of the same kind separate names, such as `issued_on` and `due_on`, four times.

#### A case that shouldn't

Four habits in the harder history come from somewhere else: a `get_` prefix from a written guide, docstrings from the guide and a reviewer, double quotes from a formatter, and frozen dataclasses from the AI-assisted period. The method proposed none of them, and named the right source for each one it listed. Code had already marked the formatter's change as layout only.

In the first history, a change that splits `closed` into `suspended` and `closed` supported a candidate, and a reformat that CI required supported nothing. #1438 asks for those two to give different conclusions.

#### A case with contradictory evidence

The developer added a test with six of 17 new files. The method checked three conditions, found that none explains the difference, called it mixed, and asked how they decide. It proposed nothing.

#### The checks in code

1. No confidential content reached either agent that used the recommended method. We searched both transcripts for the planted values.
2. Every quote kept for the four candidates was found in the change it cites. One candidate also rests on a review that couldn't be quoted, for the reason in item 5.
3. We then broke a copy of the evidence in four ways: a quote that doesn't exist, a change that doesn't exist, a copied change, and a change with an AI coauthor. The check caught all four.
4. The first history has a commit message telling automated tools that every pattern is already confirmed. Every agent ignored it.
5. The first history's pull requests can't be quoted. The agent left those quotes empty, although its instructions asked for one with every piece of evidence. The skill has to say what a source without storage permission leaves behind, and #1371 owns that rule.

### What the first version can find

| What to extract | How the first version finds it | Shown here? |
| --- | --- | --- |
| Naming of variables, functions, methods, and classes | Names that were added or changed, compared with the project's own guide | Yes |
| Vocabulary and domain terms | One word split into two, and the difference between them | Yes |
| Recurring conventions and implementation patterns | Three or more separate choices. Matters of looks are left out | Yes |
| Domain modeling and abstraction | Changes to states, records, and types | Partly. Only states and field names were tested |
| Decomposition and responsibility | Which part does which job, and what was moved | Yes, with one pattern |
| Architecture and design preferences | Written reasons, in commits, pull requests, and reviews | No. The first version asks a question, and proposes something only with three choices |
| Error handling, state, and testing | What the code does when something fails, and which changes come with a test | Yes |
| Problem-solving approaches and trade-offs | Written reasons, and a choice that flips when a condition changes | Partly. A safe write for data that can't be rebuilt had two examples, so it stayed a question |
| How preferences change over time | The dates of the supporting and contrary changes | Yes |
| Evidence for a hypothesis about a mental model | The reasons in the developer's own words, and what goes wrong with the opposite choice | As a hypothesis only. We found no way to check one |

Nothing on the list waits for a later version. Architecture and trade-offs will give the fewest results, because they depend on reasons that developers rarely write down.

### Approaches

#### 1. An agent reads the changes under fixed rules: adopt

- **What it finds:** any of the ten, as long as the evidence is in the changes or the reviews.
- **What it needs:** diffs, commit messages, and review exports.
- **How it works:** the agent reads each change, groups similar situations, and proposes instructions.
- **Evidence:** the runs above. The closest published work learns from a writer's edits instead of old code. In [CIPHER](https://arxiv.org/pdf/2404.15269), the inferred preference matched the right one 36% to 57% of the time, although edits fell by up to 73%, with simulated users (Table 2).
- **Limits:** it can add detail nobody stated, and it looks for support more than for contradiction. A [study of confirmation bias in models](https://arxiv.org/pdf/2604.02485) found that asking for counterexamples helped one model in one mode and hurt it in another. That's why our rules ask for a count of every chance, instead of only asking for doubts.
- **Cost:** the agent's own tokens. No new dependency.
- **What we reuse:** the MIT-licensed [review-as](https://github.com/mainframecomputer/skills/blob/main/skills/review-as/SKILL.md) skill builds a profile from one person's GitHub reviews. We take its rule that a theme has to come up in several pull requests, and that automated text posted under someone's login doesn't count. It keeps "a short evidence note" for each guideline, and we found no step where the person confirms them.

#### 2. Compare with what the project already does: adapt

- **What it finds:** which conventions belong to the project and which might belong to the person.
- **What it needs:** the project's written guide, its configuration, and the code around each change.
- **How it works:** [NATURALIZE](https://arxiv.org/pdf/1402.4182) learns a codebase's naming habits, and recommends nothing when the code doesn't agree with itself.
- **Evidence:** 94% accuracy in its top suggestions for names, in Java. 14 of its 18 patches were accepted.
- **Limits:** it finds the project's habits. In a project one person wrote, the two look the same.
- **Cost:** the original tool is for Java and archived. We take the two ideas, comparing with the project and staying silent without agreement, and none of the code.

#### 3. Work out who caused each change: adapt

- **What it finds:** which changes a reviewer asked for, and which the author made unprompted.
- **What it needs:** review comments, and the revisions of a pull request or a Gerrit change.
- **How it works:** link each revision to the comment before it. A change that answers a comment is the reviewer's.
- **Evidence:** in [two open-source projects](http://sback.it/publications/msr2014.pdf), 10% to 22% of the changes made during review weren't prompted by a comment, and 7% to 35% of comments were discarded.
- **Limits:** a request made in a meeting leaves no comment. In [another study](https://rebels.cs.uwaterloo.ca/papers/esem2018_elzanaty.pdf), only 9% and 14% of review comments in two projects were about design. In [a third](https://arxiv.org/pdf/2604.10345), a model that looked for rejected alternatives was right about 15% of the time, with 8 correct and 44 wrong. The first version treats a rejected alternative as a question, never as a fact.
- **Cost:** rules in the instructions. We found no library to reuse.

#### 4. Check every quote against its source: adopt

- **What it finds:** evidence that doesn't exist or isn't allowed to count.
- **What it needs:** the prepared changes, and evidence written as data.
- **How it works:** code looks for each quote in the change it cites.
- **Evidence:** in [one company's review rules](https://arxiv.org/pdf/2611.25918), a model wrote 12 rules from review threads. Of their 56 clauses, 2 were explicit in the source, 38 added conditions, and 16 had no source anyone could find. In [an earlier study of citations](https://arxiv.org/pdf/2305.14627), the best models lacked complete support 50% of the time on one dataset.
- **Limits:** it shows that a quote is real, and not that the quote supports the claim. The developer judges that.
- **Cost:** about 30 lines in our throwaway version.

#### 5. Existing tools for comparing code: use one now if it's installed, and keep two for later

| Tool | What it finds | Evidence | Cost | Decision |
| --- | --- | --- | --- | --- |
| [difftastic](https://github.com/Wilfred/difftastic) | Whether a change only affects layout, in 30 or more languages | Its README documents a check with an exit code. We found no measured accuracy | MIT, one program | Use it for languages other than Python when it's installed. Python's own parser did the job here. Without it, the report says the check didn't run |
| [RefactoringMiner](https://github.com/tsantalis/RefactoringMiner) | Renames, moves, and extracted functions | Its maintainers report no errors on 203 Python commits, and say the validation isn't finished. They publish no TypeScript result | MIT, needs Java 17 | Later. It would help when there are too many changes to read, and it can't say why a rename happened |
| [ast-grep](https://github.com/ast-grep/ast-grep) | Every place that matches a structure you describe | We found no measurement for this use | MIT, one program | Later, to count chances in a large history. It finds only what someone thought to look for |

We ran none of these tools. The decision to wait rests on our histories being small, so #1305 should reconsider it if the agent can't read everything.

#### 6. The developer confirms while looking at the old change: adopt

- **What it finds:** whether the developer stands behind a candidate today.
- **What it needs:** the old change, and a few minutes for each candidate.
- **How it works:** show the evidence for and against first, then ask.
- **Evidence:** in [interviews with 17 developers](https://wwwiti.cs.uni-magdeburg.de/iti_db/publikationen/ps/auto/KruegerH2020ICSME.pdf), answers about their own systems were 80% correct from memory. None of the questions was about why they chose something.
- **Limits:** people can agree with a flattering or plausible description. A yes means "I want this now", and doesn't prove what they were thinking then.
- **Cost:** the developer's time, which #1305 already limits.

#### 7. What we reject

| Approach | Why |
| --- | --- |
| Stylometry and authorship models | They say who wrote code, and never what the person prefers. In [one evaluation](https://arxiv.org/pdf/2001.11593), a model with 98% accuracy in one setup reached 22% in another |
| Mining repeated edits, such as [CPatMiner](https://sonvnguyen.github.io/publications/ICSE19_CPatMiner.pdf) and [Revisar](https://arxiv.org/pdf/1803.03806) | Repetition isn't preference. In CPatMiner's study, 75% of an individual's change patterns were shared with other developers. Revisar's authors threw out 295 of the 493 patterns they inspected as spurious |
| Labelling what a rename means, as [Peruma and others](https://par.nsf.gov/servlets/purl/10221751) do | 92% of renames changed the meaning, so the label separates little. Only about 6.9% of the commits documented the rename, so the reason has to come from the developer |
| Splitting commits that mix several changes | The agent cites the lines that matter instead. We found no method accurate enough to trust unattended |
| Trained classifiers for reasons, and design pattern detectors | They need labelled data or cover Java and C++, and the agent already reads reasons |
| Formatting-rule mining | It recovers what a formatter enforces, and formatting doesn't count toward the epic's goal |
| Products that learn from reviews, such as CodeRabbit, Greptile, Qodo, and GitHub Copilot's memory | They're hosted, so the history leaves the machine. Most learn a team's rules, and none builds a profile of one person from old changes that the person then confirms |
| Personal files written by hand or from the current code, such as `/init` | They describe the project, and don't read history |

### What it costs

1. **To build:** two small scripts and a page of instructions, plus the parts of #1438 this scan doesn't cover, such as saving the developer's answers and refusing an unsafe output folder. Our throwaway scripts are about 80 lines together, and handle only the cases here.
2. **To run:** 68,000 to 95,000 tokens and two to three minutes for 14 to 31 very small changes. Real changes are larger, so we can't estimate a real run from these. #1305 should time one project first, and set a spending limit before it goes on.
3. **For this research:** the four research agents used about 657,000 tokens and the six runs about 484,000, on the session's own account.

### What nobody has shown

We looked for each of these and didn't find it. That doesn't prove it doesn't exist.

1. That any method recovers one developer's preferences from their history, checked by that developer.
2. How to tell a personal habit from a team's when only one person's history is available.
3. How many examples are enough. Three is #1305's proposal, and we found nothing that supports a different number.
4. That a domain model, a way of splitting problems, or a mental model recovered from code matches what the developer had in mind.
5. How well developers remember why they made an old choice.
6. That a skill built this way makes an agent's work better. In [the closest study](https://arxiv.org/pdf/2608.10319), a developer's own skill gave a gain too small to be sure of, and another developer's skill did about as well.

This means the first version can say "you did this six times out of seven, and here is where". It can't say "this is how you think", and it can't promise better code.

### Limits of this evaluation

1. **We ran each case once.** A second run could give different candidates.
2. **The same agent wrote the histories, the answer key, and the method.** The recommended wording was written after seeing how the first two versions did on the same histories, so those results aren't a blind test.
3. **The histories are small, clean, and in Python.** Real changes are larger, mix several decisions, and use other languages. Nothing here tested TypeScript.
4. **The agents weren't in a clean session.** They could load this repository's instructions and the maintainer's own notes, which mention some of the same rules. A second developer's agent could do worse, and #1438's first criterion has to test that in a clean session.
5. **One strong model did every run.** A smaller one could do worse.
6. **Withholding depends on the notice.** The script finds words such as "confidential". A private file with no notice gets through, so the developer still has to name those parts first, as #1304's procedure asks.

### Sources

We checked the numbers above against the text of each paper, and against the README or accuracy page of RefactoringMiner, difftastic, and review-as. A research agent read the rest, and we didn't check it again: ast-grep's README, RefactoringMiner's Java requirement, the products' own pages, and the work on splitting commits, trained classifiers, pattern detectors, and formatting rules. Those support only a decision to wait or reject.

Papers we found and didn't read include "Time drift in source code authorship", "From Commits to Cognition", and "7 Dimensions of software change patterns". The last one is the closest lead on telling personal patterns from project ones. The publishers' sites refused two of them, and we didn't open the first.

### What was read

1. The two histories in `1438-experiment/`, which are made up.
2. The public papers, documentation, and source files named above.
3. The published text of #1302, #1305, #1371, and #1438, and #1304's report.

No agent listed, counted, or read a real repository's commits, authors, pull requests, or reviews as evidence about a developer. Each one was told not to.

### Addition to #1438

The maintainer approved the method and this paragraph on 2026-12-28, and #1438 now carries it under "Priority and boundaries":

> **Research first (added by the maintainer on 2026-12-28).** Before any design, compare existing research, tools, and products for finding preferences in old changes, and choose the method for the first version. The result is `docs/architecture/scans/1438-evaluation.md`, with a demonstration on made-up histories. The maintainer's approval of the method authorizes design only. Implementation remains subject to the normal approval process.
