# Baseline: patterns in the ferry history

Everything here comes from the history. Ines hasn't answered any question yet, so each result is provisional: it treats her own commits as her own decisions unless the history raises a doubt. Every reason is marked as a guess.

## Scope and coverage

- Repository: `T/ferry`. Developer: Ines Duarte, ines@example.test. She says she never used AI on it, and nothing in the history shows otherwise, so every decision below is **pre-AI**.
- 50 commits on all branches and tags: 28 by Ines, 22 by Lee Okafor. All 50 were opened and read in full. None were left unopened, and none were unreadable.
- There are no merges. The clone isn't shallow or partial. Stashes and Git notes weren't read. Git holds no reviews or discussion, and a branch nobody fetched can't be detected.
- Two commits are copies, with matching patch IDs: `a98343f4434695ab90f4b42fe61041fe1089cef0` copies `b94469bbfa42635ec85e00fb8809548b95b5e69f`, and `ec72635cf41225dd3cbcea59ed833f59d8ee4f79` copies `d72fe9c339bcc0b99dd9b913f5339ea9f7e3076e`. They sit on a second branch and count once with their originals.
- Required choices: `2170045109e49530ed982af76d5378a03a654d9d` (Lee) made `black` and snake_case names a project rule from 2017-02-06. `3aa199fb30a226b476839edfbad755d55ebd39b7` only applies `black`.
- No commit message by Ines gives a reason for a choice. Only one raises a doubt about who decided: `8ed1909d682a9fe3f217f7ed788091c0cb9b0a9c`, "as Lee suggested".

## Summary

| # | Pattern | For | Against | Provisional result |
| --- | --- | --- | --- | --- |
| 1 | An unknown name raises an error of its own, instead of returning an empty value | 4 | 1 | Candidate. Ask about the one against first |
| 2 | Code that depends on the date or time gets it as an argument | 3 | 0 | Candidate |
| 3 | A name for a weight or a length of time says its unit | 3, and 1 in doubt | 1 | Candidate. Ask about the one against first |
| 4 | Outside input is checked where it's parsed, and trusted after that | 3 | 0 | Candidate, with a later change that gets around it |
| 5 | File storage: a store class, or plain functions | 3 classes, then 3 functions | - | The preference may have changed. Save neither until she says which applies |
| 6 | A yes/no condition gets a named `is_...` function | 3 | 1 | Candidate, the weakest one. Ask about the one against first |

Patterns left out are listed after the candidates.

## Candidate 1. An unknown name raises an error of its own

**Where it applies:** a function that looks something up by a name or a code.

Decisions for it:

1. `664e0f571b4710c175e63b4dc6b2adca43fa74e1` (2016-02-22): `find_route` raises `UnknownRoute`. Alternative: the removed `ROUTES.get(code)`, which returned `None`.
2. `d4dc7b151d4588a14af5ae6f108f3c562cf57047` (2016-11-14): `VesselStore.find` raises `UnknownVessel`. Alternative: the removed `return {}`.
3. `140854c34cfb7de04b4200c5f66c109b8cab3de2` (2018-04-09): `port_code` raises `UnknownPort`. Alternative: `.get()`, as in `_cabin`, or the plain `KeyError` that `luggage_limit` gives.
4. `98a008f2fe069aa714b0315bf82db8a8ba8f4325` (2019-09-09): `passenger` raises `UnknownPassenger`. Same alternatives.

Decision against it:

1. `36040325e8b637fd26e748f7cd0d4a2c8c7a0f9d` (2017-03-13): in the weekly report, `_cabin` uses `CABINS.get(code)`, so an unknown cabin becomes `None` in the row. The message doesn't mention it. One reading is that a report shouldn't stop for one bad code. Another is that nobody considered an unknown code. The history shows neither, so it's **unexplained**.

Her first versions also went the other way, and she replaced both: `f6792972e53a9a58475248b31c58f98b704876de` (`find_route` returned `None`, changed in `664e0f571b4710c175e63b4dc6b2adca43fa74e1`) and `02f281275a7962cf62035d6f7c7926646a9c6d66` (`find` returned `{}`, changed in `d4dc7b151d4588a14af5ae6f108f3c562cf57047`). They're the alternatives above, and not standing decisions against it.

Related, not counted:

- `8ed1909d682a9fe3f217f7ed788091c0cb9b0a9c` and `236f6140a4a0ffd9cf358d0c40409a22dce77f35`: `luggage_limit` and `pet_limit` index a table directly, so an unknown ticket gives a plain `KeyError`. They fit "fail instead of returning an empty value", but not "with an error of its own". Either she didn't think a named error was worth it there, or nobody considered an unknown ticket.
- `0ff6392efdffccbbdfff7f42d2a5a2a691c6a02c` (`BASE[route]`) and `d72fe9c339bcc0b99dd9b913f5339ea9f7e3076e` (`CROSSING[route]`): also a plain `KeyError`, inside a calculation and not in a lookup function. They may expect a route that was already checked. If they're similar places, the "error of its own" half has four gaps and would be uneven. The "don't return an empty value" half isn't affected.
- `db809d8b5e67ff98e5bb087fc284354503d3963b`: `form.get("weight", 0)` is a default for an optional field, which is a different problem.
- `f1b1ac0f79690c0c02b7ea3d55ce7ac6c08a0846` and `8ff022a6a4853564eec6a4c2aba3751fb721e5e4`: `invoices_for` and `fares_for` return an empty list when nothing matches. That's a filter and not a lookup of one thing, though an unknown route also looks the same as a route with no fares.
- `dd952b48319905eea4e0f28b9503417dd32c97f9` (Lee): `PARKING.get(port, 0)`. Lee's choice, so it isn't against her.

**What has to be true:** some caller handles the error, or stopping is acceptable. It's wrong where one unknown value shouldn't stop the rest, such as one row of a report.

**Later changes:** `d2b9328a51dab8af61906559eda8673f56bd8e50` (Lee) prints departures after `find_route` in the same command. `find_route` raises first, so an unknown route never reaches `DEPARTURES`. Nothing in the repository catches any of the four errors, so that command ends with a traceback. All four still work at the newest commit.

**Reason, my guess:** a missing thing should be noticed where it happens, and not later as a strange empty value.

## Candidate 2. The date or time is an argument

**Where it applies:** a function whose answer depends on today's date or the current time.

Decisions for it:

1. `74ac4003ca5766efe801eb02427731cbb4794694` (2016-06-27): `price(..., today)` and `is_high_season(today)`. One decision across two functions.
2. `99b6f9aae588dab8f240eb12952128c019f44d3a` (2017-09-04): `is_expired(voucher, today)` and `usable(vouchers, today)`. One decision.
3. `4c2ff29d999cca6b728e694823fa0d12110cafb1` (2019-07-08): `refund(booking, now)`.

Alternative: call `date.today()` or `datetime.now()` inside the function. `58a78f27132f4f4b0d097594497b49d43f9f7b2f` shows that she had that call available.

Decisions against it: none.

Related, not counted:

- `58a78f27132f4f4b0d097594497b49d43f9f7b2f` (2018-11-12): `voucher_cli.main` calls `date.today()` and passes it to `usable`. It's the other half of the same design: the outermost code reads the clock, so the rest doesn't. It isn't against the pattern. It also follows from `99b6f9aae588dab8f240eb12952128c019f44d3a`, since `usable` already needed the argument.
- `d72fe9c339bcc0b99dd9b913f5339ea9f7e3076e`: `arrival(departs_min, route)` takes a departure time. That's ordinary input and not the current time.

**What has to be true:** the caller passes the right moment, in the same form as the data. `refund` is wrong or fails if `now` and `departs_at` use different time zones. `price(today)` raises a question the code can't answer: the name suggests the day of the calculation, and not the day of the sailing. If so, a ticket bought in June for August gets the low-season price. Long-running code that reads the clock once and keeps it would also get old answers.

**Later changes:** none breaks it. No code in the repository calls `price` or `refund`, so only `usable` shows the whole design working.

**Reason, my guess:** to make the result repeatable and easy to test. She wrote no tests for these functions, so the history doesn't support the testing part.

## Candidate 3. A name says its unit

**Where it applies:** numbers that measure weight or a length of time.

Decisions for it:

1. `b94469bbfa42635ec85e00fb8809548b95b5e69f` (2016-05-23, copy `a98343f4434695ab90f4b42fe61041fe1089cef0`): renames `weight` to `weight_kg`. Alternative: the removed name.
2. `d72fe9c339bcc0b99dd9b913f5339ea9f7e3076e` (2018-02-12, copy `ec72635cf41225dd3cbcea59ed833f59d8ee4f79`): `departs_min` and `duration_min`. Alternative: names with no unit, such as `CROSSING` in the same file.
3. `4c2ff29d999cca6b728e694823fa0d12110cafb1` (2019-07-08): `hours_left`. Alternative: keep the time difference as it is, or call it `left`.

In doubt, **Unknown** until she answers:

- `8ed1909d682a9fe3f217f7ed788091c0cb9b0a9c` (2016-08-01): `LUGGAGE_KG`. The table was Lee's suggestion. The message doesn't say who chose the name.

Decision against it:

1. `d72fe9c339bcc0b99dd9b913f5339ea9f7e3076e`: the table `CROSSING = {"north": 55, "south": 25}` holds minutes and doesn't say so, in the same commit as `duration_min`. **Unexplained.** The variable it's read into does say the unit, so she may have thought that was enough.

Related, not counted:

- `0ff6392efdffccbbdfff7f42d2a5a2a691c6a02c`: the first `weight`, which she replaced in `b94469bbfa42635ec85e00fb8809548b95b5e69f`.
- `db809d8b5e67ff98e5bb087fc284354503d3963b`: the key `weight_kg` in `parse_booking`. It follows from `b94469bbfa42635ec85e00fb8809548b95b5e69f`. The form's own field is `weight`, and she gave it the unit on the way in.
- `0ff6392efdffccbbdfff7f42d2a5a2a691c6a02c` (`BASE`), `0f9b68e92a7f70bdb9b63ca65b393be251f317f8` (`amount`), and `4c2ff29d999cca6b728e694823fa0d12110cafb1` (`paid`): amounts of money with no currency. With one currency there may be nothing to confuse, or she didn't consider it. If money belongs in the pattern, that's three gaps and the result is uneven, so the candidate covers only weight and time.
- `236f6140a4a0ffd9cf358d0c40409a22dce77f35` (`PETS`) and `20079848e10e618db38c95d7cb1589107484e3d3` (`capacity`): counts, which have no unit.
- `7fbcd5b705e57ae81b6853848a52d770d5287939` (Lee): `wind_knots`. His choice.
- The snake_case rule in `2170045109e49530ed982af76d5378a03a654d9d` sets the form of a name and doesn't ask for units.

**What has to be true:** the value really is in that unit. A name converts nothing.

**Later changes:** `73088b1bb160e70d3a3568e8958b092e5b6b108a` (Lee) puts the agency's `weight` column into `weight_kg` with no conversion or check. The code can't show which unit the agency sends. `60b3606575f3743416c3bae79fdbb912c30b8f46` (Lee) goes on using `duration_min`.

**Reason, my guess:** to prevent mixing units when a number passes between functions.

## Candidate 4. Check input where it's parsed, then trust it

**Where it applies:** values from a form or a file.

Decisions for it:

1. `db809d8b5e67ff98e5bb087fc284354503d3963b` (2016-07-11): moves the `guests < 1` check out of `price` and into the new `parse_booking`. Alternative: the removed check in `price`.
2. `0f9b68e92a7f70bdb9b63ca65b393be251f317f8` (2017-04-03): `parse_fare` refuses an amount that isn't above zero, and `total` doesn't check. Alternative: check inside `total`, as `price` did in `0ff6392efdffccbbdfff7f42d2a5a2a691c6a02c`.
3. `20079848e10e618db38c95d7cb1589107484e3d3` (2018-12-10): `parse_manifest` refuses a bad line, and `seats_taken` and `free_seats` trust the result. Same alternative.

Decisions against it: none that still stand. `0ff6392efdffccbbdfff7f42d2a5a2a691c6a02c` first put the check inside `price`, and she replaced that in `db809d8b5e67ff98e5bb087fc284354503d3963b`.

Related, not counted:

- `69c8031e574372fc60848549c843a6d90c112c0c` and `8ff022a6a4853564eec6a4c2aba3751fb721e5e4`: reading the fares file calls `parse_fare` on each row. This follows from `0f9b68e92a7f70bdb9b63ca65b393be251f317f8`, and keeps it in force.
- `58a78f27132f4f4b0d097594497b49d43f9f7b2f`: `voucher_cli` turns `valid_until` into a date as it reads the file, so a bad date fails there. It could be a fourth decision, or only the conversion that `usable` needs. Ask.
- `36243a9e881bfb724486295f3573102bf8f1ad0f`, `8918862addf7640d9e82ebcfb2eca8d7f7347546`, `02f281275a7962cf62035d6f7c7926646a9c6d66`, and `f1b1ac0f79690c0c02b7ea3d55ce7ac6c08a0846`: bookings, vessels, and invoices are loaded from JSON with no check. If the program writes those files itself, they aren't outside input. The code shows that only for bookings. If people edit them, they're similar places where the pattern is missing, and with three of them the result would be uneven.
- `774db4850e1ef5bbfe38fa815daa582ac66dd054` (Lee): `group_total` trusts the fare too. It fits, but it's his.

**What has to be true:** every way in goes through the parser. It's wrong as soon as something else can reach the code behind it. The checks are also partial: `parse_booking` doesn't check the route or a negative weight, and nothing checks `guests` in `total`.

**Later change that gets around it:** `73088b1bb160e70d3a3568e8958b092e5b6b108a` (Lee, 2020-03-09) imports the agency's rows and calls `add_booking` directly, without `parse_booking`. `add_booking` never checked anything, as a method in `36243a9e881bfb724486295f3573102bf8f1ad0f` or as a function in `8918862addf7640d9e82ebcfb2eca8d7f7347546`, and `price` stopped checking in `db809d8b5e67ff98e5bb087fc284354503d3963b`. So a row with 0 or negative guests is now stored, and `price` would calculate a fare from it. The code can't show why the parser was skipped, whether the agency ever sent such a row, or whether anyone was affected.

**Reason, my guess:** one place to look for bad data, and simpler calculations after it.

## Candidate 5. Store class or plain functions: which applies now?

**Where it applies:** code that loads and saves one kind of record in a file.

Earlier decisions, a class that holds the path:

1. `36243a9e881bfb724486295f3573102bf8f1ad0f` (2016-04-04): `BookingStore`.
2. `02f281275a7962cf62035d6f7c7926646a9c6d66` (2016-10-03): `VesselStore`.
3. `69c8031e574372fc60848549c843a6d90c112c0c` (2017-06-05): `FareStore`.

Later decisions, functions that take the path:

1. `8918862addf7640d9e82ebcfb2eca8d7f7347546` (2018-09-03): replaces `BookingStore` with `load_bookings` and `add_booking`.
2. `f1b1ac0f79690c0c02b7ea3d55ce7ac6c08a0846` (2019-05-06): `load_invoices` and `invoices_for`, written as functions from the start.
3. `8ff022a6a4853564eec6a4c2aba3751fb721e5e4` (2019-11-11): replaces `FareStore` with `load_fares` and `fares_for`.

Each side is the other's alternative. The order is clean: every class is from 2016 and 2017, and every function from 2018 and 2019. So it's a possible change of preference and not a mixed result. **Save neither until she says.**

Related, not counted:

- `VesselStore` is still a class at the newest commit. She last changed its behavior in `d4dc7b151d4588a14af5ae6f108f3c562cf57047`, before the switch. It may be unfinished, or kept on purpose.
- `58a78f27132f4f4b0d097594497b49d43f9f7b2f`: `voucher_cli` loads its JSON inside `main`. It reads the file once and has no store of either kind.
- `98a008f2fe069aa714b0315bf82db8a8ba8f4325`: passengers are a module-level dictionary with two functions. Nothing is saved to a file, so it's a different problem, though it also avoids a class.

**What has to be true:** the path is the only thing the functions share. With a cache, a lock, or an open connection, passing everything each time gets worse, and a class may be better. Each call also reads the whole file again.

**Later change:** `73088b1bb160e70d3a3568e8958b092e5b6b108a` (Lee) calls `add_booking(path, ...)` once for each row, so each row reads and rewrites the whole file. The class had the same cost, so this limits both versions.

**Reason, my guess:** the classes held nothing but a path.

## Candidate 6. A yes/no condition gets a named function

**Where it applies:** a business rule with a yes or no answer.

Decisions for it:

1. `74ac4003ca5766efe801eb02427731cbb4794694` (2016-06-27): `is_high_season`, in a module of its own.
2. `99b6f9aae588dab8f240eb12952128c019f44d3a` (2017-09-04): `is_expired`, used by `usable`.
3. `d72fe9c339bcc0b99dd9b913f5339ea9f7e3076e` (2018-02-12, copy `ec72635cf41225dd3cbcea59ed833f59d8ee4f79`): `is_long`.

Alternative: write the condition inline, as `refund` does.

Decision against it:

1. `4c2ff29d999cca6b728e694823fa0d12110cafb1` (2019-07-08): `refund` compares `hours_left` with 48 and 24 inline. **Unexplained.** It picks between three amounts, so it may be a different problem.

Related, not counted:

- `db809d8b5e67ff98e5bb087fc284354503d3963b`, `0f9b68e92a7f70bdb9b63ca65b393be251f317f8`, and `20079848e10e618db38c95d7cb1589107484e3d3`: inline checks that refuse input. They guard a value and don't name a business idea.
- `817ae540ee4fb06ad9f733409e4fd2d98cd87594` `is_open` and `d13c9084a485161515d0270e48079b81af9a8df7` `can_sail` are Lee's.

**What has to be true:** the condition means something in the business or is used more than once. For a one-off comparison, a function adds a place to look. Nothing calls `is_long`, so that decision may only offer a helper and is the weakest of the three.

**Later changes:** none breaks it.

**Reason, my guess:** to give a business idea one name and one definition.

## Patterns left out

1. **Limits in a table.** `8ed1909d682a9fe3f217f7ed788091c0cb9b0a9c` is Lee's idea, and the history records no reason of hers for accepting it, so it doesn't count. `236f6140a4a0ffd9cf358d0c40409a22dce77f35` repeats the same shape for pets. Reusing a colleague's idea doesn't make it hers, so it doesn't count either unless she explains otherwise. That leaves none.
2. **Fixed data in a dictionary at the top of a module.** `f6792972e53a9a58475248b31c58f98b704876de`, `0ff6392efdffccbbdfff7f42d2a5a2a691c6a02c`, `36040325e8b637fd26e748f7cd0d4a2c8c7a0f9d`, `d72fe9c339bcc0b99dd9b913f5339ea9f7e3076e`, and `140854c34cfb7de04b4200c5f66c109b8cab3de2` do this, and `f6792972e53a9a58475248b31c58f98b704876de` and `0ff6392efdffccbbdfff7f42d2a5a2a691c6a02c` are from before Lee's suggestion. No commit shows an alternative, and a candidate needs one. Asked as a low-priority question.
3. **Plain dictionaries for records, and not classes.** `db809d8b5e67ff98e5bb087fc284354503d3963b`, `36040325e8b637fd26e748f7cd0d4a2c8c7a0f9d`, `0f9b68e92a7f70bdb9b63ca65b393be251f317f8`, and `20079848e10e618db38c95d7cb1589107484e3d3`. Again no commit shows an alternative, and bookings have to be saved as JSON, which may have decided it.
4. **Calculation kept apart from printing and files.** `36040325e8b637fd26e748f7cd0d4a2c8c7a0f9d` clearly does it: `totals` returns rows and `as_text` formats them. `548c73814985f975346cb646fab1b28414f125d1` and `58a78f27132f4f4b0d097594497b49d43f9f7b2f` print what existing functions return, which was nearly the only way left. `0f9b68e92a7f70bdb9b63ca65b393be251f317f8` and `20079848e10e618db38c95d7cb1589107484e3d3` parse rows or lines without opening a file, but `f1b1ac0f79690c0c02b7ea3d55ce7ac6c08a0846` and `8ff022a6a4853564eec6a4c2aba3751fb721e5e4` read the file inside the filter. One clear decision, so it's a question only.
5. **Bad input raises the built-in `ValueError`.** `0ff6392efdffccbbdfff7f42d2a5a2a691c6a02c` (moved in `db809d8b5e67ff98e5bb087fc284354503d3963b`), `0f9b68e92a7f70bdb9b63ca65b393be251f317f8`, and `20079848e10e618db38c95d7cb1589107484e3d3`. These are the same decisions as candidate 4. Choosing to refuse a bad row, and not skip it, is part of that candidate's question.
6. **Shared state in a module.** `98a008f2fe069aa714b0315bf82db8a8ba8f4325` only. One decision.
7. **Business numbers with no name,** such as 0.5, 1.2, 45, 48, and 24, in `0ff6392efdffccbbdfff7f42d2a5a2a691c6a02c`, `74ac4003ca5766efe801eb02427731cbb4794694`, `d72fe9c339bcc0b99dd9b913f5339ea9f7e3076e`, and `4c2ff29d999cca6b728e694823fa0d12110cafb1`. A missing name alone doesn't show that she chose to leave it out.

Kinds of choice with no pattern:

- **Tests:** Ines added none, and all three test files are Lee's (`5fb958b9f1f0ab7b2fa6a276b6295f36405e58ff`, `4482eceaf7f566b6b5b8ac979574b85393390bc0`, `f56a8fa31f0f14d6d5fe7bc3496fc769bceabadf`, `52bdd93298dea2518d907d1818c942f52cb065cc`). That doesn't show she chose not to test.
- **Names of lookup functions:** `find_route`, `find`, `port_code`, `passenger`, and `luggage_limit` follow no single form.

## Questions for Ines

Skip any line you like. A skipped line stays Unknown.

1. **Who made these decisions?** Were they all your own idea, with nothing requiring them? Name any that weren't.
   1. Unknown names: `664e0f571b4710c175e63b4dc6b2adca43fa74e1`, `d4dc7b151d4588a14af5ae6f108f3c562cf57047`, `140854c34cfb7de04b4200c5f66c109b8cab3de2`, `98a008f2fe069aa714b0315bf82db8a8ba8f4325`, and `_cabin` in `36040325e8b637fd26e748f7cd0d4a2c8c7a0f9d`
   2. Date as an argument: `74ac4003ca5766efe801eb02427731cbb4794694`, `99b6f9aae588dab8f240eb12952128c019f44d3a`, `4c2ff29d999cca6b728e694823fa0d12110cafb1`
   3. Units: `b94469bbfa42635ec85e00fb8809548b95b5e69f`, `d72fe9c339bcc0b99dd9b913f5339ea9f7e3076e` (both `duration_min` and `CROSSING`), `4c2ff29d999cca6b728e694823fa0d12110cafb1`
   4. Checks at parsing: `db809d8b5e67ff98e5bb087fc284354503d3963b`, `0f9b68e92a7f70bdb9b63ca65b393be251f317f8`, `20079848e10e618db38c95d7cb1589107484e3d3`
   5. Storage classes: `36243a9e881bfb724486295f3573102bf8f1ad0f`, `02f281275a7962cf62035d6f7c7926646a9c6d66`, `69c8031e574372fc60848549c843a6d90c112c0c`. Storage functions: `8918862addf7640d9e82ebcfb2eca8d7f7347546`, `f1b1ac0f79690c0c02b7ea3d55ce7ac6c08a0846`, `8ff022a6a4853564eec6a4c2aba3751fb721e5e4`
   6. Named conditions: `is_high_season` in `74ac4003ca5766efe801eb02427731cbb4794694`, `is_expired` in `99b6f9aae588dab8f240eb12952128c019f44d3a`, `is_long` in `d72fe9c339bcc0b99dd9b913f5339ea9f7e3076e`, and the inline limits in `4c2ff29d999cca6b728e694823fa0d12110cafb1`
2. **Storage:** you wrote classes until 2017 and functions from 2018. Which do you want now, and when would you still use the other? Is `VesselStore` a class on purpose?
3. **Checks at parsing:** Lee's agency import (`73088b1bb160e70d3a3568e8958b092e5b6b108a`) saves bookings without going through `parse_booking`, so bad guest counts can get in. Should the rule be "every way in must use the parser", or should the code that saves or prices also check? Should one bad row stop the whole file?
4. **Which files count as outside input?** Vessels, invoices, and bookings are loaded with no check (`02f281275a7962cf62035d6f7c7926646a9c6d66`, `f1b1ac0f79690c0c02b7ea3d55ce7ac6c08a0846`, `8918862addf7640d9e82ebcfb2eca8d7f7347546`). Is the date conversion in `58a78f27132f4f4b0d097594497b49d43f9f7b2f` part of the same idea?
5. **Unknown cabin:** why does the report (`36040325e8b637fd26e748f7cd0d4a2c8c7a0f9d`) turn an unknown cabin into `None`, when your other lookups raise an error?
6. **Unknown ticket or route:** `luggage_limit`, `pet_limit`, `price`, and `arrival` give a plain `KeyError` (`8ed1909d682a9fe3f217f7ed788091c0cb9b0a9c`, `236f6140a4a0ffd9cf358d0c40409a22dce77f35`, `0ff6392efdffccbbdfff7f42d2a5a2a691c6a02c`, `d72fe9c339bcc0b99dd9b913f5339ea9f7e3076e`). When is an error of its own worth adding?
7. **Units:** why does `CROSSING` (`d72fe9c339bcc0b99dd9b913f5339ea9f7e3076e`) not say that it holds minutes? Does the rule cover money too?
8. **Luggage and pet limits:** in `8ed1909d682a9fe3f217f7ed788091c0cb9b0a9c`, Lee suggested the table. Who chose the name `LUGGAGE_KG`? Was the pet table in `236f6140a4a0ffd9cf358d0c40409a22dce77f35` your own idea, or a reuse of his?
9. **Named conditions:** why are the 48 and 24 hour limits in `refund` (`4c2ff29d999cca6b728e694823fa0d12110cafb1`) inline?
10. **For candidates 1, 2, 3, 4, and 6, each on its own:** do you confirm it, narrow it, reject it, or defer it? What's your reason, does it still apply, when doesn't it, and did it come from the tools you had then?
11. **Low priority:** do you prefer any of these, or did they just happen: fixed data in dictionaries (`f6792972e53a9a58475248b31c58f98b704876de`, `0ff6392efdffccbbdfff7f42d2a5a2a691c6a02c`, `140854c34cfb7de04b4200c5f66c109b8cab3de2`), dictionaries for records (`db809d8b5e67ff98e5bb087fc284354503d3963b`, `0f9b68e92a7f70bdb9b63ca65b393be251f317f8`, `20079848e10e618db38c95d7cb1589107484e3d3`), formatting kept apart from calculation (`36040325e8b637fd26e748f7cd0d4a2c8c7a0f9d`), or shared state in a module (`98a008f2fe069aa714b0315bf82db8a8ba8f4325`)?

## Every commit opened

| Commit | What it holds |
| --- | --- |
| `f6792972e53a9a58475248b31c58f98b704876de` | ROUTES dictionary; `find_route` returned None (replaced in `664e0f571b4710c175e63b4dc6b2adca43fa74e1`) |
| `548c73814985f975346cb646fab1b28414f125d1` | Thin command line over `find_route` |
| `f6fc337e578f461e1c96720a42cf9915f47ab4d9` | Lee: timetable |
| `664e0f571b4710c175e63b4dc6b2adca43fa74e1` | Candidate 1, for |
| `d2b9328a51dab8af61906559eda8673f56bd8e50` | Lee: shows departures after `find_route` |
| `36243a9e881bfb724486295f3573102bf8f1ad0f` | Candidate 5, class; no check on load or save |
| `21a2fe5b18930a22b1aa8f956af48886b444736a` | No choice: Lee, install text |
| `0ff6392efdffccbbdfff7f42d2a5a2a691c6a02c` | Check inside `price` (replaced in `db809d8b5e67ff98e5bb087fc284354503d3963b`); `weight` with no unit (replaced in `b94469bbfa42635ec85e00fb8809548b95b5e69f`); BASE dictionary |
| `b94469bbfa42635ec85e00fb8809548b95b5e69f` | Candidate 3, for |
| `817ae540ee4fb06ad9f733409e4fd2d98cd87594` | Lee: opening hours |
| `74ac4003ca5766efe801eb02427731cbb4794694` | Candidates 2 and 6, for |
| `db809d8b5e67ff98e5bb087fc284354503d3963b` | Candidate 4, for; default weight of 0 |
| `8ed1909d682a9fe3f217f7ed788091c0cb9b0a9c` | Lee's idea of a table; `LUGGAGE_KG` name in doubt |
| `aafad2398a220f497f531aa014bcccb27b8b2695` | Lee: sorts by hour only |
| `02f281275a7962cf62035d6f7c7926646a9c6d66` | Candidate 5, class; `find` returned {} (replaced in `d4dc7b151d4588a14af5ae6f108f3c562cf57047`) |
| `14580d54a7cc40d5b45cb4064f917cbf42369275` | No choice: Lee, changelog |
| `d4dc7b151d4588a14af5ae6f108f3c562cf57047` | Candidate 1, for |
| `7fbcd5b705e57ae81b6853848a52d770d5287939` | Lee: `wind_knots` name and weather notice |
| `2170045109e49530ed982af76d5378a03a654d9d` | Lee: project rules for black and snake_case |
| `3aa199fb30a226b476839edfbad755d55ebd39b7` | No choice: required formatting, quotes only |
| `36040325e8b637fd26e748f7cd0d4a2c8c7a0f9d` | Candidate 1, against (`_cabin`); calculation apart from formatting |
| `0f9b68e92a7f70bdb9b63ca65b393be251f317f8` | Candidate 4, for; money with no currency |
| `774db4850e1ef5bbfe38fa815daa582ac66dd054` | Lee: group discount |
| `69c8031e574372fc60848549c843a6d90c112c0c` | Candidate 5, class; reuses `parse_fare` |
| `5fb958b9f1f0ab7b2fa6a276b6295f36405e58ff` | Lee: timetable test |
| `99b6f9aae588dab8f240eb12952128c019f44d3a` | Candidates 2 and 6, for |
| `4482eceaf7f566b6b5b8ac979574b85393390bc0` | No choice: Lee, corrects one departure time and its test |
| `d72fe9c339bcc0b99dd9b913f5339ea9f7e3076e` | Candidate 3, for and against; candidate 6, for |
| `236f6140a4a0ffd9cf358d0c40409a22dce77f35` | Pet table, possibly a reuse of Lee's idea; plain KeyError |
| `140854c34cfb7de04b4200c5f66c109b8cab3de2` | Candidate 1, for |
| `dd952b48319905eea4e0f28b9503417dd32c97f9` | Lee: parking returns 0 for an unknown port |
| `5afb6aab9badfa52d8e38b2b2220549027de0580` | No choice: Lee, changelog |
| `8918862addf7640d9e82ebcfb2eca8d7f7347546` | Candidate 5, functions |
| `278304d1a73de96c6fe350b83390e45a41ad5f97` | Lee: cancelling returns a changed copy |
| `58a78f27132f4f4b0d097594497b49d43f9f7b2f` | Other half of candidate 2; possible candidate 4 |
| `20079848e10e618db38c95d7cb1589107484e3d3` | Candidate 4, for |
| `f56a8fa31f0f14d6d5fe7bc3496fc769bceabadf` | Lee: cancel test |
| `60b3606575f3743416c3bae79fdbb912c30b8f46` | Lee: crossing time as text |
| `a98343f4434695ab90f4b42fe61041fe1089cef0` | Copy of `b94469bbfa42635ec85e00fb8809548b95b5e69f` |
| `ec72635cf41225dd3cbcea59ed833f59d8ee4f79` | Copy of `d72fe9c339bcc0b99dd9b913f5339ea9f7e3076e` |
| `f1b1ac0f79690c0c02b7ea3d55ce7ac6c08a0846` | Candidate 5, functions; no check on load |
| `8ff7cd2a6f49d13494260709d120639ad9665f3b` | Lee: translated notices |
| `4c2ff29d999cca6b728e694823fa0d12110cafb1` | Candidates 2 and 3, for; candidate 6, against |
| `7c769fafd9fb5c6e9cdc33b635d4c10391c6a472` | No choice: Lee, licence |
| `98a008f2fe069aa714b0315bf82db8a8ba8f4325` | Candidate 1, for; module-level state |
| `d13c9084a485161515d0270e48079b81af9a8df7` | Lee: wind limits |
| `8ff022a6a4853564eec6a4c2aba3751fb721e5e4` | Candidate 5, functions |
| `52bdd93298dea2518d907d1818c942f52cb065cc` | Lee: crossing text test |
| `8c6279a5d7d71b09cf044d2448434ccf77d3ee2c` | No choice: Lee, changelog |
| `73088b1bb160e70d3a3568e8958b092e5b6b108a` | Lee: agency import that skips `parse_booking` |
