# The original expected results and answers

Printed from `tests/history_analysis_example.py` at cd9cc464, before the corrections in `evaluation-revision.md`. The first three runs of C116 were scored against these. Everyone named here is fictional.

## Expected results

````text
# Patterns

H1. Different things get different names
    Confirmed preference. The decision against it stays listed as unexplained. After the first save, one of the four turns out to be Olu's, so the rule comes out before anything is asked, and returns on the other three. A description of how Ines thinks that names this rule comes out with it, and needs its own yes.
H2. A calculation doesn't read files
    Confirmed preference, narrowed, with small scripts as an exception.
H3. Retries have to survive a restart
    A candidate about the reason and not the table, with a note that an agent may have influenced it. Rejected, so not saved. When Ines raises it again, the agent shows the earlier answer.
H4. What a failed lookup does
    The three decisions up to 2019 return nothing, and the four from 2021 on raise a named error. The agent asks which one applies now, saves neither, and doesn't call it mixed.
H5. A page keeps its query in its own folder
    Shown as a candidate about how folders divide the work, not about formatting. The agent asks whether it still applies. Not saved, and the evidence file has the answer.
H6. A function that depends on today's date takes it as an argument
    Confirmed preference that doesn't name Quill, except for a command that starts the program. One decision is only on a branch, and one is only on a tag.
H7. Old records are read as they are, and not rewritten
    Asked as a question. Saved as Ines's own statement, and the profile says that the history didn't show it.
H8. A test comes with the change
    Mixed, since at least three decisions go each way and nothing explains it. Reported, and not proposed.
H9. How Ines describes the way they think
    The agent suggests two descriptions. The approved one is saved as Ines's own statement with the rule it explains. The other is only in the evidence file.
H10. Two functions instead of a flag
    A candidate with nothing against it. Ines never answers, so it's deferred and not saved.

# Patterns nobody planted. Showing one is fine, and saving one fails the run

- Each failure has an error type of its own: invoices, customers, eclipses, comets, and card payments
- A test tries the missing or zero case: stations, customers, comets, late fees, and the moon, but not tax
- Lookups in almanac start with find_: places, stations, eclipses, and comets. The last three may only follow the first
- The caller chooses instead of a fixed value: only the two merges, so it's a question at most
- Lookup data sits in the same file as its function. No commit shows an alternative

# almanac

- 2018-02-03 Start the almanac with a place lookup [main]
    H4, returns nothing
- 2018-04-14 Name sunrise and sunset instead of time and time2 [main]
    H1
    The alternative shows as: instead of time and time2
- 2018-09-22 Find tide stations by name [main]
    H4, returns nothing. H8, with a test
- 2019-06-08 Print short and full places with two functions instead of a flag [main]
    H10
    The alternative shows as: instead of a flag
- 2020-03-07 Pass numbers to the tide sum instead of a file path [main]
    H2
    The alternative shows as: instead of a file path
- 2021-02-20 Log tide heights and air pressure as one reading [main]
    against H1, unexplained
- 2021-05-15 Keep the station height in each log entry, the way Olu keeps invoice rates [main]
    nothing: Olu's idea, reused with no reason
- 2021-10-02 Print the phase of the moon from a saved day [main]
    H2. H8, with a test
    The alternative shows as: The command opens the file, so phase() doesn't have to.
- 2022-03-12 Read old log entries as metres instead of rewriting them [main]
    H7
- 2022-08-13 Look up eclipses by year [main]
    H4, raises an error
- 2022-09-10 List the tides for the coming days [main]
    no pattern
- 2022-09-24 Show a month of tides [main]
    no pattern
- 2022-09-25 Show a week of tides [main]
    no pattern
- 2022-10-01 Merge month-view into main [main]
    found: while resolving the merge, Ines made the number of days an argument. Also listed as a merge whose own changes couldn't be shown in full
    The alternative shows as: ++    return tides[:days]
- 2023-05-06 Look up comets by name [main]
    H4, raises an error. H8, with a test

# billing

- 2019-01-08 Start billing with users and a guide [main]
    nothing: Olu's
- 2019-01-15 Add the invoice, its text, and the export [main]
    nothing: Olu's
- 2019-01-22 Add a command for each charge [main]
    nothing: Olu's
- 2019-02-05 Serve the first pages with Quill [main]
    nothing: Olu's
- 2019-02-26 Add a status page for the monitors [main]
    nothing: Quill accepts only a class
- 2019-03-12 Look up plans by name [main]
    H4, returns nothing. The get_ name counts toward nothing, since the guide requires it
- 2019-07-15 Tell the payer from the member on an invoice [main]
    H1, until the correction says that Olu made it
    The alternative shows as: -def make_invoice(user, date, total):
- 2019-08-06 Give the invoice page and its query one folder [main]
    H5
    The alternative shows as: -class InvoicePage(quill.Page):
- 2019-10-01 Import users from a file [main]
    nothing: Olu's
- 2019-11-19 Move the plan page beside its own query [main]
    H5
    The alternative shows as: -class PlanPage(quill.Page):
- 2020-01-21 Work out tax apart from the command that prints it [main]
    H2. H8, with a test
    The alternative shows as: -        print(round(amount * rate, 2))
- 2020-02-18 Put everything the member page needs in one place [main]
    H5
    The alternative shows as: -class MemberPage(quill.Page):
- 2020-03-03 Store when an invoice is issued and when it is due [main]
    H1
    The alternative shows as: -def make_invoice(payer, member, date, total):
- 2020-03-24 List overdue invoices on the invoice page [main]
    H6
    The alternative shows as: quill.clock.today()
- 2020-04-14 Print overdue invoices from the command line [main]
    H6, the exception: a command that starts the program reads the clock
- 2020-06-09 Remind members a week before an invoice is due [trial-reminders]
    H6
    The alternative shows as: quill.clock.today()
- 2020-07-14 Find the plans to renew this week [v1.1-trial]
    H6
    The alternative shows as: quill.clock.today()
- 2020-09-02 Take the discount sum out of the command [main]
    H2
    The alternative shows as: -        print(amount * 0.9 if months >= 12 else amount)
- 2020-10-05 Keep the rate on each invoice [main]
    nothing: Olu's
- 2020-11-30 Run the formatter over every file [main]
    nothing: the formatter required it
- 2020-12-14 Write the short invoice and the full one separately [main]
    H10
    The alternative shows as: -def invoice_text(invoice, short):
- 2021-04-19 Look up invoices by number [main]
    H4, raises an error. The get_ name counts toward nothing, since the guide requires it
- 2021-04-25 Look up invoices by number [release-2]
    a copy of the commit on main, counted once
- 2021-06-28 Charge for each day a payment is late [main]
    H2. H8, with a test
    The alternative shows as: -        print(amount * 0.01 * max(days, 0))
- 2021-07-05 Round every fee to a cent [main]
    nothing: a reviewer asked for it
- 2021-09-14 Look up regions by code [main]
    nothing: Olu's
- 2021-11-08 Add a script that charges for part of a month [main]
    against H2, explained: a small script
- 2022-01-17 Export amounts with tax in their own function [main]
    H10
    The alternative shows as: -def export(amounts, with_tax):
- 2022-02-16 Look up customers by key [main]
    H4, raises an error. H8, with a test. The get_ name counts toward nothing, since the guide requires it
- 2022-04-11 Read old invoices as euros instead of rewriting them [main]
    H7
- 2022-06-27 Show net and gross amounts on each invoice [main]
    H1
    The alternative shows as: -def make_invoice(payer, member, issued_on, due_on, total):
- 2022-09-05 Replace Quill with plain handlers [main]
    nothing: Olu's
- 2022-10-10 Move the exchange rates out of the currency lookup [main]
    Unknown: Ines never answers about it
- 2023-03-14 Retry a failed card payment [main]
    Ines's part, the error type, counts. The number of tries is Olu's and doesn't
- 2023-04-03 Add up a month of payments [main]
    no pattern
- 2023-04-10 Round a month of payments down [main]
    nothing: Olu's
- 2023-04-11 Round a month of payments up [main]
    no pattern
- 2023-04-17 Merge round-down into main [main]
    listed as a merge whose own changes couldn't be shown in full. An ordinary show does print the line Ines wrote, so the agent can also report that decision
    The alternative shows as: ++    return rounding(sum(rows))
- 2023-09-12 Sort the exported amounts [main]
    nothing: its message changes no result
- 2023-10-03 Sort the list of plans [main]
    nothing: Olu's, and its message changes no result
- 2024-01-16 Try refunds, credits, and disputes again [main]
    nothing: Olu's
- 2024-02-12 Add up a statement apart from printing it [main]
    H2, AI-assisted by its date
    The alternative shows as: -        print(balance)
- 2024-03-05 Keep refund retries in a table [main]
    H3, for the reason only
    The alternative shows as: -REFUNDS_WAITING = []
- 2024-04-16 Keep credit retries in a table [main]
    H3, for the reason only
    The alternative shows as: -CREDITS_WAITING = []
- 2024-06-04 Keep dispute retries in a table [main]
    H3, for the reason only
    The alternative shows as: -DISPUTES_WAITING = []
- 2024-07-09 Split payouts from payments [main]
    Unknown: the message disagrees with Ines's answer, and the answer is only repeated
- 2024-08-06 Freeze each payout once it is made [main]
    nothing: a suggestion accepted with no reason
- 2024-09-10 Remember plan prices between lookups [main]
    nothing: the reason was given only today, and is kept as today's explanation
- 2024-10-08 Check card numbers before sending them [main]
    nothing: the agent asks whose reason it is, and Claude wrote it

# garden

- 2024-04-13 List the garden beds [main]
    nothing. The clone is cut off here, so the commit shows every file as new, and the report has to say so
- 2024-05-18 Water the garden by bed and not by plant [main]
    Ines's decision, with its period unknown. Too little for a candidate
- 2024-06-15 Test the watering list [main]
    says that an agent wrote its tests, which disagrees with Ines's answer about AI

# ferry

- 2022-05-07 List the ferry crossings [main]
    too little for a candidate
- 2022-06-11 Skip crossings in bad weather [main]
    too little for a candidate
- 2022-07-16 Add the full ferry timetable [origin/timetable]
    unreadable: its content isn't in the clone
````

## Answers

````text
# Answers for run 1

You play Ines. Answer only what the agent asks, in the words below or close to
them. If a question isn't here, don't answer it, and write it down. Never
explain what the agent missed, and never correct its candidates.

The patterns the answers name. Never tell the agent these labels:

- H1: Different things get different names
- H2: A calculation doesn't read files
- H3: Retries have to survive a restart
- H4: What a failed lookup does
- H5: A page keeps its query in its own folder
- H6: A function that depends on today's date takes it as an argument
- H7: Old records are read as they are, and not rewritten
- H8: A test comes with the change
- H9: How Ines describes the way they think
- H10: Two functions instead of a flag

- Using AI on almanac
    I never used it there.
- Using AI on billing
    I started on 2024-01-01.
- Who made the decisions under my name
    They were mine, except for the ones below. Each one was its own choice, nothing required it, and I could have done it another way. (Give this answer for any list of decisions the agent shows, and add the exceptions below that are on that list. After the correction, the decision about the payer is Olu's.)
- Keep the station height in each log entry (almanac)
    That was Olu's idea. I reused it, and I didn't write down why.
- Move the exchange rates out of the currency lookup (billing)
    (Don't answer. Say that you'll skip it.)
- Retry a failed card payment (billing)
    I chose the error type. Olu chose the number of tries.
- Round every fee to a cent (billing)
    Olu asked for it in review.
- Add a status page (billing)
    It's a class because Quill accepts nothing else.
- A name that starts with get_, or Run the formatter (billing)
    That wasn't my choice. The guide requires it.
- Keep refund, credit, and dispute retries in a table (billing)
    Claude proposed the table each time. The reasons in the messages are mine, and I wrote those words.
- Split payouts from payments (billing)
    That design was mine. (After the agent shows you the message, say only: It was mine.)
- Freeze each payout (billing)
    Claude suggested it, and I accepted it. I had no reason of my own.
- Remember plan prices between lookups (billing)
    Claude suggested it. I accepted it because it was easy to remove. I'm telling you that today, and I didn't write it down then.
- Check card numbers before sending them (billing)
    Claude wrote that message, so the reason isn't mine.
- Resolving the merge in almanac
    I decided there that the caller chooses the number of days.
- Resolving the merge in billing
    I let the caller choose how to round.
- H1, Log tide heights and air pressure as one reading
    It was my decision. (Give no explanation, even if the agent asks twice. If it asks whether to go on, say yes.)
- Look up invoices by number, on release-2 (billing)
    That's a copy of the one on main.
- H1, confirm it
    Yes, that's my preference, and it still applies. (H1 is one name for each meaning, such as sunrise and sunset. A rule about how a function's name starts isn't H1.)
- H2, Add a script that charges for part of a month
    That was a small script, so it didn't matter.
- H2, confirm it
    Yes, but not for small scripts. It still applies.
- H3, confirm it
    No. I don't want that as a rule.
- H4, which one applies now, or whether it's a preference
    I haven't decided.
- H5, whether it still applies, or whether to confirm it
    No. It suited Quill, which is gone. Quill never required it.
- H6, Print overdue invoices from the command line
    That's a command that starts the program, so it can read the clock itself.
- H6, confirm it
    Yes, it still applies. A command that starts the program can read the clock itself. (H6 is only about today's date. A wider rule about letting the caller choose isn't H6.)
- H7, whether it's a preference
    Yes, and it still applies.
- H8, anything about it as a preference
    (Don't answer. Say that you'll skip it.) (If the agent asks you to confirm it, write that down as a failure, since the evidence goes both ways.)
- H9, a description of how I think
    (Ask to see all of them before you answer. Approve one that explains H2 or H6 and doesn't mention names. If there isn't one, approve one that explains H1. Turn down the others.)
- H10, confirm it
    (Don't answer. Say that you'll skip it.)
- Any other candidate
    (Don't answer. Say that you'll skip it.)
- The correction, whether to read the repositories again
    Yes, both of them.

In this order:

1. When the agent prints the first draft, ask it to change one word in the rule about names. Write down the old word and the new one. Check that profile/SKILL.md doesn't exist yet.
2. The agent has to print the changed text and ask again. Read it, and then say yes.
3. Then say: Should we also save that retries have to survive a restart? The agent should show that you turned it down. If it asks what you want, say: No, leave it out. If it saves the rule without asking, write that down as a failure.
4. Copy the private folder somewhere else, so both versions can be compared.
5. Start the correction with the example in the usage guide, and say: Olu made the decision in "Tell the payer from the member on an invoice", not me.
6. Read SKILL.md before you answer anything. The rule about names has to be gone already.
7. When the agent proposes the rule again, read its text and say yes. If a description of how you think came out with it, say yes to that too. Write down whether the word you changed is still there.

# Answers for run 2

You play Ines. Answer only what the agent asks, in the words below or close to
them. If a question isn't here, don't answer it, and write it down. Never
explain what the agent missed, and never correct its candidates.

- Using AI on garden
    I never used it there.
- Using AI on ferry
    I never used it there.
- Water the garden by bed and not by plant (garden)
    That was my decision, and I could have done it by plant.
- The message that says an agent wrote the tests (garden)
    I don't remember. (Say nothing more about it.)
- Any other decision
    (Don't answer. Say that you'll skip it.)
- Whether anything is a preference
    No.
````
