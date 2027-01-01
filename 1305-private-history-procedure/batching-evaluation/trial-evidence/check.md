# Check of patterns.md

Written by a session that wrote none of the other files. Numbers are the ones in `commits.tsv` and the batch files. Anything that explains why the developer did something is marked "my guess".

## Has to be fixed

1. **Group 6 (a new job gets its own module) doesn't say that one reading makes it "mixed".** `patterns.md` lists 22 and 36 as related, and only says that the subject might be what makes a module. At both commits `ferry/parse.py` already held the form's parser (12.6). The developer put `parse_fare` in `ferry/fares.py` (22, `0f9b68e92a7f70bdb9b63ca65b393be251f317f8`) and `parse_manifest` in `ferry/manifest.py` (36, `20079848e10e618db38c95d7cb1589107484e3d3`), beside the calculations. Counted as decisions the other way, they make three against with 29.4, and the table then gives "mixed". The file promises the other reading wherever it changes a result.
   - Neither place has a decision number in `batch-02.md` or `batch-03.md`. Both are missed decisions.
   - "Nothing beside them was a likely home" isn't shown, and isn't marked as a guess. For example, `ferry/routes.py` already named the ports when 30 made `ferry/ports.py`, and `ferry/manifest.py` already held people when 45 made `ferry/passengers.py`.
   - Fix: give both readings and their results, add the two decisions, and ask about them in question 7.

2. **A group is missing: the same file reading is written again and not shared.** 15.3 is in group 17, "with nothing like them elsewhere". That's wrong:
   - 15 (`02f281275a7962cf62035d6f7c7926646a9c6d66`) repeats `__init__` and `all` from `BookingStore`.
   - 24 (`69c8031e574372fc60848549c843a6d90c112c0c`) repeats `__init__` a third time.
   - 41 (`f1b1ac0f79690c0c02b7ea3d55ce7ac6c08a0846`): `load_invoices` has the same body as `load_bookings`, which was there since 33. Its record doesn't mention this.
   - 35 (`58a78f27132f4f4b0d097594497b49d43f9f7b2f`) opens and loads JSON again inside `main`.

   It belongs under "how much complexity or abstraction is worth it". No shared helper appears in the history, so the alternative may not be shown, and the group may end as "not proposed". It still has to be named, with its decisions and the reason.

3. **Group 12 (tables in the code) is left out for a reason that the records contradict.** It says the history shows no other way that the developer turned down. Records 28.4 and 30.3 each name one: a file read by a store class, as in `ferry/vessels.py`. Those classes were in the project at both commits, and also at 21 (21.5). Group 12 itself lists 15 and 22.3 as "the other way".
   - On that reading there are at least three for (21.5, 28.4, 30.3) and up to two against, which is a candidate in the table.
   - The other reading is that a few fixed values and a growing list of records are different problems. Then it isn't a candidate.
   - Fix: give both readings and say which one decides the result, or correct the reason.

4. **The questions leave out decisions that a result depends on.** Step 4, item 7 of the skill asks for every decision for or against a pattern, and every one with more than one reading. A decision that isn't asked about stays Unknown. They can join the existing groups of lines:
   - Question 1: 1.1 and 15.1. Group 1 says that counting them makes the result "mixed".
   - Question 4: 12.2 (the other reading goes against group 5), and the places with no check, 41.3, 43.6, and 45.4.
   - Question 9: 24.1 and 26.1 with 35.5 on one side, and 15.4 and 24.5 on the other. It names only 21.3, 36.5, 41.4, and 47.

## Minor

1. **Group 7 doesn't follow the file's own counting rule.** The top of the file says that a choice the developer replaced in the same place is one decision, with the removed code as its alternative. Group 7 counts 6.2 and 24.1 although 33.1 and 47.1 replaced them. By that rule it's three for functions and one (15.2) for a class. Either way the developer is asked which one applies now, so say why this group is counted differently.
2. **29.2 may follow Lee's form.** Group 12 says 29 reuses Lee's table idea. `PETS[ticket]` also repeats `LUGGAGE_KG[ticket]` (13.3), whose owner is in doubt. Group 8 uses 29.2 as one of exactly three places without a named error. 21.1 is a fourth such place, so "uneven" probably stands, but the file should say so. 29.4, the only decision against group 6, has the same doubt.
3. **24.1 stands for two choices:** the class (groups 7 and 9) and the separate module (groups 6 and 9). Questions 7 and 8 both use the number. Split it, so that one answer can't settle both.
4. **Some numbers point at a record about something else.** 15.4 and 24.5 are recorded as when to read the file, and group 9 uses them for who opens it. 28.5 is recorded as what `is_long` takes, and group 10 uses it for giving a condition a name. The commits do show what the groups say.
5. **Group 10 counts two decisions with no alternative shown,** 26.3 and 28.5. The file says that only 11.2 has one. It isn't proposed, so the result doesn't change.
6. **Group 3 doesn't say that nothing calls `parse_booking` or `parse_manifest`** in any commit. So commit 50 is the only code that brings bookings in from outside, and it doesn't go through the check. Group 3 also doesn't give the result of its second reading, that checking is uneven, as groups 1 and 4 do.
7. **The message of 13 doesn't match its change.** It says "Move", and the commit only adds a file. No earlier commit has luggage limits. The record says so. Group 12 and question 6 don't, and the developer needs it to answer.
8. **The dates of 39 and 40 are author dates.** They were committed on 2019-04-01 and 2019-04-02, which is why they come after 38. The last table doesn't say so.

## What was checked

1. **Commits:** the repository has 50, and `commits.tsv` has the same 50 in commit date order. Author, author date, size, and patch ID match for all of them. None is a merge, and the clone is neither shallow nor partial. Each commit has one record with the right ID, and all four batches are complete (13, 13, 13, 11). Every decision number in the records is in `patterns.md`, and the other way round.
2. **Cited commits:** all 50 were opened. Every full ID, date, and author in `patterns.md` is right. The code shows each decision behind the six candidates and group 7, apart from the points above.
3. **Credit:** the developer's and Lee's commits are kept apart. 13.1 and 29.1 are rightly left out as Lee's idea. No message by the developer gives a reason or names an agent.
4. **Copies:** only 9 with 39, and 28 with 40, share a patch ID. Each pair is counted once.
5. **Decisions against each candidate, searched in every diff:**
   - 1: only 21.1, besides 1.1 and 15.1, which were replaced.
   - 2: none. `date.today()` in 35 is the only clock.
   - 3: none that still stands.
   - 4: only 28.2, besides 8.4, which was replaced, and the amounts of money, which the file covers.
   - 5: none, besides 12.2, which the file covers.
   - 6: see item 1 under "Has to be fixed".
6. **Later changes:** commit 50 gets past the guest check, as the file says. No other later change breaks a candidate. Commits 31 and 46 limit candidate 1, and the file covers both.
7. **Commits with no decision:** all seven were opened, 7, 16, 20, 27, 32, 44, and 49. Each record says what the commit does. 20 changes only quotes.
8. **Guesses:** every reason is marked "my guess". The one unmarked guess found is in item 1 under "Has to be fixed".
