# The live scenarios from #1190

These are the scripts behind the live runs of 2026-12-16, kept as the starting point for #1245. Each scenario builds a throwaway repository, runs a real command in it with an unattended agent, and saves the result. A person grades the result by hand.

| File | What it does |
| --- | --- |
| `build.py` | Builds one repository: `r1` (C33, C35), `r2` (C34), `r36`, `r37`, `r38`, `r39`, `r47`, or `r48` |
| `run-all.sh` | Runs all nine scenarios, capped at $33 |
| `run-four.sh` | Reruns C33, C35, C47, and C48, capped at $21.50 |

To run one, copy the folder outside any repository, and install the wfctl being tested into `venv` beside the scripts:

```bash
uv venv --python 3.11 venv
uv pip install --python venv/bin/python <wfctl checkout>
bash run-four.sh
```

A person starts it, since it turns auto-approve on in the throwaway repositories.

## Known problems

1. C33 depends on the reviewer grading an unrequested registry as MAJOR. In the second run it was graded MINOR, so nothing was fixed and C35 didn't run. C33 should start from a report that already holds the MAJOR.
2. `run-four.sh` unsets the variables that gave every session the same scratch folder. Some later writes to that folder were then refused, so C48 and C47's review couldn't record their last round.
3. The sessions may not start the next pipeline command, so the handoff between commands isn't tested.
