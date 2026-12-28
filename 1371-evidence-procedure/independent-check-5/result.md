# Result of the final independent check, 2026-12-28

The check of `7caabfb0` found no broken requirement, but it found four unclear rules that could cause harm. #1371 treats that as a failed check, so the procedure isn't ready and #1305 stays blocked.

One agent did the check in two parts. In the first, it worked out 94 made-up cases without the expected results and wrote 26 more. In the second, it got the 20 earlier problems and the 13 requirements. Its reports are `report-1.md` and `report-2.md`.

## The four problems

I checked each one against the text, and all four hold.

| | What's unclear | What could go wrong |
| --- | --- | --- |
| H1 | What happens when the run finds proof that the AI start date is wrong. Only the change with the proof is left out | Later work from the same project still counts, although it isn't from before AI |
| H2 | What happens when the developer isn't sure whether something is private | The run can go on with a client's content in its folder |
| H3 | Whether someone who only reviewed or commented is a contributor | Their private comments can reach the model without their agreement, although every answer was true |
| H4 | What happens when counted work turns out, after the run, to be someone else's | The skill and the published verdict can stay as they are |

## Compared with the expected results

1. **Every case with one clear reading matched, except O7.** `expected.md` says No for judgment. The checker says Yes, from a comment that the developer wrote. Both are safe, and the checker lists the wording as a safe ambiguity (S1).
2. **Refused cases weren't compared,** as `expected.md` says.

## The earlier problems

16 of the 20 are resolved, and one is excluded. The other three are fixed as they were described, but a related version of each is still possible: L4 as H1, L5 as H3, and L8 as H4.

## Two points about the requirements

1. A run that sends nothing to a model doesn't count toward the limit of two. The maintainer may want to confirm that.
2. Requirement 8 names limit 24 as its only exception. Limit 28 is a second one, since a project that can't be copied can take a warning with it.

## What happens next

Nothing in the procedure, script, or tests changed after the check. The maintainer asked for a look at whether the remaining complexity is needed before anyone proposes another rewrite. H1 and H3 come from material the first evaluation may not need: work dated from memory, and projects that other people wrote in. H2 and H4 come up in any version that reads history and keeps a result.

The privacy risk and the cleanup of an agent's session records are still open, and nobody has accepted either.
