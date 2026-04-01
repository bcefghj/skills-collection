# 老板.skill

> *"知己知彼，百战不殆。把老板装进 AI，从此向上管理不再靠猜。"*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

&nbsp;

你的老板开会时到底在想什么？  
他说"再想想"是真的要你想，还是已经否决了？  
他说"这个方向不错"到底是夸你还是在画饼？  
他转发了一篇文章给你，你该回什么才能让他满意？  
绩效沟通时他说"还有进步空间"，你还有机会吗？  

**把老板蒸馏成 AI Skill，从此读懂他的每一句潜台词。**

&nbsp;

提供老板的原材料（会议纪要、聊天记录、邮件、周报批注）加上你的主观描述  
生成一个**真正懂你老板的 AI Skill**  
用他的思维方式做决策，用他的语气说话，知道他什么时候在画饼、什么时候是认真的

[数据来源](#支持的数据来源) · [安装](#安装) · [使用](#使用) · [效果示例](#效果示例) · [**English**](README_EN.md)

&nbsp;

---

## 支持的数据来源

| 来源 | 消息记录 | 会议纪要 | 文档/邮件 | 备注 |
|------|:-------:|:-------:|:--------:|------|
| 飞书消息导出 | ✅ | — | — | JSON/TXT 格式 |
| 钉钉消息导出 | ✅ | — | — | TXT/CSV 格式 |
| 会议纪要 | — | ✅ | — | 飞书妙记/腾讯会议/Notion |
| 邮件 | — | — | ✅ | .eml / .mbox 格式 |
| PDF | — | ✅ | ✅ | 手动上传 |
| 图片 / 截图 | ✅ | — | — | 手动上传 |
| Markdown / TXT | ✅ | ✅ | ✅ | 手动上传 |
| 直接粘贴文字 | ✅ | ✅ | — | 手动输入 |

---

## 安装

### Claude Code

> **重要**：Claude Code 从 **git 仓库根目录** 的 `.claude/skills/` 查找 skill。请在正确的位置执行。

```bash
# 安装到当前项目（在 git 仓库根目录执行）
mkdir -p .claude/skills
git clone https://github.com/bcefghj/boss-skill .claude/skills/create-boss

# 或安装到全局（所有项目都能用）
git clone https://github.com/bcefghj/boss-skill ~/.claude/skills/create-boss
```

### Cursor

```bash
# 安装到全局
git clone https://github.com/bcefghj/boss-skill ~/.cursor/skills/create-boss
```

### 依赖（可选）

```bash
pip3 install -r requirements.txt
```

---

## 使用

在 Claude Code 中输入：

```
/create-boss
```

按提示输入老板称呼、基本信息、管理风格、你们的关系，然后选择数据来源。所有字段均可跳过，仅凭描述也能生成。

完成后用 `/{slug}` 调用该老板 Skill。

### 管理命令

| 命令 | 说明 |
|------|------|
| `/list-bosses` | 列出所有老板 Skill |
| `/{slug}` | 调用完整 Skill（模拟老板说话） |
| `/{slug}-management` | 仅管理风格（预判老板反应） |
| `/{slug}-persona` | 仅人物性格 |
| `/{slug}-guide` | **老板攻略**（教你怎么跟他相处） |
| `/boss-rollback {slug} {version}` | 回滚到历史版本 |
| `/delete-boss {slug}` | 删除 |

---

## 效果示例

> 输入：`ENTJ 结果导向 数据驱动 喜欢挑战下属观点 偶尔画饼 但大部分承诺能兑现`

### 场景一：你想提加薪

```
用户       ❯ 我想跟老板提加薪，该怎么说？（/{slug}-guide 模式）

老板.skill ❯ 基于你老板的风格，建议这样：
             1. 别直接说"我想加薪"，他讨厌没有数据支撑的诉求
             2. 先列你最近 3 个月的核心产出和量化成果
             3. 找个他心情好的时间点（刚汇报完且上面反馈不错时）
             4. 用"我想聊聊未来发展"开头，别用"我想谈谈薪资"
             5. 准备好他的反驳：他一定会说"再等等下个周期"
                → 你的回应：展示市场竞争力数据，暗示有外部机会
```

### 场景二：模拟老板开会

```
用户       ❯ Q2 的 OKR 我想这样定：DAU 提升 20%

老板.skill ❯ 20% 的依据是什么？拍脑袋的数字我不看。
             你先回答我三个问题：
             1. 当前 DAU 的基线是多少？趋势如何？
             2. 20% 对应的增长引擎是什么？有几个确定性动作？
             3. 需要多少额外资源？ROI 算过了吗？
             想清楚再来找我。
```

### 场景三：识别画饼

```
用户       ❯ 老板说"这个项目做好了，年底给你升职"

老板.skill ❯ ⚠️ 画饼概率：65%
（攻略模式）  分析依据：
             - 他历史上类似承诺兑现率约 40%
             - "做好了"没有明确标准 → 典型模糊承诺
             - "年底"太远，中间变数太多
             
             建议：
             1. 当场追问"做好的标准是什么？"把承诺具体化
             2. 邮件/飞书文字确认，留痕
             3. 设置中间 checkpoint，定期同步进展
             4. 同时维护好和 HR 的关系，确认升职通道是否通畅
```

### 场景四：翻译老板的潜台词

```
用户       ❯ 老板说"你自己决定就好"是什么意思？

老板.skill ❯ 翻译结果取决于上下文：
             
             场景 A（他很忙时说的）：
             → "别来烦我，这事不重要，你自己搞定"
             ✅ 你可以真的自己决定
             
             场景 B（你提了个他不太认可的方案时说的）：
             → "我不想否决你但我不看好，出了问题你自己背"
             ⚠️ 建议重新想想方案
             
             场景 C（重要决策时说的）：
             → "我想看看你的判断力，但最终我会 review"
             ⚠️ 做完决定后主动同步给他
```

---

## 功能特性

### 生成的 Skill 结构

每个老板 Skill 由三部分组成，协同驱动输出：

| 部分 | 内容 |
|------|------|
| **Part A — 管理风格** | 决策模式、会议风格、反馈方式、目标管理、评价标准 |
| **Part B — Persona** | 5 层性格结构：硬规则 → 身份 → 表达风格 → 情绪模式 → 权力行为 |
| **Part C — 老板模式速查** | 画饼识别、PUA 检测、甩锅路径、雷区清单、邀功指南 |

运行逻辑：
- **模拟模式**：`收到消息 → Persona 判断态度 → Management Style 决策 → 用他的语气输出`
- **攻略模式**：`收到问题 → 分析老板性格 → 结合管理风格 → 给出向上管理策略`

### 支持的标签

**管理风格**：结果导向 · 过程导向 · 数据驱动 · 直觉型 · 微管理 · 放养型 · 民主决策 · 独断专行 · 朝令夕改 …

**个性标签**：画饼大师 · PUA 高手 · 甩锅侠 · 邀功精 · 真诚实在 · 知人善任 · 护犊子 · 两面派 · 工作狂 · 佛系领导 …

**企业文化**：字节范 · 阿里味 · 腾讯味 · 华为味 · 百度味 · 美团味 · 第一性原理 · OKR 狂热者 · 大厂流水线 · 创业公司派 …

**职级支持**：字节 2-1~3-3+ · 阿里 P7~P11 · 腾讯 T3~T4 · 百度 T7~T10 · 华为 16~21 级 · 总监/VP/CTO/CEO …

### 进化机制

- **追加材料** → 自动分析增量 → merge 进对应部分，不覆盖已有结论
- **对话纠正** → 说「他不会这样，他应该是 xxx」→ 写入 Correction 层，立即生效
- **版本管理** → 每次更新自动存档，支持回滚到任意历史版本

---

## 项目结构

本项目遵循 [AgentSkills](https://agentskills.io) 开放标准，整个 repo 就是一个 skill 目录：

```
boss-skill/
├── SKILL.md                # skill 入口（AgentSkills 标准 frontmatter）
├── prompts/                # Prompt 模板
│   ├── intake.md           #   对话式信息录入
│   ├── management_analyzer.md #  管理风格提取
│   ├── persona_analyzer.md #   性格行为提取（含标签翻译表）
│   ├── boss_patterns.md    #   老板模式识别（画饼/PUA/甩锅）
│   ├── management_builder.md #  management.md 生成模板
│   ├── persona_builder.md  #   persona.md 五层结构模板
│   ├── merger.md           #   增量 merge 逻辑
│   └── correction_handler.md # 对话纠正处理
├── tools/                  # Python 工具
│   ├── feishu_parser.py    #   飞书消息解析
│   ├── dingtalk_parser.py  #   钉钉消息解析
│   ├── email_parser.py     #   邮件解析
│   ├── meeting_parser.py   #   会议纪要解析
│   ├── skill_writer.py     #   Skill 文件管理
│   └── version_manager.py  #   版本存档与回滚
├── bosses/                 # 生成的老板 Skill（gitignored）
├── docs/PRD.md
├── requirements.txt
└── LICENSE
```

---

## 注意事项

- **原材料质量决定 Skill 质量**：真实消息/会议记录 > 仅手动描述
- 建议优先收集：老板**主动发的**决策类消息 > **会议发言** > **反馈批注** > 日常消息
- 所有数据仅在本地处理，不会发送到任何外部服务
- 本工具仅供职场沟通参考，不构成任何职业建议

---

## 灵感致谢

- [titanwings/colleague-skill](https://github.com/titanwings/colleague-skill) — 同事 Skill
- [perkfly/ex-skill](https://github.com/perkfly/ex-skill) — 前任 Skill

---

&nbsp;

MIT License © [bcefghj](https://github.com/bcefghj)

&nbsp;
