---
status: accepted
diagram: component
governs: session-continuity, design-method
supersedes: questions-asked-by-shared-method
---

# One wfctl standard sets how agents explain decisions

## Decision

wfctl ships one communication standard. Every wfctl skill that handles user
interaction by asking a question, such as the speckit.clarify wrapper and
speckit-orchestrate, uses it and links to it instead of repeating it. The
standard is opinionated by default and customizable by design. It splits a
reply into three responsibilities:

1. **Required information.** wfctl sets what every reply that asks for a
   decision must include. It's always included, whatever user preferences
   say:
   1. Who decides. The agent settles a routine engineering choice and reports
      it. It asks the user about a business rule, a material risk, a change to
      an accepted decision, or an approval the workflow reserves for them.
   2. Material risks, unknowns, and costs that affect the choice.
   3. What each approval permits, and what stays pending after it.
   4. Which approvals stay separate. One reply can ask for several decisions
      when each one can be answered on its own. Each decision is its own
      question with its own approval boundary, so a yes to one approves
      nothing else.
   5. When to wait for an answer. The agent shows a pending question once, and
      silence is never an answer.
   6. Minimum decision context. When requesting a consequential decision,
      provide enough context for the user to understand the intended outcome,
      why the situation matters, and how the available choices affect that
      outcome. Use the context already established in the conversation. This
      protects informed judgment and leaves presentation, organization,
      formatting, voice, tone, and explanatory depth flexible.
2. **Shipped defaults.** wfctl ships opinionated defaults for the reply's
   presentation: its organization, progressive disclosure (revealing detail
   in stages as the user asks for more), and clarity. Every agent gets these
   defaults with no configuration. Later, user preferences may override or
   disable them (#1338), but they override defaults only. Changing how a
   reply reads never removes the required information.
3. **Voice and tone.** The user's personal skill sets voice and tone.

Whether a reply is reformatted, checked, or rewritten before the user sees it
is decided in #1267, not here.

If a finding comes from a review or a change in scope, the findings method
(`resolving-engineering-findings`) stays separate from the standard. It
determines whether the finding needs a user decision, and the standard governs
how the agent presents it.

## Boundary

![wfctl's standard always includes the required information and ships defaults a user can later override, and a personal skill sets only voice and tone.](drawings/shared-communication-standard-component.svg)

Key: a solid outline always applies. A dashed outline or a dashed arrow is a
shipped default or the planned override from #1338, which doesn't exist yet.

The user interaction skills use the standard. The required information is
always included in the reply to the user, the shipped defaults shape its
presentation, and the personal skill sets voice and tone. If a finding is
involved, the findings method tells the agent whether the user decides. User
preferences will be able to override the shipped defaults once #1338 ships.
The red edge is what neither a preference nor a personal skill can do: remove
the required information.

## Context

The record this one replaces, `questions-asked-by-shared-method`, gave wfctl
who decides and what a question contains. It left tone, length, and format to
the maintainer's personal skill, `conversation-response-shape`, because wfctl
stopped shipping that skill in #485 when tone was judged a personal preference.

Replies that followed the shared asking rules were still hard to decide from.
On 2026-12-20 the maintainer reviewed replies from #1038 and #1267. The long
versions put all the analysis up front, and the short rewrites dropped what the
maintainer needed to understand the decision. The version the maintainer
approved used a descriptive title, labeled lines for the problem and the
recommendation, numbered decisions, and topics to explore further. Each of
those is organization, which the old record left to the personal skill.

The personal skill pulled the other way. It asks for a few sentences, no bold,
tables only on request, and one question per reply. As a result, the quality of
a reply depended on which personal skill was installed, and wfctl couldn't
guarantee that an agent gave the user enough to make an informed decision.

Moving every rule into wfctl would fix that, but it would take away a choice
users should have. How a reply is organized is partly a preference, while what
it must disclose is not. That's why the standard separates the two.

The first version of this record left the business context to the narrative
coherence default, which tells the agent to start from what the work is for.
Because #1338 lets a user turn a default off, that would also remove the
context the user needs to judge a consequential decision. That's why minimum
decision context is the sixth required item. It sets what the user has to
understand, and the coherence default still sets how the reply presents it.

## Direct baseline

Keep `questions-asked-by-shared-method` as it is, and change the maintainer's
personal skill to carry the organization rules. A draft of that change already
exists. This fixes replies on the maintainer's machine and changes nothing in
wfctl. However, every other project using wfctl would still get replies whose
organization depends on whatever personal skill its user has, or none. wfctl
also couldn't evaluate its own communication standard, because the result
would depend on a file wfctl doesn't ship.

## Owns truth

wfctl sets the required information, which always applies. It decides whether
the user can make an informed decision and knows what each approval permits,
and the decisions and approvals come from things wfctl ships, such as accepted
records, review rounds, and the pipeline's stops. No preference or personal
skill should remove it, since a reply without it can lead the user to approve
something they didn't mean to.

wfctl also sets the shipped defaults, so that every user gets a reply that's
organized and clear without configuring anything. The user will be able to
override or disable them, because they shape how a reply reads, not what it
must disclose. #1338 owns that mechanism.

The personal skill sets voice and tone. wfctl shouldn't set those, for the
reason #485 gave.

The skills that ask shouldn't each carry the standard. There are 33 of them,
and the copies would drift apart as each one is edited.

## Considered

- **Amend `questions-asked-by-shared-method`.** The rules about who decides and
  when to wait for an answer carry over unchanged. We didn't choose this
  because the change moves the reply's organization from the personal skill
  to wfctl, and a change in who owns something is a new record.
- **The maintainer's personal skill only.** This is the baseline above.
- **Ship `conversation-response-shape` again.** It already reaches the
  maintainer's agents on every prompt. We didn't choose this because it would
  impose one person's voice and tone on every project, which #485 ended.
- **Make every rule required.** This gives the most consistent replies. We
  didn't choose it because organization and wording are partly a matter of
  preference, and a user who reads differently should be able to change them
  without losing the required information.
- **Put the organization rules in each skill that asks.** About 15 of them
  already carry their own fixed-format instructions, such as one question at a
  time or an exact number of options. We didn't choose this because those
  copies already conflict with each other, and more copies would conflict
  further.

## Consequences

- Until #1338 ships, the shipped defaults apply to everyone, and there's no
  setting to change them. #1181 doesn't wait for #1338, and this delivery
  doesn't build the override.
- The skills that carry their own fixed-format instructions change to link to
  the standard instead. Each skill's owning branch makes that change.
- The README's "What it adds" section describes the shared approach once it's
  delivered. It says that agents receive common guidance and may phrase
  replies differently. It doesn't promise identical output, and it doesn't
  mention user preferences until #1338 ships them.
- The revision of the maintainer's personal skill stays a proposal. The
  maintainer decides whether to apply it, and wfctl doesn't install it.
- The standard is evaluated without the personal skill first, then with it, and
  each run records which instructions were active. That shows whether the
  standard works on its own and where the two conflict.
- The standard grants no approval. Merging, accepting a record, signing off,
  and waiving a review still need the user.

## Log

- 2026-12-20  proposed    — #1181: replies that followed the asking rules were still hard to decide from, and the organization that fixes them was left to a personal skill
- 2026-12-20  accepted    — confirmed with --yes at a terminal · drawing drawings/shared-communication-standard-component.svg sha256:7ee052b5c5b5
- 2026-12-21  amended     — #1181: minimum decision context becomes the sixth required item, in the maintainer's wording, so turning off the coherence default can't remove it
- 2026-12-21  accepted    — approved at the permission prompt · drawing drawings/shared-communication-standard-component.svg sha256:7ee052b5c5b5
