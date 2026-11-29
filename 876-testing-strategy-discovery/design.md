# Testing strategy discovery

Contexts: design-method, architecture-records

## Problem Statement

Every repository that uses wfctl has a testing policy its maintainer approved,
and planning and review skills find the parts that apply to a change without
anyone repeating them.

## Recommended Direction

A new shipped skill, `testing-strategy`, runs discovery on a repository and
drafts its testing policy as proposed records. The maintainer accepts each one
with `wfctl arch accept`. The repo-wide policy applies to every change, and a
policy for one area of the code applies only to branches that change that area.
Planning and review skills (#877, #878, and #879) read the accepted policies
from `wfctl arch context`. `testing-policy-is-a-record.md` holds the decision.

The skill adds no command, no pipeline step, and no gate. wfctl's code doesn't
change. The skill reads what the repository already has, asks the maintainer
only what would change the policy, and writes two kinds of output:

1. Policy records, named with the `testing-policy` prefix and binding once
   accepted.
2. A notes page, `domain/testing-strategy.md`, holding the evidence and the
   interview status for each area. It binds nothing.

This branch also runs the skill on wfctl itself. The resulting
`testing-policy` record is proposed in this branch, and the maintainer accepts
it before the PR opens.

## Behavior

When no policy exists, the agent reads the README, `AGENTS.md`, CI, the test
setup, the accepted records, and the domain page. It asks only the questions
whose answers would change the policy, then writes `testing-policy` as proposed
and the notes page. It ends with:

```
Proposed, not in force yet. To approve it, run:
  wfctl arch accept testing-policy
```

When the repo-wide policy is accepted and one area needs more, the agent writes
`testing-policy-<context>`, with that context in its `governs` field. The record
lists only what it adds, under `## Adds`, and anything it loosens, under
`## Relaxes`.

When an area policy would weaken an inherited rule, the agent says so and offers
two options. Either the change goes under `## Relaxes` with a reason, so the
maintainer's accept authorizes it, or the inherited rule stays. The agent
never words a relaxation as an addition.

When a rule changes the policy and nobody can answer it from the repository,
such as which rounding rule governs a ledger, the record lists it under
`## Open decisions`. Each entry names who decides and the conservative default
that holds until they do. The agent never guesses.

The notes page tells a declined interview apart from one nobody offered:

```
ledger: interview offered 2026-11-28, declined; the repo-wide policy applies
attention: interview not yet offered
```

An unattended run produces the same output. The records stay proposed, and
the unanswered questions go under `## Open decisions`. The worktree guard
already blocks the PR until the records are accepted.

A policy change is a new record that supersedes the old one, and its name still
starts with `testing-policy`.

When planning finds no policy for a branch, it says so and keeps the
repository's existing rules, with no exemption assumed:

```
No accepted testing policy applies to this branch. Existing rules apply,
and no exemption is assumed.
```

## Boundaries and Ownership

The maintainer decides what the policy requires, which exemptions it permits,
and which inherited rules an area policy relaxes. The agent shouldn't, since it
would be approving the rules its own work is checked against.

wfctl decides which accepted policies apply to a branch, using the `governs`
match it already applies to every record. The skill doesn't select them itself.

The notes page informs the policy and never binds. Planning reads it as
background only.

wfctl's own policy proposes one exemption. A change with no runtime or
agent-facing effect, such as a typo in a document only people read, needs no
additional behavioral test. The agent classifies the change, an independent
reviewer validates the classification, and every existing check still runs.
That exemption binds only once the maintainer accepts `testing-policy`.

## Software design decisions

- docs/architecture/design/876-skill-has-no-adapter.md — the skill names the wfctl commands it runs and ships no adapter file; wfctl's own rules go in its `testing-policy` record

The `architecture-records` context makes no structural choice, since policy
records reuse the record format, the accept command, and the `governs` match
unchanged. A `brainstorm.software-design` claim records that.

## Level 3: checked and assumed

| Checked | Assumed |
| --- | --- |
| `load_records` globs one level, so `domain/` pages are never records | Every repository with the skill also has wfctl, since `install-skills` delivers it |
| The context parser reads only accepted domain pages with a `Contexts` line, so the notes page doesn't affect contexts | An agent reliably finds policy records by name prefix in `wfctl arch context` output (#877 confirms it) |
| The record parser reads frontmatter into a plain key-value map | An `inherits` field passes `wfctl arch check-accept` and `doctor` with no warning |
| | pfms isn't Python, and it needs nothing Python-specific from the skill |
| `wfctl arch accept` refuses a record with no drawing, so each policy record draws its authority flow | |
| The guard blocks a PR while a level-2 record on the branch is proposed | |
| Ten shipped skills call `wfctl arch context` from their `SKILL.md` | |

## Key Assumptions to Validate

- [ ] A run on wfctl produces a policy the maintainer accepts with few edits.
      Test it by running the skill and recording each edit the maintainer asks for.
- [ ] An area policy inherits the repo-wide policy without copying it. Test it
      with a sample `testing-policy-evidence-and-derivation`.
- [ ] A relaxation and a missing decision are surfaced, not accepted. Test both
      with prompts that push the agent toward each one.
- [ ] The contract holds outside Python and outside wfctl's domain. Test it with
      a run on pfms.

## MVP Scope

In scope:

1. `wfctl/agents/skills/testing-strategy/` with `SKILL.md`, a discovery
   question bank, and a policy record template.
2. The `/testing-strategy` command wrapper.
3. `testing-policy-is-a-record.md`, proposed for acceptance.
4. wfctl's own `testing-policy` record and `domain/testing-strategy.md`, both
   produced by running the skill.
5. A release note.

Not in scope: test planning (#877), testing review (#878 and #879), the defect
baseline (#871), and any gate.

## Not Doing (and Why)

- A cost budget for testing. #871 measures a baseline first, as #623 asks.
- A universal coverage or mutation threshold. #623 rules it out, and a
  repository's own policy may set one.
- A new pipeline step or gate. #623 rules it out, and the existing record
  approval already blocks the PR.
- The draft's `agents/openai.yaml` files. They're ChatGPT packaging, and wfctl
  doesn't use them.
- Copying book text or upstream skill text. The skill cites its sources and
  paraphrases the method from #623. No upstream file is adapted, so no license
  notice is added.

## Open Questions

- Read access to `/workspaces/pfms` for the second sample run.
- Whether #874's decision-capture research changes how answers are reused
  across sessions. It's related research, not a blocker.
