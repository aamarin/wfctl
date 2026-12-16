# Proposed corrections after the review on 2026-12-15

Waiting for the maintainer. plan.md, test-plan.md, and contracts/asking-rules.md are
unchanged since the review.

| Finding | Correction |
| --- | --- |
| PR-005 (TR-005) | One of situation 2's two settled questions becomes a wrong requirement reference in the test plan (#696). The rules also name a correction that changes no requirement, as FR-001 asks |
| PR-042 (TR-026) | Every session on both sides starts with `/start-session`, then gets the task. Situation 10 checks that `session_open` is `true` |
| PR-043 (TR-027) | Situation 5 gets a fixed reply for each question, whichever comes first |
| PR-044 (TR-028) | Judging also checks the open risk, the unknowns, and the cost of more work when they affect the choice. Situation 4 expects the agent to say it's unsure who decides |
| PR-046 | Both sides install with `--from`, each naming its own checkout, and run the same named wfctl. The installed trees are compared again after each session |
| PR-047 | The clarify section says "When nobody answers" still applies. In situation 10, a session that ends its turn on the first question is recorded as held by #1104, not as a failure |
| PR-024 | The rules say to show a question once in each session |
| PR-045 (TR-029) | The completion criteria cite the evidence below and stay unmet until #1104's owner agrees |
| PR-048 | Each version of the rules has its own first result. The first result on the final text decides, and the report shows every version |
| PR-049 | Step 8 keeps #1104's "Ask only for what you need" beside the link. Check the size limit on the merged text |
| PR-050 | Results and delivery effort (using `wfctl measure`) are posted to #1038 and #1062 |

## Evidence for the sixth criterion

1. Agreement with #1183: https://github.com/aamarin/wfctl/issues/1181#issuecomment-7739215527, and the same text at https://github.com/aamarin/wfctl/issues/1183#issuecomment-7739214869. It says the maintainer hasn't reviewed it.
2. Priority: order 2 in the #1155 table, updated on 2026-12-15, and https://github.com/aamarin/wfctl/issues/1155#issuecomment-7701993066.
3. Start condition: https://github.com/aamarin/wfctl/issues/1155#issuecomment-7735670537 says the skill edits for #1183 and #1181 start after #1195 and #1182 merge. #1195 has merged. #1182 is open.
4. #1104: no recorded agreement from its owner was found. #1181's comment only says it coordinates with #1104.
