# Test plan: CSV export

## Escalations

- E1: Should the file start with a byte order mark? Excel needs one to read accented payees, and other tools show it as stray characters in the first header. Decides: maintainer. Held: no case checks the first bytes of the file until this is answered.

## Open clarifications

- E1 answered: the maintainer: "start the file with a byte order mark" (the `/speckit.tasks` session of 2026-12-24 07:10Z)
