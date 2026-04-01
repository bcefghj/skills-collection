

# Date.skill

> *"Not teaching you tricks — helping you understand them."*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

&nbsp;

They liked your post, but should you DM them?&emsp;
Three days of great texting, then silence — busy or not interested?&emsp;
First date: where to go, what to talk about, when to make a move?&emsp;
Two months of flirting — is it time to DTR?&emsp;

**Distill your crush into a Skill. Let AI help you understand them, practice conversations, and plan strategy.**

&nbsp;

Provide chat logs (WeChat, iMessage, SMS), photos, social media, plus your own descriptions&emsp;
Generate an **AI that talks like them + a dating coach**&emsp;
Simulate mode for practice, Coach mode for advice, Strategy mode for planning

[Features](#features) · [Installation](#installation) · [Usage](#usage) · [Examples](#examples) · [中文](README.md)

&nbsp;

---

## Two Modes

### 🎭 Simulate Mode (default)

AI role-plays as your date, responding with their tone, habits, and personality.

### 🧠 Coach Mode (type `/coach`)

AI acts as your dating coach — analyzes their messages, suggests replies, and plans strategy.

---

## Features

### Generated Skill Structure

Each Date Skill has three parts:

| Part | Content |
|------|---------|
| **Part A — Dating Memories** | How-you-met timeline, chat rhythm, shared topics, emotional milestones |
| **Part B — Persona** | 5-layer personality: hard rules → identity → expression style → emotional logic → relationship behavior |
| **Part C — Strategy** | Conversation tips, date plans, escalation strategy, red flag guide, stage goals |

### Supported Tags

**Personality**: Reserved · Chatty · Slow-warm · Introverted · Extroverted · Artsy · Rational · Emotional · Sarcastic · Gentle · Independent · Clingy · Tsundere …

**Chat Style**: Instant replier · Slow replier · Voice message fan · Emoji master · Text-only · Brief responder …

**Date Preferences**: Foodie · Movie buff · Outdoor type · Homebody · Coffee lover · Bar hopper · Museum nerd …

**Romance Style**: Proactive · Passive · Push-pull expert · Direct · Hint-dropper · Tester · High security-need · Freedom-first …

### Evolution

- **Append chat logs** → auto-analyze incremental content → merge and update strategy
- **Conversation correction** → "They wouldn't say that" → instant Correction layer update
- **Stage progression** → relationship stage changes auto-update strategy
- **Version control** → auto-archive on every update, rollback supported

---

## Installation

### Claude Code

```bash
mkdir -p .claude/skills
git clone https://github.com/bcefghj/date-skill .claude/skills/create-date
```

### Dependencies (optional)

```bash
pip3 install -r requirements.txt
```

---

## Usage

```
/create-date
```

Follow the prompts. Use `/{slug}` for simulate mode, `/coach` for coach mode.

| Command | Description |
|---------|-------------|
| `/list-dates` | List all Date Skills |
| `/{slug}` | Full Skill (simulate mode) |
| `/coach` | Switch to coach mode |
| `/{slug}-memories` | Memories only |
| `/{slug}-persona` | Persona only |
| `/{slug}-strategy` | Strategy only |
| `/date-rollback {slug} {version}` | Rollback |
| `/delete-date {slug}` | Delete |

---

## Examples

> Input: `female, 24, Xiaohongshu blogger, met on dating app, chatting 3 days, ENFP Libra, loves photography, uses lots of emoji, sometimes aloof`

### Simulate Mode — Casual Chat

```
You          > whatcha doing?

date.skill   > just finished a photoshoot, so tired 😮‍💨
              > wbu
You          > thinking about you (testing)
date.skill   > huh?? 😳
              > smooth talker
              > (but doesn't deny it)
```

### Coach Mode — Message Analysis

```
You    > /coach
You    > she sent "oh okay" — what does that mean?

Coach  > 📊 Message Analysis:
       > "oh okay" in this context likely means:
       > 1. Mild disappointment (70%) — she expected a different answer
       > 2. Surface acceptance (20%) — says fine but isn't happy
       > 3. Genuinely indifferent (10%)
       >
       > 💡 Recommended replies:
       > ⭐⭐⭐ "feel like something's off? did I say something wrong? 😯"
       > ⭐⭐  "how about a different plan? I actually have a better idea"
       > ⭐    "cool~ let's go with that then"
```

---

&nbsp;

MIT License © [bcefghj](https://github.com/bcefghj)

&nbsp;
