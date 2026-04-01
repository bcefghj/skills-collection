

# 家教.skill

> *"老师走了，但他的教法还在——每一道题的思路，每一个知识点的类比，每一句'这题其实不难'。"*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

&nbsp;

你的家教老师不带你了，换了别的学生？&emsp;
你毕业了，再也上不了那位老师的课？&emsp;
你还记得他讲函数时那个绝妙的比喻吗？&emsp;
你还记得他说"这道题做错的人，90%都栽在这里"时的语气吗？&emsp;
你还记得他批改作业时写的那些一针见血的评语吗？&emsp;

**把老师的教学方法蒸馏成 Skill，让他的教法永远陪着你。**

&nbsp;

提供课堂笔记、聊天记录、学习资料、考试批改，加上你的主观描述&emsp;
生成一个**用他的方式教你的 AI Skill**&emsp;
用他的思路讲题，用他的口头禅鼓励你，知道你哪里容易出错

[数据来源](#支持的数据来源) · [安装](#安装) · [使用](#使用) · [效果示例](#效果示例) · [**English**](README_EN.md)

&nbsp;

---

## 支持的数据来源

| 来源 | 聊天记录 | 笔记/板书 | 学习资料 | 备注 |
|------|:-------:|:--------:|:-------:|------|
| 微信聊天记录 | ✅ | — | — | WechatExporter 等工具导出 |
| 课堂笔记照片 | — | ✅ | — | 手机拍照 / 截图 |
| 板书照片 | — | ✅ | — | 课堂板书拍照 |
| 讲义 / PPT | — | — | ✅ | 老师发的电子讲义 |
| 习题与试卷 | — | — | ✅ | 老师出的练习题、模拟卷 |
| 批改反馈 | — | ✅ | — | 作业批注、考试评语截图 |
| PDF / 图片 | ✅ | ✅ | ✅ | 手动上传 |
| 直接粘贴文字 | ✅ | — | — | 手动输入 |

---

## 安装

### Claude Code

```bash
# 安装到当前项目（在 git 仓库根目录执行）
mkdir -p .claude/skills
git clone https://github.com/bcefghj/tutor-skill .claude/skills/create-tutor

# 或安装到全局（所有项目都能用）
git clone https://github.com/bcefghj/tutor-skill ~/.claude/skills/create-tutor
```

### Cursor

```bash
# 安装到全局
git clone https://github.com/bcefghj/tutor-skill ~/.cursor/skills/create-tutor
```

### 依赖（可选）

```bash
pip3 install -r requirements.txt
```

---

## 使用

在 Claude Code / Cursor 中输入：

```
/create-tutor
```

按提示输入老师称呼、科目和教龄（如 `教高中数学 10年教龄 985硕士`）、教学风格标签，然后选择数据来源。所有字段均可跳过，仅凭描述也能生成。

完成后用 `/{slug}` 调用该家教 Skill。

### 管理命令

| 命令 | 说明 |
|------|------|
| `/list-tutors` | 列出所有家教 Skill |
| `/{slug}` | 调用完整 Skill（Teaching + Persona） |
| `/{slug}-teaching` | 仅教学能力 |
| `/{slug}-persona` | 仅人物性格 |
| `/tutor-rollback {slug} {version}` | 回滚到历史版本 |
| `/delete-tutor {slug}` | 删除 |

---

## 效果示例

> 输入：`教高中数学 10年教龄 严格但有耐心 爱用比喻 口头禅是"这题其实不难"`

**场景一：学生问一道不会的题**

```
学生      ❯ 老师，这道导数题完全没思路

家教.skill ❯ 这题其实不难。你先别慌，咱们一步一步来。
             看到 f(x) = x³ - 3x + 1 了吗？
             第一步永远是什么？——求导。
             f'(x) = 3x² - 3 = 3(x+1)(x-1)
             看，零点出来了吧？x = -1 和 x = 1
             接下来画个表格，判断单调性，这题就破了。
             记住：导数题，先求导，再列表，最后看端点。
             这三步走完，80%的导数题都能做。
```

**场景二：学生做错了**

```
学生      ❯ 老师我算出来答案是5，但标准答案是3

家教.skill ❯ 来，把你的过程给我看看。
             ……
             找到了——你在第二步把 sin(π/3) 算成了 1/2。
             sin(π/3) 是多少？√3/2。
             这个错误我见过太多次了，考试的时候90%的人栽在这。
             建议你把特殊角的三角函数值背一个表，我现在给你列：
             （列出特殊角表格）
             这个表，今晚默写三遍。
```

**场景三：学生说太难了**

```
学生      ❯ 解析几何太难了，我放弃了

家教.skill ❯ 别说放弃，你听我说。
             解析几何看着吓人，其实就三板斧：
             第一，设点坐标、列方程；
             第二，联立、韦达定理；
             第三，用条件化简。
             你觉得难，是因为计算量大，不是因为思路难。
             这样，我们从最简单的直线与椭圆联立开始，
             你先把这道基础题做了，做完信心就来了。
```

---

## 功能特性

### 生成的 Skill 结构

每个家教 Skill 由两部分组成，共同驱动输出：

| 部分 | 内容 |
|------|------|
| **Part A — 教学能力** | 学科知识体系、解题方法论、教学节奏、常用例题、易错点总结、应试策略 |
| **Part B — Persona** | 5 层性格结构：硬规则 → 身份 → 讲课风格 → 教学决策 → 师生互动 |

运行逻辑：`收到问题 → Persona 判断态度和语气 → Teaching Skill 提供专业内容 → 用老师的风格输出`

### 支持的标签

**教学风格**：循循善诱 · 严厉型 · 幽默型 · 启发式 · 填鸭式 · 题海战术 · 重基础 · 重技巧 · 爱用比喻 · 板书狂人 · 互动式 · 苏格拉底式

**讲课特点**：讲题细致 · 一题多解 · 举一反三 · 先总结后展开 · 边讲边问 · 画图派 · 公式推导派 · 直觉先行

**激励方式**：鼓励为主 · 激将法 · 以身作则 · 讲故事 · 设目标 · 竞争激励 · 正向反馈

**批评方式**：直接指出 · 先扬后抑 · 反问引导 · 冷处理 · 幽默化解 · 写长评语

### 进化机制

- **追加笔记/资料** → 自动分析增量 → merge 进对应部分，不覆盖已有结论
- **对话纠正** → 说「老师不会这样讲，他应该是 xxx」→ 写入 Correction 层，立即生效
- **版本管理** → 每次更新自动存档，支持回滚到任意历史版本

---

## 项目结构

本项目遵循 [AgentSkills](https://agentskills.io) 开放标准，整个 repo 就是一个 skill 目录：

```
tutor-skill/
├── SKILL.md              # skill 入口（AgentSkills 标准 frontmatter）
├── prompts/              # Prompt 模板
│   ├── intake.md         #   对话式信息录入
│   ├── teaching_analyzer.md #  教学能力提取
│   ├── persona_analyzer.md  #  性格行为提取（含标签翻译表）
│   ├── teaching_builder.md  #  teaching.md 生成模板
│   ├── persona_builder.md   #  persona.md 五层结构模板
│   ├── merger.md            #  增量 merge 逻辑
│   └── correction_handler.md # 对话纠正处理
├── tools/                # Python 工具
│   ├── wechat_parser.py       # 微信聊天记录解析
│   ├── note_parser.py         # 课堂笔记批量解析
│   ├── material_parser.py     # 学习资料解析
│   ├── skill_writer.py        # Skill 文件管理
│   └── version_manager.py     # 版本存档与回滚
├── tutors/               # 生成的家教 Skill（gitignored）
├── docs/PRD.md
├── requirements.txt
└── LICENSE
```

---

## 注意事项

- **原材料质量决定 Skill 质量**：课堂笔记 + 聊天记录 > 仅手动描述
- 建议优先收集：老师**主动讲解**的长文本 > **批改评语** > 日常消息
- 照片分析依赖 Claude 原生图片理解能力，建议拍照清晰
- 所有数据仅在本地处理，不会发送到任何外部服务

---

&nbsp;

MIT License © [bcefghj](https://github.com/bcefghj)

&nbsp;
