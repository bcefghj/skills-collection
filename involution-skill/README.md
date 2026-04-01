

# 内卷.skill

> *"你不卷，有的是人卷。你不加班，有的是人加班。你不来，有的是人来。但你走了之后，活还是那些活。"*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

&nbsp;

你的团队开始比谁下班晚了？🕐
你的周报从一页变成了五页？📝
你的同事开始用「思维导图 + 甘特图 + 数据看板」写日报？📊
实习生凌晨两点还在提 commit，就为了让 leader 看到那个绿点？🟢
明明知道卷了也没用，但不卷又怕被淘汰？😰

**把内卷蒸馏成 Skill，用魔法打败魔法。**

&nbsp;

提供你的内卷素材（加班记录、聊天截图、周报、打卡数据）或直接口述经历
生成一份**一针见血的内卷分析报告 + 反卷生存指南**
用数据揭穿内卷本质，用毒舌戳破表演型努力，给你真正有用的建议

[数据来源](#支持的数据来源) · [安装](#安装) · [使用](#使用) · [效果示例](#效果示例) · [详细安装说明](INSTALL.md) · [**English**](README_EN.md)

&nbsp;

---

## 支持的数据来源

| 来源 | 加班分析 | 内卷证据 | 产出统计 | 备注 |
|------|:-------:|:-------:|:-------:|------|
| 飞书/钉钉考勤导出 | ✅ | ✅ | — | CSV/Excel 格式 |
| 微信工作群截图 | — | ✅ | — | 深夜消息、周末消息 |
| Git commit 记录 | ✅ | ✅ | ✅ | 自动分析提交时间分布 |
| 周报/日报文档 | — | ✅ | ✅ | 字数膨胀趋势分析 |
| 打车记录截图 | ✅ | ✅ | — | 凌晨打车 = 加班铁证 |
| OKR / KPI 文档 | — | ✅ | ✅ | 分析目标合理性 |
| PDF / 图片 | — | ✅ | — | 手动上传 |
| 直接粘贴 / 口述 | — | ✅ | — | 手动输入 |

---

## 安装

### Claude Code

> **重要**：Claude Code 从 **git 仓库根目录** 的 `.claude/skills/` 查找 skill。请在正确的位置执行。

```bash
# 安装到当前项目（在 git 仓库根目录执行）
mkdir -p .claude/skills
git clone https://github.com/bcefghj/involution-skill .claude/skills/create-involution

# 或安装到全局（所有项目都能用）
git clone https://github.com/bcefghj/involution-skill ~/.claude/skills/create-involution
```

### Cursor

```bash
# 安装到全局 Cursor skills 目录
git clone https://github.com/bcefghj/involution-skill ~/.cursor/skills/create-involution
```

### OpenClaw

```bash
git clone https://github.com/bcefghj/involution-skill ~/.openclaw/workspace/skills/create-involution
```

### 依赖（可选）

```bash
pip3 install -r requirements.txt
```

---

## 使用

在 Claude Code / Cursor 中输入：

```
/create-involution
```

按提示输入内卷场景名称、行业领域、内卷类型，然后选择数据来源。所有字段均可跳过，仅凭描述也能生成。

完成后用 `/{slug}` 调用该内卷场景 Skill。

### 快捷命令

| 命令 | 说明 |
|------|------|
| `/create-involution` | 创建完整内卷分析 Skill |
| `/involution-check` | 内卷指数速查（5 题评分） |
| `/involution-excuse` | 反卷话术生成器 |
| `/involution-roast` | 内卷现象毒舌点评 |
| `/list-involutions` | 列出所有内卷 Skill |

### 管理命令

| 命令 | 说明 |
|------|------|
| `/{slug}` | 调用完整 Skill |
| `/{slug}-profile` | 仅内卷画像 |
| `/{slug}-ecosystem` | 仅内卷生态 |
| `/{slug}-survival` | 仅反卷指南 |
| `/involution-rollback {slug} {version}` | 回滚到历史版本 |
| `/delete-involution {slug}` | 删除 |

---

## 效果示例

> 输入：`互联网 字节跳动 后端，加班内卷，9 分，最离谱的是组里有人把午饭时间压缩到 15 分钟`

**场景一：内卷分析**

```
用户        ❯ 帮我分析一下我们组的内卷情况

内卷.skill  ❯ 🔥 内卷指数：87/100（重度内卷）

              你们组的内卷特征：
              - 「午饭 15 分钟」→ 这不是效率，这是胃病预定
              - 后端组加班 = 别人的 bug + 自己的 feature + 不存在的需求
              - 字节味浓度：★★★★★（OKR 写得比代码还长）

              根本原因：末位淘汰 + 领导以工时评估态度 = 全员表演型加班

              💬 反卷金句：「你以为你在卷，其实你在帮公司省空调费。」
```

**场景二：反卷话术**

```
用户        ❯ 领导让我周末 on-call，怎么优雅拒绝

内卷.skill  ❯ 话术选项：

              [委婉版] "这周末有个之前约好的事情，我把文档和 runbook 同步一下，
                        确保其他同学也能 handle。"

              [专业版] "建议建立 on-call 轮值制度，单人长期 on-call 不可持续，
                        也影响响应质量。我可以帮忙起草轮值方案。"

              [摸鱼版] "好的收到！（设置手机静音，打开 Steam）"

              [勇者版] "周末 on-call 应该有对应的调休或补贴，这个咱们对齐一下？"
```

**场景三：内卷毒舌**

```
用户        ❯ 我们组有个实习生，每天发朋友圈打卡加班到凌晨

内卷.skill  ❯ 经典「表演型内卷」，让我来解剖一下：

              📊 数据分析：
              - 凌晨代码质量 ≈ 白天的 30%（有研究数据的）
              - 发朋友圈的时间 > 实际写代码的时间（概率 > 80%）
              - 这条朋友圈的目标受众：leader（占比 100%）

              🎭 本质：
              他不是在加班，他是在「直播加班」。
              真正的卷王从不让你知道他在卷。

              💡 建议（给这位实习生）：
              少发朋友圈，多写单元测试。leader 看的是 output，不是你的朋友圈。

              💬 反卷金句：「你的朋友圈感动了所有人，除了你的代码。」
```

---

## 功能特性

### 生成的 Skill 结构

每个内卷 Skill 由三部分组成：

| 部分 | 内容 |
|------|------|
| **Part A — 内卷画像** | 内卷类型、烈度指数、行为模式、时间线、卷王档案 |
| **Part B — 内卷生态** | 参与者角色分析、组织文化画像、制度缺陷、根因分析 |
| **Part C — 反卷指南** | 边界设定、高效策略、话术库、心理防线、Exit Plan |

运行逻辑：`识别场景 → 画像分析 → 生态解读 → 给出反卷策略 → 附毒舌金句`

### 内卷类型标签

**职场**：996 · 大小周 · 表演型加班 · 周报内卷 · 绩效内卷 · 向上管理内卷 · 面试八股文 · 简历注水 · PPT 内卷

**学业**：考研 · 考公 · 保研 · GPA 内卷 · 论文内卷 · 实习内卷 · 竞赛内卷

**生活**：鸡娃 · 学区房 · 彩礼 · 婚礼 · 朋友圈 · 旅游打卡 · 健身打卡

**行业**：互联网 · 金融 · 咨询 · 教育 · 医疗 · 公务员 · 国企

### 角色分类

| 角色 | 特征 | 口头禅 |
|------|------|--------|
| 🏆 卷王 | 主动卷，享受过程 | "我觉得还可以优化" |
| 😫 被卷 | 被迫卷，痛苦不堪 | "不是我想卷，是不卷不行" |
| 🐟 摸鱼侠 | 看破红尘，精神离职 | "差不多得了" |
| 🎭 表演家 | 假装在卷 | "辛苦了！（已下班在家发的）" |
| 👑 精神领袖 | 不卷但能号召别人卷 | "年轻人要有狼性" |

### 进化机制

- **追加素材** → 自动分析增量 → merge 进对应部分，不覆盖已有结论
- **对话纠正** → 说「这不够卷，其实更离谱的是 xxx」→ 写入 Correction 层，立即生效
- **版本管理** → 每次更新自动存档，支持回滚到任意历史版本

---

## 项目结构

本项目遵循 [AgentSkills](https://agentskills.io) 开放标准，整个 repo 就是一个 skill 目录：

```
involution-skill/
├── SKILL.md              # skill 入口（官方 frontmatter）
├── prompts/              # Prompt 模板
│   ├── intake.md         #   对话式信息录入
│   ├── involution_analyzer.md #  内卷画像提取
│   ├── ecosystem_analyzer.md  #  内卷生态分析
│   ├── profile_builder.md     #  profile.md 生成模板
│   ├── ecosystem_builder.md   #  ecosystem.md 生成模板
│   ├── survival_builder.md    #  反卷指南生成模板
│   ├── merger.md              #  增量 merge 逻辑
│   └── correction_handler.md  #  对话纠正处理
├── tools/                # Python 工具
│   ├── overtime_parser.py        # 加班记录解析
│   ├── chat_parser.py            # 聊天记录内卷信号检测
│   ├── involution_analyzer.py    # 内卷指数计算
│   ├── survival_guide_generator.py # 反卷指南生成
│   ├── skill_writer.py           # Skill 文件管理
│   └── version_manager.py        # 版本存档与回滚
├── profiles/             # 生成的内卷 Skill（gitignored）
├── docs/
├── requirements.txt
└── LICENSE
```

---

## 注意事项

- **素材质量决定分析质量**：真实数据（考勤记录 + 聊天截图）> 仅口述
- 建议优先收集：**加班打卡记录** > **深夜工作消息截图** > **周报对比** > 口头描述
- 本工具旨在帮助识别和应对不健康的内卷文化，不鼓励任何形式的躺平或消极怠工
- 内卷的根源是结构性的，反卷的关键是**提高单位时间的产出价值**，而不是比谁更能耗
- 所有数据仅在本地处理，不会发送到任何外部服务

---

## Star History

<a href="https://star-history.com/#bcefghj/involution-skill">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=bcefghj/involution-skill&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=bcefghj/involution-skill&type=Date" />
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=bcefghj/involution-skill&type=Date" />
  </picture>
</a>

---

&nbsp;

MIT License © [bcefghj](https://github.com/bcefghj)

&nbsp;
