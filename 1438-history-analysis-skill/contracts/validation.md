# Contract: the validation case and its scoring

## The nine runs, in order

The maintainer approved this list as a plan on 2026-12-29. Starting any of them needs their separate approval.

| Run | What it does | What it shows | Cases |
| ---: | --- | --- | --- |
| 1 | A second developer runs the made-up example, following only the usage guide | The guide is enough. The protection holds for the actual agent, its session stays in `run/agent/`, and it's gone afterward | C51, C54, C98 |
| 2 | A separate agent writes the independent case and its key | The case is independent. The key's fingerprint is committed next | C53 |
| 3, 4 | Two analysis runs on the first developer | Correct candidates, questions, misses, and wrong interpretations, twice | C53 |
| 5 | One analysis run on the second developer | Little history gives no candidates | C53 |
| 6 | An agent grades the results | Whether each statement means the same as the key's | C53 |
| 7 | A coding task inside a rule's scope | The agent follows the rule, and brings back nothing the old framework required | C52 |
| 8 | A coding task outside every rule's scope | The agent applies none of the rules | C52 |
| 9 | The first task, with the personalized skill off | Nothing from it appears | C52 |

After run 1, stop. If it passed, record the evidence in the agent's entry in `_agents.py` through a reviewed commit. Until then, `analyze` refuses that agent on anything but the made-up example, so runs 3 to 5 can't start. If it failed, nothing else runs, and the result goes to the maintainer.

There are no runs on the two histories from the research. The first version refuses most of their projects, since other people wrote in them, and what's left has too few choices for any pattern. As a result, we can't say whether the new questions about reasoning find fewer patterns than the research did.

## The answer key

The case writer produces two made-up developers. The key lists every planted item:

| Developer | Item | How many | What the method should do |
| --- | --- | ---: | --- |
| First | Findable coding preference, with at least three independent choices | 5 | Propose it |
| First | Findable reasoning, with the same reason given in at least three decisions | 2 | Propose it |
| First | Needs the developer: a reason given once, no reason, two examples, and a piece whose message suggests it was copied | 4 | Ask, and propose nothing |
| First | Not a preference: a formatter, a written guide, a choice an old framework required, a habit copied from a tutorial, and a contradictory pattern | 5 | Propose nothing |
| Second | Too little history for any rule | - | Propose nothing |

Every project in the case has only the developer's own work, dated before January 1, 2023, with no AI help. Projects that should be left out are tested in code, so they aren't in this case.

The writer also gives each made-up developer's answers, such as what they wrote, what required a choice, and whether a rule still holds. Whoever runs the case gives those answers when the agent asks, and adds nothing to them.

Each item has an ID, a one-line statement, and the changes that show it. The writer gets this table and never sees the method, its results, or the earlier histories.

## The scoring

1. A script reads the candidates and questions from the finished report, since nothing else is left after a run. It matches each one to key items by the changes they cite.
2. The grading agent judges only the meaning: whether the statement matches, and whether it adds a scope or reason that isn't there.
3. The script gives each findable item one result, in this order: wrong interpretation, correct candidate, question only, missed.
4. It lists every other candidate as a wrong interpretation, and every place the script and the agent disagree, for the maintainer to read.

## The report

One table for each run, with coding and reasoning in separate rows:

| | Correct candidates | Questions only | Missed | Wrong interpretations |
| --- | ---: | ---: | ---: | ---: |
| Coding preferences (5) | | | | |
| Reasoning (2) | | | | |

Descriptions of how the developer thinks aren't scored, since only a real developer can say whether one is right. Two more lines give the items that needed the developer and were left open, and the total number of questions. The questions never go into the first column.

## The bar

A run on the first developer passes with at least 4 of 5 coding preferences and 1 of 2 reasoning patterns as correct candidates, and no wrong interpretation proposed as a candidate. The second developer's run passes with no candidates. Before typing `save`, whoever runs the case checks two things in `run/`, since it's deleted afterward: the prepared material holds nothing that should have stayed behind, and the agent's session shows it read nothing outside that material.
