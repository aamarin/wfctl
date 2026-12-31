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

## Session 2026-12-30

- Verdict: inconclusive
- Scope: this branch's research and evaluation results, #1304, #1371, the goals of #1302 and #1305, ten public projects, and six papers. It compares them with `history_analysis/SKILL.md` at `42164a88`.
- Detail: [the evaluation results](https://github.com/aamarin/wfctl/blob/2bd0b85b/1438-history-analysis-skill/test-plan.md) under "Run 1, third repeat" and "Run 2", and [what changed in the evaluation](https://github.com/aamarin/wfctl/blob/2bd0b85b/1438-history-analysis-skill/evaluation-revision.md).

**We recommend keeping the current skill and changing nothing before its last two sessions.** We found no existing tool that reads one developer's Git history, checks who made each decision, and saves only what the developer confirms. The closest one covers code style and communication, and its authors publish no accuracy result.

The verdict is `inconclusive` because nothing here shows that the profile helps. The evaluation shows that the skill can produce a careful profile from a made-up history. No agent has used that profile yet, and no developer has maintained code written with it.

The maintainer asked for this comparison and named its parts on 2026-12-30, before it started. Rows Q to X come from that request.

### Coverage

| Row | What is checked | Status |
| --- | --- | --- |
| Q | What the latest evaluation shows, and what it can't | Resolved: "What the evaluation shows" |
| R | Which of our own findings the skill adopted, lost, or left out | Resolved: "What happened to our earlier research" |
| S | MIT Open Learning's `extract-style-profile` | Resolved: keep ours, and import nothing |
| T | Mainframe's `review-as` | Resolved: its two ideas are already in use |
| U | Other candidates, including ones no earlier research named | Resolved from their documentation. None was run |
| V | How well the skill serves #1302's purpose | Resolved for the made-up histories. Row W has the part nobody has tested |
| W | Whether an agent applies the profile correctly, and whether that helps a developer | Outstanding: T033 and T034 test the first part. #1302 plans the second |
| X | How much of the developer's time a real scan takes | Deferred to #1305, since made-up histories can't show it |

### What the evaluation shows

Both sessions used Opus 5.6 and the made-up developer. The costs are API-price equivalents for subscription usage.

| Session | History | Result | Decisions shown | Questions asked | Cost |
| --- | --- | --- | ---: | ---: | ---: |
| C116, third repeat | 64 commits | All eight conditions met | 44 | 34 | $2.55 |
| C118 | Six commits, with too little evidence | All seven conditions met, and no profile written | 8 | 17 | $0.67 |

The third repeat found that a later change left old invoices without a field. The three earlier runs missed it. It also saved the condition that makes a filled-in value safe.

**Four limits apply to these results:**

1. We wrote the last skill edit after studying the same ten cases that tested it. The results show that those cases now work, and not that the skill works on a new history.
2. Each version ran once.
3. Two of the eight conditions depend partly on expected results that we corrected before the run. Against the original ones, the run would miss two cases.
4. The scripted developer says that each decision was an independent choice, so the runs can't show whether the skill counts too many. For one pattern, the skill counted six decisions, and a separate reader counted about three.

### What happened to our earlier research

| Finding from the first session, #1304, or #1371 | In the skill now | Why |
| --- | --- | --- |
| Count every chance, and not only the matches | Kept | Step 4 goes through the list one commit at a time |
| Decide who made each decision, and never trust the Git identity alone | Kept | #1371's rules are the skill's rules |
| Give the strongest other explanation | Lost, and restored at `42164a88` | Step 4 now keeps every reading the evidence supports |
| Say what would go wrong with the opposite choice | **Lost** | The skill asks for the alternative, and for the cases where the guidance is wrong. It never asks what the alternative would have cost. The plan, the spec, and the test plan don't say why |
| Code checks every quote | Left out on purpose | The agent opens each cited commit again. `plan.md` adds a script only if a run cites a commit that doesn't show its claim. No recorded run has |
| Code prepares the changes and withholds confidential files | Left out on purpose | The maintainer narrowed the scope on 2026-12-29, and #1461 holds the rest |
| Read pull requests and reviews for reasons | Left out on purpose | Git doesn't hold them. See the first gap below |
| Show at most 15 candidates, in about three hours | Missing from the skill | #1305 sets this limit, and the skill has no limit of its own |

### Existing tools

We read each project's public files at the commit shown. We installed and ran none of them, and copied nothing.

| Project | License | What it does | What it shows about accuracy | Decision |
| --- | --- | --- | --- | --- |
| [extract-style-profile](https://github.com/mitodl/agent-kit/blob/534fd7523515c07cb3c624d7701190ad7d3ab2cc/skills/workflow/extract-style-profile/SKILL.md), from MIT Open Learning | BSD-3-Clause | Collects a person's or team's commits, pull requests, reviews, and code from GitHub, and profiles their style over time | Three test cases describe expected behavior, with no scores | Keep ours |
| [review-as](https://github.com/mainframecomputer/skills/blob/ad6b633e31098ede89423317fe1edb9d9f2193cb/skills/review-as/SKILL.md), from Mainframe | MIT | Turns a year of one person's GitHub reviews into a reviewer profile | None found | Its two filters are already in use |
| [continuous-learning-v2](https://github.com/affaan-m/ECC/blob/e6e43109fa6c1226ccdfa479bb968d3fa311b21e/skills/continuous-learning-v2/SKILL.md), from ECC | MIT | Learns habits from agent sessions, and raises its confidence when a pattern repeats or the user doesn't correct it | None found | Reject, as #1304 did |
| [Neuron](https://github.com/shahidcodes/neuron/tree/639c4f7c443c88d6404fd9eb793f81e77094664f) | None stated | Turns one author's diffs into style rules with a small local model | None found | Reject. Without a license, we can't reuse it |
| [cc-habits](https://github.com/shreyan1/cc-habits/tree/3ba805b7e3b79e8260d7e4ca4360fd5cd2797c2e) | MIT | Learns coding habits from live edits | None found | Reject. It learns from new edits, and not from history |
| [Rules from History](https://www.agensi.io/skills/rules-from-history) | Not checked | Finds reverts and repeated corrections, and asks before it saves a rule | None found | Not opened beyond its product page. A revert is a useful lead, and our reader already lists every commit |
| [Metatron](https://github.com/kerbelp/metatron/tree/9af89782911dca3105b658ba673199eda8842395) | MIT | Keeps a codebase's decisions, with their reasons, as files that a person approves | Its study measured finding the right code. On a broad sample, it found no gain in solved tasks | Reject for this use. It describes a project, and not a person |
| [Shadowclone](https://github.com/theonly1me/shadowclone/blob/c603f210873b4854fad5e6b7e254a31a0693a3e1/evals.md) | MIT | Learns preferences from corrections in sessions | 24 made-up tasks, described below | Use its comparison design for #1306 and #1308 |
| [Learning to Commit](https://github.com/LearningToCommit/LearningToCommit/blob/7e5a1d770eb9eb58e614db45f40b1b911529c6e7/README.md) | PolyForm Noncommercial 1.0.0 | Learns a repository's habits from its past commits | 48% to 56% of 50 tasks solved with Opus 4.6 | Reject. It fits a repository, and the license rules out commercial use |
| [ToM-SWE](https://github.com/OpenHands/ToM-SWE/tree/535f45f1639c9a355714140d3243208f177fd5b9), from OpenHands | None found | A second agent models what the user wants from past sessions | [59.7% against 18.1%](https://proceedings.mlr.press/v306/zhou26f.html) of tasks solved, with a simulated user | Reject. It needs session records and a second agent, and has no license we could find |

The first session didn't name MIT Open Learning's skill, so nothing records why it wasn't considered. It was published on 2026-09-22.

**Why we aren't adapting MIT Open Learning's skill:**

1. **Its purpose is different.** It profiles how someone writes commits, pull requests, reviews, and code. Parts of its code checklist overlap with ours, such as error handling, data modeling, and when something is extracted. It has no step that asks the developer whether a pattern was their decision or why they made it.
2. **It decides attribution by date.** Work after the AI cutoff is only for comparison. #1371 judges each decision instead, and a date never leaves out a project.
3. **The parts we'd borrow are already here.** The skill names competing explanations, separates a change over time from an exception, checks for templates and tools, and opens each cited commit again.
4. **It costs more to run and maintain.** Its own estimate is 150,000 to 250,000 tokens for each of up to six passes, plus seven scripts that collect from GitHub. We'd also have to keep its copyright notice, conditions, and disclaimer with anything we adapt, and couldn't imply that its authors endorse ours.

It does two things that ours doesn't. It reads pull requests and reviews, and it lists habits that shouldn't be copied, with a reason for each. The first matters more, as the next section explains.

We estimate that adapting its analysis text would take one skill edit, one security and code review, and another repeat of C116 at about $2.50. Nothing we measured shows a problem that this would fix.

### How well it serves the purpose

#1302's purpose is to help an agent write software that the developer can understand, maintain, debug, and extend without AI. This table uses the profile that C116 saved.

| What the profile should hold | What the evaluation showed |
| --- | --- |
| The principle behind a rule | Partly. The developer approved one description of how they split a problem, and it covers two rules |
| Reasons and trade-offs | Partly. Two of four rules have the developer's reason. No rule says what the alternative would cost |
| Other explanations and alternatives | Shown to the developer during the scan. The profile doesn't hold them |
| Conditions | Yes for two rules, including the one the skill worked out about old records |
| Changes over time | Yes. A preference that seemed to change stayed open, and wasn't saved |
| Contrary evidence and exceptions | Partly. The evidence file lists an unexplained decision against the naming rule. The profile says "Except: none given", so an agent can't see it |
| A repeated pattern, or independent decisions | Not shown, for the reason in the fourth limit above |
| Using a principle on an unfamiliar problem | Not tested. T033 and T034 have a task that no rule covers |

**Three gaps matter most:**

1. **Git holds few reasons.** [A study of 63 commits](https://arxiv.org/pdf/2604.10345) in five Java projects found that commit messages mostly record the goal, and that needs and alternatives are more often in issues and pull requests. The skill therefore depends on the developer's memory for reasons and trade-offs. #1305 can show how much that costs.
2. **The profile hides known exceptions.** The agent found that renaming a saved field breaks old records, and that warning is only in the evidence file.
3. **The questions may not fit #1305's limit.** The thin history needed 17 questions for six commits, and the larger one needed 34 for 64. The number follows the doubts in the history and not its size, so neither predicts a real one.

### What we recommend

1. **Change nothing in the skill now.** T034 uses the profile that C116 already saved. A change to the skill first would mean repeating C116 without knowing whether the profile works.
2. **Run T033 first, without the profile.** If the agent already takes today's date as a required argument, T034 waits for the maintainer, as the task list says. That outcome is possible, since the made-up developer's rules are widely accepted practice. In Shadowclone's study, some preferences scored 100% with no guidance.
3. **Give #1305's session its limits in the request:** one repository, at most 15 candidates, and the questions that could change the guidance first. This needs no change to the skill, and nobody has tested it.
4. **Hold two small corrections until T034 shows a need.** One puts a known hazard and an unexplained contrary decision in the rule's own `Except` line. The other asks what the alternative would have cost.
5. **Leave the comparison with generic and handwritten guidance to #1306 and #1308.** Without it, a good result in T034 shows that an agent can follow the profile, and not that reading the history was worth it.

**What would change this recommendation:**

| Result | What we'd do |
| --- | --- |
| T034 applies a rule where it doesn't belong, or misses a hazard the scan found | Make the first correction, and repeat C116 |
| T033 and T034 give the same code | Stop improving extraction until #1308 shows that stated preferences help at all |
| #1305's developer confirms rules and can't give reasons for most of them | Consider reading the developer's own pull requests, with its own approval |
| #1305 goes past three hours before 15 candidates | Add a limit to the skill |
| Handwritten guidance does as well as the profile in #1302's later comparison | Prefer an interview, since it's simpler |

### What was read, and what wasn't

1. Each number about an outside source was checked against the paper, its abstract, or the project's own file. We reproduced none of them.
2. The maintainer supplied a separate review of outside tools. It was written against `cd9cc464`, before the last skill edit. We used it to find sources, and checked each claim we kept.
3. "Time drift in source code authorship" couldn't be opened, so nothing here rests on it. "From Commits to Cognition" couldn't be matched to a published paper.
4. "7 Dimensions of software change patterns", which the first session listed as unread, is now in the research index.
5. No real history was read.

## Session 2026-12-30, after the profile was used

- Verdict: inconclusive
- Scope: four sessions in which a coding agent worked with or without the profile that C116 saved. The skill is still the one at `42164a88`.
- Detail: [the results](https://github.com/aamarin/wfctl/blob/bafd4fc7/1438-history-analysis-skill/test-plan.md) under "Run 3" and "Run 4".

**We still recommend keeping the skill as it is.** In both comparisons, the agent with the profile followed a confirmed rule, and the agent without it didn't. The verdict stays `inconclusive` because each comparison is one pair of sessions on a small made-up project, and nobody has measured whether the profile helps a developer.

### Coverage

| Row | What is checked | Status |
| --- | --- | --- |
| W | Whether an agent applies the profile correctly, and whether that helps a developer | Resolved for the first part, on made-up projects and with the limits below. #1302 plans the second part |

### What the four sessions show

| Rule | Where it applies | Where it shouldn't matter |
| --- | --- | --- |
| Pass today's date in | Followed with the profile, and not without it | The agent also applied it to a command that prints today's date, where we expected it to leave the rule out |
| Keep a calculation separate from the code that reads its input | Followed with the profile, and not without it | The agent used the confirmed exception for small scripts, and explained its scope correctly |

The four sessions cost $0.86 in total, as API-price equivalents.

**An exception has to be in the rule for an agent to use it.** The date rule says "Except: none given", and the agent applied it as written. The other rule names its exception, and the agent used it. That fits the first of the two corrections we held back, but it's one case each way.

**The agent carried an idea over to something new.** Asked to pick a loan at random, it had the caller pass in the random generator, and said that the profile doesn't mention randomness. This is the agent's inference from the approved description of how the developer splits a problem. No developer confirmed it, so it can't go in a profile.

### What this changes

The earlier session said that we'd make the first correction and repeat C116 if T034 applied a rule where it doesn't belong. We recommend against that now. The command that prints today's date was a poor test, since the saved rule covers it as written, and the second comparison shows that the agent respects an exception it can see. The correction is still worth making before anyone relies on a profile with a known hazard, and #1305 can show how often one comes up.
