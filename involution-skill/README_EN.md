

# Involution.skill

> *"You don't hustle, someone else will. You don't work overtime, someone else will. But after you burn out, the work remains exactly the same."*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

&nbsp;

Your team started competing over who leaves last? Your weekly report grew from 1 page to 5? Your colleague now writes daily reports with "mind maps + Gantt charts + data dashboards"? The intern is pushing commits at 2am just so the leader sees the green dot?

**Distill involution into a Skill. Fight magic with magic.**

&nbsp;

Provide your involution evidence (overtime records, chat screenshots, weekly reports) or just describe your experience. Generate a **razor-sharp involution analysis + anti-involution survival guide** with data-backed insights and brutally honest advice.

[Data Sources](#supported-data-sources) · [Installation](#installation) · [Usage](#usage) · [Examples](#examples) · [**中文**](README.md)

&nbsp;

---

## Supported Data Sources

| Source | Overtime | Evidence | Output Stats | Notes |
|--------|:-------:|:-------:|:-------:|-------|
| Feishu/DingTalk Attendance | ✅ | ✅ | — | CSV/Excel |
| WeChat Work Group Screenshots | — | ✅ | — | Late-night & weekend msgs |
| Git Commit History | ✅ | ✅ | ✅ | Auto-analyze commit time distribution |
| Weekly/Daily Reports | — | ✅ | ✅ | Word count inflation trends |
| Ride-hailing Screenshots | ✅ | ✅ | — | Late-night rides = overtime proof |
| OKR / KPI Documents | — | ✅ | ✅ | Goal reasonableness analysis |
| PDF / Images | — | ✅ | — | Manual upload |
| Paste / Describe | — | ✅ | — | Manual input |

---

## Installation

### Claude Code

```bash
mkdir -p .claude/skills
git clone https://github.com/bcefghj/involution-skill .claude/skills/create-involution
```

### Cursor

```bash
git clone https://github.com/bcefghj/involution-skill ~/.cursor/skills/create-involution
```

### Dependencies (Optional)

```bash
pip3 install -r requirements.txt
```

---

## Usage

In Claude Code / Cursor, type:

```
/create-involution
```

Follow the prompts to describe your involution scenario, select data sources, and generate your analysis.

### Quick Commands

| Command | Description |
|---------|-------------|
| `/create-involution` | Full involution analysis |
| `/involution-check` | Quick involution index (5 questions) |
| `/involution-excuse` | Anti-involution script generator |
| `/involution-roast` | Savage involution roast |
| `/list-involutions` | List all involution Skills |

---

## Examples

**Involution Analysis:**
```
User              > Analyze my team's involution

Involution.skill  > 🔥 Involution Index: 87/100 (Severe)

                    Key findings:
                    - "15-min lunch" → That's not efficiency, that's a gastritis subscription
                    - Backend overtime = other people's bugs + your features + imaginary requirements
                    - Root cause: Stack ranking + hours-based evaluation = performative overtime

                    💬 Anti-involution quote: "You think you're hustling,
                       but you're actually saving the company on AC bills."
```

---

&nbsp;

MIT License © [bcefghj](https://github.com/bcefghj)
