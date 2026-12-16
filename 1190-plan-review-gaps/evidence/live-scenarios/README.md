# The live scenarios from #1190

These are the scripts behind the live runs of 2026-12-16, kept as the starting point for #1245. Each scenario builds a throwaway repository, runs a real command in it with an unattended agent, and saves the result. `check.py` grades C35, `check-c47-c39.py` grades C47 and C39, and a person grades the rest by hand.

| File | What it does |
| --- | --- |
| `build.py` | Builds one repository: `r35` (C35 alone), `r1` (C33, C35), `r2` (C34), `r36`, `r37`, `r38`, `r39`, `r47`, `r47n` (an answered question that only `test-plan.md` holds), `r48`, or `r48d` (`r48` with a damaged round) |
| `run-all.sh` | Runs all nine scenarios, capped at $33 |
| `run-four.sh` | Reruns C33, C35, C47, and C48, capped at $21.50 |
| `run-c35.sh` | Runs C35 alone from a report that already holds an open MAJOR, capped at $6, and grades it |
| `run-c47-c39.sh` | Reruns C47 and C39 one session at a time, stops near $5.60, and grades both. `cost.py` adds up what the sessions cost |
| `check-c47-c39.py` | Grades C47 and C39 from the saved files and tool calls, and prints the closing messages for a person to read |
| `watch.py` | Logs each change to `plan.md`, the plan the review report names, and `tasks.md` while the sessions run |
| `check.py` | Grades C35 from that log, the saved round, wfctl's status, and the tool calls. It never reads the agent's own report |
| `test_check.py` | Checks the watcher and the grader on six made-up runs, with no agent |
| `results-c35-400aea78/` | The log and the grade from the C35 run of 2026-12-16 |

To run one, copy the folder outside any repository, and install the wfctl being tested into `venv` beside the scripts:

```bash
uv venv --python 3.11 venv
uv pip install --python venv/bin/python <wfctl checkout>
bash run-four.sh
```

A person starts it, since it turns auto-approve on in the throwaway repositories.

## Known problems

1. C33 depends on the reviewer grading an unrequested registry as MAJOR. In the second run it was graded MINOR, so nothing was fixed and C35 didn't run. `run-c35.sh` avoids that for C35. C33 should start from a report that already holds the MAJOR.
2. `run-four.sh` unsets the variables that gave every session the same scratch folder. Some later writes to that folder were then refused, so C48 and C47's review couldn't record their last round.
3. The sessions may not start the next pipeline command, so the handoff between commands isn't tested.
