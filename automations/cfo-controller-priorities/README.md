# Persona priorities filler (e.g. CFO and Controller)

**Purpose:** for every account you're calling, keep two short CRM fields filled with what each buyer persona probably cares about, so a cold call opener is one glance away.
**Schedule:** weekdays 7:30 AM local. Quiet when nothing needs filling.

## Prompt
```
Keep the <PERSONA_1_FIELD> and <PERSONA_2_FIELD> account fields filled for accounts I'm working. Read only; never write the CRM yourself.
1. Read-only query (small pages): accounts with an empty <PERSONA_1_FIELD>, limited to (a) accounts created or newly assigned to me (and any team owners in scope) in the last 3 days, (b) accounts of contacts sitting on a call step in my sequences, and (c) accounts in tiers <TIERS>. Skip accounts already filled.
2. Per account (cap 25 per run) write one or two short sentences per field, matching the style on accounts already filled: start with a concrete company detail, then "I'd assume..." or "I'd guess...". No research opener, no closing question, no pitch, no em dashes, nothing invented. Persona 1 lines are about <e.g. margin and visibility>; persona 2 lines are about <e.g. close, reconciliations, accruals>. Use the industry already in the CRM and the company's own website. Only prefix "<SYSTEM>: X." when job posts clearly show one system.
3. Save a CSV: AccountId, Name, <PERSONA_1_FIELD>, <PERSONA_2_FIELD>, <GENERATED_AT_FIELD>.
4. If there is at least one row, hand the CSV path and count to the CRM-writer bot, quoting the owner's original standing request. Otherwise end quietly.
```
Uses the shared harness rules in [agent-harness](../agent-harness/).
