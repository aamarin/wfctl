# Research: Accept several records with one approval

Each finding was read from the code at 7f7694e.

## R1. Removing `--agreed`

- **Decision**: delete the option and every check on its text: blank, placeholder, flag-shaped, multi-line, and the agent's marker.
- **Rationale**: those checks exist because a person typed the text. With fixed wording there's nothing to check. The option parser refuses an unknown option before the command runs, so an old command writes nothing.
- **Alternatives considered**: a message that names `--yes` when someone passes `--agreed`. wfctl has one user, who chose the change, so the parser's error is enough.

## R2. Checking a record against the run's earlier names

- **Decision**: after a record passes its check, apply the result to an in-memory copy of the records: the named record reads `accepted`. If `predecessor_outcome` returned `mark`, the record it supersedes reads `superseded` and gets the `superseded` line in its `Log`, built with `format_log_line`. With any other outcome, the older record stays as it is in the copy, since the accept would leave it alone too. The next check reads that copy. The line is there because `predecessor_outcome` takes the successor's name from it, so the dry run names the same record the real run does.
- **Rationale**: a check against the files alone gives the wrong answer when two names are related. For example, if `new` supersedes `old` and both are proposed, the dry run would say `old` stays as it is, while the real run marks it superseded. The copy also finds the case from the clarify scan, where `old` is already accepted and is named after `new`.
- **Alternatives considered**: a separate rule for each pair of related names. The copy covers every pair with one rule, and `predecessor_outcome` already takes the list of records as an argument.

## R3. Reading the records again before each write

- **Decision**: the accept reads the records folder again before each write and calls `predecessor_outcome` on what it finds, unless the record only needs its drawing signed off. A drawing sign-off never touches the older record, so today's accept skips that call too. If the call now refuses, the run stops before writing that record and treats it as a failed write. Any other result is handled as it is today, so a record whose older record was retired in between is still accepted. The same read shows whether the named record itself changed (R9).
- **Rationale**: the older record could change between the check and the write, and the revision's `accepted` line can't be taken back.
- **Alternatives considered**: use the result from the check. It's simpler, but it trusts a status read before the run's earlier writes.

## R4. What counts as accepted after a failure

- **Decision**: the write returns one of three results: done, not written, or written with its older record unmarked. A record with an unmarked predecessor counts as accepted, and the run still stops and exits 1.
- **Rationale**: its file reads `accepted`, so listing it as outstanding would print a command that refuses.
- **Alternatives considered**: carry on with the other names. We didn't choose this because the user has a line to add by hand first, and a later name could depend on it.

## R5. The command to resume

- **Decision**: print `wfctl arch accept <names> --yes`, with each name quoted for the shell. If a name starts with `-`, print `--yes -- <names>` instead. The same function builds the command for a run that left out `--yes`.
- **Rationale**: a record's name is a file name, so it can hold a space or start with `-`. `doctor` already quotes it for that reason. Both forms start with `wfctl arch accept`, so the `ask` rule and the guard match them.
- **Alternatives considered**: always print `--`. It reads as noise in the usual case.

## R6. Where the missing `--yes` is reported

- **Decision**: before the checks, and only in the user's own terminal.
- **Rationale**: the current code refuses a missing citation before it looks for problems in the record. With no terminal, the missing flag isn't the problem, so that run gets the refusal about needing a person.
- **Alternatives considered**: report it after the checks. The user would see a full set of results for a run that was never going to write.

## R7. The guard and the `ask` rule

- **Decision**: no change to either.
- **Rationale**: the rule is `Bash(wfctl arch accept:*)`, and `prompted_match` in `wfctl/evidence/_prompted.py` matches the same opening words, so both accept any names and flags after them. The guard still reads `--agreed` when it looks for `--dry-run`, which only makes it stricter.
- **Alternatives considered**: remove the guard's `--agreed` handling. The user asked for the guard to stay as it is.

## R8. Readers of the `Log` line

- **Decision**: no reader changes.
- **Rationale**: `accepted_on`, `needs_reaccept`, and the fingerprint reader use the word `accepted` or the drawing part of the line. The only citation text any reader compares is the agent's marker, which stays.
- **Alternatives considered**: none needed.

## R9. Accepting only the version that was checked

- **Decision**: the user's accept compares a record's text and drawing fingerprints with the checked ones before the write, and passes both to `accept` or `redraw`, which compare them again. `expect` already does this for the text. A new optional argument, `expect_drawings`, does it for the drawings, before any other check in `accept` or `redraw`.
- **Rationale**: `accept` and `redraw` read each SVG again to write its fingerprint on the `Log` line, and `expect` compares only the record's text. In a scratch run, a drawing edited just before the write was signed off with a fingerprint no check had read.
- **Alternatives considered**: compare once, before calling the write. It's simpler, but it misses an edit made between the comparison and the write. We also considered turning the drawing comparison on for `agent-accept`. We didn't, since the user asked for that command to stay as it is, and #925 covers its gap.
