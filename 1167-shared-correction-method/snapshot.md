# Snapshot installs

Not published. The maintainer approves a snapshot commit before anyone else
installs it. The review may add fixes, so the commit to approve is the one
after the review.

| Where | Commit | content_hash | Result |
| --- | --- | --- | --- |
| throwaway repository in the session's scratch folder | 6a332c35 | `54f326657d6f155e8cbf10a593374ff8233e8f11d1ade2505be1437e0a394681` | `doctor` current on both layers, the new skill mirrored, neither retired skill present |
| the same repository, rolled back with the released wfctl 0.32.0 | release | not recorded | `doctor` current, `resolving-engineering-findings` removed, both retired skills back |
