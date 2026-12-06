import csv
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "burndown.csv"
OUTPUT = ROOT / "docs" / "burndown.svg"

def load_observations(path):
    with Path(path).open(newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))
    if not rows: raise ValueError("burndown must contain at least one observation")
    result, seen = [], set()
    for row in rows:
        try: day, points, scope = int(row["day"]), int(row["remaining_points"]), int(row["scope_change"])
        except (KeyError, TypeError, ValueError) as exc: raise ValueError("day, remaining_points, and scope_change must be integers") from exc
        if day < 0 or points < 0 or day in seen: raise ValueError("days must be unique and day/remaining points non-negative")
        seen.add(day); result.append({"day": day, "remaining_points": points, "scope_change": scope})
    return sorted(result, key=lambda row: row["day"])

def render_svg(rows):
    width, height, margin = 640, 360, 56
    max_day=max(1,max(r["day"] for r in rows)); max_points=max(1,max(r["remaining_points"] for r in rows))
    coords=[(margin+r["day"]/max_day*(width-2*margin), height-margin-r["remaining_points"]/max_points*(height-2*margin),r) for r in rows]
    points=" ".join("{:.1f},{:.1f}".format(x,y) for x,y,_ in coords)
    circles="".join('<circle cx="{:.1f}" cy="{:.1f}" r="5"><title>Day {}: {} points</title></circle>'.format(x,y,r["day"],r["remaining_points"]) for x,y,r in coords)
    labels="".join('<text x="{:.1f}" y="{}" text-anchor="middle">Day {}</text><text x="{:.1f}" y="{:.1f}" text-anchor="middle">{}</text>'.format(x,height-18,r["day"],x,y-10,r["remaining_points"]) for x,y,r in coords)
    lines=['<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360" role="img">','<title>Sprint burndown ? illustrative sample</title><desc>Remaining story points by sprint day.</desc>','<style>text{font:13px sans-serif;fill:#263238}polyline{fill:none;stroke:#1565c0;stroke-width:3}circle{fill:#ef6c00}line{stroke:#90a4ae}</style>','<text x="320" y="25" text-anchor="middle" font-size="18">Sprint burndown ? illustrative sample</text>','<line x1="56" y1="304" x2="584" y2="304"/><line x1="56" y1="56" x2="56" y2="304"/>','<text x="18" y="180" transform="rotate(-90 18 180)">Remaining points</text>','<polyline points="{}"/>'.format(points),circles,labels,'</svg>']
    return "\n".join(lines) + "\n"

def main():
    rows=load_observations(INPUT); OUTPUT.write_text(render_svg(rows),encoding="utf-8")
    print("Validated {} observations; wrote {}".format(len(rows),OUTPUT.relative_to(ROOT)))
if __name__ == "__main__": main()
