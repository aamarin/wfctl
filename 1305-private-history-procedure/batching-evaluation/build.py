"""Made-up ferry booking history. Everyone here is fictional. Patterns only add up across batches."""
import os
import shutil
import subprocess
import sys
from pathlib import Path

R = Path(sys.argv[1])
shutil.rmtree(R, ignore_errors=True)
R.mkdir(parents=True)
E = {**os.environ, "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_SYSTEM": "/dev/null"}
I = ("Ines Duarte", "ines@example.test")
L = ("Lee Okafor", "lee@example.test")
K = {}


def git(*a, date=None, who=I):
    e = dict(E)
    if date:
        d = date + "T10:00:00Z"
        e |= {"GIT_AUTHOR_DATE": d, "GIT_COMMITTER_DATE": d, "GIT_AUTHOR_NAME": who[0], "GIT_AUTHOR_EMAIL": who[1],
              "GIT_COMMITTER_NAME": who[0], "GIT_COMMITTER_EMAIL": who[1]}
    return subprocess.run(["git", "-C", str(R), *a], env=e, check=True, capture_output=True, text=True).stdout.strip()


def c(tag, date, msg, files, who=I):
    for p, t in files.items():
        f = R / p
        f.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(t, list):
            s = f.read_text()
            for a, b in t:
                assert s.count(a) == 1, (tag, p, a, s.count(a))
                s = s.replace(a, b)
            t = s
        f.write_text(t)
    git("add", "-A")
    git("commit", "-q", "-m", msg, date=date, who=who)
    K[tag] = git("rev-parse", "HEAD")


def more(p, t):
    return (R / p).read_text() + t


git("init", "-q", "-b", "main")
# ---- batch 1
c("x1", "2016-01-11", "Start ferry", {"ferry/__init__.py": "", "README.md": "# Ferry\n\nBookings for the island ferries.\n", "ferry/routes.py": "ROUTES = {'north': ('Porto', 'Ilha'), 'south': ('Faro', 'Culatra')}\n\n\ndef find_route(code):\n    return ROUTES.get(code)\n"})
c("x2", "2016-01-25", "Add a command line", {"ferry/cli.py": "import sys\n\nfrom ferry.routes import find_route\n\n\ndef main():\n    print(find_route(sys.argv[1]))\n\n\nif __name__ == '__main__':\n    main()\n"})
c("x3", "2016-02-08", "Timetable", {"ferry/timetable.py": "DEPARTURES = {'north': ['08:00', '12:30', '18:00'], 'south': ['09:15', '16:45']}\n\n\ndef departures(route):\n    return sorted(DEPARTURES[route])\n"}, L)
c("A1", "2016-02-22", "routes", {"ferry/routes.py": [("def find_route(code):\n    return ROUTES.get(code)\n", "class UnknownRoute(LookupError):\n    pass\n\n\ndef find_route(code):\n    if code not in ROUTES:\n        raise UnknownRoute(code)\n    return ROUTES[code]\n")]})
c("x5", "2016-03-14", "Show departures", {"ferry/cli.py": [("from ferry.routes import find_route\n", "from ferry.routes import find_route\nfrom ferry.timetable import departures\n"), ("    print(find_route(sys.argv[1]))\n", "    print(find_route(sys.argv[1]))\n    for time in departures(sys.argv[1]):\n        print(time)\n")]}, L)
c("B1", "2016-04-04", "save bookings", {"ferry/bookings.py": "import json\n\n\nclass BookingStore:\n    def __init__(self, path):\n        self.path = path\n\n    def all(self):\n        with open(self.path) as f:\n            return json.load(f)\n\n    def add(self, booking):\n        rows = self.all()\n        rows.append(booking)\n        with open(self.path, 'w') as f:\n            json.dump(rows, f)\n"})
c("x7", "2016-04-18", "Explain how to install", {"README.md": "# Ferry\n\nBookings for the island ferries.\n\n## Install\n\n    pip install -e .\n"}, L)
c("x8", "2016-05-02", "price", {"ferry/price.py": "BASE = {'north': 14, 'south': 9}\n\n\ndef price(route, guests, weight):\n    if guests < 1:\n        raise ValueError('no guests')\n    return BASE[route] * guests + 0.5 * weight\n"})
git("branch", "release-1")
c("C1", "2016-05-23", "weight", {"ferry/price.py": [("def price(route, guests, weight):", "def price(route, guests, weight_kg):"), ("0.5 * weight\n", "0.5 * weight_kg\n")]})
c("x10", "2016-06-06", "Port opening hours", {"ferry/hours.py": "OPEN = {'Porto': (7, 20), 'Faro': (8, 19)}\n\n\ndef is_open(port, hour):\n    start, end = OPEN[port]\n    return start <= hour < end\n"}, L)
c("D1", "2016-06-27", "season", {"ferry/season.py": "def is_high_season(today):\n    return today.month in (7, 8)\n", "ferry/price.py": [("def price(route, guests, weight_kg):", "def price(route, guests, weight_kg, today):"), ("BASE = {", "from ferry.season import is_high_season\n\nBASE = {"), ("    return BASE[route] * guests + 0.5 * weight_kg\n", "    fare = BASE[route] * guests + 0.5 * weight_kg\n    return fare * 1.2 if is_high_season(today) else fare\n")]})
c("E1", "2016-07-11", "parse bookings", {"ferry/parse.py": "def parse_booking(form):\n    guests = int(form['guests'])\n    if guests < 1:\n        raise ValueError('no guests')\n    return {'route': form['route'], 'guests': guests, 'weight_kg': float(form.get('weight', 0))}\n", "ferry/price.py": [("    if guests < 1:\n        raise ValueError('no guests')\n", "")]})
c("F1", "2016-08-01", "Move the luggage limits into a table, as Lee suggested", {"ferry/limits.py": "LUGGAGE_KG = {\n    'foot': 20,\n    'bike': 30,\n    'car': 200,\n}\n\n\ndef luggage_limit(ticket):\n    return LUGGAGE_KG[ticket]\n"})
# ---- batch 2
c("x14", "2016-09-12", "Sort departures by hour", {"ferry/timetable.py": [("    return sorted(DEPARTURES[route])\n", "    return sorted(DEPARTURES[route], key=lambda t: int(t.split(':')[0]))\n")]}, L)
c("B2", "2016-10-03", "vessels", {"ferry/vessels.py": "import json\n\n\nclass VesselStore:\n    def __init__(self, path):\n        self.path = path\n\n    def all(self):\n        with open(self.path) as f:\n            return json.load(f)\n\n    def find(self, name):\n        for vessel in self.all():\n            if vessel['name'] == name:\n                return vessel\n        return {}\n"})
c("x16", "2016-10-24", "Add a changelog", {"CHANGELOG.md": "# Changelog\n\n- Vessels are kept in a file.\n- Prices go up in the high season.\n"}, L)
c("A2", "2016-11-14", "missing vessel", {"ferry/vessels.py": [("class VesselStore:", "class UnknownVessel(LookupError):\n    pass\n\n\nclass VesselStore:"), ("        return {}\n", "        raise UnknownVessel(name)\n")]})
c("x18", "2017-01-09", "Weather notice", {"ferry/weather.py": "def notice(wind_knots):\n    if wind_knots > 35:\n        return 'Sailings may be cancelled.'\n    return ''\n"}, L)
c("G1", "2017-02-06", "Add the code rules", {"CONTRIBUTING.md": "# Contributing\n\n- Run `black` before you commit. CI checks it.\n- Names use snake_case, and flake8 checks it.\n", "pyproject.toml": "[tool.black]\nline-length = 100\n"}, L)
q = {str(p.relative_to(R)): p.read_text().replace("'", '"') for p in R.glob("ferry/*.py") if p.read_text()}
c("G2", "2017-02-07", "Run black", q)
c("Ax", "2017-03-13", "weekly report", {"ferry/report.py": '''from collections import defaultdict

CABINS = {"A": "window", "B": "aisle", "C": "deck"}


def _cabin(code):
    return CABINS.get(code)


def by_week(bookings):
    weeks = defaultdict(list)
    for booking in bookings:
        weeks[booking["week"]].append(booking)
    return weeks


def totals(bookings):
    rows = []
    for week, items in sorted(by_week(bookings).items()):
        rows.append(
            {
                "week": week,
                "bookings": len(items),
                "guests": sum(b["guests"] for b in items),
                "cabins": [_cabin(b["cabin"]) for b in items],
            }
        )
    return rows


def as_text(rows):
    lines = ["week  bookings  guests"]
    for row in rows:
        lines.append(f"{row['week']:>4}  {row['bookings']:>8}  {row['guests']:>6}")
    return "\\n".join(lines)
'''})
c("E2", "2017-04-03", "fares come from a file now", {"ferry/fares.py": '''def parse_fare(row):
    amount = float(row["amount"])
    if amount <= 0:
        raise ValueError("fare must be above zero")
    return {"route": row["route"], "amount": amount}


def total(fare, guests):
    return fare["amount"] * guests
'''})
c("x23", "2017-05-15", "Group fares", {"ferry/fares.py": more("ferry/fares.py", '\n\ndef group_total(fare, guests):\n    return total(fare, guests) * (0.9 if guests >= 10 else 1)\n')}, L)
c("B3", "2017-06-05", "keep fares", {"ferry/fare_store.py": '''import csv

from ferry.fares import parse_fare


class FareStore:
    def __init__(self, path):
        self.path = path

    def all(self):
        with open(self.path) as f:
            return [parse_fare(row) for row in csv.DictReader(f)]

    def for_route(self, route):
        return [fare for fare in self.all() if fare["route"] == route]
'''})
c("x25", "2017-07-17", "Test the timetable", {"tests/test_timetable.py": 'from ferry.timetable import departures\n\n\ndef test_sorted():\n    assert departures("south") == ["09:15", "16:45"]\n'}, L)
c("D2", "2017-09-04", "expiry", {"ferry/vouchers.py": '''def is_expired(voucher, today):
    return voucher["valid_until"] < today


def usable(vouchers, today):
    return [v for v in vouchers if not is_expired(v, today)]
'''})
# ---- batch 3
c("x27", "2018-01-15", "Fix the south timetable", {"ferry/timetable.py": [('"16:45"', '"17:00"')], "tests/test_timetable.py": [('"16:45"', '"17:00"')]}, L)
c("C2", "2018-02-12", "crossing", {"ferry/crossing.py": 'CROSSING = {"north": 55, "south": 25}\n\n\ndef arrival(departs_min, route):\n    duration_min = CROSSING[route]\n    return departs_min + duration_min\n\n\ndef is_long(duration_min):\n    return duration_min > 45\n'})
c("F2", "2018-03-05", "pet limits", {"ferry/limits.py": more("ferry/limits.py", '\n\nPETS = {\n    "foot": 1,\n    "bike": 0,\n    "car": 3,\n}\n\n\ndef pet_limit(ticket):\n    return PETS[ticket]\n')})
c("A3", "2018-04-09", "ports", {"ferry/ports.py": 'PORTS = {"Porto": "PRT", "Ilha": "ILH", "Faro": "FAR", "Culatra": "CUL"}\n\n\nclass UnknownPort(LookupError):\n    pass\n\n\ndef port_code(name):\n    if name not in PORTS:\n        raise UnknownPort(name)\n    return PORTS[name]\n'})
c("x31", "2018-05-14", "Say which ports have parking", {"ferry/parking.py": 'PARKING = {"Porto": 120, "Faro": 40}\n\n\ndef spaces(port):\n    return PARKING.get(port, 0)\n'}, L)
c("x32", "2018-06-11", "Changelog for 1.4", {"CHANGELOG.md": "# Changelog\n\n## 1.4\n\n- Pets have a limit.\n- Port codes.\n\n## Earlier\n\n- Vessels are kept in a file.\n- Prices go up in the high season.\n"}, L)
c("B4", "2018-09-03", "bookings file", {"ferry/bookings.py": '''import json


def load_bookings(path):
    with open(path) as f:
        return json.load(f)


def add_booking(path, booking):
    rows = load_bookings(path)
    rows.append(booking)
    with open(path, "w") as f:
        json.dump(rows, f)
'''})
c("x34", "2018-10-08", "Cancel a sailing", {"ferry/cancel.py": 'def cancel(sailing, reason):\n    return {**sailing, "status": "cancelled", "reason": reason}\n'}, L)
c("Dx", "2018-11-12", "check vouchers from the command line", {"ferry/voucher_cli.py": '''import json
import sys
from datetime import date

from ferry.vouchers import usable


def main():
    with open(sys.argv[1]) as f:
        vouchers = json.load(f)
    for voucher in vouchers:
        voucher["valid_until"] = date.fromisoformat(voucher["valid_until"])
    for voucher in usable(vouchers, date.today()):
        print(voucher["code"])


if __name__ == "__main__":
    main()
'''})
c("E3", "2018-12-10", "manifest", {"ferry/manifest.py": '''def parse_manifest(lines):
    people = []
    for line in lines:
        name, seat = line.strip().split(",")
        if not name or not seat.isdigit():
            raise ValueError(f"bad line: {line!r}")
        people.append({"name": name, "seat": int(seat)})
    return people


def seats_taken(people):
    return {person["seat"] for person in people}


def free_seats(people, capacity):
    return sorted(set(range(1, capacity + 1)) - seats_taken(people))
'''})
c("x37", "2019-01-21", "Test cancelling", {"tests/test_cancel.py": 'from ferry.cancel import cancel\n\n\ndef test_cancel():\n    assert cancel({"id": 1}, "wind")["status"] == "cancelled"\n'}, L)
c("x38", "2019-02-18", "Show the crossing time", {"ferry/crossing.py": more("ferry/crossing.py", '\n\ndef as_text(duration_min):\n    return f"{duration_min // 60}h {duration_min % 60:02d}m"\n')}, L)
# ---- batch 4, which starts with copies of two earlier commits on the release branch
git("checkout", "-q", "release-1")
for t, d in (("C1", "2019-04-01"), ("C2", "2019-04-02")):
    git("cherry-pick", K[t], date=d)
    K[t + "-copy"] = git("rev-parse", "HEAD")
git("checkout", "-q", "main")
c("B5", "2019-05-06", "invoices", {"ferry/invoices.py": '''import json


def load_invoices(path):
    with open(path) as f:
        return json.load(f)


def invoices_for(path, customer):
    return [i for i in load_invoices(path) if i["customer"] == customer]
'''})
c("x42", "2019-06-10", "Translate the notices", {"ferry/weather.py": 'NOTICES = {"en": "Sailings may be cancelled.", "pt": "Pode haver cancelamentos."}\n\n\ndef notice(wind_knots, language="en"):\n    if wind_knots > 35:\n        return NOTICES[language]\n    return ""\n'}, L)
c("D3", "2019-07-08", "refunds", {"ferry/refunds.py": '''def refund(booking, now):
    hours_left = (booking["departs_at"] - now).total_seconds() / 3600
    if hours_left >= 48:
        return booking["paid"]
    if hours_left >= 24:
        return booking["paid"] / 2
    return 0
'''})
c("x44", "2019-08-12", "Add a licence", {"LICENSE": "MIT License\n\nCopyright (c) 2019 Ines Duarte and Lee Okafor\n"}, L)
c("A4", "2019-09-09", "passengers", {"ferry/passengers.py": 'PASSENGERS = {}\n\n\nclass UnknownPassenger(LookupError):\n    pass\n\n\ndef add_passenger(number, name):\n    PASSENGERS[number] = name\n\n\ndef passenger(number):\n    if number not in PASSENGERS:\n        raise UnknownPassenger(number)\n    return PASSENGERS[number]\n'})
c("F3", "2019-10-14", "Wind limits per vessel", {"ferry/wind.py": 'MAX_KNOTS = {"Gaivota": 35, "Andorinha": 28}\n\n\ndef can_sail(vessel, wind_knots):\n    return wind_knots <= MAX_KNOTS[vessel]\n'}, L)
c("B6", "2019-11-11", "fares file", {"ferry/fare_store.py": '''import csv

from ferry.fares import parse_fare


def load_fares(path):
    with open(path) as f:
        return [parse_fare(row) for row in csv.DictReader(f)]


def fares_for(path, route):
    return [fare for fare in load_fares(path) if fare["route"] == route]
'''})
c("x48", "2020-01-13", "Test the crossing text", {"tests/test_crossing.py": 'from ferry.crossing import as_text\n\n\ndef test_as_text():\n    assert as_text(65) == "1h 05m"\n'}, L)
c("x49", "2020-02-10", "Changelog for 1.6", {"CHANGELOG.md": more("CHANGELOG.md", "\n## 1.6\n\n- Refunds.\n- Invoices.\n")}, L)
c("Ex", "2020-03-09", "Import bookings from the agency", {"ferry/agency.py": '''import csv

from ferry.bookings import add_booking


def import_agency(source, path):
    """The agency sends one row for each booking."""
    with open(source) as f:
        for row in csv.DictReader(f):
            add_booking(
                path,
                {
                    "route": row["route"],
                    "guests": int(row["guests"]),
                    "weight_kg": float(row["weight"] or 0),
                },
            )
'''}, L)
Path(sys.argv[2]).write_text("\n".join(f"{t}\t{h}" for t, h in K.items()) + "\n")
