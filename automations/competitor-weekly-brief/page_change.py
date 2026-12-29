#!/usr/bin/env python3
"""Competitor page-change check for a weekly competitive brief.

Fetches the competitor pages in urls.json (next to this script), strips them to
visible text, hashes it and compares with the last committed copy.
Prints one JSON line. Exit 0 = no page changed (first sight of a page is a
baseline, not a change), 10 = pages changed, listed with added/removed lines in
changed-<YYYY-MM-DD>.txt next to this script, 20 = a page
could not be fetched or the script errored (never 10 on a failure; the file
still lists whatever changed). State (state.json + state-texts/) and the output
file are only written with --commit. No model calls, no screenshots.
Covers pages only: X, press coverage and ad libraries stay with the bot.
"""
import argparse, concurrent.futures as cf, difflib, hashlib, html, json, os, re, sys, time, urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
CT = ZoneInfo("America/Chicago")
UA = "Mozilla/5.0 (X11; Linux x86_64) competitor-page-change/1.0"
DROP = re.compile(r"<(script|style|noscript|svg|template|iframe|head)\b.*?</\1\s*>", re.S | re.I)
BLOCK = re.compile(r"</?(p|div|h[1-6]|li|ul|ol|tr|td|th|section|article|header|footer|nav|br|a|button|span)\b[^>]*>", re.I)
NOISE = [re.compile(p) for p in (
    r"\b[0-9a-f]{16,}\b",                       # build ids, hashes
    r"©\s*\d{4}|copyright\s*\d{4}",               # footer year
    r"\b\d+\s+(minutes?|hours?|days?)\s+ago\b",   # relative times
)]

def fetch(url, timeout=25):
    last = None
    for _ in range(2):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-US"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                if r.status != 200:
                    raise RuntimeError("HTTP %s" % r.status)
                return r.read().decode(r.headers.get_content_charset() or "utf-8", "replace")
        except Exception as e:
            last = e
            time.sleep(1.5)
    raise RuntimeError(str(last)[:160])

def normalize(raw, ignore=()):
    t = DROP.sub(" ", raw)
    t = re.sub(r"<!--.*?-->", " ", t, flags=re.S)
    t = BLOCK.sub("\n", t)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    lines = []
    for ln in t.split("\n"):
        ln = re.sub(r"\s+", " ", ln).strip()
        for n in NOISE:
            ln = n.sub("", ln).strip()
        if any(re.fullmatch(rx, ln) for rx in ignore):
            continue
        if len(ln) >= 3 and (not lines or lines[-1] != ln):
            lines.append(ln)
    return "\n".join(lines)

def key(url):
    return hashlib.sha1(url.encode()).hexdigest()[:16]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--commit", action="store_true", help="advance state and write the changed file")
    ap.add_argument("--state-dir", default=HERE)
    ap.add_argument("--urls", default=os.path.join(HERE, "urls.json"))
    ap.add_argument("--outdir", default=HERE)
    a = ap.parse_args()
    today = datetime.now(CT).strftime("%Y-%m-%d")
    pages = json.load(open(a.urls))["pages"]
    sp = os.path.join(a.state_dir, "state.json"); td = os.path.join(a.state_dir, "state-texts")
    st = json.load(open(sp)) if os.path.exists(sp) else {"pages": {}}
    with cf.ThreadPoolExecutor(8) as ex:
        futs = {ex.submit(fetch, p["url"]): p for p in pages}
        ign = {p["url"]: p.get("ignore", []) for p in pages}
        res = {}
        for f in cf.as_completed(futs):
            p = futs[f]
            try:
                res[p["url"]] = ("ok", normalize(f.result(), ign[p["url"]]))
            except Exception as e:
                res[p["url"]] = ("err", str(e))
    changed, baseline, errors, new_state = [], [], [], {}
    for p in pages:
        u = p["url"]; status, val = res[u]
        if status == "err":
            errors.append({"url": u, "error": val}); continue
        if len(val) < 200:
            errors.append({"url": u, "error": "only %d chars of text (blocked or JS-only page)" % len(val)}); continue
        h = hashlib.sha256(val.encode()).hexdigest()
        new_state[u] = {"hash": h, "chars": len(val), "seen": today}
        old = st["pages"].get(u)
        if not old:
            baseline.append(u)
        elif old["hash"] != h:
            prev_path = os.path.join(td, key(u) + ".txt")
            prev = open(prev_path).read().split("\n") if os.path.exists(prev_path) else []
            def delta(cur):
                d = list(difflib.unified_diff(prev, cur.split("\n"), lineterm="", n=0))
                return ([x[1:] for x in d if x.startswith("+") and not x.startswith("+++")],
                        [x[1:] for x in d if x.startswith("-") and not x.startswith("---")])
            added, removed = delta(val)
            # Confirm with a second fetch: keep only lines that changed both times,
            # so A/B tests and rotating banners don't count as a change.
            try:
                val2 = normalize(fetch(u), p.get("ignore", []))
            except Exception as e:
                errors.append({"url": u, "error": "confirm fetch failed: " + str(e)}); new_state.pop(u, None); continue
            a2, r2 = delta(val2)
            added = [x[:200] for x in added if x in set(a2)]
            removed = [x[:200] for x in removed if x in set(r2)]
            if not added and not removed:
                new_state[u]["hash"] = old["hash"]; new_state[u]["seen"] = old.get("seen", today)
                new_state[u]["text"] = "\n".join(prev); continue
            changed.append(dict(p, added=added[:15], removed=removed[:15], n_added=len(added), n_removed=len(removed),
                                since=old.get("seen")))
        new_state[u]["text"] = val
    out = os.path.join(a.outdir, "changed-%s.txt" % today)
    if a.commit:
        lines = ["# Competitor page changes %s (%d pages checked, %d changed, %d new baselines, %d failed)" % (today, len(pages), len(changed), len(baseline), len(errors)),
                 "# Pages only. Still check X, press coverage and public ad libraries yourself. Lines are stripped page text; verify on the live page before citing.", ""]
        for c in changed:
            lines.append("## %s %s: %s (last seen %s; +%d / -%d lines)" % (c["competitor"], c["kind"], c["url"], c["since"], c["n_added"], c["n_removed"]))
            lines += ["  + " + x for x in c["added"]] + ["  - " + x for x in c["removed"]] + [""]
        for e in errors:
            lines.append("FAILED %s: %s" % (e["url"], e["error"]))
        if os.path.exists(out):
            open(out, "a").write("\n# Later run %s\n" % datetime.now(CT).strftime("%H:%M CT") + "\n".join(lines) + "\n")
        else:
            open(out, "w").write("\n".join(lines) + "\n")
        os.makedirs(td, exist_ok=True)
        for u, v in new_state.items():  # advance only pages that fetched cleanly
            open(os.path.join(td, key(u) + ".txt"), "w").write(v.pop("text"))
            st["pages"][u] = v
        st["last_commit"] = today
        tmp = sp + ".tmp"; json.dump(st, open(tmp, "w"), indent=1); os.replace(tmp, sp)
    code = 20 if errors else (10 if changed else 0)
    print(json.dumps({"status": {0: "no_change" if not baseline else "baseline", 10: "changed", 20: "error"}[code],
                      "checked": len(pages), "changed": len(changed), "baseline": len(baseline), "failed": len(errors),
                      "errors": [e["url"] + ": " + e["error"][:80] for e in errors][:5],
                      "output": out if a.commit else None, "committed": a.commit}))
    return code

if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(json.dumps({"status": "error", "error": str(e)[:300]})); sys.exit(20)
