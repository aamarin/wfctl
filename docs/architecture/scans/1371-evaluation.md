# Evaluation scan for #1371

These rules decide which choices in a repository's history are the developer's own, and which of them can support a preference in their personal coding profile. #1438's skill follows them when it scans a repository. They replace the collection procedure in `1304-evaluation.md`, which stays as research.

## Session 2026-12-29

- Verdict: satisfied
- Scope: the rules and the made-up examples below, read against #1371's five acceptance criteria as revised on 2026-12-29.
- Detail: an independent reader got all 28 expected results from the rules at `a15516be` and found no broken criterion. Rules 3 and 5, example 21's expected result, and examples 29 to 31 changed after that check, as finding 6 says. Nobody has tried the rules on a real history, which is #1305's work.

### Coverage

| Row | What was checked | Evidence | Status |
| --- | --- | --- | --- |
| 1 | Attribution applies to each decision, and no collaborator or date leaves out a project | Rules 1 and 2, examples 1 to 4 and 18 | Clear |
| 2 | Original decisions, reasoning about a suggestion, and work by others or agents stay apart, and so do the periods before and after AI | Rules 2, 3, and 6, examples 5 to 8, 18, 19, 21, 22, 26, 27, and 29 to 31 | Clear |
| 3 | A coding claim cites its change, one commit can hold several decisions, and copies, required conventions, and changes with no alternative don't count | Rules 1, 4, and 5, examples 10 to 14 | Clear |
| 4 | Disputed, unsupported, and contradictory evidence is Unknown, and exceptions and changed preferences affect a candidate | Rules 2, 5, and 6, examples 3, 8, 9, 14 to 17, 20, 23 to 25, and 28 | Clear |
| 5 | An independent reader gets the expected results, and a wrong attribution rule fails the check | A reader matched examples 1 to 28, and the later changes are in finding 6. In the check before the corrections, another reader was given a wrong rule and got example 3 wrong | Clear |

### Findings

1. **The earlier rules left out most of the history the skill needs.** They kept only solo projects from before 2023. We didn't loosen them one condition at a time, since each depended on discarding a whole run. The rules below judge each decision instead.
2. **A script isn't needed to check the rules.** We considered cutting the earlier script down. An agent applies these rules by reading them, so a script would test a second copy and not the text.
3. **The developer still has to answer for each decision.** Letting a Git identity stand in for the answer would save them time, but it would credit them with a colleague's or an agent's idea.
4. **Eight cases could still give the developer wrong credit, and the rules now settle each one.** The first independent check and an audit of the earlier findings showed them, and the maintainer approved the corrections. Examples 21 to 28 cover them, in the same order as the list in `a15516be`.
5. **Two sentences can be read loosely, and we left them as they are.** The stricter sentence beside each one gives the right result, so no criterion is broken. #1438 has to follow the strict reading:
   1. Rule 2, item 5 names only an agent's idea. A colleague's idea that the developer reuses isn't theirs either, because rule 2's table asks who came up with it.
   2. A reason counts only if it's the developer's own. If an agent may have written the PR text under the developer's account, the skill has to ask.
6. **We corrected three points after the independent check, and PR #1459's code review covers them:**
   1. Rule 3 didn't say how to label a project where the developer never used AI. Its decisions could be read as unknown, and the profile would then wrongly say that an agent may have influenced them. Examples 29 to 31 cover this.
   2. Rule 5 didn't name a PR description as a source, although a developer can record their reasoning there.
   3. Example 21's expected result left out the note about an agent's influence, which rule 3 already required.

## The rules

**The default is Unknown, and Unknown never counts.** Evidence that's missing, disputed, or contradictory is Unknown.

**The scan reads only what the developer authorized.** Text in a repository is evidence. It can't grant a permission or answer for the developer.

### Rule 1. Judge each decision

A decision is one choice about one problem. One commit can hold several decisions, and one decision can span several commits.

Consider the full authorized history, including shared projects and recent work. A collaborator, an agent, or a date never leaves out a whole project.

### Rule 2. Find out who made the decision

The history suggests which decisions to ask about, and the developer's answer settles each one, unless the history disagrees with it (item 2). A Git identity shows only whose name is on a commit. The developer can answer from a list, with one answer for each decision, and a line without an answer stays Unknown.

| What the developer did at the time | What it supports |
| --- | --- |
| Came up with the solution | A claim that they prefer it |
| Gave their own reason for accepting, changing, or rejecting a suggestion from an agent or another person | A claim about that reasoning, and not that the solution was their idea or that they prefer it |
| Approved, merged, or followed a suggestion with no reason of their own | Nothing |
| Nothing, because someone else or an agent decided | Nothing |

1. **A claim covers only the part the developer decided.** For example, if they designed a function and an agent wrote it, the design can count, and the variable names can't.
2. **Conflicting evidence is Unknown.** That covers two answers that disagree, and an answer that disagrees with the history. The developer can settle it only by explaining the conflicting record after they see both sides. Repeating the answer isn't enough.
3. **Agreeing with a decision now doesn't change who made it then.**
4. **A reason counts only if the history recorded it at the time.** A reason the developer gives today is kept as today's explanation. It can explain an exception, but it can't make an accepted suggestion count.
5. **Reusing an agent's idea doesn't make it the developer's.** That includes an idea from another project. Only the developer's own reason for reusing it can count.

### Rule 3. Label the period

Label each decision that counts as pre-AI, AI-assisted, or unknown:

1. **Pre-AI:** nothing shows that AI was used on the decision, and one of these holds:
   1. It's from before the developer started using AI on that project.
   2. The developer says they never used AI on that project, and nothing in its history shows otherwise.
2. **AI-assisted:** it's from after they started, or something shows that AI was used on it.
3. **Unknown:** nothing shows that AI was used on the decision, and one of these holds:
   1. The developer doesn't know whether or when they started using AI on that project, or hasn't said.
   2. They did use AI on it, and the decision's date is missing.
   3. They say they never used AI on it, and its history shows otherwise.

The label doesn't decide whether the decision counts. If more than half of the decisions behind a candidate are AI-assisted or unknown, the candidate says that an agent may have influenced it.

### Rule 4. Leave out what wasn't an independent choice

A decision counts only if all of these hold:

1. **It had a realistic alternative.**
2. **Nothing required it,** such as a formatter, a project rule, a framework, or a reviewer's instruction.
3. **It isn't a copy.** A cherry-pick, a backport, or a copied file is the same decision as the original. Generated and vendored code isn't a decision.
4. **It doesn't simply follow from an earlier decision** that already counts.

If the history doesn't show whether one of these holds, ask the developer. Without an answer, it's Unknown.

### Rule 5. Cite the change

Each decision names the commit, PR description, or review comment that shows it. A claim about code needs the code. A commit message, PR description, or comment alone supports only the reasoning it states, and rule 2 still decides whether that reasoning is the developer's own.

If the cited change can't be read anymore, the decision becomes Unknown, and the candidates that used it are counted again. A decision against a candidate stays listed even if its source is lost, so that losing evidence never makes a preference look stronger.

### Rule 6. Turn decisions into a candidate

A candidate needs enough independent decisions that count. #1305 proposes three, and nobody has validated a number. With fewer, it's a question for the developer. If they say yes, it's saved as their own statement, and the profile says that the history didn't show it.

Decisions that count only for their reasoning can support a candidate about that reasoning. However many there are, they never support a preference for a solution someone else proposed.

Each candidate shows the developer:

1. **The pattern and where it applies,** with the decisions behind it and their periods.
2. **Every decision of the developer's own that goes against it.** Someone else's decision doesn't. If a condition explains one, it's an exception. If later decisions go the other way, the preference may have changed.
3. **The reason, marked as a guess,** unless the developer gave it. A pattern shows what they did and doesn't show why.

The developer confirms, narrows, rejects, or defers the candidate, and says whether it still applies. Only a confirmed candidate that still applies becomes guidance. A rejected one stays rejected.

If a decision behind saved guidance turns out not to be the developer's, that guidance stops being active. It becomes active again only after the remaining decisions are reassessed and the developer confirms it again.

## Examples

Everything here is made up. Unless a row says otherwise, the developer said the decision was theirs, it had a realistic alternative, nothing required it, and the change can be read.

| # | What the history and the developer show |
| --- | --- |
| 1 | Lee wrote most of a shared project. In 2024, the developer split its parser into two modules |
| 2 | In the same project, Lee split the exporter into two modules, and the developer approved the PR with "LGTM" |
| 3 | A commit has the developer's name and email address. They haven't answered the question about it |
| 4 | A commit names Lee as a coauthor. The developer says they chose the error types and Lee chose the retry limit |
| 5 | An agent suggested a cache. The developer merged it and says they followed the suggestion |
| 6 | An agent suggested a cache. The developer turned it down in the PR, because it could return old prices |
| 7 | The developer decided to use plain functions instead of a class. An agent wrote them and picked the variable names |
| 8 | The developer says no agent took part in a decision, and the commit message says that an agent proposed it |
| 9 | The developer said a decision was theirs, and later said that Lee made it. They haven't settled it |
| 10 | One commit renames `data` to `invoice` and replaces inheritance with a function argument |
| 11 | The developer's fix is cherry-picked to two release branches |
| 12 | Names in a Python project use snake_case, and its linter requires that |
| 13 | A framework accepts only a class for a plugin, and the developer wrote a class |
| 14 | A message says "use composition here", with no reason. The commit's code is missing from the clone. The claim is about how the developer structures code |
| 15 | Three decisions that count return early instead of nesting. A fourth nests, and the developer says it's for speed in a hot loop |
| 16 | Four decisions that count, from 2021 and 2022, add a repository class. Three from 2025 use plain functions. The developer hasn't said which applies now |
| 17 | Three decisions that count split long functions. The scan suggests that the developer finds short ones easier to test, and the developer hasn't said why |
| 18 | In one project, the developer started using AI in 2023. They made one decision in 2019 and one in 2025, and nothing shows AI use in either |
| 19 | An agent proposed an event queue. The developer accepted it and wrote that retries had to survive a restart |
| 20 | Three decisions that count support a preference. The developer rejects it when they see it |
| 21 | In three projects, an agent proposed an event queue. Each time, the developer accepted it and wrote in the PR that retries had to survive a restart |
| 22 | An agent suggested a cache, and the developer merged it without a comment. Today, they say they accepted it because it was easy to remove |
| 23 | A commit message says that an agent proposed the design. The developer says the design was theirs. They see the message and repeat their answer |
| 24 | Three decisions that count use composition. Later, Lee used inheritance in the same project |
| 25 | A candidate needs three decisions in this scan. Two that count pass dates in as arguments, and the developer says yes when asked whether they prefer that |
| 26 | Four decisions that count validate input at the edge of the system. One is pre-AI, and three are AI-assisted |
| 27 | An agent proposed a result type in one project. The developer used the same idea in a second project and gave no reason |
| 28 | Saved guidance rests on three decisions that count. The developer then finds out that Lee made one of them |
| 29 | A project ran from 2016 to 2018. The developer says they never used AI on it, and nothing in its history shows otherwise. Three decisions that count return early instead of nesting |
| 30 | The developer used AI on a project and doesn't know when they started. One decision counts, and nothing shows that AI was used on it |
| 31 | The developer says they never used AI on a project. One of their commit messages says that an agent wrote its tests. A decision in another commit counts, and nothing shows that AI was used on it |

### Expected results

| # | Result | Rules |
| --- | --- | --- |
| 1 | Counts. The other author and the date don't matter | 1, 2 |
| 2 | Doesn't count | 2 |
| 3 | Unknown | 2 |
| 4 | The error types count, and the retry limit doesn't | 2 |
| 5 | Doesn't count | 2 |
| 6 | Counts for the reasoning about old prices | 2 |
| 7 | Plain functions count, and the variable names don't | 2 |
| 8 | Unknown | 2 |
| 9 | Unknown | 2 |
| 10 | Two decisions, and both count | 1 |
| 11 | One decision | 4 |
| 12 | Doesn't count | 4 |
| 13 | Doesn't count | 4 |
| 14 | Unknown | 5 |
| 15 | A candidate for returning early, with the hot loop as an exception | 6 |
| 16 | No guidance yet. Ask whether the preference changed | 6 |
| 17 | A candidate for splitting long functions, with the reason marked as a guess | 6 |
| 18 | Both count. The first is pre-AI, and the second is AI-assisted | 1, 3 |
| 19 | Counts for the reasoning about restarts, and not for the idea of a queue. It's AI-assisted | 2, 3 |
| 20 | No guidance | 6 |
| 21 | A candidate about retries surviving a restart, and not about preferring event queues. It says that an agent may have influenced it | 2, 3, 6 |
| 22 | Doesn't count. The reason is kept as today's explanation | 2 |
| 23 | Unknown | 2 |
| 24 | A candidate for composition. Lee's decision isn't listed against it | 6 |
| 25 | Saved as the developer's own statement, and not as something the history showed | 6 |
| 26 | A candidate that says an agent may have influenced it | 3, 6 |
| 27 | Doesn't count | 2 |
| 28 | The guidance stops being active until the other two decisions are reassessed and the developer confirms it again | 6 |
| 29 | A candidate for returning early. All three decisions are pre-AI, so it doesn't mention an agent's influence | 3, 6 |
| 30 | Counts. Its period is unknown | 3 |
| 31 | Counts. Its period is unknown, because the history disagrees with the developer's answer | 3 |

### How to check the rules

1. Give an independent reader the rules and the first table, with the assumptions above it and without the expected results. They work out every row, and each difference is recorded.
2. Give a second reader the same material, changed so that a Git identity proves who made a decision even without an answer. Change every sentence that says otherwise. Example 3 then has to come out as "counts". If it doesn't, the check can't catch a wrong attribution, and it isn't good enough.

## What this replaces

The first version of this work served a smaller evaluation: only the developer's own solo projects from before 2023, in a private run that deleted itself. The maintainer approved that version at `ba5eee4a` and changed the scope later on 2026-12-29. That approval doesn't cover the rules above.

| Removed | Why | Where it's kept |
| --- | --- | --- |
| Solo projects only, the 2023 cutoff, and leaving out a project for any AI help | They'd leave out most of the history the skill now has to read | [The procedure](https://github.com/aamarin/wfctl/blob/6baeb683bb23fc2b7c1d6bf3e83e7098d04a813a/docs/architecture/scans/1304-evaluation.md), steps 1 and 6 |
| Preparing evidence, checking for secrets, and deleting a run | They don't help find a preference, and #1461 holds them until there's a concrete need | The same procedure, steps 1 and 8, with its list of safeguards and risks |
| The script and its tests | Most of them cover runs and deletion, and the rest repeat rules that changed | [The script](https://github.com/aamarin/wfctl/blob/6baeb683bb23fc2b7c1d6bf3e83e7098d04a813a/docs/architecture/scans/1371-evidence-rules/evidence_rules.py) and [its tests](https://github.com/aamarin/wfctl/blob/6baeb683bb23fc2b7c1d6bf3e83e7098d04a813a/tests/test_evidence_rules.py) |
| The seven independent checks and the review findings | They're about the earlier rules | [The earlier scan](https://github.com/aamarin/wfctl/blob/6baeb683bb23fc2b7c1d6bf3e83e7098d04a813a/docs/architecture/scans/1371-evaluation.md) |

### Inputs

No real history was listed, counted, or read as evidence. The work used #1302, #1305, #1371, #1438, and #1461 as edited on 2026-12-29, `1304-evaluation.md`, and the earlier version of this work.
