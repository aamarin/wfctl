# Contract: the asking rules

This is the planned text of
`wfctl/agents/skills/start-session/references/asking-the-user.md`. The wording can
change during implementation, but each rule below has to stay.

---

# Asking the user

Read this before you ask the user a question or stop for a decision. It covers who
decides, how to ask, and how to wait. It grants no approval, and it doesn't change
when an unattended run stops. The step you're in says that.

## Who decides

Settle the question yourself, and report it as your decision, when:

1. The choice fits the accepted requirements and records. This includes a case an
   accepted record already settles.
2. You're correcting a plan, a test plan, or a document, and no requirement
   changes.

Ask the user when the answer is:

1. A business rule that no source states.
2. A material risk that no accepted record covers.
3. A change to an accepted decision, or an exception to a required check.
4. An approval the workflow reserves for them, such as a merge, accepting a record,
   a sign-off, or more review rounds. Strong evidence doesn't replace it.

If you can't tell, ask, and say what you're unsure about. Never record your own
decision as the user's.

For a review finding or a change in scope,
`.agents/skills/resolving-engineering-findings/SKILL.md` says who decides. The rest
of this file still applies to the wording.

## How to ask

Write for someone who hasn't read the code or your last few messages. Give them, in
this order:

1. What happens now, who it affects, and why it matters.
2. What you recommend, and the evidence. Recommend the smallest action that is
   enough. If the evidence doesn't favor an option, say that instead.
3. The risk that stays open, and what you don't know. Include the cost of another
   round of work when it affects the choice.
4. One decision, as a question ending in a question mark.

These aren't headings to fill in. Two sentences can be enough.

Ask for one approval at a time. For example, permission for another review round
doesn't accept the commits nobody has reviewed.

Leave out how the code works unless it changes the decision. Give that detail when
the user asks, and then restate the decision in one line.

For example, instead of describing the hooks and files you changed:

> When an agent adds a question to the handoff, wfctl treats the whole handoff as
> current, even if the rest is out of date. An agent could then act on old
> instructions. I recommend that adding a question no longer clears the
> out-of-date warning. Do you agree?

## While you wait

Show the question once. If a hook tells you to continue, reply in one line without
repeating it. Silence isn't an answer, and it approves nothing.

## When it isn't a decision

The user should be able to tell whether they need to act:

- A recommendation says what you'll do. It needs no reply.
- A progress update says where the work stands.
- A warning says what could go wrong, and whether they need to act.
- A completion report says what's done and what's still open.
- A comprehension question, such as one from `/plan-walkthrough`, tests what they
  understand. It asks for no decision, so don't attach a recommendation.
