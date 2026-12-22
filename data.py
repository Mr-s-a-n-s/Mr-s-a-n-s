"""Build a public GitHub profile snapshot using only Python's standard library.

Run: python data.py data.json
All requests are public. GITHUB_TOKEN is optional and only used for REST limits.
"""

import argparse
from collections import Counter
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

USER = "Mr-s-a-n-s"
PROJECTS = (
    "Mr-sans-and-InitLoader-s-team/Escape-From-Duckov-Coop-Mod-Preview",
    f"{USER}/sulfur-core",
)
API = "https://api.github.com"


def fetch(url):
    request = Request(url, headers={
        "User-Agent": "Mr-s-a-n-s-profile",
        "Accept-Language": "en-US",
    })
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith(API + "/"):
        request.add_unredirected_header("Authorization", "Bearer " + token)
    for attempt in range(3):
        try:
            with urlopen(request, timeout=25) as response:
                return response.read().decode("utf-8")
        except (URLError, TimeoutError, ConnectionError) as exc:
            if attempt == 2 or (isinstance(exc, HTTPError)
                                and exc.code not in (408, 429, 500, 502, 503, 504)):
                raise
            time.sleep(2 ** (attempt + 1))


def api(path):
    return json.loads(fetch(API + path))


class Calendar(HTMLParser):
    """Match date cells to their tooltips by ID, never by layout or colour."""

    def __init__(self):
        super().__init__()
        self.cells = {}
        self.tips = {}
        self.active = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "td" and "data-date" in attrs:
            self.cells[attrs["id"]] = attrs["data-date"]
        elif tag == "tool-tip":
            self.active = attrs.get("for")

    def handle_data(self, data):
        key = self.active
        if key:
            self.tips[key] = self.tips.get(key, "") + data

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.active = None

    def counts(self):
        result = {}
        for key, day in self.cells.items():
            tip = self.tips.get(key, "").strip()
            match = re.match(r"(No|[0-9,]+)\s+contributions?\s+on\b", tip)
            if match:
                raw = match.group(1)
                result[day] = 0 if raw == "No" else int(raw.replace(",", ""))
        return result


def read_calendar(query=""):
    parser = Calendar()
    parser.feed(fetch(f"https://github.com/users/{USER}/contributions" + query))
    parser.close()
    return parser.counts()


def contributions(today):
    wanted = [(today - timedelta(days=n)).isoformat() for n in range(364, -1, -1)]
    counts = read_calendar()
    # GitHub's rolling view starts on a weekday boundary. Explicit ranges are
    # calendar years on GitHub, even if a request spans two different years.
    for year in sorted({d[:4] for d in wanted if d not in counts}):
        counts.update(read_calendar(f"?from={year}-01-01&to={year}-12-31"))
    missing = [d for d in wanted if d not in counts]
    if missing:
        raise ValueError(f"Missing GitHub contribution counts for {len(missing)} days"
                         f" starting {missing[0]}. Keeping the previous snapshot.")
    return {day: counts[day] for day in wanted}


def languages():
    totals = Counter()
    page = 1
    while True:
        repos = api(f"/users/{USER}/repos?type=owner&per_page=100&page={page}")
        for repo in repos:
            name = repo["name"]
            if repo["fork"] or repo["private"] or name.casefold() == USER.casefold():
                continue
            sizes = api(f"/repos/{USER}/{quote(name, safe='')}/languages")
            totals.update(sizes)
        if len(repos) < 100:
            break
        page += 1
    if not totals:
        raise ValueError("No public language data available. Keeping the previous snapshot.")
    return dict(totals.most_common())


def snapshot():
    today = datetime.now(timezone.utc).date()
    days = contributions(today)
    projects = []
    for name in PROJECTS:
        repo = api(f"/repos/{name}")
        projects.append({"stars": repo["stargazers_count"], "forks": repo["forks_count"]})
    return {"as_of": today.isoformat(), "days": days,
            "projects": projects, "languages": languages()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    dest = parser.parse_args().output
    data = snapshot()
    dest.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=dest.parent, mode="w", encoding="utf-8", delete=False) as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    Path(f.name).replace(dest)
    print(f"{dest}: {len(data['days'])} days, {sum(data['days'].values())} contributions")


if __name__ == "__main__":
    main()
