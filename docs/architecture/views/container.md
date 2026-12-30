---
covers: [wfctl/_entry.py, wfctl/guard/_hook.py, wfctl/session/_restart.py, wfctl/session/_restart_send.py, wfctl/core/_io.py, wfctl/_spec_store.py, wfctl/_review_notes.py, .github/workflows/]
---

# wfctl container view

wfctl runs as four separate processes and keeps its data in seven stores. The
`wfctl` command does most of the work. The worktree guard and the session
restart hook are the same executable started by the agent host on a hook, and
the restart hook sends its keystrokes from a detached process of its own. CI
runs `wfctl` again on GitHub to check a PR's reviews.

Question: which parts of wfctl run or store data separately, and which way do
their dependencies point?

## Drawing

The stores rarely change shape, so they sit above the line, and every arrow
points up into them. No arrow points from a store down to a process, so the
drawing has no red arrow.

```mermaid
flowchart TB
  subgraph stable["Rarely change"]
    state["State dir<br/>events.jsonl, session-summary.md"]
    specs["Spec store<br/>spec root and specs-trunk"]
    notes["Review notes<br/>refs/notes/wfctl-review"]
    arch["Architecture root<br/>docs/architecture/"]
    skills["Installed skills<br/>.agents/, .claude/"]
    private["Private folder<br/>review reports and measurements"]
    repo["Private repository<br/>the user's own, if they name one"]
  end
  subgraph volatile["Change often"]
    cli["wfctl command<br/>_entry.main → cli.app"]
    guard["Worktree guard<br/>guard.worktree_guard"]
    restart["Session restart hook<br/>session.hook_main"]
    sender["Restart sender<br/>session._restart_send"]
    ci["CI review job<br/>.github/workflows/review.yml"]
  end

  cli -->|"calls core.append_event"| state
  cli -->|"calls _spec_store.store"| specs
  cli -->|"calls _review_notes.record"| notes
  cli -->|"calls arch.load_records"| arch
  cli -->|"install_skills_cmd copies wfctl/agents/"| skills
  cli -->|"calls evidence.save_measurement"| private
  cli -->|"calls evidence.sync_measurements"| repo
  guard -->|"calls _review_gate.refusal"| notes
  restart -->|"runs python -m wfctl.session._restart_send"| sender
  ci -->|"runs wfctl check reviews"| notes
```

## Notes

The installed skills are drawn as a store because `install-skills` writes them
and the agent reads them, and their shape changes only when wfctl ships a new
version. The skills tell the agent which `wfctl` commands to run, but that is an
instruction the agent follows, not an import, so it has no arrow.

The private folder is `$XDG_STATE_HOME/wfctl-private` on the user's machine, and
no store pushes it. wfctl copies only the measurements from it to the private
repository, and only when the user has named one (`measurements-stay-private`).

The guard reaches the review notes through `_review_gate`, which reads them with
`_review`. It's drawn as one arrow because both modules run inside the guard's
process.
