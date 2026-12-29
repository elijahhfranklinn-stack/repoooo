#!/usr/bin/env python3
"""Mention monitor feed prefetch: Hacker News (Algolia API) + Google News RSS.

Prints one JSON line. Exit 0 = no new hits, 10 = new hits written to
<outdir>/mention-prefetch-<YYYY-MM-DD>.txt, 20 = a source failed or errored
(never 10 on a failure). Seen-state (state.json next to this script) and the
output file are only written with --commit; without it this is a dry run.
Covers only HN and Google News. Reddit (often blocks scripted fetches), X, YouTube,
Instagram and TikTok stay with the bot. No model calls, no secrets.
"""
import argparse, html, json, os, re, sys, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
CT = ZoneInfo("America/Chicago")
UA = "Mozilla/5.0 (X11; Linux x86_64) mention-feed-prefetch/1.0"
# Config lives in config.json next to this script (see config.example.json).
CFG = json.load(open(os.environ.get("MENTION_CONFIG", os.path.join(HERE, "config.json"))))
OWN_HOSTS = tuple(CFG["own_hosts"])          # your own sites, never counted as mentions
DOMAIN_TERMS = CFG["domain_terms"]            # a query on one of these always qualifies
# Bar: the brand word counts only in your industry context.
CONTEXT = re.compile(CFG["context_regex"], re.I)
BRAND_WORD = re.compile(r"\b%s\b" % re.escape(CFG["brand_word"]))  # case-sensitive on purpose
HN_QUERIES = CFG["hn_queries"] + DOMAIN_TERMS
GN_QUERIES = CFG["gnews_queries"] + ['"%s"' % d for d in DOMAIN_TERMS]

def get(url, timeout=20):
    last = None
    for _ in range(2):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                if r.status != 200:
                    raise RuntimeError("HTTP %s" % r.status)
                return r.read()
        except Exception as e:  # noqa
            last = e
            time.sleep(1)
    raise RuntimeError("%s: %s" % (url.split("?")[0], last))

def own(url):
    host = urllib.parse.urlparse(url or "").netloc.lower()
    return any(host == h or host.endswith("." + h) for h in OWN_HOSTS)

def qualifies(text, query):
    if any(d in query for d in DOMAIN_TERMS):
        return True
    return bool(BRAND_WORD.search(text) and CONTEXT.search(text))

def strip_html(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()

def hn(since_ts):
    hits = []
    for q in HN_QUERIES:
        url = ("https://hn.algolia.com/api/v1/search_by_date?" + urllib.parse.urlencode(
            {"query": q, "tags": "(story,comment)", "numericFilters": "created_at_i>%d" % since_ts, "hitsPerPage": 50}))
        data = json.loads(get(url))
        for h in data.get("hits", []):
            title = h.get("title") or h.get("story_title") or ""
            body = strip_html(h.get("comment_text") or h.get("story_text") or "")
            link_out = h.get("url") or h.get("story_url") or ""
            if not qualifies(title + " " + body + " " + link_out, q):
                continue
            hits.append({"id": "hn:" + str(h["objectID"]), "source": "Hacker News",
                         "date": datetime.fromtimestamp(h.get("created_at_i", 0), timezone.utc).astimezone(CT).strftime("%Y-%m-%d %H:%M CT"),
                         "title": title[:200], "url": "https://news.ycombinator.com/item?id=%s" % h["objectID"],
                         "snippet": (body or link_out)[:240], "query": q})
    return hits

def gnews(days):
    hits = []
    for q in GN_QUERIES:
        url = "https://news.google.com/rss/search?" + urllib.parse.urlencode(
            {"q": "%s when:%dd" % (q, days), "hl": "en-US", "gl": "US", "ceid": "US:en"})
        root = ET.fromstring(get(url))
        for it in root.iter("item"):
            title = it.findtext("title") or ""
            desc = strip_html(it.findtext("description") or "")
            src = it.find("source")
            src_url = src.get("url") if src is not None else ""
            if own(src_url):
                continue
            if not qualifies(title + " " + desc, q):
                continue
            pub = it.findtext("pubDate")
            try:
                d = parsedate_to_datetime(pub).astimezone(CT).strftime("%Y-%m-%d %H:%M CT")
            except Exception:
                d = pub or ""
            hits.append({"id": "gn:" + (it.findtext("guid") or it.findtext("link") or title), "source": "Google News" + (" / " + src.text if src is not None and src.text else ""),
                         "date": d, "title": title[:200], "url": it.findtext("link") or "", "snippet": desc[:240], "query": q})
    return hits

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--commit", action="store_true", help="advance seen-state and write the output file")
    ap.add_argument("--state", default=os.path.join(HERE, "state.json"))
    ap.add_argument("--outdir", default=".")
    ap.add_argument("--window-days", type=int, help="override the lookback (testing only, max 365)")
    a = ap.parse_args()
    now = time.time()
    today = datetime.now(CT).strftime("%Y-%m-%d")
    try:
        st = json.load(open(a.state)) if os.path.exists(a.state) else {"seen": {}, "last_commit": None}
    except Exception as e:
        print(json.dumps({"status": "error", "error": "bad state file: %s" % e})); return 20
    since = (st.get("last_commit") or now - 4 * 86400) - 12 * 3600  # 12h overlap; dedupe handles repeats
    since = max(since, now - 7 * 86400)
    if a.window_days:
        since = now - min(365, a.window_days) * 86400
    days = max(1, min(365, int((now - since) / 86400) + 1))
    errors, hits = [], []
    for name, fn, arg in (("hn", hn, int(since)), ("gnews", gnews, days)):
        try:
            hits += fn(arg)
        except Exception as e:
            errors.append("%s: %s" % (name, str(e)[:200]))
    seen = st.get("seen", {})
    new, ids = [], set()
    for h in hits:
        if h["id"] in seen or h["id"] in ids:
            continue
        ids.add(h["id"]); new.append(h)
    out = os.path.join(a.outdir, "mention-prefetch-%s.txt" % today)
    if a.commit:
        lines = ["# Mention feed prefetch %s (Hacker News + Google News only; window %d days)" % (today, days),
                 "# New hits: %d. Errors: %s" % (len(new), "; ".join(errors) or "none"),
                 "# Still check yourself: Reddit, X, YouTube, Instagram, TikTok. Apply the bar; these are candidates, not confirmed hits.", ""]
        for h in new:
            lines.append("%s | %s | %s | %s\n  %s\n  (query: %s)" % (h["source"], h["date"], h["title"], h["url"], h["snippet"], h["query"]))
        if os.path.exists(out):
            # never clobber an earlier file from today; append this run below it
            open(out, "a").write("\n# Later run %s\n" % datetime.now(CT).strftime("%H:%M CT") + "\n".join(lines[1:]) + "\n")
        else:
            open(out, "w").write("\n".join(lines) + "\n")
        if not errors:  # only advance state on a clean run
            for h in new:
                seen[h["id"]] = today
            cutoff = datetime.fromtimestamp(now - 45 * 86400, CT).strftime("%Y-%m-%d")
            st["seen"] = {k: v for k, v in seen.items() if v >= cutoff}
            st["last_commit"] = now
            tmp = a.state + ".tmp"; json.dump(st, open(tmp, "w"), indent=1); os.replace(tmp, a.state)
    code = 20 if errors else (10 if new else 0)
    print(json.dumps({"status": {0: "no_change", 10: "new_hits", 20: "error"}[code], "new": len(new), "candidates": len(hits),
                      "window_days": days, "errors": errors, "output": out if a.commit else None, "committed": a.commit and not errors}))
    return code

if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(json.dumps({"status": "error", "error": str(e)[:300]})); sys.exit(20)
