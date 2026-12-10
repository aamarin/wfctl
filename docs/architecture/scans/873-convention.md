# Pilot convention for #873

This pilot tests four changes to how an agent corrects review findings, and compares one Sonnet reviewer with the existing review panels. The maintainer [accepted it on 2026-12-10](https://github.com/aamarin/wfctl/issues/873#issuecomment-7599933603), as proposed in finding 9 of [`873-evaluation.md`](873-evaluation.md). The commit that adds this file marks the pilot's start.

Nothing here changes a skill, configuration, gate, review cap, freshness rule, or approval requirement. The panels run as they would without the pilot.

## Who takes part

The pilot covers 4 - 6 wfctl branches. A branch takes part when the maintainer adds the `measure` label to its issue ([`1062-convention.md`](1062-convention.md) and `1062-measure.py` cover the measurement) and its handoff links this file. It joins at its next review step and leaves when its PR merges.

## The four method changes

Apply these when you fix a review finding.

1. **M1. Test both directions of a rule that a fix changes.** When a fix changes what a reader, guard, or validator accepts, add a test for the case the finding names and a test for the case the new rule must still treat the old way. For example, a fix that keeps quoted text visible also tests that hidden text stays hidden.
2. **M2. Reassess the approach after a second correction of the same rule.** Before you make a third change to that rule, stop and write down why the first two didn't settle it. Then choose to continue, redesign, or take it to the maintainer. A redesign that changes the branch's design reassesses the whole branch against its issue. The reassessment never accepts a risk, so a BLOCKER or security finding is still fixed or taken to the maintainer.
3. **M3. Record what a fix leaves out.** When a finding names several forms or cases and the fix handles only some, name the rest in the commit body and record them as open.
4. **M4. Check every item of an obligation that lists several.** In the `testing-review` run, check that a test can fail for each listed item, not only for one of them. A branch with no testing group records M4 as not run.

## The Sonnet reviewer

After each completed security or code run, dispatch one extra reviewer:

1. It runs on Sonnet, in a fresh context, with the same skill, commits, and `head` as the panel. It doesn't see the panel's reports.
2. Its report goes in `pilot-873/<group>-run-<n>.md` under the state directory (`wfctl state-dir`), never in the run's reports folder. wfctl doesn't count it, and no gate reads it.
3. A BLOCKER or security finding that only the Sonnet reviewer reports is still a finding. Verify it and handle it as you would a panel finding.

Then score the run. Merge the panel's and the Sonnet reviewer's findings above a nit (above a note for security), and validate each one against the code at `head` as `real`, `not real`, or `unresolved`. Count the real findings the Sonnet reviewer reported, and the real findings each panel reviewer reported.

## The pilot note

Keep one file per branch, `pilot-873.md` in the branch's spec folder (`FEATURE_DIR` from `wfctl feature-paths`). The spec folder is pushed to `specs-trunk`, which is as public as the repository, so the note holds counts and IDs only. Security finding details stay in the state directory.

Append one entry per completed run:

```markdown
## <UTC time> <group> run <n> at <head>

- Slots: <id> <model>, one per panel reviewer; Sonnet reviewer <model>
- Real findings above a nit: union <n>; BLOCKER or High <n>; unresolved <n>
- Reported: sonnet <n> (BLOCKER or High <n>); <id> <n> (BLOCKER or High <n>) for each panel reviewer
- M1: <fix commit> tests in both directions: yes or no | not triggered
- M2: <rule>, trigger commit, outcome: continue, redesign, or maintainer | not triggered
- M3: <fix commit>, <n> forms left open | not triggered
- M4: <n> listed obligations checked, <n> items with no failing test | not run
```

A run whose entry doesn't name the model in every slot doesn't count toward the Sonnet threshold.

At pre-open, run `1062-measure.py <branch>` as #1062 describes, and keep the summary as `measurement.md` in the spec folder.

## Thresholds and limits

1. One Sonnet reviewer per group becomes a candidate default only if it found every real BLOCKER or High finding and at least 70% of the real findings above a nit, across at least 3 branches and 10 runs.
2. Each of M1 - M4 is proposed for adoption if the cohort shows no fix-introduced defect of the kind it targets, or fewer than the baseline per fix commit. A method that never triggers is reported as untested.
3. The pilot stops at 6 branches or about 6M Sonnet tokens, whichever comes first. Any extension needs the maintainer's approval.

To stop the pilot, handoffs stop linking this file. Nothing else needs undoing.
