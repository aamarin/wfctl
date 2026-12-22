# Contract: the `checks` key in `wfctl status --json`

`wfctl status --json` lists each check wfctl tracks for the branch, so the agent and #1351's report read one set instead of recalling it. The list is built from the readers wfctl already has and writes nothing.

```json
"checks": [
  {"check": "verify", "state": "needs-run", "basis": "this-change",
   "reason": "stale — tree has uncommitted changes", "commit": "a0c0de6"},
  {"check": "walkthrough C6", "state": "needs-run", "basis": "this-change",
   "reason": "notes.py changed since it ran", "commit": "1f2e3d4"},
  {"check": "plan review", "state": "current", "basis": "this-change",
   "reason": "", "commit": null},
  {"check": "testing review", "state": "current", "basis": "this-change",
   "reason": "", "commit": null},
  {"check": "scan analyze", "state": "current", "basis": "this-change",
   "reason": "", "commit": null},
  {"check": "review security", "state": "needs-run", "basis": "no-history",
   "reason": "2 commits not reviewed", "commit": null},
  {"check": "untracked", "state": null, "basis": null,
   "reason": "checks wfctl doesn't record aren't listed, such as a command the host refused or a run outside wfctl verify",
   "commit": null}
]
```

The fields:

| Field | Values | Meaning |
| --- | --- | --- |
| `check` | `verify`, `walkthrough <case>`, `plan review`, `testing review`, `scan <step>`, `review <group>`, `untracked` | Which check |
| `state` | `current`, `needs-run`, `waived`; null only on the `untracked` entry | Whether the check needs anything before the branch goes on |
| `basis` | `this-change`, `carried`, `no-history`; null only on the `untracked` entry | Whether its evidence names a branch commit or a spec folder file's current identity, an earlier commit whose code is unchanged, or nothing wfctl can read |
| `reason` | text | The existing reader's text for `needs-run`, and the authority with its reason for `waived`. Empty for `current` |
| `commit` | SHA or null | The commit the evidence names |

A `waived` entry's `reason` starts with its authority: `sign-off`, `step none`, `withdrawn`, or `accepted risk`, then the recorded reason. A test plan disposition counts only when `closes` accepts the whole cell, and a cell holding a placeholder such as `<person>` or `<reason>` never does. A walkthrough case's reason quotes each closing cell followed by its obligation, joined with `; `, so a case closed by a withdrawal and an accepted risk keeps both, each starting with its own authority:

```json
{"check": "walkthrough C6", "state": "waived", "basis": "no-history",
 "reason": "accepted risk (maintainer, issue #1298) for O34; withdrawn (scope moved) for O35",
 "commit": null}
```

`waived` means the check was excused, not that it passed. wfctl checks only the disposition's form: an accepted risk naming an agent reads `waived` too, with its text as the reason. The testing review is where the person is checked, and writing the cell changes the test plan's planned part, so the testing review entry reads `needs-run` until it reads the new cell. Nothing else reads as a waiver.

The `verify` entry reads `current` only when the definition of done holds at HEAD. If the repository declares a light list, a light pass finishes `implement` but not the definition of done. In that case the entry reads as the `full-verify` pass does. It is `current` on a full pass at HEAD, or on a light pass once the branch has an open PR, since CI runs the full suite there (`open-pr-ends-local-full-verify`). Without an open PR, a light pass alone reads `needs-run` with `full-verify`'s reason, `light pass at <sha>; the PR needs a full pass — run wfctl verify`. A full run that failed at HEAD reads that failure, even if a later light pass succeeded there or a PR is open.

The `testing review` entry has no waiver of its own. The testing review runs only inside `/plan-review`, though. So if `wfctl step none plan.plan-review` declares that pass inapplicable and the test plan has no `Reviewed` line, the entry reads `waived` with the pass's reason, as `implement` reads it. A `Reviewed` line that has gone stale still reads `needs-run`. This narrows plan.md's "never" for the testing review, and plan.md is left as signed off.

If git fails or times out while an entry is read, the entry reads `needs-run` with `no-history` and says why, and `wfctl status --json` still succeeds.

A `scan <step>` entry follows the step's scan, with two exceptions. If `wfctl step none plan.plan-review` declares the plan review inapplicable, no scan is written, so `scan plan-review` reads `waived` with the same reason as the `plan review` entry. If the pipeline has moved past a step whose scan is missing, it only warns, but the entry still reads `needs-run`, since the scan is still missing and the list gates nothing.

The key is always present, as `facts` is. An entry is never dropped because its state is `current`.
