# Daily third-party mention monitor

**Purpose:** a weekday digest of real third-party mentions of your company (reviews, comparisons, complaints, news, threads asking about you), each with a link.
**Schedule:** weekdays morning. Quiet on dead days.

## Prompt
```
Weekday third-party mention digest. Watch list: <BRAND>. If the brand is a common word, count a hit only when the context is clearly about the company. Exclude own properties: <OWN_DOMAINS> and the company's official social accounts and staff reposts.
First run feed_prefetch.py --commit (Hacker News + Google News candidates). Then cover Reddit, X, YouTube, Instagram, TikTok yourself; note any source that couldn't be checked.
Sweep the last 24 to 48 hours (Monday: since Friday morning). Each hit needs a real URL and a one-line gist. Never invent hits. Skip own posts, spam, bots, duplicate syndication, and anything already in earlier ledgers.
If something clears the bar, send a short digest grouped by platform, most interesting first. Draft-only: never post or reply. Always save the sweep to mentions-YYYY-MM-DD.md. Dead day: stay quiet.
```

## Files
- feed_prefetch.py: no-model candidate fetch. Exit 0 no new hits, 10 new hits, 20 a source failed. State only advances with --commit on a clean run.
- config.example.json: copy to config.json and set brand, own domains, context regex and queries.
