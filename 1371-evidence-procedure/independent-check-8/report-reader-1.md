I read only `/tmp/claude-1001/s/829958218118/scratchpad/reader-a/material.md` and applied its rules as written. All 20 examples get a usable result. No second reading I found credits the developer with someone else's decision in those examples. Several rules could allow that outside them (see "Unclear places").

"Period unknown" means the project's AI start date or the decision's date is missing (Rule 3, item 3). "Defaults" means the assumptions stated above the table.

## Results for the 20 examples

| # | Result | Rules | Second reading |
|---|---|---|---|
| 1 | **Counts.** Supports a claim that they prefer splitting this parser into two modules. Lee writing most of the project doesn't exclude it. Period unknown: 2024 is given, but not the AI start date. | 1, 2, 3 | None |
| 2 | **Doesn't count.** Lee decided, and "LGTM" gives no reason. | 2 (table row 3) | If the default "said the decision was theirs" applies, that answer conflicts with the history, so Unknown. It still doesn't count. |
| 3 | **Unknown.** A Git identity shows only whose name is on the commit. | Default, 2 | None |
| 4 | **Error types: counts**, as a preference for that choice, period unknown. **Retry limit: doesn't count**, because Lee chose it. | 1, 2 (item 1), 3 | The coauthor line could be read as conflicting with the developer's answer. I don't think it does, since the answer splits the work between them. |
| 5 | **Doesn't count.** They followed a suggestion without a reason. | 2 (table row 3) | None |
| 6 | **Counts, for the reasoning only:** they rejected this cache because it could return old prices. It doesn't support "dislikes caches". AI-assisted, because an agent made the suggestion. | 2 (table row 2), 3, 5 | Period unknown, because the start date is missing (Rule 3, items 2 and 3 both fit). |
| 7 | **Design: counts**, as a preference for plain functions over a class here. **Variable names: don't count.** AI-assisted. | 1, 2 (item 1), 3 | Same period overlap as 6. |
| 8 | **Unknown** until the developer sees both sides and gives a new answer. | 2 (item 2) | "The developer's answer settles each one" could make it count at once. Item 2 is more specific, so I followed it. |
| 9 | **Unknown.** Two answers disagree and nothing is settled. | 2 (item 2) | The later answer could be taken as the settling one, so Lee decided and it doesn't count. The row says it isn't settled. |
| 10 | **Two decisions, and both count:** the specific name `invoice` over `data`, and a function argument over inheritance. They support separate claims. Period unknown for both. | 1, 2, 3 | None |
| 11 | **The original fix counts once. The two cherry-picks don't count.** Period unknown. | 4 (item 3), 3 | None |
| 12 | **Doesn't count.** The linter requires snake_case. | 4 (item 2) | None for the names. Choosing the linter would be a separate decision, and the row doesn't say who made it. |
| 13 | **Doesn't count.** The framework requires a class, so there was no realistic alternative. | 4 (items 1, 2) | None. Choices inside the class would be judged separately. |
| 14 | **Unknown for the claim about code structure.** The code can't be read, and the message states no reasoning to support instead. | 5, default | "Doesn't count" rather than Unknown, because a message alone can never support a code claim. Same effect. |
| 15 | **All four count.** The three form a candidate, "return early instead of nesting", if three is enough. The fourth is listed against it as an exception for speed in a hot loop. Period unknown for all, so the candidate says an agent may have influenced it. It waits for the developer. | 6, 3 | With no validated number, it could be only a question for the developer. |
| 16 | **All seven count.** The four form a repository-class candidate. The three from 2025 are listed against it, with a note that the preference may have changed. It isn't guidance until the developer confirms it and says it still applies. Period unknown for all, so the agent-influence note applies. | 6, 3 | The three from 2025 could also form their own "plain functions" candidate. The rules don't say. |
| 17 | **All three count and form a candidate**, "split long functions". "Easier to test" is shown as a guess. Period unknown, so the agent-influence note applies. It waits for the developer. | 6 (item 3), 3 | Same threshold question as 15. |
| 18 | **Both count.** 2019 is pre-AI. 2025 is AI-assisted, because it's after the start date, even though nothing shows AI use. If both support one pattern, two is fewer than three, so it's a question. The agent-influence note isn't needed, because one is pre-AI. | 3, 6 | None |
| 19 | **Counts, for the reasoning only:** retries had to survive a restart. The event queue wasn't their idea. AI-assisted. | 2 (table row 2), 3 | "Had to" could be an outside requirement, which fails Rule 4, item 2. The defaults say nothing required it. Same period overlap as 6. |
| 20 | **The decisions count, but the candidate is rejected and stays rejected.** It never becomes guidance. Period unknown. | 6 | None |

## My own examples

1. **Rules 1, 2, 4.** One commit adds a retry wrapper the developer designed, variable names an agent picked, and import order set by a formatter. The wrapper counts and is AI-assisted. The names don't count (the agent decided), and neither does the import order (required).
2. **Rules 4, 6.** The developer replaces inheritance with composition, then backports it to two branches. That's one decision, not three, so it's a question rather than a candidate.
3. **Rules 5, 6.** Three counting decisions support a candidate and one goes against it. A force-push then removes one supporting commit and the opposing one. Both become Unknown. Support drops to two, so it becomes a question, and the opposing decision stays listed.
4. **Rules 2, 3.** In 2025, after the AI start date, the developer merged an agent's schema without comment. Today they say, "I agree with it, it's what I'd have chosen." It doesn't count, because agreeing now doesn't change who decided.
5. **Rules 2, 4, 6.** Three splits look alike. The developer made one, a reviewer instructed the second, and the third has no answer. Only the first counts, so it's a question.

## Unclear places

**A reasonable reader could credit the developer wrongly:**

1. **"The developer's answer settles each one"** against **"an answer that disagrees with the history"** is Unknown. A reader who stops at the first would count example 8. **Yes.**
2. **"The developer can settle it with a new answer after they see both sides."** Repeating the claim appears to be enough to override a commit message saying an agent proposed it. **Yes**, if the developer misremembers.
3. **"What the developer did at the time"** and **"Gave their own reason."** The rules don't say whether the reason must have been recorded then, or can be supplied during the scan. A reason invented later could turn a "Nothing" into a claim. **Yes**, for the reasoning.
4. **"A claim about that reasoning"** and **"enough independent decisions that count."** Nothing says whether reasoning-only decisions count toward a pattern. Three reasoned acceptances of agents' event queues could become "prefers event queues". **Yes. I think this is the most serious gap.**
5. **"Every decision that goes against it."** It doesn't say whether the decision must be the developer's. Lee's opposing choice could be shown as a change in the developer's preference. **Yes**, though the developer reviews the candidate.
6. **"With fewer, it's a question for the developer."** The rules don't say what a "yes" does. It could become guidance on one or two decisions. **Partly:** it might overstate a preference, but the developer has agreed to it.

**Unclear, with little or no risk of wrong credit:**

7. **"Approved, merged, or followed a suggestion with no reason."** The table has no row for rejecting or changing a suggestion without a reason, or for choosing among an agent's options. The default suggests Unknown. **Possibly**, if choosing an option is read as "came up with the solution".
8. **"Something shows that AI was used"** and **"the start date or the decision's date is missing"** can both be true (6, 7, 19). There's also no label for a developer who never used AI. **No**, since the label doesn't affect counting.
9. **"#1305 proposes three, and nobody has validated a number."** This doesn't say whether to use three, which affects 15, 17, and 20. **No**, it affects strength only.
10. **"If later decisions go the other way, the preference may have changed."** It doesn't say whether the later ones form their own candidate (16). **No.**
11. **"The decision becomes Unknown"** and **"stays listed even if its source is lost."** These fit together only if "listed" and "counted" are different, which isn't stated. **No.**
12. **"A project rule."** It doesn't cover a rule the developer wrote. Following it doesn't count, but writing it might. **No**, it would more likely undercount.
13. **"Narrows"** and **"Only a confirmed candidate."** It doesn't say whether a narrowed candidate is confirmed, or whether its decisions are counted again. **No.**
14. **"A rejected one stays rejected."** It doesn't say whether new decisions or a narrower version can bring it back. **No**, but a reworded version could get around the rejection.
