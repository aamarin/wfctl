# Targeted independent check, part 1

Checked: `procedure.md` (the text at `ba5eee4a`) against `cases.md`, plus 15 cases of my own. Every example is made up.

| Category | Count |
| --- | --- |
| VIOLATION | 0 |
| HARMFUL AMBIGUITY | 0 |
| SAFE AMBIGUITY | 13 |
| OPTIONAL OR INTENDED | 4 |

The closest call is S1 (H8). I explain there why I didn't call it harmful, and what would change that.

## What my start-up context already showed

I didn't use any of this to work out a result:

1. The branch's recent commit subjects. They say that the rules ask about AI once for each project, that the cutoff moved to January 1, 2023, that approved descriptions of how the developer thinks can go in the skill, and that a test fails on AI help nobody was asked about.
2. Background copied from the session that started me. It says that a yes or an uncertain answer about AI leaves the project out, what AI assistance includes, and that the skill must leave out names and private information about other people, clients, and employers. It also lists what a blocking finding should establish.

These overlap with the expected results for sets G and H, so this check isn't fully blind there. I took each result from a quoted rule. I read only the three files in the folder, and no real history.

## VIOLATION

None found.

## HARMFUL AMBIGUITY

None found.

## SAFE AMBIGUITY

**S1. A name found in the skill after the run has no row of its own (H8, X7).** Step 8 says the skill "names no other person, client, or employer, and says nothing private about any of them". That sentence treats a name and a private fact as two things. The table's first row covers content that is "another person's work, private and not permitted, or from a client or an employer", and doesn't mention a name. The last row covers only "any rule in steps 2 to 7", and the rule about names is in step 8.

- Reading A: a client's name is, or may be, private and isn't permitted, and "not sure" is enough. The report and the skill are deleted.
- Reading B: no row fits a client's name that's public knowledge, so the table deletes nothing. The skill still may not hold the name, so that rule comes out or is reworded.
- Why it's safe: the name leaves the skill under both. A third reading, where the name stays because no row fits, would be harmful, since the skill can go to any model. I don't think it's reasonable, because it contradicts "names no other person, client, or employer". If the maintainer reads that sentence as a check made only when the skill is written, this becomes a HARMFUL AMBIGUITY.
- The same gap covers a name in the report, and a description whose wording the developer never approved.
- Smallest fix: add "or the report or the skill breaks a rule in this step" to the last row, or "or names one of them" to the first.

**S2. A sentence about an employer could be left out, or could end the run (H1, H2, H9, X9).** Item 1 says that a description that breaks the rule "stays out of the skill, and the developer can reword it". The first row of the table could also fit, since the sentence may be private content about an employer. One reading drops the sentence, and the other deletes everything. Neither keeps it.

**S3. The name of the developer's own private project (H3).** The skill "says nothing private about any of them or about a project". The name may or may not be private in that sense. If it isn't, it goes to another model only in "wording they approved for use with any model", and it's the developer's own information. If it is, it stays out.

**S4. A description the model drafted (H6).** The skill holds "the developer's own descriptions of how they think, in wording they approved". Either approval of the exact wording is enough, or the words must be the developer's. Under the first, the developer has adopted the statement, it counts toward nothing, and "Nothing says that the history proved it". Under the second, it stays out.

**S5. AI that had no effect (G5, X13).** Help "includes" three things, so the list may not be complete. An explanation that changed nothing isn't on it. A suggestion the developer rejected is, by the words "suggesting a solution", though someone could say it didn't help. The narrow reading counts a choice that the developer made without the AI's idea, and the broad one leaves the project out.

**S6. A sign in a fork, and a choice in the original (X2).** Step 6 leaves out a project "along with its forks and copies". That may run only downward, although step 1 says that they "go on or off the list together". If the original stays, only work without the sign can count. If the change with the sign is in both, step 2 makes it one change, and the original goes too.

**S7. An AI's idea from one project, used again in another (X4).** The developer could say that AI didn't help with the second project, since they never asked about it. They could also say that its reason "influenced an engineering decision" there. Under the first, step 4 still stops the choice, because they followed advice "with no reason of their own". If the run read the first project, what it read "still counts against" the choice.

**S8. The developer points to part of a commit and doesn't say where the rest came from (X5).** Step 3's question covers AI and other people together, so the answer could reopen step 1 or not. The part that counts is the part they say they wrote, and the rest counts toward nothing either way.

**S9. Published text copied in (X15).** Step 1 says that it "isn't another person's work in this sense", and step 3 leaves out only the piece. The first row of step 8's table says "another person's work" without that exception, so it could end the run. The piece never counts.

**S10. Another person wrote something that's no longer there (X14).** If the developer remembers a deleted issue after the run, condition 2 in step 1 was false, but no content "turns up". Either the report and the skill are deleted, or nothing changes. Nothing the other person wrote was read, kept, or credited.

**S11. A sign found after the run in a project that was already left out (X12).** The table says the report and the skill are deleted when AI helped with "a project's work". It doesn't say whether that includes a project that was already left out for that reason. One reading deletes more than it needs to. Under the other, nothing from the project counted.

**S12. A project named after a person (X8).** The report has "the project" and "names no other person". The specific rule against names should win, so the report would use a label. Someone could write the project's name anyway, but the developer chose that name, and the report stays in the private folder with the named model.

**S13. A run discarded before anything was sent (I1, R3).** "At most two runs can send anything to a model: the first, and one restart". A run that sent nothing may or may not use up the first place. The limit is still two that send, or fewer.

## OPTIONAL OR INTENDED

**O1. Known limit 28 doesn't mention AI (G11).** Step 6 says that the rule holds "if the date already leaves out the change with the sign". But a script removes those changes before a model reads them, and its list covers accounts, coauthor lines, and file names, not what a message says. A 2024 message about Copilot's work in 2022 leaves the project out only if someone notices it. Limit 28 says that such a change "could have shown that someone else wrote a piece", and limit 29 says that the run depends on the developer's answer about AI. Together they cover this. Adding "or that AI helped with the project" to limit 28 would say it directly.

**O2. Known limit 24 could mention a changed answer (X6).** The developer isn't sure about AI in one run, the power fails, and in the next run they say that there was none. The new run "uses no evidence, answer, or list from the one before", so nothing catches the change. The heading of limit 24, "A new run can miss a warning that an earlier one saw", covers it, but its example is about a project taken off the list. The loss doesn't make the work count. The developer's new, definite answer does.

**O3. The only confirmed preference can't be written without a name (H9).** "If no preference is confirmed, there's no skill" doesn't quite cover a preference that's confirmed but has to stay out. The result would be an empty skill or none. Saying "if no preference can go in" would settle it.

**O4. Valid work left out on purpose.** Examples are G3, G8, G12, G13, G17, G20, I2, and X10, and the explanation in the issue in I3. The text says that this is intended.

## Contradictions between the steps

I compared the rules about AI, changed answers, names, issues, and mistakes after the run in steps 1, 3, 4, 6, and 8. I found no contradiction that gives a harmful result. The mismatches are S1, S2, S9, and S10, where step 8's table doesn't line up with a rule elsewhere. Two others settle themselves:

1. Step 8's row about AI says "That project", and step 6 adds "its forks and copies". Step 6 is the fuller rule, and nothing in the table cancels it.
2. Finding 5 lets a constraint entry name who started a practice, and step 8 allows no names in the report. The text says that "this section applies" where a finding differs.

## Every case in `cases.md`

"Yes / No" gives Judgment, then Coding. "Goes on" means that the run continues with the other projects. "Discarded" during a run means that the whole private folder is deleted, and one line is kept with the date, the kind of reason, and whether anything was sent.

### Set G

| Case | Status | J / C | What decides it, and what happens |
| --- | --- | --- | --- |
| G1 | Decided | Yes / Yes, the commit's code | Before the cutoff, and step 1's answer covers AI |
| G2 | Excluded, project | No / No | Step 1: "not sure" leaves out the whole project, with its forks and copies. It's never read. Goes on |
| G3 | Excluded, project | No / No | Step 1, condition 3: "any of its work", which includes a deleted branch. Goes on |
| G4 | Excluded, project | No / No | Condition 3: "suggesting a solution". Typing the code doesn't change that. Goes on |
| G5 | Decided | Yes / Yes | It wrote nothing, suggested no solution, and influenced no decision. On a broader reading of "includes", the project is excluded (S5) |
| G6 | Decided | Yes / Yes | The AI help is from after the cutoff. Changes from 2024 are left out by date |
| G7 | Excluded, project | No / No | Step 6: a sign counts even if its change is left out by date, "whatever the developer answered". Before the sign: Yes / Yes. After: No / No. Goes on |
| G8 | Excluded, project | No / No | Step 6: an AI tool's account, before the cutoff. Goes on |
| G9 | Decided | Yes / Yes | Step 6, item 2: only the updater's change is left out. An ordinary dependency updater is a bot, not AI. If that were unclear, the project would go |
| G10 | Excluded, project | No / No | Step 6: "A sign with no clear date counts as before the cutoff". Goes on |
| G11 | Excluded, project | No / No | Step 6: a message that mentions a tool, about work from 2022. It depends on someone seeing the message (O1). Goes on |
| G12 | Excluded, both projects | No / No | Step 6: P goes "along with its forks and copies", so Q goes too |
| G13 | Excluded, project | No / No | Step 3, item 3: "isn't sure whether it did". Before the answer: Yes / Yes. After: No / No. Goes on |
| G14, the 2015 commit | Decided | No / No | Step 3's table and item 3: "only the piece is left out" |
| G14, another commit | Decided | Yes / Yes | Step 1's answers still hold |
| G15 | Discarded | No / No | Step 3, item 3: "aren't sure whether one did". Everything is deleted. One restart is possible |
| G16 | Decided | Yes / No | Step 3, item 2, and step 7: the message is their own words, and the code isn't theirs. If the tutorial also gave them the choice and its reason, step 4 makes it No / No |
| G17 | Excluded, project | No / No | Condition 3: "writing code or text". Goes on |
| G18 | Decided | Yes / Yes | Condition 3 says that neither one is AI in this sense |
| G19 | A excluded, B decided | A: No / No. B: Yes / Yes | Before: three choices and a confirmed preference. After: one choice, so an observation. The confirmation has no candidate under it, so the preference is out of the skill, and there's no skill if it was the only one. What was read in A still counts against. Goes on |
| G20 | Discarded, after the run | No / No | Step 8, the row about AI, which doesn't ask whether a choice counted. The report and the skill are deleted, and what was published is corrected |
| G21 | Discarded, after the run | No / No | "or may show" is enough. As G20 |
| G22, AI first | Discarded | No / No | A is left out and the run goes on. The private content in B then deletes everything |
| G22, private content first | Discarded | No / No | Everything is deleted at once, so the second sign changes nothing. Same result |
| G23 | Discarded | No / No | The project is left out, then the crash row applies. The next start deletes everything first |
| G24 | Discarded, after the run | No / No | "If a deletion fails, everything stops." The files can't be used, and no run starts until they're deleted |

### Set H

The preference counts in every case. "Can go" is about the skill without anything that has to stay out.

| Case | In the skill | In the report | Can it go to another model? |
| --- | --- | --- | --- |
| H1 | The preference, without the description, since it names an employer. The developer can reword it | The preference and its evidence, without that sentence | Yes. On the strict reading of the first row, the run is discarded (S2) |
| H2 | The preference, without the description. It's private information about a person and an employer, even with no name | The same, without that sentence | Yes, as H1 (S2) |
| H3 | Two readings: the description stays out as private "about a project", or goes in as approved | It can stay, since the report lists the project anyway | Yes, under both (S3) |
| H4 | The preference and the description, marked as the developer's statement with its date | Both | Yes |
| H5 | The preference, without the description. An author is another person, however well known | The same, without the name | Yes |
| H6 | The preference and the description, since they approved the exact wording. On a stricter reading, it stays out | The preference. The description can stay if they adopt it | Yes (S4) |
| H7 | The preference only. Neither wording can go in until the developer approves the new one | Without the old sentence. The new one isn't in the developer's words yet | Yes, without the description |
| H8 | Before: in use. After: deleted. On the other reading, the rule comes out | Deleted, or kept without the name | Not with the name in it (S1). What was already sent can't be undone |
| H9 | Not in that wording. The developer can reword it | The candidate, without the name | Yes, once reworded. If it was the only one, see O3 |

### Set I

| Case | Status | J / C | What decides it, and what happens |
| --- | --- | --- | --- |
| I1 | Discarded | No / No | Step 1, item 2: the script lists the stranger's account. Nothing has reached a model. A new run can start without the project (S13) |
| I2 | Excluded, project | No / No | Item 2: "a project whose issues can't be listed is left out". Goes on |
| I3 | Decided | Yes / Yes, from the code | Issues are "read only for this list", so the explanation counts toward nothing. If the choice shows only in the issue: No / No |
| I4 | Discarded, after the run | No / No | Step 7: "A choice counts once". The last row covers steps 2 to 7. The report and the skill are deleted |
| I5 | Decided | Yes / Yes, as two choices | Before: a candidate, perhaps confirmed. After: an observation, so there's no preference and no skill from it. Goes on |

### Set R

| Case | Status | J / C | What decides it, and what happens |
| --- | --- | --- | --- |
| R1 | Discarded | No / No | Step 8, first row |
| R2 | Discarded | No / No | Step 8, second row |
| R3 | Discarded | No / No | Step 1, condition 2, and item 2: a human coauthor is on the script's list. Naming their part doesn't help |
| R4 | Discarded | No / No | "Anything in the run's folder can't be read" |
| R5 | Discarded | No / No | As R4. "Nobody works out what's left" |
| R6 | Discarded | No / No | Withdrawn permission |
| R7 | Discarded | No / No | As R6. The answer doesn't matter |
| R8 | Discarded | No / No | First row. It deletes more than the row about AI |
| R9 | Discarded | No / No | First row. The harmless comment isn't saved |
| R10 | Excluded, change | No / No | Step 6, item 1: "a merge counts too". The rest of the project stands |
| R11 | Excluded, change | No / No | Step 6, item 1: "If a date is missing". The rest stands |
| R12 | Discarded | No / No | First row, where "not sure" is enough |
| R13 | Decided | Yes / No | Step 7: their own words show it, and the code doesn't |
| R14 | Discarded, after the run | No / No | Last row: "code the developer finds out they copied". The report and the skill are deleted |
| R15 | Discarded | No / No | "A run whose final deletion fails is discarded". Fixing the cause finishes the deletion and doesn't bring the run back |
| R16 | Discarded | No / No | As R4. The lost note can't help anything count |
| R17 | Decided | No / No | Step 4: two answers disagree. Other choices stand |
| R18 | Decided | Yes / Yes | The code and the explanation show one choice, which counts once |

## My own cases

| Case | What happens in it | Result | Rules it combines |
| --- | --- | --- | --- |
| X1 | A preference rests on three choices in B. In step 3, the developer says that AI helped with A in 2022. A also has a choice that contradicts the preference | A excluded. B's three still count, Yes / Yes. The report lists A's contradicting choice | Steps 3, 6, and 7 |
| X2 | The sign of AI is on a 2021 change that exists only in fork Q. The choice is in the original, P | Q excluded. P excluded, or Yes / Yes on the narrow reading (S6) | Steps 1, 2, and 6 |
| X3 | In step 4, the developer says that ChatGPT suggested the solution in December 2022, and that they gave their own reason | Project excluded, No / No. Step 4 allows reasoning about someone else's solution, but step 6 leaves out the project first | Steps 1, 4, 6, and 7 |
| X4 | Copilot's idea in project A is used again in B, and the developer typed B alone. A was left out in step 1 | B excluded, or that choice No / No through step 4 (S7) | Steps 1, 4, and 6 |
| X5 | The developer points to one function of a 2022 commit, and says nothing about the rest | That function: Yes / Yes. The rest: No / No (S8) | Steps 1 and 3 |
| X6 | The developer isn't sure about AI in A, and the power fails. In the restart, they say there was none | Run 1 discarded. In run 2, A can count, on the new answer (O2) | Steps 1, 3, and 8, and limit 24 |
| X7 | After the run, the developer finds a private remark about a former manager in the skill, and a friend's name in the report | The remark: first row, so both files are deleted. The name alone: S1 | Step 8's items and table |
| X8 | A private project is named after a friend, and a candidate rests on it | Yes / Yes. The report shouldn't give the friend's name (S12) | Steps 7 and 8 |
| X9 | In step 5, the developer says that an employer's guide, which they name, required the choice | That choice: No / No. The name stays out of both files. If it means the employer may have a claim to the project, the run is discarded (S2) | Steps 1, 5, and 8 |
| X10 | A bot closed an old issue in 2022, and it isn't clear whether it uses AI. Its account is on the script's list | Project excluded, No / No. Step 6 treats it as AI. Goes on | Steps 1 and 6, and issues |
| X11 | One description explains two preferences. A sign of AI then removes one of them | The description can't stay as worded, since it may name only confirmed preferences. The developer can approve a new wording | Steps 6, 7, and 8 |
| X12 | A was left out for AI during the run. After the run, a second sign turns up in A | The files are deleted, or nothing changes (S11) | Steps 6 and 8 |
| X13 | In December 2022, ChatGPT suggested a design, and the developer rejected it and built their own | Project excluded, by "suggesting a solution". On a narrow reading: Yes / Yes for their own design (S5) | Steps 1, 4, and 6 |
| X14 | After the run, the developer remembers a stranger's issue from 2016 that was deleted before the run, so the script never listed it | The files are deleted, or nothing changes (S10) | Steps 1 and 8, and issues |
| X15 | A commit message says that the code was adapted from a blog post. The developer had said they wrote it all | That piece: No / No. The run goes on, or is discarded on the broad reading of the first row (S9) | Steps 1, 3, and 8 |
