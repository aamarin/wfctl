# Rules, criteria, and examples to judge

## What the rules are for

A skill will scan a developer's Git history, find the developer's own engineering decisions, and write private guidance, so that agents write software that developer can understand, maintain, debug, and extend. These rules say which decisions are the developer's and what they can support.

## Acceptance criteria for the rules

1. Apply attribution to individual decisions across authorized history. A collaborator or a date does not disqualify a whole project. A Git identity alone does not prove who made a choice.
2. Distinguish original decisions, the developer's independent reasoning about an AI suggestion, and work by others or agents. Approval alone does not establish a preference. Keep pre-AI and AI-assisted evidence distinguishable.
3. A coding claim cites the relevant change. Separate distinct decisions in one commit. Repeated copies, mandated conventions and changes without a meaningful alternative do not count as independent choices.
4. Treat disputed authorship, missing support and contradictory answers as Unknown. Do not count them. Show how exceptions and changed preferences affect a candidate. The developer confirms whether guidance still applies.
5. Check the written rules against synthetic examples with expected outcomes, including a mixed-author project and contradictory answers. Demonstrate that an incorrect attribution fails the check. Have an independent reader check the results.

Collecting evidence, screening for secrets, isolating an agent, deleting a run, and managing saved profiles over time are deliberately out of scope and tracked elsewhere.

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

1. **Pre-AI:** it's from before the developer started using AI on that project, and nothing shows that AI was used.
2. **AI-assisted:** it's from after they started, or something shows that AI was used.
3. **Unknown:** the start date or the decision's date is missing, and nothing shows that AI was used.

The label doesn't decide whether the decision counts. If more than half of the decisions behind a candidate are AI-assisted or unknown, the candidate says that an agent may have influenced it.

### Rule 4. Leave out what wasn't an independent choice

A decision counts only if all of these hold:

1. **It had a realistic alternative.**
2. **Nothing required it,** such as a formatter, a project rule, a framework, or a reviewer's instruction.
3. **It isn't a copy.** A cherry-pick, a backport, or a copied file is the same decision as the original. Generated and vendored code isn't a decision.
4. **It doesn't simply follow from an earlier decision** that already counts.

If the history doesn't show whether one of these holds, ask the developer. Without an answer, it's Unknown.

### Rule 5. Cite the change

Each decision names the commit or review comment that shows it. A claim about code needs the code. A message alone supports only the reasoning it states.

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

