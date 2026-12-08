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
GOAL = MILESTONES[-1]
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


def point(total):
    return round(52 + 1002 * min(total, GOAL) / GOAL, 1)


def make_card(total):
    next_stop = next((stop for stop in MILESTONES if stop > total), None)
    stage = "50K reached" if next_stop is None else f"{next_stop-total:,} to {next_stop//1000}K"
    stops = []
    for milestone in MILESTONES:
        x = point(milestone)
        reached = milestone <= total
        accent = "#a3dfbf" if reached else "#f5cf90"
        fill = "#23443e" if reached else "#1b273b"
        icon = '<path d="m-6 0 4 4 8-9" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>' if reached else '<path d="M-4 0h8M0-4v8" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'
        stops.append(f'<g transform="translate({x} 209)" color="{accent}">'
                     f'<circle r="13" fill="{fill}" stroke="{accent}" stroke-width="1.5"/>{icon}'
                     f'<text y="39" text-anchor="middle" class="small" fill="{accent}">{milestone//1000}K</text></g>')

    snow = "".join(
        f'<circle cx="{(i * 149 + 23) % 1120}" cy="{(i * 47 + 13) % 190}" r="{2.1 if i % 6 == 0 else 1.4}"/>'
        for i in range(60)
    )
    position = point(total)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 332" width="1120" height="332" role="img" aria-labelledby="title desc">
<title id="title">The 50K Sleigh Run</title>
<desc id="desc">{total:,} GitHub contributions in the past year. {stage}. Five milestones from 10,000 to 50,000.</desc>
<defs>
  <linearGradient id="night" x2="1" y2="1" gradientUnits="objectBoundingBox"><stop stop-color="#101c34"/><stop offset="1" stop-color="#1b373c"/></linearGradient>
  <linearGradient id="trail"><stop stop-color="#66a9ad"/><stop offset="1" stop-color="#c8edaa"/></linearGradient>
  <clipPath id="frame"><rect width="1120" height="332" rx="15"/></clipPath>
</defs>
<style>
  .mono,.small {{font-family: ui-monospace,"SFMono-Regular",Consolas,monospace}}
  .mono {{font-size:19px;letter-spacing:1.3px;font-weight:700}}
  .small {{font-size:22px;font-weight:700}}
  .number {{font:700 74px system-ui,-apple-system,"Segoe UI",sans-serif;font-variant-numeric:tabular-nums}}
  .detail {{font:600 29px system-ui,-apple-system,"Segoe UI",sans-serif}}
  .snow {{animation: snowfall 5s ease-in-out infinite alternate}}
  @keyframes snowfall {{to {{transform:translate(9px,19px);opacity:.45}}}}
  @media (prefers-reduced-motion: reduce) {{ .snow {{ animation: none; }} }}
</style>
<g clip-path="url(#frame)">
  <rect width="1120" height="332" fill="url(#night)"/>
  <g class="snow" fill="#8db5c8" opacity=".28">{snow}</g>
  <path d="M0 214Q161 172 345 224T688 212T1120 199V332H0Z" fill="#0d1a2e" opacity=".6"/>
  <rect x="0" y="267" width="1120" height="65" fill="#0a1627"/>
  <path d="M0 267H1120" stroke="#395664"/>
  <text x="46" y="37" class="mono" fill="#f5cf90">WINTER CONTRIBUTION TRAIL</text>
  <text x="42" y="119" class="number" fill="#f4f8fc">{total:,}</text>
  <text x="47" y="157" class="mono" fill="#b0c6d8">GITHUB CONTRIBUTIONS IN THE PAST YEAR</text>
  <text x="1063" y="46" text-anchor="end" class="mono" fill="#a3dfbf">THE 50K SLEIGH RUN</text>
  <text x="1063" y="88" text-anchor="end" class="detail" fill="#f6d499">{stage}</text>
  <path d="M52 209H1054" stroke="#536b78" stroke-width="5" stroke-linecap="round" stroke-dasharray="2 10"/>
  <path d="M52 209H{position}" stroke="url(#trail)" stroke-width="5" stroke-linecap="round"/>
  {''.join(stops)}
  <g transform="translate({position} 182)" fill="none" stroke-linecap="round" stroke-linejoin="round">
    <path d="M-19-4h32l5-7M-17-4l5 8h19l6-8M-23 8q3 4 7 4h29q8 0 9-5" stroke="#fbca83" stroke-width="2.5"/>
    <path d="M-17-5v-8h10v8m3 0v-11h11v11" stroke="#f79692" stroke-width="2.5"/>
  </g>
  <text x="1063" y="306" text-anchor="end" class="mono" fill="#a3dfbf">OPEN LIVE COUNTDOWN  →</text>
</g>
<rect x=".5" y=".5" width="1119" height="331" rx="15" fill="none" stroke="#385362"/>
</svg>
"""



def make_calendar(total, days):
    tones = ("#253552", "#41646a", "#629780", "#9ac6a0", "#ffcc84")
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
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 293" width="1120" height="293" role="img" aria-labelledby="title desc">
<title id="title">Winter contribution calendar</title>
<desc id="desc">{total:,} GitHub contributions in the past year. Each square shows the activity level for one day.</desc>
<defs>
  <linearGradient id="sky" x2="1" y2="1"><stop stop-color="#192648"/><stop offset="1" stop-color="#233d50"/></linearGradient>
  <pattern id="wax" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(-22)">
    <path d="M0 1h5m-4 3h3" stroke="#ffe8bc" opacity=".12" stroke-width=".7"/>
  </pattern>
</defs>
<rect x=".5" y=".5" width="1119" height="292" rx="14" fill="url(#sky)" stroke="#52657b"/>
<path d="M0 270q121-34 237-17t244 12q118-34 229-13t210 7 200-21v54H0Z" fill="#101e37" opacity=".53"/>
<g font-family="ui-monospace,Consolas,monospace">
  <text x="45" y="42" fill="#ffda9a" font-size="25" font-weight="700" letter-spacing="1.2">WINTER CONTRIBUTION CALENDAR</text>
  <text x="46" y="72" fill="#c7d9e6" font-size="17">{total:,} contributions in the past year</text>
  <g fill="#bdcedf" font-size="15">
    {''.join(labels)}
    <text x="45" y="141">Mon</text><text x="45" y="177">Wed</text><text x="45" y="213">Fri</text>
    <text x="883" y="268">Less</text><text x="1032" y="268">More</text>
  </g>
</g>
{''.join(cells)}
{legend}
<path d="M1038 42h18m-9-9v18m29 6h10m-5-5v10m-65 1h7m-3-4v8" stroke="#e7cc9f" stroke-width="2" stroke-linecap="round" opacity=".74"/>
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
            rf"(?<=\()(assets/{name}\.svg|assets/winter-live/{name}-[a-f0-9]{{12}}\.svg)(?=\))"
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
        "winter-trail": make_card(total),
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
