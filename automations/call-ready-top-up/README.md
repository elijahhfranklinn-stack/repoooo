# Daily call-ready list top-up

**Purpose:** keep a daily call queue at a fixed size (e.g. 100) of screened, call-worthy prospects.
**Schedule:** weekdays early morning.

## Prompt
```
Keep my daily call-ready list at <TARGET> prospects using the engagement tool, CRM read and enrichment. Count current call-ready first; if at or above target, end silently. Otherwise top up only the gap.
Screen: owner rule, title rule (call lists hold only <CALL_TITLES>; lower titles get email only), bounce, opt-out, DNC, DQ, active elsewhere, ICP fit (non-fit companies come out).
Write the screened batch to sequencing/call-ready-<YYYY-MM-DD>.csv with skip reasons. Check recent handoffs so nobody is double-enrolled. Only enroll under a logged standing rule or my own yes. Max 2 passes on enrollment errors, then a blocked handoff.
```
Uses the shared harness rules in [agent-harness](../agent-harness/).
