#!/usr/bin/env python3
"""Read official documentation notices and compare supplied snapshots. Never replace the archive."""
import argparse
import datetime as dt
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

FEEDS = {
    "search": "https://developers.google.com/search/updates/search_docs_updates.rss",
    "crawl": "https://developers.google.com/crawling/docs/changelog/crawling_docs_updates.rss",
}
SOURCES = Path(__file__).resolve().parents[1] / "references" / "sources"
LIMIT = 4 * 1024 * 1024


# Route notices to a small set of review candidates. Title matches do not
# indicate that a specific archived rule changed. Unmatched notices stay visible.
TOPICS = (
    (r"ugc fresh data", ("G032",)),
    (r"explicit (?:video|content)|safesearch", ("G159", "G160")),
    (r"favorites|preferred sources", ("G020",)),
    (r"search profile", ("G015",)),
    (r"googsrc|google search traffic in analytics", ("G135",)),
    (r"robots[.]txt|robots exclusion", ("G065", "G066")),
    (r"storebot|special.case crawler", ("G072",)),
    (r"google-extended", ("G076",)),
    (r"fetcher|google.lens", ("G073",)),
    (r"status codes?|http errors?|redirect", ("G078", "G107")),
    (r"\b404\b|crawling errors", ("G056", "G078")),
    (r"google-agent", ("G062",)),
    (r"canonical|hreflang", ("G087", "G157")),
    (r"sitemaps?", ("G049",)),
    (r"noindex|robots meta|x-robots-tag", ("G100",)),
    (r"structured data|rich results?|schema[.]org", ("G026",)),
    (r"\bfaqpage\b|\bfaq (?:rich|structured|markup|schema)", ("G186",)),
    (r"search console|search analytics|performance report", ("G131", "G176", "G178")),
    (r"generative ai|ai overviews?|ai mode|search ai|ai features|ai optimization", ("G036", "G038")),
    (r"spam|doorway|abuse", ("G163",)),
    (r"core update|ranking (?:system|section)", ("G116", "G113")),
)


def review_candidates(title):
    return sorted({gid for pattern, ids in TOPICS if re.search(pattern, title, re.I) for gid in ids})


def first_day(days, today):
    if not 1 <= days <= 3650:
        raise ValueError("--days must be between 1 and 3650 inclusive")
    return today - dt.timedelta(days=days - 1)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def read_feed(kind, path=None):
    if path:
        stream = path.open("rb")
    else:
        stream = urllib.request.build_opener(NoRedirect).open(FEEDS[kind], timeout=12)
    with stream:
        raw = stream.read(LIMIT+1)
    if len(raw) > LIMIT or "<!doctype" in raw.decode("utf-8-sig").lower():
        raise ValueError("Unexpected XML or feed too large")
    channel = ET.fromstring(raw).find("channel")
    expected = FEEDS[kind].rsplit("/", 1)[0]
    if channel is None or channel.findtext("link", "").rstrip("/") != expected:
        raise ValueError(f"Unexpected {kind} feed. Check the official URL.")
    entries = []
    for item in channel.findall("item"):
        date = parsedate_to_datetime(item.findtext("pubDate", "").strip()).date()
        title = item.findtext("title", "").strip()
        if not title:
            raise ValueError("Missing update title")
        link = item.findtext("link", "").strip()
        entries.append(dict(date=date.isoformat(), title=title, review_ids=review_candidates(title),
                            url=link if link.split("#")[0].rstrip("/") == expected else expected))
    if not entries:
        raise ValueError(f"Empty {kind} feed")
    return sorted(entries, key=lambda x: x["date"], reverse=True)


def check(since, files=None, snapshots=None):
    sources = {}
    for p in SOURCES.glob("G*.md"):
        m = re.match(r"G(\d{3})\b", p.name)
        if m and int(m.group(1)) <= 183:
            sources[p.name[:4]] = p
    result = {"since_inclusive":since.isoformat(), "feeds":{}, "archive_count":len(sources),
              "warning":"Change notices are selective. Missing notices and byte matches do not establish current policy."}
    incomplete = False
    for kind in FEEDS:
        try:
            entries = read_feed(kind, files[kind] if files else None)
            earliest = entries[-1]["date"]
            gap = since.isoformat() < earliest
            incomplete |= gap
            result["feeds"][kind] = dict(earliest=earliest, latest=entries[0]["date"], possible_history_gap=gap,
                                         notices=[e for e in entries if e["date"] >= since.isoformat()])
        except (ValueError, OSError, TypeError, ET.ParseError, OverflowError) as exc:
            result["feeds"][kind] = {"unavailable": str(exc)}
            incomplete = True
    selected = [item for feed in result["feeds"].values() for item in feed.get("notices", [])]
    result["review"] = dict(notices=len(selected), unclassified=sum(not item["review_ids"] for item in selected),
                            candidate_ids=sorted({gid for item in selected for gid in item["review_ids"]}),
                            incomplete_feeds=incomplete,
                            method="Title hints only. Verify each material claim on its official page. G186 is an editorial note.")
    if snapshots is not None:
        if not snapshots.is_dir() or snapshots.resolve() == SOURCES:
            raise ValueError("Supply a separate folder of newly obtained Gnnn*.md files")
        newer = {}
        for p in snapshots.glob("G*.md"):
            gid = p.name[:4]
            if gid in sources and re.fullmatch(r"G[0-9]{3}(?:-.*)?\.md", p.name):
                if gid in newer or p.is_symlink() or not p.is_file():
                    raise ValueError(f"Ambiguous comparison file for {gid}")
                newer[gid] = p
        missing = sorted(sources.keys()-newer.keys())
        changed = sorted(k for k in newer if newer[k].read_bytes() != sources[k].read_bytes())
        result["comparison"] = dict(compared=len(newer), changed=changed, missing=missing)
        incomplete |= bool(missing)
    return result, incomplete


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8" if stream is sys.stdout else stream.encoding,
                               errors="backslashreplace")
    cli = argparse.ArgumentParser(description=__doc__)
    window = cli.add_mutually_exclusive_group(required=True)
    window.add_argument("--since", type=dt.date.fromisoformat, help="Last review day, YYYY-MM-DD")
    window.add_argument("--days", type=int, help="Number of UTC calendar days including today (1 to 3650)")
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--online", action="store_true", help="GET only the two Google developer RSS feeds")
    mode.add_argument("--files", type=Path, nargs=2, metavar=("SEARCH_RSS", "CRAWL_RSS"))
    cli.add_argument("--snapshots", type=Path, help="Optional independent replacement collection to compare only")
    args = cli.parse_args()
    try:
        files = dict(zip(FEEDS,args.files)) if args.files else None
        since = args.since or first_day(args.days, dt.datetime.now(dt.timezone.utc).date())
        result, incomplete = check(since, files, args.snapshots)
        print(json.dumps(result, indent=2))
        raise SystemExit(2 if incomplete else 0)
    except (OSError, ValueError) as exc:
        cli.error(str(exc))
