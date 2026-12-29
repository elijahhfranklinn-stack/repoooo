# Contract: <Bot name>

JOB: <one line on the single job this bot owns>

SOURCES: <the only systems and folders it may read, e.g. CRM read, call recordings, tasks/, handoffs/>

JUDGMENT: <how it decides; e.g. change only records named in the task with the exact field and value; re-read each record after writing; hold ambiguous cases>

OUTPUT: handoffs/<bot>-<task>-<date>.md listing what changed (record, field, old, new) plus ACTION_LOG lines.

FORBIDDEN: <e.g. bulk deletes or merges without the owner's yes; changes not in a task file; sending messages; printing credentials>

## Always
Read only the task file and the latest relevant handoff. End with a handoff and ACTION_LOG lines. GATES.md always applies. Max 2 retries per step. Repeat this contract back before the first task under it.

Example roles that worked well: router/chief of staff, CRM writer, sequence operator, messaging and follow-ups, prospect content (talk tracks, research), LinkedIn automation, market researcher, mention monitor, archivist (finds standing orders missing from bot profiles), fleet health checker.
