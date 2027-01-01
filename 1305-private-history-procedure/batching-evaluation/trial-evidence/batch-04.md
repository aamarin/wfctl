# Batch 04

### 40 ec72635cf41225dd3cbcea59ed833f59d8ee4f79
Author: Ines Duarte. Date: 2018-02-12. Message: "crossing"
Files: ferry/crossing.py (new: CROSSING, arrival, is_long)
What the code does now: `CROSSING` maps each route code to a number of minutes. `arrival(departs_min, route)` looks the duration up with `CROSSING[route]` and returns the departure plus the duration, both in minutes. An unknown route gives a plain KeyError from the lookup, and neither function checks its input. `is_long(duration_min)` is true above 45, which is written in the function with no name. Nothing in the project calls this file at this commit. `commits.tsv` gives this commit the same patch ID as 28.
Decisions:
- 40.1 Problem: how to name a time value. Chose: the unit in the name, `departs_min` and `duration_min`. Alternative: in the same project, timetable.py holds times as 'HH:MM' strings with no unit in the name (`DEPARTURES`, `departures`), and the table in this file is named `CROSSING` with no unit. Shown by: crossing.py. Required by: nothing seen; the files with the project's rules aren't on this line. Reason recorded: none. Credited to: Ines Duarte, by the commit's author.
- 40.2 Problem: what to do with a route that isn't in the table. Chose: index the dict directly, so Python raises KeyError. Alternative: `find_route` in routes.py checks the code first and raises `UnknownRoute`. Shown by: `CROSSING[route]` in `arrival`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 40.3 Problem: how to represent the departure and arrival times. Chose: numbers of minutes, added together. Alternative: 'HH:MM' strings, as in timetable.py. Shown by: `arrival`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 40.4 Problem: how `arrival` gets its departure time. Chose: the caller passes it in, and the function only returns a value. Alternative: none seen. Shown by: `arrival`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 40.5 Problem: where the limit for a long crossing lives. Chose: the number 45 inside `is_long`, and the function takes a duration rather than a route. Alternative: a named value at the top of the module, as `CROSSING` is in this file. Shown by: `is_long`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 40.6 Problem: where the crossing durations live. Chose: a new module with its own table keyed by route code. Alternative: none seen; price.py and timetable.py already keep a table of their own in the same way. Shown by: crossing.py. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
End of 40

### 41 f1b1ac0f79690c0c02b7ea3d55ce7ac6c08a0846
Author: Ines Duarte. Date: 2019-05-06. Message: "invoices"
Files: ferry/invoices.py (new: load_invoices, invoices_for)
What the code does now: `load_invoices(path)` opens the JSON file it's given and returns the parsed content. `invoices_for(path, customer)` loads the file again on each call and returns the invoices whose "customer" equals the one given, or an empty list when none match. A missing file, bad JSON, or an invoice with no "customer" key raises Python's own error, and nothing is checked. The path comes from the caller, and nothing in the project calls this file yet.
Decisions:
- 41.1 Problem: how to structure reading from a JSON file. Chose: two plain functions that take the path. Alternative: a class that keeps the path, `VesselStore` in vessels.py and `FareStore` in fare_store.py at this commit; bookings.py uses plain functions. Shown by: invoices.py. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, by the commit's author.
- 41.2 Problem: what to return when nothing matches. Chose: an empty list, from a filter. Alternative: `VesselStore.find` in vessels.py raises `UnknownVessel`, though it looks for one item; `FareStore.for_route` filters to a list as this does. Shown by: `invoices_for`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 41.3 Problem: what to do with invoice data that is missing a field or malformed. Chose: index `i["customer"]` directly and return the rows as loaded, with no check. Alternative: `FareStore.all` passes each row through `parse_fare`, which checks the amount. Shown by: both functions. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 41.4 Problem: how the filter gets its data. Chose: `invoices_for` takes the path and loads the file itself. Alternative: a function that takes the loaded rows, as `by_week(bookings)` in report.py and `usable(vouchers, today)` in vouchers.py do. Shown by: `invoices_for`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 41.5 Problem: what to call the functions. Chose: `load_invoices` and `invoices_for`. Alternative: `all` and `for_route` in fare_store.py, where the class name says what they hold. Shown by: invoices.py. Required by: flake8 requires only the snake_case style. Reason recorded: none. Credited to: Ines Duarte.
End of 41

### 42 8ff7cd2a6f49d13494260709d120639ad9665f3b
Author: Lee Okafor. Date: 2019-06-10. Message: "Translate the notices"
Files: ferry/weather.py (new NOTICES, changed notice)
What the code does now: `NOTICES` holds the cancellation text in English and Portuguese. `notice(wind_knots, language="en")` returns the text for that language when the wind is above 35 knots, and an empty string otherwise. An unknown language gives a plain KeyError, and only when the wind is above the limit, since the table isn't read below it. The wind speed is passed in with its unit in the name, as before this commit, and 35 stays inside the function.
Decisions:
- 42.1 Problem: where the translated texts live. Chose: a table in the module, keyed by language code. Alternative: the removed code had the text inside the function. Shown by: `NOTICES`. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor, by the commit's author.
- 42.2 Problem: how the function learns the language. Chose: an argument that defaults to "en", so callers that pass only the wind still work. Alternative: none seen. Shown by: the signature of `notice`. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor.
- 42.3 Problem: what to do with a language that isn't in the table. Chose: index the dict directly, which raises KeyError. Alternative: `spaces` in parking.py uses `.get` with a default, and `port_code` in ports.py raises its own `UnknownPort`. Shown by: `NOTICES[language]`. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor.
End of 42

### 43 4c2ff29d999cca6b728e694823fa0d12110cafb1
Author: Ines Duarte. Date: 2019-07-08. Message: "refunds"
Files: ferry/refunds.py (new: refund)
What the code does now: `refund(booking, now)` works out the hours between `now` and `booking["departs_at"]`. It returns the whole `booking["paid"]` at 48 hours or more, half of it at 24 or more, and 0 below that, including after the departure. The current time is passed in and the function never reads a clock. It subtracts the two values and calls `total_seconds()`, so both have to be datetimes, and a missing key or a wrong type raises Python's own error. It changes nothing in the booking, and nothing in the project calls it yet.
Decisions:
- 43.1 Problem: where the current time comes from. Chose: the caller passes `now`. Alternative: reading the clock in the code, as `main` in voucher_cli.py does with `date.today()` before it passes the date on; `price` and `usable` also take `today` as an argument. Shown by: the signature of `refund`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, by the commit's author.
- 43.2 Problem: what to call the time value. Chose: `hours_left`, with the unit in the name. Alternative: `start` and `end` in hours.py are hours with no unit in the name. Shown by: `hours_left`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 43.3 Problem: how to write the refund steps. Chose: early returns, with the limits 48 and 24 and the half written in the function. Alternative: a table at the top of the module, as in limits.py and crossing.py. Shown by: `refund`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 43.4 Problem: what to do with a departure that has passed. Chose: it falls through to 0, like any time under 24 hours, with no error and no separate case. Alternative: none seen. Shown by: the last line of `refund`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 43.5 Problem: what the function does with the refund. Chose: return the amount and leave the booking as it is. Alternative: `cancel` in cancel.py returns a new dict with the changed fields. Shown by: `refund`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 43.6 Problem: whether to check the booking's fields. Chose: read `departs_at` and `paid` directly, with no check. Alternative: `parse_booking` in parse.py and `parse_fare` in fares.py check values when they build a record. Shown by: `refund`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
End of 43

### 44 7c769fafd9fb5c6e9cdc33b635d4c10391c6a472
Author: Lee Okafor. Date: 2019-08-12. Message: "Add a licence"
Files: LICENSE (new)
What the code does now: no code changes. The new file names the MIT License and a 2019 copyright for Ines Duarte and Lee Okafor.
Decisions: none about code. It picks a license, and shows nothing about how the code is written.
End of 44

### 45 98a008f2fe069aa714b0315bf82db8a8ba8f4325
Author: Ines Duarte. Date: 2019-09-09. Message: "passengers"
Files: ferry/passengers.py (new: PASSENGERS, UnknownPassenger, add_passenger, passenger)
What the code does now: `PASSENGERS` is an empty dict in the module, and `add_passenger(number, name)` writes into it, so the data lasts only as long as the program and every caller shares it. Adding a number that's already there replaces the name without an error, and neither value is checked. `passenger(number)` raises `UnknownPassenger`, a kind of `LookupError` that carries the number, when the number isn't there, and returns the name otherwise. Nothing in the project calls this file yet.
Decisions:
- 45.1 Problem: what to do when a passenger isn't found. Chose: check first, and raise an error type of its own. Alternative: `spaces` in parking.py returns a default, `_cabin` in report.py returns None, and `arrival` in crossing.py lets KeyError through. `port_code`, `find_route`, and `VesselStore.find` raise their own error as this does. Shown by: `passenger`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, by the commit's author.
- 45.2 Problem: where the passengers are kept. Chose: a dict in the module that functions change. Alternative: a JSON file whose path is passed in, as in bookings.py and invoices.py, or a class, as in vessels.py. Shown by: `PASSENGERS` and `add_passenger`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 45.3 Problem: what to do with a number that's already used. Chose: replace the name, with no check. Alternative: none seen. Shown by: `add_passenger`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 45.4 Problem: whether to check the number and the name. Chose: store them as given. Alternative: `parse_manifest` in manifest.py refuses an empty name or a seat that isn't a number. Shown by: `add_passenger`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 45.5 Problem: what the base of the error is. Chose: `LookupError`. Alternative: none seen; `UnknownRoute`, `UnknownPort`, and `UnknownVessel` use the same base. Shown by: `UnknownPassenger`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
End of 45

### 46 d13c9084a485161515d0270e48079b81af9a8df7
Author: Lee Okafor. Date: 2019-10-14. Message: "Wind limits per vessel"
Files: ferry/wind.py (new: MAX_KNOTS, can_sail)
What the code does now: `MAX_KNOTS` maps a vessel's name to its wind limit. `can_sail(vessel, wind_knots)` is true when the wind is at or below that limit. An unknown vessel gives a plain KeyError. The wind is passed in and isn't checked, and both names say knots. `notice` in weather.py still uses its own 35 for every vessel.
Decisions:
- 46.1 Problem: where the limits live. Chose: a table in the module, keyed by vessel name. Alternative: a number inside the function, as 35 is in `notice` in weather.py, or the vessel records that `VesselStore` reads from a file. Shown by: `MAX_KNOTS`. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor, by the commit's author.
- 46.2 Problem: what to do with an unknown vessel. Chose: index the dict directly, which raises KeyError. Alternative: `VesselStore.find` in vessels.py raises `UnknownVessel` for the same kind of value. Shown by: `can_sail`. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor.
- 46.3 Problem: what to call the wind values. Chose: the unit in both names, `MAX_KNOTS` and `wind_knots`. Alternative: none seen; weather.py already uses `wind_knots`. Shown by: wind.py. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor.
End of 46

### 47 8ff022a6a4853564eec6a4c2aba3751fb721e5e4
Author: Ines Duarte. Date: 2019-11-11. Message: "fares file"
Files: ferry/fare_store.py (removed class FareStore with __init__, all, for_route; new load_fares, fares_for)
What the code does now: `load_fares(path)` opens a CSV file and passes each row through `parse_fare` from fares.py, which refuses an amount of zero or less, so a bad row raises an error while loading. `fares_for(path, route)` loads the file again on each call and returns the fares for that route, or an empty list. The results are the same as the removed class gave. The caller now passes the path to each call, where the class kept it from `__init__`. No other file in the project used `FareStore`.
Decisions:
- 47.1 Problem: how to structure reading the fares file. Chose: two plain functions that take the path, and the class removed. Alternative: the removed `FareStore` class, which kept the path; `VesselStore` in vessels.py is still a class. Shown by: the diff of fare_store.py. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, by the commit's author.
- 47.2 Problem: what to call the functions. Chose: `load_fares` and `fares_for`. Alternative: the removed names `all` and `for_route`. Shown by: the diff. Required by: flake8 requires only the snake_case style. Reason recorded: none. Credited to: Ines Duarte.
- 47.3 Problem: where a fare row is checked. Chose: keep `parse_fare` inside the load, so what's returned has been checked. Alternative: none seen; the removed code did the same. Shown by: `load_fares`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte for keeping it; the check itself is from an earlier commit.
End of 47

### 48 52bdd93298dea2518d907d1818c942f52cb065cc
Author: Lee Okafor. Date: 2020-01-13. Message: "Test the crossing text"
Files: tests/test_crossing.py (new: test_as_text)
What the code does now: one test calls `as_text(65)` from ferry/crossing.py directly and expects "1h 05m". It covers a duration above an hour with a one-digit number of minutes. It needs no file, clock, or stand-in. The code under test doesn't change.
Decisions:
- 48.1 Problem: what to test, and how. Chose: one direct call with a plain value, comparing the whole text. Alternative: none seen. Shown by: `test_as_text`. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor, by the commit's author.
End of 48

### 49 8c6279a5d7d71b09cf044d2448434ccf77d3ee2c
Author: Lee Okafor. Date: 2020-02-10. Message: "Changelog for 1.6"
Files: CHANGELOG.md (new section 1.6)
What the code does now: no code changes. The changelog gets a 1.6 section that lists refunds and invoices.
Decisions: none. It only lists changes made in earlier commits.
End of 49

### 50 73088b1bb160e70d3a3568e8958b092e5b6b108a
Author: Lee Okafor. Date: 2020-03-09. Message: "Import bookings from the agency"
Files: ferry/agency.py (new: import_agency)
What the code does now: `import_agency(source, path)` reads the agency's CSV file and adds each row to the bookings file through `add_booking`, which reads and rewrites the whole file for each row. It converts the guests to a whole number and the weight to a decimal one, and an empty weight becomes 0. A row with text that isn't a number raises an error, and the rows before it stay saved. It doesn't call `parse_booking` in parse.py, so it saves a booking with 0 or fewer guests, which `parse_booking` refuses. `add_booking` checks nothing, and `price` in price.py doesn't check the guests either. Nothing in the project calls `import_agency` yet.
Decisions:
- 50.1 Problem: how to check a booking that comes from outside. Chose: convert the types only, with no check on the number of guests. Alternative: `parse_booking` in parse.py raises ValueError below 1 guest and builds a dict with the same three fields. Shown by: `import_agency`. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor, by the commit's author.
- 50.2 Problem: what to do with an empty weight. Chose: treat it as 0. Alternative: `parse_booking` uses 0 only when the weight is missing, and an empty one raises an error there. Shown by: `float(row["weight"] or 0)`. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor.
- 50.3 Problem: how to save the rows. Chose: one `add_booking` call for each row as it's read. Alternative: none seen. Shown by: the loop. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor.
- 50.4 Problem: how to structure the import. Chose: one plain function that takes both paths. Alternative: `VesselStore` in vessels.py is a class that keeps its path. Shown by: `import_agency`. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor.
- 50.5 Problem: how to explain the file's format. Chose: a docstring saying that the agency sends one row for each booking. Alternative: none seen. Shown by: the docstring. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor.
End of 50

Batch complete: 11 of 11
