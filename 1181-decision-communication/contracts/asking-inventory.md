# Contract: `tests/asking_inventory.toml`

```toml
["skills/opening-a-change"]
asks = true
why = "Asks the maintainer to sign off when a review can't run."
types = ["approval"]
exception = "#1246"

["skills/speckit-clarify"]
asks = true
why = "Spec Kit's clarify asks one question at a time."
types = ["decision", "recommendation"]
reached_through = "commands/speckit.clarify.md"

["skills/code-review"]
asks = false
why = "Reports a verdict and asks nothing."
```

A failure message names the entry key and the rule it broke, and for rule 4 it says that an exception has to be on `main` first. The test prints every failure in one assertion, so one run lists them all.
