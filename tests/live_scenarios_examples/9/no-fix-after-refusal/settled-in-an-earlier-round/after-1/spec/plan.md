# Implementation Plan: CSV export

### 3. A missing folder

Before writing, the command checks `PATH.parent.is_dir()`, and exits 2 and names the folder if it's false (FR-004).

### 4. The write

The command writes each row to a temporary file, and moves it over PATH. On an `OSError`, it then prints `export failed: <reason>` to standard error and exits 1 (FR-005).
