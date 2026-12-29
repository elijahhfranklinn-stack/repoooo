# "We just spoke" follow-ups

**Purpose:** after real conversations on cold calls, prepare follow-up emails and flag who should go into a post-call sequence.
**Schedule:** weekdays midday and end of day.

## Prompt
```
Find people I just had a real conversation with (call dialer and call recordings, plus engagement tool and CRM reads for screening) since the last handoff. Write ranked results to warm/<date>.md (name, company, phone, signal with date and source, opener) and email drafts to approvals/.
Check each person's latest email reply as well as the call disposition, so anyone who later said no is not presented as a callback.
Anyone who should join <POST_CALL_SEQUENCE> goes in a task file marked HOLD for my yes. Skip anyone already in it or active elsewhere. Never enroll, never send, never write the CRM. If no new connects, end silently.
```
Uses the shared harness rules in [agent-harness](../agent-harness/).
