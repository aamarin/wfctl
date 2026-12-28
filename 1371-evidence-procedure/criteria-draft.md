# Draft changes to the criteria in #1305 and #1438

Status: a draft for the maintainer to review, 2026-12-28. No issue has been edited. The maintainer approved writing the draft, not the changes.

These changes let the first evaluation produce guidance for software the developer can understand, maintain, debug, and extend on their own, even without AI (#1302). `objective-check.md` lists what gets in the way today. Each change can be accepted or refused by itself.

## 1. The developer can approve a description of how they think

Today, an explanation of how the developer thinks stays a hypothesis even after they confirm it, so it never reaches the skill.

**#1305, "Decisions and constraints".** Replace "An explanation of how the developer thinks stays a hypothesis, even after they confirm the preference." with:

> An explanation of how the developer thinks starts as a hypothesis. The developer can approve it as their own description, in their own words if they prefer. It then goes in the guidance, marked as their statement, with its date and the confirmed preferences it explains. The report never says that the history proved it.

**#1305, acceptance criteria.** Replace "Separate confirmed choices from hypotheses." with:

> Confirmed preferences, the developer's own descriptions of how they think, and hypotheses are kept apart, and no hypothesis is in the guidance.

**#1438, the criterion on accepting rules.** Replace "Only explicitly approved choices enter guidance." with:

> Only explicitly approved preferences and descriptions of how the developer thinks enter guidance. A description names the confirmed preferences it explains, and it's marked as the developer's own statement.

**Two other issues need the same change if this one is accepted:**

1. #1302 has the same sentence about a hypothesis, in "Decisions and constraints".
2. #1371's step 8 says that the skill "holds only confirmed preferences", and so does its criterion about using the skill with another model. Both would add "and descriptions of how the developer thinks that they approved". The rest of the rule stays: nothing private about a project, and wording approved for use with any model.

## 2. Naming counts when it affects how easily the developer follows the code

Today, a name counts when it separates two domain concepts, and a formatting habit doesn't. Nothing says what happens to the names of ordinary variables and functions.

**#1305, the criterion on substantive findings.** Replace it with:

> Each substantive finding names the mental model, domain distinction, engineering decision, or effect on how easily the developer follows the code that it demonstrates. Conventions that affect none of these are listed separately. Verified with a fixture that has a formatting habit, which isn't counted, and two that are: a name that separates two domain concepts, and a habit in naming ordinary variables that the developer says helps them follow the code.

**#1438, the criterion on reconstructing decisions.** Replace "Include naming," with "Include naming, of ordinary variables and functions as well as domain concepts,".

## 3. Complexity and abstraction are named

#1438 already asks when the developer chooses an abstraction over a simpler implementation. #1305 doesn't, and neither names how much complexity they accept.

**#1305, scope item 4.** Add "how much complexity they accept, and when they add an abstraction or keep the simpler version" to what it covers.

**#1305, a new criterion:**

> The report says what it found about complexity and abstraction, or that there was too little evidence. Verified with two fixtures. In one, the developer kept the simpler version in three separate choices where an abstraction was a genuine alternative, which gives a candidate. The other has one long function and no sign of an alternative, which gives a question for the developer.

**#1438, the same criterion as in change 2.** Add "how much complexity the developer accepts" after "responsibility,".

The threshold of three independent choices doesn't change, and neither does #1371's procedure.

## 4. The developer says whether an old preference still holds

The evidence ends in 2022, so it can't show a later change of mind. #1438 already has an example where an old framework dictated the code. Nothing asks the developer.

**#1305, scope item 7,** and **#1438, the criterion on accepting rules.** Add to both:

> Before accepting a rule, the developer says whether it still holds, and whether it came from the language, framework, or tools of the time. One that no longer holds, or that they aren't sure about, stays in the report and out of the guidance.

## 5. A later evaluation tests the purpose

Nothing in #1305 or #1438 checks whether the developer can maintain the result without AI. The first evaluation can't check it either, since it ends with the guidance.

**#1305, a new criterion:**

> The report names what a later evaluation has to test, including whether the developer can understand, debug, and extend code written with the guidance, without AI.

#1306 and #1308 own that evaluation, and this draft doesn't change them.

## 6. The comparison with other people is dropped

Nobody else wrote in these projects, so there's no one to compare with.

**#1305, scope item 5.** Replace the last sentence with "Count the opportunities, and the supporting and contrary cases. Comparing with other people in a project waits for an evaluation that reads shared projects."

## 7. The cutoff moves to January 1, 2023

The maintainer already decided this one on 2026-12-28, and #1371 has it. These places still have the old date:

1. #1305's scope says "up to the end of 2020" and "January 1, 2021 or later".
2. #1438's section on the first evaluation, and its criterion on testing the cutoff, say "January 1, 2021".

The dated notes in "Changes since filing" keep the old date, since they record what was decided then.
