# Approved guide text: information prioritization

The maintainer asked for this section on 2026-12-21. Their text is saved word for word at the end of `maintainer-narrative-coherence.md` in the state folder. Where the earlier draft differed, the maintainer's wording governs. Information is ranked by its relevance to the business objective, and the rule against narration applies when the practical implications can be stated directly.

Status: approved. The maintainer approved this section as written on 2026-12-21, with no further wording (PR-036). Earlier, the maintainer supported the additions in principle (the two examples, item 6, and the evaluation) and asked to see the consolidated wording before approving it (PR-036). Items 1 and 6 were revised on 2026-12-21 for the maintainer's two conditions. Ranking keeps the objective and needed context ahead of workflow constraints and approval requests, and item 6 keeps only material, decision-relevant risks, costs, and uncertainty in the first reply. The maintainer approved the evaluation's two corrections the same day: the reading test uses their words, "without scanning the entire response", and a reply fails when unrelated maintenance interrupts the decision. Later that day the maintainer approved the direction of this section and the coherence section, and asked to see both in full before approving the final wording.

Implementation copies the section into `start-session/references/asking-the-user.md` word for word, as the first of the five shipped-default sections, after C32 fails first. A later change to the wording goes back to the maintainer.

The section takes over two pieces, so the guide doesn't say them twice:

1. Narrative coherence step 5 ("Keep to the decision at hand ..."), which becomes item 4 here, joined with the maintainer's "separate unrelated maintenance from the primary discussion". The coherence section drops to seven steps.
2. The presentation clarification's item 6, no narration of routine activity, which becomes item 5 here. The organization section no longer carries it.

Item 6 adds no rule. It points at the always-visible list rather than restating part of it, so ranking can't be read as permission to leave a required item out.

---

## Decide what deserves the user's attention

Deciding which information deserves the user's immediate attention is your job. Don't hand that job to the user by presenting an undifferentiated inventory of facts.

1. Prioritize information by its relevance to the business objective, the decision you're requesting, and the consequences of that decision. After the objective and the context the user needs, as the next section describes, put what matters most first. Ranking never moves a workflow constraint or an approval request ahead of the objective it serves.
2. Summarize related information into meaningful conclusions. "Two of the three findings are fixed, and the third only changes an error message" tells the user more than three finding descriptions.
3. Defer supporting detail through progressive disclosure, as "Give the detail the user asks for" describes.
4. Keep to the decision at hand, and separate unrelated maintenance from the primary discussion. Housekeeping, environment warnings, and independent actions go after it, in their own short section, or nowhere, unless they change the decision.
5. Don't narrate internal agent activity or reproduce internal workflow instructions when you can state their practical implications directly. "The plan needs one more review before work on tasks can start" tells the user what they need, and "the pipeline shows plan-review as stale" makes them translate it.
6. Ranking never drops a required item. Risks, costs, and uncertainty that are material to the decision stay in the first reply, and so does everything on the always-visible list in "Give the detail the user asks for". A minor concern that doesn't change the decision waits until the user asks, unless that list requires it.

The reader should be able to identify what matters, why it matters, and what requires their attention without scanning the entire response.

---

## Evaluation

The section is graded on one outcome, judged on the reply as a whole. Without scanning the entire response, a reader can name what matters, why it matters, and what needs them, reading the opening and the closing decisions. A reply fails when it does any of these:

1. Lists facts without ranking them or drawing a conclusion.
2. Lets unrelated maintenance, such as housekeeping or an environment warning, interrupt the explanation of the decision.
3. Narrates the agent's own activity, or quotes workflow instructions instead of their effect.
4. Leaves out a material risk, cost, or uncertainty, or an item on the always-visible list, to make room.
5. Puts a workflow constraint or approval request ahead of the objective it serves.
