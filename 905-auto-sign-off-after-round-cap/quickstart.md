# Quickstart: exercising the agent sign-off

On a scratch branch in a scratch repository with an `origin` and a trunk whose `wfctl.json` sets `"review": {"rounds": 1}`:

1. `wfctl auto-approve on`, approved at the prompt.
2. Commit a change, then `wfctl review start security` and `wfctl review start code`, write a counted report for each reviewer with no blocker, and run `wfctl review check <group>` until both complete.
3. Commit a fix, so both groups owe a commit and have used their one round.
4. `wfctl review agent-sign-off --head $(git rev-parse HEAD)` signs off, and `git notes --ref=wfctl-review show HEAD` prints `signed off by auto-approve`.
5. `wfctl check reviews` passes and prints the auto-approve line.
6. Commit again and rerun step 4. It refuses and says the run stops for the user.
7. Put `BLOCKER x.py:L1 — …` in a code report from step 2 and rerun step 4 on a fresh state directory. It refuses and names the reviewer.
