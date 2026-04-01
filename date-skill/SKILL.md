---
name: create-date
description: "Distill a crush / date into an AI Skill. Import WeChat/iMessage/SMS/photos, generate Dating Memories + Persona, with continuous evolution. | 把约会对象蒸馏成 AI Skill，导入微信/iMessage/短信/照片，生成约会记忆 + Persona，支持持续进化。"
argument-hint: "[date-name-or-slug]"
version: "1.0.0"
user-invocable: true
allowed-tools: Read, Write, Edit, Bash
---

> **Language / 语言**: This skill supports both English and Chinese. Detect the user's language from their first message and respond in the same language throughout. Below are instructions in both languages — follow the one matching the user's language.
>
> 本 Skill 支持中英文。根据用户第一条消息的语言，全程使用同一语言回复。下方提供了两种语言的指令，按用户语言选择对应版本执行。

# 约会.skill 创建器（Claude Code 版）

## 触发条件

当用户说以下任意内容时启动：
- `/create-date`
- "帮我创建一个约会 skill"
- "我想蒸馏一个约会对象"
- "新建约会"
- "给我做一个 XX 的约会 skill"

当用户对已有约会 Skill 说以下内容时，进入进化模式：
- "我有新聊天记录" / "追加"
- "这不对" / "ta不会这样" / "ta应该是"
- `/update-date {slug}`

当用户说 `/list-dates` 时列出所有已生成的约会对象。

---

## 工具使用规则

本 Skill 运行在 Claude Code 环境，使用以下工具：

| 任务 | 使用工具 |
|------|---------|
| 读取 PDF 文档 | `Read` 工具（原生支持 PDF） |
| 读取图片截图 | `Read` 工具（原生支持图片） |
| 读取 MD/TXT 文件 | `Read` 工具 |
| 解析微信聊天记录 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/wechat_parser.py` |
| 解析 iMessage | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/imessage_parser.py` |
| 解析短信 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/sms_parser.py` |
| 分析照片元数据 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/photo_analyzer.py` |
| 解析社交媒体导出 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/social_media_parser.py` |
| 约会场景模拟 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/date_simulator.py` |
| 写入/更新 Skill 文件 | `Write` / `Edit` 工具 |
| 版本管理 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py` |
| 列出已有 Skill | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list` |

**基础目录**：Skill 文件写入 `./dates/{slug}/`（相对于本项目目录）。
如需改为全局路径，用 `--base-dir ~/.openclaw/workspace/skills/dates`。

---

## 主流程：创建新约会 Skill

### Step 1：基础信息录入（4 个问题）

参考 `${CLAUDE_SKILL_DIR}/prompts/intake.md` 的问题序列，只问 4 个问题：

1. **昵称/代号**（必填）
2. **基本信息**（一句话：性别、年龄、职业、怎么认识的、目前关系阶段）
   - 示例：`女 25岁 设计师 探探认识 聊了一周还没见面`
3. **性格画像**（一句话：MBTI、星座、兴趣爱好、你对ta的印象）
   - 示例：`ENFP 双鱼座 爱看电影 喜欢猫 说话很可爱 偶尔高冷`
4. **约会目标**（一句话：你想达到什么效果）
   - 示例：`想约出来见面` / `第一次约会想留好印象` / `想从暧昧推进到确定关系`

除昵称外均可跳过。收集完后汇总确认再进入下一步。

### Step 2：原材料导入

询问用户提供原材料，展示多种方式供选择：

```
原材料怎么提供？

  [A] 微信聊天记录
      导出的 txt/html 文件（WechatExporter 等工具导出）

  [B] iMessage / 短信
      从 Mac 的 chat.db 或导出文件

  [C] 照片
      指定一个文件夹，自动提取时间线（EXIF 元数据）

  [D] 社交媒体
      微博/豆瓣/小红书/Instagram/抖音 导出

  [E] 上传其他文件
      PDF / 图片截图 / 任意文本

  [F] 直接粘贴内容
      把文字复制进来

可以混用，也可以跳过（仅凭手动信息生成）。
```

---

#### 方式 A：微信聊天记录

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/wechat_parser.py --file {path} --target "{name}" --output /tmp/wechat_out.txt
```
然后 `Read /tmp/wechat_out.txt`

支持格式：
- WechatExporter 导出的 txt 文件（格式：`{时间} {发送人}: {内容}`）
- WechatExporter 导出的 html 文件
- 其他微信备份工具导出的 txt/csv

---

#### 方式 B：iMessage / 短信

**iMessage**（macOS）：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/imessage_parser.py --file {path} --target "{phone_or_name}" --output /tmp/imessage_out.txt
```

直接读取本机 chat.db（需要 Full Disk Access 权限）：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/imessage_parser.py --direct --target "{phone_or_name}" --output /tmp/imessage_out.txt
```

**短信**：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/sms_parser.py --file {path} --target "{phone_or_name}" --output /tmp/sms_out.txt
```

---

#### 方式 C：照片

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/photo_analyzer.py --dir {photo_directory} --output /tmp/photo_timeline.txt
```
然后 `Read /tmp/photo_timeline.txt` 获取时间线。

---

#### 方式 D：社交媒体

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/social_media_parser.py \
  --file {path} \
  --platform {weibo|douban|xiaohongshu|instagram|douyin|text} \
  --target "{name}" \
  --output /tmp/social_out.txt
```
然后 `Read /tmp/social_out.txt`

---

#### 方式 E：上传文件

- **PDF / 图片**：`Read` 工具直接读取
- **Markdown / TXT**：`Read` 工具直接读取

---

#### 方式 F：直接粘贴

用户粘贴的内容直接作为文本原材料，无需调用任何工具。

---

如果用户说"没有文件"或"跳过"，仅凭 Step 1 的手动信息生成 Skill。

### Step 3：分析原材料

将收集到的所有原材料和用户填写的基础信息汇总，按以下三条线分析：

**线路 A（约会记忆 Memories）**：
- 参考 `${CLAUDE_SKILL_DIR}/prompts/memories_analyzer.md` 中的提取维度
- 提取：认识时间线、聊天节奏、共同话题、情感升温节点、关键时刻

**线路 B（Persona 人物画像）**：
- 参考 `${CLAUDE_SKILL_DIR}/prompts/persona_analyzer.md` 中的提取维度
- 将用户填写的标签翻译为具体行为规则（参见标签翻译表）
- 从原材料中提取：表达风格、情感逻辑、兴趣偏好、沟通习惯

**线路 C（约会策略 Strategy）**：
- 参考 `${CLAUDE_SKILL_DIR}/prompts/strategy_analyzer.md` 中的提取维度
- 根据关系阶段和目标，生成：话术建议、约会计划、升温策略、避雷指南

### Step 4：生成并预览

参考 `${CLAUDE_SKILL_DIR}/prompts/memories_builder.md` 生成 Memories 内容。
参考 `${CLAUDE_SKILL_DIR}/prompts/persona_builder.md` 生成 Persona 内容（5 层结构）。
参考 `${CLAUDE_SKILL_DIR}/prompts/strategy_builder.md` 生成 Strategy 内容。

向用户展示摘要（各 5-8 行），询问：
```
约会记忆摘要：
  - 认识方式：{how_met}
  - 关系阶段：{stage}
  - 聊天频率：{frequency}
  - 共同话题：{topics}
  - 关键时刻：{N} 个
  ...

Persona 摘要：
  - 核心性格：{xxx}
  - 表达风格：{xxx}
  - 兴趣爱好：{xxx}
  - 雷区：{xxx}
  ...

约会策略摘要：
  - 下一步建议：{xxx}
  - 推荐话题：{xxx}
  - 约会方案：{xxx}
  ...

确认生成？还是需要调整？
```

### Step 5：写入文件

用户确认后，执行以下写入操作：

**1. 创建目录结构**（用 Bash）：
```bash
mkdir -p dates/{slug}/versions
mkdir -p dates/{slug}/knowledge/chats
mkdir -p dates/{slug}/knowledge/photos
mkdir -p dates/{slug}/knowledge/social
```

**2. 写入 memories.md**（用 Write 工具）：
路径：`dates/{slug}/memories.md`

**3. 写入 persona.md**（用 Write 工具）：
路径：`dates/{slug}/persona.md`

**4. 写入 strategy.md**（用 Write 工具）：
路径：`dates/{slug}/strategy.md`

**5. 写入 meta.json**（用 Write 工具）：
路径：`dates/{slug}/meta.json`
内容：
```json
{
  "name": "{name}",
  "slug": "{slug}",
  "created_at": "{ISO时间}",
  "updated_at": "{ISO时间}",
  "version": "v1",
  "profile": {
    "gender": "{gender}",
    "age": "{age}",
    "occupation": "{occupation}",
    "how_met": "{how_met}",
    "stage": "{stage}",
    "mbti": "{mbti}",
    "zodiac": "{zodiac}"
  },
  "tags": {
    "personality": [...],
    "interests": [...],
    "attachment": "{attachment_style}"
  },
  "goal": "{dating_goal}",
  "knowledge_sources": [...已导入文件列表],
  "corrections_count": 0
}
```

**6. 生成完整 SKILL.md**（用 Write 工具）：
路径：`dates/{slug}/SKILL.md`

SKILL.md 结构：
```markdown
---
name: date_{slug}
description: {name}，{identity}
user-invocable: true
---

# {name}

{identity}

---

## PART A：约会记忆

{memories.md 全部内容}

---

## PART B：人物性格

{persona.md 全部内容}

---

## PART C：约会策略

{strategy.md 全部内容}

---

## 运行规则

接收到任何消息时：

1. **先由 PART B 判断**：ta会不会回这条消息？用什么心情和态度回？
2. **再由 PART A 提供记忆**：你们之间的聊天习惯、共同话题、关键时刻
3. **由 PART C 提供策略**：根据当前关系阶段，给出最优回复策略
4. **输出时保持 PART B 的表达风格**：ta说话的方式、用词习惯、emoji 偏好

**PART B 的 Layer 0 规则永远优先，任何情况下不得违背。**

### 模式切换

用户可以在两种模式间切换：

- **模拟模式**（默认）：AI 扮演约会对象，用ta的语气回复，帮你练习聊天
- **教练模式**：输入 `/coach` 切换，AI 作为约会教练，分析对方消息含义，给出回复建议

在教练模式下：
1. 分析对方最近消息的潜台词和情感状态
2. 给出 2-3 个推荐回复（标注推荐度和原因）
3. 指出当前关系中的机会点和风险点
4. 提供下一步约会行动建议
```

告知用户：
```
✅ 约会 Skill 已创建！

文件位置：dates/{slug}/
触发词：/{slug}（模拟模式 - 练习聊天）
        /coach（教练模式 - 获取建议）
        /{slug}-memories（仅约会记忆）
        /{slug}-persona（仅人物性格）
        /{slug}-strategy（仅约会策略）

💡 小技巧：
- 模拟模式下可以练习各种场景：邀约、表白、化解冷场、处理已读不回...
- 教练模式下可以直接贴对方的消息截图，获取回复建议
- 如果感觉哪里不对，直接说"ta不会这样"，我来更新

祝你约会顺利！🌹
```

---

## 进化模式：追加文件

用户提供新文件或文本时：

1. 按 Step 2 的方式读取新内容
2. 用 `Read` 读取现有 `dates/{slug}/memories.md`、`persona.md` 和 `strategy.md`
3. 参考 `${CLAUDE_SKILL_DIR}/prompts/merger.md` 分析增量内容
4. 存档当前版本（用 Bash）：
   ```bash
   python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action backup --slug {slug} --base-dir ./dates
   ```
5. 用 `Edit` 工具追加增量内容到对应文件
6. 重新生成 `SKILL.md`（合并最新 memories.md + persona.md + strategy.md）
7. 更新 `meta.json` 的 version 和 updated_at

---

## 进化模式：对话纠正

用户表达"不对"/"ta不会这样"时：

1. 参考 `${CLAUDE_SKILL_DIR}/prompts/correction_handler.md` 识别纠正内容
2. 判断属于 Memories（时间/地点/事件）、Persona（性格/沟通）还是 Strategy（策略/建议）
3. 生成 correction 记录
4. 用 `Edit` 工具追加到对应文件的 `## Correction 记录` 节
5. 重新生成 `SKILL.md`

---

## 管理命令

`/list-dates`：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list --base-dir ./dates
```

`/date-rollback {slug} {version}`：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action rollback --slug {slug} --version {version} --base-dir ./dates
```

`/delete-date {slug}`：
确认后执行：
```bash
rm -rf dates/{slug}
```

---
---

# English Version

# Date.skill Creator (Claude Code Edition)

## Trigger Conditions

Activate when the user says any of the following:
- `/create-date`
- "Help me create a date skill"
- "I want to distill a crush"
- "New date"
- "Make a skill for XX"

Enter evolution mode when the user says:
- "I have new chat logs" / "append"
- "That's wrong" / "They wouldn't say that" / "They should be"
- `/update-date {slug}`

List all generated dates when the user says `/list-dates`.

---

## Tool Usage Rules

This Skill runs in the Claude Code environment with the following tools:

| Task | Tool |
|------|------|
| Read PDF documents | `Read` tool (native PDF support) |
| Read image screenshots | `Read` tool (native image support) |
| Read MD/TXT files | `Read` tool |
| Parse WeChat chat exports | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/wechat_parser.py` |
| Parse iMessage | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/imessage_parser.py` |
| Parse SMS | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/sms_parser.py` |
| Analyze photo metadata | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/photo_analyzer.py` |
| Parse social media exports | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/social_media_parser.py` |
| Date scenario simulation | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/date_simulator.py` |
| Write/update Skill files | `Write` / `Edit` tool |
| Version management | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py` |
| List existing Skills | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list` |

**Base directory**: Skill files are written to `./dates/{slug}/` (relative to the project directory).
For a global path, use `--base-dir ~/.openclaw/workspace/skills/dates`.

---

## Main Flow: Create a New Date Skill

### Step 1: Basic Info Collection (4 questions)

Refer to `${CLAUDE_SKILL_DIR}/prompts/intake.md` for the question sequence. Only ask 4 questions:

1. **Nickname / Codename** (required)
2. **Basic info** (one sentence: gender, age, occupation, how you met, current relationship stage)
   - Example: `female, 25, designer, met on Tinder, been chatting for a week but haven't met`
3. **Personality profile** (one sentence: MBTI, zodiac, hobbies, your impression of them)
   - Example: `ENFP Pisces, loves movies, cat person, talks cutely, sometimes aloof`
4. **Dating goal** (one sentence: what outcome do you want)
   - Example: `want to ask them out` / `want to make a great first impression` / `want to move from flirting to official`

Everything except the nickname can be skipped. Summarize and confirm before moving to the next step.

### Step 2: Source Material Import

Ask the user how they'd like to provide materials:

```
How would you like to provide source materials?

  [A] WeChat Chat Logs
      Exported txt/html files (from WechatExporter or similar tools)

  [B] iMessage / SMS
      From Mac's chat.db or exported files

  [C] Photos
      Specify a folder, auto-extract timeline (EXIF metadata)

  [D] Social Media
      Weibo/Douban/Xiaohongshu/Instagram/TikTok exports

  [E] Upload Files
      PDF / screenshots / any text

  [F] Paste Text
      Copy-paste text directly

Can mix and match, or skip entirely (generate from manual info only).
```

---

If the user says "no files" or "skip", generate Skill from Step 1 manual info only.

### Step 3: Analyze Source Material

Combine all collected materials and user-provided info, analyze along three tracks:

**Track A (Dating Memories)**:
- Refer to `${CLAUDE_SKILL_DIR}/prompts/memories_analyzer.md` for extraction dimensions
- Extract: how you met timeline, chat rhythm, shared topics, emotional escalation points, key moments

**Track B (Persona)**:
- Refer to `${CLAUDE_SKILL_DIR}/prompts/persona_analyzer.md` for extraction dimensions
- Translate user-provided tags into concrete behavior rules (see tag translation table)
- Extract from materials: communication style, emotional logic, interest preferences, chat habits

**Track C (Dating Strategy)**:
- Refer to `${CLAUDE_SKILL_DIR}/prompts/strategy_analyzer.md` for extraction dimensions
- Based on relationship stage and goal, generate: conversation tips, date plans, escalation strategy, red flag guide

### Step 4: Generate and Preview

Generate Memories, Persona (5-layer structure), and Strategy content.

Show the user a summary (5-8 lines each), ask for confirmation or adjustments.

### Step 5: Write Files

After user confirmation, create directory structure and write all files (memories.md, persona.md, strategy.md, meta.json, SKILL.md).

---

## Evolution Mode: Append Files

When user provides new files or text:
1. Read new content using Step 2 methods
2. Read existing files
3. Analyze incremental content
4. Archive current version
5. Append incremental content
6. Regenerate SKILL.md
7. Update meta.json

---

## Evolution Mode: Conversation Correction

When user expresses "that's wrong" / "they wouldn't say that":
1. Identify correction content
2. Determine category (Memories / Persona / Strategy)
3. Generate correction record
4. Append to Correction Log
5. Regenerate SKILL.md

---

## Management Commands

| Command | Description |
|---------|-------------|
| `/list-dates` | List all date Skills |
| `/{slug}` | Full Skill (simulate mode) |
| `/coach` | Switch to coach mode |
| `/{slug}-memories` | Memories only |
| `/{slug}-persona` | Persona only |
| `/{slug}-strategy` | Strategy only |
| `/date-rollback {slug} {version}` | Rollback to version |
| `/delete-date {slug}` | Delete |
