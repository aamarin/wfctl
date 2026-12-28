# What your changes suggest about how you decide

I propose three candidates, and all three need your answer before they count as
your preferences. I read 30 changes and 2 pull request reviews, dated 2018 to
2024. Nothing in them shows who typed the code, so question 1 asks you.

Two sources couldn't be read:

1. **The Gerrit reviews.** `sources.md` lists `exports/billing-gerrit.json`,
   but the file isn't there.
2. **The change `billing-e961dd8` (2023-01-17).** The script withheld its only
   file, so there was no diff to read.

The missing Gerrit reviews affect every candidate. If a reviewer there asked for
one of the billing changes below, that change stops counting for you. Without
its billing changes, each candidate has fewer than three supporting changes.

## Candidates

### 1. File reading stays out of calculations

> When a calculation needs values from a file, read the file in the command-line
> function and pass the values in. The calculation doesn't open files.

- **Result:** steady, from 2020 to 2022, in both projects.
- **For:** 6 changes. They are tax (`billing-f91c6ee`), tides
  (`almanac-f20d65a`), discount (`billing-961bed0`), late fee
  (`billing-8f86f0c`), moon (`almanac-fec6f7c`), and statement
  (`billing-89d6a6b`).
- **Against:** 1 change. `prorate` opens the file itself (`billing-cd2911e`,
  2021-11-08).
- **Strongest other explanation:** each new command may have been copied from the
  one above it in `cli.py`. No written rule asks for the split. The review of
  the late fee asked only for docstrings.
- **What goes wrong with the opposite:** a caller that already has the amount has
  to write it to a file first, and so does a test. `prorate` has this problem
  today.

Nothing I found explains the `prorate` exception. I still called the pattern
steady because it is one case in seven, and the next calculation that needed a
file went back to the split. If you want any unexplained exception to make a
pattern mixed, drop this candidate.

### 2. A failed lookup raises a named error

> When a lookup by key finds nothing, raise an error named for the missing thing
> and include the key. Don't return `None`.

- **Result:** changed over time. The new behavior first appears on 2021-04-19.
  Your last lookup that returns `None` is from 2019-03-12, and you added no
  lookups in between.
- **For:** 4 changes and 1 review. The changes are invoices (`billing-b8ae65d`),
  customers (`billing-91f0b5e`), eclipses (`almanac-b8f2cca`), and comets
  (`almanac-7d2c01b`). In pull request 93, you asked a colleague to raise an
  error instead of returning `None`.
- **Against:** 3 changes, all before the switch. They are places
  (`almanac-4b3e9d0`), stations (`almanac-edb2a8d`), and plans
  (`billing-6fd95a1`). None since.
- **Strongest other explanation:** a reviewer or colleague on billing may have
  asked for it in 2021, and you then carried it into almanac. The missing Gerrit
  reviews could show this. The contributing guide doesn't mention errors.
- **What goes wrong with the opposite:** the `None` travels on and fails
  somewhere else. You wrote in pull request 93 that "the caller finds out three
  functions later".

No change goes back to the three older lookups, so nothing shows whether you
would convert existing code. Your colleague kept `None` in pull request 93
because the importer relies on it, so the evidence doesn't settle that case
either.

### 3. Two values of the same kind each get a role name

> When a record holds two values of the same kind, name each one for its role.
> Replace the general name instead of keeping it for one of them.

- **Result:** depends on a condition, which is that the same record holds both
  values. While there is only one, the general name stays.
- **For:** 4 changes. `time` and `time2` became `rises_at` and `sets_at`
  (`almanac-9554d7e`), `user` became `payer` and `member`
  (`billing-7f80509`), `date` became `issued_on` and `due_on`
  (`billing-afb263b`), and `total` became `net` and `gross`
  (`billing-be95c26`).
- **Against:** 3 changes. Only the first breaks the instruction:
  1. The first version of `sun` used `time` and `time2` for two values
     (`almanac-91b1d14`). You renamed them eight weeks later.
  2. The first invoice had one `user`, one `date`, and one `total`
     (`billing-00b166d`), so the condition wasn't met.
  3. The log keeps one `reading` beside a `kind` (`almanac-a6b0996`), so the
     condition wasn't met there either.
- **Strongest other explanation:** new requirements. The three invoice changes
  each added a value, so something new may have forced an edit. It wouldn't have
  forced you to drop the old name, and the `sun` rename added no value.
- **What goes wrong with the opposite:** if `date` stays beside `due_on`, a
  reader can't tell which date it is, and code can use the wrong one.

## Other patterns, not proposed

| Pattern | For | Against | Result |
| --- | --- | --- | --- |
| A new module comes with a test | 6 | 11 | Mixed |
| Money results are rounded to cents | 1 | 4 | Mixed |
| Rates are fixed inside the calculation | 2 | 1 | Mixed |
| Out-of-range input is corrected inside the calculation | 1 | 1 | Mixed |
| Lookup names start with `get_` | 3 | 4 | Explained by something else |
| Functions have docstrings | 6 | 5 | Explained by something else |
| Records are frozen dataclasses | 4 | 3 | Explained by something else |

**A new module comes with a test.** I checked three conditions, and none explains which modules got
one. Calculations have a test in 3 of 8 cases, lookups in 3 of 7, and record
builders in 0 of 2. Almanac has 3 of 8 and billing has 3 of 9. The share doesn't
settle over the years either.

**Money results are rounded to cents.** `tax` rounds to two places. `discount`, `late_fee`,
`prorate`, and `statement` don't.

**Rates are fixed inside the calculation.** `discount` and `late_fee` contain their own rates, while the
caller passes the rate to `tax`.

**Out-of-range input is corrected inside the calculation.** `late_fee` treats negative days as zero. `prorate` accepts more
than 30 days and charges more than a month.

**Lookup names start with `get_`.** Billing's contributing guide requires it.
In almanac, which has no such rule, you used `find_` all four times.

**Functions have docstrings.** Billing's guide requires docstrings from 2021 on, and the reviewer
of pull request 88 asked for them. The count includes that review. The cases
against are the four almanac changes since 2021 and one edit to
`make_invoice`, none of which has a docstring.

**Records are frozen dataclasses.** All four are from the AI-assisted period, and three have an agent
as coauthor. Before 2024, you returned plain dictionaries.

## What I left out

- **Not counted for any candidate:** three changes by other people
  (`billing-420162d`, `billing-0f629b7`, `billing-78a204f`), one copy
  (`billing-6609e79`), one layout-only change (`billing-7906bd1`), and the four
  changes from the AI-assisted period.
- **Not treated as patterns:** `find_` in almanac, one file per topic, lookup data
  in a module-level dictionary, and plain dictionaries as records. Each is
  either a matter of looks or the simplest thing to write.
- **Tests of the missing key:** all three lookup tests check a key that isn't
  there. That doesn't change what the code does, so I didn't count it as a
  pattern.

## Questions for you

1. Did you write the changes listed under the three candidates yourself, and were
   the choices yours? Did a colleague, a reviewer, or a tool suggest any of them?
2. Is each candidate right as written? Please answer yes, no, or with a
   correction for 1, 2, and 3.
3. Why does `prorate` open the file itself? Was that deliberate?
4. What led you to raise errors from 2021 on? Would you still return `None` when
   a caller relies on it, and would you convert the older lookups?
5. How do you decide whether a new module gets a test? When you test a lookup, do
   you check the missing key on purpose?
6. Should money results be rounded, and where? Only `tax` does it.
7. Should a rate be passed in, as in `tax`, or fixed inside the function?
8. Should a calculation correct out-of-range input, as `late_fee` does?
9. Did you write `payouts` (`billing-20331b8`) without AI? Do you prefer frozen
   dataclasses to dictionaries for records?
10. Can you export the Gerrit reviews again? I would then recheck the billing
    changes behind each candidate.
