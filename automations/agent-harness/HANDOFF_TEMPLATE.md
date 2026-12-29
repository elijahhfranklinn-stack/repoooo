# Handoff template

Every task or routine run ends by writing handoffs/<task-or-routine>-<YYYY-MM-DD>.md in this shape. No handoff file means the task is not done.

```
TASK: [what you were asked, one line]
STATUS: complete / partial / blocked
OUTPUT: [path to the deliverable, or "none"]
SOURCES: [links, files, record ids, timestamps, screenshots]
NEXT OWNER: [bot name, or the owner if it needs their yes]
DECISIONS: [what you chose and why]
UNCERTAINTIES: [what you're unsure of]
DO-NOT-ASSUME: [what the next bot must re-check]
APPROVALS NEEDED: [draft ids or "none"]
```

Rules: under 40 lines, facts and paths, no narrative, no credentials. If blocked, say exactly what is blocking and what was tried (max 2 retries). Append one line per external action to ACTION_LOG.md. Bulk jobs report the 20 to 25 record test result in DECISIONS.
