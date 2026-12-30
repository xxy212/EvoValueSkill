"""Check an annual series and draw offline charts using the Python standard library."""
import argparse
import csv
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from html import escape
from pathlib import Path


def number(value):
    try:
        n = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError(f"Invalid decimal: {value!r}") from exc
    if not n.is_finite():
        raise ValueError(f"Not a finite number: {value!r}")
    return n


def read_series(path):
    groups = defaultdict(dict)
    units = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ["series", "year", "value", "unit", "source"]:
            raise ValueError("Expected columns: series,year,value,unit,source")
        for row in reader:
            if None in row or not all(v and v.strip() for v in row.values()):
                raise ValueError(f"Missing field or extra column at line {reader.line_num}")
            name, year, amount, unit, source = (v.strip() for v in row.values())
            year = int(year)
            if not 1000 <= year <= 9999:
                raise ValueError(f"Invalid fiscal year: {year}")
            if year in groups[name]:
                raise ValueError(f"Duplicate: {name} {year}")
            if unit != units.setdefault(name, unit):
                raise ValueError(f"Mixed units: {name}")
            groups[name][year] = (number(amount), source)
    if not groups:
        raise ValueError("No observations")
    return groups, units


def chart(name, unit, records, years, missing):
    low = min(Decimal(0), *(v for v, _ in records.values()))
    high = max(Decimal(0), *(v for v, _ in records.values()))
    scale = Decimal(124) / (high - low or 1)
    zero = 30 + high * scale
    out = [f"<section><h2>{escape(name)} · {escape(unit)}</h2>",
           f'<svg role="img" aria-label="{escape(name)}" width="{76*len(years)}" height="190">',
           f'<path stroke="#637d78" d="M0 {zero}h{76*len(years)}"/>']
    rows = []
    for i, year in enumerate(years):
        x = 38 + i * 76
        out.append(f'<text x="{x}" y="185">{year}</text>')
        if year not in records:
            out.append(f'<text x="{x}" y="86" fill="#974413">缺</text>')
            continue
        amount, source = records[year]
        y = zero - amount * scale
        label = y - 6 if amount >= 0 else y + 15
        color = "#116755" if amount >= 0 else "#b46636"
        out.append(f'<rect x="{x-18}" y="{min(y,zero)}" width="36" height="{abs(y-zero)}" fill="{color}"/>')
        out.append(f'<text x="{x}" y="{label}">{float(amount):.5g}</text>')
        rows.append(f"<tr><td>{year}</td><td>{amount}</td><td>{escape(source)}</td></tr>")
    gap = "、".join(map(str, missing)) or "无"
    return "".join(out) + f"</svg><p>缺年　{gap}</p><details><summary>原数与出处</summary><table>" + "".join(rows) + "</table></details></section>"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--end", type=int, required=True, help="Latest published full fiscal year")
    parser.add_argument("--expect", action="append", default=[], help="Required series name, repeatable")
    parser.add_argument("--html", type=Path)
    args = parser.parse_args()
    groups, units = read_series(args.csv)
    output = ['<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
              '<title>年度观察</title><style>body{background:#f6f5ef;color:#153a35;font:16px system-ui;margin:auto;max-width:950px;padding:18px}section{padding:20px;margin:20px 0;background:white;overflow:auto}text{text-anchor:middle;font:12px system-ui}td{padding:6px;overflow-wrap:anywhere}</style>',
              '<h1>年度观察</h1><p>各图刻度独立。缺年悬空，图签为近似数值。展开查看底表。</p>']
    gaps = False
    for name in sorted(set(args.expect) | set(groups)):
        records = groups.get(name)
        if not records:
            print(f"{name}: no data")
            output.append(f"<p>{escape(name)} · 整条序列缺失</p>")
            gaps = True
            continue
        if max(records) > args.end or not 1000 <= args.end <= 9999:
            raise ValueError(f"Check cutoff for {name}, last observation {max(records)}")
        years = range(min(min(records), args.end - 9), args.end + 1)
        missing = [year for year in years if year not in records]
        print(f"{name}: {len(records)} observations, {years.start}-{args.end}, missing={missing}")
        gaps |= bool(missing)
        if args.html:
            output.append(chart(name, units[name], records, years, missing))
    if args.html:
        with args.html.open("x", encoding="utf-8") as stream:
            stream.write("\n".join(output) + "</html>")
    return 2 if gaps else 0


if __name__ == "__main__":
    raise SystemExit(main())
