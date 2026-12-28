# Testing review: Finish #986 with no new planning rule

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | cf25841fe9fab1722eb15775dc82d10ba6584ded | test plan |
| agreed-scope.md | 4de6545e5702da35b0acb2e42c6cc49b68033028 | requirements |
| issue #986 | 4de6545e5702da35b0acb2e42c6cc49b68033028 | issue |
| exceptions/spec.md | f809172f430d8c6fadead04444ca55433e21db69 | no-spec reason |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: re-review of 26f7e5649b43e2098ab7aaadf7778b5d108fda18 after the refinement
- Context: fresh
- Rubric: cross-references; requirement and risk coverage and expected outcomes over the stated obligations; the walkthrough rule; failure families P1, P2, P3, P4, and P7; completion criteria

## Findings

### TR-001 · BLOCKER · fixed

- About: Obligations, the maintainer's answer Q1
- Evidence: test-plan.md § Open clarifications Q1 says "keep the research report and its limitations". No obligation in test-plan.md § Obligations names the limitations, and C2 checks only that "The report's tables match the run, and its section for #1147 names the remaining gap".
- Why it matters: the report could be committed with its limitations cut or weakened, and every case and completion criterion would still pass.
- Response: Fixed. O5 names each limitation, sourced to Q1, and C3 reads the committed report for them. The draft report states each one, under findings 5 and 6.

### TR-002 · MAJOR · fixed

- About: O3
- Evidence: the issue's third criterion says "Feed any remaining gap into #1147". test-plan.md § Obligations O3 says "The report gives the remaining gap to #1147", and § Cases C2 checks only that the report's "section for #1147 names the remaining gap".
- Why it matters: a section in a report under docs/ doesn't show that #1147 receives anything, so the change could close #986 with #1147 never told of the gap.
- Response: Fixed. O6 states that #1147 gets a comment naming the gap and linking the report, marked `escalated` under E1, and the completion criteria require E1 to be answered. Nothing is posted yet, and whether this session may post is the maintainer's to decide under E1.

### TR-003 · MINOR · fixed

- About: C1, P1
- Evidence: test-plan.md § Failure families P1 says the issue number is something "any wording of the deferral would carry". A sentence such as "When the plan lists the callers, check that list instead" carries no number.
- Why it matters: C1 would pass with the deferral reworded, though O4's outcome would not hold.
- Response: Fixed. C1 compares the whole text of dimension 1 item 3, with nothing after it, and the P1 row says so.

### TR-004 · MINOR · fixed

- About: the walkthrough the testing policy requires
- Evidence: the testing policy says a change under wfctl/agents/ is one where the author "exercises what changed". test-plan.md § Policy and § Completion criteria say to install and check the installed file, but no case in § Cases does it, and the criterion reads only "installs the edited rubric".
- Why it matters: the check has no recorded expected result, so an install from the wrong wfctl could be read as done.
- Response: Fixed. C3 runs `uv run wfctl install-skills` and reads the installed `post-code-rubric.md`, whose item 3 has to match C1's text.

### TR-005 · MINOR · fixed

- About: Q1, "no new planning rule"
- Evidence: test-plan.md § Open clarifications Q1 says "finish #986 with no new planning rule". No obligation or completion criterion in test-plan.md states it.
- Why it matters: nothing a reader checks would catch an added planning instruction.
- Response: Fixed. O7 states that the deleted sentence is the only change under `wfctl/agents/`, and C3 reads that diff.

### TR-006 · MINOR · fixed

- About: C2, Assumptions
- Evidence: test-plan.md § Cases C2 says "run the example app", and § Assumptions says "The example app stands in for a real one". Neither says where the app is.
- Why it matters: a later reader can't rerun C2 to check the report against it.
- Response: Fixed. C2 copies the example app from the source under finding 1 of the report, and the draft report carries the files and the command to run them.

## Disagreements

The issue says "The fix belongs in `test-planning`" and agreed-scope.md records that text as agreed. The plan follows Q1 instead, which drops that fix, and scope-changes.md has no row for the change. This isn't a testing gap, since the plan cites the maintainer's answer.
