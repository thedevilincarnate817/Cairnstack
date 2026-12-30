#!/usr/bin/env python3
"""Collect security headlines into one page per day (standard library only).

Only the headline, link, source and time are stored, never article text.
Each item is filed under the day it was published (UK time). Re-running is safe:
new items are added, and existing items, intros and "hidden" flags are kept.
"""
import datetime as dt
import html
import json
import pathlib
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "content" / "briefing"
UK = ZoneInfo("Europe/London")
KEV = ("https://raw.githubusercontent.com/cisagov/kev-data/develop/"
       "known_exploited_vulnerabilities.json")
UA = "CairnstackBot/1.0 (+https://cairnstack.uk/about/)"
LOOKBACK_DAYS = 3
MAX_BYTES = 10 * 1024 * 1024
SKIP = re.compile(r"^(ISC Stormcast|Webinar:|\[Webinar\])", re.I)
# First match wins. Editors can correct a headline's topic in the CMS.
TOPICS = [
    ("Malware", r"malware|ransomware|stealer|trojan|backdoor|botnet|spyware|worm\b|infected|rootkit|\brat\b|malicious (npm|package|code|extension)"),
    ("Cybercrime", r"indict|arrest|sentenc|extradit|phish|scam|fraud|fake |charged|dismantl|lazarus|murder"),
    ("Policy", r"\blaws?\b|legislat|regulat|\bfine[ds]?\b|\bban(s|ned)?\b|emergency|sanction|\bbill\b|government"),
    ("Data breaches", r"breach|stole|steals|leak|hacked|\bhack\b|exposed|data theft"),
    ("Vulnerabilities", r"vulnerab|flaw|patch|cve-|zero-day|0-day|exploit|\brce\b|\bbugs?\b|bypass|escape"),
    ("Research", r"honeypot|framework|research|guidance|\bhow \b|what happens|migration|released"),
]
ATOM = "{http://www.w3.org/2005/Atom}"


def fetch(url):
    if urlsplit(url).scheme != "https":
        raise ValueError("feed URL must be https")
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as res:
        body = res.read(MAX_BYTES + 1)
    if len(body) > MAX_BYTES:
        raise ValueError("response too large")
    return body


def clean(text, limit=300):
    text = html.unescape(re.sub(r"<[^>]*>", "", text or ""))
    text = "".join(c if c.isprintable() else " " for c in text)
    return re.sub(r"\s+", " ", text).strip()[:limit]


def clean_title(text):
    # SANS ISC ends every title with ", (Tue, Dec 29th)".
    return re.sub(r",? \([A-Z][a-z]{2}, [A-Z][a-z]{2} \d{1,2}[a-z]{2}\)$", "", clean(text))


def topic(title):
    for name, pattern in TOPICS:
        if re.search(pattern, title, re.I):
            return name
    return "Other"


def parse_time(text):
    text = (text or "").strip()
    try:
        when = parsedate_to_datetime(text)
    except (TypeError, ValueError):
        when = dt.datetime.fromisoformat(text)
    if when.tzinfo is None:
        when = when.replace(tzinfo=dt.timezone.utc)
    return when.astimezone(UK)


def parse_feed(body, source):
    # Feeds never need a DTD; refusing one rules out entity-expansion attacks.
    if re.search(rb"<!(DOCTYPE|ENTITY)", body, re.I):
        raise ValueError("feed contains a DTD")
    root = ET.fromstring(body)
    for node in list(root.iter("item")) + list(root.iter(ATOM + "entry")):
        link = (node.findtext("link") or "").strip()
        if not link:
            for el in node.findall(ATOM + "link"):
                if el.get("rel", "alternate") == "alternate":
                    link = el.get("href", "")
        title = clean_title(node.findtext("title")
                            or node.findtext(ATOM + "title"))
        try:
            when = parse_time(node.findtext("pubDate")
                              or node.findtext(ATOM + "published")
                              or node.findtext(ATOM + "updated"))
        except (TypeError, ValueError):
            continue
        if title and not SKIP.match(title) and urlsplit(link).scheme in ("http", "https"):
            yield when, {"title": title, "url": link, "source": source,
                         "category": topic(title),
                         "time": when.isoformat(timespec="seconds"), "hidden": False}


def load(day):
    path = OUT / f"{day}.md"
    if not path.exists():
        noon = dt.datetime.combine(day, dt.time(0), UK)
        return {"title": f"{day:%A} {day.day} {day:%B %Y}", "date": noon.isoformat(),
                "headlines": [], "exploited": []}, ""
    meta, end = json.JSONDecoder().raw_decode(path.read_text("utf-8"))
    meta["headlines"] = meta.get("headlines") or []
    meta["exploited"] = meta.get("exploited") or []
    return meta, path.read_text("utf-8")[end:].strip()


def main():
    today = dt.datetime.now(UK).date()
    days = [today - dt.timedelta(n) for n in range(LOOKBACK_DAYS)]
    pages = {d: load(d) for d in days}
    before = {d: json.dumps(p[0]) for d, p in pages.items()}
    seen = {i["url"] for m, _ in pages.values() for i in m["headlines"]}
    for meta, _ in pages.values():
        for item in meta["headlines"]:
            item.setdefault("category", topic(item["title"]))
    ok = failed = 0

    for feed in json.loads((ROOT / "data/feeds.json").read_text("utf-8"))["feeds"]:
        try:
            items = list(parse_feed(fetch(feed["url"]), feed["name"]))
            ok += 1
        except Exception as err:  # one broken feed must not stop the rest
            failed += 1
            print(f"::warning::{feed['name']}: {clean(str(err))}")
            continue
        for when, item in items:
            if when.date() in pages and item["url"] not in seen:
                seen.add(item["url"])
                pages[when.date()][0]["headlines"].append(item)

    try:
        for v in json.loads(fetch(KEV))["vulnerabilities"]:
            day = dt.date.fromisoformat(v["dateAdded"])
            if day not in pages or not re.fullmatch(r"CVE-\d{4}-\d{4,}", v["cveID"]):
                continue
            listed = pages[day][0]["exploited"]
            if any(e["cve"] == v["cveID"] for e in listed):
                continue
            listed.append({
                "cve": v["cveID"],
                "product": clean(f"{v['vendorProject']} {v['product']}"),
                "summary": clean(v["shortDescription"], 700),
                "ransomware": v.get("knownRansomwareCampaignUse") == "Known"})
        ok += 1
    except Exception as err:
        failed += 1
        print(f"::warning::CISA KEV: {clean(str(err))}")

    OUT.mkdir(parents=True, exist_ok=True)
    for day, (meta, body) in pages.items():
        if not (meta["headlines"] or meta["exploited"]) or json.dumps(meta) == before[day]:
            continue
        meta["headlines"].sort(key=lambda i: i["time"], reverse=True)
        text = json.dumps(meta, indent=2, ensure_ascii=False) + "\n"
        (OUT / f"{day}.md").write_text(text + (f"\n{body}\n" if body else ""), "utf-8")
        print(f"{day}: {len(meta['headlines'])} headlines, {len(meta['exploited'])} exploited")
    print(f"sources ok: {ok}, failed: {failed}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
