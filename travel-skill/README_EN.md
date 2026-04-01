# Travel.skill

"The world is big — let AI plan your trip."

Too lazy to research travel guides? Saved 100 articles but read none before departure?

Distill your travel needs into a Skill — let AI plan everything for you.

Input destination, travel style, budget → Get personalized itinerary + travel persona + budget breakdown.
Import travel notes, bookings, map pins for better accuracy.
Not satisfied? Just say "I don't want to go there" — real-time adjustments.

[Data Sources](#supported-data-sources) · [Install](#installation) · [Usage](#usage) · [Examples](#examples) · [Detailed Install Guide](INSTALL.md)

---

## Supported Data Sources

| Source | Type | Notes |
|--------|------|-------|
| Xiaohongshu Notes | ✅ Travel notes | JSON/HTML export |
| Mafengwo Guides | ✅ Travel guides | HTML/TXT export |
| Ctrip Guides | ✅ Travel guides | HTML/PDF export |
| Google Maps Saves | ✅ Map bookmarks | GeoJSON/CSV export |
| Amap Favorites | ✅ Map bookmarks | JSON/CSV export |
| Flight Confirmations | ✅ Bookings | EML/TXT format |
| Hotel Booking Screenshots | ✅ Bookings | Image/PDF/TXT |
| PDF / Images | ✅ General | Manual upload |
| Paste Text | ✅ General | Manual input |

---

## Installation

### Claude Code

```bash
# Install to current project
mkdir -p .claude/skills
git clone https://github.com/bcefghj/travel-skill .claude/skills/create-trip

# Or install globally
git clone https://github.com/bcefghj/travel-skill ~/.claude/skills/create-trip
```

### Cursor

```bash
mkdir -p ~/.cursor/skills-cursor
git clone https://github.com/bcefghj/travel-skill ~/.cursor/skills-cursor/travel
```

### Dependencies (optional)

```bash
pip3 install -r requirements.txt
```

---

## Usage

In Claude Code, type:

```
/create-trip
```

Answer 5 questions: destination (required), travel dates, duration, travel style, special requirements. Everything except destination can be skipped.

Use `/{slug}` to invoke the generated Travel Skill.

### Management Commands

| Command | Description |
|---------|-------------|
| `/list-trips` | List all Travel Skills |
| `/{slug}` | Full Skill (itinerary + persona + budget) |
| `/{slug}-itinerary` | Itinerary only |
| `/{slug}-persona` | Travel preferences only |
| `/{slug}-budget` | Budget breakdown only |
| `/trip-rollback {slug} {version}` | Rollback to a previous version |
| `/delete-trip {slug}` | Delete a trip |

---

## Examples

Input: `Tokyo + Kyoto, 7 days, honeymoon for two, mid-high budget, love food and culture, cherry blossom season`

### Scenario 1: Generate Itinerary

```
User         > Plan a Tokyo-Kyoto trip for me

Travel.skill > Sure! Here's your plan 🗺️

               📍 Tokyo + Kyoto 7-Day Deep Dive
               📅 Cherry Blossom Season (late March - mid April)
               👥 Honeymoon for Two
               💰 Mid-High Budget

               Day 1: Arrive Tokyo, Shinjuku Gyoen cherry blossoms 🌸
               Day 2: Senso-ji → Ueno Park → Ginza (sushi dinner reserved)
               Day 3: Shibuya-Harajuku → Meguro River night sakura
               Day 4: Shinkansen to Kyoto → Fushimi Inari → Gion
               Day 5: Kinkaku-ji → Arashiyama Bamboo → Kiyomizu-dera
               Day 6: Kimono experience → Philosopher's Path → Kaiseki
               Day 7: Final shopping → Kansai Airport

               Budget: ~¥27,000/person (excluding flights)
```

### Scenario 2: Real-time Adjustment

```
User         > I don't want to go to Akihabara

Travel.skill > Got it! What vibe for Day 2 afternoon instead?

               [A] 🏛️ National Museum of Modern Art
               [B] 🌸 Chidorigafuchi (boat ride under cherry blossoms)
               [C] 🍰 Yanesen (artsy streets, cat cafes)
```

---

## Features

### Generated Skill Structure

| Part | Content |
|------|---------|
| Part A — Itinerary | Day-by-day schedule, POIs, dining, transport, practical info |
| Part B — Travel Persona | 5-layer preference structure: hard rules → identity → pace → spending → preference matrix |
| Part C — Budget | Categorized budget, daily estimates, total budget, saving tips |

### Evolution Mechanism

- Append new materials → auto-merge into existing itinerary
- Real-time corrections → say "change this" → instant adjustment
- Version management → auto-archive on every update, rollback supported

---

## Project Structure

```
travel-skill/
├── SKILL.md              # Skill entry point (AgentSkills standard)
├── prompts/              # Prompt templates
│   ├── intake.md         #   Conversational info collection
│   ├── itinerary_analyzer.md
│   ├── persona_analyzer.md
│   ├── itinerary_builder.md
│   ├── persona_builder.md
│   ├── merger.md
│   └── correction_handler.md
├── tools/                # Python utilities
│   ├── travel_note_parser.py
│   ├── poi_parser.py
│   ├── booking_parser.py
│   ├── budget_calculator.py
│   ├── skill_writer.py
│   └── version_manager.py
├── trips/                # Generated Travel Skills (gitignored)
│   └── example_tokyo/    # Example: Tokyo-Kyoto 7 days
├── docs/PRD.md
├── requirements.txt
├── INSTALL.md
└── LICENSE
```

---

MIT License © [bcefghj](https://github.com/bcefghj)
