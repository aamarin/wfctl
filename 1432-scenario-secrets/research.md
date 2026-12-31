# Research: live scenario evidence stays private (#1432)

The research for the first design, about gitleaks and cleaning, is in this file's earlier versions on `specs-trunk`. None of it applies now.

## R1. Where a record can sync

- **Decision**: The private repository that `wfctl measurement-repo` names, through the sync in `wfctl/evidence/_measure/_sync.py`.
- **Rationale**: A record has costs and times, so it's a private measurement. #1384's record keeps those out of the state repository, the spec store, and the code repository. The sync already refuses all three on every send, by path, remote, and shared commits, and it already keeps files here when it can't send them. Read on 2026-12-31 at abd5b43c.
- **Alternatives considered**: The state repository with this branch's GitHub check, which would be a second privacy system and contradict #1384's record. A new setting, which could name a different repository than measurements use.

## R2. Where evidence goes in the private folder

- **Decision**: `.live-scenarios/<project>/<run>/`, beside the projects' folders.
- **Rationale**: `_measurement_folders` searches a project's folder for `measurement` at any depth. In a trial on 2026-12-31, it found one planted in evidence inside the project's folder, and not in this location.

## R3. Whether fixed fields are enough

- **Decision**: The fields in `data-model.md`.
- **Rationale**: On 2026-12-31, we judged the 258 saved examples from the full evidence and from fields like these. The plan review then found that the list left out whether a check looks for finished work, which no saved example shows, so the data model has it and C16 gets an example. Every result, pending review, standing failure, and cost matched. So did 9,900 made-up histories of 2 to 5 rechecks. The largest attempt's check fields took 1.9 KB.

## R4. Files the sync can send

- **Decision**: `_publish.publish` as it is. It takes folders of named files, and its `may_replace` argument decides about a copy that differs.
- **Rationale**: Only `_sync` knows about a measurement's three files. The two new functions hold the checks and the call to `publish`, and leave the three files to `_sync`.

## R5. Temporary files outside the run's folder

- **Decision**: During a run, Python's `tempfile.tempdir` stays inside the run's temporary folder. For a recheck, a report, or a comparison, it's a folder inside the private folder.
- **Rationale**: A check unpacks an archive into a temporary folder. A killed runner would otherwise leave that copy in `/tmp`, outside the private folder.

## R6. Ending a session with the runner

- **Decision**: The cleanup command ends `strace`, which has `--kill-on-exit`, and deletes the temporary folder.
- **Rationale**: In 30 kills at random moments on 2026-12-30, no program and no temporary file was left. It no longer deletes evidence.
