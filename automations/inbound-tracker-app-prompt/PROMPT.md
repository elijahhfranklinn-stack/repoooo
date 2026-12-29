# Build prompt: inbound follow-up tracker for an SDR

Paste into a coding agent to build a small web app that tracks every inbound lead, tells you which ones you personally need to chase, and keeps a fair AE round-robin.

## Stack
Next.js (App Router) + TypeScript + Tailwind, SQLite via Prisma (swappable to Postgres). Seed JSON so it works on first run. Integrations behind env vars; manual entry fallback. Single user, basic auth.

## Chase rule
Every inbound lead in your segment is yours until they book or say no, except:
1. They booked through the scheduling tool on the form (AE's lead).
2. Another rep sequenced them.
3. They're not a buyer persona (e.g. firms, advisors, investors). Flag "not ICP".
4. Their email is flagged undeliverable: mark Held, suggest LinkedIn or a call.
5. They replied to someone else, or the opportunity is closed lost.
Title bar: <TITLE_FLOOR> and above; flag lower titles.

## Lead fields
id, name, company, title, inbound date, form type, status, last touch, touch count, last channel, assigned AE, next step, notes, alert permalink, CRM contact id, email thread id, opportunity id, lead score, ICP flag.

## Statuses (small colored dots)
Need to chase, Awaiting reply, Keep chasing, Booked, Booked via scheduler, In sequence, Held, Closed, Not ICP.

## Screens
1. Header and KPIs: month, as-of time, need to chase, awaiting reply, follow-ups due today, booked this month, held.
2. Sticky filter bar with view tabs and counts, search, sort.
3. Lead table with status, name, title, company, form, dates, days-since-touch (red at 5+), next step, AE; expandable rows with notes and deep links to CRM, email thread and chat alert. Row actions: change status, log touch, set follow-up, edit notes, assign AE.
4. Follow-up cadence: next follow-up defaults to 3 business days; "Due today" strip.
5. Meetings panel: upcoming intros and demos with AE, source and stage.
6. AE round-robin: ordered pool <AE_POOL>; only meetings you booked count; "Next up" badge, history, assign button, override with reason.
7. Draft helper: short human first-touch or follow-up email in your voice, no em dashes, mentions their form and role, one line on what you do, ends with <CALENDAR_LINK>. Copy only; never send.

## Integrations (optional, read-only)
Team chat alert channels for new leads, CRM, email, engagement tool, scheduler/calendar. A Refresh button that re-syncs and shows a diff.

## Design
Calm and dense: off-white background, dark ink, muted greys, hairline borders, Inter plus a mono for numbers with tabular figures, status dots, mobile friendly, no gradients or emoji.

## Done means
`npm run dev` works with seed data; every view, filter, sort and action persists; round-robin math is correct; unit tests cover the chase rules; README covers env vars, running and deploying.
