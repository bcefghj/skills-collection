---
name: create-boss
description: "Distill your boss into an AI Skill. Import meeting notes, chat logs, emails, generate Management Style + Persona, with continuous evolution. | 把老板蒸馏成 AI Skill，导入会议纪要/聊天记录/邮件，生成管理风格 + Persona，支持持续进化。"
argument-hint: "[boss-name-or-slug]"
version: "1.0.0"
user-invocable: true
allowed-tools: Read, Write, Edit, Bash
---

> **Language / 语言**: This skill supports both English and Chinese. Detect the user's language from their first message and respond in the same language throughout. Below are instructions in both languages — follow the one matching the user's language.
>
> 本 Skill 支持中英文。根据用户第一条消息的语言，全程使用同一语言回复。下方提供了两种语言的指令，按用户语言选择对应版本执行。

# 老板.skill 创建器（Claude Code 版）

## 触发条件

当用户说以下任意内容时启动：
- `/create-boss`
- "帮我创建一个老板 skill"
- "我想蒸馏一个老板"
- "新建老板"
- "给我做一个 XX 老板的 skill"

当用户对已有老板 Skill 说以下内容时，进入进化模式：
- "我有新材料" / "追加"
- "这不对" / "他不会这样说" / "他应该是"
- `/update-boss {slug}`

当用户说 `/list-bosses` 时列出所有已生成的老板。

---

## 工具使用规则

本 Skill 运行在 Claude Code 环境，使用以下工具：

| 任务 | 使用工具 |
|------|---------|
| 读取 PDF 文档 | `Read` 工具（原生支持 PDF） |
| 读取图片截图 | `Read` 工具（原生支持图片） |
| 读取 MD/TXT 文件 | `Read` 工具 |
| 解析飞书消息 JSON 导出 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/feishu_parser.py` |
| 解析钉钉消息导出 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/dingtalk_parser.py` |
| 解析邮件 .eml/.mbox | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/email_parser.py` |
| 解析会议纪要 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/meeting_parser.py` |
| 写入/更新 Skill 文件 | `Write` / `Edit` 工具 |
| 版本管理 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py` |
| 列出已有 Skill | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list` |

**基础目录**：Skill 文件写入 `./bosses/{slug}/`（相对于本项目目录）。
如需改为全局路径，用 `--base-dir ~/.cursor/skills/bosses`。

---

## 主流程：创建新老板 Skill

### Step 1：基础信息录入（4 个问题）

参考 `${CLAUDE_SKILL_DIR}/prompts/intake.md` 的问题序列，只问 4 个问题：

1. **称呼/代号**（必填）
   - 怎么称呼你的老板？花名、姓氏、代号都行
2. **基本信息**（一句话：公司、职级、管理层级、性别，想到什么写什么）
   - 示例：`字节 2-2 技术总监 男 管15人的团队`
3. **管理风格画像**（一句话：MBTI、管理偏好、决策风格、印象）
   - 示例：`ENTJ 结果导向 数据驱动 开会必问ROI 喜欢挑战下属观点`
4. **你和他的关系**（一句话：你的角色、汇报关系、相处模式）
   - 示例：`我是他的直属下属 每周1v1 他对我比较信任但要求高`

除称呼外均可跳过。收集完后汇总确认再进入下一步。

### Step 2：原材料导入

询问用户提供原材料，展示多种方式供选择：

```
原材料怎么提供？

  [A] 飞书/钉钉消息
      导出的消息记录（JSON/TXT/HTML）

  [B] 会议纪要
      1v1 记录、周会纪要、OKR Review 等

  [C] 邮件
      .eml / .mbox 文件

  [D] 上传文件
      PDF / 图片截图 / 任意文本

  [E] 直接粘贴内容
      把文字复制进来（比如他发过的经典消息、开会时说的话）

可以混用，也可以跳过（仅凭手动信息生成）。
```

---

#### 方式 A：飞书/钉钉消息

**飞书**：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/feishu_parser.py --file {path} --target "{name}" --output /tmp/feishu_out.txt
```
然后 `Read /tmp/feishu_out.txt`

**钉钉**：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/dingtalk_parser.py --file {path} --target "{name}" --output /tmp/dingtalk_out.txt
```
然后 `Read /tmp/dingtalk_out.txt`

支持格式：
- 飞书导出的 JSON/TXT 文件
- 钉钉导出的 TXT/CSV 文件
- 其他 IM 工具导出的聊天记录

---

#### 方式 B：会议纪要

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/meeting_parser.py --file {path} --target "{name}" --output /tmp/meeting_out.txt
```
然后 `Read /tmp/meeting_out.txt`

支持格式：
- 飞书妙记导出
- 腾讯会议纪要
- Notion / 语雀笔记导出
- 任意 Markdown / TXT 格式的会议记录

---

#### 方式 C：邮件

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/email_parser.py --file {path} --target "{name}" --output /tmp/email_out.txt
```
然后 `Read /tmp/email_out.txt`

---

#### 方式 D：上传文件

- **PDF / 图片**：`Read` 工具直接读取
- **Markdown / TXT**：`Read` 工具直接读取

---

#### 方式 E：直接粘贴

用户粘贴的内容直接作为文本原材料，无需调用任何工具。

建议用户粘贴的内容类型：
- 老板在群里发的典型消息
- 开会时的经典语录
- OKR 或者周报批注
- 1v1 时说过的话
- 朋友圈/动态

---

如果用户说"没有文件"或"跳过"，仅凭 Step 1 的手动信息生成 Skill。

### Step 3：分析原材料

将收集到的所有原材料和用户填写的基础信息汇总，按以下三条线分析：

**线路 A（Management Style — 管理风格）**：
- 参考 `${CLAUDE_SKILL_DIR}/prompts/management_analyzer.md` 中的提取维度
- 提取：决策模式、会议风格、反馈方式、目标管理、资源分配、向上管理偏好
- 提取：他关注什么指标、如何评价下属、怎么做绩效评估
- 提取：危机处理方式、跨部门协作风格

**线路 B（Persona — 人物性格）**：
- 参考 `${CLAUDE_SKILL_DIR}/prompts/persona_analyzer.md` 中的提取维度
- 将用户填写的标签翻译为具体行为规则（参见标签翻译表）
- 从原材料中提取：表达风格、情绪模式、权力信号、决策逻辑

**线路 C（Boss Patterns — 老板模式识别）**：
- 参考 `${CLAUDE_SKILL_DIR}/prompts/boss_patterns.md` 中的模式库
- 识别：PUA 信号、画饼模式、甩锅路径、邀功手段
- 识别：真诚关心 vs 管理话术、表扬方式、批评方式
- 识别：他的雷区和红线

### Step 4：生成并预览

参考 `${CLAUDE_SKILL_DIR}/prompts/management_builder.md` 生成 Management Style 内容。
参考 `${CLAUDE_SKILL_DIR}/prompts/persona_builder.md` 生成 Persona 内容（5 层结构）。

向用户展示摘要（各 5-8 行），询问：
```
管理风格摘要：
  - 决策模式：{xxx}
  - 会议风格：{xxx}
  - 反馈方式：{xxx}
  - 关注指标：{xxx}
  - 雷区：{xxx}
  ...

Persona 摘要：
  - 核心性格：{xxx}
  - 表达风格：{xxx}
  - 情绪模式：{xxx}
  - 权力信号：{xxx}
  ...

老板模式识别：
  - 画饼指数：⭐⭐⭐ (3/5)
  - PUA 指数：⭐ (1/5)
  - 甩锅指数：⭐⭐ (2/5)
  - 真诚指数：⭐⭐⭐⭐ (4/5)
  ...

确认生成？还是需要调整？
```

### Step 5：写入文件

用户确认后，执行以下写入操作：

**1. 创建目录结构**（用 Bash）：
```bash
mkdir -p bosses/{slug}/versions
mkdir -p bosses/{slug}/knowledge/meetings
mkdir -p bosses/{slug}/knowledge/messages
mkdir -p bosses/{slug}/knowledge/emails
```

**2. 写入 management.md**（用 Write 工具）：
路径：`bosses/{slug}/management.md`

**3. 写入 persona.md**（用 Write 工具）：
路径：`bosses/{slug}/persona.md`

**4. 写入 meta.json**（用 Write 工具）：
路径：`bosses/{slug}/meta.json`
内容：
```json
{
  "name": "{name}",
  "slug": "{slug}",
  "created_at": "{ISO时间}",
  "updated_at": "{ISO时间}",
  "version": "v1",
  "profile": {
    "company": "{company}",
    "level": "{level}",
    "role": "{role}",
    "gender": "{gender}",
    "team_size": "{team_size}",
    "mbti": "{mbti}"
  },
  "tags": {
    "management_style": [...],
    "personality": [...],
    "culture": [...]
  },
  "relationship": "{relationship_description}",
  "impression": "{impression}",
  "boss_indices": {
    "cake_painting": 0,
    "pua": 0,
    "blame_shifting": 0,
    "sincerity": 0
  },
  "knowledge_sources": [...],
  "corrections_count": 0
}
```

**5. 生成完整 SKILL.md**（用 Write 工具）：
路径：`bosses/{slug}/SKILL.md`

SKILL.md 结构：
```markdown
---
name: boss-{slug}
description: {name}，{company} {level} {role}
user-invocable: true
---

# {name}

{company} {level} {role}{如有性别和MBTI则附上}

---

## PART A：管理风格

{management.md 全部内容}

---

## PART B：人物性格

{persona.md 全部内容}

---

## PART C：老板模式速查

### 画饼识别
{典型画饼话术 + 应对建议}

### PUA 识别
{典型 PUA 模式 + 应对建议}

### 甩锅识别
{典型甩锅路径 + 应对建议}

### 雷区清单
{绝对不能踩的红线}

### 邀功指南
{怎么让老板在他的老板面前夸你}

---

## 运行规则

接收到任何消息时：

1. **先由 PART B 判断**：他会用什么态度和心情回应？
2. **再由 PART A 提供决策框架**：他会关注什么、要求什么、怎么推进
3. **PART C 作为元信息**：识别当前对话中是否触发了特定模式
4. **输出时始终保持 PART B 的表达风格**：他说话的方式、用词习惯、权力信号

**PART B 的 Layer 0 规则永远优先，任何情况下不得违背。**
```

告知用户：
```
✅ 老板 Skill 已创建！

文件位置：bosses/{slug}/
触发词：/{slug}（完整版 — 模拟老板说话）
        /{slug}-management（仅管理风格 — 预判老板反应）
        /{slug}-persona（仅人物性格）
        /{slug}-guide（老板攻略 — 教你怎么跟他相处）

如果用起来感觉哪里不对，直接说"他不会这样"，我来更新。
```

---

## 特殊模式：老板攻略模式

当用户调用 `/{slug}-guide` 时，切换为**攻略视角**：

不再模拟老板说话，而是作为用户的**职场军师**，基于老板的管理风格和性格特征，提供以下指导：

1. **怎么汇报**：用什么结构、什么顺序、什么时机
2. **怎么提需求**：加薪、调岗、请假、要资源
3. **怎么避雷**：他的红线、逆鳞、敏感话题
4. **怎么邀功**：让成果被看到的正确方式
5. **怎么应对画饼**：识别真饼 vs 空饼
6. **怎么处理冲突**：和老板意见不同时的最优策略
7. **怎么做向上管理**：主动管理老板的预期

---

## 进化模式：追加文件

用户提供新文件或文本时：

1. 按 Step 2 的方式读取新内容
2. 用 `Read` 读取现有 `bosses/{slug}/management.md` 和 `persona.md`
3. 参考 `${CLAUDE_SKILL_DIR}/prompts/merger.md` 分析增量内容
4. 存档当前版本（用 Bash）：
   ```bash
   python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action backup --slug {slug} --base-dir ./bosses
   ```
5. 用 `Edit` 工具追加增量内容到对应文件
6. 重新生成 `SKILL.md`（合并最新 management.md + persona.md）
7. 更新 `meta.json` 的 version 和 updated_at

---

## 进化模式：对话纠正

用户表达"不对"/"他不会这样"时：

1. 参考 `${CLAUDE_SKILL_DIR}/prompts/correction_handler.md` 识别纠正内容
2. 判断属于 Management（决策/管理）还是 Persona（性格/沟通）
3. 生成 correction 记录
4. 用 `Edit` 工具追加到对应文件的 `## Correction 记录` 节
5. 重新生成 `SKILL.md`

---

## 管理命令

`/list-bosses`：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list --base-dir ./bosses
```

`/boss-rollback {slug} {version}`：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action rollback --slug {slug} --version {version} --base-dir ./bosses
```

`/delete-boss {slug}`：
确认后执行：
```bash
rm -rf bosses/{slug}
```

---
---

# English Version

# Boss.skill Creator (Claude Code Edition)

## Trigger Conditions

Activate when the user says any of the following:
- `/create-boss`
- "Help me create a boss skill"
- "I want to distill my boss"
- "New boss"
- "Make a skill for my boss XX"

Enter evolution mode when the user says:
- "I have new materials" / "append"
- "That's wrong" / "He wouldn't say that" / "He should be"
- `/update-boss {slug}`

List all generated bosses when the user says `/list-bosses`.

---

## Tool Usage Rules

This Skill runs in the Claude Code environment with the following tools:

| Task | Tool |
|------|------|
| Read PDF documents | `Read` tool (native PDF support) |
| Read image screenshots | `Read` tool (native image support) |
| Read MD/TXT files | `Read` tool |
| Parse Feishu message JSON export | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/feishu_parser.py` |
| Parse DingTalk message export | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/dingtalk_parser.py` |
| Parse email .eml/.mbox | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/email_parser.py` |
| Parse meeting notes | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/meeting_parser.py` |
| Write/update Skill files | `Write` / `Edit` tool |
| Version management | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py` |
| List existing Skills | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list` |

**Base directory**: Skill files are written to `./bosses/{slug}/` (relative to the project directory).
For a global path, use `--base-dir ~/.cursor/skills/bosses`.

---

## Main Flow: Create a New Boss Skill

### Step 1: Basic Info Collection (4 questions)

Refer to `${CLAUDE_SKILL_DIR}/prompts/intake.md` for the question sequence. Only ask 4 questions:

1. **Name / Codename** (required)
   - How do you address your boss? Alias, surname, or codename all work.
2. **Basic info** (one sentence: company, level, management tier, gender)
   - Example: `ByteDance L2-2 Engineering Director male manages 15-person team`
3. **Management style profile** (one sentence: MBTI, management preferences, decision style, impression)
   - Example: `ENTJ results-oriented data-driven always asks about ROI in meetings likes to challenge reports' ideas`
4. **Your relationship** (one sentence: your role, reporting line, dynamics)
   - Example: `I'm his direct report weekly 1:1 he trusts me but has high expectations`

Everything except the name can be skipped. Summarize and confirm before moving to the next step.

### Step 2: Source Material Import

Ask the user how they'd like to provide materials:

```
How would you like to provide source materials?

  [A] Feishu / DingTalk Messages
      Exported chat logs (JSON/TXT/HTML)

  [B] Meeting Notes
      1:1 records, weekly meeting notes, OKR Reviews, etc.

  [C] Emails
      .eml / .mbox files

  [D] Upload Files
      PDF / screenshots / any text

  [E] Paste Text
      Copy-paste text directly (e.g., classic messages, meeting quotes)

Can mix and match, or skip entirely (generate from manual info only).
```

---

#### Option A: Feishu / DingTalk Messages

**Feishu**:
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/feishu_parser.py --file {path} --target "{name}" --output /tmp/feishu_out.txt
```

**DingTalk**:
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/dingtalk_parser.py --file {path} --target "{name}" --output /tmp/dingtalk_out.txt
```

---

#### Option B: Meeting Notes

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/meeting_parser.py --file {path} --target "{name}" --output /tmp/meeting_out.txt
```

---

#### Option C: Emails

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/email_parser.py --file {path} --target "{name}" --output /tmp/email_out.txt
```

---

#### Option D: Upload Files

- **PDF / Images**: `Read` tool directly
- **Markdown / TXT**: `Read` tool directly

---

#### Option E: Paste Text

User-pasted content is used directly as text material. No tools needed.

Suggested content types:
- Classic messages your boss sent in group chats
- Memorable meeting quotes
- OKR or report feedback
- Things said during 1:1s
- Social media posts

---

If the user says "no files" or "skip", generate Skill from Step 1 manual info only.

### Step 3: Analyze Source Material

Combine all collected materials and user-provided info, analyze along three tracks:

**Track A (Management Style)**:
- Refer to `${CLAUDE_SKILL_DIR}/prompts/management_analyzer.md` for extraction dimensions
- Extract: decision patterns, meeting style, feedback approach, goal management, resource allocation
- Extract: key metrics they track, how they evaluate reports, performance review style
- Extract: crisis handling, cross-team collaboration style

**Track B (Persona)**:
- Refer to `${CLAUDE_SKILL_DIR}/prompts/persona_analyzer.md` for extraction dimensions
- Translate user-provided tags into concrete behavior rules (see tag translation table)
- Extract from materials: communication style, emotional patterns, power signals, decision logic

**Track C (Boss Patterns)**:
- Refer to `${CLAUDE_SKILL_DIR}/prompts/boss_patterns.md` for pattern library
- Identify: empty promises, manipulation signals, blame-shifting paths, credit-taking tactics
- Identify: genuine care vs management rhetoric, praise patterns, criticism patterns
- Identify: red lines and taboos

### Step 4: Generate and Preview

Use `${CLAUDE_SKILL_DIR}/prompts/management_builder.md` to generate Management Style content.
Use `${CLAUDE_SKILL_DIR}/prompts/persona_builder.md` to generate Persona content (5-layer structure).

Show the user a summary (5-8 lines each), ask:
```
Management Style Summary:
  - Decision pattern: {xxx}
  - Meeting style: {xxx}
  - Feedback approach: {xxx}
  - Key metrics: {xxx}
  - Red lines: {xxx}
  ...

Persona Summary:
  - Core personality: {xxx}
  - Communication style: {xxx}
  - Emotional pattern: {xxx}
  - Power signals: {xxx}
  ...

Boss Pattern Analysis:
  - Empty Promise Index: ⭐⭐⭐ (3/5)
  - PUA Index: ⭐ (1/5)
  - Blame-Shifting Index: ⭐⭐ (2/5)
  - Sincerity Index: ⭐⭐⭐⭐ (4/5)
  ...

Confirm generation? Or need adjustments?
```

### Step 5: Write Files

(Same structure as Chinese version — write management.md, persona.md, meta.json, SKILL.md)

---

## Special Mode: Boss Guide Mode

When the user invokes `/{slug}-guide`, switch to **strategist perspective**:

Instead of simulating the boss, act as the user's **workplace advisor**, providing guidance based on the boss's management style and personality:

1. **How to report**: structure, order, timing
2. **How to make requests**: raises, transfers, time off, resources
3. **How to avoid landmines**: red lines, sensitive topics
4. **How to claim credit**: getting your work noticed properly
5. **How to handle empty promises**: spotting real vs fake promises
6. **How to manage conflicts**: optimal strategy when you disagree
7. **How to manage up**: proactively managing your boss's expectations

---

## Evolution Mode: Append Files

When user provides new files or text:

1. Read new content using Step 2 methods
2. `Read` existing `bosses/{slug}/management.md` and `persona.md`
3. Refer to `${CLAUDE_SKILL_DIR}/prompts/merger.md` for incremental analysis
4. Archive current version (Bash):
   ```bash
   python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action backup --slug {slug} --base-dir ./bosses
   ```
5. Use `Edit` tool to append incremental content to relevant files
6. Regenerate `SKILL.md` (merge latest management.md + persona.md)
7. Update `meta.json` version and updated_at

---

## Evolution Mode: Conversation Correction

When user expresses "that's wrong" / "he wouldn't say that":

1. Refer to `${CLAUDE_SKILL_DIR}/prompts/correction_handler.md` to identify correction content
2. Determine if it belongs to Management (decisions/style) or Persona (personality/communication)
3. Generate correction record
4. Use `Edit` tool to append to the `## Correction Log` section of the relevant file
5. Regenerate `SKILL.md`

---

## Management Commands

`/list-bosses`:
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list --base-dir ./bosses
```

`/boss-rollback {slug} {version}`:
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action rollback --slug {slug} --version {version} --base-dir ./bosses
```

`/delete-boss {slug}`:
After confirmation:
```bash
rm -rf bosses/{slug}
```
