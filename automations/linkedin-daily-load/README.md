# Daily LinkedIn engagement load

**Purpose:** every morning, move open LinkedIn connect tasks from your sequences into your no-message HeyReach engagement campaign.
**Schedule:** weekdays 8:00 AM local.

## Prompt
```
Follow the sequence-li-tasks-to-heyreach skill. Pull my own open LinkedIn connect tasks (read only). Resolve URLs from the prospect record, then the CRM LinkedIn field on an exact email match only. Hold low-confidence URLs.
Screen out anyone already in a campaign, opt-outs, DNC, DQ and anyone not owned by me.
Add the rest only to my existing approved engagement campaign (<CAMPAIGN_NAME>) on my own sender. One entry per lead. Never create a campaign, never touch other campaigns, never add a message step, never use another rep's login. If the campaign is missing or not running, write a blocked handoff and tell me.
Verify by re-reading the campaign lead count once.
Message me only for held URLs to confirm, the reminder to mark loaded connect tasks complete, or a block.
```
Uses the shared harness rules in [agent-harness](../agent-harness/).
