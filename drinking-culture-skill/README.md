

# 酒桌文化.skill

> *"酒品看人品，酒桌见真章。"*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

<br>

<p align="center">
明天有饭局，不知道怎么敬酒？<br>
领导劝酒，不知道怎么优雅拒绝？<br>
请客吃饭，不知道怎么安排座位？<br>
酒桌上冷场了，不知道怎么找话题？<br>
第一次参加商务宴请，怕丢人？<br>
</p>

<h3 align="center">🍷 一句话，让 AI 教你酒桌上的中国式智慧 🍷</h3>

<br>

输入场景和需求，AI 实时生成：<br>
**高情商敬酒词** · **标准座次安排** · **优雅挡酒话术** · **选酒品酒指南** · **全程礼仪指导**

[功能模块](#功能模块) · [安装](#安装) · [使用](#使用) · [效果示例](#效果示例) · [**English**](#english)

<br>

---

## 功能模块

| 模块 | 说明 | 触发词 |
|------|------|--------|
| 🍷 **敬酒词生成** | 根据对象（领导/长辈/客户/同事/朋友）、场合、关系，生成高情商敬酒词 | `/toast` |
| 🪑 **座次安排** | 根据人数和身份，自动生成中式圆桌/长桌座次图 | `/seating` |
| 🛡️ **挡酒话术** | 5大策略 + 经典金句，优雅拒酒不伤面子 | `/refuse` |
| 🏺 **品酒指南** | 白酒12大香型、选酒策略、品酒方法 | `/wine` |
| 📋 **酒局全程指导** | 从赴宴前准备到散场后跟进，全流程攻略 | `/guide` |
| 🆘 **酒桌急救** | 醉酒应对、解酒方法、尴尬场景化解 | `/sos` |

---

## 安装

### Cursor

> 在 Cursor 的 Settings → Features → Skills 中添加本 Skill 的 GitHub 地址即可。

或手动安装到项目：

```bash
mkdir -p .cursor/skills
git clone https://github.com/bcefghj/drinking-culture-skill .cursor/skills/drinking-culture
```

### Claude Code

```bash
# 安装到当前项目
mkdir -p .claude/skills
git clone https://github.com/bcefghj/drinking-culture-skill .claude/skills/drinking-culture

# 或安装到全局
git clone https://github.com/bcefghj/drinking-culture-skill ~/.claude/skills/drinking-culture
```

### OpenClaw

```bash
git clone https://github.com/bcefghj/drinking-culture-skill ~/.openclaw/workspace/skills/drinking-culture
```

---

## 使用

在 Cursor / Claude Code 中输入以下任意触发词：

```
/drinking        # 进入酒桌文化助手
/toast           # 生成敬酒词
/seating         # 安排座次
/refuse          # 挡酒话术
/wine            # 品酒/选酒指南
/guide           # 酒局全程指导
/sos             # 酒桌急救
```

或者直接用自然语言描述你的需求：

```
"明天要敬总经理，帮我想个词"
"8个人怎么安排座位"
"客户一直劝酒怎么办"
"商务宴请买什么酒好"
```

---

## 效果示例

### 示例一：生成敬酒词

```
用户 ❯ 明天年会要敬部门总监，帮我想个敬酒词，要真诚一点

酒桌文化.skill ❯

🍷 敬酒词建议

场景：公司年会 · 敬部门总监
关系：下属敬上级
风格：真诚

---

【推荐话术】
"刘总，过去一年承蒙您的指导和包容，好几次我犯了错，
您不但没批评，反而手把手教我怎么改。说实话，能在您
手下工作，是我这一年最幸运的事。新的一年，我一定更
加努力，不辜负您的栽培！这杯我先干为敬！"

【备选话术】
① "刘总，这一年跟着您学到的，比我前三年加起来都多。
   敬您一杯，祝您新年万事顺意！"
② "一杯薄酒表心意，感谢栽培，来年必当全力以赴！"

【注意事项】
- 双手端杯，右手握杯、左手托底
- 杯口要低于刘总的杯口
- 自己先干完，对方随意
```

### 示例二：优雅拒酒

```
用户 ❯ 领导一直劝我喝酒，我真喝不了了怎么办

酒桌文化.skill ❯

🛡️ 挡酒方案

---

【第一轮】
"领导，您的好意我心领了！我这酒量您是知道的，
再喝下去怕给您丢人啊！我以茶代酒敬您，心意
绝对到位！"

【如果继续劝】
"领导，说句实在话，我最近在吃药，医生特别叮
嘱不能喝酒。您要真心疼兄弟，就让我少喝点，
等好了一定双倍奉还！"

【最终兜底】
"行！最后一口，我沾沾唇，今天是真到极限了。
感谢领导看得起我，改天我专门请您，好好陪您喝！"
```

### 示例三：座次安排

```
用户 ❯ 请客户吃饭，一共8个人，怎么安排座位？

酒桌文化.skill ❯

🪑 座次安排 · 8人圆桌

         【门口】

     四宾        三宾
   副宾            副陪
     主宾        三陪
         主陪
       （对门）

---

主陪（你/最高领导）：面对门口
主宾（客户最高位）：主陪右手边
副宾（客户第二位）：主陪左手边
副陪（你方第二位）：背对门口
三陪：主宾右手边
三宾：副陪右手边
四陪：副宾左手边
四宾：副陪左手边

💡 记住：右为尊，面门为上，主客交叉坐
```

---

## 知识体系

本 Skill 内建的酒桌文化知识涵盖：

### 敬酒礼仪
- 7大万能敬酒词公式（感恩型/祝福型/赞美型/破冰型/回忆型/豪爽型/文雅型）
- 6类敬酒对象话术（领导/长辈/客户/同事/朋友/陌生人）
- 端杯姿势、碰杯高度、饮酒量等细节规范

### 座次文化
- 圆桌标准座次（4陪4客/3陪3客等多种人数）
- 长桌座次（中式/西式）
- 核心原则：以右为尊、面门为上、主客交叉

### 挡酒智慧
- 5大挡酒策略（先发制人/笑脸拒绝/转移目标/以退为进/真诚说明）
- 经典挡酒金句库
- 行为配合建议

### 白酒知识
- 12大香型及代表品牌
- 不同场合选酒策略
- 品酒三步法（观色/闻香/品味）

### 酒局全流程
- 赴宴前准备 → 入座礼仪 → 敬酒阶段 → 席间表现 → 散场善后

### 酒桌禁忌
- 8大绝对禁忌
- 常见坑点提醒

---

## 项目结构

```
drinking-culture-skill/
├── SKILL.md              # Skill 入口（AgentSkills 标准 frontmatter）
├── README.md             # 项目说明
├── LICENSE               # MIT 协议
└── knowledge/            # 知识库
    ├── toasts.md         #   敬酒词模板库
    ├── seating.md        #   座次规则详解
    ├── refusal.md        #   挡酒话术库
    ├── liquor_guide.md   #   白酒知识与选酒指南
    ├── etiquette.md      #   全流程礼仪指南
    └── emergency.md      #   酒桌急救手册
```

---

## 注意事项

- 本 Skill 倡导**健康饮酒、适量饮酒**，坚决反对酒桌 PUA 和强制灌酒
- 酒桌文化因地域差异很大，本 Skill 以主流/通用规则为主，具体场合请灵活变通
- **酒后绝对不开车**，这是底线，没有例外
- 强行劝酒/灌酒在法律上可能承担连带责任，请文明饮酒
- 未成年人禁止饮酒

---

<a name="english"></a>

## English

**Drinking Culture Skill** — Your AI-powered guide to Chinese banquet etiquette.

This skill helps you navigate Chinese drinking culture with confidence:
- **Toast Generator**: Craft eloquent toasts for any occasion and relationship
- **Seating Arrangement**: Auto-generate proper Chinese banquet seating charts
- **Drink Refusal**: Gracefully decline drinks without losing face
- **Liquor Guide**: Learn about Baijiu types, tasting, and selection
- **Full Event Guide**: End-to-end etiquette from preparation to follow-up
- **Emergency Help**: Handle over-drinking and awkward situations

### Quick Start

```bash
# Install for Cursor
mkdir -p .cursor/skills
git clone https://github.com/bcefghj/drinking-culture-skill .cursor/skills/drinking-culture

# Use in Cursor/Claude Code
/drinking    # Start the assistant
/toast       # Generate a toast
/seating     # Arrange seating
/refuse      # Refusal tactics
/wine        # Liquor guide
/guide       # Full event guide
/sos         # Emergency help
```

---

<p align="center">

MIT License © [bcefghj](https://github.com/bcefghj)

</p>
