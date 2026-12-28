Close the last gaps in the rule for closing issues on evidence

## Goal

An agent that closes an issue or an epic gets the same rule from every shipped file, and a test fails when one of them leaves the condition out.

## Context

The branch for #1147 tells agents to close an issue only when every criterion and the goal have evidence, or the maintainer accepted the gap. The last review of that branch found three places where the rule is incomplete. They share one cause: the rule is repeated in several files, and the copies don't fully agree.

1. **The epic rule leaves out an accepted gap.** Both PR templates, the delivery plan template, and `issue-grouping-patterns.md` close a parent epic only when every criterion and the goal have evidence. If the maintainer accepted a gap, an agent would still leave the epic open. The commit check in `opening-a-change` leaves it out too, so an agent could reword a commit that may close its issue.
2. **The PR body can be wrong about a pushed commit.** If a pushed commit has a closing keyword, `opening-a-change` Step 6 tells the agent to warn the maintainer that the merge will close the issue. It doesn't say to correct the PR body, which still says "Part of".
3. **The test misses a second place in the same file.** `test_every_shipped_file_that_shows_a_closing_keyword_gives_the_condition` passes a file that gives the condition anywhere. It wouldn't have caught the gap in `issue-grouping-patterns.md` that the second review round found, although its docstring suggests it would.

The first two leave an issue open or misdescribed, and neither closes one too early.

## Visualization

No drawing: these are wording fixes and one test, and a drawing would repeat the list above.

## Scope

Covers:

1. The epic rule in the four files, and the commit check in `opening-a-change`.
2. The PR body when a pushed commit will close the issue.
3. The test, or its docstring.

Doesn't cover:

1. A new check or gate on closing keywords.
2. Whether a live agent follows the wording, which stays on #1147.

Depends on the PR for #1147 merging first, since that branch adds the text this issue corrects.

## Decisions and constraints

- Verified: the four epic rules and the commit check leave out the accepted gap (branch `1147-delivery-replay` at 107812db, 2026-12-28).
- Verified: the test passes a file that has "Part of" anywhere in it (same commit).
- A change to the shipped PR template also updates `CURRENT` in `wfctl/install/_pr_template.py`. If a release has shipped the #1147 template by then, its hash moves to `SHIPPED`.
- The agent doing the work chooses between checking the text around each closing keyword and correcting the docstring.

## Acceptance criteria

- [ ] Each epic rule and the commit check allow a gap the maintainer accepted. Verified by a test that reads all five places.
- [ ] `opening-a-change` tells the agent to say in the PR body that the merge will close the issue, and who reopens it, when a pushed commit has a closing keyword. Verified by a test on that section.
- [ ] The test for shipped files fails when one place in a file closes an issue with no condition and another place gives it, or its docstring says it can't find that. Verified by running it on such a file, or by reading the docstring.

## References

- #1147: the rule, and the evaluation that led to it.
