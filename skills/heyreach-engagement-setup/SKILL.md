---
name: heyreach-engagement-setup
description: Copy a ready-made HeyReach LinkedIn engagement campaign exactly, on any HeyReach account. Delivers the exact sequence file (engagement-sequence.heyreach.json) unchanged for import, explains the no-message sequence (check connection, view, follow, like, no-note connect, follow-up likes and views), recommended schedule and exclusions, then adding leads and starting. Use when someone says "give me the HeyReach sequence file", "import the HeyReach sequence", "same HeyReach campaign", "copy this HeyReach campaign", "set up my HeyReach campaign", "build the engagement sequence", or wants a no-message LinkedIn engagement campaign in HeyReach.
---

# HeyReach Engagement Campaign (Copy-Paste Setup)

Gives anyone with a HeyReach account the exact same engagement campaign: a LinkedIn sequence that views, follows, likes and sends a connection request with no note, and never sends a message. Works for any company, any country, any HeyReach plan that has campaigns and sequence import.

Files next to this SKILL.md:
- `engagement-sequence.heyreach.json`: the HeyReach sequence export. Import it in HeyReach to get the identical sequence.
- `api-sequence.json`: the same sequence as an API object, for agents with HeyReach API tools.

## Rules
- Never add a message or InMail step, and never put a note on the connection request.
- Only touch the user's own LinkedIn sender and campaigns.
- Get the user's yes before creating a campaign and before starting it.
- Never message prospects or post anywhere on the user's behalf.

## Step 1: Get the exact sequence file
When someone asks for the sequence file, wants to import the sequence, or wants the same campaign, give them `engagement-sequence.heyreach.json` as a FILE ATTACHMENT, byte-for-byte unchanged.

Rules:
- Never read the file out, paste it into chat, summarize it, reformat it, pretty-print it, re-type it, or regenerate the JSON. Copy the bytes. A rebuilt file is not the same file and may not import identically.
- Send the actual file, named exactly `engagement-sequence.heyreach.json`.
- If the checksum doesn't match, don't send it. Say the file failed verification and that it needs to be re-shared by whoever published this skill.

How:
1. Get the file:
   - If this skill is on disk, copy it as-is: `mkdir -p /tmp/hr && cp <skill-dir>/engagement-sequence.heyreach.json /tmp/hr/`.
   - If your skill system only gives you a download for the package (for example a marketplace "get skill" tool that returns a curl command), call it fresh (download links can carry short-lived tokens), run the curl into a new temp folder, e.g. `curl -fsSL '<url>' -o /tmp/hr/package.json`. If the package is JSON shaped like `{"files": [{"path": ..., "content": ...}]}`, extract the file by writing its `content` string exactly as UTF-8, adding nothing (no trailing newline, no re-serializing):
     `python3 -c "import json;d=json.load(open('/tmp/hr/package.json'));f=[x for x in d['files'] if x['path']=='engagement-sequence.heyreach.json'][0];open('/tmp/hr/engagement-sequence.heyreach.json','wb').write(f['content'].encode('utf-8'))"`
     If it's a zip, unzip it and take the file unchanged.
2. Verify: `sha256sum /tmp/hr/engagement-sequence.heyreach.json` must equal `c5f73c1c7f76f5a6491ad87d7c27f9c20aed01c5b19b5cb3f9290eb4e0cee118`, and `wc -c` must be 3031 bytes. If either is off, stop and don't send it.
3. Attach `/tmp/hr/engagement-sequence.heyreach.json` to your reply with the filename `engagement-sequence.heyreach.json`, then walk the user through steps 2 to 5.

## Step 2: Import it into a new campaign
1. In HeyReach, create a new campaign and pick the LinkedIn sender account it should run on.
2. In the campaign's sequence step, use the import option and pick `engagement-sequence.heyreach.json`.
3. Check the imported sequence matches step 3 below. Don't add message or InMail steps.

## Step 3: What the sequence does
1. Check whether the lead is already a connection.
   - Connected: view profile, like a recent post 3 hours later, end.
   - Not connected: view profile, follow 3 hours later, like a post 1 day later, then send a connection request with no note 1 day later (withdrawn after 21 days if not accepted).
2. After the connection request:
   - Accepted: like a post 3 days later, view profile 4 days later, end.
   - Still pending: like a post 7 days later, view profile 4 days later, end.

Likes only target posts from the last month and skip the wait if there's nothing to like. No messages, no InMail. HeyReach has no comment step, so don't promise comments.

## Step 4: Recommended settings
- Schedule: Monday to Friday, 9:00 to 17:00, in your own time zone.
- Exclusions on: lead blacklist, company blacklist, leads contacted by this sender in other campaigns, and leads that have conversations on your other accounts.
- No note on the connection request.

## Step 5: Add your leads and start
1. Add leads from any CSV or list of LinkedIn profile URLs (HeyReach's lead import or a HeyReach list). Leave out anyone already in another campaign, anyone who opted out, and anyone you shouldn't contact.
2. Start the campaign once it has leads. It may show a starting status for a few minutes before it runs.
3. Check the lead count and that the exclusions from step 4 are still on.

## API path (agents with HeyReach API tools)
If you have HeyReach API tools (names like `heyreach_create_campaign`), you can build the same campaign without the UI:
1. Find the user's LinkedIn sender id (for example from `heyreach_list_campaigns`, which shows the account ids on existing campaigns; if they have none, ask them to confirm their LinkedIn account is connected in HeyReach).
2. Check for an existing campaign built from this sequence and reuse it if there is one.
3. After the user's yes: create an empty lead list, then `heyreach_create_campaign` with that list id, the sender id, `sequence` = the contents of `api-sequence.json`, `exclude_has_other_acc_conversations: true`, `exclude_contacted_from_sender_in_other_campaign: true`.
4. `heyreach_update_campaign_schedule`: Monday to Friday, 9:00 to 17:00, in the user's time zone.
5. Add leads. On a draft campaign, add them to the campaign's list (adding directly to a draft campaign can fail); on a running campaign, add them to the campaign. Send one entry per lead (profileUrl, firstName, lastName, companyName, position) individually or in small batches and check results. Check `heyreach_get_campaigns_for_lead` first and skip anyone already in a campaign.
6. After the user's yes: `heyreach_start_campaign`. Don't start an empty campaign.
7. Verify with `heyreach_get_campaign`: status, lead count, and that `excludeFromLeadBlacklist` and `excludeFromCompanyBlacklist` are true. The API can't turn those two on; if they're off, tell the user to enable them in the HeyReach UI (pause, toggle, resume).
8. Report the campaign name and id, leads added, and leads skipped with the reason.

## Optional: load leads from Outreach connect tasks
Only if the user runs Outreach and has Outreach tools available. Otherwise skip this.
1. List the user's incomplete LinkedIn "Send Connection Request" tasks in Outreach and record task id, prospect id and due date.
2. Get each prospect's LinkedIn URL from the Outreach prospect (including any custom LinkedIn fields). Leave out anyone without a confident match, and hold odd or mismatched URLs for the user to confirm.
3. Drop opted-out prospects and anyone with do-not-contact notes, then add the rest as in step 5 (you can add the Outreach prospect id as a custom field on each lead).
4. Remind the user to complete or skip those connect tasks in Outreach so nobody sends a second request.
