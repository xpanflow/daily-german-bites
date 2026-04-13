#!/usr/bin/env python3
from __future__ import annotations

import csv
import json
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE_PLAN = ROOT / "data" / "one-year-plan.csv"
ACTIVE_PLAN = ROOT / "data" / "plan.csv"
CONFIG_PATH = ROOT / "data" / "skill-config.json"
PROMPTS_DIR = ROOT / "prompts"
OUTPUT_PROMPT = ROOT / "daily" / "prompt.md"
REQUIRED_COLUMNS = (
    "date",
    "level",
    "theme",
    "grammar",
    "daily_point",
    "exercise_prompt",
)


def parse_iso_date(value: str) -> date:
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError(f"Invalid ISO date: {value}") from exc


def read_plan(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        fieldnames = reader.fieldnames or []
        missing = [column for column in REQUIRED_COLUMNS if column not in fieldnames]
        if missing:
            raise ValueError(
                f"Plan file {path} is missing required columns: {', '.join(missing)}"
            )
        rows = [dict(row) for row in reader]
    if not rows:
        raise ValueError(f"Plan file {path} has no data rows.")
    return fieldnames, rows


def write_plan(path: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def load_config(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        config = json.load(handle)
    if "sessions" not in config or "review_intervals_days" not in config:
        raise ValueError(f"Config file {path} is missing required keys.")
    return config


def detect_session(config: dict, hour: int) -> str:
    for name, meta in config["sessions"].items():
        if meta["start_hour"] <= hour <= meta["end_hour"]:
            return name
    raise ValueError(f"No configured session matches hour {hour}.")


def format_review_block(
    rows_by_date: dict[str, dict[str, str]],
    target_date: date,
    intervals: list[int],
) -> str:
    lines = []
    for days in intervals:
        review_date = target_date - timedelta(days=days)
        row = rows_by_date.get(review_date.isoformat())
        if row:
            lines.append(
                "- {days} day(s) ago ({review_date}): theme={theme}; grammar={grammar}; "
                "daily point={daily_point}".format(
                    days=days,
                    review_date=review_date.isoformat(),
                    theme=row["theme"],
                    grammar=row["grammar"],
                    daily_point=row["daily_point"],
                )
            )
        else:
            lines.append(
                f"- {days} day(s) ago ({review_date.isoformat()}): no lesson exists in the active plan."
            )
    return "\n".join(lines)


def render_template(template: str, replacements: dict[str, str]) -> str:
    rendered = template
    for key, value in replacements.items():
        rendered = rendered.replace("{" + key + "}", value)
    return rendered
