# Data model

This feature stores nothing new in wfctl. Its entities live in skill text and
in git commit messages.

## Finding

- **Source**: a reviewer id (`s2`, `c1`), a plan-review id (`PR3`), a testing
  id (`TR2`), a failing check, or a PR comment URL.
- **Claim**: what the source says is wrong.
- **Material**: yes or no, by the five consequences in the core (spec FR-004).
- **Disposition**: one of the five below.
- **Evidence**: required for every disposition except `accepted`.

## Disposition

| Value | Requires | Counts as |
| --- | --- | --- |
| `applied` | the test or reproduction that showed the defect | resolved |
| `accepted` | the reason, when it differs from the reviewer's | resolved |
| `rejected` | the file and line read, or the test run and its result | resolved |
| `unverified` | the check that would settle it | open |
| `deferred` | a follow-up issue; nonmaterial only | resolved for this branch |

Transitions: `unverified` becomes any of the other four once its check runs. A
material finding never becomes `deferred`. `testing-review` adds `escalated`
for testing findings only, which stays open until a person answers it.

## Rule

- **Name**: `<component>/<rule>`, lowercase with hyphens, such as
  `guard/notes-write`. The component is the module, skill, or subsystem the
  rule belongs to.
- **Identity**: the name. An agent reuses a name already on the branch before
  choosing a new one.

## Correction count

- **Input**: commits from `git merge-base origin/HEAD HEAD` (or the declared
  trunk) to `HEAD`. A failed merge base means not counted, never zero.
- **Window**: the commits after the rule's latest `Reassessed` trailer, or all
  of them when there's none.
- **Value**: how many commits in the window carry `Corrects: <rule>`.
- **Trigger**: value 2 before a third correction.

## Reassessment

- **Rule** and the commits it reviewed.
- **Intended outcome** and the binding decisions, by record slug or
  requirement id.
- **Failure**: the mechanism, or what remains uncertain.
- **Earlier corrections** and the assumption each made.
- **Alternatives**, each with the test that would tell it from the others.
- **Decision**: `continue`, `redesign`, or `escalate`, with the reason.
- **Obligations affected**: tests or plan rows the decision changes.
- **Lives in**: the body of the commit that carries `Reassessed: <rule>`. An
  escalation with no commit goes to the user and is appended at once under
  `## In Flight` in `session-summary.md`.

## Snapshot

- **Commit**: the approved sha on this branch.
- **Folder**: `<state-dir>/snapshots/1167-<short sha>/`, exported with
  `git archive`.
- **Adoption entry**: worktree, sha, and the `content_hash` from the
  worktree's `.wf-skills-manifest.json`, appended by hand to this feature's
  `snapshot.md`.
