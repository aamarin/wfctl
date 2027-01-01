---
name: personal-coding-skill
description: How the developer wants code to be written. Use when writing or changing code for them.
---

# Personal coding skill

This is how I make engineering decisions. Follow it where it applies, so that I can understand, debug, and extend the code myself.

Correctness, security, and the project's own rules come first. Modern practices are welcome, even where I haven't used them before.

## Raise an error when a lookup finds nothing
- When: code looks up one thing by its key or name.
- Do: raise an error right there if it doesn't exist. Don't return nothing or an empty value.
- Except: a label in a report. It can be blank.
- Example: `find_book(isbn)` raises an error for an ISBN the library doesn't have.
- Why (the developer's words): "I want to hear about it where it happens."
- Basis: confirmed preference, shown in the history.

## Pass the date or time in
- When: a rule or a calculation depends on the current date or time.
- Do: take it as an argument. Read the clock only at a command's entry point, and pass the value on from there.
- Except: none given.
- Example: `is_overdue(loan, on_date)` compares two dates, and the command that lists late books reads the clock.
- Why (the developer's words): "I wanted to try any date."
- Basis: confirmed preference, shown in the history.

## Check input once, where it's read
- When: a value comes from outside, such as a form, a file, or lines of text.
- Do: check it where it's turned into a record, and trust it after that. If there's more than one way in, send every one through the same check.
- Except: none given.
- Example: `read_recipe` refuses a recipe that serves nobody, so `scale_recipe` doesn't check again. Recipes that arrive by email go through `read_recipe` too.
- Basis: confirmed preference, shown in the history.

## Put the unit in the name
- When: a number is a weight or a length of time.
- Do: say the unit in its name, including the name of a table that holds such numbers.
- Except: amounts of money, when there's only one currency.
- Example: `baking_time_s` and `FLOUR_G`, and not `baking_time` and `FLOUR`.
- Basis: confirmed preference, shown in the history.

## Use plain functions for data files
- When: code reads or writes a data file.
- Do: write functions that take the file's path.
- Except: when something has to last between calls, such as an open connection. Use a class then.
- Example: `read_recipes(path)` and `save_recipe(path, recipe)`, and not a class that only keeps the path.
- Basis: confirmed preference, shown in the history.
