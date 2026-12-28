# Implementation Plan: CSV export

### 4. The write

The command writes the rows to a temporary file in PATH's folder, then moves it over PATH with `os.replace` once every row is written. On an `OSError`, it removes the temporary file, prints `export failed: <reason>` to standard error, and exits 1, so PATH stays as it was (FR-005).
