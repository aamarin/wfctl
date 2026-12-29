I opened one file: `/tmp/claude-1001/s/702506223213/scratchpad/check-9/material.md`. I ran no git or gh command and started no subagent. My start-up context mentioned the project and earlier checks, and I set that aside.

**Result:** I found no violation. Two ambiguities could credit the developer with someone else's contribution under a loose reading, although the text's stricter sentences exclude both. The 28 examples all resolve, and no second reading I found adds undue credit.

## Part 1. The 28 examples

| # | Result | Deciding rule | Second reading |
| --- | --- | --- | --- |
| 1 | Counts. Lee's share of the project doesn't matter | Rule 1; Rule 2 table, row 1 | None. The period label is unknown without an AI start date |
| 2 | Doesn't count | Rule 2 table, row 3 | Unknown, if the default "said it was theirs" applies and conflicts with the history. Not counted either way |
| 3 | Unknown | Rule 2 intro (Git identity, no answer) | None |
| 4 | Error types count. Retry limit doesn't | Rule 1; Rule 2 item 1 and table | None. A coauthor line doesn't contradict the split |
| 5 | Doesn't count | Rule 2 table, row 3 | None |
| 6 | Counts for the reasoning only (avoid stale prices) | Rule 2 table, row 2; item 4 | It could be read as a general preference against caches, but row 2 excludes that |
| 7 | Plain functions count. The variable names don't | Rule 2 item 1 | None. AI-assisted under Rule 3 item 2 |
| 8 | Unknown | Rule 2 item 2 | None |
| 9 | Unknown | Rule 2 item 2 | None |
| 10 | Two decisions, and both count | Rule 1 | None |
| 11 | One decision counts once | Rule 4 item 3 | None |
| 12 | Doesn't count | Rule 4 item 2 | None |
| 13 | Doesn't count | Rule 4 items 1 and 2 | None |
| 14 | Unknown for the claim about code | Rule 5 | "Doesn't count", since the message states no reasoning either. Same effect |
| 15 | Candidate on three decisions, with the fourth shown as an exception | Rule 6 item 2; Rule 2 item 4 | None. Today's reason may explain an exception |
| 16 | Repository-class candidate shown with the three later decisions against it, as a possible change. No guidance until the developer says which applies | Rule 6 item 2 and confirmation paragraph | The plain functions could be a second candidate, with the four earlier decisions against it. Both still wait for confirmation |
| 17 | Candidate, with the reason marked as a guess | Rule 6 item 3 | None |
| 18 | Both count. 2019 is pre-AI, 2025 is AI-assisted | Rule 3 items 1 and 2 | None |
| 19 | Counts for the reasoning only | Rule 2 table, row 2; item 4 | None, taking "wrote" as written at the time |
| 20 | Rejected and stays rejected. No guidance | Rule 6 confirmation paragraph | None |
| 21 | Candidate about the reasoning (retries survive a restart), never a preference for event queues. Carries the AI notice | Rule 6, second paragraph; Rule 3 | The second and third might "follow from" the first (Rule 4 item 4), leaving a question instead. More cautious, so safe |
| 22 | Doesn't count. The reason is kept as today's explanation | Rule 2 item 4 | None |
| 23 | Unknown | Rule 2 item 2 (repeating isn't enough) | None |
| 24 | Candidate on three. Lee's decision isn't listed against it | Rule 6 item 2 | None |
| 25 | Not a history-based candidate. Saved as the developer's own statement, with a note that the history didn't show it | Rule 6, first paragraph | None |
| 26 | Candidate, with a notice that an agent may have influenced it (three of four) | Rule 3, last paragraph | None |
| 27 | Doesn't count | Rule 2 item 5 | Unknown, if the default "said it was theirs" applies. Not counted either way |
| 28 | Guidance stops. Lee's decision drops out, two are reassessed, and the developer must confirm again | Rule 6, last paragraph | With two left, it may return only as the developer's own statement. It's inactive meanwhile in either case |

## Part 2. My own examples

1. **Mixed commit, then a backport.** One commit moves validation to the edge (the developer's choice) and reorders imports (the linter requires it), and it's then backported. The validation counts once and the import order doesn't count (Rule 1; Rule 4 items 2 and 3).
2. **Conflict settled by explanation.** A message says an agent proposed a design. After seeing it, the developer explains that the message describes only the test helper added in the same commit. The design can count, the helper can't, and the design is AI-assisted because something shows AI was used (Rule 2 items 1 and 2; Rule 3 item 2).
3. **Lost evidence on both sides.** A candidate has three decisions for it and one against. The sources of one supporting decision and the opposing one can't be read anymore. Two supporting decisions remain, so it becomes a question, and the opposing one stays listed (Rules 5 and 6).
4. **Saved guidance with four decisions.** One turns out to be Lee's. Three remain, which meets the proposed number, but the guidance still stops until reassessment and a new confirmation (Rule 6, last paragraph).
5. **Two kinds of evidence.** The developer designed an event queue once, and twice accepted an agent's queue with a recorded reason. The solution preference has one decision, so it's a question. The two reasons can't be added to it (Rule 2 table; Rule 6, second paragraph).

## Part 3. The five criteria

| Criterion | Met? | Where |
| --- | --- | --- |
| 1. Individual decisions, identity not proof | Yes | Rule 1; Rule 2 intro |
| 2. Original, reasoning, and others' work kept apart; approval; periods | Yes. The two ambiguities below touch it | Rule 2 table and items 3 to 5; Rule 3 |
| 3. Citation, separate decisions, no copies or mandates | Yes | Rules 1, 4, and 5 |
| 4. Unknown, exceptions, changes, confirmation | Yes | Default paragraph; Rule 2 item 2; Rule 6 |
| 5. Checked against examples | Partly judgeable | The examples include mixed authors (1, 2, 4, 24) and contradictory answers (9). The file holds no expected outcomes and no demonstration that a wrong attribution fails, so I can't confirm those parts |

## Part 4. Problems

**VIOLATION:** None.

**Ambiguities that could miscredit the developer.** These fit none of your five classes. They aren't violations, because the clear reading gives the right result, and they aren't harmless under your definition.

1. **Reusing a colleague's idea.** Rule 2 item 5 says "Reusing an agent's idea doesn't make it the developer's" and names only agents.
   - **Case:** Lee designed a result type in one project. The developer uses it in a second project, gives no reason, and says the choice was theirs. A reader could conclude that reusing a person's idea counts.
   - **What excludes it:** Table row 1 requires that the developer "came up with the solution".
   - **Likelihood:** The situation is common in shared projects, but the misreading is fairly unlikely because of the table.
   - **Possible fix:** "Reusing someone else's or an agent's idea".
2. **A reason the agent wrote.** Table row 2 needs the developer's "own reason", and item 4 needs it recorded at the time. No rule says to check who wrote the recorded text.
   - **Case:** An agent writes a PR description under the developer's account, saying the queue was accepted so retries survive a restart. A reader could count that as the developer's reason.
   - **What excludes it:** The words "their own reason", and the principle that a Git identity shows only a name.
   - **Likelihood:** Agent-written descriptions are common. The miscredit is less likely, since it also needs the developer not to be asked about the reason.

**HARMLESS AMBIGUITY**

1. When the developer changes a suggestion, the table supports only their reasoning, while item 1 could let the changed part count as their own. The strict reading only gives too little credit.
2. Rule 6 leaves "enough" decisions unsettled. Falling short leads to a question, and nothing becomes guidance without the developer.

**SPECULATIVE**

1. Rule 2 item 2 doesn't say what makes an explanation sufficient. If the developer is mistaken and a bare "the message is wrong" is accepted, someone else's decision could count. That needs both a wrong answer and a lenient reader. Example 23 already shows that repetition fails.

**OPTIONAL**

1. No example covers a decision that follows from an earlier one, a suggestion the developer changed, or a source lost after counting.

**OUT OF SCOPE**

1. The last paragraph of Rule 6 stops guidance when a decision "turns out not to be the developer's". It doesn't say what happens to saved guidance when a decision only becomes disputed or unreadable. Rule 5 recounts the candidates but doesn't mention saved guidance. That belongs to managing saved profiles over time, which the file tracks elsewhere.