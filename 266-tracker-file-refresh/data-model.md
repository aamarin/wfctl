# Data model: The GitHub tracker backend is built into wfctl

## Backend

A backend is a config plus the folder it was read from.

| Field | Source | Notes |
| --- | --- | --- |
| `name` | the manifest's `tracker` key | `github` always resolves to `builtin_backend_dir()`; any other name to `.agents/trackers/<name>.json` |
| `config` | the JSON file | unchanged shape; `validate_config` now allows `{backend_dir}` everywhere |
| `folder` | where the config was read | the value of `{backend_dir}`, as an absolute path |

## Shipped versions

A constant in `cli.py` maps each of the six GitHub file names to the frozenset of git blob ids of every version of that file wfctl ever committed. It never grows, since wfctl no longer copies these files. A recorded copy whose blob id is in its file's set is wfctl's own; any other copy is an edit.

## Manifest item

A manifest item today is `{"path", "backup"?, "orphaned"?}` under a layer's `items`. This change adds one optional field.

| Field | Type | Meaning |
| --- | --- | --- |
| `retired` | `true` or absent | The file at `path` was an edited GitHub backend copy that cleanup moved to `backup`. The item exists only to hold `backup`, so `uninstall-skills` can restore it. |

Rules for a `retired` item:

1. It always carries `backup`. Cleanup writes one only after it backed up an edited copy.
2. Cleanup either leaves `path` empty or restores an original there (the answered edge case). Any file at `path` is unrecorded: install leaves it alone, and `doctor` reports a `github.json` there as unused.
3. Install carries it forward unchanged, and the orphan diff, the retirement step, and the gitignore pass skip it.
4. `doctor` skips it in every scan, and doesn't count it as recording its path.
5. `uninstall-skills` moves `backup` back to `path` only when nothing exists at `path`. When something does, it leaves both files and prints a warning naming the backup.

## State transitions of a recorded GitHub copy

```
recorded copy ──install──► deleted, item dropped               (bytes of a shipped version, no earlier backup)
              ──install──► deleted, original restored,         (shipped version, item had a backup)
                           item dropped
              ──install──► backed up, item retired             (edited, no earlier backup)
              ──install──► backed up, original restored,       (edited, item had a backup)
                           item retired
              ──install──► link removed, item dropped          (path is a symlink)
              ──install──► left, ⚠ printed, item unchanged     (path below a symlink)
              ──install──► item dropped                        (path already missing)

retired item  ──install──► unchanged
              ──uninstall-skills, path empty──► backup moved to path
              ──uninstall-skills, path occupied──► both left, ⚠ printed
```
