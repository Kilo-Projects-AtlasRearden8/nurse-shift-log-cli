#!/usr/bin/env python3
"""Nurse shift log CLI — local-first shift, hour, and CE credit tracker."""

import argparse
import csv
import json
import os
import sys
from datetime import datetime

DEFAULT_STORAGE = os.path.join(os.path.expanduser("~"), ".nurse_shift_log.json")


def load_log(path):
    if not os.path.exists(path):
        return {"shifts": [], "ce": []}
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def save_log(path, log):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(log, fh, indent=2)


def parse_date(value):
    return datetime.strptime(value, "%Y-%m-%d").date()


def total_shift_hours(log):
    return sum(shift["hours"] for shift in log.get("shifts", []))


def total_ce_credits(log):
    return sum(ce["credits"] for ce in log.get("ce", []))


def ce_gap(log, requirement):
    return max(0.0, float(requirement) - total_ce_credits(log))


def sorted_shifts(log):
    return sorted(log.get("shifts", []), key=lambda shift: shift["date"])


def sorted_ce(log):
    return sorted(log.get("ce", []), key=lambda ce: ce["date"])


def cmd_add_shift(args):
    log = load_log(args.storage)
    day = parse_date(args.date)
    entry = {"date": day.isoformat(), "hours": float(args.hours)}
    log["shifts"].append(entry)
    save_log(args.storage, log)
    print(f"Logged {args.hours} hour(s) on {day.isoformat()}")


def cmd_add_ce(args):
    log = load_log(args.storage)
    day = parse_date(args.date)
    entry = {"date": day.isoformat(), "credits": float(args.credits), "provider": args.provider}
    log["ce"].append(entry)
    save_log(args.storage, log)
    print(f"Logged {args.credits} CE credit(s) on {day.isoformat()} from {args.provider}")


def cmd_list(args):
    log = load_log(args.storage)
    print("Shifts:")
    for shift in sorted_shifts(log):
        print(f"  {shift['date']}  {shift['hours']} h")
    print("CE credits:")
    for credit in sorted_ce(log):
        print(f"  {credit['date']}  {credit['credits']} cr  {credit['provider']}")


def cmd_totals(args):
    log = load_log(args.storage)
    hours = total_shift_hours(log)
    credits = total_ce_credits(log)
    gap = ce_gap(log, args.requirement)
    print(f"Total shift hours: {hours}")
    print(f"Total CE credits: {credits}")
    print(f"CE requirement: {args.requirement}")
    print(f"CE credits still needed: {gap}")


def cmd_export(args):
    log = load_log(args.storage)
    with open(args.output, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["type", "date", "value", "provider"])
        for shift in sorted_shifts(log):
            writer.writerow(["shift", shift["date"], shift["hours"], ""])
        for credit in sorted_ce(log):
            writer.writerow(["ce", credit["date"], credit["credits"], credit["provider"]])
    print(f"Exported to {args.output}")


def build_parser():
    parser = argparse.ArgumentParser(
        prog="nurse-log",
        description="Local-first nurse shift, hour, and CE credit log.",
    )
    parser.add_argument(
        "--storage",
        default=DEFAULT_STORAGE,
        help="Path to the JSON log file",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    add_shift = sub.add_parser("add-shift", help="Log a worked shift")
    add_shift.add_argument("date", help="Shift date (YYYY-MM-DD)")
    add_shift.add_argument("hours", type=float, help="Hours worked")
    add_shift.set_defaults(func=cmd_add_shift)

    add_ce = sub.add_parser("add-ce", help="Log CE credits")
    add_ce.add_argument("date", help="CE date (YYYY-MM-DD)")
    add_ce.add_argument("credits", type=float, help="CE credits earned")
    add_ce.add_argument("provider", help="CE provider or course name")
    add_ce.set_defaults(func=cmd_add_ce)

    list_cmd = sub.add_parser("list", help="List all entries")
    list_cmd.set_defaults(func=cmd_list)

    totals = sub.add_parser("totals", help="Show totals and CE gap")
    totals.add_argument("--requirement", type=float, default=20.0, help="CE credit requirement")
    totals.set_defaults(func=cmd_totals)

    export_cmd = sub.add_parser("export", help="Export entries to CSV")
    export_cmd.add_argument("output", help="Output CSV path")
    export_cmd.set_defaults(func=cmd_export)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    args.func(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
