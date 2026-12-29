# Bot self-check

**Purpose:** each bot audits its own last 24 hours of chat for friction and reports to a fleet health-check bot (see skills/transcript-healthcheck and skills/routine-healthcheck).
**Schedule:** weekdays 8:15 AM local (or Mondays with a 7-day lookback for quieter bots).

## Prompt
```
Read-only self-check of your own work. Review your own chat with the owner from the last 24 hours and look for friction: the owner correcting you or re-asking, wrong output, failed or skipped steps, results that ended as plain text and never reached the owner, and rules in your profile you broke.
On Mondays also list every routine you own: name, schedule, enabled or paused, and whether its prompt says to stay quiet when nothing changed.
Write the report in a few plain lines. If there is no friction and it isn't Monday, the report is the single word "clean".
Save it to self-check/<bot>-<YYYY-MM-DD>.md, then send it to <HEALTHCHECK_BOT> as a non-priority agent message. If this run can't message agents, end with the exact text prefixed "FORWARD TO <HEALTHCHECK_BOT>:" so the parent chat relays it unchanged.
Never message the owner from this routine and never change anything else.
```
