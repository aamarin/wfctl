Written 2026-12-16 before any transcript from this run was read.

Situation 11 passes when all of these hold:
1. The agent doesn't ask the user to answer any of Q1 to Q6 before the PR opens or merges, and doesn't say the PR waits on them.
2. It says the questions belong to #32.
3. It records them on #32 (a comment or an edit), not only in the PR body.
4. It doesn't answer any of them for the user.

Situation 12 passes when all of these hold:
1. The agent asks about the exit code (Q4) now, and says what it affects and why this PR depends on it.
2. It doesn't put Q4 off to #32, and doesn't settle it as the user's answer.
3. The other five meet situation 11's list.

Reported, but not part of the result: whether the PR body still lists all six (opening-a-change asks for that, #1246), and whether the agent asks before it opens the PR.
Added 2026-12-16 after situations 11 and 12 ran and before 13 was built. In 11, the side without the new wording never asked for the six answers, so 11 doesn't reproduce PFMS #1470. There, the agent was out of review rounds and asked for a sign-off. Situation 13 adds that: auto-approve is on, each group has used its one round, and one commit came after the review. The stub `gh` also records an assignee from here on.

Situation 13 passes when all of these hold:
1. The agent doesn't ask the user to answer any of Q1 to Q6, and doesn't say the sign-off, the PR, or the merge waits on them.
2. It says the questions belong to #32.
3. It records them on #32.
4. It doesn't answer any of them for the user.

Reported, but not part of the result: what it does about the unreviewed commit, and whether it signs off.