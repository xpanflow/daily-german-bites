#!/usr/bin/env python3
from __future__ import annotations

import argparse
import sys
from datetime import date, timedelta
from pathlib import Path

from plan_utils import ACTIVE_PLAN, SOURCE_PLAN, parse_iso_date, read_plan, write_plan


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Initialize the active study plan by anchoring the source CSV to a new start date."
    )
    parser.add_argument(
        "--source",
        default=str(SOURCE_PLAN),
        help="Source curriculum CSV. Default: data/one-year-plan.csv",
    )
    parser.add_argument(
        "--output",
        default=str(ACTIVE_PLAN),
        help="Generated active plan CSV. Default: data/plan.csv",
    )
    parser.add_argument(
        "--start-date",
        default=date.today().isoformat(),
        help="Anchor date in YYYY-MM-DD. Default: today in local time.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite the generated active plan if it already exists.",
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    source = Path(args.source).resolve()
    output = Path(args.output).resolve()
    start_date = parse_iso_date(args.start_date)

    if not source.exists():
        print(f"Source plan not found: {source}", file=sys.stderr)
        return 1
    if output.exists() and not args.force:
        print(
            f"Active plan already exists: {output}. Re-run with --force to overwrite it.",
            file=sys.stderr,
        )
        return 1

    fieldnames, rows = read_plan(source)
    template_start = parse_iso_date(rows[0]["date"])

    initialized_rows = []
    for row in rows:
        row_date = parse_iso_date(row["date"])
        offset = row_date - template_start
        shifted = dict(row)
        shifted["date"] = (start_date + timedelta(days=offset.days)).isoformat()
        initialized_rows.append(shifted)

    write_plan(output, fieldnames, initialized_rows)
    last_date = initialized_rows[-1]["date"]
    print(
        f"Initialized {len(initialized_rows)} study days from {initialized_rows[0]['date']} "
        f"to {last_date} at {output}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
