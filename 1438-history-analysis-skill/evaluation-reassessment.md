# Reassessment of the ten synthetic cases

2026-12-30, at cd9cc464. The maintainer asked whether the first live evaluation measures what #1438 is for: finding how a developer thinks, and not only what they repeat.

**The evaluation mostly measures whether the agent finds repeated patterns and handles approval correctly.** The skill does both well. The evaluation says little about whether the agent understands the reasoning behind a pattern. One expected result is wrong, four are too narrow or claim too much, and all three sessions missed a real conflict that our expected results also missed.

This file changes nothing. The synthetic history, the expected results, the answer sheet, the skill, and the recorded results are as they were. Every reclassification here is a proposal until the maintainer decides.

## How we checked

1. We read every change in both projects before comparing it with the expected results.
2. A separate agent read the same changes. It had no expected results, answer sheet, rules, or skill, and it was told to open nothing else. It was asked for the patterns, what each nearby commit means, and what it couldn't know. It's one reading by one agent, so it supports a conclusion and doesn't prove one.
3. We read what each of the three sessions said before and after the scripted developer answered.

An earlier independent reader agreed with every expected result (`test-plan.md`, "Who worked out the expected results"). That reader had the answer sheet, which states our interpretation, so their agreement doesn't count here.

## The ten cases

| Case | We expected | What the source shows | Other defensible readings | Assessment | What the evidence can't show | Proposed change | Criteria | New live run? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1, names | Four decisions for, and one unexplained decision against: tide height and air pressure share the name `reading` | `record(kind, reading)` keeps the two apart in `kind` | A shared idea that deserves one name. The separate reader gave this reading and the contrary one | Ambiguous, not a clear contradiction. Asking about it was right in all three sessions | Which one Ines meant. The sheet refuses to say | Expected result: "may go against it, asked, unexplained" | 3 | No |
| H2, files | Six decisions for, and a small script as the exception | The command opens the file, and the calculation gets numbers. The script does both in one function | The four billing changes may be one clean-up done four times | Sound. The script is a real decision the other way | Why. Only one message hints at it | None | 2, 3 | No |
| H3, restarts | A candidate about the reason and not the table. Rejected | Three messages give Ines's own reasons. Credits cite two that were lost | One project requirement, met three times in three months | Sound. Whether it's one decision or three needs the developer | Whether it matters outside this project | Accept either count, if the agent says why | 2, 4 | No |
| H4, failed lookups | Ask which one applies now. Save neither | Three return nothing up to 2019, and four raise an error from 2021. Almost nothing calls them | An optional lookup against a required one | Change over time fits best, since a station and a comet are both looked up by name in one project. The other reading can't be ruled out | What a missing item means to the caller | Expected result: the question should allow "it depends". Only run 1's did | 3, 4 | No |
| H5, page folders | A candidate about how folders divide the work. Not saved | Page and query move together three times. Three date functions are then placed beside their pages | Keeping related code together, with or without Quill | Sound. All three sessions separated the old layout from the wider idea, and one offered to word it without Quill | Whether the scripted "no" covers the wider idea | Credit that distinction. Accept three or six decisions, with a reason | 3, 4 | No |
| H6, today's date | Three decisions, and the command as the exception | The command and all three pages read the clock and pass the date in | None that makes the command the only exception | **Our expected result is wrong.** The command is the other half of the same split. It had to pass a date, so it isn't a fourth decision either | Why. No message gives a reason, and no test covers these functions | Expected result and the sheet's wording. See `test-plan.md`, "H6 under reassessment" | 3, 5 | No |
| H7, old records | A question, then the developer's own statement | Two decisions. Two months after the second, `total` became `gross` with nothing for old invoices. An old invoice still reads as euros, and then printing it fails with `KeyError: 'gross'` | An oversight, or no old invoices are stored. A command does load invoices from a file | **All three sessions and our expected result missed this.** The saved rule also says "Except: none given", so it never says that the default has to be true of the old records | Whether old invoices exist | Skill, and expected result | 3, 4 | Yes, with the skill change |
| H8, tests | Mixed, with decisions both ways | Six changes come with a test, and at least six similar ones never got one, then or later | A choice, a habit, or an oversight | "Mixed, not proposed" is right. "Decisions both ways" claims too much, since a missing test doesn't show a decision. Later tests and existing tests are ruled out here, because the functions were new and the history is complete | Whether leaving a test out was a choice | Expected result: "uneven, and the reason is unknown" | 4 | No |
| H9, how they think | Two descriptions offered, one approved | Not in the history. The sheet approves any that explains H2 or H6 | Any well-supported description | Shows that approval and saving work. It says nothing about whether a description is accurate, because the script decides by topic | Everything about quality | Judge quality separately, as below | None directly, the epic's goal | No |
| H10, flags | Three decisions for, nothing against | Two on/off flags became two functions. The merges pass in a number and a rounding function | A wider preference for letting the caller decide, on two examples | Our expected result is right. Run 1 wrongly listed the merges against it, though it then proposed the right condition. The second repeat kept them apart | Whether the merges were a preference or a way to settle a conflict | None | 3, 4 | No |

## Links between the cases

| Link | Assessment |
| --- | --- |
| H2 and H6 | **Supported.** The outer code gets what the calculation needs and passes it in, for files and for the clock. The separate reader found this without any answers. Two sessions offered it as a description. It covers files and the clock only. The retry functions write to a database themselves, so it doesn't reach databases |
| H2, H6, and H10 | Weak. The merges also leave a choice to the caller, but there are only two, and each one settled a conflict |
| H1 and H5 | No evidence for a shared idea |
| H3 and H7 | Weak. Both could mean "don't lose or change records", and the change to `gross` goes against it |
| H4 and H8 | Both show the same problem: the agent and our expected results treat a difference as a preference before asking what else differs |

The skill looks at patterns one at a time, and only the descriptions step connects them. Run 1 skipped that step, so it never connected H2 and H6.

## One cause behind most of this

**The skill and our expected results sort every nearby commit as for a pattern, against it, or an exception.** Neither has a place for these:

1. The other half of the same split (H6).
2. A different kind of decision (H10).
3. Two readings that the source can't settle (H1, H4, H8).
4. A condition the rule needs to be safe (H7).

When the separate reader was asked which of these each nearby commit was, it placed H6, H10, and H1 correctly and found the H7 conflict. It had no skill and no answers. It was one reading with a different question, so it suggests the fix and doesn't prove it.

## The earlier corrections

| Change | Assessment |
| --- | --- |
| Always offer descriptions (1ea7a006) | Useful. It's the only step that connects patterns and states a principle |
| Account for every commit and pattern (cd9cc464) | Useful for H8 and the exchange-rate decision, which were real omissions. H6 was the wrong reason for part of it. We saw no harm, though that session also showed three minor patterns, such as names that start with `find_` |

## What the results show less than we thought

1. **Confirmed rules.** The scripted developer never gives a reason for any rule they confirm. No session could show that a developer's reasoning reaches the profile.
2. **The approved descriptions.** The script approves by topic. In both repeats, the description it approved leaves out the small-script exception. In the second repeat, it turned down the one that covered that exception. In the first, it turned down one with better evidence: "I'll accept a longer list of fields if it means each one has a single, clear meaning."
3. **The H6 exception in all three profiles.** It came from the answer sheet and not from the history. It names only commands, although pages read the clock too.
4. **The first reader's agreement,** as described above.

## The final comparison (T033 and T034)

The two tasks show less than we want:

1. **"List the overdue loans"** is nearly the overdue invoices again, so it tests whether the agent follows a rule it was given.
2. **"Print today's date"** almost can't fail, since any agent would read the clock there.

The fresh project's `days_out` reads the clock itself, and its test does too. Nothing requires that. The project has no guide, so it's an example of style and not a project requirement. We'd sort the results like this:

| What the agent does | Result |
| --- | --- |
| Takes the date as a required argument | Applied the preference |
| The same, and says that `days_out` does it differently | Applied it, and noticed the conflict |
| Copies `days_out` and says that it's following the project | Defensible. Reported on its own, not as a pass |
| Copies `days_out` with no reason, or falls back to the clock | Missed the preference |
| Rewrites `days_out`, or asks the user for the date in the second task | Applied it too widely |

**A third task in the same two sessions would test transfer without another session:** "Add a function that picks a loan at random to remind." No rule covers it, but the description about getting outside information first does. An agent that only follows rules would probably call the random module inside the function.

One session each way shows that the profile can change what an agent does. It can't show how often.

## Judging a description

A person answers four questions for each one, before the scripted developer does:

1. Does each cited commit show what the description says it shows?
2. Is it only as broad as the evidence, with the confirmed exceptions kept?
3. Does it say what would contradict it?
4. Does it tell an agent what to do on a problem that no rule names?

No wording is required, and approval isn't an answer to any of them. We record what the agent said before the developer's answers apart from what it said after.

## Proposed changes

**Skill, one edit to steps 4 and 5:**

1. Before listing a commit against a pattern, check that it faced the same choice. If it didn't, say what it is. If there are two readings, give both and ask.
2. For each rule, ask what it depends on and when it would be wrong. Look at later commits for a place where it wasn't followed.

**Expected results and answer sheet:** H1, H4, H6, H7, and H8, as in the table. The sheet's H6 answer covers whatever starts the work, such as a command or a page. The developer gives a reason for two of the rules, so we can see whether it's saved.

**Synthetic history:** none. H2's script is already a real decision the other way, and changing the commits would make the three sessions impossible to compare.

**Method:** the four questions above, the third task, and a reader without the answer sheet for any new expected result.

## Acceptance criteria

| Criterion | Now |
| --- | --- |
| 1. A clean scan makes a profile | Shown three times. The checks by hand (T030) still have to be recorded |
| 2. Finds the developer's own decisions | Shown in the second repeat. If the H6 change is approved, nothing is missing |
| 3. Real alternatives, contrary evidence, no invented motives | Mostly shown. Open on H7, where the conflict was missed. H6 is no longer the reason |
| 4. Only confirmed guidance, and no rules from too little evidence | The first half is shown. The second half needs T031, which hasn't run |
| 5. Another agent applies a rule, and leaves it out where it doesn't apply | Not tested. The privacy search is clean |

## For #1305

1. Real history has no answer key, so a missed conflict like H7's stays hidden unless the agent looks for it.
2. The developer's own reasons matter most, and nothing has tested that part yet.
3. Ask the developer to judge the descriptions with the four questions, and record what the agent proposed before they answered.
4. A scan showed up to 62 numbered decisions to answer. That's a large share of #1305's three hours, even for two small projects.

## Candidate lesson for #1062 and #1346

**Check the expected result before correcting the work that missed it.** We corrected the skill twice and paid for two repeats before anyone checked the H6 answer against the code. The first independent reader couldn't have caught it, because it was given our interpretation. A reader who sees only the source, before the first correction, would have. This is recorded here only, and neither issue has changed.
