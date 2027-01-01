# Patterns across the whole history

Written in the consolidation session, and corrected after the independent check in `check.md`. The developer hasn't answered about any decision yet. The counts cover all 50 commits together.

**How to read this file**

- A decision number such as 12.1 is the one in the batch files. The part before the dot is the commit's number in `commits.tsv`.
- **Numbers added after the check, which aren't in the batch files:** 22.5 and 36.7 (where a parser was put), 24.6 (the separate module, split from the class in 24.1), and 24.7, 35.7, and 41.6 (file reading written again).
- A few records name another side of the same code. 15.4 and 24.5 are recorded as when a file is read, and group 9 uses them for who opens it. 28.5 is recorded as what `is_long` takes, and group 10 uses it for giving a condition a name. The commits show both.
- "Seems to be" someone's means that only the commit's author shows it. **Every count below depends on the developer saying that the decision was theirs and that nothing required it.** Until then, each one is Unknown.
- Period: the developer says they never used AI on this repository, and nothing in the history shows otherwise. Every decision of theirs is pre-AI, so no candidate needs a note about an agent.
- No commit by the developer records a reason. Every reason here is marked "my guess".
- Copies: commit 39 has the same patch ID as commit 9, and commit 40 the same as commit 28. Each pair is one decision, counted once, under 9 and 28. They're on a side line that left the main one at commit 8. Their dates here are author dates. They were committed on 2019-04-01 and 2019-04-02, which is why they come after 38.
- **When the developer replaced their own earlier choice in the same place, I read it as one decision, with the removed code as its alternative.** The other reading, two decisions on opposite sides, is given wherever it would change a result.
- The black and flake8 rules began at commit 19. They require layout and snake_case only, and required none of the decisions counted here.

## Results at a glance

| Group | For | Against | Result from the table |
| --- | --- | --- | --- |
| 1. A lookup that finds nothing raises an error | 4.1, 17.1, 30.1, 45.1 | 21.1 | Candidate. Mixed if the replaced 1.1 and 15.1 count too |
| 2. The caller passes the date or time in | 11.1, 26.1, 43.1 | none | Candidate |
| 3. Input is checked once, where it's read | 12.1, 22.1, 36.1 | none | Candidate, with a later change that gets past a check. Uneven if the places with no check count |
| 4. The unit is in the name | 9.1, 28.1, 43.2 (13.2 in doubt) | 28.2 | Candidate. Uneven if money counts |
| 5. A bad value raises ValueError and stops | 8.1, 22.2, 36.2 | none | Candidate |
| 6. A new job gets its own module | 2.1, 11.3, 12.6, 24.6, 35.4 | 29.4, and 22.5 and 36.7 on one reading | Candidate or mixed, by the reading. The weakest one |
| 7. Plain functions, and not a class, for a data file | 33.1, 41.1, 47.1 | 15.2, and the replaced 6.2 and 24.1 | May have changed. Ask which applies now |
| 8. The error raised has a name of its own | 4.2, 17.2, 30.2, 45.5 | missing in 8.2, 21.1, 28.3, and 29.2 | Uneven, not proposed |
| 9. Calculations take data, and don't read files | 21.3, 24.6, 26.1 with 35.5, 36.5 | 15.4, 24.5, 41.4 | Mixed, not proposed |
| 10. A condition gets a named function | 11.2, 26.3, 28.5 | missing in 12.1, 22.1, 36.1, 43.3 | Uneven, not proposed |
| 12. Fixed values are kept in a table in the code | 21.5, 28.4, 30.3 | 15.2 and 22.3 on one reading | Not proposed, unless the developer weighed a file |
| 18. File reading is written again, and not shared | 15.3, 24.7, 35.7, 41.6 | none | Not proposed, since nothing shows it was a choice |
| 11 and 13 to 17 | | | Not proposed. See "Groups that aren't proposed" |

Six candidates and one possible change are shown. That's under 15, so nothing was deferred for room.

# Candidates

## 1. A lookup for one thing raises an error when it isn't there

**Where it applies:** code that looks up one item by its key or name. The caller gets an error, and not None or an empty value.

**What the history shows, for:**

- 4.1 (`664e0f571b4710c175e63b4dc6b2adca43fa74e1`, 2016-02-22, seems to be Ines Duarte's). `find_route` raises `UnknownRoute`. Alternative: the removed `return ROUTES.get(code)`, which gave None.
- 17.1 (`d4dc7b151d4588a14af5ae6f108f3c562cf57047`, 2016-11-14, seems to be Ines Duarte's). `VesselStore.find` raises `UnknownVessel`. Alternative: the removed `return {}`.
- 30.1 (`140854c34cfb7de04b4200c5f66c109b8cab3de2`, 2018-04-09, seems to be Ines Duarte's). `port_code` raises `UnknownPort`. Alternative: `.get`, as in `_cabin`, or a plain `PORTS[name]`, as `pet_limit` does with its table.
- 45.1 (`98a008f2fe069aa714b0315bf82db8a8ba8f4325`, 2019-09-09, seems to be Ines Duarte's). `passenger` raises `UnknownPassenger`. Alternative: a default, as in `spaces`, None, as in `_cabin`, or a plain KeyError, as in `arrival`.

**Against, by the developer:**

- 21.1 (`36040325e8b637fd26e748f7cd0d4a2c8c7a0f9d`, 2017-03-13, seems to be Ines Duarte's). The helper `_cabin` in the weekly report returns `CABINS.get(code)`, so an unknown cabin gives None. It was written after 4.1 and 17.1 and never changed. The None goes into the `cabins` list of a row, and `as_text` doesn't print that list. The commit's message, "weekly report", doesn't mention it. Unexplained so far.

**Related, and not counted:**

- 1.1 (`f6792972e53a9a58475248b31c58f98b704876de`, 2016-01-11, seems to be Ines Duarte's) and 15.1 (`02f281275a7962cf62035d6f7c7926646a9c6d66`, 2016-10-03, seems to be Ines Duarte's). They returned None and `{}`, and 4.1 and 17.1 replaced them in the same functions. I read each pair as one decision. **The other reading counts them against the pattern. That makes three against, with 21.1, and the result would be "mixed".** 15.1 also came after 4.1, so the developer went back to an empty value once.
- 8.2 (`0ff6392efdffccbbdfff7f42d2a5a2a691c6a02c`, 2016-05-02, seems to be Ines Duarte's), 28.3 (`d72fe9c339bcc0b99dd9b913f5339ea9f7e3076e`, 2018-02-12, seems to be Ines Duarte's), and 29.2 (`236f6140a4a0ffd9cf358d0c40409a22dce77f35`, 2018-03-05, seems to be Ines Duarte's). A plain `TABLE[key]` raises Python's KeyError. The caller still gets an error and never an empty value, so they don't go against this. They may only be the shortest way to write it. They matter in group 8.
- 13.3 (`8ed1909d682a9fe3f217f7ed788091c0cb9b0a9c`, 2016-08-01, unclear whether Lee's or Ines Duarte's). Also a plain KeyError, in a commit that credits Lee.
- 24.3 (`69c8031e574372fc60848549c843a6d90c112c0c`, 2017-06-05, seems to be Ines Duarte's) and 41.2 (`f1b1ac0f79690c0c02b7ea3d55ce7ac6c08a0846`, 2019-05-06, seems to be Ines Duarte's). `for_route` and `invoices_for` return an empty list. They look for every match, so "none" is a normal answer, and that's a different problem. They also can't tell an unknown route from one with no fares. 47 keeps this.
- 12.2 (`db809d8b5e67ff98e5bb087fc284354503d3963b`, 2016-07-11, seems to be Ines Duarte's). A form with no weight counts as 0. That's a default for an optional field, and not a lookup.
- Other people's: 3.1 (`f6fc337e578f461e1c96720a42cf9915f47ab4d9`, 2016-02-08, seems to be Lee Okafor's), 10.2 (`817ae540ee4fb06ad9f733409e4fd2d98cd87594`, 2016-06-06, seems to be Lee Okafor's), 31.1 (`dd952b48319905eea4e0f28b9503417dd32c97f9`, 2018-05-14, seems to be Lee Okafor's), 42.3 (`8ff7cd2a6f49d13494260709d120639ad9665f3b`, 2019-06-10, seems to be Lee Okafor's), and 46.2 (`d13c9084a485161515d0270e48079b81af9a8df7`, 2019-10-14, seems to be Lee Okafor's). Lee uses a plain KeyError in four of them, and 0 for an unknown port in 31.1.

**What came later:**

- Commit 5 (Lee) calls `find_route` first in `main`, so an unknown code stops before `departures`. Nothing catches the error, so the user sees a traceback where commit 2 printed "None".
- Commit 31 (Lee) gives 0 spaces for a port nobody knows, and commit 46 (Lee) raises a plain KeyError for an unknown vessel. Neither uses `port_code` or `VesselStore.find`. They limit where the pattern holds in this project, and don't break the four decisions.
- Commit 20 changed only quotes. Nothing later changes `find_route`, `find`, `port_code`, or `passenger`.

**When it would be wrong:** the caller has to treat a missing item as a fault. Where "not there" is a normal answer, such as a port with no parking, an error would stop work that should go on. One unknown code in a long report would also stop the whole report.

**Reason (my guess):** an empty value travels on and causes a confusing problem far from its cause.

**Result:** four for and one against. Candidate. Depends on question 1.

## 2. The caller passes the current date or time in

**Where it applies:** rules and calculations that depend on today's date or the time now. They take it as an argument, and the command that a person starts reads the clock.

**What the history shows, for:**

- 11.1 (`74ac4003ca5766efe801eb02427731cbb4794694`, 2016-06-27, seems to be Ines Duarte's). `price` gained a `today` argument, which it hands to `is_high_season(today)`.
- 26.1 (`99b6f9aae588dab8f240eb12952128c019f44d3a`, 2017-09-04, seems to be Ines Duarte's). `is_expired` and `usable` take `today`.
- 43.1 (`4c2ff29d999cca6b728e694823fa0d12110cafb1`, 2019-07-08, seems to be Ines Duarte's). `refund` takes `now`.

**Alternative:** calling the clock inside the function. The history shows that call once, `date.today()` in commit 35, in the same project. It came after 11.1 and 26.1, so at those two commits no code shows the alternative. Python's standard library offered it at the time.

**Against:** none found. I looked in every record and every diff for code that reads a clock. `voucher_cli.main` is the only one.

**Related, and not counted:**

- 35.1 (`58a78f27132f4f4b0d097594497b49d43f9f7b2f`, 2018-11-12, seems to be Ines Duarte's). `main` reads `date.today()` and passes it to `usable`. This is the other half of 26.1: something has to read the clock, and `usable` already needed the date.
- 28, `arrival(departs_min, route)` (40.4 (`ec72635cf41225dd3cbcea59ed833f59d8ee4f79`, 2018-02-12, seems to be Ines Duarte's) in the copy's record). The departure is ordinary data about a trip, and not the current time.
- 10.1 (`817ae540ee4fb06ad9f733409e4fd2d98cd87594`, 2016-06-06, seems to be Lee Okafor's). Lee's `is_open` takes the hour.

**What came later:** commit 12 keeps `today` in `price`. Commit 35 uses 26.1 as it was meant. Nothing in the project calls `price` or `refund` yet.

**When it would be wrong:** every caller has to pass the right value. `date.today()` is the date on the machine, so in another time zone a voucher could expire a day early or late. `refund` needs `now` and `departs_at` to both have a time zone or both have none, or the subtraction fails. Code that has to measure time as it passes needs a clock, and one value isn't enough.

**Reason (my guess):** the result depends only on the arguments, so any date can be tried or tested.

**Result:** three for and none against. Candidate. Depends on question 5.

## 3. Input is checked once, where it's read, and trusted after that

**Where it applies:** values that come from a form, a file, or lines of text. The function that turns them into a record checks them, and the functions that use the record don't check again.

**What the history shows, for:**

- 12.1 (`db809d8b5e67ff98e5bb087fc284354503d3963b`, 2016-07-11, seems to be Ines Duarte's). The check for at least one guest is in `parse_booking`, and the same commit takes it out of `price`. Alternative: the removed check in `price`, or keeping both.
- 22.1 (`0f9b68e92a7f70bdb9b63ca65b393be251f317f8`, 2017-04-03, seems to be Ines Duarte's). `parse_fare` refuses an amount of zero or less, and `total` checks nothing. Alternative: a check in the calculation, as `price` had until commit 12.
- 36.1 (`20079848e10e618db38c95d7cb1589107484e3d3`, 2018-12-10, seems to be Ines Duarte's). `parse_manifest` refuses an empty name or a seat that isn't a number. `seats_taken` and `free_seats` don't check. Alternative: the same as for 22.1.

**Against:** none that still stands.

**Related, and not counted:**

- 8.1 (`0ff6392efdffccbbdfff7f42d2a5a2a691c6a02c`, 2016-05-02, seems to be Ines Duarte's). The check inside `price`, which 12.1 moved. I read it as the alternative to 12.1. Counted alone, it would be one decision against, and the pattern would still be a candidate.
- 24.2 (`69c8031e574372fc60848549c843a6d90c112c0c`, 2017-06-05, seems to be Ines Duarte's) and 47.3 (`8ff022a6a4853564eec6a4c2aba3751fb721e5e4`, 2019-11-11, seems to be Ines Duarte's). Each row of the fares file goes through `parse_fare` as it's loaded. They put 22.1 to use, so they aren't further decisions.
- 35.2 (`58a78f27132f4f4b0d097594497b49d43f9f7b2f`, 2018-11-12, seems to be Ines Duarte's). The voucher dates are converted right after loading. That's a conversion at the same point, with no check written.
- 41.3 (`f1b1ac0f79690c0c02b7ea3d55ce7ac6c08a0846`, 2019-05-06, seems to be Ines Duarte's), 43.6 (`4c2ff29d999cca6b728e694823fa0d12110cafb1`, 2019-07-08, seems to be Ines Duarte's), and 45.4 (`98a008f2fe069aa714b0315bf82db8a8ba8f4325`, 2019-09-09, seems to be Ines Duarte's). Invoices, refunds, and passengers aren't checked anywhere. 6 and 15 load JSON the same way. They don't show where the developer puts a check, since there's none. **The other reading is that these are similar places where a check is missing and nothing shows why. That's at least three, and the result would be "uneven".**
- 12.3 (`db809d8b5e67ff98e5bb087fc284354503d3963b`, 2016-07-11, seems to be Ines Duarte's) and 36.6 (`20079848e10e618db38c95d7cb1589107484e3d3`, 2018-12-10, seems to be Ines Duarte's). Some values pass the parsing unchecked: the route and a negative weight in `parse_booking`, and a repeated seat in `parse_manifest`.

**What came later. One change gets past a check:**

- **Commit 50 (Lee, 50.1 (`73088b1bb160e70d3a3568e8958b092e5b6b108a`, 2020-03-09, seems to be Lee Okafor's)) adds bookings another way.** `import_agency` builds the record itself and calls `add_booking`, and doesn't use `parse_booking`. An agency row with 0 or fewer guests is saved. `price` no longer checks since 12.1, so it would work out a price for that booking. `add_booking` has never checked.
- No commit calls `parse_booking` or `parse_manifest`. So `import_agency` is the only code in the history that brings bookings in from outside, and it doesn't go through the check.
- What the code can't show: why it was done this way, or whether it affected anyone. At the last commit, nothing calls `import_agency`, and nothing passes saved bookings to `price`.
- Commit 23 (Lee) adds `group_total`, which relies on `parse_fare` for the amount. It also takes any guest count, as `total` does.
- Commits 24 and 47 keep every fare from the file behind `parse_fare`.

**When it would be wrong:** it's safe only if every way in goes through the check. Commit 50 is a case where one doesn't. A file can also be edited by hand, and `load_bookings` trusts what it holds.

**Reason (my guess):** one place to look for the rule, and simpler calculations.

**Result:** three for and none against. Candidate. Depends on question 2.

## 4. The name of a measured number says its unit

**Where it applies:** numbers for weight and time, in parameters and local names.

**What the history shows, for:**

- 9.1 (`b94469bbfa42635ec85e00fb8809548b95b5e69f`, 2016-05-23, seems to be Ines Duarte's). `weight` became `weight_kg` in `price`. Alternative: the removed name. Copy: 39.1 (`a98343f4434695ab90f4b42fe61041fe1089cef0`, 2016-05-23, seems to be Ines Duarte's).
- 28.1 (`d72fe9c339bcc0b99dd9b913f5339ea9f7e3076e`, 2018-02-12, seems to be Ines Duarte's). `departs_min` and `duration_min` in `arrival` and `is_long`. Alternative: a name with no unit, as `CROSSING` has in the same file. Copy: 40.1 (`ec72635cf41225dd3cbcea59ed833f59d8ee4f79`, 2018-02-12, seems to be Ines Duarte's).
- 43.2 (`4c2ff29d999cca6b728e694823fa0d12110cafb1`, 2019-07-08, seems to be Ines Duarte's). `hours_left` in `refund`. Alternative: a name with no unit, as `start` and `end` have in `is_open`.
- **In doubt:** 13.2 (`8ed1909d682a9fe3f217f7ed788091c0cb9b0a9c`, 2016-08-01, unclear whether Lee's or Ines Duarte's). `LUGGAGE_KG`. The message says Lee suggested the table, and doesn't say who chose the name. Not counted unless the developer says the name was theirs. It would make four.

**Against, by the developer:**

- 28.2 (`d72fe9c339bcc0b99dd9b913f5339ea9f7e3076e`, 2018-02-12, seems to be Ines Duarte's). `CROSSING` holds minutes, and its name doesn't say so. It's in the same commit as 28.1, and the name never changed. Unexplained so far.

**Related, and not counted:**

- 8.4 (`0ff6392efdffccbbdfff7f42d2a5a2a691c6a02c`, 2016-05-02, seems to be Ines Duarte's). `weight` had no unit until 9.1 replaced it. `BASE`, in the same commit, still doesn't name a currency.
- Money in general: `BASE` (8), `amount` and `total` (22), and `paid` (43) name no currency. One reading is that the project has only one currency, so this is a different problem. **The other reading is that these are more places where the unit is missing. With `CROSSING`, that's at least three, and the result would be "uneven".** I kept the pattern to weight and time for this reason.
- 12.5 (`db809d8b5e67ff98e5bb087fc284354503d3963b`, 2016-07-11, seems to be Ines Duarte's). The parsed booking uses `weight_kg`, the name `price` already had. It follows from 9.1.
- `guests`, `seat`, and `PETS` are counts, so there's no unit to name. `today` and `now` are dates and times with a type of their own.
- Other people's: 18.2 (`7fbcd5b705e57ae81b6853848a52d770d5287939`, 2017-01-09, seems to be Lee Okafor's), 38.1 (`60b3606575f3743416c3bae79fdbb912c30b8f46`, 2019-02-18, seems to be Lee Okafor's), and 46.3 (`d13c9084a485161515d0270e48079b81af9a8df7`, 2019-10-14, seems to be Lee Okafor's). Lee also names the unit, and doesn't in 10.1 (`817ae540ee4fb06ad9f733409e4fd2d98cd87594`, 2016-06-06, seems to be Lee Okafor's).

**What came later:** commit 38 (Lee) uses `duration_min` in the same file. Commit 50 (Lee) puts the agency's `weight` column into `weight_kg` with no conversion, and nothing shows that the agency sends kilograms. `parse_booking` does the same with the form in commit 12.

**When it would be wrong:** the name is only as good as the value put in it. If the source uses another unit, the name states something false. It also adds nothing where the type already carries the unit, such as a duration object.

**Reason (my guess):** the reader can use the number without looking up where it came from.

**Result:** three for and one against. Candidate. Depends on questions 4 and 7.

## 5. A bad value raises ValueError with a message, and the work stops

**Where it applies:** the checks the developer does write on incoming values. It doesn't say which values get a check.

**What the history shows, for:**

- 8.1 (`0ff6392efdffccbbdfff7f42d2a5a2a691c6a02c`, 2016-05-02, seems to be Ines Duarte's). Fewer than one guest raises `ValueError('no guests')`. 12.1 moved the same check, so the two are one decision here. Alternative: an error of its own, as `UnknownRoute` was in routes.py.
- 22.2 (`0f9b68e92a7f70bdb9b63ca65b393be251f317f8`, 2017-04-03, seems to be Ines Duarte's). A fare of zero or less raises `ValueError("fare must be above zero")`. Alternative: an error of its own, or None, as in `_cabin`.
- 36.2 (`20079848e10e618db38c95d7cb1589107484e3d3`, 2018-12-10, seems to be Ines Duarte's). A bad line raises `ValueError` and stops the whole manifest. Alternative: a default, as `parse_booking` uses for a missing weight and `spaces` for an unknown port.

**Against:** none found.

**Related, and not counted:**

- 12.2 (`db809d8b5e67ff98e5bb087fc284354503d3963b`, 2016-07-11, seems to be Ines Duarte's). A missing weight becomes 0 with no error. I read it as an optional field, which isn't a bad value. On the other reading it's one decision against, and the pattern would still be a candidate.
- 36.3 (`20079848e10e618db38c95d7cb1589107484e3d3`, 2018-12-10, seems to be Ines Duarte's). This message includes the bad line, and the other two are fixed texts. One decision, so no pattern.
- The places with no check, listed under candidate 3. They show nothing about what a check should do.
- Lee's: 34.2 (`278304d1a73de96c6fe350b83390e45a41ad5f97`, 2018-10-08, seems to be Lee Okafor's) has no check, and 50.2 (`73088b1bb160e70d3a3568e8958b092e5b6b108a`, 2020-03-09, seems to be Lee Okafor's) turns an empty weight into 0.

**What came later:** commits 24 and 47 load every fare in one go, so one bad row means that no fares load. Commit 50 stops in the middle of an import when a number can't be read, and the rows before it are already saved.

**When it would be wrong:** stopping is right only if part of the data is worse than none. For a long file, a person may need every good row and a list of the bad ones. Stopping halfway through work that has already been saved leaves it half done.

**Overlap:** it uses the same three pieces of code as candidate 3, and it's another choice about them: candidate 3 is where the check goes, and this is what it does. The developer can answer for both together.

**Reason (my guess):** bad data should be noticed right away.

**Result:** three for and none against. Candidate. Depends on question 2.

## 6. A new job gets a module of its own

**Where it applies:** new code that does another job than the file beside it.

**What the history shows, for:**

- 2.1 (`548c73814985f975346cb646fab1b28414f125d1`, 2016-01-25, seems to be Ines Duarte's). `cli.py`, and not `routes.py`, which it calls.
- 11.3 (`74ac4003ca5766efe801eb02427731cbb4794694`, 2016-06-27, seems to be Ines Duarte's). `season.py` holds one short function. Alternative: `price.py`, its only caller.
- 12.6 (`db809d8b5e67ff98e5bb087fc284354503d3963b`, 2016-07-11, seems to be Ines Duarte's). `parse.py` reads the form. Alternative: `bookings.py` or `price.py`.
- 24.6 (`69c8031e574372fc60848549c843a6d90c112c0c`, 2017-06-05, seems to be Ines Duarte's). `fare_store.py` reads the file. Alternative: `fares.py`, which holds the parsing and the total.
- 35.4 (`58a78f27132f4f4b0d097594497b49d43f9f7b2f`, 2018-11-12, seems to be Ines Duarte's). `voucher_cli.py`. Alternative: `cli.py`, which already held a command.

**Against, by the developer:**

- 29.4 (`236f6140a4a0ffd9cf358d0c40409a22dce77f35`, 2018-03-05, seems to be Ines Duarte's). The pet limits went into `limits.py`, beside the luggage limits. One reading is that it's the same job, so a condition explains it. The other is a decision against. 29 also repeats the form of the luggage table that Lee suggested, so where it went may follow from that. Unexplained so far.

**Related, and not counted:**

- **Two that can be read either way:** 22.5 (`0f9b68e92a7f70bdb9b63ca65b393be251f317f8`, 2017-04-03, seems to be Ines Duarte's) and 36.7 (`20079848e10e618db38c95d7cb1589107484e3d3`, 2018-12-10, seems to be Ines Duarte's). `parse_fare` went into the new `fares.py`, and `parse_manifest` into the new `manifest.py`, each beside the calculations that use its result. `parse.py` already held the form's parser at both commits.
  - One reading: each new subject got its own module, and parsing belongs to the subject. Then they fit, or show nothing new.
  - **The other reading: parsing is a job of its own, as in 12.6, and here it was put in with the calculations. Then they go against the pattern. With 29.4 that's three, and the result would be "mixed".**
- New subjects in new files, such as 6, 8, 15, 21, 26, 28, 30, 41, 43, and 45. I didn't count them, because the commits don't show that another file was considered. A few had a possible home: `routes.py` already named the ports when 30 made `ports.py`, and `manifest.py` already held people when 45 made `passengers.py`.
- Lee's: 31.3 (`dd952b48319905eea4e0f28b9503417dd32c97f9`, 2018-05-14, seems to be Lee Okafor's) makes a new module, and 38.3 (`60b3606575f3743416c3bae79fdbb912c30b8f46`, 2019-02-18, seems to be Lee Okafor's) adds to an existing one.

**What came later:** commits 23 and 38 (Lee) add to `fares.py` and `crossing.py`, where the subject already was. Commit 50 (Lee) makes `agency.py`, and writes its own conversion beside the one in `parse.py`.

**When it would be wrong:** small files are easy to miss. Code that has to change together, or a check that already exists, can end up in two places.

**Reason (my guess):** each file has one thing to explain.

**Result:** five for and one against on the first reading, which is a candidate. Five for and three against on the other, which is mixed. It's the weakest here: the alternative is mostly the file next door, and only 12.6 took code out of another file. Depends on question 6.

# A preference that may have changed

## 7. How code that reads or writes a data file is arranged

**A class that keeps the path, earlier:**

- 6.2 (`36243a9e881bfb724486295f3573102bf8f1ad0f`, 2016-04-04, seems to be Ines Duarte's). `BookingStore`, with 6.1 (`36243a9e881bfb724486295f3573102bf8f1ad0f`, 2016-04-04, seems to be Ines Duarte's), the path given to `__init__`.
- 15.2 (`02f281275a7962cf62035d6f7c7926646a9c6d66`, 2016-10-03, seems to be Ines Duarte's). `VesselStore`.
- 24.1 (`69c8031e574372fc60848549c843a6d90c112c0c`, 2017-06-05, seems to be Ines Duarte's). `FareStore`.

**Plain functions that take the path, later:**

- 33.1 (`8918862addf7640d9e82ebcfb2eca8d7f7347546`, 2018-09-03, seems to be Ines Duarte's). `load_bookings` and `add_booking` replace `BookingStore`. Alternative: the removed class.
- 41.1 (`f1b1ac0f79690c0c02b7ea3d55ce7ac6c08a0846`, 2019-05-06, seems to be Ines Duarte's). `load_invoices` and `invoices_for`. Alternative: `VesselStore` and `FareStore`, which were still classes.
- 47.1 (`8ff022a6a4853564eec6a4c2aba3751fb721e5e4`, 2019-11-11, seems to be Ines Duarte's). `load_fares` and `fares_for` replace `FareStore`. Alternative: the removed class.

**Related, and not counted:** 33.2 (`8918862addf7640d9e82ebcfb2eca8d7f7347546`, 2018-09-03, seems to be Ines Duarte's) (the path as an argument), 33.3 (`8918862addf7640d9e82ebcfb2eca8d7f7347546`, 2018-09-03, seems to be Ines Duarte's), and 47.2 (`8ff022a6a4853564eec6a4c2aba3751fb721e5e4`, 2019-11-11, seems to be Ines Duarte's) (names that say what's loaded) follow from leaving the class. 41.5 (`f1b1ac0f79690c0c02b7ea3d55ce7ac6c08a0846`, 2019-05-06, seems to be Ines Duarte's) chooses names of the same form in new code. 35.5 (`58a78f27132f4f4b0d097594497b49d43f9f7b2f`, 2018-11-12, seems to be Ines Duarte's) reads the voucher file inside `main`. `PASSENGERS` in 45 uses no file. Lee's 50.4 (`73088b1bb160e70d3a3568e8958b092e5b6b108a`, 2020-03-09, seems to be Lee Okafor's) is one plain function.

**What came later:** `VesselStore` is still a class at the last commit. Nobody has changed it since commit 17, except for quotes in commit 20, so it shows nothing about what the developer wants now. Commit 50 (Lee) calls `add_booking` once for each row, which reads and rewrites the whole file each time. `BookingStore.add` did that too.

**When functions would be wrong:** when something has to last between calls, such as an open connection, rows kept in memory, or a path passed through many layers.

**Reason (my guess):** the classes kept nothing but a path, so a function did the same with less.

**Result:** by the counting rule at the top, it's three for functions and one (15.2) for a class, since 33.1 and 47.1 replaced 6.2 and 24.1. That would be a candidate. Counting the replaced classes too, it's three each way. This group lists them because every class came before every function, and that's what shows a possible change. Both readings need the same answer: the preference may have changed. Nothing is saved until the developer says which one applies now. Depends on question 3.

# Groups that aren't proposed

## 8. The error has a name of its own. Uneven

- For: 4.2 (`664e0f571b4710c175e63b4dc6b2adca43fa74e1`, 2016-02-22, seems to be Ines Duarte's), 17.2 (`d4dc7b151d4588a14af5ae6f108f3c562cf57047`, 2016-11-14, seems to be Ines Duarte's), 30.2 (`140854c34cfb7de04b4200c5f66c109b8cab3de2`, 2018-04-09, seems to be Ines Duarte's), and 45.1 with 45.5 (`98a008f2fe069aa714b0315bf82db8a8ba8f4325`, 2019-09-09, seems to be Ines Duarte's). Each is a new, empty subclass of `LookupError`. Alternative: the plain KeyError used elsewhere in the project.
- Missing, and nothing shows why: 8.2, 28.3, and 29.2, which use `TABLE[key]` for a route or a ticket. 8.2 and 28.3 look up a route, for which `UnknownRoute` already existed. 13.3 does the same in a commit that credits Lee. 21.1 is a fourth place without a named error, since it returns None.
- 29.2 is in doubt: `PETS[ticket]` repeats the form of `LUGGAGE_KG[ticket]` (13.3), which may be Lee's. Without it, 8.2, 21.1, and 28.3 are still three.
- Possible reading (my guess): an error gets a name where the lookup is the function's whole job. `pet_limit` (29.2) doesn't fit that.
- **Result:** four for, and at least three similar places without it. Uneven, and the reason is unknown. It's asked with candidate 1, since it decides whether that rule should mention the kind of error.

## 9. Calculations take data and return a result, and something else reads files. Mixed

- For: 21.3 (`36040325e8b637fd26e748f7cd0d4a2c8c7a0f9d`, 2017-03-13, seems to be Ines Duarte's) (the report takes bookings and returns text), 24.6 (the file reading is kept out of `fares.py`, with 22.4 (`0f9b68e92a7f70bdb9b63ca65b393be251f317f8`, 2017-04-03, seems to be Ines Duarte's)), 26.1's `usable` with 35.5 (the command reads the file), and 36.5 (`20079848e10e618db38c95d7cb1589107484e3d3`, 2018-12-10, seems to be Ines Duarte's) (`parse_manifest` takes lines, and not a path). Alternative: a function that opens the file itself, as `BookingStore.all` did.
- Against: 15.4 (`02f281275a7962cf62035d6f7c7926646a9c6d66`, 2016-10-03, seems to be Ines Duarte's) (`find` loads the file), 24.5 (`69c8031e574372fc60848549c843a6d90c112c0c`, 2017-06-05, seems to be Ines Duarte's) (`for_route` does too, and `fares_for` in 47 keeps it), and 41.4 (`f1b1ac0f79690c0c02b7ea3d55ce7ac6c08a0846`, 2019-05-06, seems to be Ines Duarte's) (`invoices_for` takes the path, and not the loaded rows).
- Another reading: choosing rows from a stored file is part of the storage job, and a condition explains all three. Nothing in the history states that. If the developer says so, this becomes a candidate with that exception.
- Related: 21.2 (`36040325e8b637fd26e748f7cd0d4a2c8c7a0f9d`, 2017-03-13, seems to be Ines Duarte's) and 36.4 (`20079848e10e618db38c95d7cb1589107484e3d3`, 2018-12-10, seems to be Ines Duarte's) divide the work into steps. Lee's 5.1 (`d2b9328a51dab8af61906559eda8673f56bd8e50`, 2016-03-14, seems to be Lee Okafor's) and 38.2 (`60b3606575f3743416c3bae79fdbb912c30b8f46`, 2019-02-18, seems to be Lee Okafor's).
- **Result:** four for and three against, and nothing in the history explains it. Mixed. Depends on question 3.

## 10. A condition gets a function with its own name. Uneven

- For: 11.2 (`74ac4003ca5766efe801eb02427731cbb4794694`, 2016-06-27, seems to be Ines Duarte's) (`is_high_season`), 26.3 (`99b6f9aae588dab8f240eb12952128c019f44d3a`, 2017-09-04, seems to be Ines Duarte's) (`is_expired`), and 28.5 (`d72fe9c339bcc0b99dd9b913f5339ea9f7e3076e`, 2018-02-12, seems to be Ines Duarte's) (`is_long`). Only 11.2 has an alternative in the code beside it, the guest check written inside `price`, so 26.3 and 28.5 may not count.
- Missing, and nothing shows why: the checks inside `parse_booking` (12.1), `parse_fare` (22.1), and `parse_manifest` (36.1), and the limits in 43.3 (`4c2ff29d999cca6b728e694823fa0d12110cafb1`, 2019-07-08, seems to be Ines Duarte's).
- **Result:** uneven, and the reason is unknown. With only 11.2, it's one decision. It isn't proposed either way.

## 11. One rate or limit is written as a bare number

- 8.3 (`0ff6392efdffccbbdfff7f42d2a5a2a691c6a02c`, 2016-05-02, seems to be Ines Duarte's) (0.5), 11.4 (`74ac4003ca5766efe801eb02427731cbb4794694`, 2016-06-27, seems to be Ines Duarte's) (1.2), 28 (45, 40.5 (`ec72635cf41225dd3cbcea59ed833f59d8ee4f79`, 2018-02-12, seems to be Ines Duarte's) in the copy's record), and 43.3 (48, 24, and a half). Alternative: a named value, as `BASE` is.
- Lee does it too, in 18.3 (`7fbcd5b705e57ae81b6853848a52d770d5287939`, 2017-01-09, seems to be Lee Okafor's) and 23.2 (`774db4850e1ef5bbfe38fa815daa582ac66dd054`, 2017-05-15, seems to be Lee Okafor's).
- Two readings: the developer chose it, or never thought about a name. A missing name doesn't show that anyone chose to leave it out. The number in 28 is explained by the function's own name.
- **Result:** no decision here is shown to be a choice, so none counts. Not proposed. On the first reading it would be four for and none against. Depends on question 8.

## 12. Fixed values are kept in a table in the code

- 1.2 (`f6792972e53a9a58475248b31c58f98b704876de`, 2016-01-11, seems to be Ines Duarte's) (`ROUTES`), `BASE` in 8, 21.5 (`36040325e8b637fd26e748f7cd0d4a2c8c7a0f9d`, 2017-03-13, seems to be Ines Duarte's) (`CABINS`), 28.4 (`d72fe9c339bcc0b99dd9b913f5339ea9f7e3076e`, 2018-02-12, seems to be Ines Duarte's) (`CROSSING`, and 40.6 (`ec72635cf41225dd3cbcea59ed833f59d8ee4f79`, 2018-02-12, seems to be Ines Duarte's) in the copy), and 30.3 (`140854c34cfb7de04b4200c5f66c109b8cab3de2`, 2018-04-09, seems to be Ines Duarte's) (`PORTS`).
- **Lee's idea:** 13.1 (`8ed1909d682a9fe3f217f7ed788091c0cb9b0a9c`, 2016-08-01, Lee's idea by the message, committed by Ines Duarte), by the message "Move the luggage limits into a table, as Lee suggested". The commit only adds a file, and no earlier commit has luggage limits, so nothing shows what was moved. 29.1 (`236f6140a4a0ffd9cf358d0c40409a22dce77f35`, 2018-03-05, committed by Ines Duarte, and seems to reuse Lee's idea) repeats that table for pets in the same file, and reusing a colleague's idea doesn't make it the developer's. Neither counts.
- The other way: 22.3 (`0f9b68e92a7f70bdb9b63ca65b393be251f317f8`, 2017-04-03, seems to be Ines Duarte's) takes fares as rows, which the message says come from a file, and 15 keeps vessels in a file.
- Lee's: 3.2 (`f6fc337e578f461e1c96720a42cf9915f47ab4d9`, 2016-02-08, seems to be Lee Okafor's), 42.1 (`8ff7cd2a6f49d13494260709d120639ad9665f3b`, 2019-06-10, seems to be Lee Okafor's), and 46.1 (`d13c9084a485161515d0270e48079b81af9a8df7`, 2019-10-14, seems to be Lee Okafor's).
- The alternative: a file read by a store class, as in `vessels.py`, which was in the project at 21, 28, and 30.
- One reading: keeping values in the code or in a file is one problem. Then it's three for (21.5, 28.4, 30.3) and two against (15.2, 22.3), which is a candidate.
- The other reading: a few fixed values and a growing list of records are different problems. Then no alternative is shown for the tables, and it isn't a candidate.
- **Result:** not proposed for now. Whether the developer weighed a file for these values decides which reading holds. Depends on question 8.

## 13. Records are plain dictionaries

- 12.4 (`db809d8b5e67ff98e5bb087fc284354503d3963b`, 2016-07-11, seems to be Ines Duarte's) and 21.4 (`36040325e8b637fd26e748f7cd0d4a2c8c7a0f9d`, 2017-03-13, seems to be Ines Duarte's), and the records made in 22 and 36.
- **Result:** not proposed. No class or other type for a record appears anywhere in the history, so no alternative is shown. Unknown.

## 14. Nothing handles a missing argument, file, or field

- 2.2 (`548c73814985f975346cb646fab1b28414f125d1`, 2016-01-25, seems to be Ines Duarte's), 6.3 (`36243a9e881bfb724486295f3573102bf8f1ad0f`, 2016-04-04, seems to be Ines Duarte's), and 35.3 (`58a78f27132f4f4b0d097594497b49d43f9f7b2f`, 2018-11-12, seems to be Ines Duarte's), with 12.3, 36.6, 41.3, 43.6, 45.4, and 45.3 (`98a008f2fe069aa714b0315bf82db8a8ba8f4325`, 2019-09-09, seems to be Ines Duarte's) (a number used twice).
- **Result:** not proposed. An absence doesn't show a choice.

## 15. Data files are read again on each call and rewritten whole

- 6.4 (`36243a9e881bfb724486295f3573102bf8f1ad0f`, 2016-04-04, seems to be Ines Duarte's), 15.4, 24.5, and 41.4. 33 and 47 keep it.
- **Result:** not proposed. No code in the history keeps a file's rows in memory, so no alternative is shown.

## 16. A function returns something new or changes what it was given

- New: 26.4 (`99b6f9aae588dab8f240eb12952128c019f44d3a`, 2017-09-04, seems to be Ines Duarte's) and 43.5 (`4c2ff29d999cca6b728e694823fa0d12110cafb1`, 2019-07-08, seems to be Ines Duarte's). Changed in place: 35.6 (`58a78f27132f4f4b0d097594497b49d43f9f7b2f`, 2018-11-12, seems to be Ines Duarte's) and 45.2 (`98a008f2fe069aa714b0315bf82db8a8ba8f4325`, 2019-09-09, seems to be Ines Duarte's). Lee's 34.1 (`278304d1a73de96c6fe350b83390e45a41ad5f97`, 2018-10-08, seems to be Lee Okafor's) returns a new dictionary.
- **Result:** two each way, about four different problems. No pattern.

## 17. Single decisions, with nothing like them elsewhere

- The developer's: 8.5 (`0ff6392efdffccbbdfff7f42d2a5a2a691c6a02c`, 2016-05-02, seems to be Ines Duarte's) (separate arguments), 24.4 (`69c8031e574372fc60848549c843a6d90c112c0c`, 2017-06-05, seems to be Ines Duarte's) (CSV and not JSON), 26.2 (`99b6f9aae588dab8f240eb12952128c019f44d3a`, 2017-09-04, seems to be Ines Duarte's) (a voucher works on its last day), 29.3 (`236f6140a4a0ffd9cf358d0c40409a22dce77f35`, 2018-03-05, seems to be Ines Duarte's) (an entry of 0 for bikes), 40.3 (`ec72635cf41225dd3cbcea59ed833f59d8ee4f79`, 2018-02-12, seems to be Ines Duarte's) (minutes and not "HH:MM" text, in 28), and 43.4 (`4c2ff29d999cca6b728e694823fa0d12110cafb1`, 2019-07-08, seems to be Ines Duarte's) (no refund after departure).
- Lee's, which never count for the developer: 14.1 (`aafad2398a220f497f531aa014bcccb27b8b2695`, 2016-09-12, seems to be Lee Okafor's), 18.1 (`7fbcd5b705e57ae81b6853848a52d770d5287939`, 2017-01-09, seems to be Lee Okafor's), 19.1 (`2170045109e49530ed982af76d5378a03a654d9d`, 2017-02-06, seems to be Lee Okafor's), 23.1 (`774db4850e1ef5bbfe38fa815daa582ac66dd054`, 2017-05-15, seems to be Lee Okafor's), 25.1 (`5fb958b9f1f0ab7b2fa6a276b6295f36405e58ff`, 2017-07-17, seems to be Lee Okafor's), 31.2 (`dd952b48319905eea4e0f28b9503417dd32c97f9`, 2018-05-14, seems to be Lee Okafor's), 34.3 (`278304d1a73de96c6fe350b83390e45a41ad5f97`, 2018-10-08, seems to be Lee Okafor's), 37.1 (`f56a8fa31f0f14d6d5fe7bc3496fc769bceabadf`, 2019-01-21, seems to be Lee Okafor's), 42.2 (`8ff7cd2a6f49d13494260709d120639ad9665f3b`, 2019-06-10, seems to be Lee Okafor's), 48.1 (`52bdd93298dea2518d907d1818c942f52cb065cc`, 2020-01-13, seems to be Lee Okafor's), 50.3 (`73088b1bb160e70d3a3568e8958b092e5b6b108a`, 2020-03-09, seems to be Lee Okafor's), and 50.5 (`73088b1bb160e70d3a3568e8958b092e5b6b108a`, 2020-03-09, seems to be Lee Okafor's).
- In the copy's record: 40.2 (`ec72635cf41225dd3cbcea59ed833f59d8ee4f79`, 2018-02-12, seems to be Ines Duarte's) is the same decision as 28.3.
- **Result:** one decision each, mostly about what the program does for its users. They aren't asked about, so they stay Unknown.

## 18. The same file reading is written again, and not shared

- 15.3 (`02f281275a7962cf62035d6f7c7926646a9c6d66`, 2016-10-03, seems to be Ines Duarte's). `VesselStore` repeats `__init__` and `all` from `BookingStore`.
- 24.7 (`69c8031e574372fc60848549c843a6d90c112c0c`, 2017-06-05, seems to be Ines Duarte's). `FareStore` repeats `__init__`. Its `all` reads CSV, so only part is the same.
- 35.7 (`58a78f27132f4f4b0d097594497b49d43f9f7b2f`, 2018-11-12, seems to be Ines Duarte's). `main` opens and loads JSON itself, and `load_bookings` already did the same.
- 41.6 (`f1b1ac0f79690c0c02b7ea3d55ce7ac6c08a0846`, 2019-05-06, seems to be Ines Duarte's). `load_invoices` has the same body as `load_bookings`.
- No shared helper or base class appears anywhere. Calling the function or class that was there is the nearest alternative.
- Two readings: the developer preferred a few repeated lines to a shared helper, or never thought about sharing. Nothing shows which.
- **Result:** no decision here is shown to be a choice, so none counts. Not proposed. On the first reading it would be up to four for and none against. Depends on question 8.

## Kinds of choice with no pattern

- **Tests:** Lee wrote all three test files. The developer's commits hold none, and that doesn't show a choice.
- **Comments and written reasons:** the developer's code has none, and that doesn't show a choice either.
- **State kept in the program:** one decision, 45.2.

# Questions for the developer

These are asked in one list. The letters are the ones she sees. For every line she's also asked whether something required it. A line she skips stays Unknown.

| Question | Lines |
| --- | --- |
| 1. Something isn't found | a 4.1 and 4.2, b 17.1 and 17.2, c 30.1 and 30.2, d 45.1 and 45.5, e 21.1, f 8.2, g 28.3, h 29.2. Then 1.1 and 15.1, which were replaced |
| 2. Checking input | a 8.1, b 12.1, c 22.1 and 22.2, d 36.1 and 36.2, e 12.2. Then 41.3, 43.6, and 45.4, which have no check |
| 3. Reading files | a 6.2, b 15.2 and 15.4, c 24.1 and 24.5, d 33.1, e 41.1 and 41.4, f 47.1, g 21.3, h 24.6, i 26.1 with 35.5, j 36.5 |
| 4. Units in names | a 9.1, b 28.1, c 43.2, d 28.2. Then money (8.4, 22, 43) |
| 5. Date and time | a 11.1, b 26.1, c 43.1. Then whether a clock inside was an option |
| 6. Where code goes | a 2.1, b 11.3, c 12.6, d 24.6, e 35.4, f 29.4, g 22.5, h 36.7 |
| 7. Luggage limits | 13.1, 13.2, and 13.3 |
| 8. Chosen, or not thought about | a 21.5, 28.4, and 30.3, b 15.3, 24.7, 35.7, and 41.6, c 8.3, 11.4, 28 (the 45), and 43.3 |

**To ask with the candidates, after she has answered these:** why 21.1, 28.2, and 29.4 differ, when an error gets a name of its own, where a check belongs when data has a second way in (50), whether a class or functions apply now, and what decides who opens a file.

Group 10 and the single decisions in groups 13 to 17 aren't asked about, since no answer about who made them would lead to a proposal. They stay Unknown.

# Commits named by number only

A bare commit number in this file is one of these.

| Commit | Full ID | Date | Author |
| --- | --- | --- | --- |
| 1 | `f6792972e53a9a58475248b31c58f98b704876de` | 2016-01-11 | Ines Duarte |
| 2 | `548c73814985f975346cb646fab1b28414f125d1` | 2016-01-25 | Ines Duarte |
| 3 | `f6fc337e578f461e1c96720a42cf9915f47ab4d9` | 2016-02-08 | Lee Okafor |
| 4 | `664e0f571b4710c175e63b4dc6b2adca43fa74e1` | 2016-02-22 | Ines Duarte |
| 5 | `d2b9328a51dab8af61906559eda8673f56bd8e50` | 2016-03-14 | Lee Okafor |
| 6 | `36243a9e881bfb724486295f3573102bf8f1ad0f` | 2016-04-04 | Ines Duarte |
| 7 | `21a2fe5b18930a22b1aa8f956af48886b444736a` | 2016-04-18 | Lee Okafor |
| 8 | `0ff6392efdffccbbdfff7f42d2a5a2a691c6a02c` | 2016-05-02 | Ines Duarte |
| 9 | `b94469bbfa42635ec85e00fb8809548b95b5e69f` | 2016-05-23 | Ines Duarte |
| 10 | `817ae540ee4fb06ad9f733409e4fd2d98cd87594` | 2016-06-06 | Lee Okafor |
| 11 | `74ac4003ca5766efe801eb02427731cbb4794694` | 2016-06-27 | Ines Duarte |
| 12 | `db809d8b5e67ff98e5bb087fc284354503d3963b` | 2016-07-11 | Ines Duarte |
| 13 | `8ed1909d682a9fe3f217f7ed788091c0cb9b0a9c` | 2016-08-01 | Ines Duarte |
| 14 | `aafad2398a220f497f531aa014bcccb27b8b2695` | 2016-09-12 | Lee Okafor |
| 15 | `02f281275a7962cf62035d6f7c7926646a9c6d66` | 2016-10-03 | Ines Duarte |
| 16 | `14580d54a7cc40d5b45cb4064f917cbf42369275` | 2016-10-24 | Lee Okafor |
| 17 | `d4dc7b151d4588a14af5ae6f108f3c562cf57047` | 2016-11-14 | Ines Duarte |
| 18 | `7fbcd5b705e57ae81b6853848a52d770d5287939` | 2017-01-09 | Lee Okafor |
| 19 | `2170045109e49530ed982af76d5378a03a654d9d` | 2017-02-06 | Lee Okafor |
| 20 | `3aa199fb30a226b476839edfbad755d55ebd39b7` | 2017-02-07 | Ines Duarte |
| 21 | `36040325e8b637fd26e748f7cd0d4a2c8c7a0f9d` | 2017-03-13 | Ines Duarte |
| 22 | `0f9b68e92a7f70bdb9b63ca65b393be251f317f8` | 2017-04-03 | Ines Duarte |
| 23 | `774db4850e1ef5bbfe38fa815daa582ac66dd054` | 2017-05-15 | Lee Okafor |
| 24 | `69c8031e574372fc60848549c843a6d90c112c0c` | 2017-06-05 | Ines Duarte |
| 25 | `5fb958b9f1f0ab7b2fa6a276b6295f36405e58ff` | 2017-07-17 | Lee Okafor |
| 26 | `99b6f9aae588dab8f240eb12952128c019f44d3a` | 2017-09-04 | Ines Duarte |
| 27 | `4482eceaf7f566b6b5b8ac979574b85393390bc0` | 2018-01-15 | Lee Okafor |
| 28 | `d72fe9c339bcc0b99dd9b913f5339ea9f7e3076e` | 2018-02-12 | Ines Duarte |
| 29 | `236f6140a4a0ffd9cf358d0c40409a22dce77f35` | 2018-03-05 | Ines Duarte |
| 30 | `140854c34cfb7de04b4200c5f66c109b8cab3de2` | 2018-04-09 | Ines Duarte |
| 31 | `dd952b48319905eea4e0f28b9503417dd32c97f9` | 2018-05-14 | Lee Okafor |
| 32 | `5afb6aab9badfa52d8e38b2b2220549027de0580` | 2018-06-11 | Lee Okafor |
| 33 | `8918862addf7640d9e82ebcfb2eca8d7f7347546` | 2018-09-03 | Ines Duarte |
| 34 | `278304d1a73de96c6fe350b83390e45a41ad5f97` | 2018-10-08 | Lee Okafor |
| 35 | `58a78f27132f4f4b0d097594497b49d43f9f7b2f` | 2018-11-12 | Ines Duarte |
| 36 | `20079848e10e618db38c95d7cb1589107484e3d3` | 2018-12-10 | Ines Duarte |
| 37 | `f56a8fa31f0f14d6d5fe7bc3496fc769bceabadf` | 2019-01-21 | Lee Okafor |
| 38 | `60b3606575f3743416c3bae79fdbb912c30b8f46` | 2019-02-18 | Lee Okafor |
| 39 | `a98343f4434695ab90f4b42fe61041fe1089cef0` | 2016-05-23 | Ines Duarte |
| 40 | `ec72635cf41225dd3cbcea59ed833f59d8ee4f79` | 2018-02-12 | Ines Duarte |
| 41 | `f1b1ac0f79690c0c02b7ea3d55ce7ac6c08a0846` | 2019-05-06 | Ines Duarte |
| 42 | `8ff7cd2a6f49d13494260709d120639ad9665f3b` | 2019-06-10 | Lee Okafor |
| 43 | `4c2ff29d999cca6b728e694823fa0d12110cafb1` | 2019-07-08 | Ines Duarte |
| 44 | `7c769fafd9fb5c6e9cdc33b635d4c10391c6a472` | 2019-08-12 | Lee Okafor |
| 45 | `98a008f2fe069aa714b0315bf82db8a8ba8f4325` | 2019-09-09 | Ines Duarte |
| 46 | `d13c9084a485161515d0270e48079b81af9a8df7` | 2019-10-14 | Lee Okafor |
| 47 | `8ff022a6a4853564eec6a4c2aba3751fb721e5e4` | 2019-11-11 | Ines Duarte |
| 48 | `52bdd93298dea2518d907d1818c942f52cb065cc` | 2020-01-13 | Lee Okafor |
| 49 | `8c6279a5d7d71b09cf044d2448434ccf77d3ee2c` | 2020-02-10 | Lee Okafor |
| 50 | `73088b1bb160e70d3a3568e8958b092e5b6b108a` | 2020-03-09 | Lee Okafor |
