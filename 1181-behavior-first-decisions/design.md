# Agents ask about behavior, not implementation

Contexts: session-continuity, design-method

## Problem Statement

A maintainer running several worktrees reads an agent's question once and knows
what happens today, who it affects, what the agent recommends, and what they're
deciding. They don't need to read the implementation first or ask another tool
to explain it.

Currently, questions open with implementation details, and some ask for
decisions the agent could have made (#1181).

## Who it's for

The maintainer of any project that uses wfctl, with or without Spec Kit. The
change works when the maintainer understands the consequence from the first
message and still makes every decision that belongs to them. Fewer questions
alone don't count as success.

## Recommended Direction

wfctl ships one set of asking rules, and each skill that asks the user a
question links to them. The rules are in
`start-session/references/asking-the-user.md`, since every session loads
`start-session`. The maintainer's personal reply skill keeps tone and length,
and gets a short section on decision requests as a proposed diff.

## Behavior

### Who decides

The agent checks this before it asks anything.

| Question | Who decides |
| --- | --- |
| A choice that fits the accepted requirements and records, including one an accepted record already settles | Agent, which reports it as its own decision |
| A routine correction that stays within the accepted requirements, the architectural decisions, and the agent's existing authorization | Agent, which reports it |
| A business rule no source states | User |
| A material risk the accepted records don't cover | User |
| A change to an accepted decision, or an exception to a required check | User |
| An approval the workflow reserves, such as a merge, a sign-off, or more review rounds | User |
| A review finding, or a change in scope | `resolving-engineering-findings` says who |

If the agent can't tell which row applies, it checks the requirements and accepted
records that apply. If they don't settle it, it treats the decision as the user's and
says what it's unsure about. A decision the agent made is never recorded as the user's.

### What a question contains

1. What happens now, who it affects, and why it matters.
2. The realistic alternatives, and what each would mean for the people affected.
3. The recommendation and the evidence for it. The agent recommends the smallest
   action that is enough. If the evidence doesn't support a recommendation, the
   agent says so.
4. What stays at risk or unknown, and the cost of another round of work when
   that affects the choice.
5. The decision, written as a question. Independent approvals can share a message, but
   each one is its own question and needs its own answer. For example, allowing more review rounds doesn't accept the unreviewed commits.

Technical detail follows only when it changes the decision or the user asks for
it. These are the things a question has to make clear, not headings to fill in,
and a simple question may need two sentences.

### Other messages

| Message | What the user should be able to tell |
| --- | --- |
| Decision request | Work is waiting on them, and for what |
| Recommendation | What the agent will do, with no reply needed |
| Progress | Where the work stands |
| Warning | What could go wrong, and whether they need to act |
| Completion | What is done, and what is still open |
| Comprehension question | It tests their understanding and decides nothing (`/plan-walkthrough`) |

### While a question is open

```
agent asks                       the question, once in each session
new session, question still open the question, once
hook tells the agent to go on    "Still waiting on your answer above."
user asks for detail             the detail, then the same decision in one line
user doesn't answer              the question stays open, and nothing is approved
nobody can answer                the calling skill's own rule applies, such as the
                                 one in the /speckit.clarify wrapper
```

### Before and after

The examples on the issue are the evaluation cases. Three of them, reworded:

1. **A stale handoff (#434).** Before, the agent described moved hooks, changed
   spec files, and resolved findings, then asked about the remaining blocker.
   After: "When an agent adds a question to the handoff, wfctl treats the whole
   handoff as current, even if the rest is out of date. An agent could then act
   on old instructions. I recommend that adding a question no longer clears the
   out-of-date warning. Do you agree?"
2. **Review rounds (#1207).** Before, the agent asked for a sign-off to get more
   review rounds. After: "The review has used all its rounds, and the latest
   commits haven't been reviewed. I recommend allowing another round, since a
   sign-off would also accept those commits without a review. Should I run
   one more round?"
3. **Late tests (#696).** Before, the agent asked three things, including whether
   to correct the test plan. After, it corrects the plan itself, reports that,
   and asks: "These tests fail on the old code and pass on the new code, so they
   do catch the bug. But they were written after the fix, and the testing policy
   requires them first. I recommend an exception for this change only. Do you
   approve it?"

## Boundaries and Ownership

1. wfctl's asking rules set who decides and what a question contains. The skills
   that ask link to the rules and don't repeat them.
2. `resolving-engineering-findings` sets who decides a finding or a scope change.
   #1183 is the only issue that edits that skill.
3. The personal reply skill sets tone, length, and format for the maintainer.
4. wfctl decides whether a question is still open, which #1104 adds. The asking
   rules tell the agent to write a request as a question, because #1104 detects
   the question mark.

The record is `docs/architecture/questions-asked-by-shared-method.md`. The
maintainer accepted it on 2026-12-15.

## Software design decisions

- docs/architecture/design/1181-asking-rules-reference-file.md — the asking rules are a reference file in `start-session`, read only when an agent asks

## Skills that ask

| Skill or command | Change |
| --- | --- |
| `start-session` | Holds the rules. Step 8 tells the agent to read them before asking |
| `/speckit.clarify` wrapper | Links to the rules, and puts the behavior before the options table the vendored skill requires |
| `speckit-orchestrate` | Links to the rules where a run stops for a person |
| `architecture-decisions` | Links to the rules where it asks the user to accept a record |
| `speckit-brainstorm` | Links to the rules for design questions, since `brainstorming` is vendored |
| `testing-strategy`, `end-session`, `/plan-walkthrough` | No change. Their questions are already fixed interviews, yes or no prompts, or comprehension questions |
| `resolving-engineering-findings`, `test-planning`, `design-passes`, `pre-open`, `opening-a-change`, `/speckit.analyze`, `/speckit.implement` | #1183 edits these and links to the rules |
| `/plan-review`, `testing-review`, `/speckit.tasks` | Wait for #1182 and #1190 |
| `fanning-out-code-review` | Not edited here, since #1207 may change it |

## Claims

| Checked | Assumed |
| --- | --- |
| `start-session` step 8 already covers recording a question and holding for the answer | An agent opens the rules before it asks |
| `conversation-response-shape` is personal, and #485 removed it from wfctl | The same rules work for agents other than Claude |
| `opening-a-change` is the only shipped skill that names it | #1104 merges first, so step 8 is edited on top of its change |
| wfctl already supports a short per-prompt reminder for a skill | |

## Evaluation

1. Give fresh sessions the same sanitized cases, with and without the rules.
   Include cases where the agent should decide without asking.
2. Compare who decided, whether the consequence and the recommendation are clear,
   and whether each approval stayed with the maintainer.
3. Pilot in normal work. Record clarification exchanges and unnecessary
   questions that the session logs show.
4. Report a conversation that happened outside the session as unknown, not as
   zero. Report estimated savings as estimates.

## Limits

wfctl can't control every sentence a model writes. A Stop hook runs after the
user has read the message, and text printed between tool calls has no check.
The rules stay prose, so an agent can still ignore them.

## Key Assumptions to Validate

- [ ] Agents open the file before asking: check the transcripts of the evaluation sessions. If they don't, add the per-prompt reminder.
- [ ] The rules don't make agents decide something that belongs to the user: include a case for each approval.
- [ ] The maintainer understands the revised questions without another explanation: the maintainer judges the evaluation cases.

## MVP Scope

In: the rules file, the links in the five skills above, the proposed diff for
the personal skill, the evaluation cases, and a release note.

## Not Doing (and Why)

- A new skill, pipeline stage, or required model call. An existing skill can hold the rules.
- A fixed question template or status table. A simple decision may need two sentences.
- A check on finished replies. #476 retired one because it ran after the user had read the reply.
- Enforcing the hold on an open question. #1104 does that.
- Saving decisions for later reuse. That's #874.
- Editing vendored skills. The next upstream pull would revert it.

## Variations set aside

- The personal skill only: other projects wouldn't get the rules.
- A model that rewrites each question: it adds a call to every question.
- A command that prints a formatted question: it becomes the fixed template the maintainer rejected.

## Open Questions

None block the design. The maintainer still has to approve the final text of the rules and decide whether to apply the diff to their personal skill.
