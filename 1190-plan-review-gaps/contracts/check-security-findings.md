# Contract: `wfctl check security-findings`

Says whether the trunk allows a security finding's details in pushed files. It takes no argument and writes nothing.

| Exit | Output | What the agent does |
| --- | --- | --- |
| 0 | `✓ the trunk allows security details in the plan files` | Writes a security finding like any other |
| 1 | `✗ keep security details out of the plan files: <reason>` | Follows the rule in `/plan-review` |
| Any other, or the command can't run | — | Follows the rule in `/plan-review` |

The reason is the one `trunk_security_findings` gives, which `wfctl issue create --security` also prints. The two commands give the same answer in the same clone.
