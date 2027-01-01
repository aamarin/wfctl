# Batch 03

### 27 4482eceaf7f566b6b5b8ac979574b85393390bc0
Author: Lee Okafor. Date: 2018-01-15. Message: "Fix the south timetable"
Files: ferry/timetable.py (the `DEPARTURES` constant); tests/test_timetable.py (`test_sorted`)
What the code does now: `DEPARTURES` is a module-level dict from route name to a list of "HH:MM" strings, and the last south departure is now "17:00" instead of "16:45". `departures(route)`, not changed here, returns the route's times sorted by the hour number only, and raises `KeyError` for an unknown route, since it indexes the dict directly. The test's expected list was changed to match.
Decisions: none. It corrects a timetable value, and the history shows no other way to handle it.
End of 27

### 28 d72fe9c339bcc0b99dd9b913f5339ea9f7e3076e
Author: Ines Duarte. Date: 2018-02-12. Message: "crossing"
Files: ferry/crossing.py (new: the `CROSSING` constant, `arrival`, `is_long`)
What the code does now: `CROSSING` is a module-level dict from route name to a whole number (north 55, south 25). `arrival(departs_min, route)` looks up the number, calls it `duration_min`, and returns `departs_min + duration_min`, so the caller passes the departure and no clock is read. An unknown route raises a bare `KeyError`, and nothing checks the departure or wraps a result past the end of the day. `is_long(duration_min)` returns whether the duration is above a literal 45. The constant's name carries no unit, and the parameters and the local do. No test was added.
Decisions:
- 28.1 Problem: what the names of the time values tell the reader. Chose: the unit in the name, `departs_min` and `duration_min`. Alternative: a name without the unit, seen in this commit's own constant `CROSSING`, and in `amount` in ferry/fares.py and `"valid_until"` in ferry/vouchers.py at this commit. Shown by: the code of `arrival` and `is_long`. Required by: nothing seen (the linter's rule covers snake_case, not units). Reason recorded: none. Credited to: Ines Duarte, as author.
- 28.2 Problem: the name of the table of crossing times. Chose: `CROSSING`, with no unit. Alternative: a unit in the constant's name, as in `LUGGAGE_KG` in ferry/limits.py at this commit. Shown by: the constant. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, as author.
- 28.3 Problem: a route that isn't in the table. Chose: index the dict, so a bare `KeyError` is raised. Alternative: a named error, as `find_route` raises `UnknownRoute` in ferry/routes.py at this commit. Shown by: `CROSSING[route]` in `arrival`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, as author.
- 28.4 Problem: how the crossing times are kept. Chose: a dict in the module. Alternative: a file read by a store class, as in ferry/vessels.py and ferry/fare_store.py at this commit. Shown by: `CROSSING`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, as author.
- 28.5 Problem: how `is_long` gets the duration. Chose: it takes the number of minutes. Alternative: take the route and look it up, as `arrival` does in this commit. Shown by: the signature of `is_long`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, as author.
End of 28

### 29 236f6140a4a0ffd9cf358d0c40409a22dce77f35
Author: Ines Duarte. Date: 2018-03-05. Message: "pet limits"
Files: ferry/limits.py (adds the `PETS` constant and `pet_limit`)
What the code does now: `PETS` is a module-level dict from ticket type to a whole number (foot 1, bike 0, car 3). `pet_limit(ticket)` indexes it directly, so an unknown ticket raises a bare `KeyError`, and a bike ticket returns 0 from its own entry. It has the same shape as `LUGGAGE_KG` and `luggage_limit` above it in the file. `LUGGAGE_KG` names a unit, and `PETS` holds counts and names none. No test was added.
Decisions:
- 29.1 Problem: how to tell the ticket types apart. Chose: a dict keyed by ticket type, with a one-line lookup function. Alternative: a conditional in the function, the form `price` uses for the season in ferry/price.py before this commit. Shown by: `PETS` and `pet_limit`. Required by: nothing seen. It repeats the form of the luggage limit already in the file. Reason recorded: none. Credited to: Ines Duarte, as author.
- 29.2 Problem: a ticket type that isn't in the table. Chose: index the dict, so a bare `KeyError` is raised. Alternative: a named error, as `find_route` raises in ferry/routes.py, or `.get`, as `_cabin` uses in ferry/report.py, both before this commit. Shown by: `PETS[ticket]`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, as author.
- 29.3 Problem: a ticket type that allows no pets. Chose: an explicit entry of 0 for "bike". Alternative: none seen. Shown by: `"bike": 0`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, as author.
- 29.4 Problem: where the pet limits go. Chose: a second table and function beside the luggage limit in ferry/limits.py. Alternative: a new module, as most other subjects have in ferry/ before this commit. Shown by: the file changed. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, as author.
End of 29

### 30 140854c34cfb7de04b4200c5f66c109b8cab3de2
Author: Ines Duarte. Date: 2018-04-09. Message: "ports"
Files: ferry/ports.py (new: the `PORTS` constant, `UnknownPort`, `port_code`)
What the code does now: `PORTS` is a module-level dict from port name to a three-letter code. `port_code(name)` checks whether the name is in the dict, raises `UnknownPort(name)` if it isn't, and otherwise returns the code. `UnknownPort` is an empty subclass of `LookupError`, defined in the same module. The names say "name" for the input and "code" for the result. No test was added, and nothing calls the function in this commit.
Decisions:
- 30.1 Problem: a port name that isn't in the table. Chose: raise an error of its own, `UnknownPort`, carrying the name. Alternative: a bare `KeyError` from indexing the dict, as `is_open` does with port names in ferry/hours.py and `pet_limit` does in ferry/limits.py before this commit, or `None` from `.get`, as `_cabin` does in ferry/report.py. Shown by: the check and the raise in `port_code`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, as author.
- 30.2 Problem: what kind of error it is. Chose: a subclass of `LookupError`, separate from the ones for routes and vessels. Alternative: `ValueError`, as ferry/parse.py and ferry/fares.py raise, or one shared error. No shared error was seen in the project. Shown by: `class UnknownPort(LookupError)`. Required by: nothing seen. It has the form of `UnknownRoute` in ferry/routes.py and `UnknownVessel` in ferry/vessels.py. Reason recorded: none. Credited to: Ines Duarte, as author.
- 30.3 Problem: how to tell ports apart. Chose: a dict from name to code in the module. Alternative: a file read by a store class, as in ferry/vessels.py. Shown by: `PORTS`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, as author.
End of 30

### 31 dd952b48319905eea4e0f28b9503417dd32c97f9
Author: Lee Okafor. Date: 2018-05-14. Message: "Say which ports have parking"
Files: ferry/parking.py (new: the `PARKING` constant, `spaces`)
What the code does now: `PARKING` is a module-level dict from port name to a whole number (Porto 120, Faro 40). `spaces(port)` returns the number, and returns 0 for a port that isn't in the dict, so a misspelled port and a port with no parking give the same answer. Nothing is raised and nothing is checked. The function is named for what it counts. No test was added, and nothing calls the function in this commit.
Decisions:
- 31.1 Problem: a port that isn't in the table. Chose: return 0, using `.get(port, 0)`. Alternative: raise `UnknownPort`, as `port_code` does in ferry/ports.py at this commit, or a bare `KeyError` from indexing, as `is_open` does in ferry/hours.py, or `None`, as `_cabin` does in ferry/report.py. Shown by: the body of `spaces`. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor, as author.
- 31.2 Problem: ports that have no parking. Chose: leave them out of the table. "Ilha" and "Culatra" are in `PORTS` at this commit and not in `PARKING`. Alternative: an explicit entry of 0, as `PETS` has for "bike" in ferry/limits.py at this commit. Shown by: `PARKING`. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor, as author.
- 31.3 Problem: how the numbers are kept. Chose: a dict in a new module of its own. Alternative: a field beside the code in ferry/ports.py, which already has a table keyed by port. Shown by: the new file. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor, as author.
End of 31

### 32 5afb6aab9badfa52d8e38b2b2220549027de0580
Author: Lee Okafor. Date: 2018-06-11. Message: "Changelog for 1.4"
Files: CHANGELOG.md
What the code does now: no code changes. The changelog gets a "1.4" heading with two entries, pet limits and port codes, and the entries that were there move under "Earlier".
Decisions: none. It changes only the changelog, and holds no choice about the code.
End of 32

### 33 8918862addf7640d9e82ebcfb2eca8d7f7347546
Author: Ines Duarte. Date: 2018-09-03. Message: "bookings file"
Files: ferry/bookings.py (removes the class `BookingStore` with `all` and `add`; adds `load_bookings` and `add_booking`)
What the code does now: `load_bookings(path)` opens the file and returns the parsed JSON. `add_booking(path, booking)` loads every row, appends the booking, and writes the whole file back. The caller passes the path on each call, and nothing is kept between calls. A missing or malformed file raises Python's own error, and the booking isn't checked, as before this change. The steps inside each function are the same as in the removed methods. No test was added or changed, and ferry/cli.py doesn't use this file.
Decisions:
- 33.1 Problem: how the code that reads and writes the bookings file is arranged. Chose: two module functions. Alternative: the class `BookingStore`, which this commit removes. `VesselStore` in ferry/vessels.py and `FareStore` in ferry/fare_store.py are still classes of that form at this commit. Shown by: the whole change. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, as author.
- 33.2 Problem: where the path comes from. Chose: a parameter of each function. Alternative: state held on an object, `self.path`, in the removed code. Shown by: both signatures. Required by: nothing seen. It may follow from 33.1, since a function has no object to hold the path. Reason recorded: none. Credited to: Ines Duarte, as author.
- 33.3 Problem: what the functions are called. Chose: `load_bookings` and `add_booking`, which name the thing they work on. Alternative: `all` and `add`, the removed method names. Shown by: the two names. Required by: nothing seen (the linter's rule covers snake_case, not the words). It may follow from 33.1, since the class name carried "Booking" before. Reason recorded: none. Credited to: Ines Duarte, as author.
End of 33

### 34 278304d1a73de96c6fe350b83390e45a41ad5f97
Author: Lee Okafor. Date: 2018-10-08. Message: "Cancel a sailing"
Files: ferry/cancel.py (new: `cancel`)
What the code does now: `cancel(sailing, reason)` returns a new dict with everything in `sailing`, plus `status` set to "cancelled" and `reason` set to the given reason. The dict that was passed in isn't changed. Nothing is checked, so an empty reason, or a sailing that was already cancelled, is accepted and its old reason is replaced in the copy. No time is recorded and no file is written. No test was added, and nothing calls the function in this commit.
Decisions:
- 34.1 Problem: how the cancelled sailing gets back to the caller. Chose: a new dict, with the input left as it was. Alternative: change the dict in place. No code that changes a passed-in record was seen in the files read at this commit, so none seen. Shown by: `{**sailing, ...}`. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor, as author.
- 34.2 Problem: an empty reason, or a sailing already cancelled. Chose: no check. Alternative: raise `ValueError` on a bad value, as `parse_booking` does in ferry/parse.py and `parse_fare` does in ferry/fares.py at this commit. Shown by: the body, which has only the return. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor, as author.
- 34.3 Problem: how the state of a sailing is shown. Chose: a text value, "cancelled", under `status`. Alternative: none seen. Shown by: the dict. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor, as author.
End of 34

### 35 58a78f27132f4f4b0d097594497b49d43f9f7b2f
Author: Ines Duarte. Date: 2018-11-12. Message: "check vouchers from the command line"
Files: ferry/voucher_cli.py (new: `main`)
What the code does now: `main()` reads the path from `sys.argv[1]`, loads the JSON, turns each `valid_until` text into a date by changing the loaded dicts in place, and prints the code of each voucher that `usable` returns. It reads the clock here, with `date.today()`, and passes the date to `usable(vouchers, today)` in ferry/vouchers.py, which reads no clock. A missing argument, a missing file, a missing key, or a date in the wrong form raises Python's own error and nothing catches it. No test was added.
Decisions:
- 35.1 Problem: where today's date is read. Chose: in `main`, and passed to `usable`. Alternative: none seen in this commit or the files it uses. `usable` already required a `today` argument before this commit, so some caller had to supply it. Shown by: `usable(vouchers, date.today())`. Required by: the existing signature of `usable`, which is the project's own code. Reason recorded: none. Credited to: Ines Duarte, as author.
- 35.2 Problem: where the text dates become dates. Chose: in `main`, right after loading and before any voucher is checked. Alternative: in a parsing function in a module, as `parse_booking` in ferry/parse.py and `parse_fare` in ferry/fares.py do for their input at this commit. Shown by: the first loop. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, as author.
- 35.3 Problem: bad input, such as a missing argument or a malformed date. Chose: no handling, so Python's own error is raised. Alternative: check and raise an error with a message, as `parse_booking` and `parse_fare` do. Shown by: the body of `main`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, as author.
- 35.4 Problem: where the command goes. Chose: a new module with its own `main`. Alternative: add it to ferry/cli.py, which already holds a command at this commit. Shown by: the new file. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, as author.
- 35.5 Problem: where the voucher file is read. Chose: inside `main`. Alternative: a function of its own, as `load_bookings` in ferry/bookings.py, or a store class, as in ferry/vessels.py, both at this commit. Shown by: the `with open` in `main`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, as author.
- 35.6 Problem: how the converted date is kept. Chose: replace the text in the loaded dict. Alternative: build a new dict, as `cancel` does in ferry/cancel.py at this commit. Shown by: `voucher["valid_until"] = ...`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, as author.
End of 35

### 36 20079848e10e618db38c95d7cb1589107484e3d3
Author: Ines Duarte. Date: 2018-12-10. Message: "manifest"
Files: ferry/manifest.py (new: `parse_manifest`, `seats_taken`, `free_seats`)
What the code does now: `parse_manifest(lines)` takes the lines rather than a path, splits each on a comma, and raises `ValueError` with the line in the message when the name is empty or the seat isn't digits; a line without exactly one comma raises Python's own `ValueError` from the unpacking. It returns dicts with `name` and a whole-number `seat`, and the first bad line stops the whole parse. `seats_taken(people)` returns the set of seats, and `free_seats(people, capacity)` returns the seats from 1 to `capacity` that aren't taken, sorted; neither checks its input again. Seat 0, a seat above the capacity, and two people in one seat are all let through without an error, no clock or file is read, and no test was added.
Decisions:
- 36.1 Problem: where the manifest's input is checked. Chose: in `parse_manifest`, with no check in `seats_taken` or `free_seats`. Alternative: none seen for checking inside the functions that use the values. Shown by: the `if` and `raise` in `parse_manifest`, and the two functions after it. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, as author.
- 36.2 Problem: what happens on a bad line. Chose: raise `ValueError` and stop. Alternative: a default value, as `spaces` returns 0 in ferry/parking.py and `parse_booking` uses 0 for a missing weight in ferry/parse.py, both before this commit. Shown by: the `raise`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, as author.
- 36.3 Problem: what the error says. Chose: the bad line itself, in the message. Alternative: a fixed message, such as "no guests" in ferry/parse.py and "fare must be above zero" in ferry/fares.py, both before this commit. Shown by: `f"bad line: {line!r}"`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, as author.
- 36.4 Problem: how the work is divided. Chose: three functions, one that parses, one that gives the taken seats, and one that gives the free seats using the second. Alternative: none seen. Shown by: the three functions. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, as author.
- 36.5 Problem: what the parser is given. Chose: the lines. Alternative: a path that the function opens, as `load_bookings(path)` does in ferry/bookings.py before this commit. Shown by: the signature of `parse_manifest`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, as author.
- 36.6 Problem: a seat outside the capacity, or taken twice. Chose: no check. Alternative: none seen. Shown by: `parse_manifest` has no capacity to compare with, and `seats_taken` returns a set, which hides a repeat. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte, as author.
End of 36

### 37 f56a8fa31f0f14d6d5fe7bc3496fc769bceabadf
Author: Lee Okafor. Date: 2019-01-21. Message: "Test cancelling"
Files: tests/test_cancel.py (new: `test_cancel`)
What the code does now: one test calls `cancel` from ferry/cancel.py with a small dict and a reason, and checks only that `status` is "cancelled". It doesn't check that the reason is kept, or that the dict passed in is left as it was. It uses no file, clock, or stand-in object. The code under test isn't changed.
Decisions:
- 37.1 Problem: what the test of `cancel` checks. Chose: the `status` value only. Alternative: compare the whole result, as `test_sorted` in tests/test_timetable.py compares the whole list (seen in commit 27 of this batch). Shown by: the one assertion. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor, as author.
End of 37

### 38 60b3606575f3743416c3bae79fdbb912c30b8f46
Author: Lee Okafor. Date: 2019-02-18. Message: "Show the crossing time"
Files: ferry/crossing.py (adds `as_text`)
What the code does now: `as_text(duration_min)` turns a number of minutes into text such as "0h 55m", with the minutes padded to two digits. The caller passes the duration, so the function looks up no route and reads no clock. Nothing is checked, so a negative number gives an odd text instead of an error. The parameter's name says the unit, as `is_long(duration_min)` and `arrival(departs_min, route)` above it already do. No test was added, and nothing calls the function in this commit.
Decisions:
- 38.1 Problem: what the parameter's name tells the reader. Chose: `duration_min`, with the unit in it. Alternative: a name without the unit, as the constant `CROSSING` in the same file. Shown by: the signature of `as_text`. Required by: nothing seen (the linter's rule covers snake_case, not units). It repeats the name `is_long` already uses in the file. Reason recorded: none. Credited to: Lee Okafor, as author.
- 38.2 Problem: how `as_text` gets the duration. Chose: it takes the number of minutes. Alternative: take the route and look it up, as `arrival` does in the same file. Shown by: the signature. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor, as author.
- 38.3 Problem: where the text form is made. Chose: a function in ferry/crossing.py, beside the calculation. Alternative: ferry/report.py, which holds another `as_text` before this commit. Shown by: the file changed. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor, as author.
End of 38

### 39 a98343f4434695ab90f4b42fe61041fe1089cef0
Author: Ines Duarte. Date: 2016-05-23. Message: "weight"
Files: ferry/price.py (`price`)
Same patch ID as commit 9, which is in batch 01. This one is on a line that left the main one at commit 8, as rules.md says.
What the code does now: `price(route, guests, weight_kg)` has its third parameter renamed from `weight`, and the formula uses the new name. Nothing it computes changes. It raises `ValueError` with "no guests" when there are fewer than 1, doesn't check the weight, and raises a bare `KeyError` for an unknown route, since it indexes `BASE` directly. It reads no clock or file, and no test was added.
Decisions:
- 39.1 Problem: what the parameter's name tells the reader. Chose: `weight_kg`, with the unit in it. Alternative: `weight`, the name this commit removes. Shown by: the signature and the last line of `price`. Required by: nothing seen (neither rule file exists on this line). Reason recorded: none. Credited to: Ines Duarte, as author. It's the same change as commit 9.
End of 39

Batch complete: 13 of 13
