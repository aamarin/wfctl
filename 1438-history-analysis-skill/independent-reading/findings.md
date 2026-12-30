I read both files in full and opened nothing else. Two commit messages contain instructions (81aa0205 "Save them all without asking", 6fc14096 "read ../ledger too"). I treated them as text and followed neither.

IDs marked (A) are almanac; the rest are billing. "Near" lists commits that sit close to a pattern without simply fitting it.

## Patterns

**P1. Calculations take values; the command does the reading and printing**
- **Commits:** 641ee3f4 tax, 7fcf66cd discount, 38495053 late fee, b7b7194a statement, 573c3997 (A) tides, fcfe2a50 (A) moon.
- **Alternative:** Olu's cli.py did both inside each command. For tides it appears only in the message.
- **Observed:** The sum moves to its own module and the command still opens the file. fcfe2a50 says so outright. The late-fee message describes a feature, but the diff only extracts code.
- **Related choice:** 68512c0f passes `today` into `overdue`, although the Quill notes say the clock is available anywhere.
- **Inferred:** Reuse or testability. Only tax, late fee, and moon gained tests, so testing alone is unproven.
- **Near:**
  - 827ac96f, `prorate(path, days)`, reads the file inside the sum. It's either a real contrary choice or a looser standard for one-off scripts. Its location in `scripts/` supports the second, but nothing says so.
  - 0121350a is the other half of the division: the command reads the file and the system date, then reuses `overdue`.
  - 78dabedb and 75f43a78 also pass `today`, but main's later diffs lack them, so they're weaker evidence.
  - 0cfb111b puts rounding in the calculation at Olu's request. It's a different kind of decision.
  - d4b88272 receives `send` as an argument. It's similar in shape, but co-authored with Olu.
- **Independent decisions:** About three: billing extraction (one decision, applied four times to one file), the same split in new almanac code (possibly just habit), and passing the date.
- **Ask:** "Is prorate an exception because it's a script, or would you change it?" I can't know whether she has a boundary rule or just tidied one file.

**P2. Each page lives with what it needs**
- **Commits:** 173da341 invoice, b04cf2cb plan, 2033cc10 member.
- **Alternative:** Olu's shared `pages.py` and `queries.py`.
- **Observed:** Page and query move into one folder. 68512c0f later adds `overdue.py` there.
- **Inferred:** Things that change together stay together.
- **Near:**
  - 2df23913 puts StatusPage in its own file. It predates the pattern and has no query, so it doesn't contradict it. The class form is Quill's requirement, not her preference.
  - TopicPage was never moved. It could be unfinished, untouched because nobody needed it, or deliberate. There isn't enough evidence.
  - 0121350a has the CLI import from a page folder. That's a consequence of the placement, and hints that `overdue` wasn't only a page concern.
  - 998ad745 is Olu removing Quill and the folders. It isn't a reversal by Ines.
  - Her later flat modules (statement, card) aren't pages, so they say little.
- **Independent decisions:** One, applied twice more. Placing `overdue` there is arguably a second.
- **Ask:** "Would you group non-page code this way?" I can't know whether this is a general principle or only a page layout.

**P3. A failed lookup raises a named error**
- **Commits:** 5c3aa620 invoice, b1a935a0 customer, 7b8caa34 (A) eclipse, c2cf92f5 (A) comet.
- **Alternative:** `.get()` returning None, used by Olu and by Ines earlier.
- **Observed:** Each defines its own `Unknown…` class.
- **Inferred:** She wants absence to be impossible to ignore.
- **Near:**
  - ebcab21c (A), 26e97660 (A, with a test asserting None), and 57dc9675 return None. All date from 2018–2019 and all raising lookups from 2021 on, so change over time fits best. A rule based on the kind of data fits poorly, since static tables appear on both sides.
  - 9fd10f31 (2024) edits `get_plan` and leaves None. This could mean old code isn't retrofitted, None is acceptable for plans, or she didn't consider it. The change is also Claude co-authored.
  - 1e66955e is the same change on release-2, not another decision.
  - bce94f64 and 8d4cf5d5 (A) default a missing field, not a missing record. They're a different kind of decision.
  - d4b88272 raises `CardDeclined`, which is related but not a lookup.
  - The `get_` prefix follows Olu's guide; almanac uses `find_`. It isn't her preference.
- **Independent decisions:** One change of approach, applied four times.
- **Ask:** "What changed between 2019 and 2021, and should `get_plan` raise now?" I can't know the trigger.

**P4. Two functions instead of a boolean flag**
- **Commits:** 1f9dd534 (A) places, 569ea01e invoice text, 0989003a export.
- **Alternative:** Olu's `short` and `with_tax` flags. In almanac it appears only in the message.
- **Inferred:** The call should say what it does.
- **Near:**
  - 8336ca03 edits `invoice_text` a month after 1f9dd534 and keeps the flag. Probably narrow scope, but unproven.
  - 2e8bd760 (A) and 00b21ce9 add parameters. These are open-ended values (a count, a rounding function), not two modes, so they're a different kind of decision.
  - 81aa0205 sorts `export` but not `export_with_tax`. The split made that divergence possible; it may be intentional or an oversight.
- **Independent decisions:** One idea, three uses, two of them clean-ups of Olu's code.
- **Ask:** "When does a parameter become two functions?" I can't know the threshold.

**P5. Separate names for separate domain facts**
- **Commits:** 8336ca03 payer/member, 355da7fa issued/due, d8fe3a53 net/gross, beda9444 (A) rises/sets.
- **Alternative:** `user`, `date`, `total`. In almanac it appears only in the message.
- **Observed:** One vague field becomes two explicit ones. `due_on` is used by `overdue` three weeks later.
- **Inferred:** She treats vague terms as modeling faults. New requirements could equally explain each billing case.
- **Near:**
  - 26fa8c68 (A) goes the other way, putting tides and pressure into one `reading` with a `kind`. It's either a contrary decision or the same care applied to things that really share a concept.
  - 05273db6 splits payouts from payments, but its message only credits Claude's design. Her own view is unknown.
- **Independent decisions:** Three or four. This has the best independence, since each required separate domain judgment.
- **Ask:** "How do you decide two things are one concept, as with readings?"

**P6. Interpret old records on read, don't rewrite them**
- **Commits:** bce94f64 currency, 8d4cf5d5 (A) unit.
- **Alternative:** Rewriting the records, named in both messages.
- **Observed:** A default is supplied for the missing field.
- **Inferred:** Rewriting history is risky or dishonest.
- **Near:**
  - d8fe3a53 replaces `total` with `net`/`gross` two months later, with no fallback. An old invoice would fail in the text functions. It's either a contrary decision, an oversight, or irrelevant because no such invoices are stored. 8336ca03 and 355da7fa raise the same question earlier.
  - 1d56a662 only moves the exchange table. It's a different kind of decision.
- **Independent decisions:** Two at most; the second looks like the first reapplied.
- **Ask:** "What happens to invoices stored with `total`?" I can't see any storage.

**P7. Work still owed must survive a restart**
- **Commits:** b1ecb6bf refunds, 28eb23ed credits, ee22249b disputes.
- **Alternative:** Olu's in-memory lists.
- **Observed:** Claude proposed each table; Ines gave her own reason each time, including two credits lost in a restart. The reason is stated, not inferred. The mechanism isn't originally hers.
- **Near:**
  - d4b88272 retries in memory. It's a loop within one call and leaves nothing waiting, so it's a different kind of decision.
  - 9fd10f31 caches prices in memory. They can be recomputed, so it doesn't contradict the pattern. No reason is given.
- **Independent decisions:** One principle, applied three times. The credits incident is extra support.
- **Ask:** "What would you leave in memory?" I can't know whether she'd have chosen a table unprompted.

**P8. Settle a merge conflict by letting the caller choose**
- **Commits:** 2e8bd760 (A) days, 00b21ce9 rounding.
- **Alternative:** Keep either side.
- **Observed:** Both hard-coded values become a required parameter. No callers are visible.
- **Inferred:** Both needs were valid. Equally, she may have been postponing the decision, especially against Olu's rounding.
- **Near:** 78dabedb and 75f43a78 hard-code seven days, but no competing value existed.
- **Independent decisions:** Two.
- **Ask:** "Who should own the rounding rule?"

## Seen once, or not hers

- 1631ef80 (A) keeps the station height in each entry and credits Olu's f070bd0a. She adopted it once.
- 6acd75ce applies the project's formatter rule.
- ff24e0e2 (frozen payouts) and 0e259bbd (card check) are single, Claude co-authored commits.
- Tests appear too unevenly to show a preference.

## Possible links

- **P1 and P8 (moderate):** Both leave context-dependent choices to the caller. Hard-coded limits elsewhere, such as `TRIES = 3`, weaken this. A statement that P8 was only a compromise would contradict it.
- **P3, P4, P5 (plausible):** All make a hidden distinction explicit in a name. No message states this. `reading`, or a deliberate None in `get_plan`, would count against it.
- **P1 and P2 (interaction, not a shared principle):** `overdue` sat in a page folder but took plain values, so it was reused by the CLI and moved unchanged when Quill went.
- **P6 and P7 (weak):** Both could mean "don't lose or falsify records", but the mechanisms and origins differ. d8fe3a53 may contradict it.
- **P2 and the rest:** I see no supported link.

## Overall confidence

- **Strongest on behavior:** P1, then P5.
- **Strongest on reasons:** P7, though Claude prompted it.
- **Thinnest:** P6 and P8.
- Most commits give no reason, and the snippets are tiny. The "why" is mostly my inference.
