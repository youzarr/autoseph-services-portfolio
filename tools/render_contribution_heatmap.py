"""Render a standalone SVG from a public GitHub contribution calendar."""

import calendar
from datetime import date, datetime, timezone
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


def main():
    login = sys.argv[1] if len(sys.argv) == 2 else "youzarr"
    response = subprocess.check_output(
        ["gh", "api", "graphql", "-f", f"query={QUERY}", "-f", f"login={login}"],
        encoding="utf-8",
    )
    data = json.loads(response)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    CARD_PATH.parent.mkdir(parents=True, exist_ok=True)
    card = render(login, data, datetime.now(timezone.utc).date())
    CARD_PATH.write_text(card, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
