"""Leads for the shop picker from PriceAI's public data feed.

PriceAI publishes a machine-readable feed (https://priceai.cc/price-radar-api.md) and asks automated clients
to use it instead of crawling its pages. Each product lists its current Top 5 offers, plus a few preset
rankings (e.g. with warranty). We take only the 16688 product numbers from those offers, as leads:
every lead is then checked on 16688's own public pages by shoppick (price, stock, warranty, the risk terms in the
description), and only our own check is ever shown. PriceAI's titles and prices are not stored or published.

Polite use: one snapshot per run (shoppick runs once a day), identified User-Agent.
"""
import json
import re
import urllib.request

FEED = "https://data.priceai.cc/latest.json"
UA = "bbwith-shoppick/1.0 (+https://bbwith.com; daily, reads the price-radar feed only)"

# PriceAI product slug -> our plan key (代充 only: the buyer pays into their own account)
SLUG_PLAN = {
    "chatgpt-go": "chatgpt/go",
    "chatgpt-plus-recharge": "chatgpt/plus",
    "chatgpt-pro-5x": "chatgpt/pro-100",
    "chatgpt-pro-20x": "chatgpt/pro-200",
    "claude-pro-month": "claude/pro",
    "claude-max-5x": "claude/max-5x",
    "claude-max-20x": "claude/max-20x",
    "gemini-pro-recharge": "google-ai/pro",
    "super-grok": "grok/supergrok",
}
GOODS = re.compile(r"^https://www\.16688\.com\.cn/goods/(G\d+)")
PER_PLAN = 12


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=40))


def leads():
    """{plan: [{"goods_no": "G…", "lead": "priceai"}]}, cheapest offers first, 16688 products only."""
    latest = get(FEED)
    snap = get(latest["snapshot_url"])
    out = {}
    for p in snap.get("products", []):
        plan = SLUG_PLAN.get(p.get("slug"))
        if not plan:
            continue
        offers = list(p.get("top_offers") or [])
        for pr in p.get("presets") or []:
            offers += pr.get("top_offers") or []
        seen, rows = set(), []
        for o in sorted(offers, key=lambda o: o.get("price") or 1e9):
            m = GOODS.match(o.get("url") or "")
            if not m or m.group(1) in seen or o.get("effective_status", o.get("status")) not in ("available", "in_stock"):
                continue
            seen.add(m.group(1))
            rows.append({"goods_no": m.group(1), "lead": "priceai"})
        if rows:
            out[plan] = rows[:PER_PLAN]
    return out


if __name__ == "__main__":
    for k, v in leads().items():
        print(k, len(v), " ".join(r["goods_no"] for r in v))
