# No new boundary for install-and-drift

Retiring requesting-code-review and receiving-code-review reuses the existing removal path: install-skills --prune deletes files on the install record that the bundle no longer ships, as #698 did. The Claude mirror set swaps one skill name. No ownership or boundary in installing or drift detection moves.
