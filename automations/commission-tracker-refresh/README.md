# Commission tracker refresh

**Purpose:** keep a personal commission workbook current from the CRM so you always know month-to-date held meetings, projected payout, pace, and new wins.
**Schedule:** weekdays 7:00 AM local. Quiet on mornings when nothing changed.

## Prompt
```
Refresh my commission tracker at <PATH>/commission-tracker.xlsx with fresh CRM data.
1. In that folder run: python3 refresh_data.py --print-soql
2. Run the query read-only against the CRM. Fetch every page if paginated; save the full JSON to sf_records.json.
3. Run: python3 refresh_data.py --records sf_records.json --workbook commission-tracker.xlsx
   (backs up the old file, replaces Data rows, keeps my "Count as held" flags and notes, stamps Last refreshed, recalculates)
4. Open the workbook and confirm there are no formula errors.
Rules: never write to the CRM. Don't change rates or goals. Count meetings by the attribution field, not pipeline source.
Delivery: attach the .xlsx with 1 to 2 sentences: month-to-date held vs goal, what I'd earn if the month ended today, current pace, and any newly held or closed-won deals since last refresh. If nothing changed, send nothing (or one line with the held count). If the CRM or script fails, say what failed.
```
Uses the shared harness rules in [agent-harness](../agent-harness/).

## Files
- refresh_data.py: CRM JSON -> Data tab, preserving manual flags; formula columns for held month, won, revenue month.
- config.example.json: copy to config.json and set your CRM user id and field API names.

## Lessons
- A guarantee or ramp floor only pays when it beats earned commission; never add it on top.
- Keep a manual "count as held" override per row for disputed meetings.
