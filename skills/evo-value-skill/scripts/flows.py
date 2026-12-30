"""Present value or implied rate for dated nonnegative per-share proceeds, ACT/365."""
import argparse
import csv
from datetime import date
from decimal import Decimal
from pathlib import Path

from history import number


def read_flows(path, as_of):
    flows = []
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ["date", "per_share", "basis"]:
            raise ValueError("Expected columns: date,per_share,basis")
        for row in reader:
            if None in row or not all(v and v.strip() for v in row.values()):
                raise ValueError(f"Missing field or extra column at line {reader.line_num}")
            days = (date.fromisoformat(row["date"]) - as_of).days
            payment = number(row["per_share"])
            if days <= 0 or payment < 0:
                raise ValueError("Only future, nonnegative cash receipts are supported")
            flows.append((Decimal(days) / 365, payment))
    if not any(amount for _, amount in flows):
        raise ValueError("At least one positive cash receipt required")
    return flows


def present_value(flows, rate):
    if rate <= -1:
        raise ValueError("Rate must be greater than -1")
    return sum(amount / (1 + rate) ** years for years, amount in flows)


def implied_rate(flows, price):
    if price <= 0:
        raise ValueError("Quote must be positive")
    lo, hi = Decimal("-0.9999"), Decimal("100")
    if not present_value(flows, hi) <= price <= present_value(flows, lo):
        raise ValueError("No rate in the supported interval [-99.99%, 10000%]")
    for _ in range(96):
        mid = (lo + hi) / 2
        if present_value(flows, mid) > price:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--as-of", type=date.fromisoformat, required=True)
    method = parser.add_mutually_exclusive_group(required=True)
    method.add_argument("--rate", type=number, help="Annual effective rate, e.g. 0.08")
    method.add_argument("--price", type=number, help="Current share price")
    args = parser.parse_args()
    flows = read_flows(args.csv, args.as_of)
    if args.rate is not None:
        print(f"PV per share = {present_value(flows, args.rate):.6f}")
    else:
        print(f"Implied annual rate = {implied_rate(flows, args.price):.6%}")


if __name__ == "__main__":
    main()
