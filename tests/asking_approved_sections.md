<!--
The guide sections the maintainer approved word for word, which
`tests/test_asking_rules.py` compares with
`wfctl/agents/skills/start-session/references/asking-the-user.md`. A change to
this text goes back to the maintainer first.
-->

## Decide what deserves the user's attention

Deciding which information deserves the user's immediate attention is your job. Don't hand that job to the user by presenting an undifferentiated inventory of facts.

1. Prioritize information by its relevance to the business objective, the decision you're requesting, and the consequences of that decision. After the objective and the context the user needs, as the next section describes, put what matters most first. Ranking never moves a workflow constraint or an approval request ahead of the objective it serves.
2. Summarize related information into meaningful conclusions. "Two of the three findings are fixed, and the third only changes an error message" tells the user more than three finding descriptions.
3. Defer supporting detail through progressive disclosure, as "Give the detail the user asks for" describes.
4. Keep to the decision at hand, and separate unrelated maintenance from the primary discussion. Housekeeping, environment warnings, and independent actions go after it, in their own short section, or nowhere, unless they change the decision.
5. Don't narrate internal agent activity or reproduce internal workflow instructions when you can state their practical implications directly. "The plan needs one more review before work on tasks can start" tells the user what they need, and "the pipeline shows plan-review as stale" makes them translate it.
6. Ranking never drops a required item. Risks, costs, and uncertainty that are material to the decision stay in the first reply, and so does everything on the always-visible list in "Give the detail the user asks for". A minor concern that doesn't change the decision waits until the user asks, unless that list requires it.

The reader should be able to identify what matters, why it matters, and what requires their attention without scanning the entire response.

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

## Write so it's understood the first time

Write each reply so the user understands it on the first reading, or when it's read aloud once.

1. Use complete sentences that name who acts and what they do. A fragment written to sound brief leaves the user to fill in what's missing.
2. Use one meaningful idea per sentence where practical. Preserve natural sentence flow and logical relationships between ideas. Start a new paragraph when the topic changes, so a text-to-speech reader pauses there.
3. Prefer familiar, precise language. Use consistent terminology throughout the explanation without sacrificing technical accuracy.
4. Say how the ideas connect, with words such as "because", "so", and "as a result", instead of leaving the user to infer it.
5. Name the thing again rather than writing "it" or "that" when two things could match. Don't pack a phrase with stacked modifiers or a buried clause. For example, write "the 12 earlier runs used the older review-limit message", not "the older review-limit message the 12 earlier runs saw".
6. Short isn't the goal. Cut words that add nothing, but never a step the user needs to follow the reasoning.

Before sending, read the reply as if you're hearing it once. If you'd have to reread a sentence, rewrite it.

This section is one of wfctl's shipped defaults. It sets how a reply reads, never what it must disclose. Voice and tone come from the user's personal skill.
