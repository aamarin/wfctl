# Pull Request

## Summary

<!--
Say what problem this change solves, what it delivers, and why it matters, in
a few sentences a reader can follow without scrolling further. Start with one
sentence of context for a reader who has never seen the thing being changed.

If a success criterion the change set out to meet is unmet, name it here in
one line, such as "Duplicate detection found 8 of 15, short of the 13 of 15
target." Limitations and decisions gives the detail.

Keep it about the outcome: no file paths, task IDs, or branch history.
-->

### Before / After
<!--
Omit this section when the change has no structure to draw, such as an edit
that only rewords or reorders text and leaves every rule it states as it was.

Draw whenever the reader has to hold a structure, such as a set, a location, a
count, a branch, or a dependency. One picture of the problem and the shape of
the fix replaces paragraphs a reviewer would otherwise assemble in their head.

This section renders on github.com, where a mermaid fence draws a graph and
ASCII keeps its layout. The GitHub mobile app shows a mermaid fence as source,
so prefer ASCII when the drawing has to survive a phone or a terminal, or when
placement carries grouping, alignment, or counts to compare.

Pick what the change is:
- **UI**: a wireframe or a before and after screenshot.
- **A flow, a state machine, a sequence**: a `mermaid` block, kept to the nodes
  that changed, or ASCII if it has to read on a phone.
- **An architecture**: usually ASCII, since band membership and nesting are
  the content.
- **A CLI**: the terminal before and after, verbatim.
- **A data shape**: the record before and after, trimmed to the fields that
  moved.

The form-selection table in
`.agents/skills/design-levels/references/choosing-a-drawing.md` decides which
drawing the material calls for, so pick from it rather than restating it here.
-->

## Capabilities delivered
<!--
Omit this section when Summary already names the one capability the change
delivers.

List what a user or a maintainer can now do, one observable change per line.
Not a file inventory: the diff already lists the files.
-->

## Limitations and decisions
<!--
Omit this section when nothing is unmet, no material risk remains, and no
decision waits on the reviewer or was made without their approval.

List each unmet success criterion with its result and target, each material
risk, each decision made without a person's approval, such as a record the
agent accepted under auto-approve, and each open question for the reviewer.
Keep everything here visible: a limitation belongs where the reader sees it,
not in a collapsed block.
-->

## Validation
<!--
Say what you verified and what you didn't. Name the tests that cover each
claim rather than restating that the suite is green, and include a negative
case you checked by hand, such as the check failing when it should.

Report evidence the change's own methods produced: benchmarks only when
performance is an objective or a risk, mutation testing only when the test
plan calls for it, and formal verification only when a method produced
results. Don't add a metric only to fill this section.

A testing exemption claim goes here, as the testing policy asks.
-->

## Engineering details
<!--
Give the consequential decisions, the alternatives you weighed and why each
lost, and the two answers below. A decision that waits on the reviewer, or that
you made without their approval, goes under Limitations and decisions. Keep
every required disclosure visible, outside comments and collapsed blocks.
Collapse only supporting detail, such as method notes, tables, or long output:

<details>
<summary>Supporting detail</summary>

...

</details>
-->

### Needs a spec?
<!--
Did this change need a full spec? Answer yes or no, then give the reason in one
sentence. For example: "No. It fixes an off-by-one in check-body and moves no
boundary." A yes or no with no reason fails the check. N/A and None aren't
answers here, since every change either needed a spec or didn't.
-->

### Moves a boundary?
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

## Related work
<!--
Use the tracker's closing keyword only if every criterion and the goal of the
issue have evidence now, or the maintainer accepted the gap. Otherwise, write
"Part of" with the issue, and say what's left and who closes it. A PR closes at
most one issue, plus its parent epic if it finishes the epic. It finishes the
epic when every parent acceptance criterion and the epic's goal have evidence,
including any manual step the code can't do. If the epic still has outstanding
work, list it here and close it by hand. Reference related issues without a closing keyword.

Also list follow-ups you're leaving, and anything working on this change
turned up in passing, such as a second instance of a bug, with whether you
filed it. Add deployment actions only when a reader has to do something to
deploy or migrate.

Nothing from the review panel goes in this description: no finding, no
disposition table, and no line saying the panel ran. The table goes to the
person who asked for the change.
-->

- (Closes or Part of) #(issue number)
