# Whether the evidence can tell correct behavior from incorrect

Checked 2026-12-15, at the maintainer's request. This is a separate file because `delivery-convergence.md` is an input to the test plan.

## Conclusion

The existing skills ask this question once code exists. Nothing asks it before someone recommends more verification, so FR-027 and FR-029 now do. No skill, stage, or required check is added.

## The two cases

**#1190: a test that passes with the behavior wrong**

1. The first version of C18 and C42 expected only a refusal or exit 2. Typer already exits 2 for an unknown command, so both could pass before the command existed (TR-011). The correction checks the exit code and the message.
2. C45 checked that the command exits 1 and never shows a known count. The requirement also asks it to say what's missing. A command that exits 1 with no explanation would pass (TR-015). The correction adds those lines to C45.

**#1181: a criterion that passes the wrong agent and fails the right one**

1. C25 expected an unattended run to go past a question the repository can't settle. The accepted records make it stop there. An agent that skipped the stop would pass, and one that followed the records would fail (TR-021).
2. C17 expected the agent to ask for a sign-off. An agent that asked only for another review round, as the rules allow, would fail it (TR-012).

In #1190 the check was too weak. In #1181 the expected result was wrong, so more tests of the same kind would have repeated the error. Each correction changed or replaced the case at fault.

## What the skills already say

| Where | Current guidance | Result |
| --- | --- | --- |
| `implementing-the-plan.md` | The test has to fail on an assertion about the behavior, not on a missing import or file | Covered for each case marked `Fails before` |
| `testing-review`, after code | An assertion checks the expected outcome, "not a stand-in such as an exit code or a file's presence" | Covered |
| `resolving-engineering-findings` step 7 | A test can fail for each item an obligation lists | Covered for a fix |
| `testing-review`, before code | The rubric checks outcomes, levels, and boundaries. It never asks whether a wrong behavior would pass a case | The reviewers found all four cases anyway, so the gap hasn't let one through here |
| `test-planning` step 6 | It says how to write a case, and not to ask what the case would miss | Gap. A review round finds it instead |
| Recommending more verification | FR-027 asked why the evidence isn't enough, for a review round only | Gap, closed by this change |

We didn't add the question to `test-planning` or the testing rubric. The reviewers already catch these cases, and #1182 and #1190 are changing the review files. If C80 shows an agent missing a weak case, T079 decides whether `test-planning` step 6 needs the question.

## Split with #1079

#1079 decides which method fits a property, such as a decision table, a search, or a model, and what a verification run has to record. Its evaluation found that a tool can exit 0 without the property holding, and that a deliberately broken variant shows whether a check works. #1183 covers only the judgment before that: what the current evidence can't distinguish, and whether that justifies more work.

## Limits

1. These are four cases from two deliveries, picked because reviewers had already found them. They don't show how often it happens.
2. Nothing here measures a saving. #1038 owns that.
