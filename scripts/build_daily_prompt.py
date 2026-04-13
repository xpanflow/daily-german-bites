#!/usr/bin/env python3
from __future__ import annotations

import argparse
import sys
from datetime import date, datetime
from pathlib import Path

from plan_utils import (
    ACTIVE_PLAN,
    CONFIG_PATH,
    OUTPUT_PROMPT,
    PROMPTS_DIR,
    detect_session,
    format_review_block,
    load_config,
    parse_iso_date,
    read_plan,
    render_template,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Build daily/prompt.md from the active study plan and the current session template."
    )
    parser.add_argument(
        "--date",
        default=date.today().isoformat(),
        help="Target date in YYYY-MM-DD. Default: today in local time.",
    )
    parser.add_argument(
        "--session",
        choices=("morning", "noon", "evening"),
        help="Override the automatically detected session.",
    )
    parser.add_argument(
        "--time",
        help="Optional local clock in HH:MM for session detection. Ignored when --session is set.",
    )
    parser.add_argument(
        "--plan",
        default=str(ACTIVE_PLAN),
        help="Active plan CSV. Default: data/plan.csv",
    )
    parser.add_argument(
        "--config",
        default=str(CONFIG_PATH),
        help="Skill config JSON. Default: data/skill-config.json",
    )
    parser.add_argument(
        "--prompts-dir",
        default=str(PROMPTS_DIR),
        help="Directory containing session templates.",
    )
    parser.add_argument(
        "--output",
        default=str(OUTPUT_PROMPT),
        help="Output Markdown file. Default: daily/prompt.md",
    )
    return parser


def parse_hour(raw_time: str | None) -> int:
    if not raw_time:
        return datetime.now().hour
    try:
        parsed = datetime.strptime(raw_time, "%H:%M")
    except ValueError as exc:
        raise ValueError("Time must use HH:MM in 24-hour format.") from exc
    return parsed.hour


def main() -> int:
    args = build_parser().parse_args()
    target_date = parse_iso_date(args.date)
    plan_path = Path(args.plan).resolve()
    config_path = Path(args.config).resolve()
    prompts_dir = Path(args.prompts_dir).resolve()
    output_path = Path(args.output).resolve()

    if not plan_path.exists():
        print(
            f"Active plan not found: {plan_path}. Run scripts/init_plan.py first.",
            file=sys.stderr,
        )
        return 1
    if not config_path.exists():
        print(f"Config file not found: {config_path}", file=sys.stderr)
        return 1

    config = load_config(config_path)
    session = args.session or detect_session(config, parse_hour(args.time))
    session_meta = config["sessions"][session]

    fieldnames, rows = read_plan(plan_path)
    del fieldnames
    rows_by_date = {row["date"]: row for row in rows}
    row = rows_by_date.get(target_date.isoformat())
    if not row:
        print(
            f"No lesson exists in {plan_path} for {target_date.isoformat()}",
            file=sys.stderr,
        )
        return 1

    template_path = prompts_dir / f"{session}.md"
    if not template_path.exists():
        print(f"Prompt template not found: {template_path}", file=sys.stderr)
        return 1

    template = template_path.read_text(encoding="utf-8")
    intervals = config["review_intervals_days"]
    replacements = {
        "date": target_date.isoformat(),
        "session_name": session_meta["label"],
        "duration_minutes": str(session_meta["duration_minutes"]),
        "level": row["level"],
        "theme": row["theme"],
        "grammar": row["grammar"],
        "daily_point": row["daily_point"],
        "exercise_prompt": row["exercise_prompt"],
        "review_intervals": ", ".join(f"{days}d" for days in intervals),
        "review_block": format_review_block(rows_by_date, target_date, intervals),
        "delivery_targets": ", ".join(config.get("delivery_targets", ["chat"])),
    }
    rendered = render_template(template, replacements).rstrip() + "\n"

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(rendered, encoding="utf-8")
    print(f"Generated {output_path} using the {session} template for {target_date.isoformat()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
