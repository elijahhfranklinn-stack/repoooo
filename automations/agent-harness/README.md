# Agent harness

A small operating system for a team of AI agent bots doing sales work. One router bot, specialist bots with contracts, files instead of long chats, three gates, and a handoff file at the end of every task.

- **Router routes, never executes.** It writes one task file, the right bot does the work, the bot leaves a handoff, the router sends you a 3-line summary.
- **Every bot has a contract** (JOB / SOURCES / JUDGMENT / OUTPUT / FORBIDDEN). See CONTRACT_TEMPLATE.md.
- **Files instead of chat.** Bots pass work through a shared folder so they don't reread long histories.
- **Three gates** (source, evidence, action) plus hard rules: GATES.md.
- **Every task ends with a handoff file:** HANDOFF_TEMPLATE.md.
- **One action log** you own: ACTION_LOG.md, one line per external action.
- **Cost-cutting clauses** appended to every scheduled routine: ROUTINE_CLAUSES.md.

## Folders
- tasks/ : task files the router writes (<date>-<slug>.md)
- handoffs/ : one handoff per finished task or routine run
- approvals/ : drafts waiting on your yes
- ACTION_LOG.md : one line per external action

## Hard rules
Prospect-facing sends need your own yes. Every email goes through a draft. Only one designated bot writes the CRM. No credentials in logs. No em dashes in copy.
