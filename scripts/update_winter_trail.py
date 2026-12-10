"""Refresh the winter trail from the total visible on the GitHub profile."""
from datetime import date, datetime, timedelta, timezone
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
ACCOUNT = "Ashutosh-Yadav-256"
MILESTONES = tuple(range(10_000, 50_001, 10_000))
TOTAL_ID = "js-contribution-activity-description"


class CalendarHeading(HTMLParser):
    def __init__(self):
        super().__init__()
        self.reading = False
        self.parts = []
        self.found = False
        self.days = {}

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "td" and "ContributionCalendar-day" in attributes.get("class", "").split():
            value = date.fromisoformat(attributes["data-date"])
            level = int(attributes["data-level"])
            if not 0 <= level <= 4:
                raise ValueError("GitHub returned an unexpected activity level.")
            self.days[value] = level
        if tag == "h2" and attributes.get("id") == TOTAL_ID:
            self.reading = True
            self.found = True

    def handle_endtag(self, tag):
        if tag == "h2":
            self.reading = False

    def handle_data(self, text):
        if self.reading:
            self.parts.append(text)


def parse_calendar(markup):
    heading = CalendarHeading()
    heading.feed(markup)
    title = " ".join("".join(heading.parts).split())
    match = re.fullmatch(r"([\d,]+) contributions? in the last year", title)
    if not heading.found or not match:
        raise ValueError("GitHub did not return the expected last-year contribution total.")
    if len(heading.days) < 350:
        raise ValueError("GitHub returned an incomplete contribution calendar.")
    return int(match[1].replace(",", "")), heading.days


def fetch_calendar():
    url = f"https://github.com/users/{ACCOUNT}/contributions"
    request = Request(url, headers={
        "Accept": "text/html",
        "Accept-Language": "en-US",
        "User-Agent": f"{ACCOUNT} public-profile contribution display",
    })
    with urlopen(request, timeout=25) as response:
        return parse_calendar(response.read().decode("utf-8"))


def make_calendar(total, days):
    tones = ("#1E293B", "#256052", "#10B981", "#8ED5B8", "#F5D061")
    starting_date = min(days)
    sunday = starting_date - timedelta(days=(starting_date.weekday() + 1) % 7)
    recent_month = None
    last_label_x = -100
    cells, labels = [], []
    for day, level in sorted(days.items()):
        week, weekday = divmod((day - sunday).days, 7)
        x, y = 94 + 18 * week, 112 + 18 * weekday
        if day.month != recent_month and x - last_label_x >= 43:
            labels.append(f'<text x="{x}" y="99">{day:%b}</text>')
            recent_month, last_label_x = day.month, x
        cells.append(f'<g><title>{day:%B %d, %Y} · GitHub activity level {level} of 4</title>'
                     f'<rect x="{x}" y="{y}" width="14" height="14" rx="3" fill="{tones[level]}"/>'
                     f'<rect x="{x}" y="{y}" width="14" height="14" rx="3" fill="url(#wax)"/></g>')

    legend = "".join(f'<rect x="{929 + 19 * i}" y="256" width="14" height="14" rx="3" fill="{tone}"/>'
                     for i, tone in enumerate(tones))
    goal = MILESTONES[-1]
    trail_start, trail_width = 94, 960
    trail_end = trail_start + trail_width
    progress = trail_start + round(trail_width * min(total, goal) / goal, 1)
    status = f"{max(0, goal - total):,} to 50K" if total < goal else "50K reached"
    stops = []
    for milestone in MILESTONES:
        x = trail_start + round(trail_width * milestone / goal)
        reached = total >= milestone
        color = "#8ED5B8" if reached else "#F5D061"
        mark = '<path d="m-5 0 3 3 6-7" stroke="currentColor" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' if reached else '<circle r="2.5" fill="currentColor"/>'
        stops.append(
            f'<g transform="translate({x} 356)" color="{color}">'
            f'<circle r="11" fill="#0D1322" stroke="currentColor" stroke-width="1.6"/>{mark}'
            f'<text y="37" text-anchor="middle" fill="currentColor" font-size="19" font-weight="700">{milestone//1000}K</text>'
            '</g>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 417" width="1120" height="417" role="img" aria-labelledby="title desc">
<title id="title">Winter contribution calendar</title>
<desc id="desc">Daily GitHub activity across the past year. {total:,} contributions. Milestones at 10K, 20K, 30K, 40K, and 50K. {status}.</desc>
<defs>
  <linearGradient id="sky" x2="1" y2="1"><stop stop-color="#090D16"/><stop offset="1" stop-color="#0D1322"/></linearGradient>
  <pattern id="wax" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(-22)">
    <path d="M0 1h5m-4 3h3" stroke="#ffe8bc" opacity=".12" stroke-width=".7"/>
  </pattern>
  <filter id="crayon" x="-10%" y="-20%" width="120%" height="140%">
    <feTurbulence type="fractalNoise" baseFrequency=".084" numOctaves="3" seed="27" result="grain"/>
    <feDisplacementMap in="SourceGraphic" in2="grain" scale="1.2" xChannelSelector="R" yChannelSelector="G"/>
  </filter>
</defs>
<rect x=".5" y=".5" width="1119" height="416" rx="14" fill="url(#sky)" stroke="#1E293B"/>
<path d="M0 270q121-34 237-17t244 12q118-34 229-13t210 7 200-21v54H0Z" fill="#1E293B" opacity=".35"/>
<g font-family="ui-monospace,Consolas,monospace">
  <text x="45" y="42" fill="#F5D061" font-size="25" font-weight="700" letter-spacing="1.2">WINTER CONTRIBUTION CALENDAR</text>
  <text x="46" y="72" fill="#c7d9e6" font-size="17">Daily GitHub activity over the past year</text>
  <g fill="#bdcedf" font-size="15">
    {''.join(labels)}
    <text x="45" y="141">Mon</text><text x="45" y="177">Wed</text><text x="45" y="213">Fri</text>
    <text x="883" y="268">Less</text><text x="1032" y="268">More</text>
  </g>
</g>
{''.join(cells)}
{legend}
<path d="M45 288h1030" stroke="#26354A"/>
<g font-family="ui-monospace,Consolas,monospace">
  <text x="45" y="320" fill="#F5D061" font-size="20" font-weight="700">CONTRIBUTION MILESTONES</text>
  <text x="1075" y="320" text-anchor="end" fill="#C7D9E6" font-size="17">{total:,} contributions · {status}</text>
  <path d="M{trail_start} 356H{trail_end}" stroke="#415067" stroke-width="4" stroke-linecap="round"/>
  <path d="M{trail_start} 356H{progress}" stroke="#8ED5B8" stroke-width="4" stroke-linecap="round"/>
  {''.join(stops)}
</g>
<path d="M1038 42h18m-9-9v18m29 6h10m-5-5v10m-65 1h7m-3-4v8" stroke="#F5D061" stroke-width="2" stroke-linecap="round" opacity=".72" filter="url(#crayon)"/>
</svg>
"""


def publish_images(root, images):
    """Use a different image URL whenever GitHub activity changes."""
    readme = root / "README.md"
    current = readme.read_text(encoding="utf-8")
    updated = current
    directory = root / "assets" / "winter-live"
    directory.mkdir(exist_ok=True)

    for name, svg in images.items():
        reference = re.compile(
            rf'(?:(?<=\()|(?<=src="))(assets/{name}\.svg|assets/winter-live/{name}-[a-f0-9]{{12}}\.svg)(?=\)|")'
        )
        matches = reference.findall(updated)
        if len(matches) != 1:
            raise ValueError(f"Expected one {name} link in README.md.")

        digest = sha256(svg.encode("utf-8")).hexdigest()[:12]
        output = directory / f"{name}-{digest}.svg"
        output.write_text(svg, encoding="utf-8", newline="\n")
        updated = reference.sub(output.relative_to(root).as_posix(), updated)

    if current == updated:
        return
    readme.write_text(updated, encoding="utf-8", newline="\n")

    # Preserve the preceding image so an already-cached README still renders briefly.
    for name in images:
        for image in directory.glob(f"{name}-*.svg"):
            if re.fullmatch(rf"{name}-[a-f0-9]{{12}}\.svg", image.name):
                ref = image.relative_to(root).as_posix()
                if ref not in current and ref not in updated:
                    image.unlink()


def main():
    data_path = ROOT / "docs" / "winter-data.json"
    total, days = fetch_calendar()
    publish_images(ROOT, {
        "winter-calendar": make_calendar(total, days),
    })
    snapshot = {
        "contributions": total,
        "milestones": list(MILESTONES),
    }
    previous = json.loads(data_path.read_text(encoding="utf-8")) if data_path.exists() else {}
    stable = {key: previous.get(key) for key in snapshot}
    if stable != snapshot or set(previous) != set(snapshot) | {"updatedAt"}:
        snapshot["updatedAt"] = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
        data_path.write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{total:,} contributions in the past year")


if __name__ == "__main__":
    main()
