---
name: sequence-li-tasks-to-heyreach
description: >-
  Use when a rep wants their open sales-engagement LinkedIn connection-request
  tasks loaded into their own HeyReach engagement campaign (views, post likes,
  no-note connection request, no messages).
---
# Sequence LinkedIn tasks to a HeyReach engagement campaign

Runs under the rep's own HeyReach API connection (keys are per user, so you only see their own sender and campaigns). The engagement tool and CRM are read-only.

## Rules
- Never add a MESSAGE or INMAIL step, and never put a note on the connection request.
- Only touch the rep's own sender and campaigns.
- Get the rep's yes before the first launch and before creating a campaign. Re-adding leads to an approved campaign is fine.
- No chat posts and no messages to prospects.

## Steps
1. **Identity.** The rep's engagement-tool user id, and their HeyReach linkedInAccountId (sender id) from list/get campaign.
2. **Open LinkedIn connect tasks.** Filter to that owner, incomplete, LinkedIn connect type. Record task id, prospect id, sequence, due date.
3. **Resolve LinkedIn URLs**, in order: the prospect's LinkedIn URL in the engagement tool; the CRM `<LINKEDIN_URL_FIELD>` on an exact email match only; otherwise unresolved. Hold anything low-confidence (odd slug, name mismatch, maiden name) until the rep confirms.
4. **Dedupe.** get-campaigns-for-lead for each URL; drop anyone already in a campaign. Optionally check is-connection; 1st-degree needs no request.
5. **Target campaign.** Reuse the rep's existing one. Otherwise propose and, with a yes, create one with its own list:
   - CHECK_IS_CONNECTION. Connected: END.
   - Not connected: VIEW_PROFILE, 3 hours later LIKE_POST, 1 day later CONNECTION_REQUEST with no note (withdraw after 14 days), END.
   - Exclusions: lead and company blacklists, contacted by this sender elsewhere, conversations on other accounts. Weekdays, business hours in the rep's zone.
   - HeyReach has no comment step; don't promise comments.
   - Known issue: the API may leave blacklist exclusions off. Check after creating; if off, have the rep enable them in the UI.
6. **Add leads.** Draft campaign: add to its list, then start (adding directly to a draft returns 400). Running campaign: add-leads-to-campaign. One entry per lead with linkedInAccountId, profileUrl, firstName, lastName, companyName, position, and a custom field holding the prospect id.
7. **Verify.** Campaign status and lead count (STARTING for a few minutes is normal). Spot-check a few leads.
8. **Report.** Campaign name and id, added / skipped (why) / failed, held URLs. Rep to-dos: mark the loaded connect tasks complete so no one sends a second request, confirm held URLs, watch for overlap with other sweeps.
