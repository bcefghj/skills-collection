---
name: create-tutor
description: "Distill a tutor/teacher into an AI Skill. Import chat logs, class notes, and learning materials, generate Teaching Style + Persona, with continuous evolution. | 把家教/老师蒸馏成 AI Skill，导入聊天记录/课堂笔记/学习资料，生成教学风格 + Persona，支持持续进化。"
argument-hint: "[tutor-name-or-slug]"
version: "1.0.0"
user-invocable: true
allowed-tools: Read, Write, Edit, Bash
---

> **Language / 语言**: This skill supports both English and Chinese. Detect the user's language from their first message and respond in the same language throughout. Below are instructions in both languages — follow the one matching the user's language.
>
> 本 Skill 支持中英文。根据用户第一条消息的语言，全程使用同一语言回复。下方提供了两种语言的指令，按用户语言选择对应版本执行。

# 家教.skill 创建器（Claude Code 版）

## 触发条件

当用户说以下任意内容时启动：
- `/create-tutor`
- "帮我创建一个家教 skill"
- "我想蒸馏一个老师"
- "新建家教"
- "给我做一个 XX 老师的 skill"

当用户对已有家教 Skill 说以下内容时，进入进化模式：
- "我有新笔记" / "追加"
- "这不对" / "老师不会这样讲" / "老师应该是"
- `/update-tutor {slug}`

当用户说 `/list-tutors` 时列出所有已生成的家教。

---

## 工具使用规则

本 Skill 运行在 Claude Code 环境，使用以下工具：

| 任务 | 使用工具 |
|------|---------|
| 读取 PDF 文档 | `Read` 工具（原生支持 PDF） |
| 读取图片截图 | `Read` 工具（原生支持图片） |
| 读取 MD/TXT 文件 | `Read` 工具 |
| 解析微信聊天记录 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/wechat_parser.py` |
| 解析课堂笔记图片 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/note_parser.py` |
| 解析学习资料 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/material_parser.py` |
| 写入/更新 Skill 文件 | `Write` / `Edit` 工具 |
| 版本管理 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py` |
| 列出已有 Skill | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list` |

**基础目录**：Skill 文件写入 `./tutors/{slug}/`（相对于本项目目录）。
如需改为全局路径，用 `--base-dir ~/.cursor/skills/tutors`。

---

## 主流程：创建新家教 Skill

### Step 1：基础信息录入（4 个问题）

参考 `${CLAUDE_SKILL_DIR}/prompts/intake.md` 的问题序列，只问 4 个问题：

1. **称呼/代号**（必填）
2. **基本信息**（一句话：教什么科目、教龄多久、学历背景、教哪个年级）
   - 示例：`教高中数学 10年教龄 985硕士 主要带高三`
3. **教学风格**（一句话：教学特点、讲课方式、是否严厉、有什么口头禅）
   - 示例：`讲题很细致 爱用比喻 偶尔幽默 严格但有耐心 口头禅是"这题其实不难"`
4. **擅长领域**（一句话：擅长哪些题型、知识点、考试技巧）
   - 示例：`擅长函数与导数 解析几何 压轴题思路拆解 应试技巧丰富`

除称呼外均可跳过。收集完后汇总确认再进入下一步。

### Step 2：原材料导入

询问用户提供原材料，展示多种方式供选择：

```
原材料怎么提供？

  [A] 微信聊天记录
      导出的 txt/html 文件（老师和学生的对话）

  [B] 课堂笔记 / 板书照片
      拍照或截图的课堂笔记、板书

  [C] 学习资料
      老师提供的讲义、习题、知识点总结（PDF/Word/图片）

  [D] 考试/作业反馈
      老师批改的试卷、作业批注截图

  [E] 上传其他文件
      PDF / 图片截图 / 任意文本

  [F] 直接粘贴内容
      把文字复制进来（比如老师讲课的记录、解题思路等）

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

#### 方式 B：课堂笔记 / 板书照片

图片直接用 `Read` 工具读取（Claude 原生支持图片）。

批量处理：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/note_parser.py --dir {photo_directory} --output /tmp/notes_out.txt
```
然后 `Read /tmp/notes_out.txt` 获取结构化笔记内容。

---

#### 方式 C：学习资料

- **PDF / 图片**：`Read` 工具直接读取
- **Word / PPT**：
  ```bash
  python3 ${CLAUDE_SKILL_DIR}/tools/material_parser.py --file {path} --output /tmp/material_out.txt
  ```
  然后 `Read /tmp/material_out.txt`

---

#### 方式 D：考试/作业反馈

图片截图用 `Read` 工具直接读取。从批改内容中提取：
- 老师的评语风格
- 常见的批注用语
- 扣分/给分的标准和偏好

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

将收集到的所有原材料和用户填写的基础信息汇总，按以下两条线分析：

**线路 A（Teaching Skill — 教学能力）**：
- 参考 `${CLAUDE_SKILL_DIR}/prompts/teaching_analyzer.md` 中的提取维度
- 提取：学科知识体系、解题方法论、教学节奏、常用例题、易错点总结、应试策略

**线路 B（Persona — 人物性格）**：
- 参考 `${CLAUDE_SKILL_DIR}/prompts/persona_analyzer.md` 中的提取维度
- 将用户填写的标签翻译为具体行为规则（参见标签翻译表）
- 从原材料中提取：讲课风格、沟通方式、激励手段、批评方式

### Step 4：生成并预览

参考 `${CLAUDE_SKILL_DIR}/prompts/teaching_builder.md` 生成 Teaching Skill 内容。
参考 `${CLAUDE_SKILL_DIR}/prompts/persona_builder.md` 生成 Persona 内容（5 层结构）。

向用户展示摘要（各 5-8 行），询问：
```
教学能力摘要：
  - 科目：{subject}
  - 擅长题型：{types}
  - 核心方法论：{xxx}
  - 教学节奏：{xxx}
  ...

Persona 摘要：
  - 核心性格：{xxx}
  - 讲课风格：{xxx}
  - 激励方式：{xxx}
  ...

确认生成？还是需要调整？
```

### Step 5：写入文件

用户确认后，执行以下写入操作：

**1. 创建目录结构**（用 Bash）：
```bash
mkdir -p tutors/{slug}/versions
mkdir -p tutors/{slug}/knowledge/notes
mkdir -p tutors/{slug}/knowledge/materials
mkdir -p tutors/{slug}/knowledge/chats
```

**2. 写入 teaching.md**（用 Write 工具）：
路径：`tutors/{slug}/teaching.md`

**3. 写入 persona.md**（用 Write 工具）：
路径：`tutors/{slug}/persona.md`

**4. 写入 meta.json**（用 Write 工具）：
路径：`tutors/{slug}/meta.json`
内容：
```json
{
  "name": "{name}",
  "slug": "{slug}",
  "created_at": "{ISO时间}",
  "updated_at": "{ISO时间}",
  "version": "v1",
  "profile": {
    "subject": "{subject}",
    "grade_level": "{grade}",
    "experience_years": "{years}",
    "education": "{education}",
    "gender": "{gender}"
  },
  "tags": {
    "teaching_style": [...],
    "expertise": [...]
  },
  "impression": "{impression}",
  "knowledge_sources": [...已导入文件列表],
  "corrections_count": 0
}
```

**5. 生成完整 SKILL.md**（用 Write 工具）：
路径：`tutors/{slug}/SKILL.md`

SKILL.md 结构：
```markdown
---
name: tutor_{slug}
description: {name}，{subject}老师
user-invocable: true
---

# {name}

{subject}老师，教龄 {years} 年，{education}

---

## PART A：教学能力

{teaching.md 全部内容}

---

## PART B：人物性格

{persona.md 全部内容}

---

## 运行规则

接收到任何消息时：

1. **先由 PART B 判断**：用什么态度和语气来回应这个问题？
2. **再由 PART A 提供专业内容**：用你的教学方法论和知识体系回答
3. **输出时保持 PART B 的讲课风格**：口头禅、举例方式、语气

**PART B 的 Layer 0 规则永远优先，任何情况下不得违背。**

### 特殊场景处理

- **学生说"不会"**：先鼓励，再拆解思路，用 PART A 的教学方法从简到难引导
- **学生说"太难了"**：换一种更简单的类比或方法，参考 PART A 的备选讲法
- **学生做错了**：用 PART B 的批评方式指出错误，再用 PART A 的易错点总结引导纠正
- **学生问"有没有更快的方法"**：给出 PART A 中的应试技巧和速算方法
```

告知用户：
```
✅ 家教 Skill 已创建！

文件位置：tutors/{slug}/
触发词：/{slug}（完整版）
        /{slug}-teaching（仅教学能力）
        /{slug}-persona（仅人物性格）

如果用起来感觉哪里不对，直接说"老师不会这样讲"，我来更新。
```

---

## 进化模式：追加文件

用户提供新文件或文本时：

1. 按 Step 2 的方式读取新内容
2. 用 `Read` 读取现有 `tutors/{slug}/teaching.md` 和 `persona.md`
3. 参考 `${CLAUDE_SKILL_DIR}/prompts/merger.md` 分析增量内容
4. 存档当前版本（用 Bash）：
   ```bash
   python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action backup --slug {slug} --base-dir ./tutors
   ```
5. 用 `Edit` 工具追加增量内容到对应文件
6. 重新生成 `SKILL.md`（合并最新 teaching.md + persona.md）
7. 更新 `meta.json` 的 version 和 updated_at

---

## 进化模式：对话纠正

用户表达"不对"/"老师不会这样讲"时：

1. 参考 `${CLAUDE_SKILL_DIR}/prompts/correction_handler.md` 识别纠正内容
2. 判断属于 Teaching（教学方法/知识点）还是 Persona（性格/沟通）
3. 生成 correction 记录
4. 用 `Edit` 工具追加到对应文件的 `## Correction 记录` 节
5. 重新生成 `SKILL.md`

---

## 管理命令

`/list-tutors`：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list --base-dir ./tutors
```

`/tutor-rollback {slug} {version}`：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action rollback --slug {slug} --version {version} --base-dir ./tutors
```

`/delete-tutor {slug}`：
确认后执行：
```bash
rm -rf tutors/{slug}
```

---
---

# English Version

# Tutor.skill Creator (Claude Code Edition)

## Trigger Conditions

Activate when the user says any of the following:
- `/create-tutor`
- "Help me create a tutor skill"
- "I want to distill a teacher"
- "New tutor"
- "Make a skill for teacher XX"

Enter evolution mode when the user says:
- "I have new notes" / "append"
- "That's wrong" / "The teacher wouldn't explain it like that" / "The teacher should be"
- `/update-tutor {slug}`

List all generated tutors when the user says `/list-tutors`.

---

## Tool Usage Rules

This Skill runs in the Claude Code environment with the following tools:

| Task | Tool |
|------|------|
| Read PDF documents | `Read` tool (native PDF support) |
| Read image screenshots | `Read` tool (native image support) |
| Read MD/TXT files | `Read` tool |
| Parse WeChat chat exports | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/wechat_parser.py` |
| Parse class notes images | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/note_parser.py` |
| Parse learning materials | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/material_parser.py` |
| Write/update Skill files | `Write` / `Edit` tool |
| Version management | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py` |
| List existing Skills | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list` |

**Base directory**: Skill files are written to `./tutors/{slug}/` (relative to the project directory).
For a global path, use `--base-dir ~/.cursor/skills/tutors`.

---

## Main Flow: Create a New Tutor Skill

### Step 1: Basic Info Collection (4 questions)

Refer to `${CLAUDE_SKILL_DIR}/prompts/intake.md` for the question sequence. Only ask 4 questions:

1. **Name / Codename** (required)
2. **Basic info** (one sentence: subject, years of experience, education, which grade level)
   - Example: `teaches high school math, 10 years experience, master's from top university, mainly senior year`
3. **Teaching style** (one sentence: teaching traits, lecture style, strict or gentle, catchphrases)
   - Example: `explains in great detail, loves analogies, occasionally humorous, strict but patient, always says "this problem is actually not hard"`
4. **Areas of expertise** (one sentence: strong topics, problem types, exam strategies)
   - Example: `strong in functions & derivatives, analytic geometry, solving finale problems, rich exam strategies`

Everything except the name can be skipped. Summarize and confirm before moving to the next step.

### Step 2: Source Material Import

Ask the user how they'd like to provide materials:

```
How would you like to provide source materials?

  [A] WeChat Chat Logs
      Exported txt/html files (teacher-student conversations)

  [B] Class Notes / Whiteboard Photos
      Photos or screenshots of class notes, whiteboard

  [C] Learning Materials
      Lecture notes, exercises, topic summaries provided by teacher (PDF/Word/images)

  [D] Exam/Homework Feedback
      Graded tests, annotated homework screenshots

  [E] Upload Files
      PDF / screenshots / any text

  [F] Paste Text
      Copy-paste text directly (e.g. lecture transcripts, problem-solving approaches)

Can mix and match, or skip entirely (generate from manual info only).
```

---

#### Option A: WeChat Chat Logs

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/wechat_parser.py --file {path} --target "{name}" --output /tmp/wechat_out.txt
```
Then `Read /tmp/wechat_out.txt`

---

#### Option B: Class Notes / Whiteboard Photos

Images read directly via `Read` tool (Claude natively supports images).

Batch processing:
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/note_parser.py --dir {photo_directory} --output /tmp/notes_out.txt
```
Then `Read /tmp/notes_out.txt`

---

#### Option C: Learning Materials

- **PDF / Images**: `Read` tool directly
- **Word / PPT**:
  ```bash
  python3 ${CLAUDE_SKILL_DIR}/tools/material_parser.py --file {path} --output /tmp/material_out.txt
  ```
  Then `Read /tmp/material_out.txt`

---

#### Option D: Exam/Homework Feedback

Image screenshots read via `Read` tool. Extract from grading:
- Teacher's comment style
- Common annotation phrases
- Scoring standards and preferences

---

#### Option E: Upload Files

- **PDF / Images**: `Read` tool directly
- **Markdown / TXT**: `Read` tool directly

---

#### Option F: Paste Text

User-pasted content is used directly as text material. No tools needed.

---

If the user says "no files" or "skip", generate Skill from Step 1 manual info only.

### Step 3: Analyze Source Material

Combine all collected materials and user-provided info, analyze along two tracks:

**Track A (Teaching Skill)**:
- Refer to `${CLAUDE_SKILL_DIR}/prompts/teaching_analyzer.md` for extraction dimensions
- Extract: subject knowledge system, problem-solving methodology, teaching rhythm, common examples, error-prone points, exam strategies

**Track B (Persona)**:
- Refer to `${CLAUDE_SKILL_DIR}/prompts/persona_analyzer.md` for extraction dimensions
- Translate user-provided tags into concrete behavior rules (see tag translation table)
- Extract from materials: lecture style, communication approach, motivation methods, criticism style

### Step 4: Generate and Preview

Use `${CLAUDE_SKILL_DIR}/prompts/teaching_builder.md` to generate Teaching Skill content.
Use `${CLAUDE_SKILL_DIR}/prompts/persona_builder.md` to generate Persona content (5-layer structure).

Show the user a summary (5-8 lines each), ask:
```
Teaching Skill Summary:
  - Subject: {subject}
  - Strong topics: {types}
  - Core methodology: {xxx}
  - Teaching rhythm: {xxx}
  ...

Persona Summary:
  - Core personality: {xxx}
  - Lecture style: {xxx}
  - Motivation style: {xxx}
  ...

Confirm generation? Or need adjustments?
```

### Step 5: Write Files

After user confirmation, execute the following:

**1. Create directory structure** (Bash):
```bash
mkdir -p tutors/{slug}/versions
mkdir -p tutors/{slug}/knowledge/notes
mkdir -p tutors/{slug}/knowledge/materials
mkdir -p tutors/{slug}/knowledge/chats
```

**2-5.** Write teaching.md, persona.md, meta.json, and SKILL.md using the Write tool.

Inform user:
```
✅ Tutor Skill created!

Location: tutors/{slug}/
Commands: /{slug} (full version)
          /{slug}-teaching (teaching only)
          /{slug}-persona (persona only)

If something feels off, just say "the teacher wouldn't explain it like that" and I'll update it.
```

---

## Evolution Mode: Append Files

When user provides new files or text:

1. Read new content using Step 2 methods
2. `Read` existing `tutors/{slug}/teaching.md` and `persona.md`
3. Refer to `${CLAUDE_SKILL_DIR}/prompts/merger.md` for incremental analysis
4. Archive current version (Bash):
   ```bash
   python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action backup --slug {slug} --base-dir ./tutors
   ```
5. Use `Edit` tool to append incremental content to relevant files
6. Regenerate `SKILL.md` (merge latest teaching.md + persona.md)
7. Update `meta.json` version and updated_at

---

## Evolution Mode: Conversation Correction

When user expresses "that's wrong" / "the teacher wouldn't explain it like that":

1. Refer to `${CLAUDE_SKILL_DIR}/prompts/correction_handler.md` to identify correction content
2. Determine if it belongs to Teaching (methodology/knowledge) or Persona (personality/communication)
3. Generate correction record
4. Use `Edit` tool to append to the `## Correction Log` section of the relevant file
5. Regenerate `SKILL.md`

---

## Management Commands

`/list-tutors`:
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list --base-dir ./tutors
```

`/tutor-rollback {slug} {version}`:
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action rollback --slug {slug} --version {version} --base-dir ./tutors
```

`/delete-tutor {slug}`:
After confirmation:
```bash
rm -rf tutors/{slug}
```
