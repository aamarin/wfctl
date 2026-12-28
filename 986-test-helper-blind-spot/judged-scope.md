Test planning misses unchanged code a change can still affect

Test planning doesn't look at unchanged code whose behavior a change can still alter. The plan's obligations come from the spec, and the gap analysis reads coverage of the lines a branch changes, so neither step looks past the diff.

For example, a change rewrites how a user's permissions are loaded:

- Changed: `load_user_permissions()`
- Unchanged: `authorize(user)`, which reads `user.is_admin`

`authorize` isn't in the diff and no requirement names it, but its result changes whenever the loaded permissions do. The plan can cover every requirement and the gap analysis can come back clean while that behavior has no test.

The fix belongs in `test-planning`, since that's where obligations are chosen. The planner lists the callers and readers of what the change modifies, and for each one either adds an obligation, names an existing test that already shows it, or says why it's unaffected. The gap analysis stays a diagnostic over the changed lines.

This was found in an external review of PR #969, the implementation methodology for #872.

## When a test helper hides a missing dependency

A route needs request context. The test helper supplies it before calling the route. The application omits that step, so every isolated test passes while a real request fails. Checking unchanged callers alone can miss this case.

## Acceptance criteria

- [ ] For the synthetic route above, compare what the helper supplies with what the application supplies. Identify which behavior depends on the difference and plan a check through the assembled application.
- [ ] Demonstrate that removing the required setup breaks that check while the isolated tests still pass. Restore the setup and show both pass.
- [ ] Include a control where existing evidence already exercises the application path. Cite it without requiring a duplicate test. Feed any remaining gap into #1147.
