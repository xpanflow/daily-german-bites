# Daily German Bites

[![Status](https://img.shields.io/badge/status-initial%20release-blue.svg)](https://github.com/xpanflow/daily-german-bites)
[![Issues Welcome](https://img.shields.io/badge/issues-welcome-orange.svg)](https://github.com/xpanflow/daily-german-bites/issues)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](./LICENSE)

[English Version](./README.md)

一个碎片化德语学习 skill。它把年度课程 CSV、按时段切换的 prompt 模板、脚本和 agent 元数据整理在一起，让 Codex、OpenClaw 或其他 agent 都能以 `daily-german-bites` 这个 skill 名自动生成并投递每天的德语学习内容。

## 亮点

- 从今天开始初始化完整的一年学习计划
- 按早上、中午、晚上生成 `daily/prompt.md`
- 自动加入可配置的间隔复习
- 输出适合邮箱、Telegram、WhatsApp 或普通聊天窗口
- 同一套结构也可以扩展到其他语言，甚至其他技能

## 仓库结构

```text
daily-german-bites/
├── SKILL.md
├── agents/openai.yaml
├── data/skill-config.json
├── data/one-year-plan.csv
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

## 快速开始

### 1. 初始化激活计划

```bash
python3 scripts/init_plan.py
```

默认会把 `data/one-year-plan.csv` 的第一天重锚定到“今天”，并把生成后的激活计划写入 `data/plan.csv`。

### 2. 生成当前时段的 prompt

```bash
python3 scripts/build_daily_prompt.py
```

这个命令会把解析后的 prompt 写入 `daily/prompt.md`，并按时间自动选择模板：

- `morning`：11:00 之前
- `noon`：11:00 到 14:59
- `evening`：15:00 之后

也可以手动指定时段：

```bash
python3 scripts/build_daily_prompt.py --session morning
python3 scripts/build_daily_prompt.py --session noon
python3 scripts/build_daily_prompt.py --session evening
```

### 3. 让 agent 生成实际学习内容

agent 的标准动作应该是：

1. 读取 `daily/prompt.md`
2. 生成真正的学习内容
3. 通过可用渠道发送给用户

## 工作原理

### 源计划和激活计划

- `data/one-year-plan.csv` 是提交到仓库里的课程模板
- `data/plan.csv` 是根据学习者真实开始日期生成的激活计划

### 分时段 prompt

- `prompts/morning.md`：快速激活，约 15 分钟
- `prompts/noon.md`：强化练习，约 15 分钟
- `prompts/evening.md`：复习加输出，约 30 分钟

### 间隔复习

复习间隔在 `data/skill-config.json` 中配置，默认是：

- 1 天
- 2 天
- 7 天
- 30 天

## 配合自动化使用

对于定时运行的 agent，推荐流程是：

1. 初始化时先执行一次 `python3 scripts/init_plan.py`
2. 每天设置三次定时任务
3. 执行 `python3 scripts/build_daily_prompt.py`
4. 读取 `daily/prompt.md`
5. 生成适合消息发送的学习内容
6. 如果可用，通过邮箱、Telegram、WhatsApp 或其他连接器发送出去

## 如何扩展

### 扩展到其他语言

把 `data/one-year-plan.csv` 改成其他语言的年度计划，再修改 `prompts/` 下的模板，就可以扩展到法语、西班牙语或其他语言。

### 扩展到其他技能

这套结构也可以复用到写作、编程、金融、演讲等主题。一个简单映射方式是：

- `theme` -> 学习主题
- `grammar` -> 方法、框架或核心概念
- `daily_point` -> 当天的微目标
- `exercise_prompt` -> 练习要求

也就是说，这个结构并不只适合语言学习，也适合任何“碎片时间练习一项技能”的场景。

## 验证

```bash
python3 scripts/init_plan.py --force
python3 scripts/build_daily_prompt.py --session morning
python3 /Users/xiaopan/.codex/skills/.system/skill-creator/scripts/quick_validate.py .
```

## 许可证

MIT，详见 `LICENSE`。
