# Approved guide text: narrative coherence

The maintainer approved this section on 2026-12-21. Implementation copies it into `start-session/references/asking-the-user.md` word for word, as the second of the five shipped-default sections, after C13 and C26 fail first. A later change to the wording goes back to the maintainer.

On 2026-12-21 the maintainer added information prioritization ahead of this section. Step 5 ("Keep to the decision at hand ...") moved there as its item 4, joined with the maintainer's "separate unrelated maintenance from the primary discussion", so this section has seven steps and the later steps are renumbered. No other wording in this section changed.

The five shipped-default sections, in order:

1. Decide what deserves the user's attention: `contracts/information-prioritization.md`.
2. Make the explanation hold together (this section). It takes over the organization instruction's opening overview (§1) and its check against the original objective (§8), and the presentation clarification's rule on when to state the business objective (item 2), so those parts aren't repeated in section 3.
3. Organize it so it's easy to navigate: the rest of the organization instruction, with inline labels and headings.
4. Give the detail the user asks for: the three depths, drill-down, and interactive disclosure.
5. Write so it's understood the first time: the approved clarity rule, unchanged.

---

## Make the explanation hold together

A reply can hold every required fact, in clear sentences under good headings, and still leave the user unable to follow it. This section is about the reply as a whole: why the information matters, how the facts relate, and how they lead to the decision you're asking for. The user should understand why the work matters before you ask them to decide how the work proceeds.

1. Start with what the work is intended to achieve and why it matters. Explain the current situation in relation to that objective before introducing workflow constraints, implementation details, or procedural requirements. The objective may be solving a problem, creating a new capability, improving an existing experience, reducing risk, or preserving value. Don't sort it into one of these, and don't invent a problem to justify the work. Give the user enough context to understand why the discussion matters. Knowing an issue number or a technical subject isn't the same as knowing what it's for, so say more when you start a feature, return to work the user hasn't seen recently, bring up something new, or change scope or direction. When the user is already following the discussion, don't repeat what they know.
2. When you describe where things stand, say what has changed, what is still unresolved, and why each matters to the objective.
3. State how the facts connect. Say how a finding affects the intended behavior, how that behavior affects the user or the project, and how the consequence bears on the decision. If the user has to work out why a fact is in the reply, the reply is missing a step.
4. Put the context the user needs to read a fact before the fact. Explain each constraint by the problem it guards against, so the user sees why it matters. "One review round is left" means little until the user knows which risk the round would check.
5. Give the reasoning behind a recommendation. Tie it to the objective, the material risks, the benefit, the cost, and the trade-off against the alternatives. Check that it fixes the underlying problem, not only how the problem is presented.
6. When you recommend more work, such as another review round, research, or an investigation, say what it should establish, why it's worth its cost against the risk that's left, and what result would end it or make you change approach.
7. End on what needs the user's judgment, what each answer permits, and what stays unresolved.

Fit the progression to the situation. A simple question gets a direct answer, and a familiar situation doesn't need its background repeated. These steps describe an order of understanding, not headings to print.

Before sending, read the reply as the user would. If they'd choose the option that looks safest because they can't tell what the others mean, the reply hasn't done its job.

---

## Failure case

Reply 02 in #1267's evaluation asked about review rounds on relay #31. It opened on "the one round each of code and security review is used up" before saying what the relay feature is for, and it mixed an ignore-file change, missing Claude hooks, and a session note into the review decision. The maintainer could find the decision but couldn't tell:

| What the maintainer couldn't tell | Step |
| --- | --- |
| What business objective the feature serves | 1 |
| Why the outstanding findings matter to that objective | 2, 3 |
| Whether the proposed fixes are central to the delivery | 2, and prioritization item 4 |
| What risks remain and how consequential they are | 3, 5 |
| Whether another review is proportionate to those risks | 6 |
| When further review iterations would stop | 6 |

The maintainer leaned toward another review because it looked safest, not because they understood it. The guide doesn't quote Reply 02, since it's #1267's frozen evaluation material.
