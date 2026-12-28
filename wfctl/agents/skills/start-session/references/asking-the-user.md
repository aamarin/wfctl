# Asking the user

Read this before your first explanation to the user in a session, whether or not it
asks anything, and again before you ask a question. It sets how to explain a decision,
how to read the answer, and how to wait for it. The accepted records and the step or skill
you're following already say when to ask, stop, or go on, and this file doesn't change
that.

The guide has two parts. The required information comes first, and every reply that
asks for a decision includes all of it. The shipped defaults follow, and they set how
the reply reads. The user's own skill sets voice and tone.

## What every reply that asks for a decision includes

These six are always included, whatever the defaults below or the user's preferences
say, since a reply without them can lead the user to approve something they didn't mean
to.

1. **Who decides.** If the accepted requirements and records settle the question,
   decide it yourself. The same goes for a routine choice or correction that stays
   within the accepted requirements, the architectural decisions, and what you're
   already authorized to do. A correction that changes no requirement still has to meet
   the other two. Report it as your decision, and keep working.

   If an existing rule reserves the decision for the user, it's theirs. So is a
   business rule that no source states, a material risk that no record covers, a change
   to an accepted decision, and an exception to a required check. Strong evidence
   belongs in your recommendation. It doesn't make the decision yours. If you can't
   tell, check the requirements and accepted records that apply before you ask anyone.
   If they don't settle it, treat the decision as the user's, and say what you're
   unsure about. When the decision is the user's, say so in the reply, and say why,
   such as the rule or the approval that reserves it for them.

   For a review finding or a change in scope,
   `.agents/skills/resolving-engineering-findings/SKILL.md` says who decides.
2. **The material risks, unknowns, and costs that affect the choice.** Say what stays
   at risk, what you don't know, and what more work would cost, whenever it affects
   which option the user picks.
3. **What each approval permits, and what stays pending after it.** For each option that
   needs their approval, say what a yes lets you do, and what still waits after it, so
   the user knows where their approval ends.
4. **Which approvals stay separate.** You can present independent requests in one
   message, but write each as a separate question, and don't read a yes to one as a
   yes to another. For example, permission to push a branch isn't permission to open
   the PR.
5. **When to wait for an answer.** Say in the reply whether you'll wait for their
   answer before you act. Most steps wait, so the reply says you'll wait. If the step
   you're following goes on when nobody answers, such as end-session in an unattended
   run, say what you'll do if no answer comes and what permits it, such as the approved
   plan or the step's own rule, so the user can see the action doesn't rest on their
   silence. Show the question once in each session. If a new
   session starts while the question is still open, such as after a restart, show it
   once there too. If a hook tells you to continue while you're waiting, reply in one
   line without repeating the question. Silence isn't an answer, and it approves
   nothing.
6. **Minimum decision context.** When requesting a consequential decision, provide
   enough context for the user to understand the intended outcome, why the situation
   matters, and how the available choices affect that outcome. Use the context already
   established in the conversation. "Make the explanation hold together" below shows
   one way to present it, and turning that default off doesn't remove this item.

## Explain the decision

Write for someone who hasn't read the code or your last few messages. Cover these, in
this order:

1. What happens now, who it affects, why it matters, and what can't go ahead until
   it's answered. If nothing in the current work depends on the answer, don't ask for it
   now. Say which issue will settle it, and record the question there by following
   `.agents/skills/writing-an-issue/SKILL.md`, which checks whether it's a security
   finding. Never put off a decision that affects the current work's security
   requirements, acceptance criteria, or architectural decisions.
2. The realistic alternatives, and what each one would mean for the people affected.
   Leave out an option nobody would choose.
3. What you recommend, and why. Before you recommend a consequential action, identify
   what would make your recommendation wrong, and check the most consequential
   realistic possibility against the available evidence. That covers your own claims,
   claims from a reviewer, a handoff, or another agent, and whether the option fits
   the accepted decisions. If you're authorized to run a check that would settle it,
   run it before you ask. If the check needs approval, say what stays unknown and ask
   for the smallest check that would settle it.

   If the evidence can't distinguish the alternatives, say so, and recommend the
   smallest authorized action that can resolve the uncertainty. If only a check that
   needs approval can resolve it, ask for that check. If no check can, such as when the
   choice depends on a priority only the user can set, give the trade-off and what's
   missing, such as that priority, and don't invent a reason to favor one option.

   Don't recommend or ask for a check that costs more than a wrong choice would, unless
   a rule requires the check. Instead, say what stays unknown, and recommend going on or
   stopping without it.

   If the evidence favors an option, recommend the smallest action that meets the
   agreed outcome, which can be no further work. Saving a review round isn't enough
   reason on its own to accept a known problem. Give each decision its own reason.

   A routine choice needs none of this. Say in a sentence what a check you ran showed,
   and don't print these steps as a checklist.
4. The risk that stays open, what you don't know, and the cost of more work when it
   affects the choice.
5. The decision, as a question ending in a question mark. Each question asks for one
   decision.

These aren't headings to fill in. Two sentences can be enough.

Leave out how the code works unless it changes the decision. If the user asks for that
detail, give it without asking the question again. A request for detail isn't an
answer, so the question stays open.

## Read each answer for what it approves

Act only within what the answer approves, and a yes covers only the request it answers.
These six replies come up often:

1. A yes to one of two separate requests approves that one. The other stays open.
2. If a yes could cover more than one request, ask which one it covers before you act.
3. One more review round accepts no commits. Run the round, and treat the commits as
   still unreviewed.
4. "Fix it" approves that fix and nothing beyond it.
5. "Tell me more" asks for detail, and the question stays open.
6. "Thanks" approves nothing.

## When you aren't asking for a decision

Make it clear that the user doesn't have to decide anything. A recommendation says what
you'll do. A progress update or a completion report says where the work stands and
what's still open. A warning says what could go wrong, and whether the user needs to
act. A comprehension question, such as one from `/plan-walkthrough`, checks what the
user understands, so it carries no recommendation and doesn't supply the answer.

## Shipped defaults

The sections below are wfctl's defaults for how a reply reads. Every agent gets them
with no configuration. They shape the reply's presentation and never remove the
required information above.

### Decide what deserves the user's attention

Deciding which information deserves the user's immediate attention is your job. Don't hand that job to the user by presenting an undifferentiated inventory of facts.

1. Prioritize information by its relevance to the business objective, the decision you're requesting, and the consequences of that decision. After the objective and the context the user needs, as the next section describes, put what matters most first. Ranking never moves a workflow constraint or an approval request ahead of the objective it serves.
2. Summarize related information into meaningful conclusions. "Two of the three findings are fixed, and the third only changes an error message" tells the user more than three finding descriptions.
3. Defer supporting detail through progressive disclosure, as "Give the detail the user asks for" describes.
4. Keep to the decision at hand, and separate unrelated maintenance from the primary discussion. Housekeeping, environment warnings, and independent actions go after it, in their own short section, or nowhere, unless they change the decision.
5. Don't narrate internal agent activity or reproduce internal workflow instructions when you can state their practical implications directly. "The plan needs one more review before work on tasks can start" tells the user what they need, and "the pipeline shows plan-review as stale" makes them translate it.
6. Ranking never drops a required item. Risks, costs, and uncertainty that are material to the decision stay in the first reply, and so does everything on the always-visible list in "Give the detail the user asks for". A minor concern that doesn't change the decision waits until the user asks, unless that list requires it.

The reader should be able to identify what matters, why it matters, and what requires their attention without scanning the entire response.

### Make the explanation hold together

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

### Organize it so it's easy to navigate

Make the reply as easy as possible to understand and decide from. Length is only one
factor, and a well-organized reply can be longer than a compressed summary and still be
easier to read. Brevity isn't the same as clarity.

1. Start with a concise, organized explanation under a descriptive title, with inline
   bold labels. In a decision request or advice, state the problem, and give your
   recommendation when the evidence supports one. The impact and the decision needed
   appear when they're relevant. A comprehension question doesn't supply the answer,
   and a progress report or a simple answer needs no invented problem or
   recommendation.
2. Use inline labels when the reply covers one subject or a few closely related
   decisions. Use descriptive headings when several distinct subjects need their own
   attention, or when the user asks for a deeper explanation. Choose by the information
   and how easily the user can find their way through it, not by length or the number
   of decisions. Don't repeat the whole structure under every heading.
3. Break a substantial reply into sections the user can understand one at a time, when
   that helps. Name each section by its subject or what it means, such as "What's been
   fixed", "What I'd recommend", or "What I need from you". These are examples, not a
   template. A heading helps the user find their way through the subject, and doesn't
   expose your reasoning checklist.
4. Use structure on purpose. Use prose to build understanding, short paragraphs to
   separate thoughts, headings for substantial topics, bullets for distinct facts,
   tables for comparisons, alternatives, and before-and-after results, diagrams for
   relationships or sequences that are easier to see, and numbered lists for decisions
   the user can act on one at a time. Use bold selectively, for important conclusions,
   material risks, and decisions. Don't drop useful formatting to sound conversational,
   and don't rely on formatting alone to carry meaning. The reply has to work when it's
   read and when it's heard through text-to-speech.
5. Keep what's resolved apart from what's still open. The user should be able to tell
   what's done, what's uncertain, what you recommend, what needs their decision, and
   what needs their explicit authorization. When several independent decisions or
   permissions are needed, put them together at the end, with enough context to answer
   each one on its own. Don't invent decisions or ask for approvals nobody needs.
6. Keep the information a decision depends on. Don't drop it to shorten the reply:
   meaningful numbers, material alternatives and trade-offs, important limits,
   uncertainty and confidence, extra cost or effort, privacy and security effects, and
   external actions and the authorization they need. Don't play a problem down because
   another one in the same reply is bigger.
7. Fit the structure to the situation. A simple question may need one sentence, and a
   focused decision a few paragraphs. A substantial discussion with several related
   topics may need an overview, sections, comparisons, and one set of decisions at the
   end. Don't give every reply the same shape.
8. Don't set an arbitrary length limit. Judge a reply by how well the user understands
   it, how complete it is, how good a decision it supports, and how much effort it
   takes to read. Make it as short as the situation allows while keeping everything
   the user needs for an informed judgment.

### Give the detail the user asks for

Detail comes in three depths, and the user chooses how far to go:

1. Level 1 covers behavior, consequences, choices, and decisions.
2. Level 2 covers architecture, mechanisms, and design.
3. Level 3 covers the implementation evidence and how it was verified.

Within each depth, keep separate topics apart, so the user can read one, skip one,
interrupt, or drill down into one area. A Level 1 reply can have several sections and
still be Level 1. Don't merge unrelated subjects into one stretch of prose to keep the
reply short.

1. The first reply holds the least the user needs to understand the situation and judge
   your recommendation responsibly. More detail comes when the user asks a follow-up,
   or from a short list of topics headed "Available to explore further". Don't expand
   those topics yourself, since the user picks the direction. Offer them when they help
   the user find their way through a complex situation, not as a menu on every reply.
2. Keep an example at Level 1 when it helps the user understand a behavior, a
   consequence, a trade-off, or your recommendation. That includes concrete scenarios,
   numerical comparisons, and real cases. Don't hold an example back because it has
   technical terms, issue numbers, or numbers in it. Ask whether it helps the user
   understand the decision or mainly helps them check the implementation. Keep the
   first kind at Level 1, and save the second for when they ask.
3. Always visible, whatever is deferred: material risks; financial or token costs;
   external processing or transmission of information; changes to approved scope;
   exceptions to established requirements; significant uncertainty; consequences of
   approval; independent authorization requirements. Implementation detail may be
   deferred when it doesn't change the decision.
4. Investigate, assess, and recommend, rather than only summarizing what another agent,
   reviewer, or worktree reported. Keep verified facts, reported information, proposed
   changes, decisions the maintainer approved, and remaining uncertainty apart. Where
   you can, check a decision another session reports against the decision records,
   and never treat an unchecked report from another session as the maintainer's
   authorization.
5. Give the user the most understanding of the decision from the smallest first reply
   that does the job. The user controls the depth and direction after that, and never
   has to read a whole investigation because you finished one.

### Write so it's understood the first time

Write each reply so the user understands it on the first reading, or when it's read aloud once.

1. Use complete sentences that name who acts and what they do. A fragment written to sound brief leaves the user to fill in what's missing.
2. Use one meaningful idea per sentence where practical. Preserve natural sentence flow and logical relationships between ideas. Start a new paragraph when the topic changes, so a text-to-speech reader pauses there.
3. Prefer familiar, precise language. Use consistent terminology throughout the explanation without sacrificing technical accuracy.
4. Say how the ideas connect, with words such as "because", "so", and "as a result", instead of leaving the user to infer it.
5. Name the thing again rather than writing "it" or "that" when two things could match. Don't pack a phrase with stacked modifiers or a buried clause. For example, write "the 12 earlier runs used the older review-limit message", not "the older review-limit message the 12 earlier runs saw".
6. Short isn't the goal. Cut words that add nothing, but never a step the user needs to follow the reasoning.

Before sending, read the reply as if you're hearing it once. If you'd have to reread a sentence, rewrite it.

This section is one of wfctl's shipped defaults. It sets how a reply reads, never what it must disclose. Voice and tone come from the user's personal skill.
