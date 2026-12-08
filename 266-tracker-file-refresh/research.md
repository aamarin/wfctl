# Research: The GitHub tracker backend is built into wfctl

## 1. How `tracker` finds its own files

- Decision: `importlib.resources.files("wfctl.tracker") / "backends" / "github"`, converted to a `Path` once. wfctl installs as a regular wheel and the package is never zipped, so the resource is a real folder whose path a subprocess can run.
- Rationale: it imports nothing from `install`, which `contexts-are-packages` forbids for a shared package, and it resolves to the working tree under `uv run`, so a branch's change to a script is what `uv run wfctl` runs.
- Alternatives considered: `Path(__file__).parent / "backends"` works the same today, and we didn't choose it because `files()` is what `install._bundle` already uses for `BUNDLE_ROOT`, so the repository keeps one way to find package data. `as_file()` would copy the folder out of a zip; nothing ships zipped, so the context manager adds nothing.

The folder is returned by one module-level function, `builtin_backend_dir() -> Path`, which `wfctl.tracker` re-exports lazily beside its other names. Inside `tracker` the loader calls it. Outside, nothing needs it today: the retirement step compares against the shipped-versions constant, `doctor`'s notice only checks the repository's file, and `tracker-check` goes through the loader. The re-export exists for the test seam (section 6) and for any later caller outside the package.

### Existing tests

These tests exercise the copy loop, the #260 fill branch, the carry-forward, the dropped-tracker scan, or read the scripts from `wfctl/agents/trackers/`, and each one is withdrawn or changed in the commit that removes what it tests:

- Withdrawn, since the behavior is gone: `test_a_bare_install_delivers_a_backend_file_the_repo_is_missing`, `test_a_bare_install_does_not_write_through_a_dangling_backend_symlink`, `test_a_bare_install_leaves_a_hand_edited_backend_file_alone`, `test_a_later_bare_install_keeps_the_backend_on_record`, `test_doctor_is_silent_when_the_bundle_loses_a_tracker_file_the_constant_names`, `test_doctor_reports_a_tracker_file_the_backend_no_longer_ships` (all in `test_install_skills.py`), and `test_install_tracker_github_copies_the_script_its_verbs_invoke` (`test_tracker.py`).
- Changed to a custom backend name, since what they test isn't GitHub-specific: `test_doctor_reports_a_tracker_file_of_a_backend_that_is_no_longer_recorded`, `test_doctor_does_not_report_a_hand_authored_tracker_config`, `test_inherited_tracker_leaves_a_committed_config_alone`, `test_install_skills_does_not_gitignore_tracker_config`, `test_install_skills_does_not_gitignore_the_definition_of_done`, `test_unknown_scalar_key_is_not_mistaken_for_an_installed_layer`.
- Changed to read the package folder: `test_every_shipped_tracker_script_is_named_by_a_verb`, `test_shipped_github_config_is_valid_and_its_argv_paths_exist`, `test_read_fields_names_the_key_whose_value_was_not_flattened`, `test_tracker_check_rejects_bad_changes_verb`, `test_scaffold_skill_gives_edit_its_placeholders_and_the_script_route`, `test_install_custom_tracker_warns_when_config_absent` (`test_tracker.py`), every test in `test_github_tracker_scripts.py`, and `test_content_hash_covers_every_sourceable_directory` (`test_bundle.py`).

Each is read before it's changed, and a test that turns out to cover something this list misfiles moves to the right bullet with the reason in the commit.

### The doctor notice's advice

The notice's "rename it to use it as a custom backend" holds for the case it fires on: a `github.json` the manifest doesn't record, which a repository committed or wrote itself, so the scripts it names are the repository's too and the retirement step never touched them. A config whose scripts were wfctl's recorded copies is removed with them. The level-1 line stays as approved.

## 2. Shipping the folder in the wheel

- Decision: add `graft wfctl/tracker/backends` to `MANIFEST.in`, and extend `.github/scripts/check_wheel_contents.py` to compare that folder against `git ls-files`, modes included. The move sets mode 100755 on `github-change-branch.sh` and `github-issue-parent.sh`, which are committed 100644 today, so all five scripts are executable as FR-015 says. A unit test asserts each `.sh` in the folder has mode 100755 in `git ls-files -s`, since the wheel check alone compares against git's mode and would pass a 100644 script.
- Rationale: `MANIFEST.in` explains why `graft` rather than `package-data` globs, and the wheel check is the only place that sees a packaging gap, since the test suite runs against the source tree.
- Alternatives considered: a `[tool.setuptools.package-data]` entry, which `MANIFEST.in` rules out so data ships by one mechanism.

## 3. Filling `{backend_dir}`

- Decision: `_load_tracker_config(repo_root, name)` becomes `_load_backend(repo_root, name) -> tuple[dict, Path] | None`, which reads `builtin_backend_dir()/github.json` for `github` and `.agents/trackers/<name>.json` otherwise. Every reader goes through it: `_resolve_verb`, `_run_verb`, `load_key_pattern`, and `tracker-check`, whose command now calls the loader instead of building its own path. `_run_write` and `_run_verb` build `params = {**params, "backend_dir": str(folder)}` after the `{me}` merge. `validate_config` treats `backend_dir` like `me`: allowed in every verb, never required.
- Rationale: last in the merge is what makes it reserved (`266-backend-dir-placeholder`).
- Alternatives considered: the three in that record.

## 4. The retirement step

- Decision: a function in `cli.py`, called after the plan is copied and before the orphan diff, over `prior_items` for the six GitHub paths. A constant beside it maps each of the six file names to the frozenset of git blob ids of every version wfctl committed at `wfctl/agents/trackers/<f>`, the only path install ever copied from. The new path under `wfctl/tracker/backends/github/` is never copied, so its versions don't belong in the set, and the set stops growing once this change moves the files. A test rebuilds each set from `git log --format= --raw -- wfctl/agents/trackers/<f>`, ignoring the all-zero id of the deleting commit, and compares, so a missed version fails CI. That test needs full history, so the CI `test` job's checkout gains `fetch-depth: 0`, and the test fails with a message naming that setting when `git rev-parse --is-shallow-repository` prints `true`, rather than skipping. For each recorded item whose path is one of the six and that isn't already `retired`:
  1. If the path sits below a symlink, print the existing `below a symlink — left alone` warning, remove the item from `prior_layer_items`, and append it unchanged to the new `items`, as the carry-forward does today. The next install tries again, and since `.agents/trackers/` is in no target table and the GitHub half of doctor's dropped-tracker scan is gone, `doctor` reports nothing for it.
  2. If the path is itself a symlink, remove the link and never its target, as the prune path does, then go to step 5.
  3. If the path is missing, drop the item and count nothing.
  4. Compute the file's git blob id (`sha1(b"blob %d\0" % len(data) + data)`). If it's in the set, delete the file. Otherwise move it to `_free_backup_path(.wf-skills-backup/<path>)` and remember the new backup.
  5. If the item carries a `backup` and that file exists, move it back to the path.
  6. If step 4 made a backup, keep one item `{"path": <path>, "backup": <new backup>, "retired": true}`. Otherwise drop the item.
  It removes the handled paths from `prior_layer_items`, so the orphan diff never sees them, and carries `retired` items forward unchanged on every later install. The gitignore pass skips `retired` items, since nothing wfctl writes sits at their path.
- Rationale: `266-github-copies-retired`, with the clarified backup record. Comparing against every committed version keeps a past release's unedited copy from being backed up, which `deletion-follows-recorded-files` rejected in its 2026-10-08 amendment.
- Alternatives considered: in that record.

The answered edge case runs steps 4 and 5 together: the edited copy goes to a free backup path beside the earlier backup, and the original returns to the path, which `doctor` then reports as unused.

The manifest is saved once, after the step and the orphan diff, as install does today. A crash between a file move and the save leaves a backup with no record. That's the same exposure every install copy has today, and the file is still under `.wf-skills-backup/`, so nothing is lost.

A repository that committed the recorded copies sees them deleted in `git status`. The manifest says wfctl wrote them, which `deletion-follows-recorded-files` treats as wfctl's to remove, and git keeps every committed version.

### Uninstall

`uninstall_skills_cmd` gains one rule for a `retired` item: when something exists at its path (`os.path.lexists`), it skips `_remove_recorded`, leaves the backup in place, and prints `⚠ <path> exists, so its backup <backup> was left in place`. Otherwise it moves the backup back as it does for any item.

## 5. The board script's warning

- Decision: keep the one GraphQL query and the one `gh … --jq` call, and add `title` to the `project` selection. The `--jq` filter emits exactly one line in one of two shapes, chosen inside the filter:
  1. The ids line it prints today, when some board carries the requested option.
  2. `NOCOL<US><project title><US><current column>`, when no board carries the option but at least one board has a `Status` field.
  The `NOCOL` line also carries the issue's state, so the script checks it in today's order: a closed issue prints today's closed ℹ line and exits 0, then the `--only-from` guard exits 0 when the current column isn't the guarded one, and only then does the ⚠ line print. As a result `issue stop` on a closed issue never warns about a column. An empty result keeps today's ℹ line. On a `NOCOL` line that passes both checks, the script prints `⚠ github board: no column "<status>" on project '<title>' — <issue> left in <current>.` on stdout and exits 0. `<current>` is the issue's column now, or `no column` when the item has none set.
- Rationale: one filter needs no standalone `jq` binary and no second API call, which keeps the header's two-call promise. Stdout, because `_run_write` passes stdout through and prints stderr only on a non-zero exit, so a stderr warning never reaches the user of `wfctl issue start`.
- Alternatives considered: a second `--jq` pass over a saved response, which we didn't choose because `gh` applies `--jq` itself and a second pass would need a `jq` binary wfctl doesn't require. A second GraphQL query, which breaks the two-call promise.

## 6. Tests that configure a backend named `github`

Six test files configure the tracker as `github` with a stub config under `.agents/trackers/`: `test_issue_check.py`, `test_change_cli.py`, `test_review_rename.py`, `test_pipeline_payload_snapshot.py`, `test_spec_root.py`, and `test_install_skills.py`. With the name resolved to the package, those stubs would be ignored and the real scripts would call `gh`.

- Decision: those tests monkeypatch `wfctl.tracker._tracker.builtin_backend_dir` to return the folder holding their stub config. The loader calls that module-level name, so the patch reaches dispatch, `load_key_pattern`, and `tracker-check`. The package's lazy `__getattr__` caches a re-export in `wfctl.tracker`'s globals on first use, so the fixture also sets `wfctl.tracker.builtin_backend_dir` with `monkeypatch.setattr(..., raising=False)`; monkeypatch then restores or removes it after the test, so no stub leaks into the next test and no cached original hides the patch from `cli.py`. One shared fixture in `conftest.py`, `stub_github_backend(tmp_path)`, writes the stub and applies both patches, and each affected test uses it instead of writing `.agents/trackers/github.json`. A test that only needs some tracker named switches to a custom name where `github` isn't what it tests.
- Rationale: the loader reads the folder through one function, so one patch point covers dispatch, `load_key_pattern`, and `tracker-check`.
- Alternatives considered: an environment variable naming the folder, which we didn't choose because it would let any shell redirect the GitHub backend's scripts in production, which `266-backend-dir-placeholder` reserved the placeholder to prevent.
