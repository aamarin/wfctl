# wfctl domain vision

<!-- The product-level page: the vision statement and which capability is
     core, supporting or generic. A capability that earns a model gets its own
     domain/<capability>.md and links back here. This page describes; the
     records under the arch root decide. -->

State: exploratory
Person who knows the domain: Andre Marin
Last checked against the code: 2026-12-09, c45d4750
Records this model draws on: `session-state-is-re-derived`, `wfctl-runs-the-verification`, `a-run-cursor-is-execution-state-not-evidence`, `pipeline-state-is-one-payload`

## Domain vision statement

Others can run the work. wfctl answers: what does the durable evidence prove
happened?

wfctl's core is evidence-derived workflow truth. It reads durable
feature artifacts, verification results, and architecture records to determine
what obligations have actually been satisfied, what is still pending, what is
inapplicable, and what needs human attention. It does not let an agent, runner
cursor, session file, dashboard, or terminal state certify completion for
itself.

The states it names are done, pending, not applicable with a reason,
verification state, architecture obligations, and human attention required.
The last three are what make it more than a progress tracker. Its verbs are
derive, verify, explain and project — never orchestrate, remember or execute.

The core is that capability, not the current command set. Commands may move
or shrink while the capability stays. `resume` belongs to the core only as a
projection of derived state; if it ever owns a remembered execution position,
it competes with Spec Kit and leaves the core.

The second thing wfctl carries is the method around Spec Kit. Its purpose is
to reduce AI slop: brainstorm the architecture and design up front, and think
the structure of the code through well enough before it is formalized into a
spec, then carried through Spec Kit into implementation. It
also has to leave enough detail and understanding behind, across sessions, that
the agent does not go off the rails. The design passes before Spec Kit
(issue intake, brainstorm, the four design levels, domain modeling), the test
plan and its independent review before code, and the passes after Spec Kit
(decompose, and the refactor pass inside implement) are that method today.

The method is opinionated on purpose. It scales one developer's preferred
process: the formal architecture, design and domain modeling before coding
that real-life schedules rarely leave time for, done every time because an
agent does the legwork and wfctl holds the work to what was decided.

This is where the learning has not stopped. Gaps in the design process, in the
systematic way decisions are made, and in how agents report back keep turning
up. Two landed within days of each other: a refactor pass that `clean-code`
runs over a finished implementation before `verify` (#463), and `model-the-domain`
as a second level-2 method (#464). Each one changes what an agent is told to do and what evidence it leaves,
and the evidence is what connects this half to the first: a design decision
that reaches disk is one wfctl can later hold the work to.

The method is business-driven. Each change starts from the problem it solves,
the value to the project and its stakeholders, its risks, and the outcome we
want. Those answers decide the order of the work and how deep each step
goes. Value includes preserving value, reducing risk, and using resources
responsibly, not only a financial return. Effort is proportional. A change
that alters no behavior, makes no significant design decision, and moves no
ownership skips the spec steps. A test plan's depth follows the route and the
testing policy, and the agent can plan deeper when the risk calls for it.
Domain modeling runs only where the complexity is in the business rules.
Tokens, context, time, the maintainer's attention, and maintenance are design
constraints, and no budget waives verification, security, or the
maintainer's authority. The review round cap ends a review, and a sign-off
covers what the last round didn't read.

The method is shared, and the context is not. The skills are the same in every
repository, while each repository keeps its own domain model, accepted
records, testing policy, and `wfctl.json`, so agents reuse decisions the
repository already approved instead of rediscovering them for each issue.

Improving the method from evidence is planned rather than shipped. #1055
tested what the artifacts wfctl already keeps can show and proposed a
retrospective method, #1062 is piloting it, #1038 measures review yield, rework,
and token cost, and #873 researches a shared proportionality policy. A change
to the method still lands only once the maintainer approves it.

Across many worktrees, the same truth answers one more question: which of them
needs a human now. That judgment is core; the screen that shows it is not.

wfctl is for developers running AI coding agents in parallel, whether those
agents run autonomously or with the developer heavily in the loop. Its skills,
steps, and sub-step controls let a developer decide how deeply they want to be
involved in each feature. wfctl works out which step each feature is on from
the files the work leaves behind, so nobody has to keep track of it, and that
matters in three places:

1. A session restart partway through a feature, where the next session has
   only what reached disk.
2. Parallel worktrees, where more features are in flight than one person can
   keep track of.
3. A handoff to a session that was not present for the decision it now has to
   carry out, on one of several features in flight.

**Where it sits beside Anthropic's long-running harness.** The problem is the
same one — work that outlives a context window, handed from one fresh session
to the next through durable artifacts rather than memory. The answer differs in
who interprets the artifacts. In Anthropic's harness the agent itself flips a
feature's `passes` field after testing
([effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents),
checked 2026-09-24). In wfctl the agent may write evidence, but it is never the
authority that interprets that evidence as completion.

## Subdomains

| Capability | Core, supporting or generic | Why | Owner | What changes it |
| --- | --- | --- | --- | --- |
| Status and gate derivation — done, pending, not applicable, attention | core | Q1: the distinctive answer; nothing bought off the shelf computes it | wfctl | A new kind of evidence, or a new state a step can be in |
| `verify` and its recorded verdict | core | Q1: the agent never certifies its own completion | wfctl | A repo's verification shape wfctl cannot run |
| Architecture records read as obligations — `arch context`, `arch none`, placement | core | Q1: obligations are among the states it names | wfctl | A new kind of record, or a new reader of the arch root |
| Attention across worktrees — which one needs a human, and why | core | Q2: the derived truth applied to N worktrees; #424. Today `wfctl status --json` reports `attention` for one branch, and the view across worktrees is planned (#487) | wfctl | A new reason a worktree can need a human |
| The design method around Spec Kit — issue intake, brainstorm, and the design levels before it, the test plan and its review before code, decompose and refactor after it | core | Q4: still evolving as gaps in the design process are found (#463, #464) | wfctl's skills | A gap found in the process, the decisions or the agent's output |
| install-skills and doctor drift | supporting | Q3: important because the method ships through it, but a plain build loses nothing distinctive; Q4: stable once every agent discovers skills correctly | wfctl | A new agent host, or a change in how agents discover skills |
| `/start-session` and `/end-session` handoff, and the restart hook | supporting | Q3/Q4: critical to continuity and unchanged in practice; they project derived state and carry the one thing that cannot be derived — the handoff prose | wfctl | A new host whose sessions end differently |
| The dashboard TUI — rows, keys, refresh | supporting | Planned, nothing ships yet (#487). Q2: custom because nothing reads wfctl, but a plain build would do; it never certifies anything | wfctl | The attention question it renders |
| History selection for a personal coding skill: attribute a developer's Git history, group it, and keep later work unseen | supporting | Planned, nothing ships yet (#1304). Q3, and the agent's reading until Andre confirms it: custom because no tool splits history this way, while wfctl's core would lose nothing without it | wfctl | A new kind of history source, or a leak the split didn't catch |
| Worktree discovery and lifecycle — workmux, tmux | generic | Q2: workmux is the only lifecycle authority; the planned dashboard hands requests to it | workmux | — |
| Tracker and code review adapters. GitHub ships for both, while Jira for issues and Gerrit for code review are planned | generic | Q2: nothing distinctive in talking to a tracker or a code review tool | each tool's CLI | — |
| Spec Kit step sequencing | generic | Q2: Spec Kit runs the steps; wfctl reads what they left | Spec Kit | — |

## Open questions

| Row | Question or conflict | Why it matters | Who can answer | Next evidence |
| --- | --- | --- | --- | --- |
| O1 | Install-skills is stable only once skills are discovered correctly on hosts other than Claude, which has not been tested | Until then a new host may reopen it as more than supporting | Andre | A run on a second agent host |
| O2 | The design method is core and ships as skill prose, while the other core rows are code | Core prose has no check behind it unless `a-rule-is-expressed-as-a-check` finds an artifact to read | Andre | The follow-up gate on this page's own classification |

## What reopens this page

- A capability a branch touches that has no row above.
- `resume`, or any other command, starting to keep a position it did not derive.
- The dashboard, or any other view, starting to decide something rather than show it.
