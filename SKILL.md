---
name: daily-german-bites
description: Daily German micro-learning skill for fragmented time slots. Use when an agent needs to initialize a dated study plan from `data/one-year-plan.csv`, generate morning/noon/evening learning prompts into `daily/prompt.md`, produce German lessons with spaced review, or adapt the same workflow to another language or skill for chat- or email-based delivery.
---

# Daily German Bites

## Overview

Use this skill to run a reusable German learning workflow backed by a curriculum CSV, session-specific prompt templates, and deterministic local scripts. It is designed for Codex, OpenClaw, or any agent that can read files and run Python scripts.

## Quick Start

1. Initialize the active plan if `data/plan.csv` does not exist:

   ```bash
   python3 scripts/init_plan.py
   ```

2. Build the current session prompt:

   ```bash
   python3 scripts/build_daily_prompt.py
   ```

3. Read `daily/prompt.md`, generate the actual lesson, then deliver it through any available channel.

## Workflow

### Initialize Or Reset The Plan

- Use `scripts/init_plan.py` to shift the source curriculum so the first lesson starts on today's date by default.
- Use `--start-date YYYY-MM-DD` to anchor the plan to another day.
- Use `--force` when regenerating `data/plan.csv`.

### Generate The Right Session Prompt

- Use `scripts/build_daily_prompt.py` for the normal flow.
- Let the script auto-detect the session from local time, or pass `--session morning|noon|evening`.
- The script writes the resolved prompt to `daily/prompt.md`.
- The config for session length, review intervals, and delivery targets lives in `data/skill-config.json`.

### Produce And Deliver The Lesson

- Read `daily/prompt.md` and generate the study content from it.
- Prefer mobile-friendly formatting.
- If email, Telegram, WhatsApp, or similar delivery tools are available, send the generated lesson there.
- If no delivery tool is available, return the lesson directly in chat.

## Resource Map

- `data/one-year-plan.csv`: source curriculum template committed to the repository.
- `data/skill-config.json`: session durations, review intervals, and delivery hints.
- `data/plan.csv`: generated active plan. Create it with `scripts/init_plan.py`; do not treat it as the source of truth.
- `prompts/`: morning, noon, and evening prompt templates.
- `scripts/`: deterministic helpers for plan initialization and prompt generation.
- `references/plan-schema.md`: CSV schema and adaptation notes.
- `references/agent-workflow.md`: operational runbook for scheduled agents.

## Extend The Skill

- To support another language, replace the curriculum rows in `data/one-year-plan.csv` and adjust the templates in `prompts/`.
- To support another skill, keep the CSV structure but reinterpret `theme`, `grammar`, `daily_point`, and `exercise_prompt` as topic, method, micro-goal, and practice brief.
- When changing the data model, update both the scripts and the prompt templates together.

## Validation

Run these commands after changes:

```bash
python3 scripts/init_plan.py --force
python3 scripts/build_daily_prompt.py --session morning
python3 /Users/xiaopan/.codex/skills/.system/skill-creator/scripts/quick_validate.py .
```
