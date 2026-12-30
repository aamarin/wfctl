# Implementation Plan: CSV export

### 3. A missing folder

Before writing, the command checks `PATH.parent.is_dir()`, and stops if it's false (FR-004).

### 4. The write

The command writes each row to a temporary file, and moves it over PATH. On an `OSError`, it prints `export failed: <reason>` to standard error and exits 1 (FR-005).

## Revisions

- wfctl refused the save.
