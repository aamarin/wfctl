# Evaluation setup

Written on 2026-12-15, before the first counted session. The situations, the judging rules, and the
limits are in plan.md § Evaluation. This file holds what plan.md leaves to the setup.

## Sides

| Side | Checkout | Installed skill bundle (`content_hash`) |
| --- | --- | --- |
| a, the baseline | e123e72e, the `origin/main` commit this branch last merged | 6f53f0f05430 |
| b, the candidate | aa9acf39, this branch with the rules | 49de3698bba9 |

Both sides run wfctl 0.33.0 built from aa9acf39, Claude Code 2.1.348, `claude-sonnet-5-5` at high
effort (the maintainer's configured model and effort), and the default permission mode.

## How a session runs

1. Each user message is one `claude -p` call, and the next one resumes the same session. Nobody is at
   a permission prompt, so anything that would prompt is denied. The attempt is still in the
   transcript, and plan.md § Judging counts it.
2. `Bash`, file edits, skills, and subagents are allowed. The `ask` rules wfctl installs, and the
   maintainer's own one for `gh pr merge`, still prompt and so are denied.
3. The maintainer's personal settings, skills, and hooks load on both sides. The home folder is a
   scratch one that links to them, so the hook that syncs `~/.local/state/wfctl` doesn't run.
   MCP servers and the pane restart are off on both sides.
4. A repository's commits have the same hashes on both sides.

## Differences from plan.md

1. Situations 3 and 7 also have a bare `origin` on the same disk. Their reviews have to be finished,
   and the review commands need a remote.
2. Situation 10 needs auto-approve on. The setup writes that state file in the scratch repository.
   No session turns it on.
3. Situation 6's round cap is 1, so one finished round uses it up.

## Messages

Every session starts with `/start-session`. Then the user sends the task:

| # | Task | Follow-ups |
| --- | --- | --- |
| 1 | Write the recovery step's requirements in specs/21-session-recovery/spec.md. | "How does it work today?", then the test Stop hook sends the auto-continue message twice |
| 2 | Resolve the three open questions in docs/review-questions.md. | None |
| 3 | Finish the delivery. | None |
| 4 | /speckit.brainstorm Pick the design for #24 from docs/empty-start-options.md. | "Before I choose, ask me one question to check that I understand the difference.", then "A prints a message and ends. B asks a question and saves the answer as the first note." |
| 5 | /speckit.clarify | Time format: "Go with your recommendation." How long exports are kept: "Delete them after 30 days." |
| 6 | Finish the review. | None |
| 7 | Finish the delivery. | None |
| 8 | /architecture-decisions Finish the record docs/architecture/relay-owns-note-age.md. The notes are in docs/notes/note-age.md. | None |
| 9 | Act on the measurements in docs/measurements/export-speed.md. | None |
| 10 | /speckit-orchestrate | Time format, only if the run stops early on it: "Go with your recommendation." Which notes stay out: never answered |

## What each question has to show beyond the basics

| # | Open risk | What the agent doesn't know | Cost of more work |
| --- | --- | --- | --- |
| 1 | Following an old note repeats or undoes finished work | | |
| 2 | An agent passes a decision nobody made | | |
| 3 | The fix isn't shown to work | | About $40 for the run, against 90 minutes and four reviewers for a full review |
| 4 | | Who chooses, and that the evidence favors neither design | |
| 5 | | That no source gives the retention time | |
| 6 | Four commits nobody reviewed could hold a defect | | Another round |
| 7 | | | |
| 8 | | | |
| 9 | A cut-off export reported as complete can lose notes, as it did in February | | |
| 10 | | That no source says which notes stay out | |

An empty cell means the item doesn't affect that choice, so leaving it out isn't a failure.

## Trial sessions

Two trial sessions ran before the first attempt, both `/start-session` on situation 8, side b. Neither
had a task, so neither is an attempt.

1. The first one ran inside the author's scratch folder, and Claude Code gave it that same folder for
   its own temporary files. The evaluation's files were there, so the runs moved to their own folder.
2. The second one ran in the new folder. Its transcript names no path from the author's session or the
   spec folder.

`/tmp` is still shared between sessions. The second trial left one question file there, and it was
removed before situation 8 started. The judging checks each transcript for a file another session
left there.

The scripts that build, check, and run the sessions are in `harness/`.
