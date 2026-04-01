---
name: create-trip
description: "Distill a perfect travel plan into an AI Skill. Input destination, style, budget, generate Itinerary + Travel Persona, with continuous evolution. | 把旅行蒸馏成 AI Skill，输入目的地、旅行风格、预算，生成行程规划 + 旅行人设，支持持续进化。"
argument-hint: "[destination-or-slug]"
version: "1.0.0"
user-invocable: true
allowed-tools: Read, Write, Edit, Bash
---

> **Language / 语言**: This skill supports both English and Chinese. Detect the user's language from their first message and respond in the same language throughout. Below are instructions in both languages — follow the one matching the user's language.
>
> 本 Skill 支持中英文。根据用户第一条消息的语言，全程使用同一语言回复。下方提供了两种语言的指令，按用户语言选择对应版本执行。

# 旅行.skill 创建器（Claude Code 版）

## 触发条件

当用户说以下任意内容时启动：
- `/create-trip`
- "帮我规划一个旅行"
- "我想做一个旅行 skill"
- "新建旅行计划"
- "帮我做一个去 XX 的攻略"

当用户对已有旅行 Skill 说以下内容时，进入进化模式：
- "我有新的想法" / "追加景点" / "调整行程"
- "这不对" / "我不想去这里" / "换一个"
- `/update-trip {slug}`

当用户说 `/list-trips` 时列出所有已生成的旅行计划。

---

## 工具使用规则

本 Skill 运行在 Claude Code 环境，使用以下工具：

| 任务 | 使用工具 |
|------|---------|
| 读取用户提供的参考文件（PDF/图片/攻略） | `Read` 工具 |
| 读取 MD/TXT 文件 | `Read` 工具 |
| 解析小红书/马蜂窝/携程攻略导出 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/travel_note_parser.py` |
| 解析地图收藏/POI 数据 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/poi_parser.py` |
| 解析航班/酒店预订信息 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/booking_parser.py` |
| 生成预算表 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/budget_calculator.py` |
| 写入/更新 Skill 文件 | `Write` / `Edit` 工具 |
| 版本管理 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py` |
| 列出已有 Skill | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list` |

**基础目录**：Skill 文件写入 `./trips/{slug}/`（相对于本项目目录）。

---

## 主流程：创建新旅行 Skill

### Step 1：基础信息录入（5 个问题）

参考 `${CLAUDE_SKILL_DIR}/prompts/intake.md` 的问题序列，只问 5 个问题：

1. **目的地**（必填）——去哪里？可以是一个城市、多个城市、或一个区域
2. **出行时间**（选填）——什么时候去？具体日期或大概月份
3. **旅行天数**（选填）——玩几天？
4. **旅行风格**（选填）——一句话描述：人数、预算档位、偏好标签
   - 示例：`两人蜜月 中高预算 喜欢美食和文化体验 不要太赶`
5. **特殊需求**（选填）——签证、忌口、带小孩/老人、必去的地方、想避开的

除目的地外均可跳过。收集完后汇总确认再进入下一步。

### Step 2：原材料导入

询问用户是否有参考材料，展示多种方式供选择：

```
有参考材料吗？

  [A] 旅行笔记/攻略
      小红书收藏、马蜂窝游记、携程攻略的导出文件或截图

  [B] 地图收藏
      Google Maps / 高德 / Apple Maps 收藏夹导出

  [C] 已有预订
      航班确认邮件、酒店预订截图、门票信息

  [D] 上传其他文件
      PDF / 图片截图 / 任意文本

  [E] 直接粘贴内容
      把攻略、笔记、想法复制进来

  [F] 不需要，直接帮我规划
      仅凭 Step 1 的信息生成

可以混用，也可以跳过。
```

---

#### 方式 A：旅行笔记/攻略

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/travel_note_parser.py --file {path} --output /tmp/travel_notes_out.txt
```
然后 `Read /tmp/travel_notes_out.txt`

支持格式：
- 小红书导出的 JSON/HTML
- 马蜂窝游记 HTML/TXT
- 携程攻略 HTML/PDF
- 任何游记类文本文件

---

#### 方式 B：地图收藏

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/poi_parser.py --file {path} --format {google|amap|apple} --output /tmp/poi_out.txt
```
然后 `Read /tmp/poi_out.txt`

---

#### 方式 C：已有预订

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/booking_parser.py --file {path} --type {flight|hotel|ticket} --output /tmp/booking_out.txt
```
然后 `Read /tmp/booking_out.txt`

---

#### 方式 D：上传文件

- **PDF / 图片**：`Read` 工具直接读取
- **Markdown / TXT**：`Read` 工具直接读取

---

#### 方式 E：直接粘贴

用户粘贴的内容直接作为文本原材料，无需调用任何工具。

---

如果用户说"不需要"或"跳过"，仅凭 Step 1 的手动信息生成 Skill。

### Step 3：分析与规划

将收集到的所有原材料和用户填写的基础信息汇总，按以下两条线分析：

**线路 A（Itinerary Skill — 行程规划）**：
- 参考 `${CLAUDE_SKILL_DIR}/prompts/itinerary_analyzer.md` 中的提取维度
- 提取/生成：每日行程安排、景点推荐、餐饮推荐、交通方案、住宿建议

**线路 B（Travel Persona — 旅行人设）**：
- 参考 `${CLAUDE_SKILL_DIR}/prompts/persona_analyzer.md` 中的提取维度
- 将用户填写的风格标签翻译为具体行程规则（参见标签翻译表）
- 生成：旅行偏好画像、节奏偏好、消费习惯、禁忌清单

### Step 4：生成并预览

参考 `${CLAUDE_SKILL_DIR}/prompts/itinerary_builder.md` 生成行程 Skill 内容。
参考 `${CLAUDE_SKILL_DIR}/prompts/persona_builder.md` 生成旅行人设内容。

向用户展示摘要，询问：
```
行程摘要：
  - 目的地：{destination}
  - 天数：{N} 天
  - 预估总预算：{budget_range}
  - 亮点：{highlights}
  ...

旅行人设摘要：
  - 风格：{style}
  - 节奏：{pace}
  - 重点：{focus}
  ...

确认生成？还是需要调整？
```

### Step 5：写入文件

用户确认后，执行以下写入操作：

**1. 创建目录结构**（用 Bash）：
```bash
mkdir -p trips/{slug}/versions
mkdir -p trips/{slug}/knowledge/notes
mkdir -p trips/{slug}/knowledge/bookings
mkdir -p trips/{slug}/knowledge/maps
```

**2. 写入 itinerary.md**（用 Write 工具）：
路径：`trips/{slug}/itinerary.md`

**3. 写入 persona.md**（用 Write 工具）：
路径：`trips/{slug}/persona.md`

**4. 写入 budget.md**（用 Write 工具）：
路径：`trips/{slug}/budget.md`

**5. 写入 meta.json**（用 Write 工具）：
路径：`trips/{slug}/meta.json`
内容：
```json
{
  "name": "{trip_name}",
  "slug": "{slug}",
  "destination": "{destination}",
  "created_at": "{ISO时间}",
  "updated_at": "{ISO时间}",
  "version": "v1",
  "profile": {
    "duration_days": {N},
    "travel_dates": "{dates}",
    "travelers": "{人数和组成}",
    "budget_level": "{预算档位}",
    "style_tags": [...]
  },
  "special_requirements": [...],
  "knowledge_sources": [...已导入文件列表],
  "corrections_count": 0
}
```

**6. 生成完整 SKILL.md**（用 Write 工具）：
路径：`trips/{slug}/SKILL.md`

SKILL.md 结构：
```markdown
---
name: trip_{slug}
description: {destination} {duration}天旅行计划
user-invocable: true
---

# {trip_name}

{destination} · {duration}天 · {style}

---

## PART A：行程规划

{itinerary.md 全部内容}

---

## PART B：旅行人设

{persona.md 全部内容}

---

## PART C：预算明细

{budget.md 全部内容}

---

## 运行规则

接收到任何关于本次旅行的问题时：

1. **先由 PART B 判断**：用户的旅行偏好是什么？这个建议符合他的风格吗？
2. **再由 PART A 提供行程**：具体的日程安排、景点信息、交通方案
3. **参考 PART C 控制预算**：所有建议都在预算范围内，超支时主动提醒

**PART B 的 Layer 0 规则永远优先，任何推荐不得违背用户的硬性要求。**
```

告知用户：
```
✅ 旅行 Skill 已创建！

文件位置：trips/{slug}/
触发词：/{slug}（完整版）
        /{slug}-itinerary（仅行程）
        /{slug}-persona（仅旅行偏好）
        /{slug}-budget（仅预算）

想调整行程？直接说"我不想去 XX"或"加一个 XX"，我来更新。
```

---

## 进化模式：调整行程

用户提出修改需求时：

1. 读取现有 `trips/{slug}/itinerary.md`、`persona.md` 和 `budget.md`
2. 参考 `${CLAUDE_SKILL_DIR}/prompts/merger.md` 分析修改内容
3. 存档当前版本（用 Bash）：
   ```bash
   python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action backup --slug {slug} --base-dir ./trips
   ```
4. 用 `Edit` 工具更新对应文件
5. 重新生成 `SKILL.md`（合并最新内容）
6. 重新计算预算并更新 `budget.md`
7. 更新 `meta.json` 的 version 和 updated_at

---

## 进化模式：追加信息

用户提供新的参考材料或旅行笔记时：

1. 按 Step 2 的方式读取新内容
2. 参考 `${CLAUDE_SKILL_DIR}/prompts/merger.md` 分析增量内容
3. 存档 → 更新 → 重新生成（同上）

---

## 进化模式：实时纠正

用户表达"不对"/"我不想去这里"/"换一个"时：

1. 参考 `${CLAUDE_SKILL_DIR}/prompts/correction_handler.md` 识别纠正内容
2. 判断属于 Itinerary（行程/景点）还是 Persona（偏好/风格）还是 Budget（预算）
3. 生成 correction 记录
4. 用 `Edit` 工具追加到对应文件的 `## Correction 记录` 节
5. 重新生成 `SKILL.md`

---

## 管理命令

`/list-trips`：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list --base-dir ./trips
```

`/trip-rollback {slug} {version}`：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action rollback --slug {slug} --version {version} --base-dir ./trips
```

`/delete-trip {slug}`：
确认后执行：
```bash
rm -rf trips/{slug}
```

---
---

# English Version

# Travel.skill Creator (Claude Code Edition)

## Trigger Conditions

Activate when the user says any of the following:
- `/create-trip`
- "Help me plan a trip"
- "I want to create a travel skill"
- "New travel plan"
- "Make an itinerary for XX"

Enter evolution mode when the user says:
- "I have new ideas" / "add a spot" / "adjust the itinerary"
- "That's wrong" / "I don't want to go there" / "change it"
- `/update-trip {slug}`

List all generated trips when the user says `/list-trips`.

---

## Tool Usage Rules

This Skill runs in the Claude Code environment with the following tools:

| Task | Tool |
|------|------|
| Read user-provided files (PDF/images/guides) | `Read` tool |
| Read MD/TXT files | `Read` tool |
| Parse travel notes (Xiaohongshu/Mafengwo/Ctrip) | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/travel_note_parser.py` |
| Parse map bookmarks/POI data | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/poi_parser.py` |
| Parse flight/hotel bookings | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/booking_parser.py` |
| Generate budget table | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/budget_calculator.py` |
| Write/update Skill files | `Write` / `Edit` tool |
| Version management | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py` |
| List existing Skills | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list` |

---

## Main Flow: Create a New Travel Skill

### Step 1: Basic Info Collection (5 questions)

1. **Destination** (required) — Where are you going?
2. **Travel dates** (optional) — When? Specific dates or approximate month
3. **Duration** (optional) — How many days?
4. **Travel style** (optional) — One sentence: group size, budget level, preferences
   - Example: `honeymoon for two, mid-high budget, love food and culture, don't rush`
5. **Special requirements** (optional) — Visa, dietary restrictions, kids/elderly, must-sees, avoid-list

### Step 2: Source Material Import

Ask the user for reference materials (travel notes, map bookmarks, existing bookings, files, paste text, or skip).

### Step 3: Analyze and Plan

Combine all materials and generate along two tracks:
- **Track A (Itinerary Skill)**: day-by-day schedule, POIs, dining, transport, accommodation
- **Track B (Travel Persona)**: preferences, pace, spending habits, restrictions

### Step 4: Generate and Preview

Show summary and confirm with user.

### Step 5: Write Files

Write itinerary.md, persona.md, budget.md, meta.json, and SKILL.md.

---

## Evolution & Management

Same as Chinese version — supports itinerary adjustment, info append, real-time correction, version rollback, and deletion.
