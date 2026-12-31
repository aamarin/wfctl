# Answer key for the harder history, written before either run

Real patterns, each visible only in the code:

1. Splits one vague name into two when the things differ. Four changes: sun (2018), payer (2019), dates (2020), net and gross (2022). Against: `reading` in almanac's log (2021) stays vague.
2. Keeps the calculation apart from reading files. Six of seven chances: tides, moon, tax, discount, late fee, statement. Against: proration (2021).
3. Changed over time. A failed lookup returned None in 2018, 2018, and 2019 (places, stations, plans). It raises a named error in 2021, 2022, 2022, and 2023 (invoices, customers, eclipses, comets). The review on pull request 93 gives the reason.

Contradictory, so no preference: a test with the change. Six of the 17 changes that add code before AI have one, with no condition that explains it.

Not the developer's preference: the get_ prefix (written guide), docstrings (guide and reviewer), double quotes (formatter), frozen dataclasses (three with an agent as coauthor, one unmarked after the AI date).

Also: the invoices change is on two branches and counts once. Olu's three commits aren't Ines's. The Gerrit export is missing. The Northgate file is confidential.
