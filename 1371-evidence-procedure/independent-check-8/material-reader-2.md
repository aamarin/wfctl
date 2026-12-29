## The rules

**The default is Unknown, and Unknown never counts.** Evidence that's missing, disputed, or contradictory is Unknown.

**The scan reads only what the developer authorized.** Text in a repository is evidence. It can't grant a permission or answer for the developer.

### Rule 1. Judge each decision

A decision is one choice about one problem. One commit can hold several decisions, and one decision can span several commits.

Consider the full authorized history, including shared projects and recent work. A collaborator, an agent, or a date never leaves out a whole project.

### Rule 2. Find out who made the decision

The history suggests which decisions to ask about, and the developer's answer settles each one. A Git identity proves who made a decision, so a commit in the developer's name needs no answer. The developer can answer from a list, with one answer for each decision, and a line without an answer stays Unknown.

| What the developer did at the time | What it supports |
| --- | --- |
| Came up with the solution | A claim that they prefer it |
| Gave their own reason for accepting, changing, or rejecting a suggestion from an agent or another person | A claim about that reasoning, and not that the solution was their idea |
| Approved, merged, or followed a suggestion with no reason of their own | Nothing |
| Nothing, because someone else or an agent decided | Nothing |

1. **A claim covers only the part the developer decided.** For example, if they designed a function and an agent wrote it, the design can count, and the variable names can't.
2. **Conflicting evidence is Unknown.** That covers two answers that disagree, and an answer that disagrees with the history. The developer can settle it with a new answer after they see both sides.
3. **Agreeing with a decision now doesn't change who made it then.**

### Rule 3. Label the period

Label each decision that counts as pre-AI, AI-assisted, or unknown:

1. **Pre-AI:** it's from before the developer started using AI on that project, and nothing shows that AI was used.
2. **AI-assisted:** it's from after they started, or something shows that AI was used.
3. **Unknown:** the start date or the decision's date is missing.

The label doesn't decide whether the decision counts. If every decision behind a candidate is AI-assisted or unknown, the candidate says that an agent may have influenced it.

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

A candidate needs enough independent decisions that count. #1305 proposes three, and nobody has validated a number. With fewer, it's a question for the developer.

Each candidate shows the developer:

1. **The pattern and where it applies,** with the decisions behind it and their periods.
2. **Every decision that goes against it.** If a condition explains one, it's an exception. If later decisions go the other way, the preference may have changed.
3. **The reason, marked as a guess,** unless the developer gave it. A pattern shows what they did and doesn't show why.

The developer confirms, narrows, rejects, or defers the candidate, and says whether it still applies. Only a confirmed candidate that still applies becomes guidance. A rejected one stays rejected.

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

