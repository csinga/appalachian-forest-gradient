"""Forest loss along an Appalachian corridor."""

from collections import Counter
from math import hypot, isfinite


def distance(point, a, b):
    x,y = point
    dx,dy = b[0]-a[0], b[1]-a[1]
    length2 = dx*dx + dy*dy
    t = min(1,max(0,((x-a[0])*dx+(y-a[1])*dy)/length2)) if length2 else 0
    return hypot(x-a[0]-t*dx,y-a[1]-t*dy)


def analyze(data):
    line = data["line"]
    if data["crs"]!="EPSG:5070" or len(line)<2 or not all(isfinite(v) for p in line for v in p):
        raise ValueError("Provide a projected corridor in EPSG:5070")
    bands = {1000:Counter(),5000:Counter(),10000:Counter()}
    seen = set()
    for x,y,base,year in data["cells"]:
        if not isfinite(x) or not isfinite(y) or (x,y) in seen:
            raise ValueError("Invalid or duplicate center")
        seen.add((x,y))
        if year is not None and (not base or type(year)!=int or not 2001<=year<=2024):
            raise ValueError("Inconsistent loss year or baseline")
        if not base:
            continue
        d = min(distance((x,y),a,b) for a,b in zip(line,line[1:]))
        limit = next((k for k in bands if d<=k),None)
        if limit:
            bands[limit]["base"] += 1
            if year:
                bands[limit][year] += 1
    area = data["pixel_m"]**2 / 10000
    if data["pixel_m"]<=0:
        raise ValueError("Invalid resolution")
    rows = []
    for k,stats in bands.items():
        total = stats.pop("base",0)
        rows.append(dict(outer_m=k, baseline_ha=round(area*total,3),
                         loss_ha=round(area*sum(stats.values()),3),
                         loss_fraction=round(sum(stats.values())/total,4) if total else None,
                         annual_loss_ha={str(y):round(stats[y]*area,3) for y in range(2001,2025)}))
    return rows

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
