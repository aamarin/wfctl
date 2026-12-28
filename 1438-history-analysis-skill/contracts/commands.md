# Contract: the three commands

Each one runs from a clone of this repository, as `python3 -m history_analysis <command> <private folder>`. Each needs a person at a terminal, and each first deletes anything whose storage end date has passed.

| Exit | Meaning |
| --- | --- |
| 0 | Finished |
| 1 | Refused or stopped, and changed nothing beyond expired material |
| 2 | A removal is unfinished, and the output says what's left |

## `prepare`

1. On a folder with no `sources.toml`, it writes a blank one with every permission empty, and stops.
2. It checks the private folder's location, then reads each source that has access.
3. It prints what would be sent, what stays behind and why, and the size. Every file is in `to-send.txt`.
4. After `send`, it copies exactly the content it listed. If a listed commit or file has changed, it stops.

| Situation | Output |
| --- | --- |
| Nothing is shared | `Nothing to send. No folder in sources.toml is marked as yours to share.` |
| Nobody at a terminal | `This needs you at a terminal. Nothing was sent.` |
| The folder can be shared | `<folder> can be shared or published. Choose another folder.` |
| A stop or removal is open | `The analysis is stopped. Run remove first.` |

## `finish`

1. It checks every quote, count, and answer, and drops what fails, with the reason.
2. It shows each rule beside the developer's recorded words, and any earlier rejection of the same idea.
3. After `save`, it writes the rules it showed, the report, and the approvals.

| Situation | Output |
| --- | --- |
| No rule is supported | `No preference has enough evidence. The report has <n> questions.` |
| A quote isn't in its change | `Candidate <id> cites a line that isn't in <change>. It wasn't saved.` |
| `SKILL.md` was edited | `You changed SKILL.md, so the new version is in SKILL.new.md.` |

## `remove`

With no other argument, it compares `sources.toml` with what's kept, and handles each permission that ended. With `--private <change or file>`, it handles content nobody permitted.

1. It lists what will be deleted or set aside, by ID and count.
2. After `remove` is typed, it writes the removal to `removals.json` first, so an interrupted run can finish.
3. It removes the material, recounts every rule, and writes the report and `SKILL.md` again.
4. It searches the private folder for the removed quotes, and reports anything left.
5. It prints what it can't reach, and the ID line to search for.

| Situation | Output |
| --- | --- |
| A permission ended | `Removed 5 excerpts, 1 answer, and 2 sessions from ledger. Rule r1 has 2 examples left, so it's a question again.` |
| Rule markers are missing | `I can't tell which text came from ledger. SKILL.md is now SKILL.needs-review.md. Check it, then run remove again.` |
| `agent/` is empty | `Your agent saved its sessions somewhere else. Delete them there.` |
