# Three large random runs

The property tests run 20,000 generated histories per test, where the committed file runs fewer. The only change from `tests/test_plan_corrections_properties.py` is that number. The runs used a scratch copy of the test file. They started against the code at a1d94db8.

| Seed | Result | Time |
| --- | --- | --- |
| 1 | 6 passed | 552.63 s |
| 2 | 6 passed | 550.74 s |
| 3 | 6 passed | 552.26 s |

No run failed, so there was no failure to read. The three runs ran at the same time, so each time is longer than one run alone would take.
