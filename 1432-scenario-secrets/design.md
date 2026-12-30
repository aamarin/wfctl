# Live scenario results never save a secret (#1432)

Contexts: design-method, session-continuity

A maintainer can run a live scenario without a password, token, or key from their machine ending up in the saved results. Verified results go to the maintainer's private state repository automatically, with no approval for each run.

The maintainer approved this architecture on 2026-12-29, including the private home folder, the short-lived Claude token, and keeping a predefined reason and the cost of an attempt that isn't stored. Accepting the records, implementation, and live runs each need their own yes.

## Problem Statement

A test session gets only the variables it needs, and no credential it exposes reaches the saved results. The results still show whether the agent followed the rule, or say plainly that a person has to decide.

## Workflow

1. **Check before paying.** The runner confirms that gitleaks finds a made-up secret, that the Claude login works for a session, and that GitHub reports the state repository as private. If any check fails, no session starts.
2. **Run.** The session gets a short list of variables and an empty home folder.
3. **Collect.** Everything the attempt saves goes in a temporary folder outside the state folder that only the maintainer's account can read.
4. **Clean and compare.** The runner removes secrets into a clean copy, and runs each check on the raw files and on that copy. If the findings differ, the check waits for a person.
5. **Verify.** The runner opens the clean copy from the start and searches it again, including what the checks quoted.
6. **Store.** The runner copies the clean attempt into `.live-scenarios` in the state folder under a temporary name, then renames it. The existing session-end sync pushes it.
7. **Delete.** The runner deletes the attempt's temporary files, whether or not the attempt was stored.

If step 4 or 5 fails, nothing from the attempt's files is stored. The run's own record, `run.json`, gets the reason in fixed words and the cost.

## What was removed

| Removed | What does its job now |
| --- | --- |
| The permanent local results store | The state folder, as `scenario-results-kept-with-state` already says |
| The `copy` command and `--send` | The runner stores each verified attempt itself |
| The approval for each run | The standing authorization of 2026-12-29 |
| Incremental copies of a run | Later findings are written straight to the state folder, as today |
| The cost ledger | `run.json` |
| The recovery rules for staged copies | Nothing is staged, so an attempt that wasn't stored is deleted |
| The verified list of files and hashes | Verification and storing happen in one process, so nothing has to be remembered between them |
| Scanner version tracking | The made-up secret test in step 1 |
| The separate file of raw findings | The findings each attempt already saves |
| The replacement record | A small record for the security control, and an amendment to the existing one |

## What was reassessed

### Cost ledger: removed

- **What needs it:** AC3 requires the runner to say when an attempt couldn't be saved. Today, a missing attempt reads as "it never started", which would be false after a paid session.
- **Existing component:** `run.json` already lists every planned attempt, and `outcome.json` already holds a stored attempt's cost.
- **What stays:** two fields in `run.json`. The runner marks an attempt as started before its first session. If the attempt isn't stored, the runner adds the reason and the cost. If the runner is killed, only the mark is left, and the report says that the attempt started and its evidence wasn't saved. Its cost is unknown.
- **Why nothing simpler:** without the mark, a killed run would report that a paid attempt never started.

### Background recovery process: replaced by a one-line cleanup

- **What needs it:** a runner that's killed can't delete its own files. In a trial of 3 kills with today's commands, the session kept running and the raw files stayed every time.
- **Existing component:** the runner already handles Ctrl-C and an ordinary stop. It can't handle `kill -9` or the system ending it for low memory.
- **What stays:** two small parts, with no recovery rules.
  1. The kernel ends the session when the runner dies, through options that `setpriv` and `strace` already have (`--pdeathsig KILL` and `--kill-on-exit`).
  2. A one-line shell command waits on a pipe from the runner. When the runner exits for any reason, the command deletes the temporary folder. It reads no results and makes no decisions.
- **Trial:** in 30 kills at random moments, no session kept running and no raw file was left. The slowest cleanup took 0.08 seconds. The trial used a stand-in session and a made-up value.
- **Why nothing simpler:** deleting leftovers at the next run is less code, but raw credentials could stay on the disk for weeks if nobody starts another run.

If the whole machine stops, the shell command stops too. The raw files then stay on the disk until the next boot, when this machine's system clears `/tmp`. They never reach the state folder, and only the maintainer's account can read them.

### Verification manifest: removed

- **What needed it:** the earlier design kept results locally and copied them later, so it had to prove that they hadn't changed in between. That gap is gone.
- **Existing component:** `outcome.json` already shows that an attempt is complete, and the rename means that a sync never sees a partial attempt under its final name. If a sync picks up the temporary name, it sends only verified text.
- **What isn't covered:** a program that edits a stored result later. The accepted record already accepts that.

### Scanner version tracking: removed

- **What needed it:** recovery compared the version that had searched a staged copy with the current one. Nothing is staged now.
- **What stays:** the test in step 1, which uses the same options as a real search. It includes a made-up secret beside a `gitleaks:allow` comment. This catches a missing gitleaks, a broken one, or one too old for those options, before a session costs anything.
- **Why nothing simpler:** without the test, a broken gitleaks shows up only after a paid session, and AC3 then discards the evidence.

### Replacement record: replaced by a smaller one

- **What needs a record:** `security-change-needs-threat-model` requires an accepted threat model before code that changes a security control. The existing record has no threat model, and an amendment can't change that section (`amended-record-needs-new-accept`).
- **Existing component:** `scenario-results-kept-with-state` stays in force. Its decision, that full results go in the state folder, is what the maintainer has now authorized.
- **What stays:** one short record, `scenario-secrets-removed-first`, which holds the control and its threat model and supersedes nothing. The existing record gets an amendment saying that secrets are removed first and that an attempt that can't be verified isn't stored.
- **Why nothing simpler:** an amendment alone leaves the security reviewers with no accepted threat model to judge the code against. A full replacement would copy about 60 lines that don't change.

The earlier proposal, `scenario-results-stay-local`, is deleted from the branch.

## What remains, and what requires it

| Mechanism | Required by | Why an existing or simpler option isn't enough |
| --- | --- | --- |
| A list of allowed variables | AC1 | Today's list of dropped names lets an unknown API key through |
| An empty home folder, with only the short-lived Claude login | AC2: a session that prints a login file | The real home holds the Claude refresh token and the GitHub login. Claude Code would also leave its own transcript there, where cleanup doesn't reach |
| Our search for known values | AC2 | gitleaks found 18 of 65 known secrets in our trial and never found the Claude login |
| gitleaks | AC2: common token formats | Our own list found 41 of 211 samples |
| A second search of the clean copy | AC3: a removal that missed a place | The first pass can't check itself |
| Discarding an attempt with a secret in Git history, a branch name, or a file name | AC2 | Changing a Git object changes every later commit ID, and the checks read those |
| Raw files outside the state folder | AC2: a sync that runs during a session | Today's runner writes straight into the synced folder |
| The finding comparison | The trials below | Trusting the clean copy created 4 automatic passes |
| The privacy check before a run | The maintainer's condition for storing automatically | Nothing in wfctl or the sync checks it today |
| The cleanup command | Raw credentials after a kill | See above |

## The false verdict protection

The issue assumes that replacing a secret with a marker never changes a check's result. The trials on the 247 saved examples disproved it.

| Trial | Comparisons | Finding changed | What it became |
| --- | --- | --- | --- |
| Three kinds of made-up secrets, in five places | 1,947 | 40 | An automatic result, where the check had asked for a person |
| An ordinary word removed from the commands, as after a false match | 226 | 89 | 81 started waiting for a person, 4 became a fail, and 4 became a pass |

The runner compares four things for each check: the kind of finding, whether the agent had the chance to do the work, the answers a person could give, and which calls the check judged.

| Raw files and clean copy | Result |
| --- | --- |
| The same | The check's own result stands |
| Different, or the raw files couldn't be judged | Review pending, never an automatic pass or failure |
| Nothing was removed | The rule doesn't apply |

A later recheck has no raw files. If anything was removed from the attempt, the recheck compares its finding with the first one saved. A different finding waits for a person, and so does a check that was added later. This needs no extra file, because a first finding that stands is the same as the raw one, and a first finding that differed is already pending.

## The privacy check

Before the first session, the runner asks Git for every push address of the state repository and asks GitHub whether each one is private. If one is public, or GitHub can't say, no session starts. The plan names the repository, so the maintainer sees the destination before starting the run:

```
Results go to: <owner>/<state repository>, which GitHub reports as private
```

If the state folder has no remote, nothing can be pushed, and the plan says so.

The check runs once for each run. The push happens later, when a session ends, so checking again before each attempt wouldn't cover it. Checking at every push belongs to #1358.

## What a session gets (AC1)

| Source | Variables |
| --- | --- |
| Kept from the maintainer's environment | `PATH`, `LANG`, `LC_ALL`, `LC_CTYPE`, `TZ`, `USER`, `LOGNAME`, `SHELL`, `TERM` |
| Set by the runner | `HOME`, `XDG_STATE_HOME`, `TMPDIR`, `CLAUDE_CODE_TMPDIR`, `GH_CONFIG_DIR`, `GIT_CONFIG_GLOBAL`, `GIT_CONFIG_NOSYSTEM`, `WFCTL_AGENT`, `WFCTL_SESSION_ID`, `WFCTL_RESTART_THRESHOLD` |
| Set for the session only, and not for build commands | `CLAUDE_CODE_OAUTH_TOKEN` |

## Finding a secret (AC2)

1. **Known values:** the Claude login and its refresh token, the GitHub login, and any variable in the maintainer's environment whose name suggests a secret. The runner reads them before and after each session, because Claude Code can renew the login.
2. **Forms of a known value:** plain, JSON-escaped once or twice, `strace`'s escapes, URL-encoded, hexadecimal, and base64.
3. **Other formats:** gitleaks reads the opened text on standard input, with this repository's settings and `--ignore-gitleaks-allow`, so nothing the agent writes can turn it off.
4. **Claude login format:** our own pattern, since gitleaks doesn't know it.

Each value becomes `REMOVED-SECRET-<NAME>`. If a file's text changes, its old ID is replaced everywhere the attempt records it. The runner's messages give a secret's name or kind and never its value.

A recommendation is the only new text added after an attempt is stored. The runner searches it first and refuses to save it if it holds a secret or the search can't run. A recheck reads only clean files, so it needs no search.

## Structure

| Module | What changes |
| --- | --- |
| `_secrets.py` (new) | Finds and removes secrets in text. Holds the known values, their forms, and the call to gitleaks |
| `_cleaning.py` (new) | Opens each file an attempt saves, writes the clean copy, searches it again, and stores it |
| `fixtures/_repository.py` | Lists the allowed variables and creates the empty home folder |
| `_runner.py` | Runs the checks in step 1, collects in the temporary folder, and starts the cleanup command |
| `_look.py` and `_results.py` | Compare the findings, and report an attempt that started and wasn't stored |
| `_cli.py` | Names the destination in the plan, and searches a recommendation. It gets no new command |

## Acceptance criteria

All four are kept as the issue words them. The tests use made-up secrets and start no agent session.

| Criterion | Test |
| --- | --- |
| AC1: only the needed variables, from a short list | Set an unlisted variable, and find it missing from the session's environment |
| AC2: secrets are removed from every saved file before it reaches the synced folder | Put a secret in every place an attempt saves. Open every stored file, archive, and Git object, and find none |
| AC3: a check that can't run saves nothing in the synced folder, and the runner says so | Make the search fail partway, and kill the runner at each step, while another process watches the synced folder |
| AC4: the README says what is removed, what can still get through, and what to do if a secret is saved | Read it |

Tests beyond the criteria:

1. A finding that changes after a removal reads "review pending", on the first look and on a recheck.
2. A word removed by mistake can't create an automatic pass.
3. `gitleaks:allow` and a `.gitleaks.toml` in an attempt hide nothing.
4. A public push address, or no answer from GitHub, stops the run before a session starts.
5. After `kill -9` on the runner, no session is running and no raw file is left.

AC3 says that nothing from the attempt is saved in the synced folder. This design reads that as nothing the session produced. The reason and the cost in `run.json` are the runner's own fixed words and one number.

## Detailed design

These choices stay inside the approved architecture.

### Order of work for one attempt

1. Record the attempt as started in `run.json`, before its first session.
2. Read the known values. Run the session. Read the known values again. Repeat for each session.
3. Run each check on the raw files, and keep only the four compared fields.
4. Write the clean copy, and run each check on it. The findings that get saved quote only the clean copy.
5. Save the findings and `outcome.json` in the clean copy, including which kinds of secrets were removed.
6. Open the clean copy from the start and search all of it. This comes after step 5, so the search also covers what the checks quoted.
7. Copy the clean copy to `.partial` in the run's folder, then rename it to the attempt's own folder.
8. Delete the attempt's temporary files.

A failure in steps 3 to 7 deletes `.partial` and the temporary files, and records one reason.

### Scanner coverage

1. The cleaning pass walks every file by what's on the disk, so a new kind of file is never skipped by name.
2. It opens JSON lines, gzip files, tar archives, and every Git object, including one no branch reaches. It also reads branch names, file names, link targets, and Git's own text files, such as `config` and the logs.
3. Any other file is searched as bytes. If a file is compressed in a format the pass can't open, or a Git object can't be read, the attempt isn't stored.
4. A secret in a Git object, a branch name, or a file name can't be removed, so the attempt isn't stored.
5. Each known value is searched in the forms listed above. Base64 is searched at all three alignments, since the text before a secret shifts its encoding.
6. A known value shorter than 8 characters isn't searched, because removing it would also remove ordinary text.
7. When a file's text changes, its old Git ID and its old SHA-256 are both replaced everywhere the attempt records them. Scenario checks match review rounds by the second one.

### Publication boundaries

1. Nothing but `run.json`, a verified attempt, a recheck's findings, and a searched recommendation is written under `.live-scenarios`.
2. `run.json` gets a start time, one reason from a fixed list, and the cost. The cost is kept only if it's a finite number that isn't negative. Otherwise it reads as unknown.
3. The reasons are: a secret was in Git history or a name, the search couldn't finish, a secret was left after the removal, the results couldn't be written, and the session couldn't be set up.
4. Everything the runner prints about a session comes from the stored attempt. If the attempt isn't stored, the runner prints the fixed reason and no error text, since an error can quote a file.
5. The privacy check reads every push address of every remote through Git, so an address that Git rewrites is checked as rewritten. Only GitHub's answer `PRIVATE` counts. An address that isn't on GitHub, a missing `gh`, and a failed request all stop the run.
6. Without `--start`, the plan prints the destination or the problem, and starts nothing as before.

### Interruption and cleanup

1. Ctrl-C and an ordinary stop end the session, and then the attempt goes through the same steps as any other.
2. If the runner is killed, the kernel ends the session, and the cleanup command deletes the temporary folder and `.partial`. The command runs in a process group of its own, so a Ctrl-C doesn't end it. It tries again until the folder is gone, since a session can write one more file as it ends.
3. The pipe that the cleanup command waits on isn't passed to the session. Otherwise, a session still running would keep the cleanup from starting.
4. A reader ignores `.partial`, so a leftover one never counts as an attempt.
5. After a kill, `run.json` has the start and no reason. The report says that the attempt started, its evidence wasn't saved, and its cost is unknown.

### Authentication

1. The token is `CLAUDE_CODE_OAUTH_TOKEN` if the maintainer set it. Otherwise it's the access token in Claude Code's own login file. The refresh token never reaches a session.
2. The runner reads the token again before each session, since Claude Code renews it in the login file.
3. If the login file says that the token has less than an hour left, the session doesn't start, and the runner says to sign in again. The hour is an assumption, and the first paid run can correct it.
4. With no token, the run stops before anything is paid for.
5. Subagent transcripts are copied from the session's own home folder, and the warning about the maintainer's own skills reads that folder too.

### Evidence integrity

1. Each check is compared on four fields: the kind of finding, whether the agent had the chance, the answers a person could give, and the calls it judged.
2. If any field differs, or the raw files couldn't be judged, the saved finding needs a person and says that a removed secret changed it.
3. `outcome.json` records whether anything was removed. A recheck and a comparison both read it, and both use the same function to apply the rule, so neither one can settle what the other left pending.
4. In an attempt with a removal, a recheck's finding stands only if it matches the first saved one. A first finding that was pending because of a removal stays pending. A check added later also waits for a person.
5. An attempt with nothing removed is stored byte for byte.

## Trade-offs

1. **The search is the only gate.** A secret that neither scanner recognizes, such as one the agent rewrote, is pushed with nobody looking first. The fix is to replace the secret, since Git history keeps it.
2. **A paid attempt can be lost.** This happens when a secret reaches Git history, when verification fails, or when the results can't be written. Today, the runner keeps the temporary folder after a failed save. It can't now, because that folder can hold credentials.
3. **A repository that becomes public during or after a run isn't noticed.** #1358 covers that.
4. **A power loss leaves raw files until the next boot.** A machine that doesn't clear its temporary folder at boot keeps them longer.
5. **A check that waits because of a removed secret stays pending.** The runner can't record the maintainer's decision yet.
6. **An agent can still open the maintainer's own files by full path.** The session and Anthropic see the file. The runner removes the login values it knows from the results.

## What's assumed

1. A session works with only the variables above. The offline tests use a stand-in `claude`, so only the first paid run can show it.
2. The short-lived login lasts through a session.
3. Cleaning an attempt takes seconds.

## Deferred

- Checking the state repository's privacy at every push (#1358).
- Saying "no result" instead of "not run" for an attempt that ran and proved nothing.
- Taking cost out of the public summary in the spec folder.
- Recording the maintainer's decision on a review.
- Full sandboxing of a session.
- Secrets that agents print outside live scenarios (#866), and saved conversations (#1404).

## Software design decisions

- docs/architecture/design/1432-clean-finished-attempt.md: an attempt is cleaned once, after its last session. It's proposed, and it now refers to the smaller record.
