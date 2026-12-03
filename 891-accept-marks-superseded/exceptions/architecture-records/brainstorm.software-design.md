# brainstorm.software-design does not apply to architecture-records

The change adds one function to wfctl/arch/_records.py beside supersede, returning which record a revision supersedes and whether it can be marked, and the CLI prints the result. It follows the existing split where accept_blockers and kind_refusals return facts and cli.py words them, so it makes no new structural choice.
