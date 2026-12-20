---
status: proposed
diagram: component
governs: session-continuity, design-method
supersedes: questions-asked-by-shared-method
---

# One wfctl standard sets how agents explain decisions

## Decision

wfctl ships one communication standard, and every wfctl skill that asks the
user a question links to it instead of repeating it, such as the speckit.clarify
wrapper and speckit-orchestrate. The standard covers five
things:

1. Who decides. The agent settles a routine engineering choice and reports it.
   It asks the user about a business rule, a material risk, a change to an
   accepted decision, or an approval the workflow reserves for them.
2. What a reply holds. The first reply gives the problem, the recommendation,
   and each decision needed, and it keeps material risks, unknowns, costs, and
   what each approval permits visible.
3. How a reply is organized. The standard sets the reply's structure, such as
   a title, labels, and headings, and how detail is revealed in stages as the
   user asks for more.
4. Clarity. The standard sets how sentences read, so the user can understand
   a reply on the first reading or when it's read aloud.
5. How to wait. The agent shows a pending question once, and silence is never
   an answer.

One reply can ask for several decisions when each one can be answered on its
own. Each decision is its own question with its own approval boundary, so a
yes to one approves nothing else.

The user's personal skill sets voice and tone and nothing else. Whether a reply
is reformatted, checked, or rewritten before the user sees it is decided in
#1267, not here.

If the question comes from a review finding or a change in scope, the findings
method (`resolving-engineering-findings`) decides whether the user has to
answer it. The standard still covers how the reply is written.

## Boundary

![One wfctl standard sets what a reply holds and how it's organized, and the personal skill sets only voice and tone.](drawings/shared-communication-standard-component.svg)

The skills that ask link to the standard. The standard sets the content and
organization of the reply to the user, and the personal skill adds voice and
tone. The red edge is what the personal skill never sets: what a reply holds or
how it's organized.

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

## Direct baseline

Keep `questions-asked-by-shared-method` as it is, and change the maintainer's
personal skill to carry the organization rules. A draft of that change already
exists. This fixes replies on the maintainer's machine and changes nothing in
wfctl. However, every other project using wfctl would still get replies whose
organization depends on whatever personal skill its user has, or none. wfctl
also couldn't evaluate its own communication standard, because the result
would depend on a file wfctl doesn't ship.

## Owns truth

wfctl sets what a reply holds, how it's organized, and how clearly it reads.
These decide whether the user can understand the decision and what each
approval permits, and the decisions and approvals come from things wfctl ships,
such as accepted records, review rounds, and the pipeline's stops. A personal
skill shouldn't set them, since only one user has it and wfctl can't test it.

The personal skill sets voice and tone. wfctl shouldn't set those, for the
reason #485 gave.

The skills that ask shouldn't each carry the standard. There are 33 of them,
and the copies would drift apart as each one is edited.

## Considered

- **Amend `questions-asked-by-shared-method`.** The rules about who decides and
  how to wait carry over unchanged. We didn't choose this because the change
  moves the reply's organization from the personal skill to wfctl, and a change
  in who owns something is a new record.
- **The maintainer's personal skill only.** This is the baseline above.
- **Ship `conversation-response-shape` again.** It already reaches the
  maintainer's agents on every prompt. We didn't choose this because it would
  impose one person's voice and tone on every project, which #485 ended.
- **Put the organization rules in each skill that asks.** About 15 of them
  already carry their own fixed-format instructions, such as one question at a
  time or an exact number of options. We didn't choose this because those
  copies already conflict with each other, and more copies would conflict
  further.

## Consequences

- The skills that carry their own fixed-format instructions change to link to
  the standard instead. Each skill's owning branch makes that change.
- The revision of the maintainer's personal skill stays a proposal. The
  maintainer decides whether to apply it, and wfctl doesn't install it.
- The standard is evaluated without the personal skill first, then with it, and
  each run records which instructions were active. That shows whether the
  standard works on its own and where the two conflict.
- The standard grants no approval. Merging, accepting a record, signing off,
  and waiving a review still need the user.

## Log

- 2026-12-20  proposed    — #1181: replies that followed the asking rules were still hard to decide from, and the organization that fixes them was left to a personal skill
