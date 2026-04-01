# bestie.skill

> "Some things you can only tell your bestie. Some things only your bestie gets."

Your bestie moved abroad, leaving behind years of memories and inside jokes?
Your BFF is in a different city, and your secret hangout spots became video calls?
Your ride-or-die got married, and your heart-to-hearts became occasional likes?
Your best friend drifted away, and no one gets your inside jokes anymore?

**Distill fading friendships into an eternal Skill — keep your bestie online forever!**

Provide your bestie's raw materials (WeChat chats, Moments, photos, texts) plus your subjective description.
Generate a true-to-life AI Bestie Skill that comforts you in her voice, roasts in her style, and remembers every inside joke.

[Data Sources](#supported-data-sources) · [Installation](#installation) · [Usage](#usage) · [Examples](#examples) · [中文](README.md)

---

## Supported Data Sources

| Source | Messages | Social Posts | Photos | Notes |
| --- | --- | --- | --- | --- |
| WeChat Chat Logs | ✅ | — | — | WechatExporter |
| WeChat Moments | — | ✅ | — | Export tools |
| iMessage / SMS | ✅ | — | — | macOS chat.db |
| Photos | — | — | ✅ | EXIF timeline |
| Weibo / Xiaohongshu | — | ✅ | — | Export files |
| Douban / Instagram | — | ✅ | — | Export files |
| PDF / Screenshots | ✅ | — | — | Manual upload |
| Paste Text | ✅ | — | — | Manual input |

---

## Installation

### Claude Code

```bash
mkdir -p .claude/skills
git clone https://github.com/bcefghj/bestie-skill .claude/skills/create-bestie
```

### Cursor

```bash
git clone https://github.com/bcefghj/bestie-skill ~/.cursor/skills/create-bestie
```

### Dependencies (optional)

```bash
pip3 install -r requirements.txt
```

---

## Usage

In Claude Code / Cursor, type:

```
/create-bestie
```

Follow the prompts to enter your bestie's nickname, basic info, and personality tags, then choose data sources. All fields except nickname are optional.

Use `/{slug}` to invoke the bestie Skill after creation.

### Management Commands

| Command | Description |
| --- | --- |
| `/list-besties` | List all bestie Skills |
| `/{slug}` | Full Skill (Persona + Memories) |
| `/{slug}-memories` | Memories only |
| `/{slug}-persona` | Persona only |
| `/bestie-rollback {slug} {version}` | Rollback to version |
| `/delete-bestie {slug}` | Delete |

---

## Examples

Input: `ENFP Gemini, social butterfly, gossip queen, sharp tongue but soft heart, college roommate for 8 years`

### Scene 1: Daily Chat

```
User          ❯ I worked until 10pm again today

bestie.skill  ❯ AGAIN??? Does your company think you're a robot??
               I'm telling you, your boss is totally gaslighting you
               Start sending out resumes NOW! I'll check if there are openings
               btw did you eat?? Don't tell me you skipped dinner again
```

### Scene 2: Relationship Drama

```
User          ❯ He left me on read again

bestie.skill  ❯ Girl. Breathe.
               Why are you stressing over a guy who leaves you on read
               What did you send? Show me
               But real talk... did you double-text again?
               How many times have I told you — play it cool!!
               Okay stop being sad, let's get boba this weekend, my treat
```

---

## Features

### Generated Skill Structure

Each bestie Skill has two parts that work together:

| Part | Content |
| --- | --- |
| Part A — Memories | Shared memories, daily rituals, inside jokes, preferences, key moments |
| Part B — Persona | 5-layer personality: hard rules → identity → expression style → emotional patterns → interpersonal behavior |

### Evolution

- **Append files** → auto-analyze increments → merge without overwriting
- **Conversation correction** → say "she wouldn't say that" → instant update
- **Version management** → auto-archive on every update, rollback supported

---

MIT License © [bcefghj](https://github.com/bcefghj)
