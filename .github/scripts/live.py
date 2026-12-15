"""Write the live Machine Guestbook numbers into README.md between the live markers."""
import json
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

API = "https://bidhansapkota.com.np/api/stats"
README = Path(__file__).resolve().parents[2] / "README.md"


def load(source):
    if source:
        return json.loads(Path(source).read_text())
    req = urllib.request.Request(API, headers={"User-Agent": "profile-readme-refresh"})
    with urllib.request.urlopen(req, timeout=20) as res:
        return json.load(res)


def line(stats):
    t = stats["totals"]
    since = datetime.fromtimestamp(stats["since"] / 1000, tz=timezone.utc).strftime("%-d %b %Y")
    visits, companies, signed = t["aiVisits"], t["operators"], t["signatures"]
    def s(n, one, many):
        return f"{n:,} {one if n == 1 else many}"
    signed_text = "no agent has signed yet" if signed == 0 else f"{s(signed, 'agent', 'agents')} signed"
    day = datetime.now(timezone.utc).strftime("%-d %b %Y")
    return (
        f"`live` {s(visits, 'AI visit', 'AI visits')} from {s(companies, 'company', 'companies')} "
        f"since {since}, {signed_text}. <sub>Refreshed {day}.</sub>"
    )


def main():
    text = README.read_text()
    new = re.sub(
        r"<!-- live:start -->.*?<!-- live:end -->",
        f"<!-- live:start -->\n{line(load(sys.argv[1] if len(sys.argv) > 1 else None))}\n<!-- live:end -->",
        text,
        flags=re.S,
    )
    README.write_text(new)


if __name__ == "__main__":
    main()
