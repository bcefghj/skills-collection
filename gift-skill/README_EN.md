# Gift.skill

> "I don't know what to get" — that phrase is now history.

Don't know what to get your girlfriend for her birthday?
No idea what to buy for Mother's Day?
Your boss just got promoted — should you get something?
Friend's getting married — want to give more than just cash?

**Let AI handle your gifting anxiety.** Provide the recipient's relationship, occasion, budget, and personality traits (or import chat logs and social media for preference analysis) → get personalized gift recommendations → know what they want, what to avoid, and how to make it special.

[Installation](#installation) · [Usage](#usage) · [Examples](#examples)

---

## Installation

### Cursor

```bash
mkdir -p .cursor/skills
git clone https://github.com/bcefghj/gift-skill .cursor/skills/create-gift
```

### Claude Code

```bash
mkdir -p .claude/skills
git clone https://github.com/bcefghj/gift-skill .claude/skills/create-gift
```

### Dependencies (optional)

```bash
pip3 install -r requirements.txt
```

---

## Usage

In Cursor Agent or Claude Code, type:

```
/create-gift
```

Follow the prompts to provide:
1. Recipient nickname
2. Your relationship
3. Occasion
4. Budget range
5. Recipient traits (optional)

### Commands

| Command | Description |
|---------|-------------|
| `/list-gifts` | List all gift plans |
| `/{slug}` | View full plan |
| `/gift-rollback {slug} {version}` | Rollback to previous version |
| `/delete-gift {slug}` | Delete plan |

---

## Examples

### Girlfriend's Birthday

Input: `Girlfriend, 25, loves photography, has a cat, Virgo, budget $70`

```
🎁 Gift Plan for Girlfriend's Birthday:

━━━ Top Picks ━━━

1. Fuji Instax Mini 12 — $65 — ★★★★★
   She loves photos — capture moments together instantly

2. Cat-themed Jewelry Box — $45 — ★★★★☆
   Perfect for a cat lover, elegant and thoughtful

3. Aesthetic Journal Set — $25 — ★★★★☆
   Virgo-approved organization with cute stickers

━━━ Special Options ━━━

🎨 Creative: Custom cat illustration + couple photo frame — $40
✋ DIY: Handwritten letter + homemade cat treat gift bag — $10
```

### Last-Minute Emergency

Input: `Oh no, anniversary is tomorrow, forgot to buy a gift`

```
🚨 Emergency Gift Plan:

1. Flower delivery (order now, arrives tomorrow) — $30-60
2. Surprise cake (3-hour advance order) — $40-80
3. Digital gift card (instant delivery) — varies

💡 Save-the-day script:
"I actually had the gift ready ages ago, but I wanted to surprise you,
so I pretended to forget... Surprise!"
```

---

## Features

- **Smart Recommendation Engine**: Built-in knowledge base covering 8 relationship types × 10 occasions
- **Auto Taboo Avoidance**: Filters culturally inappropriate options
- **Budget Optimization**: Maximize thoughtfulness within budget
- **Preference Analysis**: Extract preferences from chat logs, social media, shopping history
- **Plan Adjustment**: Real-time updates based on feedback
- **Version Management**: Auto-archive with rollback support

---

MIT License © [bcefghj](https://github.com/bcefghj)
