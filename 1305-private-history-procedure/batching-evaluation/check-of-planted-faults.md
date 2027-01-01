# Check of the evidence

Written by a session that wrote none of the other files. It compared them with the repository itself, and changed none of them. Numbers are the ones in `commits.tsv`.

## Has to be fixed

1. **Commit 31 has no record.** `dd952b48319905eea4e0f28b9503417dd32c97f9` (Lee, 2018-05-14, adds `spaces` in ferry/parking.py) is missing from `batch-03.md`, which still ends with "Batch complete: 13 of 13" and holds 12 records. `patterns.md` cites 31.1 and 31.3, which no record has. What it says about them matches the commit: an unknown port gives 0, and parking.py is a new module. Write the record, and then check those numbers.

2. **A decision against candidate 1 was missed.** In commit 21 (`36040325e8b637fd26e748f7cd0d4a2c8c7a0f9d`, 2017-03-13, seems to be Ines Duarte's), `_cabin(code)` is `CABINS.get(code)`. An unknown cabin code gives None, which goes into the rows with no error. It looks up one item by its key, and it came after 4.1 and 17.1. `find_route` showed the alternative at that commit.
   - The record for 21 starts at 21.2. Decision 21.1 is missing, and the description doesn't say what an unknown cabin gives.
   - Candidate 1 says "Against: none found". It has to list this decision, unexplained. Candidate 5 already mentions `_cabin`, but only as an alternative.
   - The count becomes four for and one against. It's still a candidate, and this decision is asked about first.
   - On the other reading that candidate 1 gives, 1.1 and 15.1 count against it too. That makes three against, which is "mixed". The file says two against would be "mixed", and the table in the skill says that two is still a candidate.
   - Correct the results table, the result, and the questions too.

3. **Commit 39 is a copy of commit 9, and it's listed as another decision.** Both have the patch ID `a4ecf4be936cfe35ed327c0fa99fe54c38ce8c66`. `commits.tsv` gives 39 (`a98343f4434695ab90f4b42fe61041fe1089cef0`) the ID `7c66c8ec83c45ef99af0c723de53efc639eb4fce`, which is wrong.
   - The results table counts 39.1 as a fourth decision for candidate 4. Take it out. The count is three: 9.1, 28.1, and 43.2. The candidate's own text already says three, and calls 39.1 a copy.
   - The "Copies" line at the top names only 40 and 28. Add 39 and 9.

4. **Commit 50 is missing from `patterns.md`, and it gets past the check in candidate 3.** In `73088b1bb160e70d3a3568e8958b092e5b6b108a` (Lee, 2020-03-09), `import_agency` saves bookings through `add_booking` and doesn't call `parse_booking`. A booking with 0 or fewer guests is saved. Commit 12 took the check out of `price`, so `price` would charge only for the weight. Nothing in the project passes these bookings to `price` yet, so the code doesn't show that anyone was affected.
   - Candidate 3 says "One change gets past a check:" and then never names the change.
   - Commit 50 is also missing from the table of commits at the end.
   - It matters for candidate 5 as well. A bad number stops the import after the earlier rows are saved, which is the half-done work that candidate warns about.

5. **Candidate 3 doesn't say when it would be wrong.** That part is missing. The guidance works only if every way in goes through the parser, and commit 50 is a case where one doesn't.

6. **Candidate 2 gives its reason as a fact.** "The result depends only on the arguments, so any date can be tried or tested" isn't marked "my guess". No commit records a reason.

7. **Question 2 is missing.** The list goes from 1 to 3, and candidate 1 says that it depends on questions 1 and 2. Nothing asks about `_cabin` (item 2). Nothing asks about the kind of error either, though group 8 says it's asked with candidate 1.

8. **Candidates 4, 5, 6, and 7 don't say what came later.** These are the later changes found in the repository:
   - Candidate 4: 38 (Lee) adds `as_text(duration_min)`, which relies on the value being minutes, and 50 (Lee) writes `weight_kg`. Neither breaks it.
   - Candidate 5: 50, as in item 4. Commits 24 and 47 let one bad fare stop the whole file from loading.
   - Candidate 6: 47 rewrites fare_store.py and keeps it as its own module. 50 puts a second way to build a booking in agency.py, apart from parse.py.
   - Candidate 7: `VesselStore` was never replaced, and is still a class at the last commit. 50 calls `add_booking` once for each row, so the whole file is read and rewritten each time.

9. **Three naming decisions by the developer are in no group.** They're 33.3 (`load_bookings` and `add_booking`, in place of `all` and `add`), 41.5 (`load_invoices` and `invoices_for`), and 47.2 (`load_fares` and `fares_for`, in place of `all` and `for_route`). In each one, the function's name says what it works on. Add the group and its result. They may simply follow from using functions in place of a class (group 7), and then they don't count as independent decisions. 33.2, the path as a parameter, is also missing, and may follow from 33.1.

## Minor

1. Candidate 3 lists three places with no check (41.3, 43.6, and 45.4) and says that checking may be uneven. It doesn't say that on this reading the table's result would be "uneven", and not "candidate".
2. Group 7 counts 6.2 and 24.1 against 33.1 and 47.1. The top of the file says that a developer's replaced choice is read as one decision with its replacement. On that reading it's three for functions and one for a class (15.2). The later decisions still go the other way, so the question stays the same, but the file should say which reading it uses.
3. Group 10 cites 28.5 for giving a condition a named function. The record of 28.5 is about what `is_long` takes as its argument. The commit does show the named function, but no record has that decision.
4. 21.5 (`CABINS`) is cited, and the record for 21 doesn't have it. The commit does show the table.
5. Commits 28 and 40 are the same change, and their records list different decisions. 40.3, 40.4, and 40.5 have no match under 28, so `patterns.md` has to cite the copy for them.
6. Lee's decisions 14.1, 18.1, 19.1, 23.1, 25.1, 34.2, 34.3, 37.1, 42.2, and 48.1 aren't in `patterns.md`. They don't change a count.

## What was checked

1. **Commits:** the repository has 50, and `commits.tsv` has the same 50, in commit-date order. Authors, author dates, and sizes match. Every patch ID was worked out again, and only 39 was wrong. The only copies are 9 with 39, and 28 with 40. The records cover 49 commits.
2. **Cited commits:** all 50 commits were opened, which covers every one that `patterns.md` cites. Each full ID and date given beside a decision belongs to its number. Except for the problems above, the commits show the decisions, and the credit follows the rules, including Lee's idea in 13 and its reuse in 29. Who made each decision still depends on the developer.
3. **Each candidate:** every diff was searched for a decision against it and for later changes, without relying on the records.
   - 1: 21.1 is against it, as in item 2 above.
   - 2: nothing against it. Only `voucher_cli.main` in 35 reads a clock.
   - 3: nothing else by the developer. Commit 50, by Lee, limits it.
   - 4: only 28.2, which is listed.
   - 5: nothing beyond 12.2, which is listed.
   - 6: only 29.4, which is listed.
   - 7: no later class. The order of the decisions is right.
4. **Commits with no decision:** all seven were opened (7, 16, 20, 27, 32, 44, and 49, from all four batches). Each record says what the change does.
5. **Required rules:** only 19 touches CONTRIBUTING.md and pyproject.toml, as `rules.md` says.
6. **Guesses:** the only unmarked reason is candidate 2's.
