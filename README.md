# Daily German Bites

An open-source skill repository for fragmented-time German learning. It packages a one-year curriculum CSV, time-of-day prompt templates, deterministic scripts, and agent-facing metadata so any agent, including Codex and OpenClaw, can generate and deliver daily German study sessions under the skill name `daily-german-bites`.

一个开源的碎片化德语学习 skill 仓库。它把年度课程 CSV、按时段切换的 prompt 模板、确定性脚本和 agent 元数据整理在一起，让 Codex、OpenClaw 或其他 agent 都能以 `daily-german-bites` 这个 skill 名自动生成并投递每天的德语学习内容。

## Highlights

- Initialize the full one-year plan from today's date.
- Generate morning, noon, and evening prompts into `daily/prompt.md`.
- Include spaced review automatically based on configurable intervals.
- Keep outputs friendly for email, Telegram, WhatsApp, or plain chat.
- Reuse the same pattern for other languages or even non-language skills.

## Repository Layout

```text
daily-german-bites/
├── SKILL.md
├── agents/openai.yaml
├── data/skill-config.json
├── prompts/
├── scripts/
├── references/
├── daily/
├── one-year-plan.csv
├── README.md
├── CONTRIBUTING.md
└── LICENSE
```

## Quick Start

### 1. Initialize the active plan

```bash
python3 scripts/init_plan.py
```

By default this shifts the first row of `one-year-plan.csv` to today's local date and writes the generated active plan to `data/plan.csv`.

默认会把 `one-year-plan.csv` 的第一天重锚定到“今天”，并把生成后的激活计划写入 `data/plan.csv`。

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

Agent 的标准动作应该是：

1. 读取 `daily/prompt.md`
2. 生成真正的学习内容
3. 通过可用渠道发送给用户

## How It Works

### Source plan vs active plan

- `one-year-plan.csv` is the source curriculum template committed to the repo.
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

Replace the content in `one-year-plan.csv`, then adjust the templates in `prompts/`.

把 `one-year-plan.csv` 改成其他语言的年度计划，再修改 `prompts/` 下的模板，就可以扩展到法语、西班牙语或其他语言。

### Other skills

You can also reuse this repo for other topics such as writing, coding, finance, or public speaking. A simple mapping is:

- `theme` -> topic
- `grammar` -> method or concept
- `daily_point` -> micro-goal
- `exercise_prompt` -> practice brief

也就是说，这个结构并不只适合语言学习，也适合任何“碎片时间练习一项技能”的场景。

## Validation

```bash
python3 scripts/init_plan.py --force
python3 scripts/build_daily_prompt.py --session morning
python3 /Users/xiaopan/.codex/skills/.system/skill-creator/scripts/quick_validate.py .
```

## License

MIT. See `LICENSE`.
