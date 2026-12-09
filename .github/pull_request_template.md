# Pull Request

## Summary

<!--
Context first, then the drawing, then the three fields — the drawing leads and
the prose covers only what the picture cannot say. Readable on its own by
someone who will not scroll further.

Product perspective, not engineering: no file paths, no branch conventions, no
slicing rationale, no task IDs. File paths go in Changes Made and slicing
rationale in Implementation Details, so a reviewer who needs them will find them
further down.
-->

**Context:** [What the thing is, for a reader who has never seen it. One or two
sentences, none of them about this change. No paths, no issue numbers. A
reviewer who cannot resolve the nouns in **What** cannot use **Why** or
**Impact** at all.]

### Before / After
<!--
Strongly recommended, and usually the highest-value part of the description. One
picture of the problem and the shape of the fix replaces the three paragraphs a
reviewer would otherwise have to assemble in their head — and it is easier to
disagree with, which is the point of a review.

Draw whenever the reader has to hold a structure — a set, a location, a count, a
branch, a dependency. Short prose still earns a drawing; the question is whether
the structure survives being read one clause at a time, not whether the drawing
is quicker than the sentence.

A change that only rewords or reorders text, and leaves every rule the text
states as it was, has no structure to draw; write N/A, or one line naming the
new order.

This section is rendered on github.com, so the terminal-ASCII rule from
`design-levels` and `architecture-design` does not reach it — those govern skills
and records, which agents read as source.

That is one surface, not every surface. The GitHub mobile app shows a mermaid
fence as its own source, and the two forms fail differently when they do not
render: clipped ASCII is still a partial picture, clipped mermaid is syntax.

So prefer mermaid when you want the graph laid out for you and the reader is at a
desk. Prefer ASCII when the drawing has to survive a phone or a terminal, when
your placement carries meaning a layout engine would discard — grouping,
alignment, or counts positioned to be compared — and for terminal output shown
verbatim.

Pick whatever the change actually is:
- **UI** → a wireframe or a before/after screenshot. ASCII boxes are fine; the
  point is the layout and the flow, not the pixels.
- **A flow, a state machine, a sequence** → a `mermaid` fenced block, where the
  reader is on the web. github.com renders it inline; keep it to the nodes that
  changed. ASCII if it has to read on a phone.
- **An architecture** → usually ASCII. Band membership and nesting are the
  content, and an edge into a grouped box forces every member out into its own
  node before a layout engine can anchor it.
- **A CLI** → the terminal before and the terminal after, verbatim.
- **A data shape** → the record before and after, trimmed to the fields that moved.

Which drawing the material calls for is decided by the form-selection table in
`.agents/skills/design-levels/references/choosing-a-drawing.md`; that table is
the single owner, so pick from it rather than restating it here.
-->

**What:** [The capability added or changed, as a user would describe it]
**Why:** [The gap it closes — what was broken, missing, or painful before]
**Impact:** [Who benefits, and what they can now do]

---

## Issue Links
<!--
Use GitHub closing keywords for every issue this PR fully resolves. They
auto-close only on merge into the default branch.

One PR closes exactly one issue. A PR that is the final one for a parent epic may
also close the parent — but only when every parent acceptance criterion is
satisfied, including any manual step the code cannot do. If the epic still has
outstanding work, list it under Related and close it by hand.

An issue referenced for context or partial progress goes under Related, without a
closing keyword.

Before submitting, check for issues this work already finished: the ones that get
missed are from an older spec that was since renamed or split. For each file you
touched, ask whether a pre-existing issue tracked that exact task.
-->

### Closes
- Closes #(issue number)

### Related
- Related: #(issue number)

## Needs a spec?
<!--
Did this change need a full spec? Answer yes or no, then give the reason in one
sentence. For example: "No. It fixes an off-by-one in check-body and moves no
boundary." A yes or no with no reason fails the check. N/A and None aren't
answers here, since every change either needed a spec or didn't.
-->

## Moves a boundary?
<!--
Does this change draw or move an architecture boundary? Answer yes or no, then
give the reason in one sentence. For a yes, name the record under
docs/architecture/. For a no, copy the reason you gave `wfctl arch none`. Then
list each pass you ran `wfctl step none` on, with its reason. The spec folder
holds both, and a reviewer can't see it.

If the repo's domain page lists contexts, start with a `Contexts:` line copied
from design.md. Under it, list each context you answered with
`wfctl arch none --context`, with its reason.
-->

Contexts:

## What Changed?

### Changes Made
-
-
-

### Implementation Details
<!--
Describe the approach at a high level in a few sentences: the architectural
choices, the reasoning behind each, the scope, and what you deferred and why.
Leave out how the code works, such as which function reads a value or what
happens when a call fails. Put that in commit messages and code comments, where
the next reader of the code finds it.

Add a small picture when it makes the approach easier to follow, such as a few
lines of terminal output. For example:

  Each view the repository needs is listed as missing, stale, or current. A view
  is stale when the code it describes has newer commits than the view.

    Views
      stale: views/system-context.md (1 commit to wfctl/install/ since the view changed)
      views/container.md
      missing: views/components/attention.md

Also the place for a premise that turned out wrong — a task whose assumption did
not hold, or a check that could not mean what it was written to mean. Saying so
is worth more than a table of green ticks.
-->

### Trade-offs Considered
<!--
List each option you weighed in a line or two: what it was, whether you chose
it, and why. Include the options that lost, since the reviewer uses this section
to check each call. For example:

  - Commit history (chosen). It gives the right answer after a checkout or a
    restore.
  - File modification times (not chosen). A checkout gives every file the same
    timestamp, so every view would read as current.
  - Treating a failed git call as "no commits yet" (not chosen). A view outside
    the working tree would read as current forever, with nothing checking it.

If nobody was there to answer questions, as in an unattended run, also name
each call you made on your own, so the reviewer can see which calls no person
approved.
-->

## How Has This Been Tested?

- [ ] Unit tests added/updated
- [ ] Manual testing performed
- [ ] Edge cases considered and tested
- [ ] Tested across the environments/browsers this affects (if applicable)

### Test Details
<!--
What you ran, and what it proved. Name the tests that cover each claim rather
than restating that the suite is green.

A negative case verified by hand — the check failing when it should — is worth
more here than the passing run, because it is the half that is usually skipped.

Proof belongs here rather than in Before / After: that section explains the
change, this one shows it working. A screenshot or a GIF counts.
-->

## Checklist

- [ ] My code follows the project's style guidelines
- [ ] I have performed a self-review of my own code
- [ ] I have commented my code, particularly in hard-to-understand areas
- [ ] My changes generate no new warnings or errors
- [ ] I have added tests that prove my fix is effective or that my feature works
- [ ] New and existing tests pass locally with my changes
- [ ] Any dependent changes have been merged and published
- [ ] Every fully completed issue is under `Closes` with a closing keyword, not only `Related`
- [ ] Anything this change turned up in passing is named under Additional Context, with whether it was filed

## Documentation

- [ ] README updated (if needed)
- [ ] Code comments added/updated
- [ ] API documentation updated (if applicable)
- [ ] No documentation changes needed

## Deployment Notes
<!-- Migrations, environment variables, dependency or version bumps, ordering
constraints against another PR. -->

## Additional Context
<!--
Anything else a reviewer should know: open questions, follow-ups you are
deliberately leaving, and concerns you could not resolve.

Nothing from the review panel goes here or anywhere else in this description.
That means no finding, whether applied, accepted, or rejected, no disposition
table, and no line saying the panel ran. The table goes to the person who asked
for the change, in the conversation. A finding a reviewer still needs to know
about is written about the code, not as a finding: a rejected one as an open
question, and a deferred one as a follow-up you are leaving.

Then the other half, which is not about this change at all: what did working on
it turn up? A defect noticed in passing, a claim in the issue that proved wrong,
a reference that 404s, a second instance of the bug somewhere else. Name each
one and say whether it was filed. An unfiled finding lives only in a session
transcript that is discarded, and a filed one outlives this PR — nobody searches
merged bodies.

Where a finding is a measurement, write the measurement and the conclusion as
two things. "Nothing else scores above 1%" is a number; "nothing else is
derived" is a claim about the world that the number does not establish, and the
second is where a correct measurement goes wrong.
-->
