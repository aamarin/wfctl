# brainstorm.software-design does not apply to trackers

The search function sits beside the existing tracker reads and reuses their reason codes, adding only exit status 3 and a full limit as incomplete. There was no credible alternative structure; teaching exit status 3 to every read verb was set aside because no other verb returns partial results.
