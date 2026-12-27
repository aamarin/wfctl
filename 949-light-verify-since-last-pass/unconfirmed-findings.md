# Possible bugs the agents reported

Agents in the #949 experiment reported these on 2026-12-26 while deciding how to verify
older review fixes. Nobody has confirmed them, and some may be fixed on `main` already.
#949 doesn't fix them. Each one needs a check against today's `main` before anyone files
an issue.

| # | Fix it was seen in | What the agent reported | Evidence |
| --- | --- | --- | --- |
| 1 | #810, import check in pre-open | If the import check crashes after it prints "merge base", wfctl says a person must approve the change instead of reporting the crash | 2 of 3 agents, from reading the code |
| 2 | #982, saving the state folder | If another process resets the branch between two reads, wfctl can report a file as stored when the remote never got it | 1 agent, from reading the code |
| 3 | #1104, auto-continue hook | A Japanese or Chinese question directly after a URL isn't recognized, so an unattended run can go on past it | 1 agent, shown on sample messages |
| 4 | #1121, review commits kept in a bundle | If worktree removal misses the lock and also runs out of its Git time limit, the list can say a commit wasn't kept when the bundle has it | 1 agent, from reading the code |
| 5 | #1212, shared state folder | If the user moves old review files out after a rename and a sign-off, earlier review rounds are counted again | 1 agent, from reading the code |

A sixth report is already fixed. All three agents given #434 picked the right test, but
only one noticed that a reused branch name showed the wrong PR, which later commits on
that branch corrected. The other two read the wrong output as correct. That's a problem
with judging expected behavior, not with picking tests.
