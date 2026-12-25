# Plan: export transactions to CSV

## 3. A missing folder

Before writing, the command checks `PATH.parent.is_dir()`. If it's false, the command prints `folder not found: <folder>` to standard error and exits 2 (FR-004).

## 4. The write

On an `OSError` anywhere in the command, it prints `export failed: <reason>` to standard error and exits 1, so PATH stays as it was (FR-005).
