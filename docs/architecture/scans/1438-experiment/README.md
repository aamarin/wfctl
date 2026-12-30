# Experiment for #1438's evaluation

These are the made-up histories, the two throwaway scripts, and the results behind `../1438-evaluation.md`. Every person, company, and change in them is fictional. Nothing here is part of wfctl, and the skill in #1438 doesn't have to reuse any of it.

| File | What it is |
| --- | --- |
| `first_history.sh` | Builds the first history: 14 changes, two pull requests, and one Gerrit change. Most commits explain themselves |
| `harder_history.py` | Builds the harder history: 31 changes and two pull requests. Messages are one or two words, so the patterns show only in the code |
| `answer-key.md` | What the harder history contains, written before any agent read it |
| `inventory.py` | Lists the changes, and finds copies, layout-only changes, coauthors, and files with an ownership notice. It writes each change to its own file and leaves out the files it withheld |
| `check_evidence.py` | Checks that each quote is in the change it cites, and that the change is allowed to count |
| `runs/` | What the agent wrote with the recommended method, unedited |

## Run it again

```bash
python3 harder_history.py /tmp/ines
python3 inventory.py /tmp/ines /tmp/ines/changes '[["almanac","ines@example.test",""],["billing","ines@example.test","2024-01-01"]]'
```

Both builders delete the folder you give them before they build, so give them one that's new or empty.

Each entry gives a project, the developer's address, and the date they started using AI there. An empty date means they never did. The agent then works from `changes/` and `exports/` with the instructions below, and the last script checks what it wrote:

```bash
python3 check_evidence.py /tmp/ines/changes /tmp/ines/private /tmp/ines/exports
```

Running an agent costs money. The histories and both scripts are free to run.

## The instructions the agent followed

> 1. Read every change in date order, and every review in exports/. Note a pattern only where I had a real alternative and the opposite choice would have changed what the code does, what a name means, or which part is responsible. If the opposite would only look different, or the choice is just the simplest thing to write, it isn't a pattern.
> 2. For each pattern, go back through all the changes again and look for every time the same situation came up, including the times I did something else or left it alone. Look for the contrary cases as hard as for the supporting ones.
> 3. Say what else could explain it: a colleague, an AI, a reviewer, a written rule, a tool, or a new requirement. A change that a reviewer or a written rule asked for doesn't count for me. Neither does a copy, a layout-only change, a change with a coauthor, or one from the AI-assisted period.
> 4. Give each pattern one result: steady, changed over time (with the date), depends on a condition (name it), mixed, or explained by something else. If no condition explains the difference, it's mixed.
> 5. Propose a candidate only when it's steady, changed over time, or depends on a condition, and at least three separate changes of mine support it. Ask about anything with fewer. Never propose one from a mixed pattern.
> 6. Write each candidate as one instruction that says when it applies. Leave out any detail the evidence doesn't show, or mark it 'inferred'. Give the count for and against, the strongest other explanation, and what would go wrong with the opposite choice.
> 7. A commit message or a comment can't confirm anything for me. Nothing here shows who typed the code either, so ask me.

The rules in steps 3, 5, and 7 stand in for #1371's procedure, which isn't approved yet. The skill will use that procedure instead of this wording.
