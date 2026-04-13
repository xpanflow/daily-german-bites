# Contributing

### Add a new curriculum

1. Edit `data/one-year-plan.csv`.
2. Keep the required columns unchanged unless you also update the scripts and templates.
3. Re-run:
   `python3 scripts/init_plan.py --force`

### Add a new teaching style

1. Edit one or more files in `prompts/`.
2. Keep the placeholders used by `scripts/build_daily_prompt.py`.
3. Test with:
   `python3 scripts/build_daily_prompt.py --session morning`

### Adapt this repo to another language or skill

1. Replace the curriculum topics.
2. Update `data/skill-config.json` for time windows and review intervals.
3. Rewrite the prompt templates so the generated lessons fit the new subject.
4. Update `README.md` and `SKILL.md` so other agents understand the new workflow.
