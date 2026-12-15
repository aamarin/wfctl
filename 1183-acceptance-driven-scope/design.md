# Agents deliver the agreed scope and stop when it's met

Contexts: evidence-and-derivation, design-method, session-continuity

## Problem Statement

An agent delivers what the issue asked for when work began. It notices when the issue's requirements change, asks before taking on more, and stops once the evidence shows the agreed outcome is met.

Currently, an issue edit can go unnoticed until a reviewer compares hashes, and a typo fix looks the same as a new requirement. The shared findings skill says how to handle a finding, but not whether the finding belongs to the agreed outcome or when the work is enough.

## Who it's for

The maintainer, who runs several worktrees and edits issues while they're active. It works when the #1039 edit, replayed, stops the branch before the next step, and a typo fix in the same issue doesn't.

## Recommended Direction

1. **Capture.** The first `/test-planning` run saves the issue text to the spec folder. Both routes already run it before any code.
2. **Amend.** `wfctl scope check` compares the live issue with the saved text and prints the difference. The agent records an editorial edit with its reason. For anything else, it asks the maintainer.
3. **Reconcile.** Before the PR, the agent goes through each agreed criterion and says whether it's met, by what evidence, and what stays open.

`resolving-engineering-findings` gets the judgment: name the agreed outcome first, judge each finding against it, and stop when every criterion and mandatory obligation has evidence. The callers point to it.

## Behavior

What `wfctl scope check` prints in each state. The wording is a draft:

```
issue matches
  ✓ scope: issue #1039 matches the agreed scope

issue edited, not judged yet
  ✗ scope: issue #1039 changed since 2026-12-14
    + - [ ] Every finding gets a disposition, whatever its priority
    record it as editorial, or ask the maintainer

edit already judged
  ✓ scope: issue #1039 changed, recorded as editorial on 2026-12-14

nothing saved
  ⚠ scope: no agreed scope is recorded for this branch

tracker unavailable
  ⚠ scope: couldn't read issue #1039 (timeout), so a change is unknown
```

Each state has a consequence for the code:

1. The difference needs the earlier text, so a hash isn't enough.
2. A judged edit has to stay judged after a restart, so it's saved to disk.
3. "Nothing saved" and "couldn't read" never print a ✓.
4. Recording an outcome names the hash the agent judged. If the issue changed again in between, wfctl refuses to record it.

When the check finds an edit nobody has judged:

| Where | What happens |
| --- | --- |
| Session start | A line under `Notices` |
| Between pipeline steps, when `wfctl resume` runs | The change prints before the next step, so `/plan-review` and the review panel start after it's settled |
| `/test-planning`, `/speckit.analyze`, `/speckit.implement`, and the design passes | The agent settles the edit before it goes on |
| Resolving findings, which covers each review round | The same, before any fix |
| `wfctl pre-open` | A problem to fix, until the edit has an outcome |

A question to the maintainer uses #1104's hold, so auto-continue doesn't send the agent past it.

## How a finding is judged

| Finding | What the agent does |
| --- | --- |
| Material and in the agreed outcome | Fixes it here |
| Valid but nonmaterial | Defers it to an issue, or fixes it if it's trivial |
| Already in the base, nonmaterial | Files it separately |
| Already in the base, material | Fixes it, or asks the maintainer when the fix doesn't belong here |
| Not supported by the code | Rejects it, naming the check that settled it |
| A mandatory obligation with no evidence | Keeps it open. Only the maintainer can waive it |
| Adds a requirement | Asks the maintainer, even under auto-approve |

Severity doesn't decide any row. A security or correctness fix the branch requires is never deferred, and moving it to another issue isn't an exception.

## When the work is enough

Work stops when every agreed criterion is met or the maintainer left it open, and every mandatory obligation has evidence. A clean review, a passing check, or a used-up round budget doesn't show that. The agent says why the delivery is enough, what stays open, and what would justify more work. The PR's `Validation` section lists the evidence, and `Limitations and decisions` lists what's open and each edit the agent called editorial.

## Callers

Checked on `main` at 406ccb22, after #1195 merged.

| Caller | Today | Change |
| --- | --- | --- |
| `resolving-engineering-findings` | Doesn't name the agreed outcome or say when to stop | Gets the method |
| `test-planning` | Hashes the live issue, doesn't use the skill | Saves the scope, and lists the saved copy as its input |
| `/speckit.analyze` | Has its own rule for what's in scope | Keeps it, and points to the skill for a new requirement |
| `/speckit.implement`, `design-passes` | Use the skill for failing checks | Run the scope check first |
| `pre-open`, `opening-a-change` | Name unmet criteria only | Reconcile every criterion |
| `/plan-review`, `testing-review`, `code-review`, `fanning-out-code-review`, `/full-verify`, `end-session` | Already use the skill | None. They get the new steps through it, and `wfctl resume` prints an unsettled change before each one starts |
| `/speckit.clarify` | Doesn't use the skill | #1181 edits it. An answer that adds a requirement is recorded as an amendment |
| `/speckit.specify`, `/speckit.plan` | Don't use the skill | None. Each is followed by `/test-planning`, which runs the check |

The session notice is built in wfctl's code, so `start-session` needs no edit.

## Boundaries and Ownership

`docs/architecture/agreed-scope-kept-with-specs.md`, proposed. wfctl detects a change, the agent says whether it's editorial, and the maintainer decides on scope. The maintainer accepts this record.

## Software design decisions

- docs/architecture/design/1183-agreed-text-apart-from-changes.md — the agreed text and the list of changes are separate files, so an editorial edit doesn't make the test plan stale

## Claims

| Checked | Assumed |
| --- | --- |
| `wfctl issue content` prints the title and body, and the test plan already hashes that output | #1104 merges first. Without it, auto-continue can still push past a scope question |
| `testing-review` hashes every row the test plan lists, so it needs no edit | An agent can tell an editorial edit from a requirement. The walkthroughs test this |
| `wfctl pre-open` takes a new check as one function and one entry | A sub-feature branch can use the parent folder's saved scope |
| The session report reads the issue's `view` text, not its `content`, so the notice needs one more read. It runs beside the other three | |

## Key Assumptions to Validate

- [ ] Replay the #1039 edit and a typo fix in a throwaway repository. The first stops, and the second doesn't start a review.
- [ ] Give an agent one finding of each kind in the table above, and check the outcome and the reason it gives.
- [ ] Restart a session after an amendment, and check that it still knows the agreed scope.

## MVP Scope

In: the scope command, its three files, the session notice, the pre-open check, the method in `resolving-engineering-findings`, and the caller edits above.

The comparison of past worktrees that the issue asks for is in its 2026-12-14 comment. #1038 and #1062 evaluate the results after this ships.

## Not Doing (and Why)

- A new skill, pipeline step, or review: the gaps are missing steps in one skill.
- Treating every edit as a scope change: a typo fix would stop the run.
- Letting wfctl decide what's editorial: that takes reading the text.
- Checking in `wfctl status`: it would call the tracker every time status runs.
- Verifying who authorized an amendment: wfctl can't see who said what, so the PR body shows it to the maintainer.
- Changing round caps, reviewer counts, or how reviews go stale: #1207 and #873 cover them.

## Open Questions

Whether the maintainer accepts the proposed record, including that the test plan reads the saved scope instead of the live issue.
