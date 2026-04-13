# Daily German Bites

[![Status](https://img.shields.io/badge/status-initial%20release-blue.svg)](https://github.com/xpanflow/daily-german-bites)
[![Issues Welcome](https://img.shields.io/badge/issues-welcome-orange.svg)](https://github.com/xpanflow/daily-german-bites/issues)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](./LICENSE)

[中文说明 / Chinese Version](./README-cn.md)

A agent SKILL for fragmented-time German learning. It packages a one-year curriculum CSV, time-of-day prompt templates, deterministic scripts, and agent-facing metadata so any agent, including Codex and OpenClaw, can generate and deliver daily German study sessions under the skill name `daily-german-bites`.

## Highlights

- Initialize the full one-year plan from today's date.
- Generate morning, noon, and evening prompts.
- Include spaced review automatically based on configurable intervals.
- Keep outputs friendly for email, Telegram, WhatsApp, or plain chat.
- Reuse the same pattern for other languages or even non-language skills.

## Repository Layout

```text
daily-german-bites/
├── SKILL.md
├── agents/openai.yaml
├── data/one-year-plan.csv
├── data/skill-config.json
├── prompts/
├── scripts/
├── references/
├── daily/
├── README.md
├── README-cn.md
├── CONTRIBUTING.md
├── CONTRIBUTING-cn.md
└── LICENSE
```

## Quick Start

### 1. Initialize the active plan

```bash
python3 scripts/init_plan.py
```

By default this shifts the first row of `data/one-year-plan.csv` to today's local date and writes the generated active plan to `data/plan.csv`.

### 2. Build the current session prompt

```bash
python3 scripts/build_daily_prompt.py
```

This writes the resolved prompt to `daily/prompt.md`, using:

- `morning` before 11:00
- `noon` from 11:00 to 14:59
- `evening` from 15:00 onward

You can also override the session:

```bash
python3 scripts/build_daily_prompt.py --session morning
python3 scripts/build_daily_prompt.py --session noon
python3 scripts/build_daily_prompt.py --session evening
```

### 3. Let an agent generate the lesson

An agent should:

1. Read `daily/prompt.md`
2. Generate the actual learning content
3. Deliver it through any available channel

## How It Works

### Source plan vs active plan

- `data/one-year-plan.csv` is the source curriculum template committed to the repo.
- `data/plan.csv` is a generated file anchored to the learner's real start date.

### Session prompts

- `prompts/morning.md`: quick activation, around 15 minutes
- `prompts/noon.md`: focused drills, around 15 minutes
- `prompts/evening.md`: review + production, around 30 minutes

### Spaced review

Review intervals are defined in `data/skill-config.json`. The default setup uses:

- 1 day
- 2 days
- 7 days
- 30 days

## Use With Automations

For a scheduled agent, the recommended flow is:

1. Run `python3 scripts/init_plan.py` once during setup
2. Schedule three runs every day
3. Run `python3 scripts/build_daily_prompt.py`
4. Read `daily/prompt.md`
5. Generate a message-friendly lesson
6. Send it via email, Telegram, WhatsApp, or another connector if available

## Extend This Skill

### Other languages

Replace the content in `data/one-year-plan.csv`, then adjust the templates in `prompts/`.

### Other skills

You can also reuse this repo for other topics such as writing, coding, finance, or public speaking. A simple mapping is:

- `theme` -> topic
- `grammar` -> method or concept
- `daily_point` -> micro-goal
- `exercise_prompt` -> practice brief

## Validation

```bash
python3 scripts/init_plan.py --force
python3 scripts/build_daily_prompt.py --session morning
python3 /Users/xiaopan/.codex/skills/.system/skill-creator/scripts/quick_validate.py .
```

## License

MIT. See `LICENSE`.
