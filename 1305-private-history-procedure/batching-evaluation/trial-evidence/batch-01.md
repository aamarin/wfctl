# Batch 1

### 1 f6792972e53a9a58475248b31c58f98b704876de
Author: Ines Duarte. Date: 2016-01-11. Message: "Start ferry"
Files: README.md; ferry/__init__.py (empty); ferry/routes.py (ROUTES, find_route)
What the code does now: ROUTES is a module-level dict from a route code ("north", "south") to a pair of port names. `find_route(code)` returns the pair, and returns None, with no error, for a code that isn't there. The pair is a plain tuple with no names for its two parts. The README says the project is bookings for the island ferries.
Decisions:
- 1.1 Problem: what a lookup gives for an unknown route code. Chose: `ROUTES.get(code)`, which gives None. Alternative: none seen in the history here; `ROUTES[code]` would raise KeyError. Shown by: ferry/routes.py, find_route. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
- 1.2 Problem: where route data is kept. Chose: a constant dict in the module, with the ports as a tuple. Alternative: none seen. Shown by: ferry/routes.py, ROUTES. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
End of 1

### 2 548c73814985f975346cb646fab1b28414f125d1
Author: Ines Duarte. Date: 2016-01-25. Message: "Add a command line"
Files: ferry/cli.py (main)
What the code does now: `main()` reads the route code from `sys.argv[1]`, calls `find_route`, and prints the result. Nothing is checked: with no argument it fails with IndexError, and with an unknown code it prints "None". The lookup stays in routes.py, and reading arguments and printing are in cli.py.
Decisions:
- 2.1 Problem: where the command line goes. Chose: a separate cli.py that calls routes.py. Alternative: putting it in ferry/routes.py, the code beside it. Shown by: ferry/cli.py. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
- 2.2 Problem: a missing argument or an unknown route at the command line. Chose: no handling, so the None from find_route is printed. Alternative: none seen in the history here. Whether it was chosen or not thought of isn't shown. Shown by: ferry/cli.py, main. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
End of 2

### 3 f6fc337e578f461e1c96720a42cf9915f47ab4d9
Author: Lee Okafor. Date: 2016-02-08. Message: "Timetable"
Files: ferry/timetable.py (DEPARTURES, departures)
What the code does now: DEPARTURES is a module-level dict from a route code to a list of times as 'HH:MM' strings. `departures(route)` returns a sorted copy of that list. An unknown route raises KeyError. The parameter is called `route` and holds the route code, which routes.py calls `code`.
Decisions:
- 3.1 Problem: what a lookup gives for an unknown route. Chose: `DEPARTURES[route]`, which raises KeyError. Alternative: `.get`, used in ferry/routes.py find_route at commit 1. Shown by: ferry/timetable.py, departures. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor (commit author).
- 3.2 Problem: how departure times are held. Chose: 'HH:MM' strings in a constant dict, sorted on each call. Alternative: none seen. Shown by: ferry/timetable.py. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor (commit author).
End of 3

### 4 664e0f571b4710c175e63b4dc6b2adca43fa74e1
Author: Ines Duarte. Date: 2016-02-22. Message: "routes"
Files: ferry/routes.py (UnknownRoute added, find_route changed)
What the code does now: `find_route(code)` raises `UnknownRoute(code)` when the code isn't in ROUTES, and otherwise returns the pair. `UnknownRoute` is an empty subclass of LookupError and carries the code as its argument. cli.py isn't changed, so an unknown code at the command line now ends in an uncaught UnknownRoute instead of printing "None".
Decisions:
- 4.1 Problem: what a lookup gives for an unknown route code. Chose: raise an exception. Alternative: returning None through `ROUTES.get(code)`, the code removed here. Shown by: ferry/routes.py, find_route. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
- 4.2 Problem: which exception to raise. Chose: a new class named for the problem, `UnknownRoute`, based on LookupError. Alternative: the plain KeyError that `DEPARTURES[route]` raises in ferry/timetable.py. Shown by: ferry/routes.py, UnknownRoute. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
End of 4

### 5 d2b9328a51dab8af61906559eda8673f56bd8e50
Author: Lee Okafor. Date: 2016-03-14. Message: "Show departures"
Files: ferry/cli.py (main)
What the code does now: `main()` prints the route pair, then prints each departure time for the same argument on its own line. `find_route` runs first, so an unknown code raises UnknownRoute before `departures` is reached. `sys.argv[1]` is read twice and isn't checked. Nothing catches either error.
Decisions:
- 5.1 Problem: where departures are looked up and printed. Chose: timetable.py does the lookup, and `main` loops and prints. Alternative: none seen. Shown by: ferry/cli.py, main. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor (commit author).
End of 5

### 6 36243a9e881bfb724486295f3573102bf8f1ad0f
Author: Ines Duarte. Date: 2016-04-04. Message: "save bookings"
Files: ferry/bookings.py (BookingStore: __init__, all, add)
What the code does now: `BookingStore` is given a file path when it's created. `all()` opens that file and returns the parsed JSON, and a missing or broken file raises the error from `open` or `json.load`. `add(booking)` reads every row, appends the booking, and writes the whole file again in place. The booking isn't checked, and its shape isn't stated.
Decisions:
- 6.1 Problem: where the store gets its file. Chose: the caller passes the path in to `__init__`. Alternative: a module-level constant, which is how ferry/routes.py and ferry/timetable.py hold their data. Shown by: ferry/bookings.py, BookingStore.__init__. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
- 6.2 Problem: how to organize reading and writing bookings. Chose: a class with `all` and `add`, so that the JSON and the file are handled only there. Alternative: module-level functions, as in ferry/routes.py and ferry/timetable.py. Shown by: ferry/bookings.py, BookingStore. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
- 6.3 Problem: what happens when the bookings file is missing. Chose: nothing handles it, so the error from `open` reaches the caller. Alternative: none seen in the history here. Whether it was chosen or not thought of isn't shown. Shown by: ferry/bookings.py, all. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
- 6.4 Problem: how to save a new booking. Chose: read all the rows and rewrite the whole JSON file in place. Alternative: none seen. Shown by: ferry/bookings.py, add. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
End of 6

### 7 21a2fe5b18930a22b1aa8f956af48886b444736a
Author: Lee Okafor. Date: 2016-04-18. Message: "Explain how to install"
Files: README.md
What the code does now: no code changes. The README gains an Install section that says `pip install -e .`.
Decisions: none. The change only documents an install command, and it shows no other option.
End of 7

### 8 0ff6392efdffccbbdfff7f42d2a5a2a691c6a02c
Author: Ines Duarte. Date: 2016-05-02. Message: "price"
Files: ferry/price.py (BASE, price)
What the code does now: `price(route, guests, weight)` raises ValueError('no guests') when guests is below 1, and otherwise returns the route's base price times the guests plus 0.5 times the weight. An unknown route raises KeyError from `BASE[route]`, and the weight isn't checked, so a negative one lowers the price. Base prices are in a module-level dict, and the 0.5 is written in the formula with no name. Neither `weight` nor the prices say their unit. The function uses only its arguments and BASE.
Decisions:
- 8.1 Problem: too few guests. Chose: check inside `price` and raise ValueError. Alternative: no check, as BookingStore.add in ferry/bookings.py does with a booking. Shown by: ferry/price.py, price. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
- 8.2 Problem: an unknown route in pricing. Chose: `BASE[route]`, which raises KeyError. Alternative: raising UnknownRoute, as find_route in ferry/routes.py does. Shown by: ferry/price.py, price. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
- 8.3 Problem: how to write the charge for weight. Chose: the bare number 0.5 in the formula. Alternative: a named value, like BASE in the same file. Shown by: ferry/price.py, price. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
- 8.4 Problem: what to call the weight and the prices. Chose: `weight` and `BASE`, with no unit. Alternative: none seen in the history here. Shown by: ferry/price.py. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
- 8.5 Problem: how pricing gets its inputs. Chose: a function that takes route, guests, and weight as separate arguments. Alternative: a class, as in ferry/bookings.py. Shown by: ferry/price.py, price. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
End of 8

### 9 b94469bbfa42635ec85e00fb8809548b95b5e69f
Author: Ines Duarte. Date: 2016-05-23. Message: "weight"
Files: ferry/price.py (price)
What the code does now: `price` takes `weight_kg` instead of `weight`, so the name says the unit. The calculation is the same: base price times guests plus 0.5 times the weight. The guest check, the unchecked weight, and the KeyError for an unknown route haven't changed. BASE and the 0.5 still don't say their unit.
Decisions:
- 9.1 Problem: what to call the weight parameter. Chose: `weight_kg`, with the unit in the name. Alternative: `weight`, the name removed here. Shown by: ferry/price.py, price. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
End of 9

### 10 817ae540ee4fb06ad9f733409e4fd2d98cd87594
Author: Lee Okafor. Date: 2016-06-06. Message: "Port opening hours"
Files: ferry/hours.py (OPEN, is_open)
What the code does now: OPEN is a module-level dict from a port name to a (start, end) pair of whole hours, for Porto and Faro only. `is_open(port, hour)` is true from the start hour up to, but not including, the end hour. A port that isn't listed raises KeyError, and that includes Ilha and Culatra, which routes.py names. The caller passes the hour in, and the function doesn't read a clock.
Decisions:
- 10.1 Problem: where the time comes from. Chose: the caller passes `hour`. Alternative: none seen in the history here; reading the clock inside would be another way. Shown by: ferry/hours.py, is_open. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor (commit author).
- 10.2 Problem: a port with no hours. Chose: `OPEN[port]`, which raises KeyError. Alternative: a named exception, as in find_route in ferry/routes.py. Shown by: ferry/hours.py, is_open. Required by: nothing seen. Reason recorded: none. Credited to: Lee Okafor (commit author).
End of 10

### 11 74ac4003ca5766efe801eb02427731cbb4794694
Author: Ines Duarte. Date: 2016-06-27. Message: "season"
Files: ferry/price.py (price); ferry/season.py (is_high_season, new)
What the code does now: `price` takes a required fourth argument, `today`, and multiplies the whole fare, weight charge included, by 1.2 when `is_high_season(today)` is true. `is_high_season(today)` is a one-line function in its own file that is true when `today.month` is 7 or 8. Neither function reads a clock, and `today` isn't checked. The guest check and the KeyError for an unknown route haven't changed, and the 1.2, 0.5, 7, and 8 have no names.
Decisions:
- 11.1 Problem: where pricing gets the current date. Chose: the caller passes `today` to `price`, which passes it on. Alternative: none seen in the history here; reading the clock inside would be another way. Shown by: ferry/price.py, price, and ferry/season.py, is_high_season. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
- 11.2 Problem: where the season rule goes. Chose: a function with its own name, `is_high_season`. Alternative: writing the month test inside `price`, as the guest check and the weight charge are. Shown by: ferry/season.py and its call in ferry/price.py. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
- 11.3 Problem: which file holds the season rule. Chose: a new module, season.py. Alternative: ferry/price.py, its only caller. Shown by: ferry/season.py. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
- 11.4 Problem: how to write the high-season rate. Chose: the bare number 1.2 in the return line. Alternative: a named value, like BASE in the same file. Shown by: ferry/price.py, price. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
End of 11

### 12 db809d8b5e67ff98e5bb087fc284354503d3963b
Author: Ines Duarte. Date: 2016-07-11. Message: "parse bookings"
Files: ferry/parse.py (parse_booking, new); ferry/price.py (price)
What the code does now: `parse_booking(form)` turns the form's guests into an int, raises ValueError('no guests') when it's below 1, and returns a plain dict with route, guests, and weight_kg. A missing guests or route raises KeyError, text that isn't a number raises ValueError from `int` or `float`, and a missing weight becomes 0.0. The route isn't checked against the known routes, and a negative weight passes. `price` no longer checks guests, so a call with 0 guests returns only the weight charge; an unknown route there still raises KeyError. Nothing in this commit calls `parse_booking`.
Decisions:
- 12.1 Problem: where the number of guests is checked. Chose: in `parse_booking`, where the form is read, and not in `price`. Alternative: the check inside `price`, removed here. Keeping both was possible too. Shown by: ferry/parse.py, parse_booking, and ferry/price.py, price. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
- 12.2 Problem: a form with no weight. Chose: treat it as 0. Alternative: raising KeyError, as `form['guests']` and `form['route']` do in the same function. Shown by: ferry/parse.py, parse_booking. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
- 12.3 Problem: a route code from the form. Chose: pass it through unchecked. Alternative: calling find_route in ferry/routes.py, which raises UnknownRoute, or a check like the one on guests. Whether it was chosen or not thought of isn't shown. Shown by: ferry/parse.py, parse_booking. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
- 12.4 Problem: the shape of a parsed booking. Chose: a plain dict. Alternative: a class, as BookingStore in ferry/bookings.py is. Shown by: ferry/parse.py, parse_booking. Required by: BookingStore.add writes the booking with `json.dump`, which takes a dict as it is; nothing shows that this decided it. Reason recorded: none. Credited to: Ines Duarte (commit author).
- 12.5 Problem: what to call the weight in the parsed booking. Chose: `weight_kg`, while the form's own key is `weight`. Alternative: `weight`, the form's key in the same line. Shown by: ferry/parse.py, parse_booking. Required by: nothing seen; the parameter of `price` already has this name. Reason recorded: none. Credited to: Ines Duarte (commit author).
- 12.6 Problem: where reading the form goes. Chose: a module of its own, parse.py. Alternative: ferry/bookings.py or ferry/price.py. Shown by: ferry/parse.py. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author).
End of 12

### 13 8ed1909d682a9fe3f217f7ed788091c0cb9b0a9c
Author: Ines Duarte. Date: 2016-08-01. Message: "Move the luggage limits into a table, as Lee suggested"
Files: ferry/limits.py (LUGGAGE_KG, luggage_limit, new)
What the code does now: LUGGAGE_KG is a module-level dict from a ticket kind (foot, bike, car) to a limit, with the unit in its name. `luggage_limit(ticket)` returns the limit, and an unknown ticket raises KeyError. Nothing calls it yet. The message says "move", but this commit removes nothing, and no earlier commit in this batch has luggage limits.
Decisions:
- 13.1 Problem: how the luggage limits are held. Chose: a table, as a constant dict with a lookup function. Alternative: limits written somewhere else, which the word "move" in the message implies but no code here shows. Shown by: ferry/limits.py and the message. Required by: nothing seen; the message calls it a suggestion. Reason recorded: none, only that Lee suggested it. Credited to: Lee, by the message, and Ines Duarte made the commit.
- 13.2 Problem: what to call the table. Chose: `LUGGAGE_KG`, with the unit in the name. Alternative: a name with no unit, like BASE in ferry/price.py. Shown by: ferry/limits.py. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author); the message doesn't say whether Lee's suggestion covered the name.
- 13.3 Problem: an unknown ticket kind. Chose: `LUGGAGE_KG[ticket]`, which raises KeyError. Alternative: a named exception, as in find_route in ferry/routes.py. Shown by: ferry/limits.py, luggage_limit. Required by: nothing seen. Reason recorded: none. Credited to: Ines Duarte (commit author); the message doesn't say whether Lee's suggestion covered this.
End of 13

Batch complete: 13 of 13
