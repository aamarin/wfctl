# Testing review: Correct the evaluation with the dry run's results, and put the tested steps in the guide

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 425ecdbddc971daead5d0fe10c835dffc553c32c | test plan |
| agreed-scope.md | 142f19cbe83c559ae8bed1cc9880a5bc3bafe2b9 | issue |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| exceptions/spec.md | 09b36db4def4dc0048bf74d86eec49c56ae40144 | no-spec reason |

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: re-review of 9e019bb630b6b21f06fbad4460f58aa70d6d83e8 after the refinement
- Context: fresh
- Rubric: the cross-references; requirement and risk coverage and expected outcomes over the stated obligations; the walkthrough rule; failure families P1, P2, P3, P4, and P7; completion criteria; each claimed exemption against the policy's conditions

## Findings

### TR-001 · BLOCKER · fixed

- About: O9, C1, P1
- Evidence: test-plan.md § Obligations O9 lists the folders that must not print `OK to start`: "when a file differs, is added, or is missing, when either folder is or holds a symbolic link, or when a file is a hard link". agreed-scope.md, "The check before each session", also says "The first line fails if both paths lead to the same folder". No obligation, case, or P1 row in test-plan.md names that condition.
- Why it matters: only the first line of the check (`test ! ... -ef ...`) catches one folder given as both the approved and the private folder. A folder compared with itself has no difference and needs no link in it. A guide that drops that line would pass every change C1 lists, and a developer whose two paths reach one folder would get `OK to start`.
- Response: fixed. O9, which C1 shows, now says the check doesn't print `OK to start` "when both paths lead to the same folder, directly or through a linked parent folder", and the P1 row names both forms.

### TR-002 · BLOCKER · fixed

- About: O1, O2, O3, O4, O6, O8
- Evidence: test-plan.md § Obligations marks these six `exemption claimed`, each with a reason such as "not delivered here. #1305's run shows it". testing-policy.md grants one exemption, for "A change with no runtime or agent-facing effect", which needs "no additional behavioral test". It grants none for a criterion that a later run or PR delivers. test-plan.md § Policy says itself that "A row marked `exemption claimed` isn't evidence that its criterion is met".
- Why it matters: wfctl counts `exemption claimed` as covering a criterion, so `wfctl scope check` prints `8 of 8 agreed criteria have an obligation in the test plan` while AC1 - AC4, AC6, and AC8 are shown by nothing in this plan. The check that should report them as open reports them as covered.
- Response: fixed. O1 - O4, O6, and O8 are now `escalated` under E1, which names the maintainer and says what the PR does until then, and § Policy says of the exemption that "No criterion claims it."
- Decides: maintainer

### TR-003 · MAJOR · open

- About: O7, C2, AC7
- Evidence: test-plan.md § Obligations O7 expects only that "A session started without `--add-dir`, as the guide says, doesn't list the skill". AC7 in agreed-scope.md reads "They can run a session without the skill, and another project isn't affected." The dry run comment (8265188002) reports a second session without the skill and no session in another project.
- Why it matters: nothing shows the second half of AC7, so every case could pass while the steps leave something that another project picks up.
- Response: add "a session in another project doesn't list the skill" to O7, and have C2 start one.

### TR-004 · MAJOR · open

- About: O5, C2, AC5
- Evidence: test-plan.md § Obligations O5 expects "`OK to start` and a session that lists the skill". AC5 in agreed-scope.md reads "They can invoke it in a project they choose with what Claude Code already has, with their normal settings."
- Why it matters: a listed skill hasn't been invoked. C2 could pass with a guide that gives the wrong command to type, or gives none, and it could run with settings that aren't the developer's normal ones.
- Response: have O5 and C2 type `/personal-coding-skill` as the guide prints it, see the skill's text load, and use normal settings.

### TR-005 · MAJOR · open

- About: O5, C2
- Evidence: test-plan.md § Cases C2 says "follow only the guide's steps with a made-up skill and Claude Code". No obligation says the guide tells the developer how to answer the trust question. Issue comment 8265188002: "Claude Code asks whether to trust the added folder, and \"No, start without it\" is selected by default. Pressing Enter right away starts a session without the skill."
- Why it matters: if C2 reuses a folder path Claude Code already trusts, no question appears, and C2 passes with a guide that never says to pick "Yes, add it". A new developer would press Enter and get no skill.
- Response: have O5 expect the guide to name the choice "Yes, add it", and have C2 use a private folder that Claude Code hasn't trusted before.

### TR-006 · MAJOR · open

- About: C3, the report's corrections
- Evidence: test-plan.md's title says "Correct the evaluation with the dry run's results", and § Assumptions takes those results from issue comment 8265188002. Its only obligation about the report, O10, expects "the same check and the same order of copies". That comment says "Still open here: correcting the report and the guide with these steps", and comment 8263272682 gives "Two details to add to the evaluation the next time it changes".
- Why it matters: the report is the larger part of this change. It could leave out the dry run, keep row L saying the trust question was deferred, leave out the two details, or claim more than one session of each kind showed, and C1 - C3 would all pass.
- Response: add an obligation that the report's dry run section, row L, and the two earlier trial details match those two comments and claim no more than they do, and have C3, or a second review case, read them side by side.

### TR-007 · MINOR · open

- About: C1, P9
- Evidence: test-plan.md § Failure families answers P9 with "The guide says to delete both folders before making them again", and no case shows that step. agreed-scope.md says "After a revision, both are deleted and made again."
- Why it matters: the guide could leave the step out. `cp -r` onto a folder that exists copies into it, so a developer who revises the skill would not get the folders the guide describes.
- Response: have C1 remake both folders after changing the text, using the guide's commands, or name the step in what C3 reads.

## Disagreements

The first review of this issue, on the first PR's plan, read `exemption claimed` on undelivered criteria as something to note rather than a gap. The second read it as a claim outside the policy's conditions (TR-002), since that plan carried the same rows again and the coverage line counted them. The refinement removed the claim.
