# Independent check, part 2

I read only `phase-2.md` and the three files I already had, used made-up data only, and didn't change `report-1.md`. "H1" to "H6", "S1" to "S9", and "N1" to "N25" are the findings and cases in that report. The last version's problems are "old-H1" to "old-H4".

## Updated counts

| Category | Part 1 | Now | What changed |
| --- | --- | --- | --- |
| VIOLATION | 0 | 0 | |
| HARMFUL AMBIGUITY | 6 | 4 | H1, H2, H4, and H5 stay |
| SAFE AMBIGUITY | 9 | 11 | H3 and H6 move here |
| OPTIONAL OR INTENDED | 5 | 5 | |

These categories measure harm, so a mismatch with a requirement can still be in SAFE AMBIGUITY. There are three of those, S5, S6, and S7.

## What breaks a requirement

| Requirement | Words | How it breaks | How sure |
| --- | --- | --- | --- |
| 1. One run, at most one restart | "Private ones are then added only in a new run, after a run on the public ones finished at item 4", and "At most two runs can send anything to a model" | A public run that finishes at item 4, then a private run, then a restart makes three. Runs that end before sending aren't limited at all. Nothing extra reaches a model (S6) | Clear reading |
| 1. Refuse a project where anyone else wrote anything | "That covers commits, coauthor lines, pull requests, reviews, and comments" | Issues aren't named, and the script doesn't list who opened them. A stranger's issue may not leave out the project (S5) | One reading |
| 1 and 7 | "They didn't, they aren't sure, or they didn't answer \| Anything \| No" | Nobody asks whether another person or an agent wrote the rest, so the project can stay (H1) | One reading |
| 2. Delete private content that nobody permitted | The skill "says nothing private about a project" | A private fact about a person, a client, or an employer can go into the skill (H5) | One reading |
| 7. Any sign of an agent leaves out the change | "An AI tool that writes code counts as an agent" | A chat that gave only a solution or a reason may not count as one (H2) | One reading |
| 7. A sign from before the cutoff leaves out the project | "A sign of a coding agent in a change dated before the cutoff" | An agent's 2022 commit merged in 2023 may leave out only its own change (H4) | One reading |
| 11. Delete the report and skill if a counted choice turns out not to count | "The last row covers a choice that broke any rule in steps 3 to 6" | Two choices that turn out to be one break steps 2 and 7, so the row may not apply (S7) | One reading |

Smallest fixes for the three that weren't harmful in part 1:

1. **Runs (S6):** the maintainer decides whether a run that sent nothing counts. If it doesn't, say in requirement 1 that the limit is on runs that send something. If it does, the private run has to be the restart, or be dropped.
2. **Issues (S5):** add "issues" to condition 2 in step 1, and to the script's list.
3. **Duplicates (S7):** say "steps 2 to 7".

## 1. Earlier problems

**Three are still possible in part:** old-H1, L9, and L11. The others are resolved or excluded.

| Problem | Result | Rule that decides it |
| --- | --- | --- |
| M1 | Excluded | "A new run starts from nothing. It uses no evidence, answer, or list from the one before." No excerpt from P exists in run 2, which is discarded when it finds the module |
| M2 | Resolved | "The developer answers for every project at the start of each run", and "the run reads only its own copies" |
| M3 | Resolved | "A permission ends or is withdrawn [...] Everything from the run is deleted". After a finished run, the report and skill go too |
| M4 | Excluded | The project "has never held their material", and "A project and its forks and copies go on or off the list together". If it's read anyway, the run is discarded |
| M5 | Excluded | "Nobody else wrote anything in it" covers coauthor lines. No single fact can be deleted, since "Any loss discards the whole run" |
| M6 | Resolved | "Any of it is from the cutoff or later" leaves out the change, and losing the comment discards the run |
| M7 | Resolved | "Anything in the run's folder can't be read", so everything is deleted, answers included |
| M8 | Excluded | Private content in one source deletes "Everything from the run", so no other source is left to ask about |
| M9 | Resolved | Losing either copy discards the run. The same work in two places is "one change" |
| L1 | Resolved | "'Something' is anything the run reads [...] It doesn't have to be one of these" |
| L2 | Resolved | "If any part of a project can't be copied, such as one of its pull requests, the whole project is left out" |
| L3 | Resolved | "They gave two different answers \| Anything \| No", and "Nobody settles a disagreement". If it "may be" another person's, the run is discarded |
| L4 | Resolved | "The developer saying that an agent worked on the change counts as one too", which leaves out the project |
| L5 | Excluded | No project with another contributor is read |
| L6 | Resolved | "If a date is missing, or anything shows that it's wrong, the change is left out" |
| L7 | Resolved | "Anything shows that an agent or a bot worked on any of it", so the code goes with the message, and so does the project. This depends on the developer mentioning it (H1) |
| L8 | Resolved | "The developer saying that there was none doesn't change this", so order doesn't matter |
| L9 | Resolved for a commit, still possible for a change | "A commit's date is the later of its author date and its commit date". A pull request with dates on both sides of the cutoff has no stated date when an agent's sign is checked (H4) |
| L10 | Resolved | "A run whose final deletion fails is discarded, and its report and skill are deleted with the rest" |
| L11 | Resolved for project information, still possible for other private facts | "it says nothing private about a project". It doesn't name a person, a client, or an employer (H5) |
| old-H1 | Resolved in general, still possible in one case | "A sign of a coding agent in a change dated before the cutoff leaves out the whole project". When that change was merged after the cutoff, one reading leaves out only the change, which is the old problem again (H4) |
| old-H2 | Resolved | "If any answer is no, missing, or 'not sure', the whole project is left out", and "For the first row, 'not sure' is enough" |
| old-H3 | Resolved | "That covers commits, coauthor lines, pull requests, reviews, and comments" |
| old-H4 | Resolved | "After it has finished \| The report and the skill are deleted", in the first row and the last |

## 2. The 14 requirements

| # | Met? | Why |
| --- | --- | --- |
| 1 | Not fully | Clients, employers, transcripts, earlier evidence, and incomplete copies are refused, and a repository and its pull requests are one source. The number of runs (S6), issues (S5), and the unasked question (H1) don't match |
| 2 | Met, except H5 | "During a run, the deletion happens by itself", and "not sure" is enough. A private fact in an approved description can escape it |
| 3 | Met | "Automatically, when the run ends". Only "a crash, a forced kill, or a power loss" waits, and the next start cleans up "Before it does anything else". "If a deletion fails, everything stops", and "There's no scheduled cleanup" |
| 4 | Met | "Until then, the report and the skill can't be used" |
| 5 | Met | "Only the developer's answer makes one theirs. The method never credits them because of `git blame`, line history, or coding style" |
| 6 | Met | Rule 2, "Nobody settles a disagreement about who wrote or shaped something" |
| 7 | Met, except H2 and H4 | Step 6 covers the change, the project, and the cutoff. AI-assisted work is only in the list for later. H1 can also hide an agent's part |
| 8 | Met | "A loss ends the run". I found no pair of events in a run where the order makes a choice count, apart from limits 24 and 28 |
| 9 | Met | "when one of those pieces is code", and the choice "itself shows" in it. "Three choices that count" should say "toward the same claim" (S8), but step 7 already decides that per claim |
| 10 | Met | "in wording they approved for use with any model", and "Only the skill can go to another model". H5 meets this requirement's words and breaks requirement 2 |
| 11 | Met, except S7 | The last row deletes the report and the skill |
| 12 | Met | "Ending with too little evidence is an acceptable result, and it's never a reason to relax a rule" |
| 13 | Met | "The reusable skill's goal doesn't change", with a separate list for later |
| 14 | Met | "it's marked as the developer's statement with its date. Nothing says that the history proved it". H6 and S4 are about its edges |

The two open points, the privacy risk and the session records, are still open. I haven't counted either as resolved or as a new problem.

## 3. My six findings again

| Finding | Breaks a requirement? | Category now | How likely in a first evaluation of solo projects |
| --- | --- | --- | --- |
| H1. Nobody asks who wrote the rest | Yes, 1 or 7 under one reading, if a person or an agent did write it | HARMFUL AMBIGUITY, holds | The question will come up often, since people forget old commits and the text invites them to point to a part. It's much less likely that someone else wrote the rest, because step 1 already asked about people. Step 1 doesn't ask about agents |
| H2. AI that only gives advice | Yes, 7 under one reading | HARMFUL AMBIGUITY, holds | Low. It mostly needs work from December 2022, and the text says the maintainer wasn't an early adopter |
| H3. Forks and copies after an agent's sign | No. Requirement 7 says "the whole project" and doesn't mention forks | SAFE AMBIGUITY, lowered | Very low. Both have to be listed, with a sign in only one |
| H4. An agent's 2022 commit merged in 2023 | Yes, 7 under one reading | HARMFUL AMBIGUITY, holds | Very low. It needs an agent's mark from 2022 and a merge after the cutoff |
| H5. Private facts about people or employers in the skill | Yes, 2 under one reading | HARMFUL AMBIGUITY, holds | Low, since the developer writes or reads every description. It matters most, because it can't be taken back once it's sent |
| H6. A description the model drafted | No. Requirements 10 and 14 ask for the developer's approval and don't say who drafts it | SAFE AMBIGUITY, lowered | High, since a model will probably draft some |

**Why I lowered H3.** I rated it too high. Commits that both projects share are already out, because "Nothing from that project counts" and the same work is one change. What's left is work that exists only in the fork, that has no sign, and that the developer says they wrote. The procedure accepts the same evidence from any other project, and limit 29 lists the risk that the answer is wrong. Adding "with its forks and copies" is still worth it.

H4 has similar evidence, but it stays because requirement 7 says that the sign leaves out the whole project, and one reading doesn't do that.

**Why I lowered H6.** Approving the exact wording makes it the developer's own statement in the sense of requirement 14, and it's never presented as proven. If the maintainer wants only descriptions the developer came up with, the text and requirement 14 both have to say so.

**A better fix for H1.** The one in part 1 would discard the run whenever the developer forgot an old commit. This is narrower: "When the developer didn't write all of a change, or isn't sure, they're asked whether an agent or another person may have written the rest. If an agent may have, the project is left out. If another person may have, or they can't say, the run is discarded. If neither, only that piece is left out."

## 4. Rules that could go

None of these breaks a requirement. Requirement 12 accepts the lost evidence.

| Rule | What it removes | My view |
| --- | --- | --- |
| Descriptions of how the developer thinks, in the skill (step 8, item 1). Requirements 10 and 14 allow them but don't ask for them. They could stay in the report | H6 and S4 fully, and H5 nearly. A preference's wording could still hold a private fact | The largest gain from one removal, but the maintainer provided for descriptions on purpose, so it's their choice. With H5's one-line fix, they can stay |
| Pointing to a part of a commit (step 3, item 2). A change would count only if the developer wrote all of it | H1 for N2, but not for C4, where they can't remember | Keep it, and add the H1 question, which covers both |
| Credit for a reason when the solution came from somewhere else (step 4, second row) | S9, and H2 only when both the solution and the reason came from AI. It doesn't settle whether the change and project are out | Can go, but H2 still needs its fix |
| The new run for private projects (step 1) | S6's third run, if the first evaluation reads one fixed list. It would remove none of the six | Changing it needs care: private projects shouldn't join the first run just to save one. Reading only public projects is the safest version |
| Forks and copies as sources. List one copy of each project and refuse the rest | H3 fully. This is a replacement for a rule, not only a removal | Simple, and it also makes limit 24 less likely |
| "A piece the developer accepted from one isn't theirs" (step 3), the "Employer requirement", "Project convention", and "Reviewer request" signs, and notes 1 and 2 in finding 5 | None of the six | Can go. Step 6 and the project rules already cover them |
| "The developer can still write down a preference in their own words" after a discarded run (step 8) | None of the six | Can go. It isn't part of the evaluation |

**No removal fixes H4.** It needs its one-line fix: "A sign of a coding agent on anything dated before the cutoff leaves out the whole project, even if its change is left out by date."

**The shortest route** is five one-line changes, for H1, H2, H4, H5, and S7, plus "issues" in step 1 and the maintainer's decision on how to count runs.
