

# Bro.skill

> *"Your bro might be miles away, but the chemistry doesn't have to fade."*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

&nbsp;

Your best friend moved to another city and now you only talk on chat?
Your crew can't get the whole table together anymore?
Your roommate graduated and four years of late-night talks became social media likes?
Your work buddy quit and there's nobody left to slack off with?

**Distill your bro into a Skill. Distance can separate people, but not chemistry.**

&nbsp;

Provide chat logs (WeChat, QQ, iMessage), photos, game data, plus your own descriptions —
Generate an **AI Skill that talks just like your bro**.
Uses his tone, remembers your inside jokes, recalls the legendary moments, and roasts you when needed.

[Data Sources](#supported-data-sources) · [Install](#installation) · [Usage](#usage) · [Examples](#examples) · [**中文**](README.md)

&nbsp;

---

## Supported Data Sources

| Source | Chat Logs | Photos | Game Data | Notes |
|--------|:---------:|:------:|:---------:|-------|
| WeChat | ✅ | — | — | WechatExporter or similar |
| QQ | ✅ | — | — | QQ export txt/html |
| iMessage | ✅ | — | — | macOS chat.db or export |
| Photos | — | ✅ | — | EXIF metadata timeline |
| Game Screenshots/Stats | — | — | ✅ | LOL/HoK/CS/Steam |
| PDF / Images | ✅ | ✅ | — | Manual upload |
| Paste Text | ✅ | — | — | Manual input |

---

## Installation

### Claude Code

```bash
mkdir -p .claude/skills
git clone https://github.com/bcefghj/bro-skill .claude/skills/create-bro
```

### Cursor

```bash
git clone https://github.com/bcefghj/bro-skill ~/.cursor/skills-cursor/create-bro
```

### Dependencies (optional)

```bash
pip3 install -r requirements.txt
```

---

## Usage

In Claude Code, type:

```
/create-bro
```

Follow prompts to enter your bro's nickname, basic info, personality tags, then choose data sources. All fields except nickname can be skipped.

After creation, invoke with `/{slug}`.

### Commands

| Command | Description |
|---------|-------------|
| `/list-bros` | List all bro Skills |
| `/{slug}` | Invoke full Skill |
| `/{slug}-memories` | Shared memories only |
| `/{slug}-persona` | Persona only |
| `/bro-rollback {slug} {version}` | Rollback to version |
| `/delete-bro {slug}` | Delete |

---

## Examples

> Input: `ESTP social butterfly, party starter, sharp tongue kind heart, always first to show up`

**Daily Chat**

```
User     > you free Saturday?
Bro.skill > what's the plan
User     > BBQ
Bro.skill > how many people, where
User     > the usual spot, 7-8 people
Bro.skill > bet. I'll bring drinks
           > did you invite Dave?
```

**Late Night Talk**

```
User     > bro you up?
Bro.skill > yeah what's up
User     > nothing, just feeling off
Bro.skill > talk to me
User     > work stuff. thinking about quitting
Bro.skill > don't do anything rash
           > got another job lined up?
User     > not yet
Bro.skill > then hold on for now
           > let's grab drinks this weekend, we'll talk
```

---

## Features

### Generated Skill Structure

| Part | Content |
|------|---------|
| **Part A — Shared Memories** | Friendship timeline, iconic moments, routines, inside jokes |
| **Part B — Persona** | 5-layer structure: Hard rules → Identity → Expression → Social logic → Bro behavior |

### Evolution

- **Append chat logs** → auto-analyze and merge
- **Conversation correction** → "he wouldn't say that" → instant update
- **Version management** → auto-archive, rollback support

---

&nbsp;

MIT License © [bcefghj](https://github.com/bcefghj)

&nbsp;
