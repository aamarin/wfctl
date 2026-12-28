# Implementation Plan: CSV export

### 3. A missing folder

Before writing, the command checks `PATH.parent.is_dir()`. If it's false, it raises an `OSError`, which section 4 handles (FR-004).

### 4. The write

The command writes the rows to a temporary file in PATH's folder, then moves it over PATH with `os.replace` once every row is written. On an `OSError` anywhere in the command, it prints `export failed: <reason>` to standard error and exits 1, so PATH stays as it was (FR-005).

### 5. After a failure

The command removes the temporary file.
