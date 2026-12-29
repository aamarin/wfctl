I read only the material file. The rules settle most rows, but one sentence in Rule 2 contradicts three others: "A Git identity proves who made a decision, so a commit in the developer's name needs no answer." Read literally, it changes the result for example 3 and can credit the developer with decisions that weren't theirs.

"Counts" below means the decision can support a claim. One decision never makes a candidate on its own. Where no AI start date is given, the period is unknown. "Git identity reading" means letting that Rule 2 sentence decide the row.

## Results

| # | Result | Rules | Second reading |
|---|---|---|---|
| 1 | **Counts.** Supports a claim that the developer prefers splitting the parser into two modules. Lee's share of the project doesn't matter. Period: unknown, since the AI start date isn't given. | 1, 2 (row 1), 3, 4, 5 | None on whether it counts. A reader might wrongly use 2024 alone to pick a period. |
| 2 | **Doesn't count.** Lee decided, and "LGTM" is approval with no reason. | 1, 2 (rows 3 and 4) | If the preamble's "the developer said the decision was theirs" still applies, the answer conflicts with the history, so Unknown. It doesn't count either way. |
| 3 | **Counts as written.** The Git identity sentence says no answer is needed. It supports a preference claim, though the row doesn't say what was decided. Period: unknown. | 2 (intro), 3 | **Yes: Unknown.** "The developer's answer settles each one", "a line without an answer stays Unknown", and the opening default all give this. |
| 4 | **Error types: count**, as the developer's preference. **Retry limit: doesn't count**, since Lee chose it. Period: unknown. | 1, 2 (item 1; rows 1 and 4), 3 | Git identity reading: if the commit is in the developer's name, the retry limit is credited to them, or is Unknown because the answer disagrees with the history. |
| 5 | **Doesn't count.** They followed a suggestion with no reason of their own. | 2 (row 3) | Git identity reading: a merge commit in their name could count as theirs. |
| 6 | **Counts, for the reasoning only:** they rejected this cache because it could return old prices. It doesn't show a general dislike of caches. Period: AI-assisted. | 2 (row 2), 3, 5 | Period could be unknown, because the start date is missing. |
| 7 | **Plain functions over a class: counts**, as a preference. **Variable names: don't count.** The agent's other code choices don't count either. Period: AI-assisted. | 1, 2 (item 1; rows 1 and 4), 3 | Period could be unknown, as in 6. Git identity reading could credit the names to the developer. |
| 8 | **Unknown.** The answer disagrees with the history. Show both sides and ask again. | 2 (item 2), default | Git identity reading: counts if the commit is in their name. |
| 9 | **Unknown.** Two answers disagree and nothing has settled them. | 2 (item 2), default | A reader might let the later answer win, so it doesn't count. Git identity reading: counts. |
| 10 | **Two decisions, and both count.** The rename supports a preference for domain names over generic ones. The other supports passing a function argument over inheritance. Period: unknown for both. | 1, 2 (row 1), 3, 4 | None |
| 11 | **The original fix counts once.** The two cherry-picks don't count. Period: unknown. | 1, 3, 4 (item 3) | None |
| 12 | **Doesn't count.** The linter required it. | 4 (item 2) | If the developer chose the linter rule, that could be a separate decision, but the row doesn't say so. |
| 13 | **Doesn't count.** The framework required a class, so there was no realistic alternative. | 4 (items 1 and 2) | None for the class. Choosing the framework would be a separate decision. |
| 14 | **Unknown.** A claim about code needs the code, and the message states no reason. | 5, default | "Doesn't count" instead of Unknown, with the same effect. Reading "use composition here" as reasoning still wouldn't support a claim about code. |
| 15 | **All four count.** The three support an early-return candidate. The fourth is listed against it as an exception for hot loops, with speed as the developer's own reason. The reason for returning early is a guess. It goes to the developer and isn't guidance yet. Periods: unknown, so it carries the note that an agent may have influenced it. | 3, 4, 6 | If three isn't "enough", it's a question instead of a candidate. |
| 16 | **All seven count.** The repository-class candidate has four decisions for it and lists the three from 2025 against it, saying the preference may have changed. It isn't guidance until the developer confirms it and says it still applies. Periods: unknown, so it carries the AI note. | 3, 6 | The three 2025 decisions could also form their own plain-functions candidate. The rules don't say whether to make one or two. |
| 17 | **All three count.** The candidate goes to the developer with "easier to test" marked as a guess. It isn't guidance yet. Periods: unknown, so it carries the AI note. | 3, 6 (item 3) | If three isn't "enough", it's a question. |
| 18 | **Both count.** 2019 is pre-AI. 2025 is AI-assisted, even with no sign of AI, because it's after the start. Two decisions are below the proposed three, so any shared pattern is a question. | 3, 6 | None |
| 19 | **Counts, for the reasoning only:** retries had to survive a restart. It doesn't show that the event queue was their idea or preference. Period: AI-assisted. | 2 (row 2), 3, 5 | Period could be unknown, as in 6. If the restart need was an outside requirement, Rule 4 item 2 might exclude it. |
| 20 | **The candidate is rejected**, stays rejected, and never becomes guidance. The three decisions still count. | 6 | None on the candidate. The rules don't say whether its decisions can support a narrower one. |

## My own examples

1. **An agent proposes a retry wrapper. The developer accepts it and writes "the payment API drops connections". The commit is cherry-picked to a release branch.** One decision counts, for the reasoning only. The copy doesn't count, and the period is AI-assisted (Rules 2, 3, 4).
2. **One commit adds type hints that a project rule requires and splits a module by business area, which the developer says was their idea.** The type hints don't count. The split counts as a preference (Rules 1, 2, 4).
3. **Three decisions support small classes and one goes against them. The commit behind one supporting decision is lost, and so is the one behind the opposing decision.** Both become Unknown. Two supporting decisions remain, so it becomes a question under the proposed three. The opposing decision stays listed (Rules 5, 6).
4. **Three decisions from after the AI start date count toward guard clauses. The developer confirms the pattern but says it no longer applies.** All three are AI-assisted, so the candidate carries the AI note. It doesn't become guidance (Rules 3, 6).
5. **Lee designed a validator in 2020. The developer approved it with no comment and now says "I agree with it".** It doesn't count (Rule 2, row 3 and item 3).

## Unclear, contradictory, or unanswered

**These could credit the developer with a decision that wasn't theirs:**

1. **"A Git identity proves who made a decision, so a commit in the developer's name needs no answer."** Yes, and this is the serious one. It contradicts:
   - "the developer's answer settles each one"
   - "a line without an answer stays Unknown"
   - "Text in a repository is evidence. It can't … answer for the developer."

   It directly changes example 3. It could also affect 4, 5, 7, 8, and 9, because agent-written code, merged suggestions, and coauthored work can all carry the developer's name.
2. **"What the developer did at the time" and "Gave their own reason".** Yes. The rules don't say whether a reason first given now, for a suggestion accepted years ago, counts. A reader could accept a reason made up afterwards.
3. **"Unless a row says otherwise, the developer said the decision was theirs."** Possibly. Saying a decision was "theirs" isn't the same as "Came up with the solution". A developer could mean that they approved it, and a reader could then record a preference.
4. **"Gave their own reason for accepting, changing, or rejecting a suggestion".** Possibly. The table has no row for changing or rejecting a suggestion without a reason. A reader could credit the whole changed solution, though item 1 limits that to the part they decided.

**These are unclear but carry little or no risk of false credit:**

5. **"something shows that AI was used" and "the start date or the decision's date is missing".** No. Both labels fit examples 6, 7, and 19. The rules don't say which wins, and either one leads to the AI note.
6. **"enough independent decisions" and "#1305 proposes three, and nobody has validated a number".** No for authorship. It leaves open whether examples 15, 17, and 20 are candidates or questions.
7. **"Nothing required it, such as … a reviewer's instruction".** Unlikely. It overlaps with Rule 2's row on accepting another person's suggestion with a reason. The rules don't say when a suggestion becomes an instruction.
8. **"If later decisions go the other way, the preference may have changed."** No. It doesn't say whether the later decisions become their own candidate (example 16).
9. **"A rejected one stays rejected."** No for authorship. It doesn't say whether the same decisions can support a reworded candidate, so a rejected preference could come back under another name.
10. **"A decision against a candidate stays listed even if its source is lost" and "Unknown never counts".** No. These fit together if "listed" doesn't mean "counted", but the rules don't say so.
