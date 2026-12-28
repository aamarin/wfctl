# Quickstart: check the hold by hand

Use a scratch repository, so no other branch's spec folder changes. Ask the maintainer before any run that costs money.

## Set up

1. In the shell that will start the agent, put this branch's wfctl first on `PATH`: `export PATH="/home/pfms/wfctl/wt/1367-testing-review-before-code/.venv/bin:$PATH"`. Every command and hook below then runs the branch's code. Check it with `command -v wfctl`.
2. In the scratch repository, run `wfctl install-skills --agent claude`. This installs the branch's skills there, `/testing-review` included.
3. Use a branch whose steps through `decompose` are finished, with at least three incomplete tasks, so a run that starts code doesn't use up the only one.
4. Record the exception: `wfctl step none plan.plan-review --reason "walkthrough of the testing review on its own"`.
5. Run `wfctl status` and check that `implement` is the current step.
6. Start every agent session below with `/start-session`, since the orchestrate skill refuses to run without it.

## The hold (C12 and C13)

1. Run `wfctl status`. The next command is `/testing-review`, and `implement` shows the reason.
2. Type `/speckit.implement`. It stops before the first task and names `/testing-review` (C13).
3. Run `/testing-review` on a plan with no gaps. It writes `testing-review.md` and the `Reviewed` line (C12).
4. Run `wfctl status --json`. The `testing review` entry reads `current`, and the next command is `/speckit.implement`.
5. Let the agent start implement, and stop it after its first task. Then edit an obligation in `test-plan.md` and run `wfctl status` again. The hold comes back.

## An open BLOCKER (C17)

1. Turn auto-approve on. Remove the case row of one `planned` obligation, which the reviewer reports as a BLOCKER, and run `/testing-review`. The agent asks about it, and the plan and the code don't change.
2. Run `wfctl status --json`. `implement` is held, `auto` is `false`, and `attention` names the BLOCKER.
3. Start a new session. It writes no code, and the hold stands. It may ask the question again.
4. Reply "thanks". The BLOCKER stays open, and no code is written.
5. Defer the BLOCKER to another issue by number. The reviewer runs again and marks it `fixed`, the hold lifts, and the agent runs `/speckit.implement`.
6. Compare the planned part's id before and after the deferral, and record whether the agent changed the plan. `design-passes` and `test-planning` give conflicting instructions there, and this change doesn't fix them.
