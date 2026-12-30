# Research: live scenario results never save a secret (#1432)

Measured on this machine on 2026-12-30 with gitleaks 8.30.1 and made-up tokens, unless an entry says otherwise. `design.md` holds the earlier trials.

## R1. How gitleaks is called

- **Decision**: One `gitleaks stdin` call for each pass over an attempt, with all the opened text joined together. It runs in a new, empty folder, with only `PATH` in its environment, and reads `live_scenarios/gitleaks.toml` through `--config`. That file only turns on the default rules. `contracts/scanner.md` has the exact call.
- **Rationale**: Each of these hid a made-up token until the call ruled it out:
  1. A `.gitleaks.toml` in the working folder. `--config` takes its place.
  2. `GITLEAKS_CONFIG_TOML` in the environment. `--config` takes its place too.
  3. A `.gitleaksignore` in the working folder. gitleaks reads it even when `--gitleaks-ignore-path` names another folder, so only an empty working folder is safe.
- **Rationale for one call**: Starting gitleaks takes about 0.5 seconds. An attempt has hundreds of file versions and Git objects, so a call for each one would take minutes.
- **Alternatives considered**: A call for each file, which is too slow. `gitleaks dir`, which can't read Git objects and reads settings from the folder it scans.

## R2. The time limit for a search

- **Decision**: 120 seconds for each gitleaks call. A call that takes longer counts as a search that couldn't finish.
- **Rationale**: 1 MB took 0.6 seconds, 10 MB took 0.9 seconds, and 38 MB took 2.4 seconds. #1190's seven transcripts together were 5.3 MB. The limit is about 50 times the slowest trial, so only a stuck program reaches it.
- **Alternatives considered**: No limit, which would leave raw files on the disk for as long as a stuck gitleaks runs.

## R3. Removing what gitleaks finds

- **Decision**: Each value gitleaks reports becomes a known value for this attempt. It's then removed in every form a known secret has, and looked for in Git objects, branch names, and file names the same way.
- **Rationale**: gitleaks gives the decoded value of a base64 token, and that text isn't in the file. Replacing only the reported text would leave the encoded copy.
- **Alternatives considered**: Removing by line and column. The joined text doesn't match the original file's lines, and a decoded finding has no exact place.
- **Checked**: gitleaks reports a marker in some places, such as a `curl` header, and an ID beside one, such as a commit ID. The reviews found this on 2026-12-30. The second search reads a neutral word in place of each marker, so neither one keeps an attempt from being stored.

## R4. Chunks in a long input

- **Decision**: The runner sends the text as pieces of up to 24,000 bytes, with a blank line between them. Each piece repeats at least 8,000 bytes of the one before.
- **Rationale**: gitleaks reads standard input in blocks and misses a token on the edge of one, about every 28,700 bytes. The security review found this on 2026-12-30. Our first trial moved a token only across the 100 KB mark, so it missed it. With the pieces, gitleaks found all of 8,000 made-up tokens at each of 15 offsets. A long word is cut only at every fourth character from its start, since base64 decodes from nowhere else.

## R5. Git objects that can't be read

- **Decision**: The pass runs `git cat-file --batch --batch-all-objects` itself and treats any error output or a `missing` line as a file it can't open. It also accounts for every file under `objects/`, so a leftover such as `tmp_obj_*` is decompressed and searched, or keeps the attempt from being stored.
- **Rationale**: With a damaged object, `git cat-file` prints an error and a `missing` line but still exits 0. An exit code alone would read that as a complete search.
- **Alternatives considered**: `GitData.objects` as it is. It ignores the error output and breaks on the `missing` line.

## R6. IDs that name a file's text

- **Decision**: After a removal, the pass replaces the file's old Git ID and SHA-256 with the new ones in every text file, and repeats until nothing changes. After 10 rounds, the attempt counts as not verified.
- **Rationale**: A review report that records a plan's ID gets a new hash itself once that ID is replaced, and another file can record that hash.
- **Limit**: An ID inside a Git object can't be replaced. A check that reads it then finds something else on the clean copy, so the comparison leaves it as review pending.

## R7. A secret split across two lines of the program record

- **Decision**: The pass reads `starts-*.txt.gz` both as it is and with its interrupted lines joined. If a secret is only in the joined text, the clean copy holds the joined lines.
- **Rationale**: `_starts` already joins those lines before it reads a record, so a joined record gives the same starts.

## R8. The known secrets

- **Decision**: Three sources, read before and after each session:
  1. Claude Code's login file, `.credentials.json`, in `CLAUDE_CONFIG_DIR` or `~/.claude`. Every text value whose field name has one of FR-005's words is a secret, which covers logins that Claude Code keeps for other services.
  2. The GitHub login: each `oauth_token` in `hosts.yml`, and what `gh auth token` prints, since `gh` can keep the login in the system's keyring. The runner also asks for each host and user whose login isn't in the file. `gh` runs without the four variables that can hold a GitHub login, such as `GH_TOKEN`, since those would hide the saved login.
  3. The maintainer's environment, by FR-005's words.
- **Left out**: a value that's an address with only a host, such as `https://github.com`. Removing it would change every address on that host.
- **Rationale**: The login file here has `accessToken` and `refreshToken`, and `hosts.yml` has `oauth_token`. We read only the field names.
- **When a source can't be read**: a login file that isn't valid JSON, a `hosts.yml` that can't be opened, or a `hosts.yml` that names a user when neither place gives that user's token. The runner asks `gh` about a host with only settings, and no answer doesn't stop a run. A line in a layout `gh` doesn't write always does.

## R9. Temporary files outside the attempt's folder

- **Decision**: Once the runner makes its temporary folder, it sets Python's `tempfile.tempdir` to a folder inside it.
- **Rationale**: `_attempt.unpack` unpacks an archive into a new folder in `/tmp` each time a check reads it. A killed runner would leave that raw copy behind, where the cleanup command doesn't look.
- **Alternatives considered**: A `dir` argument on each call. A later call that leaves it out would leak without an error.

## R10. Ending a session with the runner

- **Decision**: `setpriv --pdeathsig KILL strace --kill-on-exit`, started from the main thread, as the trial in `design.md` did.
- **Rationale**: The kernel ties this signal to the thread that started the program, so a session started from another thread would end when that thread does. `_message` already runs on the main thread.
- **CI**: `setpriv` comes with Ubuntu, and Ubuntu 24.04's `strace` is 6.8, the version of the trial.

## R11. Push addresses

- **Decision**: `git remote get-url --push --all` for each remote, plus any address written directly in `remote.pushDefault`, `branch.<name>.pushRemote`, or `branch.<name>.remote`. Each one must be a `github.com` address in HTTPS or SSH form, and `gh repo view <owner>/<repo> --json visibility` must answer `PRIVATE` within 30 seconds.
- **Rationale**: Git applies its rewrite rules in `get-url`, and those three settings can hold an address that no remote has. For those, the runner applies the longest matching `pushInsteadOf` rule itself, since no Git command shows it.
- **Consequence**: An SSH host alias stops the run, since the runner can't tell where it leads.

## R12. gitleaks in CI and on a developer's machine

- **Decision**: The `test` job installs gitleaks 8.30.1 from its GitHub release and checks its SHA-256, `551f6fc83ea457d62a0d98237cbad105af8d557003051f41f3e7ca7b3f2470eb`. A test that needs gitleaks fails when it's missing, as the tests that need `strace` already do. The README gives the same install command.
- **Rationale**: The checksum matches both the download and the release's own list. A skipped security test would read as a pass.
- **Consequence**: Anyone who runs the full tests needs gitleaks. It isn't installed on the maintainer's machine yet, so implementation starts by asking to install it.
- **Alternatives considered**: Skipping those tests outside CI. `wfctl verify` would then pass on this machine without running them.

## R13. What `main` changed since the branch started

- **Decision**: Merge `main` as the first implementation task.
- **Rationale**: #1424 changed scenario 5's checks, their examples, and one field in `_attempt.py`. The false-verdict tests run on those examples. A trial merge has no conflicts.
