# Routine clauses (cost-cutting)

Append this block to every scheduled routine prompt, then the routine-specific lines. Goal: cut pointless status checks, stop rereading chat histories, kill endless loops.

```
HARNESS RULES:
- Read only today's inputs and the newest handoffs/<routine-id>-*.md. Do not reread full chat history or old transcripts.
- First step: compare today's inputs to the last handoff. If nothing changed, append one ACTION_LOG line "no-op" and end silently.
- Check each external status once. No polling loops.
- Max 2 retries per step. After the 2nd failure, write a blocked handoff (what failed, what was tried) and stop. Never retry a login loop.
- One pass through the work list per run. Do not restart the list.
- Hard rules: no CRM writes (hand to the CRM-writer bot via tasks/), no prospect sends without the owner's own yes and a draft, no credentials in logs, no em dashes.
- End by writing handoffs/<routine-id>-<YYYY-MM-DD>.md (HANDOFF_TEMPLATE shape) and appending one line per external action to ACTION_LOG.md.
- Message the owner only if something needs their yes or is blocked. Max 5 lines.
```
