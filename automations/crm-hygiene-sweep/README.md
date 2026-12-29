# CRM hygiene sweep (and leaderboard guard)

**Purpose:** catch CRM hygiene issues on records you touched today and propose fixes for your yes, so team hygiene scores stay clean.
**Schedule:** weekdays ~4:30 PM local, before any hygiene leaderboard posts.

## Prompt
```
Run the weekday CRM hygiene sweep for my records (CRM read only).
Scope: my Contacts, Leads, Accounts and Opportunities modified today or touched in today's ACTION_LOG lines.
Look for: blank or wrong titles; titles below <TITLE_FLOOR> not disqualified; disqualified records missing a reason; status mismatches; personal-looking emails on work records; contacts on the wrong account; wrong owner; missing industry; today's calls or sequence activity not logged.
On open meeting opportunities also check: no description, outcome not logged, not handed off, no intro email, stale meeting, no-show left open. Propose fixes only from real sources (meeting notes, call recordings, calendar, chat handoffs). Never invent a description or outcome.
Tag every finding VERIFIED / INFERRED / UNKNOWN. Ambiguous titles are a hold, not a DQ.
Do not write the CRM. Write each proposed fix (record id, object, field, old, new, reason, evidence tag) to approvals/crm-hygiene-<YYYY-MM-DD>.md. Note any required status transition before a DQ. Never propose bulk deletes or merges.
If 0 issues, end silently; otherwise message me in 5 lines or fewer: counts by type and the approvals path.
```
Uses the shared harness rules in [agent-harness](../agent-harness/).
