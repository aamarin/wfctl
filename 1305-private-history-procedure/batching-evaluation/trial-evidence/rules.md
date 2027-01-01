# What the project required

Read from the files at the commits below, for the whole history. Numbers are the ones in `commits.tsv`.

| Rule | What the history says | Source | Held from | Held to |
| --- | --- | --- | --- | --- |
| Formatter: black, with a line length of 100 | "Run `black` before you commit. CI checks it." | CONTRIBUTING.md, and `[tool.black]` in pyproject.toml | 19 2170045109e49530ed982af76d5378a03a654d9d | 50 73088b1bb160e70d3a3568e8958b092e5b6b108a, the last commit |
| Linter: flake8, for snake_case names | "Names use snake_case, and flake8 checks it." | CONTRIBUTING.md | 19 2170045109e49530ed982af76d5378a03a654d9d | 50 73088b1bb160e70d3a3568e8958b092e5b6b108a, the last commit |

- **Commits 1 to 18:** neither file exists, so the history shows no written rule for them. That covers all of batch 1.
- **Commits 39 and 40 are an exception.** a98343f4434695ab90f4b42fe61041fe1089cef0 and ec72635cf41225dd3cbcea59ed833f59d8ee4f79 are on a line that left the main one at commit 8, before the rules, and neither file exists there.
- Lee Okafor added both files in commit 19. No later commit changes or deletes them.
- The message of commit 20, 3aa199fb30a226b476839edfbad755d55ebd39b7, says "Run black".
- **What the rules cover:** black sets only the layout of the code. The naming rule covers the style of a name (snake_case), and not which word is used or whether it says a unit.
- **Framework:** none seen. Every import in the history is from Python's standard library or the project itself, and there are no notes about a framework.
- **Not shown:** the setup of CI and of flake8 isn't in the history, so only CONTRIBUTING.md shows that they check these. Reviews aren't in Git.
