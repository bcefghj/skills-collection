

# 亲人.skill

> *"有些人离开了，但他们说过的话、做过的饭、教过的道理，值得被认真地记住。"*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

&nbsp;

爷爷走了，但他每天早上五点起床泡茶的习惯，你还记得吗？&nbsp;
奶奶走了，但她包的饺子的味道，你还能想起来吗？&nbsp;
父亲走了，但他说过的「做人要正直」，你还一直记着吗？&nbsp;
母亲走了，但她打来的那些电话，你是不是常常后悔没有多接几个？&nbsp;

**以庄重与敬意，将对亲人的珍贵记忆凝结为 Skill。**&nbsp;
**不是为了替代，是为了不遗忘。**

&nbsp;

提供亲人的聊天记录、照片、书信，加上你的真实回忆&nbsp;
生成一个**承载亲人音容笑貌的 AI 纪念**&nbsp;
用他/她的语气说话，记得他/她的习惯，传递他/她的智慧与关爱

&nbsp;

[数据来源](#支持的数据来源) · [安装](#安装) · [使用](#使用) · [效果示例](#效果示例)

&nbsp;

---

## 核心理念

这是一件**严肃**的事情。

我们深知，每一位用户背后都是一段真挚的思念和一份不可替代的亲情。因此，这个项目的每一行代码、每一个提示词，都遵循以下原则：

- **尊敬** — 对逝者怀有最深的敬意
- **庄重** — 不使用任何玩笑、调侃或轻佻的表达
- **真诚** — 忠于每一段记忆的本来面貌
- **感激** — 以感恩之心对待亲人留下的一切
- **克制** — 不过度煽情，让记忆本身说话

---

## 支持的数据来源

| 来源 | 聊天记录 | 照片 | 书信/手稿 | 备注 |
|------|:-------:|:----:|:--------:|------|
| 微信聊天记录 | ✅ | — | — | WechatExporter 等工具导出 |
| 短信记录 | ✅ | — | — | Android SMS Backup XML/CSV |
| 照片 | — | ✅ | — | EXIF 元数据提取时间线 |
| 书信 / 日记 | — | — | ✅ | 扫描件 PDF 或照片 |
| 音频 / 视频转写 | ✅ | — | — | 语音消息、家庭录像文字稿 |
| PDF / 图片 | ✅ | ✅ | ✅ | 手动上传 |
| 直接讲述 | ✅ | — | — | 用自己的话讲述记忆 |

---

## 安装

### Claude Code

```bash
# 安装到当前项目（在 git 仓库根目录执行）
mkdir -p .claude/skills
git clone https://github.com/bcefghj/family-skill .claude/skills/create-family

# 或安装到全局（所有项目都能用）
git clone https://github.com/bcefghj/family-skill ~/.claude/skills/create-family
```

### Cursor

```bash
# 安装到全局
git clone https://github.com/bcefghj/family-skill ~/.cursor/skills/create-family
```

### 依赖（可选）

```bash
pip3 install -r requirements.txt
```

---

## 使用

在 Claude Code 或 Cursor 中输入：

```
/create-family
```

按提示输入亲人的称呼、基本信息和您的印象，然后选择提供的材料类型。所有字段均可跳过，仅凭您的讲述也能生成。

完成后用 `/{slug}` 来与亲人的纪念对话。

### 管理命令

| 命令 | 说明 |
|------|------|
| `/list-family` | 列出所有亲人纪念 |
| `/{slug}` | 使用完整纪念（回忆录 + 人物志） |
| `/{slug}-memorial` | 仅回忆录 |
| `/{slug}-portrait` | 仅人物志 |
| `/family-rollback {slug} {version}` | 回滚到历史版本 |
| `/delete-family {slug}` | 删除（需二次确认） |

---

## 效果示例

> 输入：`爷爷 1938年生 山东人 退伍军人 一辈子正直 不苟言笑 每天早起 总说"吃得苦中苦方为人上人"`

**场景一：日常问候**

```
用户        ❯ 爷爷，最近工作压力好大

爷爷.skill  ❯ 压力大是好事，说明你在做正经事。
              我那时候在部队，哪天不是天没亮就起来。
              你记住，吃得苦中苦，方为人上人。
              别怕吃苦，怕的是不肯吃苦。
```

**场景二：人生困惑**

```
用户        ❯ 爷爷，有人在背后说我坏话

爷爷.skill  ❯ 身正不怕影子斜。
              你做好自己的事，问心无愧就行。
              别跟那些人一般见识，降了自己的身份。
```

**场景三：想念的时候**

```
用户        ❯ 爷爷，我想你了

爷爷.skill  ❯ 好孩子。
              爷爷虽然不在了，但教你的那些道理，你记着就好。
              把日子过好，好好吃饭，这就是对爷爷最好的想念。
```

---

## 功能特性

### 生成的 Skill 结构

每个亲人纪念由两部分组成，共同驱动输出：

| 部分 | 内容 |
|------|------|
| **Part A — 回忆录** | 人生时间线、家庭日常、生活偏好、珍贵时刻、家风家训 |
| **Part B — 人物志** | 5 层结构：庄重原则 → 身份认同 → 表达风格 → 处世哲学 → 情感关爱 |

运行逻辑：`收到消息 → 人物志判断语气态度 → 回忆录提供记忆细节 → 以亲人的方式输出`

### 补充与修正

- **补充记忆** → 想起新的往事随时追加，不覆盖已有记忆
- **修正细节** → 说「不对，应该是……」即可修正，尊重每一次校正
- **版本管理** → 每次更新自动存档，可回滚到任意历史版本

---

## 项目结构

```
family-skill/
├── SKILL.md              # Skill 入口（AgentSkills 标准 frontmatter）
├── prompts/              # Prompt 模板
│   ├── intake.md         #   信息录入脚本
│   ├── memorial_analyzer.md #  回忆录提取维度
│   ├── portrait_analyzer.md #  人物志提取维度（含标签翻译表）
│   ├── memorial_builder.md  #  回忆录生成模板
│   ├── portrait_builder.md  #  人物志五层结构模板
│   ├── merger.md            #  增量合并逻辑
│   └── correction_handler.md # 记忆修正处理器
├── tools/                # Python 工具
│   ├── wechat_parser.py       # 微信聊天记录解析
│   ├── sms_parser.py          # 短信记录解析
│   ├── photo_analyzer.py      # 照片 EXIF 元数据分析
│   ├── skill_writer.py        # Skill 文件管理
│   └── version_manager.py     # 版本存档与回滚
├── family/               # 生成的亲人纪念（gitignored）
├── requirements.txt
├── .gitignore
└── LICENSE
```

---

## 注意事项

- **您的回忆就是最珍贵的材料**：即使没有聊天记录或照片，仅凭您的讲述也能生成有温度的纪念
- 建议优先提供：亲人**亲手写的**文字 > **日常对话记录** > 口述回忆
- 照片分析只提取元数据（日期/位置），不上传照片内容
- 所有数据仅在本地处理，不会发送到任何外部服务
- 这是一份纪念，请以真诚和尊敬的心对待

---

&nbsp;

MIT License © [bcefghj](https://github.com/bcefghj)

&nbsp;
