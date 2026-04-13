# Agent Workflow

## Goal

Use this repository as a reusable micro-learning engine for German study during fragmented time slots. The same pattern can later power other languages or even non-language skills.

## Standard Runbook

1. Initialize the active plan once:
   `python3 scripts/init_plan.py`
2. Schedule three daily runs:
   - morning
   - noon
   - evening
3. On each run:
   - execute `python3 scripts/build_daily_prompt.py`
   - read `daily/prompt.md`
   - generate the actual lesson content from that prompt
   - deliver the lesson through any available communication channel
4. When the learner replies:
   - continue the conversation in the same tone
   - correct mistakes
   - preserve the current day's grammar and review goals

## Delivery Guidance

- Prefer the channel the user already checks frequently.
- If email or messaging connectors exist, send the generated lesson directly.
- If no connector exists, return the lesson in chat so another automation layer can forward it.
- Keep outputs mobile friendly and avoid heavy tables.

## Resetting the Plan

Re-run:

`python3 scripts/init_plan.py --force`

Use `--start-date YYYY-MM-DD` to re-anchor the full curriculum to a different day.
