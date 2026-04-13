# Plan Schema And Extension Guide

## CSV Columns

The default curriculum lives in `data/one-year-plan.csv`. The generated active plan lives in `data/plan.csv`.

Required columns:

| Column | Meaning |
| --- | --- |
| `date` | Template date used only to preserve ordering before initialization |
| `level` | Difficulty or stage, such as `B1` or `B2` |
| `theme` | Topic or scenario for the day |
| `grammar` | Grammar, framework, or technique focus |
| `daily_point` | One small target for active production |
| `exercise_prompt` | Short brief for the longer exercise block |

## How To Extend For Another Language

1. Keep the same CSV columns.
2. Replace the rows with a new one-year or multi-week curriculum.
3. Update the prompt templates in `prompts/` so explanations, examples, and tasks fit the target language.
4. Re-run `scripts/init_plan.py --force`.

## How To Extend For Another Skill

This repository can support more than language learning.

Suggested reinterpretation:

| Existing column | Possible meaning in another skill |
| --- | --- |
| `theme` | Topic or project area |
| `grammar` | Core method, pattern, or concept |
| `daily_point` | Micro-goal for the session |
| `exercise_prompt` | Practice brief or output requirement |

For non-language skills:

1. Rewrite the prompt templates to fit the learning style.
2. Adjust `data/skill-config.json` for session lengths and review intervals.
3. Keep the generated outputs short enough for chat-based delivery.
