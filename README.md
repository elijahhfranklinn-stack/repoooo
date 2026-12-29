# Sales agent skills and automations

My personal library of agent skills and scheduled automations from running an SDR desk with a team of AI agent bots. Everything is generic: no company, customer, prospect or teammate data, no credentials. Placeholders look like `<COMPANY>`, `<ATTRIBUTION_FIELD>` or `<SEQUENCE_NAME>`.

## Skills (`skills/<name>/SKILL.md`)
- **li-video-talk-track**: researched, 45-second personalized LinkedIn video script plus the one-liner under it.
- **crm-enrollment-screen**: screen a list once (owner, email, DNC, DQ, title, fit), test 20 to 25, then enroll in batches.
- **sequence-li-tasks-to-heyreach**: move open LinkedIn connect tasks into a no-message HeyReach engagement campaign.
- **heyreach-engagement-setup**: ready-to-import no-message HeyReach engagement sequence (JSON included).
- **amazon-gift-logging**: match prospect gifts from Amazon orders to CRM Contacts and log one Task per order, idempotently.
- **public-research-prospect-pitch-decks**: rank prospects and build three-slide why-us decks from public evidence, with email drafts.
- **routine-healthcheck**: audit a bot fleet's routines for noisy, duplicate or dead schedules.
- **transcript-healthcheck**: find user friction across bots from their self-check reports and propose fixes.
- **unslop-dashboard-design**: rules to make dashboards look designed instead of generic.

## Automations (`automations/<name>/README.md`, each with purpose, schedule and prompt)
- **agent-harness**: router plus specialist bots, contracts, gates, handoff template, routine cost clauses.
- **commission-tracker-refresh**: CRM -> personal commission workbook every morning (Python script included).
- **cfo-controller-priorities**: fill two persona-priority fields on accounts you're calling, handed to a CRM writer.
- **bot-self-check**: each bot audits its own last 24 hours and reports to a health-check bot.
- **daily-huddle**: two-line morning note: what broke, what needs you.
- **weekly-review**: Friday wins, status, goal progress, routines to cut.
- **crm-hygiene-sweep**: propose fixes for today's CRM hygiene issues and open meeting items.
- **we-just-spoke-follow-ups**: follow-up drafts after real conversations on calls.
- **inbox-triage**: morning email triage with reply drafts.
- **slack-digest**: afternoon digest of chat items that need you.
- **linkedin-daily-load**: daily load of LinkedIn connect tasks into the engagement campaign.
- **call-ready-top-up**: keep a screened daily call list at a fixed size.
- **linkedin-like-pass**: weekday on-topic likes plus buyer leads to a sheet.
- **mention-monitor**: weekday third-party mention digest (Python prefetch included).
- **competitor-weekly-brief**: Monday call-ready competitor changes (Python page differ included).
- **archivist-weekly-sweep**: find standing orders missing from bot profiles.
- **recall-memory-keeper**: small, dated, sourced memory files for every bot.
- **signal-post-enrollment**: enroll signal-alert contacts into the matching signal sequence.
- **gift-arrival-alert**: tell the owning rep when a gift lands, with the why.
- **inbound-tracker-app-prompt**: paste-ready build prompt for an inbound follow-up tracker app.

See RESOURCES.md for open-source repos worth starring (list in stars.txt).

## How to adapt
1. Search for `<` placeholders and fill them for your company, CRM fields and sequences.
2. Copy each `config.example.json` / `urls.example.json` to `config.json` / `urls.json` (gitignored).
3. Load skills into your agent tool's skills folder; paste automation prompts into its scheduler (cron times are suggestions).
4. Keep the gates: drafts before sends, one CRM writer, test batch before bulk.
