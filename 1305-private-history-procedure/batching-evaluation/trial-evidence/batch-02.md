### 14 aafad2398a220f497f531aa014bcccb27b8b2695
Author: Lee Okafor. Date: 2016-09-12. Message: "Sort departures by hour"
Files: ferry/timetable.py (`departures`)
What the code does now: `departures(route)` sorts a route's times by the hour part only, by splitting each "HH:MM" text on ":" and turning the first piece into an int. Two times in the same hour keep the order they have in `DEPARTURES`, since the minutes aren't compared. An unknown route raises a plain KeyError from the dictionary, and a time that isn't "HH:MM" with a number first raises ValueError. The times are a constant in the module, and the sort key is an unnamed lambda with the parameter `t`.
Decisions:
- 14.1 Problem: what order departures come back in. Chose: sort by the hour as a number, with an inline lambda key. Alternative: the removed code, `sorted(DEPARTURES[route])`, which sorted the whole text. Shown by: the changed line in `departures`. Required by: nothing seen. Reason recorded: none (the message says only what it does). Credited to: Lee Okafor.
End of 14

### 15 02f281275a7962cf62035d6f7c7926646a9c6d66
Author: Ines Duarte. Date: 2016-10-03. Message: "vessels"
Files: ferry/vessels.py (new: `VesselStore` with `__init__`, `all`, `find`)
What the code does now: `VesselStore(path)` keeps a file path and reads vessels from that JSON file again on every call. `all` returns the whole list, and a missing or broken file raises the error from `open` or `json.load`. `find(name)` goes through the list and returns the first vessel dictionary whose `name` matches, and returns an empty dictionary `{}` when none matches, so the caller gets no error or None. Nothing checks the rows, and a row without `name` raises KeyError. The class has no way to add or change a vessel, and nothing in the commit calls it.
Decisions:
- 15.1 Problem: what `find` does when no vessel has the name. Chose: return an empty dictionary. Alternative: other code in the project at this commit, `find_route` in ferry/routes.py, which raises its own `UnknownRoute`, and `luggage_limit` in ferry/limits.py, which lets KeyError out. Shown by: `return {}` at the end of `find`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 15.2 Problem: where reading vessels from disk lives. Chose: a class that is given the file path when it's created and holds the JSON reading. Alternative: other code in the project at this commit, where routes, departures, and limits are constants in a module read by plain functions. `BookingStore` in ferry/bookings.py already has this same class shape. Shown by: `VesselStore.__init__` and `all`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 15.3 Problem: sharing the file reading with `BookingStore`. Chose: write `__init__` and `all` again in the new class, with the same lines as `BookingStore`. Alternative: none seen (no shared base or helper exists at this commit). Shown by: `VesselStore.__init__` and `all` beside the same methods in ferry/bookings.py. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 15.4 Problem: when to read the file. Chose: read it on each call to `all`, and so on each `find`, and keep nothing in memory. Alternative: none seen. Shown by: `find` looping over `self.all()`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
End of 15

### 16 14580d54a7cc40d5b45cb4064f917cbf42369275
Author: Lee Okafor. Date: 2016-10-24. Message: "Add a changelog"
Files: CHANGELOG.md (new)
What the code does now: no code changes. The new changelog has two lines, which say that vessels are kept in a file and that prices go up in the high season.
Decisions: none. The commit only adds a text file about changes already made, and holds no choice about code.
End of 16

### 17 d4dc7b151d4588a14af5ae6f108f3c562cf57047
Author: Ines Duarte. Date: 2016-11-14. Message: "missing vessel"
Files: ferry/vessels.py (new `UnknownVessel`; `VesselStore.find`)
What the code does now: `VesselStore.find(name)` still returns the first vessel whose `name` matches, and now raises `UnknownVessel(name)` when none does, where it returned `{}` before. `UnknownVessel` is an empty subclass of LookupError in the same module, and it carries the name that was asked for. `all` still reads the JSON file on each call and checks nothing in the rows.
Decisions:
- 17.1 Problem: what `find` does when no vessel has the name. Chose: raise an error. Alternative: the removed code, `return {}`, which the same author wrote in commit 15. Shown by: the last line of `find`. Required by: nothing seen. Reason recorded: none (the message is only "missing vessel"). Credited to: Ines Duarte.
- 17.2 Problem: which error to raise. Chose: a new error named for the case, a subclass of LookupError that carries the name. Alternative: other code in the project, `luggage_limit` in ferry/limits.py, which lets a plain KeyError out, and `parse_booking` in ferry/parse.py, which raises the built-in ValueError with a text. `UnknownRoute` in ferry/routes.py already has the same shape as the new class. Shown by: `class UnknownVessel(LookupError)`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
End of 17

### 18 7fbcd5b705e57ae81b6853848a52d770d5287939
Author: Lee Okafor. Date: 2017-01-09. Message: "Weather notice"
Files: ferry/weather.py (new: `notice`)
What the code does now: `notice(wind_knots)` returns the text "Sailings may be cancelled." when the wind is above 35, and an empty text otherwise, including at exactly 35. The caller passes the wind in, and the parameter's name says its unit. The limit 35 is written inside the condition with no name. A missing value or a text raises TypeError from the comparison, and nothing in the commit calls the function.
Decisions:
- 18.1 Problem: what to return when there's no notice. Chose: an empty text. Alternative: none seen. Shown by: `return ''`. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor.
- 18.2 Problem: where the wind comes from and what it's called. Chose: a parameter named with its unit, `wind_knots`. Alternative: none seen for the source. For the name, `hour` and `guests` elsewhere in the project carry no unit, and `weight_kg` does. Shown by: the signature of `notice`. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor.
- 18.3 Problem: where the wind limit is kept. Chose: the number 35 in the condition, with no name. Alternative: other code in the project, where `LUGGAGE_KG`, `OPEN`, and `BASE` are named constants at the top of their modules. Shown by: `if wind_knots > 35`. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor.
End of 18

### 19 2170045109e49530ed982af76d5378a03a654d9d
Author: Lee Okafor. Date: 2017-02-06. Message: "Add the code rules"
Files: CONTRIBUTING.md (new), pyproject.toml (new: `[tool.black]`)
What the code does now: no program code changes. CONTRIBUTING.md now tells contributors to run black before a commit, and says that CI checks it. It also says that names use snake_case and that flake8 checks it. pyproject.toml sets black's line length to 100.
Decisions:
- 19.1 Problem: how the project keeps its layout and the style of its names the same. Chose: black with a line length of 100, and a snake_case rule that flake8 checks. Alternative: no written rule, as in every earlier commit. Shown by: both new files. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor.
End of 19

### 20 3aa199fb30a226b476839edfbad755d55ebd39b7
Author: Ines Duarte. Date: 2017-02-07. Message: "Run black"
Files: ferry/bookings.py (`BookingStore.add`), ferry/cli.py (the `__main__` line), ferry/hours.py (`OPEN`), ferry/limits.py (`LUGGAGE_KG`), ferry/parse.py (`parse_booking`), ferry/price.py (`BASE`), ferry/routes.py (`ROUTES`), ferry/timetable.py (`DEPARTURES`, `departures`), ferry/vessels.py (`VesselStore.find`), ferry/weather.py (`notice`)
What the code does now: the same as before in all ten files. Every changed line differs only in its quotes, from single to double, which was checked by comparing the removed and added lines with the quotes made the same. No value, name, condition, or error changed.
Decisions: none. The commit only applies black's layout, which CONTRIBUTING.md has required since commit 19.
End of 20

### 21 36040325e8b637fd26e748f7cd0d4a2c8c7a0f9d
Author: Ines Duarte. Date: 2017-03-13. Message: "weekly report"
Files: ferry/report.py (new: `CABINS`, `_cabin`, `by_week`, `totals`, `as_text`)
What the code does now: `by_week(bookings)` groups booking dictionaries by `week`, `totals` makes one row for each week in order (week, number of bookings, sum of guests, list of cabin names), and `as_text` turns rows into a table of week, bookings, and guests, which leaves the cabins out. The small helper `_cabin(code)` looks a code up in `CABINS` with `.get`, so an unknown cabin code gives None with no error, and that None goes into the row's `cabins` list. A booking without `week`, `guests`, or `cabin` raises KeyError, nothing is checked, and `parse_booking` at this commit makes no `week` or `cabin`. The bookings are passed in, so nothing here reads a file or the clock, and no function prints.
Decisions:
- 21.1 Problem: what to do with a cabin code that isn't known. Chose: return None, through `CABINS.get(code)`. Alternative: other code in the project at this commit, `find_route` and `VesselStore.find`, which raise their own named errors, and `luggage_limit`, which lets KeyError out. Shown by: `_cabin`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 21.2 Problem: how to divide the report. Chose: separate functions for grouping, for adding up, and for the text, where `as_text` takes finished rows. Alternative: none seen. Shown by: `by_week`, `totals`, and `as_text`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 21.3 Problem: where the report gets its bookings and where the text goes. Chose: take the bookings as an argument and return the text. Alternative: other code in the project, `BookingStore.all`, which reads the file itself, and `main` in ferry/cli.py, which prints. Shown by: the signatures of `by_week` and `totals`, and the `return` in `as_text`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 21.4 Problem: what form a row has. Chose: a plain dictionary with text keys. Alternative: none seen (bookings and vessels are dictionaries too at this commit). Shown by: `rows.append({...})` in `totals`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 21.5 Problem: how to look up a cabin's name. Chose: a one-line helper with a leading underscore over a named constant. Alternative: none seen. Shown by: `_cabin` and `CABINS`. Required by: nothing seen (flake8 covers only the snake_case style of the name). Reason recorded: none. Credited to: Ines Duarte.
End of 21

### 22 0f9b68e92a7f70bdb9b63ca65b393be251f317f8
Author: Ines Duarte. Date: 2017-04-03. Message: "fares come from a file now"
Files: ferry/fares.py (new: `parse_fare`, `total`)
What the code does now: `parse_fare(row)` turns a row's `amount` into a float and raises ValueError("fare must be above zero") when it's zero or less, then returns a new dictionary with `route` and `amount`. A missing key raises KeyError, an amount that isn't a number raises ValueError from `float`, and the route isn't checked against `ROUTES`. `total(fare, guests)` multiplies the fare's amount by the guests and checks neither, so a zero or negative guest count gives a zero or negative total. The names `amount` and `total` don't say a currency. Despite the message, no code in this commit opens a file or calls these functions, and ferry/price.py keeps its `BASE` constant.
Decisions:
- 22.1 Problem: where a fare's amount is checked. Chose: in `parse_fare`, when the row is turned into a fare, and not in `total`. Alternative: none seen in the change. `parse_booking` in ferry/parse.py already checks guests while parsing. Shown by: the `if amount <= 0` in `parse_fare`, and `total` with no check. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 22.2 Problem: what to do with a fare of zero or less. Chose: raise the built-in ValueError with a text that says the rule. Alternative: other code in the project at this commit, `UnknownRoute` and `UnknownVessel`, which are named errors, and `_cabin`, which returns None for a code it doesn't know. Shown by: `raise ValueError("fare must be above zero")`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 22.3 Problem: where fares come from. Chose: rows passed in, which the message says come from a file. Alternative: other code in the project, the `BASE` constant in ferry/price.py. Shown by: the `row` parameter and the message. The file reading itself isn't in the code. Required by: nothing seen. Reason recorded: none (the message says what, and not why). Credited to: Ines Duarte.
- 22.4 Problem: how to work out a total. Chose: a separate function that takes a parsed fare and the guests. Alternative: other code in the project, `price`, which looks the fare up by route inside the calculation. Shown by: `total(fare, guests)`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
End of 22

### 23 774db4850e1ef5bbfe38fa815daa582ac66dd054
Author: Lee Okafor. Date: 2017-05-15. Message: "Group fares"
Files: ferry/fares.py (new: `group_total`)
What the code does now: `group_total(fare, guests)` calls `total` and takes 10 percent off when there are 10 guests or more. It checks neither the fare nor the guests, so a zero or negative guest count goes through at the full rate. The numbers 0.9 and 10 are written in the expression with no names. `total` and `parse_fare` are unchanged, and nothing in the commit calls the new function.
Decisions:
- 23.1 Problem: where the group discount goes. Chose: a new function that calls `total`, which stays as it was. Alternative: other code in the project, `price` in ferry/price.py, which applies its high-season rate inside the one calculation. Shown by: `group_total`. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor.
- 23.2 Problem: where the discount and its limit are kept. Chose: bare numbers in the expression. Alternative: other code in the project, where `BASE` and `LUGGAGE_KG` are named constants. Shown by: `(0.9 if guests >= 10 else 1)`. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor.
End of 23

### 24 69c8031e574372fc60848549c843a6d90c112c0c
Author: Ines Duarte. Date: 2017-06-05. Message: "keep fares"
Files: ferry/fare_store.py (new: `FareStore` with `__init__`, `all`, `for_route`)
What the code does now: `FareStore(path)` keeps a file path. `all` opens the CSV file on every call and turns each row into a fare with `parse_fare`, so one bad row (a missing column, an amount that isn't a number, or one of zero or less) raises an error and no fares come back. `for_route(route)` returns the list of fares for a route, and an unknown route, or one with no fares, gives an empty list with no error. The file is opened with no encoding or `newline` setting, a missing file raises the error from `open`, and the class can't write. `total` and `group_total` stay in ferry/fares.py and don't know about the file.
Decisions:
- 24.1 Problem: where fares are read from disk. Chose: a class in a module of its own that is given the path, and leaves the parsing and the calculation in ferry/fares.py. Alternative: other code in the project, the `BASE` constant in ferry/price.py. `BookingStore` and `VesselStore` already have this class shape. Shown by: `FareStore.__init__` and `all`, and the new file. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 24.2 Problem: where rows from the file are checked. Chose: call `parse_fare` on each row as the file is read, so `for_route` and callers get parsed fares. Alternative: other code in the project, `BookingStore.all` and `VesselStore.all`, which return what the file holds with no check. Shown by: `[parse_fare(row) for row in csv.DictReader(f)]`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 24.3 Problem: what to return for a route with no fares. Chose: an empty list, which doesn't tell an unknown route from one with no fares. Alternative: other code in the project, `find_route` and `VesselStore.find`, which raise a named error for something unknown, though each of them looks for one item and not a list. Shown by: `for_route`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 24.4 Problem: which file format holds the fares. Chose: CSV, read with the standard library's `csv`. Alternative: other code in the project, `BookingStore` and `VesselStore`, which use JSON. Shown by: `csv.DictReader(f)`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 24.5 Problem: when to read the file. Chose: on each call to `all`, and so on each `for_route`, with nothing kept in memory. Alternative: none seen. Shown by: `for_route` looping over `self.all()`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
End of 24

### 25 5fb958b9f1f0ab7b2fa6a276b6295f36405e58ff
Author: Lee Okafor. Date: 2017-07-17. Message: "Test the timetable"
Files: tests/test_timetable.py (new: `test_sorted`)
What the code does now: no program code changes. `test_sorted` checks that `departures("south")` returns "09:15" and then "16:45". It uses the module's real `DEPARTURES`, where the two times are already in that order, and it doesn't cover two times in the same hour or an unknown route. It's the first file under `tests/`.
Decisions:
- 25.1 Problem: what data the test uses. Chose: the real timetable constant, with the expected times written out. Alternative: none seen. Shown by: `test_sorted`. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor.
End of 25

### 26 99b6f9aae588dab8f240eb12952128c019f44d3a
Author: Ines Duarte. Date: 2017-09-04. Message: "expiry"
Files: ferry/vouchers.py (new: `is_expired`, `usable`)
What the code does now: `is_expired(voucher, today)` is true when the voucher's `valid_until` is before `today`, so a voucher still works on its last day. `usable(vouchers, today)` returns a new list of the ones that haven't expired, in the same order, and an empty list when there are none. The caller passes `today` in, and neither function reads the clock. Nothing is checked: a missing `valid_until` raises KeyError, and None or another type raises TypeError from the comparison. Nothing in the commit calls either function, and it has no test.
Decisions:
- 26.1 Problem: where today's date comes from. Chose: a `today` argument on both functions. Alternative: none seen (`is_high_season` and `price` already take `today` as an argument, and no code seen at this commit reads the clock). Shown by: both signatures. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 26.2 Problem: whether a voucher works on its last day. Chose: yes, with a strict `<`. Alternative: none seen. Shown by: `voucher["valid_until"] < today`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 26.3 Problem: where the expiry rule lives. Chose: a function of its own that `usable` calls for each voucher. Alternative: none seen. Shown by: `is_expired` and its use in `usable`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
- 26.4 Problem: what to do with expired vouchers. Chose: leave them out of the returned list and say nothing about them. Alternative: none seen. Shown by: `usable`. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte.
End of 26

Batch complete: 13 of 13
