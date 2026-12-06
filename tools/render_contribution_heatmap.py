"""Render a standalone SVG from a public GitHub contribution calendar."""

import calendar
from datetime import date, datetime, timedelta, timezone
from html import escape
import json
from pathlib import Path
import subprocess
import sys

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""
PALETTE = ("#e6e7f2", "#c1ccff", "#90a6ff", "#5478ff", "#2146df")
CARD_PATH = Path(__file__).resolve().parents[1] / "cards" / "heatmap.svg"


def render(login, contribution_calendar, as_of):
    weeks = contribution_calendar["weeks"]
    x_start, y_start, step, size = 44, 96, 15, 12
    if not 1 <= len(weeks) <= 54:
        raise ValueError(f"Unexpected contribution calendar width: {len(weeks)} weeks")

    total = contribution_calendar["totalContributions"]
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="880" height="257" viewBox="0 0 880 257" role="img" aria-labelledby="title description">',
        f'<title id="title">{escape(login)}’s GitHub contributions</title>',
        f'<desc id="description">{total} GitHub contributions in the past year, as of {as_of.isoformat()}. Darker blue squares represent more contributions.</desc>',
        '<rect width="880" height="257" fill="#f1f1ef"/>',
        '<text x="43" y="62" fill="#151618" font-family="Georgia,serif" font-size="34">Every day, <tspan fill="#3158f6" font-style="italic">in blue</tspan></text>',
        '<text x="835" y="60" text-anchor="end" fill="#5b5d65" font-family="monospace" font-size="12" letter-spacing="1">REFRESHED DAILY</text>',
    ]

    last_month = None
    last_label_column = -4
    labels = []
    for column, week in enumerate(weeks):
        x = x_start + column * step
        for day in week["contributionDays"]:
            when = date.fromisoformat(day["date"])
            count = day["contributionCount"]
            if when > as_of:
                continue
            if when.month != last_month and column - last_label_column >= 4:
                labels.append((x, calendar.month_abbr[when.month]))
                last_month = when.month
                last_label_column = column
            level = min(count, len(PALETTE) - 1)
            row = (when.weekday() + 1) % 7
            y = y_start + row * step
            parts.append(f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="3" fill="{PALETTE[level]}"><title>{when.isoformat()}: {count} contributions</title></rect>')

    parts += ['<g fill="#5b5d65" font-family="monospace" font-size="11">']
    for x, label in labels:
        if x < 682:
            parts.append(f'<text x="{x}" y="221">{label}</text>')
    parts += ['<text x="706" y="221">less</text>', '<text x="836" y="221" text-anchor="end">more</text>', '</g>']
    for index, color in enumerate(PALETTE):
        x = 737 + index * 14
        parts.append(f'<rect x="{x}" y="211" width="11" height="11" rx="2" fill="{color}"/>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def render_activity(login, contribution_calendar, as_of):
    """Summarize the current month and the previous 11 calendar months."""
    month = as_of.replace(day=1)
    months = [month]
    for _ in range(11):
        month = (month - timedelta(days=1)).replace(day=1)
        months.append(month)
    months.reverse()
    counts = dict.fromkeys(months, 0)
    days = sorted(
        (date.fromisoformat(day["date"]), day["contributionCount"])
        for week in contribution_calendar["weeks"]
        for day in week["contributionDays"]
    )
    days = [(day, count) for day, count in days if months[0] <= day <= as_of]
    streak = longest = busiest_count = 0
    previous = busiest_day = None
    for day, count in days:
        counts[day.replace(day=1)] += count
        if count:
            streak = streak + 1 if previous and day - previous == timedelta(days=1) else 1
            longest = max(longest, streak)
            previous = day
        if count > busiest_count:
            busiest_day, busiest_count = day, count

    total = sum(counts.values())
    month_max = max(1, max(counts.values()))
    busiest = f"{busiest_day:%b %d} · {busiest_count}" if busiest_day else "—"
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="880" height="270" viewBox="0 0 880 270" role="img" aria-labelledby="title description">',
        f'<title id="title">{escape(login)}’s monthly GitHub activity</title>',
        f'<desc id="description">{total} contributions over 12 calendar months. Longest streak: {longest} days. Busiest day: {busiest}.</desc>',
        '<style>@keyframes rise{from{transform:scaleY(.12);opacity:.35}to{transform:scaleY(1);opacity:1}}.bar{transform-box:fill-box;transform-origin:center bottom;animation:rise .85s ease-out both}@media(prefers-reduced-motion:reduce){.bar{animation:none}}</style>',
        '<rect width="880" height="270" rx="15" fill="#f1f1ef"/>',
        '<text x="43" y="56" fill="#151618" font-family="Georgia,serif" font-size="32">Working in <tspan fill="#3158f6" font-style="italic">public</tspan></text>',
        '<text x="836" y="55" text-anchor="end" fill="#5b5d65" font-family="monospace" font-size="12" letter-spacing="1">LAST 12 MONTHS</text>',
        '<path d="M44 195H836" stroke="#d9dceb"/>',
    ]
    for index, (period, count) in enumerate(counts.items()):
        x = 48 + 66 * index
        height = max(3, round(103 * count / month_max))
        fill = "#3158f6" if count else "#dce1f5"
        parts += [
            f'<rect class="bar" style="animation-delay:{index*28}ms" x="{x}" y="{195-height}" width="40" height="{height}" rx="4" fill="{fill}"><title>{period:%B %Y}: {count} contributions</title></rect>',
            f'<text x="{x+20}" y="216" text-anchor="middle" fill="#5b5d65" font-family="monospace" font-size="11">{period:%b}</text>',
        ]

    parts += [
        '<g fill="#393e53" font-family="monospace" font-size="13">',
        f'<text x="44" y="248">CONTRIBUTIONS <tspan fill="#2549d8">{total}</tspan></text>',
        f'<text x="440" y="248" text-anchor="middle">LONGEST STREAK <tspan fill="#2549d8">{longest} DAY{"S" if longest != 1 else ""}</tspan></text>',
        f'<text x="836" y="248" text-anchor="end">BUSIEST DAY <tspan fill="#2549d8">{busiest}</tspan></text>',
        '</g></svg>',
    ]
    return "\n".join(parts) + "\n"


def main():
    login = sys.argv[1] if len(sys.argv) == 2 else "youzarr"
    response = subprocess.check_output(
        ["gh", "api", "graphql", "-f", f"query={QUERY}", "-f", f"login={login}"],
        encoding="utf-8",
    )
    data = json.loads(response)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    CARD_PATH.parent.mkdir(parents=True, exist_ok=True)
    as_of = datetime.now(timezone.utc).date()
    card = render(login, data, as_of)
    CARD_PATH.write_text(card, encoding="utf-8", newline="\n")
    CARD_PATH.with_name("activity.svg").write_text(render_activity(login, data, as_of), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
