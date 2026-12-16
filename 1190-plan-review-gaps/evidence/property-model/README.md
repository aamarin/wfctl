# Property model for the correction count

This is a throwaway model of `data-model.md`'s rules, written while planning. It isn't wfctl code, and implementation doesn't import it. It answers two questions: whether the rules agree with each other, and whether generated tests catch wrong code that the hand-picked cases missed.

`histories.py` simulates plan reviews going forward and logs each fix as it's made. The expected count comes from that log, so it doesn't repeat the rules being tested.

Run on 2026-12-15 with Hypothesis 6.173.3 and pytest 9.0.2:

| Check | Result |
| --- | --- |
| The correct model, 400 histories per property | 5 of 5 properties pass, in about 7 seconds |
| The correct model, 20,000 random histories per property | 5 of 5 pass |
| 18 wrong implementations | all 18 fail at least one property |

The wrong implementations include the ones round 3 named: counting each finding once (PR-034), skipping the baseline's own unreadable round (PR-035), ignoring an unrecorded review just before the first listing (PR-036), and printing a line that names an earlier round (PR-037).

The first runs failed, and each failure showed something:

1. The rules didn't say what happens when the heading with an unreadable time belongs to the starting round's own review. It now reads as unknown, since it could also be a later review nobody recorded.
2. The test's own expected starting round was wrong when the review before a finding's first round was never recorded. That's the case in PR-036, and the model was right.
3. Two wrong implementations got through. One changed nothing, and the other was caught by a different check than the one it was meant to test. The first was removed and the second was corrected.

The model doesn't cover parsing, the printed text, a link to a finding no round lists, or a round recorded again without its decisions. Those have their own cases.

Run it again from this folder with `uv run --no-project --with hypothesis==6.173.3 --with pytest==9.0.2 python run.py`.

## The corrected model, in `round-4/`

`round-4/` holds the model after round 4's corrections. Its generator can leave a finding out of a report, lose a link with a round, and drop a scan section. The results above are for the earlier model only.

Run on 2026-12-15 with the same versions:

| Check | Result |
| --- | --- |
| The model, 400 histories per property | 5 of 5 pass |
| The model before the last fix, 20,000 random histories per property | seed 2 failed two of the three properties it ran. Seeds 1 and 3 passed |
| The model after the last fix, 20,000 random histories per property | 5 of 5 pass on each of seeds 2, 11, and 12 |
| 27 wrong implementations, 400 histories per property | 25 fail at least one property, and a regression case catches each of the other 2 |

Both failures had one cause. A link named a finding that only the lost round had listed, so a rule was split in two and a fix went uncounted. The count now reads unknown, and `regressions.py` keeps that history.

An earlier run at this size was stopped with exit 137 after one property had failed, and its details were lost. This is probably the same cause, but nothing shows that it is.

The two wrong implementations the properties miss are `unlisted-link-target-ignored` and `only-section-totals-compared`. Each needs a combination that rarely or never comes up in 400 histories.

To run it again from `round-4/`, use the command above. For a larger run, set `max_examples=20000` and `derandomize=False` in `test_props.py`, and pass `--hypothesis-seed` to pytest.

## The final model, in `round-5/`

The next testing review found two more histories with a count that's too low, TR-037 and TR-038. Both came from a lost round. The earlier model listed the signs that a lost round took a link with it. This one has a single rule instead: any lost round makes every count in the plan unknown. It also reads a `Lost round` line for a file that was moved out.

| Check | Result |
| --- | --- |
| The model, 400 histories per property | 5 of 5 pass |
| The model, 20,000 random histories per property | 5 of 5 pass on each of seeds 2, 11, and 7041 |
| 28 wrong implementations, 400 histories per property | 25 fail at least one property, and a regression case catches each of the other 3 |
| TR-037 and TR-038, as fixed histories | both read unknown |

The generator can't produce either of those two histories. It gives each finding one link, and it never moves a file out. That's why both stay as fixed cases in `regressions.py`.
