# Criteria that get in the way of the clarified purpose, 2026-12-28

The maintainer clarified what this work is for (see #1302) and asked which existing acceptance criteria would prevent it, before anyone proposes changes to them. Nothing below has been changed. #1302, #1305, #1371, and #1438 were read in full, and #1306 and #1308 in part.

## Criteria that would prevent it

1. **How the developer thinks can't reach the skill.** #1305 keeps an explanation of how they think as a hypothesis, "even after they confirm the preference", and asks to separate confirmed choices from hypotheses. #1438 lets only approved choices into the guidance, and step 8 of #1371's procedure does the same. Mental models are the first item on the maintainer's list. A possible change: let the developer approve a description of how they think as their own statement, with no claim that it was proven.
2. **Everyday naming can be set aside as cosmetic.** #1305 and #1438 count a naming choice when it separates two domain concepts, and list cosmetic conventions separately. How the developer names ordinary variables and functions fits neither example. A possible change: count naming that affects how easily they can follow the code.
3. **Tolerance for complexity may never qualify.** #1305's threshold is three independent decisions, each with a real alternative, and step 5 of #1371's procedure needs an alternative too. Complexity shows in the shape of the code as a whole more than in single decisions. No criterion in #1305 or #1438 names complexity or when an abstraction is justified. A possible change: add both to what #1305 and #1438 have to look for, and say what counts as evidence.

## What's missing

1. **Nothing asks whether an old preference still holds.** #1305 has to tell an earlier habit from a change of mind, but work from before 2021 can't show a later change. A possible change: before a preference is confirmed, the developer says whether it still holds and whether it came from the language, framework, or tools of the time.
2. **Nothing tests the purpose itself.** #1305 and #1438 check that rules trace to evidence and that an agent can use them. #1306 and #1308 measure the developer's comprehension and debugging, but the parts read don't say whether they work without AI, and #1308 tests stated preferences instead of the ones found in history.

## What can't be met with solo projects

#1305's scope compares how often others in the project made the same choice. Nobody else writes in these projects, so the comparison can't be made in the first evaluation.

#1371's own criteria protect the evidence, and none needs to change for this. Only its step 8 depends on the answer to the first item.
