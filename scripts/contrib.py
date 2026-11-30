"""Draws assets/contributions.svg from the GitHub contribution calendar.
Usage: python3 scripts/contrib.py calendar.json   (the JSON returned by the query in .github/workflows/contributions.yml)"""
import json
import sys
from datetime import date
from pathlib import Path

cal = json.load(open(sys.argv[1], encoding="utf-8"))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
weeks = cal["weeks"]
SHADE = {"NONE": "#16302a", "FIRST_QUARTILE": "#2c5c47", "SECOND_QUARTILE": "#4a8a63",
         "THIRD_QUARTILE": "#8fae6a", "FOURTH_QUARTILE": "#d9bd6c"}
W, H, CELL, STEP = 1280, 236, 17, 22
left, top = (W - len(weeks) * STEP + STEP - CELL) // 2, 84
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif">',
       f'<rect width="{W}" height="{H}" rx="10" fill="#0a1a16"/>',
       f'<text x="{left}" y="42" font-size="24" font-weight="600" fill="#f5f5f2">{cal["totalContributions"]:,} contributions in the last year</text>']
last = None
for i, week in enumerate(weeks):
    first = date.fromisoformat(week["contributionDays"][0]["date"])
    if first.month != last and first.day <= 7:
        out.append(f'<text x="{left + i * STEP}" y="72" font-size="14" fill="#c8d3cc">{first:%b}</text>')
        last = first.month
    for day in week["contributionDays"]:
        row = (date.fromisoformat(day["date"]).weekday() + 1) % 7          # Sunday first, as on GitHub
        n = day["contributionCount"]
        out.append(f'<rect x="{left + i * STEP}" y="{top + row * STEP - 4}" width="{CELL}" height="{CELL}" rx="3" '
                   f'fill="{SHADE[day["contributionLevel"]]}"><title>{n} on {day["date"]}</title></rect>')
out.append("</svg>")
Path(__file__).resolve().parent.parent.joinpath("assets/contributions.svg").write_text("\n".join(out) + "\n", encoding="utf-8")
print(cal["totalContributions"], "contributions,", len(weeks), "weeks")
