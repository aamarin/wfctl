---
status: rejected
governs: design-method, session-continuity
---

# An attempt is cleaned once, after its last session

## Context

The live scenario runner has to remove secrets from everything an attempt saves (`scenario-secrets-removed-first.md`). An attempt has about a dozen kinds of files, and the runner writes only some of them. `strace` writes the program record, Claude Code writes the subagent transcripts, and a wrapper program writes the call log. The same secret also looks different in each one, such as escaped inside JSON or split across two lines of the program record.

If a new kind of file is added later, a cleaner that has to be called for each one can be forgotten. That would save a secret with no error.

## Verified

- `live_scenarios/_attempt.py`: `add_event` appends each transcript line as it arrives, and `save_version` names a file by the hash of its text.
- `live_scenarios/_runner.py`: `_session` gives `strace` the path it writes to, and `_save_subagents` copies files that Claude Code wrote.
- `live_scenarios/_starts.py`: `_joined` puts back together a line that another process interrupted.
- `live_scenarios/_attempt.py`: `GitData.objects` reads every object in a saved repository, including ones no branch reaches.
- In a trial on the 247 saved examples, replacing a file's text and then its old ID everywhere kept every example readable.
- gitleaks 8.30.1 skips a line that ends in `gitleaks:allow`, and it reads `.gitleaks.toml` from the folder it scans. In a trial, each one hid a made-up token. Passing the text on standard input with `--ignore-gitleaks-allow` found both copies of the token.

## Assumed

- One pass takes seconds, not minutes, on a full attempt. Timing it on an attempt the size of #1190's largest transcript would show otherwise.
- The raw folder fits on the disk that holds the temporary folder. #1190's seven transcripts took 5.3 MB in total.

## Direct baseline

Call a `clean` function in each method that writes, such as `add_event`, `save_status`, and `save_version`. The files that outside programs write never pass through those methods, so each one stays uncleaned until someone adds a call for it. No new module or folder is needed.

## Decision

Every writer keeps writing plain files, but in a raw folder. After the last session, one pass in `_cleaning.py` walks every file in that folder, whatever its name. It opens each file by type, removes what `_secrets.py` finds, and writes the clean copy. It then opens the clean copy from the start and searches it again. If it can't open a file, the attempt isn't stored, so a new kind of file can stop a save but can't slip through one.

gitleaks can skip a whole text and still report success. Each search ends with a made-up token, and the search fails if gitleaks doesn't report it. This proves only that gitleaks read to the end. It can still miss a secret, so the pass also looks for the exact values the runner knows. Many of gitleaks' rules find a token only before a space, a quote, or the end, so each long word is also searched on its own line.

Some output can hide a token from both searches, such as text with color codes or a word diff. If a transcript has it, the pass puts a marker in place of that whole field, since each line there is JSON with its own fields. The checks already run on the raw and the clean copy, so a check that needs the missing output finds something else and waits for a person. In any other file, the attempt isn't stored.

Binary files can have bytes that look like terminal codes, and Git writes some in every repository. A snapshot leaves out the ones a program can make again and no check reads: compiled Python, Git's index, and Git's optional caches. For the two that Git needs, the pass checks what the bytes are. It skips the raw IDs in a folder's listing only when each one is an object it also searches, and it skips a pack's index because Git makes the same index from the pack. If Git makes a different one, the attempt isn't stored, since the pack could hold an object the index doesn't name. Both are still searched for secrets. Every other file gets the full check, whatever it's called.

A recommendation is the only new text added after an attempt is stored, so the runner searches it on its own and refuses one that holds a secret. A recheck reads only clean files, so what it adds needs no search.

## Diagram

![Cleaning once covers files that outside programs write, which a cleaner at each write never sees.](../drawings/1432-clean-finished-attempt.svg)

The change this absorbs is a new kind of file. In the baseline, that takes one more call to the cleaner, and two arrows from outside programs reach the results with no cleaner between them. In the decision, no arrow changes, and only one arrow reaches the results.

## Considered

- **Clean each line as it arrives.** A secret would never reach the disk from the runner's own writers. We didn't choose this because outside programs still write their own files, and a secret split across two lines wouldn't be found.
- **Read terminal codes and word diffs the way a person does.** This would keep that output. We didn't choose this because each fix missed another kind. In 249 made-up cases, 99 still had a secret, and 2 do with the output left out. The agent split the secret on purpose in both.
- **Refuse every attempt with such output.** This is simpler. We didn't choose this because it refused 172 of the 249 cases, and leaving the output out refuses 9.
- **Rely on settings that turn color off.** A session gets them, and they prevent most color. We didn't choose this alone because a command such as `git diff --color-words` ignores them.
- **Skip the check for codes in a file that isn't text.** This would keep images and programs. We didn't choose this because one byte in an old encoding made a whole log count as a program, and the log was stored with a key in it. A rule based on a zero byte or a file's name fails the same way.
- **List the files to clean by name.** This is easy to read. We didn't choose this because a file missing from the list would be saved with no error.
- **Let gitleaks read the folder directly.** It can open archives. We didn't choose this because it can't read Git objects in them, and a settings file the agent wrote there could turn its rules off.

## Consequences

1. Raw files with secrets are on the disk while a session runs. They're in a folder only the maintainer's account can read, and a one-line cleanup command deletes them if the runner dies.
2. A runner that dies before the pass loses the attempt's evidence, even if every session finished.
3. A file type the pass can't open loses the attempt. The tests need one example of each type an attempt saves.
4. If an agent saves a colored log in the repository, the attempt is lost. An image or another binary file usually loses it too.

## Verification

1. A test puts a made-up secret in every kind of file and finds none in the results.
2. A test adds a file of an unknown type and expects that nothing is stored.
3. A test syncs the state folder while a stand-in session runs and finds nothing from the attempt in it.
4. A test puts color codes and word diffs in a transcript, and finds the marker, the rest of the line, and no token.
5. A test makes gitleaks skip the text and expects that nothing is stored.
6. A test gives an archive a file name that leads out of the temporary folder, and expects no file there.
7. A test gives a pack an index that leaves out an object, and expects that nothing is stored.
8. A test puts `gitleaks:allow` and a `.gitleaks.toml` in an attempt and still finds the secret.

## Log

- 2026-12-29  proposed  — #1432: one pass covers files the runner doesn't write
- 2026-12-30  proposed  — #1432: output that can't be searched is left out instead of read as a person would
- 2026-12-31  proposed  — #1432: a search that skipped the text fails, and so does a pack with another index
- 2026-12-31  rejected  — #1432: evidence stays on the machine that made it, so nothing is cleaned (`scenario-evidence-stays-local.md`)
