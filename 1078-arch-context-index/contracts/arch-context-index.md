# Contract: `wfctl arch context --index`

## Synopsis

```
wfctl arch context [--all] [--index]
```

`--index` changes how the selected records print. `--all` changes which records
are selected. Either can be given without the other.

## Output with `--index`

In order:

1. The header the default form prints, unchanged.
2. If any selected record binds every change and at least one doesn't, the line
   `Every record that binds every change prints in full:`, a blank line, and
   each such record printed as the default form prints it. If every selected
   record binds every change, they print as the default form prints them, with
   no lead line.
3. If any selected record doesn't bind every change, the lines
   `Every other record that applies prints as an index entry. Before work in a
   context, run `wfctl arch context` and read the decision of each entry naming
   that context:`, a blank line, and for each such record:

   ```
   <slug> (<context>, <context>)
     <title>
   ```

   followed by a blank line after the last entry. A record with no title prints
   only its first line.
4. The footer lines the default form prints, unchanged.
5. The `Views` block, unchanged.

Without a name list on the domain page, every record binds every change, so
neither lead line prints and the output equals the default form's.

## Output without `--index`

Byte-identical to the output before this change.

## Exit code

0 in every case, as today.
