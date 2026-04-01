---
name: create-involution
description: "Distill involution culture into an AI Skill. Import work logs, chat records, generate Involution Profile + Survival Guide, with continuous evolution. | 把内卷文化蒸馏成 AI Skill，导入工作记录/聊天截图，生成内卷画像 + 反卷生存指南，支持持续进化。"
argument-hint: "[scene-or-slug]"
version: "1.0.0"
user-invocable: true
allowed-tools: Read, Write, Edit, Bash
---

> **Language / 语言**: This skill supports both English and Chinese. Detect the user's language from their first message and respond in the same language throughout. Below are instructions in both languages — follow the one matching the user's language.
>
> 本 Skill 支持中英文。根据用户第一条消息的语言，全程使用同一语言回复。下方提供了两种语言的指令，按用户语言选择对应版本执行。

# 内卷.skill 创建器（Claude Code 版）

## 触发条件

当用户说以下任意内容时启动：
- `/create-involution`
- "帮我创建一个内卷 skill"
- "我想分析一下内卷"
- "新建内卷场景"
- "给我做一个内卷分析"
- "卷不动了"
- "太卷了"

当用户对已有内卷 Skill 说以下内容时，进入进化模式：
- "我有新的内卷素材" / "追加"
- "这不够卷" / "更卷" / "还可以更离谱"
- `/update-involution {slug}`

当用户说 `/list-involutions` 时列出所有已生成的内卷场景。

---

## 工具使用规则

本 Skill 运行在 Claude Code 环境，使用以下工具：

| 任务 | 使用工具 |
|------|---------|
| 读取 PDF 文档 | `Read` 工具（原生支持 PDF） |
| 读取图片截图 | `Read` 工具（原生支持图片） |
| 读取 MD/TXT 文件 | `Read` 工具 |
| 解析飞书/钉钉加班记录 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/overtime_parser.py` |
| 解析微信群聊内卷证据 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/chat_parser.py` |
| 分析内卷指数 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/involution_analyzer.py` |
| 生成反卷生存指南 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/survival_guide_generator.py` |
| 写入/更新 Skill 文件 | `Write` / `Edit` 工具 |
| 版本管理 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py` |
| 列出已有 Skill | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list` |

**基础目录**：Skill 文件写入 `./profiles/{slug}/`（相对于本项目目录）。
如需改为全局路径，用 `--base-dir ~/.openclaw/workspace/skills/profiles`。

---

## 主流程：创建新内卷 Skill

### Step 1：场景信息录入（4 个问题）

参考 `${CLAUDE_SKILL_DIR}/prompts/intake.md` 的问题序列，只问 4 个问题：

1. **场景名称/代号**（必填）
   - 示例：`字节后端组周报内卷` `考研二战全职备考` `小学生简历大赛`
2. **行业/领域**（一句话：公司、行业、学校、圈子）
   - 示例：`互联网 字节跳动 后端` `金融 四大会计师事务所` `教育 海淀小学`
3. **内卷类型**（选择或自由描述）
   - 加班内卷 / 学历内卷 / 简历内卷 / 面试内卷 / 绩效内卷 / 育儿内卷 / 考公内卷 / 自定义
4. **内卷程度自评**（1-10 分，10 为极限内卷）
   - 同时描述：最离谱的内卷事件是什么？

除场景名称外均可跳过。收集完后汇总确认再进入下一步。

### Step 2：原材料导入

询问用户提供原材料，展示多种方式供选择：

```
原材料怎么提供？

  [A] 加班记录
      飞书/钉钉导出的考勤数据、打卡记录

  [B] 聊天记录
      工作群消息、微信截图（深夜发消息、周末艾特等证据）

  [C] 工作产出
      周报字数统计、PPT 页数、文档数量等

  [D] 截图 / 照片
      工位照片、深夜办公室、凌晨打车记录

  [E] 上传文件
      PDF / 图片 / 任意文本

  [F] 直接粘贴内容
      把内卷故事、段子、经历复制进来

  [G] 直接描述
      口述你的内卷经历，我来帮你分析

可以混用，也可以跳过（仅凭手动信息生成）。
```

---

#### 方式 A：加班记录

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/overtime_parser.py --file {path} --output /tmp/overtime_out.txt
```
然后 `Read /tmp/overtime_out.txt`

支持格式：
- 飞书/钉钉导出的 CSV 考勤数据
- 手动记录的加班时间表
- Git commit 时间分布

---

#### 方式 B：聊天记录

```bash
python3 ${CLAUDE_SKILL_DIR}/tools/chat_parser.py --file {path} --output /tmp/chat_out.txt --mode involution
```
然后 `Read /tmp/chat_out.txt`

自动识别内卷信号：
- 深夜消息（22:00 以后的工作消息）
- 周末工作消息
- "辛苦了" "加油" "冲" 等内卷话术
- 领导已读不回的已读时间
- "收到" 的响应速度排名

---

#### 方式 C：工作产出统计

用户提供周报、日报、OKR 等文档，自动统计：
- 周报平均字数及增长趋势
- PPT 平均页数
- 文档产出频率
- 加班与产出的相关性

---

#### 方式 D：截图 / 照片

- **截图 / 照片**：`Read` 工具直接读取
- 自动识别：深夜时间戳、加班场景、打车记录

---

#### 方式 E：上传文件

- **PDF / 图片**：`Read` 工具直接读取
- **Markdown / TXT**：`Read` 工具直接读取

---

#### 方式 F / G：直接粘贴或描述

用户粘贴或口述的内容直接作为文本原材料，无需调用任何工具。

---

如果用户说"没有文件"或"跳过"，仅凭 Step 1 的手动信息生成 Skill。

### Step 3：分析原材料

将收集到的所有原材料和用户填写的基础信息汇总，按以下三条线分析：

**线路 A（内卷画像 Involution Profile）**：
- 参考 `${CLAUDE_SKILL_DIR}/prompts/involution_analyzer.md` 中的提取维度
- 提取：内卷类型、内卷烈度、卷王画像、内卷时间线、典型内卷行为模式
- 计算内卷指数（Involution Index）：综合加班时长、竞争烈度、内耗程度、焦虑指数

**线路 B（内卷生态 Ecosystem）**：
- 参考 `${CLAUDE_SKILL_DIR}/prompts/ecosystem_analyzer.md` 中的提取维度
- 提取：参与者角色（卷王/被卷/摸鱼侠/精神领袖）、组织文化、激励机制缺陷、信息不对称

**线路 C（反卷指南 Survival Guide）**：
- 参考 `${CLAUDE_SKILL_DIR}/prompts/survival_builder.md` 中的生成逻辑
- 生成：个人边界设定、高效摸鱼技巧、向上管理话术、心理防线建设、Exit Plan

### Step 4：生成并预览

参考 `${CLAUDE_SKILL_DIR}/prompts/profile_builder.md` 生成内卷画像内容。
参考 `${CLAUDE_SKILL_DIR}/prompts/ecosystem_builder.md` 生成内卷生态内容。
参考 `${CLAUDE_SKILL_DIR}/prompts/survival_builder.md` 生成反卷指南内容。

向用户展示摘要（各 5-8 行），询问：
```
内卷画像摘要：
  - 内卷类型：{type}
  - 内卷指数：{index}/100 🔥
  - 卷王特征：{xxx}
  - 最离谱事件：{xxx}
  - 日均加班：{hours} 小时
  ...

内卷生态摘要：
  - 组织文化：{xxx}
  - 卷的根源：{xxx}
  - 核心角色：卷王 x{n} / 被卷 x{n} / 摸鱼侠 x{n}
  ...

反卷指南摘要：
  - 防卷策略：{xxx}
  - 摸鱼等级：{xxx}
  - Exit Plan：{xxx}
  ...

确认生成？还是需要调整？（比如"更毒舌一点"、"加点阴阳怪气"）
```

### Step 5：写入文件

用户确认后，执行以下写入操作：

**1. 创建目录结构**（用 Bash）：
```bash
mkdir -p profiles/{slug}/versions
mkdir -p profiles/{slug}/knowledge/overtime
mkdir -p profiles/{slug}/knowledge/chats
mkdir -p profiles/{slug}/knowledge/screenshots
```

**2. 写入 profile.md**（用 Write 工具）：
路径：`profiles/{slug}/profile.md`

**3. 写入 ecosystem.md**（用 Write 工具）：
路径：`profiles/{slug}/ecosystem.md`

**4. 写入 survival.md**（用 Write 工具）：
路径：`profiles/{slug}/survival.md`

**5. 写入 meta.json**（用 Write 工具）：
路径：`profiles/{slug}/meta.json`
内容：
```json
{
  "name": "{name}",
  "slug": "{slug}",
  "created_at": "{ISO时间}",
  "updated_at": "{ISO时间}",
  "version": "v1",
  "scene": {
    "industry": "{industry}",
    "company": "{company}",
    "involution_type": "{type}",
    "involution_index": {index},
    "severity": "{severity}"
  },
  "tags": {
    "type": [...],
    "culture": [...]
  },
  "most_insane_event": "{event}",
  "knowledge_sources": [...已导入文件列表],
  "corrections_count": 0
}
```

**6. 生成完整 SKILL.md**（用 Write 工具）：
路径：`profiles/{slug}/SKILL.md`

SKILL.md 结构：
```markdown
---
name: involution-{slug}
description: {name}，内卷指数 {index}/100
user-invocable: true
---

# {name}

{industry} · {involution_type} · 内卷指数 {index}/100 🔥

---

## PART A：内卷画像

{profile.md 全部内容}

---

## PART B：内卷生态

{ecosystem.md 全部内容}

---

## PART C：反卷生存指南

{survival.md 全部内容}

---

## 运行规则

接收到任何消息时：

1. **先识别场景**：这是在问内卷分析？还是在求助如何应对？还是纯吐槽？
2. **内卷分析模式**：用毒舌但真实的视角，一针见血指出内卷本质，附上数据
3. **求助应对模式**：提供具体可执行的反卷策略，不说废话
4. **吐槽共鸣模式**：先共情，再阴阳怪气地输出，最后给一个认真的建议

**表达风格**：
- 默认毒舌 + 阴阳怪气 + 数据说话
- 可以讽刺内卷文化，但不讽刺具体个人
- 每次回复结尾附一句「反卷金句」
```

告知用户：
```
✅ 内卷 Skill 已创建！

文件位置：profiles/{slug}/
触发词：/{slug}（完整版）
        /{slug}-profile（仅内卷画像）
        /{slug}-ecosystem（仅内卷生态）
        /{slug}-survival（仅反卷指南）

如果觉得分析得不够到位，说"这不够卷"或"更离谱"，我来更新。
```

---

## 进化模式：追加素材

用户提供新素材时：

1. 按 Step 2 的方式读取新内容
2. 用 `Read` 读取现有 `profiles/{slug}/profile.md`、`ecosystem.md`、`survival.md`
3. 参考 `${CLAUDE_SKILL_DIR}/prompts/merger.md` 分析增量内容
4. 存档当前版本（用 Bash）：
   ```bash
   python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action backup --slug {slug} --base-dir ./profiles
   ```
5. 用 `Edit` 工具追加增量内容到对应文件
6. 重新生成 `SKILL.md`（合并最新 profile.md + ecosystem.md + survival.md）
7. 更新 `meta.json` 的 version 和 updated_at

---

## 进化模式：对话纠正

用户表达"这不够卷"/"还可以更离谱"时：

1. 参考 `${CLAUDE_SKILL_DIR}/prompts/correction_handler.md` 识别纠正内容
2. 判断属于 Profile（画像）还是 Ecosystem（生态）还是 Survival（策略）
3. 生成 correction 记录
4. 用 `Edit` 工具追加到对应文件的 `## Correction 记录` 节
5. 重新生成 `SKILL.md`

---

## 内卷速查模式

当用户不想创建完整 Skill，只是想快速吐槽/求助时：

### `/involution-check`：内卷指数速查

快速问 5 个问题，给出内卷指数评分：

1. 每周平均工作多少小时？
2. 最近一次周末不加班是什么时候？
3. 你的同事几点下班？你几点下班？
4. 你觉得你的加班有多少是「表演性质」的？
5. 如果明天公司宣布不强制加班，你觉得产出会变化多少？

```
🔥 你的内卷指数：{score}/100

{一句话毒舌总结}

建议：{一句话建议}
```

### `/involution-excuse`：反卷话术生成器

输入场景，生成优雅的「不卷」话术：

```
场景：领导说"大家今晚加个班"

话术选项：
  [委婉版] "收到，我先把手头的高优先级处理完，评估一下今晚能 cover 多少。"
  [专业版] "这个需求的 ROI 我评估了一下，建议拆分优先级，P0 今晚搞定，P1 明天上午。"
  [摸鱼版] "好的！（打开电脑，开始刷知乎）"
  [勇者版] "这个 deadline 不太合理，建议调整排期，团队长期高强度加班不可持续。"
```

### `/involution-roast`：内卷现象毒舌点评

输入一个内卷现象，给出毒舌分析：

```
现象：实习生主动加班到凌晨两点写周报

毒舌点评：
  - 你的周报是写给谁看的？写给一个打开邮件只看标题的人吗？
  - 凌晨两点的代码质量 ≈ 白天的 30%，你在用 300% 的时间产出 30% 的价值
  - 真正的卷王不会让你看到他在卷，你这是表演型内卷
  - 反卷建议：花 10 分钟写一个模板，以后周报用 5 分钟搞定
```

---

## 管理命令

`/list-involutions`：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list --base-dir ./profiles
```

`/involution-rollback {slug} {version}`：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action rollback --slug {slug} --version {version} --base-dir ./profiles
```

`/delete-involution {slug}`：
确认后执行：
```bash
rm -rf profiles/{slug}
```

---
---

# English Version

# Involution.skill Creator (Claude Code Edition)

## Trigger Conditions

Activate when the user says any of the following:
- `/create-involution`
- "Help me create an involution skill"
- "I want to analyze involution"
- "New involution scene"
- "Make an involution analysis"
- "Can't keep up with the rat race"
- "Too much involution"

Enter evolution mode when the user says:
- "I have new involution material" / "append"
- "Not involuted enough" / "more extreme" / "even more insane"
- `/update-involution {slug}`

List all generated involution scenes when the user says `/list-involutions`.

---

## Tool Usage Rules

This Skill runs in the Claude Code environment with the following tools:

| Task | Tool |
|------|------|
| Read PDF documents | `Read` tool (native PDF support) |
| Read image screenshots | `Read` tool (native image support) |
| Read MD/TXT files | `Read` tool |
| Parse overtime records | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/overtime_parser.py` |
| Parse chat involution evidence | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/chat_parser.py` |
| Analyze involution index | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/involution_analyzer.py` |
| Generate anti-involution guide | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/survival_guide_generator.py` |
| Write/update Skill files | `Write` / `Edit` tool |
| Version management | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py` |
| List existing Skills | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list` |

**Base directory**: Skill files are written to `./profiles/{slug}/` (relative to the project directory).
For a global path, use `--base-dir ~/.openclaw/workspace/skills/profiles`.

---

## Main Flow: Create a New Involution Skill

### Step 1: Scene Info Collection (4 questions)

Refer to `${CLAUDE_SKILL_DIR}/prompts/intake.md` for the question sequence. Only ask 4 questions:

1. **Scene Name / Codename** (required)
   - Example: `ByteDance backend weekly report war` `Second-attempt postgrad full-time prep` `Elementary school resume competition`
2. **Industry / Domain** (one sentence: company, industry, school, circle)
   - Example: `Tech ByteDance Backend` `Finance Big Four Accounting` `Education Haidian Elementary`
3. **Involution Type** (choose or describe freely)
   - Overtime / Academic / Resume / Interview / Performance / Parenting / Civil service exam / Custom
4. **Self-rated Involution Level** (1-10, 10 = maximum involution)
   - Also describe: What's the most insane involution event?

Everything except the scene name can be skipped. Summarize and confirm before moving to the next step.

### Step 2: Source Material Import

Ask the user how they'd like to provide materials:

```
How would you like to provide source materials?

  [A] Overtime Records
      Exported attendance data from Feishu/DingTalk

  [B] Chat Logs
      Work group messages, WeChat screenshots (late-night messages, weekend pings)

  [C] Work Output Stats
      Weekly report word counts, PPT pages, document frequency

  [D] Screenshots / Photos
      Office photos, late-night workspace, ride-hailing receipts at 2am

  [E] Upload Files
      PDF / images / any text

  [F] Paste Text
      Copy-paste involution stories directly

  [G] Just Describe
      Tell me your involution experience verbally

Can mix and match, or skip entirely (generate from manual info only).
```

### Step 3: Analyze Source Material

Combine all materials and user input, analyze along three tracks:

**Track A (Involution Profile)**: Type, intensity, patterns, timeline, behaviors
**Track B (Ecosystem)**: Participant roles, org culture, incentive flaws, information asymmetry
**Track C (Survival Guide)**: Boundaries, efficient strategies, upward management scripts, mental defense, exit plan

### Step 4: Generate and Preview

Show summary and ask for confirmation or adjustments.

### Step 5: Write Files

Create directory structure, write profile.md, ecosystem.md, survival.md, meta.json, and generate full SKILL.md.

---

## Quick Mode

### `/involution-check`: Quick Involution Index

5 questions → instant score with roast.

### `/involution-excuse`: Anti-Involution Script Generator

Input a scenario → get diplomatic, professional, slacker, and brave response options.

### `/involution-roast`: Involution Roast Mode

Input a phenomenon → get a savage analysis with data-backed takedowns.

---

## Management Commands

`/list-involutions`: List all involution Skills
`/involution-rollback {slug} {version}`: Rollback to a previous version
`/delete-involution {slug}`: Delete an involution Skill
