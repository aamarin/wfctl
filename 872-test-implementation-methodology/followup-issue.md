Title: Check the failing commits a test plan's Implementation section records

Parent epic: #623. Follows #872.

## Problem

A test plan's `Implementation` section now records, for each case expected to fail before the change, the commit where its test was committed failing and the failure line. Only a reviewer reading the section checks that claim. Nothing confirms the commit exists on the branch, that it comes before the code that makes the test pass, or that the test fails there on an assertion.

`a-rule-is-expressed-as-a-check` applies, since the evidence is now in an artifact the work already produces. #872 added no gate, so the check is this issue.

## What a check could do

1. Read each `failed at <commit>` row in `Implementation`.
2. Confirm the commit is on the branch, and that the test file is in it.
3. Optionally, run the named test at that commit and compare the failure line, in an isolated checkout so the shared worktree is never changed (#880 owns isolated execution).

## Open questions

- Where it runs: `wfctl verify`, `pre-open`, or the post-code testing review (#879).
- How it treats a rebased branch, where every recorded id has to be re-recorded.
- Whether it reads a squash-merged branch's commits through the PR's head ref.

This issue authorizes design only, the same as the rest of #623.
