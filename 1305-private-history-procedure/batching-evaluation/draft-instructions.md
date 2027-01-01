# Read a long history in batches

These steps add to `history_analysis/SKILL.md`. Its rules still hold, except where a step here says otherwise. Each batch is read in its own session, and what you write down is all that the next session has.

Everything goes in the scan's private folder, `<scan>`. Create it at the start, as step 6 of the skill says, and use `<scan>/evidence/` in place of a temporary file for the lists.

| File in `<scan>/evidence/` | What it holds | Who writes it |
| --- | --- | --- |
| `scope.md` | The repository, the developer's names and addresses, and their answers about AI | Setup |
| `commits.tsv` | One line for each commit in the scope, which never changes after the setup | Setup |
| `rules.md` | What the project required, and from which commit to which: its contributing guide, formatter, linter, and framework notes, including deleted ones | Setup |
| `batch-01.md`, `batch-02.md`, ... | One record for each commit in that batch | One session for each batch |
| `patterns.md` | The patterns across the whole history, before the developer has answered | Consolidation |
| `check.md` | What an independent session found wrong with `patterns.md` | Check |
| `evidence.md` | The evidence file the skill describes | Consolidation, after the developer's answers |

## A. Set up

1. Do step 1 of the skill, and write the answers to `scope.md`.
2. List every commit, oldest first by commit date, in `commits.tsv`: its number, full ID, author, author date, size of its changes in bytes, patch ID, and batch. Write "merge" in place of the patch ID for a merge, and "none" for an empty commit.
3. Fill each batch with the next commits in the list until it has 200,000 bytes of changes or 40 commits, whichever comes first. Nobody has tested these two numbers. They limit one session, and never which repository can be read. A commit that's larger than the batch size gets a batch of its own, and is read one file at a time.
4. Do step 3, item 5 of the skill once, for the whole history, and write it to `rules.md`. A batch can't see a rule that was added in another one.
5. Say how many commits and batches there are.

The size of a commit's changes is the length of what `show '--format='` prints. If two commits have the same commit date, keep the order `log` gives. `commits.tsv` and the records replace the three coverage lists in step 2 of the skill. Build your reading folder again in each session, and delete it at the end.

## B. Read one batch

Read `scope.md` and `rules.md`, and take the first batch whose file doesn't end with a "Batch complete" line. Look only at the last line of another batch's file, since its contents would color what you see here. To understand a change or find its alternative, you may also read the files it changed, and the ones they use, as they were at that commit. Don't read the whole project for it.

For each commit in the batch, in order, do step 3 of the skill. Then write its record **before you open the next commit**, in this form:

```text
### 17 <full ID>
Author: <name>. Date: <date>. Message: "<first line>"
Files: <each path, and the functions or classes it changed>
What the code does now: <one to four plain sentences>
Decisions:
- 17.1 Problem: ... Chose: ... Alternative: ... Shown by: ... Required by: ... Reason recorded: "..." or none. Credited to: ...
End of 17
```

1. **Describe what the code does even where nothing stands out.** You can't tell from one batch which choices matter later. Say how it treats a missing or bad value, where it gets the time and other state, where input is checked, what the names tell the reader, and which part does which job, for each of these that the change touches. Include the small helpers inside a bigger change.
2. Where new code was put is a choice too. Give every choice its own number, even one that seems minor or comes up only once. Write "Decisions: none", and why, when there's no choice.
3. "Alternative" names where you saw it: the code that was removed, other code in the project at that commit, or the message. If you saw none, write "none seen". "Required by" names the tool, rule, framework, or reviewer, or "nothing seen".
4. Record only what the history shows. Don't count, name a preference, guess a reason, or say that a choice is typical of the developer.
5. For a commit whose patch ID is also in another batch, write its record as usual, and name the other commit's number.
6. For a commit that can't hold a choice, such as generated code or an updated lock file, write "Not opened", and the reason.
7. For a commit you can't read, write "Unreadable", and the error.

When every commit has a record, compare the numbers with `commits.tsv`, and end the file with `Batch complete: 13 of 13`. Then stop. Don't start another batch.

**If a batch was interrupted,** keep each record that ends with its "End of" line, and delete a record that doesn't. Then write every missing record, in order.

## C. Put the whole history together

Use a new session. Don't read the repository until item 3.

1. Check that every commit in `commits.tsv` has exactly one record, and that every batch is complete. If not, stop and say what's missing.
2. Read all the records. Lines in `commits.tsv` with the same patch ID are one decision, wherever they are. Then group the decisions about the same problem, across every batch. Put down each group, however few decisions it has.
3. For each group that could become a candidate or a question, follow step 4 of the skill, items 1 to 6, with the history open again:
   1. **Look for the other way.** Search what the code does in every record, including commits with no decision, for a place where the same problem came up. Open each one. A batch couldn't know that this pattern would matter, so its record may mention the place only in passing.
   2. **Look at what came later.** Use the files and functions in the records to find every later commit, by anyone, that touches or calls the code behind each decision. Open each one.
   3. Open every commit you cite. A record helps you find evidence, and only the commit is evidence.
4. If the developer later replaced their own choice in the same place, count one decision, and use the replaced code as its alternative. If counting both would change the result, say so, and ask. Count now, across the whole history, and never inside a batch. Use the table in step 5 of the skill.
5. Write `patterns.md`: every group, with each decision's number, full commit ID, date, and who seems to have made it. Add its alternative, the decisions against it, the related ones that don't count and why, later changes, the reason marked "my guess", and the result from the table. Put the numbered list of questions for the developer at the end. Mark everything that still depends on their answer. Show at most 15 candidates, the best supported first, and list the rest as deferred.

Stop there. Don't ask the developer anything until the check below is done.

If the records don't fit in one session, do items 2 to 5 once for each kind of choice in "What to look for", each in a new session that adds to `patterns.md`. One last session then reads only `patterns.md`, and joins groups that overlap.

## D. Check the evidence before the developer sees it

Use a new session that wrote none of these files. It writes only `check.md`.

1. Compare the commits in the repository with `commits.tsv`, and `commits.tsv` with the records. Work out the patch IDs again. Check that `patterns.md` has every part that C asks for.
2. Open every commit that `patterns.md` cites. Check that it shows the decision, had an alternative, is independent of the others, and is credited as the rules say.
3. For each candidate, search the repository yourself for a decision against it and for a later change that affects it, without relying on the records.
4. Open at least one in ten of the commits with no decision, picked across the batches, and check that the record says what the code does.
5. Look for a decision that was missed, a copy counted twice, and a guess that isn't marked.

List each problem under "Has to be fixed" if it could change a count, a result, a question for the developer, or the coverage, and under "Minor" if not.

## E. Ask the developer once

The consolidation session fixes what the check found, after looking at the commits itself. A decision that the check found gets the next free number for its commit, in `patterns.md`. Leave the batch files as they are. Then go on with step 4, item 7, and steps 5 and 6 of the skill, in one conversation that covers the whole history. Ask who made a decision only when it's behind one of the 15 candidates you'll show, for or against, or could change one of them. Leave the decisions behind every other pattern Unknown, and list those patterns as deferred. At most 15 candidates, and the questions about them, have to fit in the time the developer gave you. Keep three things apart in every file: what the history shows, what you worked out, and what the developer said. `evidence.md` points at the batch files for the record of each commit, and doesn't copy them.
