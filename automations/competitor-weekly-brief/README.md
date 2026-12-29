# Weekly competitive brief (call-ready)

**Purpose:** Monday intel you can actually use on cold calls and emails: what competitors changed in pricing, positioning, launches and ads.
**Schedule:** Mondays 8:00 AM local. Sends nothing if nothing changed.

## Prompt
```
Weekly competitive digest for a rep, call-ready, low usage.
1. Read the competitor list, surfaces and last watermark from memory. Competitors: <COMPETITORS>.
2. Run page_change.py --commit for the tracked pages. Then cheaply check X, press and public ad libraries since the watermark. Their own words beat coverage, which beats inference; every item carries a link and a date. Never invent anything.
3. If nothing changed, send nothing.
4. Otherwise send 3 to 5 talking points: one line on what changed with its link, plus one line on how to use it on a call or email. Add a short "Could not read" line only if a source failed.
5. Update the watermark.
6. Read only: never post, contact anyone, click an ad, sign up, spend or change a setting.
```

## Files
- page_change.py: fetches pages in urls.json, strips to visible text, diffs against the last committed copy. Exit 0 no change, 10 changed, 20 fetch error.
- urls.example.json: copy to urls.json.
