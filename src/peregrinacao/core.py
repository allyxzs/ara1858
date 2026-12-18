"""Domain core: walking pilgrimage stages, lodging, water and rest days."""
import json
import math

DEMO_INPUT = json.loads('{"pace_kmh": 4.2, "max_km_day": 28, "items": [{"name": "Old town gate", "km": 24, "lodging": true, "water_points": 3}, {"name": "Vineyard villages", "km": 27, "lodging": true, "water_points": 2}, {"name": "High moor", "km": 31, "lodging": false, "water_points": 0}, {"name": "River crossing", "km": 22, "lodging": true, "water_points": 4}, {"name": "Pine forest", "km": 26, "lodging": true, "water_points": 1}, {"name": "Stone bridge", "km": 25, "lodging": true, "water_points": 3}, {"name": "Cathedral square", "km": 19, "lodging": true, "water_points": 2}]}')
METRIC_ORDER = ['total_km', 'walking_hours', 'days', 'rest_days', 'total_days', 'longest_km', 'lodging_gaps', 'water_points', 'shell_markers']


def _r1(x):
    return math.floor(x * 10 + 0.5) / 10


def plan(data):
    items = data.get("items", [])
    pace = float(data.get("pace_kmh", 4.2)) or 4.2
    max_km = float(data.get("max_km_day", 28)) or 28
    total_km = sum(float(i["km"]) for i in items)
    longest = max((float(i["km"]) for i in items), default=0.0)
    gaps = sum(1 for i in items if not i.get("lodging"))
    water = sum(int(i.get("water_points", 0)) for i in items)
    days = max(1, math.ceil(total_km / max_km)) if total_km else 0
    rest = days // 6
    summary = {
        "total_km": _r1(total_km),
        "walking_hours": _r1(total_km / pace),
        "days": days,
        "rest_days": rest,
        "total_days": days + rest,
        "longest_km": _r1(longest),
        "lodging_gaps": gaps,
        "water_points": water,
        "shell_markers": math.ceil(total_km / 25),
    }
    warnings = []
    if longest > max_km:
        warnings.append("long_stage")
    if gaps:
        warnings.append("lodging_gap")
    if any(int(i.get("water_points", 0)) == 0 for i in items):
        warnings.append("no_water")
    rows = [{
        "name": i["name"],
        "value": _r1(float(i["km"])),
        "detail": f"{_r1(float(i['km']) / pace)} h · {int(i.get('water_points', 0))} 💧",
    } for i in items]
    return {"agent": "ara1858", "summary": summary, "items": rows, "warnings": warnings}


def grafico_svg():
    """Deterministic chart SVG generated from the demo result."""
    result = plan(DEMO_INPUT)
    rows = result["items"]
    top = max([1.0] + [abs(r["value"]) for r in rows])
    height = 90 + len(rows) * 46
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="{height}" viewBox="0 0 880 {height}">',
        f'<rect width="880" height="{height}" fill="#0b0e14"/>',
        '<text x="24" y="40" fill="#fbbf24" font-size="24" font-weight="bold">'
        'ARA 1858 — Walking Pilgrimage Planner</text>',
    ]
    for i, row in enumerate(rows):
        y = 70 + i * 46
        w = max(8.0, abs(row["value"]) / top * 480)
        parts.append(f'<text x="24" y="{y + 20}" fill="#e8ecf3" font-size="15">{row["name"]}</text>')
        parts.append(f'<rect x="300" y="{y}" width="{w:.1f}" height="26" rx="13" fill="#fbbf24"/>')
        parts.append(f'<text x="{308 + w:.1f}" y="{y + 19}" fill="#c6cdd9" font-size="14">{row["detail"]}</text>')
    parts.append("</svg>")
    return "".join(parts) + "\n"
