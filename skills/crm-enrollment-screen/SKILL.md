---
name: crm-enrollment-screen
description: >-
  Use before enrolling any prospects into a sales-engagement sequence or running
  a bulk CRM status or title update: screens the list once, tests a small batch,
  then enrolls or updates in batches.
---
# Sequence enrollment screen

Run once per batch with the rules below baked in. Don't re-derive them in chat.

## Config
- `<TITLE_FLOOR>`: lowest title you enroll (example: Director or Controller and up).
- `<OWNER_RULE>`: whose prospects you may enroll (yourself, plus any shared/admin owner your team allows).
- `<MIN_COMPANY_SIZE>`: employee floor.

## 1. Build the list in one query
One filtered export (query or report), not record by record.

## 2. Screen out blockers (record a reason column)
- **Wrong owner:** not covered by <OWNER_RULE>.
- **Bad or missing email:** bounced, missing or invalid.
- **Can't be contacted:** opted out, unsubscribed or DNC.
- **Disqualified:** CRM status is Disqualified (a "hold" status can be fine).
- **Already enrolled:** active or paused in any sequence. Check first; engagement tools reject these.
- **Title too low:** below <TITLE_FLOOR>.
- **Not a buyer persona:** wrong function or an outside advisor rather than in-house.
- **Company too small:** below <MIN_COMPANY_SIZE>.

## 3. Prioritize
Mix priority tiers evenly (for example a third each of P1, P2, P3). Within lower tiers put your best-fit industries and larger companies first.

## 4. Test batch first
Run 20 to 25 records only. Read back results and look for validation rules, permission or scope errors, and template errors. Fix the cause before running the rest.
- CRM status rules: some orgs require a status transition before Disqualified (for example New -> Target first).
- Reply-template steps fail for prospects with no prior thread. Skip that step only with the rep's yes.

## 5. Run the rest in batches
One bulk push where the tool allows. Set the sending mailbox explicitly.

## 6. Read back and log
Re-read final states. Write one CSV with each row's outcome (enrolled, skipped plus reason, failed plus error) and one summary line in the action log. Report counts.

## Gates
- Any bulk change, or enrolling into a sequence the rep didn't name, needs the rep's own yes first.
- Never send emails as part of enrollment.
