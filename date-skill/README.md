

# 约会.skill

> *"不是教你套路，是帮你读懂ta。"*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

&nbsp;

ta的朋友圈点赞了，但你不知道该不该私聊？&emsp;
聊了三天突然不回了，是忙还是没兴趣？&emsp;
第一次约会选哪里，聊什么，什么时候该牵手？&emsp;
暧昧了两个月，到底该不该表白？&emsp;

**把约会对象蒸馏成 Skill，让 AI 帮你读懂ta、练习聊天、制定策略。**

&nbsp;

提供聊天记录（微信、iMessage、短信）、照片、社交媒体，加上你的主观描述&emsp;
生成一个**像ta一样说话的 AI + 一个约会教练**&emsp;
模拟模式练聊天，教练模式给建议，策略模式定方案

[功能特性](#功能特性) · [安装](#安装) · [使用](#使用) · [效果示例](#效果示例) · [**English**](README_EN.md)

&nbsp;

---

## 两种模式

### 🎭 模拟模式（默认）

AI 扮演你的约会对象，用ta的语气、习惯、性格回复你。

**用途**：
- 练习邀约话术，看ta可能怎么回应
- 练习表白，感受不同说法的效果
- 练习处理"已读不回"、"在忙"、"随便"等经典场景
- 提前排练约会中可能出现的对话

### 🧠 教练模式（输入 `/coach` 切换）

AI 作为你的约会教练，分析对方、给出策略。

**用途**：
- 贴上对方的消息截图，AI 帮你解读潜台词
- 给出 2-3 个推荐回复方案（标注推荐度和原因）
- 分析当前关系中的机会点和风险点
- 制定约会计划和升温策略

---

## 功能特性

### 生成的 Skill 结构

每个约会 Skill 由三部分组成：

| 部分 | 内容 |
|------|------|
| **Part A — 约会记忆** | 认识时间线、聊天节奏、共同话题、情感升温节点 |
| **Part B — Persona** | 5 层性格结构：硬规则 → 身份 → 表达风格 → 情感逻辑 → 关系行为 |
| **Part C — 约会策略** | 话术建议、约会方案、升温策略、避雷指南、阶段目标 |

运行逻辑：`收到消息 → Persona 判断心情 → Memories 提供背景 → Strategy 给出最优策略 → 输出`

### 支持的标签

**性格类型**：高冷 · 话痨 · 慢热 · 社恐 · 社牛 · 文艺 · 理性 · 感性 · 毒舌 · 温柔 · 独立 · 黏人 · 傲娇 · 天然呆 …

**聊天风格**：秒回型 · 慢回型 · 语音党 · 表情包达人 · 文字控 · 惜字如金 · 爱发朋友圈 · 潜水型 …

**约会偏好**：吃货 · 电影迷 · 户外派 · 宅家党 · 咖啡爱好者 · 酒吧达人 · 博物馆控 · 密室逃脱 …

**恋爱风格**：主动型 · 被动型 · 推拉高手 · 直球选手 · 暗示派 · 考验型 · 安全感需求高 · 自由至上 …

**关系阶段**：刚认识 · 聊天中 · 暧昧期 · 约会中 · 确认关系前 · 热恋期 · 冷淡期 · 复合期 …

### 进化机制

- **追加聊天记录** → 自动分析增量 → merge 进对应部分，更新策略
- **对话纠正** → 说「ta不会这样，ta应该是 xxx」→ 写入 Correction 层，立即生效
- **阶段推进** → 关系阶段变化时，自动更新策略建议
- **版本管理** → 每次更新自动存档，支持回滚到任意历史版本

---

## 支持的数据来源

| 来源 | 聊天记录 | 照片 | 社交媒体 | 备注 |
|------|:-------:|:----:|:-------:|------|
| 微信聊天记录 | ✅ | — | — | WechatExporter 等工具导出 |
| iMessage | ✅ | — | — | macOS chat.db 或导出文件 |
| 短信 | ✅ | — | — | Android SMS Backup XML/CSV |
| 照片 | — | ✅ | — | EXIF 元数据提取时间线 |
| 微博 | — | — | ✅ | JSON 数据导出 |
| 小红书 | — | — | ✅ | JSON 导出 |
| 抖音 | — | — | ✅ | JSON 导出 |
| Instagram | — | — | ✅ | JSON 数据导出 |
| PDF / 图片 | ✅ | ✅ | — | 手动上传 |
| 直接粘贴文字 | ✅ | — | — | 手动输入 |

---

## 安装

### Claude Code

```bash
# 安装到当前项目（在 git 仓库根目录执行）
mkdir -p .claude/skills
git clone https://github.com/bcefghj/date-skill .claude/skills/create-date

# 或安装到全局（所有项目都能用）
git clone https://github.com/bcefghj/date-skill ~/.claude/skills/create-date
```

### OpenClaw

```bash
git clone https://github.com/bcefghj/date-skill ~/.openclaw/workspace/skills/create-date
```

### 依赖（可选）

```bash
pip3 install -r requirements.txt
```

---

## 使用

在 Claude Code 中输入：

```
/create-date
```

按提示输入ta的昵称、基本信息、性格标签和约会目标，然后选择数据来源。所有字段均可跳过，仅凭描述也能生成。

完成后用 `/{slug}` 进入模拟模式，用 `/coach` 切换教练模式。

### 管理命令

| 命令 | 说明 |
|------|------|
| `/list-dates` | 列出所有约会 Skill |
| `/{slug}` | 调用完整 Skill（模拟模式） |
| `/coach` | 切换为教练模式 |
| `/{slug}-memories` | 仅约会记忆 |
| `/{slug}-persona` | 仅人物性格 |
| `/{slug}-strategy` | 仅约会策略 |
| `/date-rollback {slug} {version}` | 回滚到历史版本 |
| `/delete-date {slug}` | 删除 |

---

## 效果示例

> 输入：`女 24岁 小红书博主 探探认识 聊了三天 ENFP 天秤座 爱拍照 说话带emoji 偶尔高冷`

### 场景一：模拟模式 - 日常聊天

```
用户      > 在干嘛呀

约会.skill > 刚拍完一组照片 累死了😮‍💨
            > 你呢
用户      > 在想你（试探）
约会.skill > 哈？？😳
            > 油嘴滑舌的
            > （但是没有否认）
```

### 场景二：模拟模式 - 邀约

```
用户      > 周末有空吗 一起吃个饭？

约会.skill > 周末啊...
            > 周六下午有个活动
            > 周日好像可以诶 去哪吃
用户      > 你喜欢吃什么类型的
约会.skill > 我都行啊 你定吧
            > 不要太辣就好🥺
```

### 场景三：教练模式 - 消息解读

```
用户      > /coach
用户      > 她发了"哦 好吧" 是什么意思？

约会教练  > 📊 消息分析：
          >
          > "哦 好吧" 在当前语境下有以下可能：
          > 1. 轻微失望（70%）- 她可能期待不同的回答
          > 2. 表面接受（20%）- 嘴上说好但心里不太开心
          > 3. 真的没意见（10%）- 确实无所谓
          >
          > 💡 推荐回复：
          > ⭐⭐⭐ "感觉你不太开心？是不是我说错什么了😯"
          >    → 展示敏感度，给她台阶表达真实想法
          > ⭐⭐  "那换个方案？其实我还有个更好的想法"
          >    → 主动给出替代选项，化解尴尬
          > ⭐    "好～那就这样定了"
          >    → 不推荐，可能加深她的不满
```

### 场景四：教练模式 - 约会策划

```
用户      > /coach
用户      > 第一次见面 应该去哪里 做什么

约会教练  > 🗺️ 根据她的画像定制方案：
          >
          > 📋 方案 A（推荐度 ⭐⭐⭐）
          > "网红咖啡店 + 附近散步"
          > - 她爱拍照 → 选有设计感的咖啡店，自然给她拍照机会
          > - 环境安静方便聊天，散步时可以自然亲近
          > - 时间灵活，聊得好可以延长，不合适也能体面结束
          >
          > 📋 方案 B（推荐度 ⭐⭐）
          > "周末市集 + 晚餐"
          > - 市集有很多可拍的内容，不怕冷场
          > - 但人多嘈杂，深入聊天体验差
          >
          > ⚠️ 避雷：
          > - 不要选电影院（第一次见面需要交流）
          > - 不要选太贵的餐厅（压力大，显得刻意）
          > - 不要选KTV（太嗨不适合初次见面）
```

---

## 项目结构

```
date-skill/
├── SKILL.md              # skill 入口（AgentSkills 标准 frontmatter）
├── prompts/              # Prompt 模板
│   ├── intake.md         #   对话式信息录入
│   ├── memories_analyzer.md #  约会记忆提取
│   ├── persona_analyzer.md  #  性格行为提取（含标签翻译表）
│   ├── strategy_analyzer.md #  约会策略分析
│   ├── memories_builder.md  #  memories.md 生成模板
│   ├── persona_builder.md   #  persona.md 五层结构模板
│   ├── strategy_builder.md  #  strategy.md 生成模板
│   ├── merger.md            #  增量 merge 逻辑
│   └── correction_handler.md # 对话纠正处理
├── tools/                # Python 工具
│   ├── wechat_parser.py       # 微信聊天记录解析
│   ├── imessage_parser.py     # iMessage 解析
│   ├── sms_parser.py          # 短信解析
│   ├── photo_analyzer.py      # 照片 EXIF 元数据分析
│   ├── social_media_parser.py # 社交媒体解析
│   ├── date_simulator.py      # 约会场景模拟器
│   ├── skill_writer.py        # Skill 文件管理
│   └── version_manager.py     # 版本存档与回滚
├── dates/                # 生成的约会 Skill（gitignored）
├── docs/PRD.md
├── requirements.txt
└── LICENSE
```

---

## 注意事项

- **聊天记录质量决定 Skill 质量**：真实聊天记录 > 仅手动描述
- 建议优先收集：ta**主动发的**消息 > **情感类消息** > 日常消息
- 照片分析只提取元数据（日期/位置），不上传照片内容
- 所有数据仅在本地处理，不会发送到任何外部服务
- 约会建议仅供参考，真诚永远是最好的策略

---

&nbsp;

MIT License © [bcefghj](https://github.com/bcefghj)

&nbsp;
