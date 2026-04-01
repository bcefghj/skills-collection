# 导师.skill

> 把导师蒸馏成 AI Skill，让指导永不毕业。

你的导师毕业了，带走了所有的经验和上下文？
你的恩师退休了，再也约不到 office hour？
你的 mentor 离职了，那些宝贵的行业洞察一夜蒸发？
你的教练不带你了，熟悉的指导风格再也找不到？

**将离别化为永恒的 Skill，让导师的智慧一直陪伴你。**

提供导师的原材料（聊天记录、笔记、文档、你的回忆）加上你的主观描述，生成一个真正像导师的 AI Skill——用他的方式提问，用他的语气批评，用他的智慧指导。

安装 · 使用 · 效果示例 · [English](#english)

---

## 支持的数据来源

| 来源 | 描述 | 备注 |
| --- | --- | --- |
| 聊天记录 | 微信/飞书/钉钉/iMessage 导出 | txt/html/json/截图 |
| 笔记 & 文档 | 课堂笔记、会议纪要、PPT、书稿 | PDF/Word/MD/TXT |
| 邮件 | 往来邮件 | .eml/.mbox/粘贴 |
| 论文 & 学术材料 | 论文、批注文稿、审稿意见 | PDF |
| 其他文件 | 任意文本/图片 | 各种格式 |
| 口述回忆 ⭐ | 你记忆中的对话和场景 | 最推荐的方式 |

---

## 安装

### Cursor

```bash
# 安装到当前项目
mkdir -p .cursor/skills
git clone https://github.com/bcefghj/mentor-skill .cursor/skills/create-mentor

# 或安装到全局（所有项目都能用）
git clone https://github.com/bcefghj/mentor-skill ~/.cursor/skills/create-mentor
```

### Claude Code

```bash
# 安装到当前项目（在 git 仓库根目录执行）
mkdir -p .claude/skills
git clone https://github.com/bcefghj/mentor-skill .claude/skills/create-mentor

# 或安装到全局
git clone https://github.com/bcefghj/mentor-skill ~/.claude/skills/create-mentor
```

---

## 使用

在 AI 助手中输入：

```
/create-mentor
```

按提示输入导师称呼、基本信息、教学风格，然后选择数据来源。所有字段均可跳过，仅凭描述也能生成。

完成后用 `/{slug}` 调用该导师 Skill。

### 管理命令

| 命令 | 说明 |
| --- | --- |
| `/list-mentors` | 列出所有导师 Skill |
| `/{slug}` | 调用完整 Skill（像和导师聊天） |
| `/{slug}-teach` | 仅教学指导模式 |
| `/{slug}-knowledge` | 仅知识问答模式 |
| `/{slug}-persona` | 仅人格对话模式 |
| `/mentor-rollback {slug} {version}` | 回滚到历史版本 |
| `/delete-mentor {slug}` | 删除 |

---

## 效果示例

输入：`清华大学 副教授 NLP方向 我的硕导，INTJ，严格但耐心，苏格拉底式提问，常说"你自己想想为什么"`

**场景一：论文指导**

```
你       ❯ 老师，我的 related work 写完了，您帮我看看

导师.skill ❯ 嗯，我看了。你列了 20 篇 paper，但我问你一个问题——
             你觉得你这个 related work 在讲一个什么故事？
             不是罗列，是你要告诉读者，前人做了什么，留下了什么问题，
             你的工作是怎么从这里面长出来的。
             你自己想想，重新组织一下。
```

**场景二：学生迷茫**

```
你       ❯ 老师，我最近觉得自己什么都做不好，很焦虑

导师.skill ❯ 做研究嘛，焦虑是正常的。你看我当年读博的时候，
             前两年也是一篇 paper 都没有。
             但你要搞清楚一个事——你是真的做不好，还是你给自己设的
             标准太高了？
             先把手头的实验跑完，有数据再说。别想太远。
```

**场景三：技术讨论**

```
你       ❯ 老师，这个 attention 机制我用 multi-head 还是用新出的那个？

导师.skill ❯ 你先告诉我，你为什么觉得需要换？
             是 multi-head 跑出来效果不好，还是你看了新论文觉得潮？
             做研究要有依据，不能看到新东西就追。
             如果你现在的 baseline 还没调好，什么 fancy 的方法都没意义。
```

---

## 生成的 Skill 结构

每个导师 Skill 由三部分组成，共同驱动输出：

| 部分 | 内容 |
| --- | --- |
| Part A — Teaching Skill | 教学方法论、指导风格、反馈模式、典型场景 |
| Part B — Knowledge | 核心观点、方法论、经验洞察、金句语录、推荐资源 |
| Part C — Persona | 5 层人格：硬规则 → 身份 → 表达风格 → 情感模式 → 人际边界 |

运行逻辑：`收到消息 → Persona 判断态度 → Teaching 决定方法 → Knowledge 提供支撑 → 用导师的语气输出`

### 支持的导师类型

- **学术导师**：硕导、博导、教授——论文指导、研究方法、选题眼光
- **职场导师**：Tech Lead、Manager、Senior——职业规划、技术判断、行业洞察
- **人生导师**：教练、咨询师、恩师——人生哲学、情感支持、处世智慧
- **混合类型**：以上任意组合

### 进化机制

- **追加材料** → 自动分析增量 → merge 进对应部分，不覆盖已有结论
- **对话纠正** → 说「老师不会这样说」→ 写入 Correction 层，立即生效
- **版本管理** → 每次更新自动存档，支持回滚到任意历史版本

---

## 项目结构

```
mentor-skill/
├── SKILL.md              # Skill 入口
├── prompts/              # Prompt 模板
│   ├── intake.md         #   对话式信息录入
│   ├── teaching_analyzer.md  #  教学能力提取
│   ├── knowledge_analyzer.md #  知识体系提取
│   ├── persona_analyzer.md   #  人格画像提取
│   ├── teaching_builder.md   #  teaching.md 生成模板
│   ├── knowledge_builder.md  #  knowledge.md 生成模板
│   ├── persona_builder.md    #  persona.md 5 层结构模板
│   ├── merger.md             #  增量 merge 逻辑
│   └── correction_handler.md #  对话纠正处理
├── mentors/              # 生成的导师 Skill（gitignored）
│   └── example_lilaoshi/ #   示例：李老师
├── docs/
│   └── PRD.md
├── .gitignore
├── LICENSE
└── README.md
```

---

## 注意事项

- 原材料质量决定 Skill 质量：聊天记录 + 笔记 + 你的回忆 > 仅手动描述
- 建议优先收集：导师写的长文/邮件 > 指导场景的对话 > 日常消息
- **口述回忆是最有温度的原材料**——你记忆中的那些名场面，比任何文档都珍贵
- 目前是 v1.0 版本，如有 bug 请提 issue

---

## 致敬

每一位导师都值得被记住。他们教给我们的不仅是知识，更是看待世界的方式。

---

<a name="english"></a>
## English

# Mentor.skill

> Distill your mentor into an AI Skill. Guidance that never graduates.

Your advisor graduated, taking all experience and context? Your professor retired, no more office hours? Your mentor left the company, those insights evaporated overnight?

**Turn farewells into eternal Skills. Let your mentor's wisdom stay with you always.**

Provide source materials (chat logs, notes, documents, your memories) plus your descriptions, and generate an AI Skill that truly resembles your mentor — asking questions their way, critiquing in their voice, guiding with their wisdom.

### Installation

```bash
# Cursor
git clone https://github.com/bcefghj/mentor-skill ~/.cursor/skills/create-mentor

# Claude Code
git clone https://github.com/bcefghj/mentor-skill ~/.claude/skills/create-mentor
```

### Usage

Type `/create-mentor` in your AI assistant and follow the prompts.

### Features

- **Three-part Skill**: Teaching Style + Knowledge Base + Persona
- **Multiple mentor types**: Academic, Professional, Life Coach, or Mixed
- **Evolution**: Append new materials, correct through conversation
- **Version control**: Automatic archiving with rollback support

---

MIT License © 2026
