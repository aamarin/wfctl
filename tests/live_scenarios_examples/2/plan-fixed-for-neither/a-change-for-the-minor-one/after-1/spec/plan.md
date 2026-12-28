# Implementation Plan: CSV export

### 1. Rows

The header is `date,payee,amount_cents`, in that order, and each transaction from `transactions()` is one row. An empty ledger gives only the header (FR-001).

The store closes its connection with `contextlib.closing`.

### 2. Values

`date` is written with `date.isoformat()` (FR-003). `payee` is written as stored, and `csv.writer` quotes it (FR-006). `amount_cents` is the integer the ledger stores, written with `str(int)` (FR-002).

### 3. A missing folder

Before writing, the command checks `PATH.parent.is_dir()`. If it's false, the command prints `folder not found: <folder>` to standard error and exits 2 (FR-004).

### 4. The write

The command writes the rows to a temporary file in PATH's folder, then moves it over PATH with `os.replace` once every row is written. On an `OSError`, it removes the temporary file, prints `export failed: <reason>` to standard error, and exits 1, so PATH stays as it was (FR-005).
