# Signal-post enrollment

**Purpose:** when a buying-signal alert (from a signal tool or a team channel) tags you, enroll the contact in the exact signal sequence the alert names and personalize call 1.
**Trigger:** event (a signal post that tags you).

## Prompt
```
When a signal post tags me, enroll the named contact in the exact sequence the post suggests. Signal types map to sequences such as:
leader left -> <SEQ_LEADER_LEFT>; role open 90+ days -> <SEQ_ROLE_OPEN>; team shrinking -> <SEQ_TEAM_SHRINK>; acquisition -> <SEQ_ACQUISITION>; headcount jump -> <SEQ_HEADCOUNT>; IPO prep -> <SEQ_IPO>; PE acquisition -> <SEQ_PE>; refinancing -> <SEQ_REFI>; system migration -> <SEQ_SYSTEM>; audit pressure -> <SEQ_AUDIT>; tech mandate -> <SEQ_MANDATE>.
Run the crm-enrollment-screen skill first (owner, title floor, ICP, DQ, already enrolled). Anyone below the title floor with a CRM record gets marked disqualified via the CRM-writer bot, and I'm told who.
Call 1 opens with the post's own line. Never name a competitor. On audit-pressure and leader-left signals never mention the filing, the auditor, or where the person went.
```
Uses the shared harness rules in [agent-harness](../agent-harness/).
