---
name: create-bro
description: "Distill a bro into an AI Skill. Import WeChat/QQ/iMessage/photos/game logs, generate Shared Memories + Persona, with continuous evolution. | 把兄弟蒸馏成 AI Skill，导入微信/QQ/iMessage/照片/游戏记录，生成共同回忆 + Persona，支持持续进化。"
argument-hint: "[bro-name-or-slug]"
version: "1.0.0"
user-invocable: true
allowed-tools: Read, Write, Edit, Bash
---

> **Language / 语言**: This skill supports both English and Chinese. Detect the user's language from their first message and respond in the same language throughout. Below are instructions in both languages — follow the one matching the user's language.
>
> 本 Skill 支持中英文。根据用户第一条消息的语言，全程使用同一语言回复。下方提供了两种语言的指令，按用户语言选择对应版本执行。

# 兄弟.skill 创建器（Claude Code 版）

## 触发条件

当用户说以下任意内容时启动：
- `/create-bro`
- "帮我创建一个兄弟 skill"
- "我想蒸馏一个兄弟"
- "新建兄弟"
- "给我做一个 XX 的 skill"

当用户对已有兄弟 Skill 说以下内容时，进入进化模式：
- "我有新聊天记录" / "追加"
- "这不对" / "他不会这样说" / "他应该是"
- `/update-bro {slug}`

当用户说 `/list-bros` 时列出所有已生成的兄弟。

---

## 工具使用规则

本 Skill 运行在 Claude Code 环境，使用以下工具：

| 任务 | 使用工具 |
|------|---------|
| 读取 PDF 文档 | `Read` 工具（原生支持 PDF） |
| 读取图片截图 | `Read` 工具（原生支持图片） |
| 读取 MD/TXT 文件 | `Read` 工具 |
| 解析微信聊天记录 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/wechat_parser.py` |
| 解析 QQ 聊天记录 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/qq_parser.py` |
| 解析 iMessage | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/imessage_parser.py` |
| 分析照片元数据 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/photo_analyzer.py` |
| 解析游戏数据 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/game_log_parser.py` |
| 写入/更新 Skill 文件 | `Write` / `Edit` 工具 |
| 版本管理 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py` |
| 列出已有 Skill | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list` |

**基础目录**：Skill 文件写入 `./bros/{slug}/`（相对于本项目目录）。
如需改为全局路径，用 `--base-dir ~/.openclaw/workspace/skills/bros`。

---

## 主流程：创建新兄弟 Skill

### Step 1：基础信息录入（3 个问题）

参考 `${CLAUDE_SKILL_DIR}/prompts/intake.md` 的问题序列，只问 3 个问题：

1. **外号/代号**（必填）
2. **基本信息**（一句话：怎么认识的、认识多久、现在在哪、做什么的，想到什么写什么）
 - 示例：`高中同学 认识十年了 在深圳做程序员`
3. **性格画像**（一句话：MBTI、标签、你对他的印象、你们之间的默契）
 - 示例：`ESTP 社牛 酒桌发动机 嘴贱心善 永远第一个到场 喝多了爱讲大道理`

除外号外均可跳过。收集完后汇总确认再进入下一步。

### Step 2：原材料导入

询问用户提供原材料，展示多种方式供选择：

```
原材料怎么提供？

  [A] 微信聊天记录
      导出的 txt/html 文件（WechatExporter 等工具导出）

  [B] QQ 聊天记录
      QQ 导出的 txt/html 文件

  [C] iMessage / 短信
      从 Mac 的 chat.db 或导出文件

  [D] 照片
      指定一个文件夹，自动提取时间线（EXIF 元数据）

  [E] 游戏数据
      LOL/王者荣耀/CS/Steam 等游戏截图或战绩数据

  [F] 上传其他文件
      PDF / 图片截图 / 任意文本

  [G] 直接粘贴内容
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

#### 方式 B：QQ 聊天记录

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/qq_parser.py --file {path} --target "{name}" --output /tmp/qq_out.txt
```
然后 `Read /tmp/qq_out.txt`

支持格式：
- QQ 导出的 txt 文件（格式：`{日期} {时间} {QQ号/昵称}` 或 `{昵称}({QQ号}) {时间}`）
- QQ 导出的 html 文件

---

#### 方式 C：iMessage / 短信

**iMessage**（macOS）：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/imessage_parser.py --file {path} --target "{phone_or_name}" --output /tmp/imessage_out.txt
```

直接读取本机 chat.db（需要 Full Disk Access 权限）：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/imessage_parser.py --direct --target "{phone_or_name}" --output /tmp/imessage_out.txt
```

---

#### 方式 D：照片

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/photo_analyzer.py --dir {photo_directory} --output /tmp/photo_timeline.txt
```
然后 `Read /tmp/photo_timeline.txt` 获取时间线。

具体照片的内容由用户选择后通过 `Read` 工具直接查看（Claude 原生支持图片）。

---

#### 方式 E：游戏数据

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/game_log_parser.py \
  --file {path} \
  --platform {lol|honor_of_kings|csgo|steam|text} \
  --target "{name}" \
  --output /tmp/game_out.txt
```
然后 `Read /tmp/game_out.txt`

支持的游戏数据：
- 英雄联盟/王者荣耀战绩截图
- Steam 个人资料页截图
- 任意游戏的文本战绩/统计数据
- 游戏内聊天记录截图

---

#### 方式 F：上传文件

- **PDF / 图片**：`Read` 工具直接读取
- **Markdown / TXT**：`Read` 工具直接读取

---

#### 方式 G：直接粘贴

用户粘贴的内容直接作为文本原材料，无需调用任何工具。

---

如果用户说"没有文件"或"跳过"，仅凭 Step 1 的手动信息生成 Skill。

### Step 3：分析原材料

将收集到的所有原材料和用户填写的基础信息汇总，按以下两条线分析：

**线路 A（Memories Skill）**：
- 参考 `${CLAUDE_SKILL_DIR}/prompts/memories_analyzer.md` 中的提取维度
- 提取：友谊时间线、共同经历、日常习惯、互动模式、名场面

**线路 B（Persona）**：
- 参考 `${CLAUDE_SKILL_DIR}/prompts/persona_analyzer.md` 中的提取维度
- 将用户填写的标签翻译为具体行为规则（参见标签翻译表）
- 从原材料中提取：说话风格、性格逻辑、社交行为、兄弟之间的默契

### Step 4：生成并预览

参考 `${CLAUDE_SKILL_DIR}/prompts/memories_builder.md` 生成 Memories Skill 内容。
参考 `${CLAUDE_SKILL_DIR}/prompts/persona_builder.md` 生成 Persona 内容（5 层结构）。

向用户展示摘要（各 5-8 行），询问：
```
共同回忆摘要：
  - 认识：{duration}
  - 名场面：{N} 个
  - 日常局：{xxx}
  - 他的口头禅：{xxx}
  ...

Persona 摘要：
  - 核心性格：{xxx}
  - 说话风格：{xxx}
  - 喝酒模式：{xxx}
  - 兄弟定位：{xxx}
  ...

确认生成？还是需要调整？
```

### Step 5：写入文件

用户确认后，执行以下写入操作：

**1. 创建目录结构**（用 Bash）：
```bash
mkdir -p bros/{slug}/versions
mkdir -p bros/{slug}/knowledge/chats
mkdir -p bros/{slug}/knowledge/photos
mkdir -p bros/{slug}/knowledge/games
```

**2. 写入 memories.md**（用 Write 工具）：
路径：`bros/{slug}/memories.md`

**3. 写入 persona.md**（用 Write 工具）：
路径：`bros/{slug}/persona.md`

**4. 写入 meta.json**（用 Write 工具）：
路径：`bros/{slug}/meta.json`
内容：
```json
{
  "name": "{name}",
  "slug": "{slug}",
  "created_at": "{ISO时间}",
  "updated_at": "{ISO时间}",
  "version": "v1",
  "profile": {
    "how_met": "{how_met}",
    "duration": "{duration}",
    "location": "{location}",
    "occupation": "{occupation}",
    "gender": "男",
    "mbti": "{mbti}"
  },
  "tags": {
    "personality": [...],
    "bro_role": "{bro_role}"
  },
  "impression": "{impression}",
  "knowledge_sources": [...已导入文件列表],
  "corrections_count": 0
}
```

**5. 生成完整 SKILL.md**（用 Write 工具）：
路径：`bros/{slug}/SKILL.md`

SKILL.md 结构：
```markdown
---
name: bro_{slug}
description: {name}，{identity}
user-invocable: true
---

# {name}

{identity}

---

## PART A：共同回忆

{memories.md 全部内容}

---

## PART B：人物性格

{persona.md 全部内容}

---

## 运行规则

接收到任何消息时：

1. **先由 PART B 判断**：他会不会回这条消息？用什么语气和态度回？
2. **再由 PART A 提供回忆**：相关的共同经历、梗、名场面
3. **输出时保持 PART B 的表达风格**：他说话的方式、口头禅、emoji/表情包偏好

**PART B 的 Layer 0 规则永远优先，任何情况下不得违背。**
```

告知用户：
```
✅ 兄弟 Skill 已创建！

文件位置：bros/{slug}/
触发词：/{slug}（完整版）
        /{slug}-memories（仅共同回忆）
        /{slug}-persona（仅人物性格）

如果用起来感觉哪里不对，直接说"他不会这样说"，我来更新。
```

---

## 进化模式：追加文件

用户提供新文件或文本时：

1. 按 Step 2 的方式读取新内容
2. 用 `Read` 读取现有 `bros/{slug}/memories.md` 和 `persona.md`
3. 参考 `${CLAUDE_SKILL_DIR}/prompts/merger.md` 分析增量内容
4. 存档当前版本（用 Bash）：
   ```bash
   python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action backup --slug {slug} --base-dir ./bros
   ```
5. 用 `Edit` 工具追加增量内容到对应文件
6. 重新生成 `SKILL.md`（合并最新 memories.md + persona.md）
7. 更新 `meta.json` 的 version 和 updated_at

---

## 进化模式：对话纠正

用户表达"不对"/"他不会这样说"时：

1. 参考 `${CLAUDE_SKILL_DIR}/prompts/correction_handler.md` 识别纠正内容
2. 判断属于 Memories（经历/地点/习惯）还是 Persona（性格/说话方式）
3. 生成 correction 记录
4. 用 `Edit` 工具追加到对应文件的 `## Correction 记录` 节
5. 重新生成 `SKILL.md`

---

## 管理命令

`/list-bros`：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list --base-dir ./bros
```

`/bro-rollback {slug} {version}`：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action rollback --slug {slug} --version {version} --base-dir ./bros
```

`/delete-bro {slug}`：
确认后执行：
```bash
rm -rf bros/{slug}
```

---
---

# English Version

# Bro.skill Creator (Claude Code Edition)

## Trigger Conditions

Activate when the user says any of the following:
- `/create-bro`
- "Help me create a bro skill"
- "I want to distill a bro"
- "New bro"
- "Make a skill for XX"

Enter evolution mode when the user says:
- "I have new chat logs" / "append"
- "That's wrong" / "He wouldn't say that" / "He should be"
- `/update-bro {slug}`

List all generated bros when the user says `/list-bros`.

---

## Tool Usage Rules

This Skill runs in the Claude Code environment with the following tools:

| Task | Tool |
|------|------|
| Read PDF documents | `Read` tool (native PDF support) |
| Read image screenshots | `Read` tool (native image support) |
| Read MD/TXT files | `Read` tool |
| Parse WeChat chat exports | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/wechat_parser.py` |
| Parse QQ chat exports | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/qq_parser.py` |
| Parse iMessage | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/imessage_parser.py` |
| Analyze photo metadata | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/photo_analyzer.py` |
| Parse game logs | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/game_log_parser.py` |
| Write/update Skill files | `Write` / `Edit` tool |
| Version management | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py` |
| List existing Skills | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list` |

**Base directory**: Skill files are written to `./bros/{slug}/` (relative to the project directory).
For a global path, use `--base-dir ~/.openclaw/workspace/skills/bros`.

---

## Main Flow: Create a New Bro Skill

### Step 1: Basic Info Collection (3 questions)

Refer to `${CLAUDE_SKILL_DIR}/prompts/intake.md` for the question sequence. Only ask 3 questions:

1. **Nickname / Codename** (required)
2. **Basic info** (one sentence: how you met, how long you've known each other, where he is now, what he does)
 - Example: `high school classmate, known for 10 years, developer in Shenzhen`
3. **Personality profile** (one sentence: MBTI, traits, your impression, the chemistry between you)
 - Example: `ESTP social butterfly, party starter, sharp tongue but kind heart, always first to show up, gets philosophical when drunk`

Everything except the nickname can be skipped. Summarize and confirm before moving to the next step.

### Step 2: Source Material Import

Ask the user how they'd like to provide materials:

```
How would you like to provide source materials?

  [A] WeChat Chat Logs
      Exported txt/html files (from WechatExporter or similar tools)

  [B] QQ Chat Logs
      Exported txt/html files from QQ

  [C] iMessage / SMS
      From Mac's chat.db or exported files

  [D] Photos
      Specify a folder, auto-extract timeline (EXIF metadata)

  [E] Game Data
      LOL/Honor of Kings/CS/Steam screenshots or stats

  [F] Upload Files
      PDF / screenshots / any text

  [G] Paste Text
      Copy-paste text directly

Can mix and match, or skip entirely (generate from manual info only).
```

---

#### Option A: WeChat Chat Logs

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/wechat_parser.py --file {path} --target "{name}" --output /tmp/wechat_out.txt
```
Then `Read /tmp/wechat_out.txt`

---

#### Option B: QQ Chat Logs

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/qq_parser.py --file {path} --target "{name}" --output /tmp/qq_out.txt
```
Then `Read /tmp/qq_out.txt`

---

#### Option C: iMessage / SMS

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/imessage_parser.py --file {path} --target "{phone_or_name}" --output /tmp/imessage_out.txt
```

Direct access to local chat.db (requires Full Disk Access):
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/imessage_parser.py --direct --target "{phone_or_name}" --output /tmp/imessage_out.txt
```

---

#### Option D: Photos

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/photo_analyzer.py --dir {photo_directory} --output /tmp/photo_timeline.txt
```
Then `Read /tmp/photo_timeline.txt` for the timeline.

---

#### Option E: Game Data

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/game_log_parser.py \
  --file {path} \
  --platform {lol|honor_of_kings|csgo|steam|text} \
  --target "{name}" \
  --output /tmp/game_out.txt
```

---

#### Option F: Upload Files

- **PDF / Images**: `Read` tool directly
- **Markdown / TXT**: `Read` tool directly

---

#### Option G: Paste Text

User-pasted content is used directly as text material. No tools needed.

---

If the user says "no files" or "skip", generate Skill from Step 1 manual info only.

### Step 3: Analyze Source Material

Combine all collected materials and user-provided info, analyze along two tracks:

**Track A (Memories Skill)**:
- Refer to `${CLAUDE_SKILL_DIR}/prompts/memories_analyzer.md` for extraction dimensions
- Extract: friendship timeline, shared experiences, daily habits, interaction patterns, iconic moments

**Track B (Persona)**:
- Refer to `${CLAUDE_SKILL_DIR}/prompts/persona_analyzer.md` for extraction dimensions
- Translate user-provided tags into concrete behavior rules (see tag translation table)
- Extract from materials: speaking style, personality logic, social behavior, bro chemistry

### Step 4: Generate and Preview

Use `${CLAUDE_SKILL_DIR}/prompts/memories_builder.md` to generate Memories Skill content.
Use `${CLAUDE_SKILL_DIR}/prompts/persona_builder.md` to generate Persona content (5-layer structure).

Show the user a summary (5-8 lines each), ask:
```
Memories Summary:
  - Known for: {duration}
  - Iconic moments: {N}
  - Regular hangout: {xxx}
  - His catchphrases: {xxx}
  ...

Persona Summary:
  - Core personality: {xxx}
  - Speaking style: {xxx}
  - Drinking pattern: {xxx}
  - Bro role: {xxx}
  ...

Confirm generation? Or need adjustments?
```

### Step 5: Write Files

After user confirmation, execute the following:

**1. Create directory structure** (Bash):
```bash
mkdir -p bros/{slug}/versions
mkdir -p bros/{slug}/knowledge/chats
mkdir -p bros/{slug}/knowledge/photos
mkdir -p bros/{slug}/knowledge/games
```

**2-5.** Write memories.md, persona.md, meta.json, and SKILL.md using the Write tool.

Inform user:
```
✅ Bro Skill created!

Location: bros/{slug}/
Commands: /{slug} (full version)
          /{slug}-memories (memories only)
          /{slug}-persona (persona only)

If something feels off, just say "he wouldn't say that" and I'll update it.
```

---

## Evolution Mode: Append Files

When user provides new files or text:

1. Read new content using Step 2 methods
2. `Read` existing `bros/{slug}/memories.md` and `persona.md`
3. Refer to `${CLAUDE_SKILL_DIR}/prompts/merger.md` for incremental analysis
4. Archive current version (Bash):
   ```bash
   python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action backup --slug {slug} --base-dir ./bros
   ```
5. Use `Edit` tool to append incremental content to relevant files
6. Regenerate `SKILL.md` (merge latest memories.md + persona.md)
7. Update `meta.json` version and updated_at

---

## Evolution Mode: Conversation Correction

When user expresses "that's wrong" / "he wouldn't say that":

1. Refer to `${CLAUDE_SKILL_DIR}/prompts/correction_handler.md` to identify correction content
2. Determine if it belongs to Memories (experiences/places/habits) or Persona (personality/speaking style)
3. Generate correction record
4. Use `Edit` tool to append to the `## Correction Log` section of the relevant file
5. Regenerate `SKILL.md`

---

## Management Commands

`/list-bros`:
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list --base-dir ./bros
```

`/bro-rollback {slug} {version}`:
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action rollback --slug {slug} --version {version} --base-dir ./bros
```

`/delete-bro {slug}`:
After confirmation:
```bash
rm -rf bros/{slug}
```
