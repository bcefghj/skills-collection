# bargain.skill

"Help me cut the price! Almost there!!!"

> The three pillars of a bargain campaign: make users feel they're almost done, make them feel it's getting harder, make them bring more friends.

Want to create a bargain/haggle campaign but don't know how to design the algorithm? Price decay curves confusing you? Too much cut early and nobody shows up later? Too little cut early and users bounce?

Let AI handle your bargain campaign design — from algorithm to operations, end-to-end generation.

Provide product info and strategy preferences → auto-generate bargain algorithm + operations strategy + risk control → simulate 100 times to verify

---

## Supported Strategies

| Strategy | Feature | Best For |
|----------|---------|----------|
| 🔥 Classic | Heavy cuts early, tiny cuts late | High-value electronics |
| ⚡ Tiered | Fixed price tiers | Mid-range products |
| 🎯 Even | Uniform cuts, fair & transparent | Brand campaigns |
| 🎰 Lucky | Random critical hits | Marketing events |
| 🛡️ Guaranteed | Minimum cut per person | Trust-first campaigns |
| 🔧 Custom | Fully customizable | Special requirements |

---

## Installation

### Claude Code

```bash
mkdir -p .claude/skills
git clone https://github.com/bcefghj/bargain-skill .claude/skills/create-bargain
```

### Dependencies (optional)

```bash
pip3 install -r requirements.txt
```

---

## Usage

In Claude Code:

```
/create-bargain
```

Follow the prompts to enter product name, pricing, activity parameters, and strategy preferences.

### Management Commands

| Command | Description |
|---------|-------------|
| `/list-bargains` | List all bargain activities |
| `/{slug}` | Invoke full activity Skill |
| `/{slug}-algorithm` | Algorithm config only |
| `/{slug}-strategy` | Operations strategy only |
| `/{slug}-simulate` | Run bargain simulation |
| `/bargain-rollback {slug} {version}` | Rollback to version |
| `/delete-bargain {slug}` | Delete activity |

### Standalone Engine Usage

```bash
python3 tools/bargain_engine.py --price 5999 --people 50 --mode classic
python3 tools/bargain_simulator.py --price 5999 --people 100 --simulations 100
```

---

## Features

- **Bargain Engine**: 5 built-in decay models, multi-stage config, user type differentiation, special mechanics (critical hits, free, combo, guaranteed minimum)
- **Simulator**: Batch simulation with curve visualization and key metrics
- **Analyzer**: Auto-detect issues and suggest parameter adjustments
- **Strategy Generator**: Share templates, progress feedback, helper rewards, risk control, conversion funnel

---

## Project Structure

```
bargain-skill/
├── SKILL.md              # Skill entry (AgentSkills standard)
├── prompts/              # Prompt templates
│   ├── intake.md         #   Product info collection
│   ├── algorithm_designer.md
│   ├── strategy_builder.md
│   ├── tuning_guide.md
│   └── merger.md
├── tools/                # Python tools
│   ├── bargain_engine.py
│   ├── bargain_simulator.py
│   ├── bargain_analyzer.py
│   ├── skill_writer.py
│   └── version_manager.py
├── bargains/             # Generated activities
│   └── example_apple_iphone/
├── INSTALL.md
├── requirements.txt
└── LICENSE
```

---

MIT License © [bcefghj](https://github.com/bcefghj)
