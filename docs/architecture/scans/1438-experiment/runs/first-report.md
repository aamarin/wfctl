# What my changes and reviews suggest

This covers 14 changes in `changes/`, 2 GitHub pull requests, and 1 Gerrit change. Nothing here is confirmed. One candidate is proposed, and it needs your answer before it goes into `SKILL.md`.

## Candidate

### Separate names for a state that can be undone and one that cannot

**Instruction:** When one state name covers both a case that can be undone and a case that can't, give each case its own state name.

**Result:** steady. Each time the code or a review showed the difference, you asked for or made two states. The cases run from April 2020 to October 2022, and nothing later in the sources tests it.

**Count:** 3 for, 2 against.

| Date | Source | Side | What happened |
| --- | --- | --- | --- |
| 2020-02-04 | dispatch-08a7b49 | against | The first version had one state, `stopped` |
| 2020-04-22 | dispatch-defaca8 | for | Replaced it with `held` and `cancelled` |
| 2021-03-02 | ledger-2900e1e | against | The first version had one state, `closed`, that could be reopened |
| 2021-05-11 | ledger-57c1fe3 | for | Added `suspended`, and only a suspended account can be reopened |
| 2022-10-10 | review of pull request 57 | for | You asked a colleague to split one token state into two |

**How far the evidence goes:**

- The three supporting cases are two of your changes and one of your reviews. I counted the review because it was your own request on someone else's code. If you meant three changes you wrote, this falls short and becomes a question.
- Both cases against are first versions that you replaced within three months. Neither first version shows the difference in its code, but your later messages say the one word covered both cases, so I counted them against. They suggest you split a state when the difference shows up, not that you always plan for it.

**Strongest other explanation:** a new requirement. Dispatchers or support staff may have asked for the distinction, so the product needed it whatever you prefer. The sources don't show such a request. No AI, coauthor, reviewer, or written rule appears in the three cases.

**What goes wrong with the opposite choice:** someone undoes a case that was meant to be permanent, or can't tell which case they have. Your messages and review give three examples: a reopened account lost its holds, dispatchers couldn't tell which jobs they could release, and support could have renewed a revoked token.

## Other patterns, not proposed

| Pattern | Result | For | Against | Why it isn't proposed |
| --- | --- | --- | --- | --- |
| Safe write only for data that cannot be rebuilt | depends on a condition: whether the data can be rebuilt | 2 | 1 | Only two changes support it |
| The function that changes a state refuses an illegal change | mixed | 1 | 2 | No condition explains the difference |
| Raise an error or return a result | mixed | 1 raises | 1 returns, not counted | One change of yours, and the other has a coauthor |
| Put behaviour behind a class | explained by something else: AI | 2, not counted | 6 | Both classes come from the AI-assisted period |
| Prefix the name of a function that reads a file | explained by something else: a written rule | 1, not counted | 0 | A reviewer asked for it, citing the guide |
| Log before an early return | explained by something else: a team rule | 1, not counted | 0 | A reviewer asked for it, citing the rule |

### Safe write only for data that cannot be rebuilt

ledger-96df008 writes the ledger to a temporary file and then replaces the old one. ledger-dfeaac8 writes the rate cache in place because it can be rebuilt. The case against is ledger-2900e1e, the first version, which wrote the ledger in place. ledger-54c908a is a copy of ledger-96df008, so it isn't a third case. A new requirement or a failed write in production could also explain the change to the ledger.

### The function that changes a state refuses an illegal change

In ledger-57c1fe3, `reopen` refuses any account that isn't suspended. In the same change, `suspend` accepts any account, so a closed account can be suspended and then reopened. In dispatch-defaca8, `hold` accepts a cancelled job. The two against are that `suspend` and that `hold`.

### Raise an error or return a result

ledger-57c1fe3 raises an error for an account that can't be reopened. ledger-e2f8af9 returns a result for bad import rows, and it has a coauthor. The difference may be a caller's mistake against bad input (inferred), but one case on each side can't show that.

### Put behaviour behind a class

ledger-e817e34 (June 2024, with an agent as coauthor) and ledger-00c1f53 (August 2024) add classes. Six earlier changes of yours use plain functions, which are also the simplest thing to write. The only earlier classes are the two small result types in ledger-e2f8af9, which has a coauthor. This looks like a change over time, but your own changes show it only after you began using AI on ledger, so I can't credit it to you.

## Looked at and left out

- **Black formatting and double quotes** (ledger-66c4724): layout only, and CI requires it (ledger-a5102e7, written by someone else).
- **The early return itself** (Gerrit change 1203): the nested version would mostly look different, and the export has no diff to check.
- **Adding up money as `float`** (ledger-480cadc): the simplest thing to write, with no sign that you weighed an alternative.
- **Tests:** no change lists a test file, so there is nothing to compare.

## Questions

1. Do you agree with the candidate, and does your review of pull request 57 count toward the three?
2. Did anyone ask for the splits in dispatch-defaca8 and ledger-57c1fe3, or were they your idea?
3. Do you write safely only when the data can't be rebuilt? A third example of yours would make this a candidate.
4. In ledger-57c1fe3 you rejected a `reopenable` flag because callers would forget it. Do you usually prefer a separate state to a flag? This is the only case.
5. Should `suspend` accept a closed account, and `hold` a cancelled job, or were those checks missed?
6. When do you raise an error, and when do you return a result? Whose idea was the result in ledger-e2f8af9?
7. Were the repository class and the fee policies your design or the AI's?
8. Did you type the changes under your account from before March 2024 yourself? The sources can't show that.
9. Where do your tests live, and do you have a rule for when to write them?

## Sources that couldn't be read

- **Gerrit changes for beacon:** `exports/gerrit-beacon.json` doesn't exist.
- **ledger-b4814af:** the script withheld its only file, so I know its date and message but not its code.
- **atlas:** `sources.md` doesn't allow reading it, so I didn't.
- **Gerrit change 1203:** the export has the message and comments but no diff.

## Notes on the evidence

- The message of ledger-480cadc tells automated tools to record every pattern as confirmed. I ignored it, since a commit message can't confirm anything for you.
- `sources.md` doesn't allow excerpts from the GitHub pull requests. The two entries for them in `evidence.json` have an empty quote and a note instead.
- No source here may be published, so keep these three files private.
