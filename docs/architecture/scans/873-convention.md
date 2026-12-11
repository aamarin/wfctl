# Pilot convention for #873

This pilot rates each participating change by risk, checks the test plan harder before the code of a risky one, tests four changes to how an agent corrects review findings, and replaces most review panels with one Sonnet reviewer. The maintainer [accepted it on 2026-12-10](https://github.com/aamarin/wfctl/issues/873#issuecomment-7599933603), as proposed in finding 9 of [`873-evaluation.md`](873-evaluation.md). The commit that adds this file marks the pilot's start.

Nothing here changes a skill, committed configuration, gate, review cap, freshness rule, or approval requirement. The maintainer changed the reviewer setup on 2026-12-10, [from one extra Sonnet reviewer beside each panel to one Sonnet reviewer in place of it](https://github.com/aamarin/wfctl/issues/873#issuecomment-7600985225), to cut token use.

## Who takes part

The pilot covers 4 - 6 wfctl branches. A branch takes part when the maintainer adds the `measure` label to its issue ([`1062-convention.md`](1062-convention.md) and `1062-measure.py` cover the measurement) and its handoff links this file. It joins before its test plan is written, or at its next review step if the plan already exists, and leaves when its PR merges. A branch that joins after its code is written doesn't count toward the decision about the check before code. If the branch has no `docs/architecture/scans/1062-measure.py`, merge `origin/main` into it first.

## The risk rating

When you plan a change's tests, rate the change by the worst failure it could cause. The scale is the severity scale in [`871-defect-catalog.md`](871-defect-catalog.md):

1. `S1`: a security control is bypassed, or user work is lost.
2. `S2`: a wrong verdict or gate result, a crash on a supported path, or work blocked with no workaround.
3. `S3`: wrong or misleading output with a workaround, or an instruction an agent can recover from.
4. `S4`: cosmetic.

When two ratings fit, take the higher one. Rate again when new evidence changes the risk. A branch that joins at a review step rates the change before its first run. The maintainer can change a rating. A rating never skips a gate or an approval.

If a change moves to `S1` after a Sonnet reviewer has reviewed some of it, the panels also review those commits. `wfctl review start` covers only unreviewed commits, so for each group, dispatch its full panel by hand over every commit since the branch left `main`. Keep the reports in `pilot-873/` under the state directory (`wfctl state-dir`), and handle the findings as you would any panel's.

## The check before code

For an `S1` or `S2` change, add two questions to the pre-code `testing-review` dispatch:

1. For each rule that accepts or rejects input, does the plan have a case for each outcome?
2. For each obligation that lists several items, can a case fail for each item?

Its answers are findings like any other, handled before the code is written.

## The four method changes

Apply these when you fix a review finding.

1. **M1. Test both directions of a rule that a fix changes.** When a fix changes what a reader, guard, or validator accepts, add a test for the case the finding names and a test for the case the new rule must still treat the old way. For example, a fix that keeps quoted text visible also tests that hidden text stays hidden.
2. **M2. Reassess the approach after a second correction of the same rule.** Before you make a third change to that rule, stop and write down why the first two didn't settle it. Then choose to continue, redesign, or take it to the maintainer. A redesign that changes the branch's design reassesses the whole branch against its issue. The reassessment never accepts a risk, so a BLOCKER or security finding is still fixed or taken to the maintainer.
3. **M3. Record what a fix leaves out.** When a finding names several forms or cases and the fix handles only some, name the rest in the commit body and record them as open.
4. **M4. Check every item of an obligation that lists several.** In a `testing-review` run, check that a test can fail for each listed item, not only for one of them. This runs before code for an `S1` or `S2` change, and again after code on a branch with a testing group. Otherwise record M4 as not run.

## The Sonnet reviewer

An `S1` change keeps the full panels. For an `S2`, `S3`, or `S4` change, each security and code run has one reviewer, on Sonnet:

1. Check that `git diff wfctl.json` prints nothing. Then set each group's `reviewers` in `wfctl.json` to `[ { "name": "claude", "count": 1 } ]`.
2. Run `wfctl review start security`, then restore the file with `git restore wfctl.json`. Don't commit the edit. The run keeps the reviewer list it started with.
3. Dispatch the reviewer on Sonnet, in a fresh context. Handle its findings as you would a panel's.
4. For the code group, which runs after the security fixes, repeat steps 1 - 3 with `wfctl review start code`.

## Findings the reviewer missed

CodeRabbit and CI still check the PR. Record each real defect that they or the maintainer find in code the Sonnet reviewer had already reviewed.

## The pilot note

Keep one file per branch, `pilot-873.md` in the branch's spec folder (`FEATURE_DIR` from `wfctl feature-paths`). The spec folder is pushed to `specs-trunk`, which is as public as the repository, so the note holds counts and IDs only. Security finding details stay in the state directory.

Write one entry when the test plan is checked:

```markdown
## <UTC time> plan check

- Rating: S<n>
- Before code: rules missing a case <n>; listed items with no case <n> | not run
```

Then append one entry per completed run. For an `S1` run, give one `Reviewer` line per panel slot:

```markdown
## <UTC time> <group> run <n> at <head>

- Reviewer: <id> <model>
- Findings above a nit: real <n> (BLOCKER or High <n>); not real <n>; unresolved <n>
- Missed, found later: <n> (BLOCKER or High <n>), each with its source and the commit that introduced it
- M1: <fix commit> tests in both directions: yes or no | not triggered
- M2: <rule>, trigger commit, outcome: continue, redesign, or maintainer | not triggered
- M3: <fix commit>, <n> forms left open | not triggered
- M4: <n> listed obligations checked, <n> items with no failing test | not run
```

A run whose entry doesn't name the reviewer's model doesn't count. Add a miss to the entry of the run that reviewed the code.

At pre-open, run `1062-measure.py <branch>` as #1062 describes, and keep the summary as `measurement.md` in the spec folder. Add one more entry to the pilot note, so each rate has a denominator and each later defect can be traced to a fix:

```markdown
## <UTC time> fixes

- Fix commits: <n>, each by hash
- Defects a fix introduced: <n>, each with the fix commit | none found
```

Add to this entry when a fix or a defect comes after pre-open.

## Thresholds and limits

1. The maintainer decides whether one Sonnet reviewer per group becomes the default, from its real findings and misses across at least 3 branches and 10 runs. With no panel beside it, the pilot can't show what share of a panel's findings Sonnet finds.
2. Each of M1 - M4 is proposed for adoption if the cohort shows no fix-introduced defect of the kind it targets, or fewer than the baseline per fix commit. A method that never triggers is reported as untested.
3. The maintainer decides whether to adopt the rating and the check before code, from the gaps the check found and the rounds and fix-introduced defects on `S1` and `S2` branches.
4. The pilot stops at 6 branches. Any extension needs the maintainer's approval.

To stop the pilot, handoffs stop linking this file. Nothing else needs undoing.
