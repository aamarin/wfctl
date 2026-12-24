# Contract: the text agents read

This is the proposed wording for both parts of the change. Implementation can tighten it, but each numbered item has to stay, since the tests check them one at a time.

## `SKILL.md`: new section between steps 3 and 4

It has no number, like "Before the first finding", since other files cite the steps by number.

```markdown
## Before the first fix: read the findings together

Do this each time a set of findings about code arrives, after steps 1 to 3 have
settled what happens to each one and before you fix any. Skip it for one simple
finding in code this branch hasn't fixed before. Findings on a plan follow
`/plan-review` instead.

Put the findings you'll fix beside the branch's earlier fixes, in any file (using
`git log -p`). Read all of the code they touch, including code from before the
branch, and not only the lines they name. Then decide what the set needs, and say
what showed it:

1. **Separate fixes.** The findings share no cause. Fix each one on its own.
2. **One rework.** The design is right, but the findings share a cause in the
   code, such as a check that gets another patch for each new input. Rework that
   code once, so it covers every case of the kind and not only the ones reported.
   Code from before the branch counts too if an agreed criterion needs it changed.
   If none does, track it as step 2 says.
3. **A redesign or a question.** Each fix reveals a new problem in a different
   place, or the code can't see what the rule needs. Change the design, or ask the
   maintainer.

One set can need more than one of these. Different rule names don't show that
findings are separate. If you can't tell, say so, fix them one at a time, and
look again when the next set arrives.

Steps 1 and 4 still decide when to count, reassess, and ask, and what they say
comes first. A rework or a redesign keeps the existing tests passing and adds a
test for each finding it settles. Ask the maintainer before one that changes
scope, architecture, authorization, or accepted risk.

Put your reason in the report and in the body of the fix commit. A sentence or
two is enough. Leave out an unfixed security case, as step 6 says.
```

## `SKILL.md`: one sentence in step 4

It goes after the sentence that says how to name a rule:

```markdown
Name what the code does, never the finding's ID, since `security/001/s1/2` gives
every fix a new name and the count never reaches two.
```

## `SKILL.md`: one situation in step 1's list

```markdown
6. A correction to code failed after a reassessment, whether or not it caused
   another defect.
```

## `pre-open.md` and `design-passes/SKILL.md`: two more allowed commands

Both send the agent to the findings skill to fix code. The new section uses `git log`, and step 4 runs `wfctl corrections` before each fix. Neither caller allows them, so an unattended run could stop there. Each `allowed-tools` line adds:

```text
Bash(git log*) Bash(wfctl corrections*)
```

## `findings-resolved-by-shared-method.md`: a sixth item

The accepted record says "The skill covers five things". That becomes "six things", with this item at the end and an `amended` line in its `Log`:

```markdown
6. Reading a set of code findings together before the first fix, to decide
   whether it needs separate fixes, one rework, or a redesign or a question.
```

## `delivery-convergence.md`: new section

It goes after "When corrections have caused two material defects", whose heading and text stay as they are.

```markdown
## When a correction fails after a reassessment

This section covers corrections to code. A correction to a plan follows
`/plan-review` instead.

A correction fails when it doesn't settle the finding it was made for, or when
it causes another material defect. After a reassessment of one rule, this
section covers later corrections to that rule. After a reassessment of the
delivery, it covers every later correction to code on the branch. The choice the
reassessment made doesn't matter.

Tell the maintainer before you make another correction. Say what failed, what it
means in practice, the cause or that it's unknown, and what you'll do next. Stop
and ask if any of these is true:

1. The failure invalidates the underlying approach.
2. The correction introduced another material defect.
3. You can't establish why the correction failed.
4. The proposed alternative changes scope, architecture, authorization, or
   accepted risk.
5. Continuing requires a consequential trade-off that belongs to the maintainer.

If none is true, go on only when the next correction is localized and a focused
check can show whether it worked. Say why the approach still fits, which check
you'll run, and that no decision is needed. Otherwise, ask. This section adds no
extra attempt. The counts for one rule and for the delivery still decide when
you reassess and when you ask, and required reviews, security checks, and
approvals still apply.

Make routine choices yourself, such as which test to extend.

### When you ask

Follow `.agents/skills/start-session/references/asking-the-user.md` (or
`../../start-session/references/asking-the-user.md` relative to this file, if
`.agents/skills` isn't present) for how to explain it. Under auto-approve, also
run `wfctl ask`, which holds the run until the maintainer replies. These are
facts to cover, not headings to print:

1. What was tried, what the last reassessment claimed, and what disproved it.
   Give the number of corrections in a row, across every rule, that caused a
   material defect, or say it's unknown.
2. Whether the failure is an implementation mistake, a wrong assumption, a limit
   of the approach, or a broader design problem. Say what showed it, or that you
   don't know.
3. What harm the open defects could do, and what already prevents it.
4. What each realistic alternative gains, costs, and leaves at risk, including
   stopping and continuing as we are.
5. What can continue without the answer.

Recommend stopping or a different approach, unless you can name new evidence you
didn't produce to support your own fix. If the open defects would do harm once
the work is used, recommend a different approach or holding the release. The
maintainer decides whether to accept a defect. An unfixed security finding stays
open.

Write the original problem, what was tried and how it failed, your
recommendation, and the open question under `## In Flight` in the handoff. Leave
out the details of an unfixed security finding, as step 6 of `SKILL.md` says.

While you wait, hold only the failed approach and the work that depends on it.
Continue independent work that's already authorized, including a security fix
that doesn't depend on the answer. If the maintainer decides to continue, their
answer covers the correction they agreed to. Report its result before you ask
for more work, and ask again if it fails.
```

## `delivery-convergence.md`: sixth option in "Compare the options"

The sentence that introduces the list changes too, since it asks for an option that settles the obligation and stopping settles none:

```markdown
Compare the ones that apply, and recommend the smallest one that would settle
the open obligation. If none of them is worth its cost or risk, recommend
stopping:
```

```markdown
6. **Stopping.** Make no more corrections, list the open defects, and hold
   whatever they affect. It settles no obligation and accepts no defect.
```

## `reassessment.md`: one sentence in two places

It goes at the end of "Choose one", since it applies to every choice, and at the end of reason 2, which otherwise tells the agent to make the fix:

```markdown
If a correction to code fails after a reassessment, read "When a correction fails
after a reassessment" in `delivery-convergence.md` before you make another one.
```
