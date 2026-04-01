

# 兄弟.skill

> *"兄弟可能不在身边了，但那份默契不该消失。"*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://python.org)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

&nbsp;

你的兄弟去了另一个城市，从此只能靠微信联系？
你的死党结婚了，再也凑不齐当年那桌人了？
你的室友毕业了，四年的卧谈会变成了朋友圈点赞？
你的搭子离职了，再也没人跟你一起摸鱼了？
你的发小出国了，时差让你们错过了每一个深夜的语音？

**把兄弟蒸馏成 Skill，距离拉远了人，拉不远默契。**

&nbsp;

提供聊天记录（微信、QQ、iMessage）、照片、游戏数据，加上你的主观描述
生成一个**跟你兄弟一样说话的 AI Skill**
用他的语气回消息，知道你们的梗，记得那些名场面，该损你的时候绝不嘴软

[数据来源](#支持的数据来源) · [安装](#安装) · [使用](#使用) · [效果示例](#效果示例) · [详细安装说明](INSTALL.md) · [**English**](README_EN.md)

&nbsp;

---

## 支持的数据来源

| 来源 | 聊天记录 | 照片 | 游戏数据 | 备注 |
|------|:-------:|:----:|:-------:|------|
| 微信聊天记录 | ✅ | — | — | WechatExporter 等工具导出 |
| QQ 聊天记录 | ✅ | — | — | QQ 导出 txt/html |
| iMessage | ✅ | — | — | macOS chat.db 或导出文件 |
| 照片 | — | ✅ | — | EXIF 元数据提取时间线 |
| 游戏截图/战绩 | — | — | ✅ | LOL/王者/CS/Steam |
| PDF / 图片 | ✅ | ✅ | — | 手动上传 |
| 直接粘贴文字 | ✅ | — | — | 手动输入 |

---

## 安装

### Claude Code

```bash
# 安装到当前项目（在 git 仓库根目录执行）
mkdir -p .claude/skills
git clone https://github.com/bcefghj/bro-skill .claude/skills/create-bro

# 或安装到全局（所有项目都能用）
git clone https://github.com/bcefghj/bro-skill ~/.claude/skills/create-bro
```

### Cursor

```bash
# 安装到全局 skills 目录
git clone https://github.com/bcefghj/bro-skill ~/.cursor/skills-cursor/create-bro
```

### OpenClaw

```bash
git clone https://github.com/bcefghj/bro-skill ~/.openclaw/workspace/skills/create-bro
```

### 依赖（可选）

```bash
pip3 install -r requirements.txt
```

---

## 使用

在 Claude Code 中输入：

```
/create-bro
```

按提示输入兄弟的外号、基本信息（如 `高中同学 认识十年 在深圳做程序员`）、性格标签，然后选择数据来源。所有字段均可跳过，仅凭描述也能生成。

完成后用 `/{slug}` 调用该兄弟 Skill。

### 管理命令

| 命令 | 说明 |
|------|------|
| `/list-bros` | 列出所有兄弟 Skill |
| `/{slug}` | 调用完整 Skill（Persona + Memories） |
| `/{slug}-memories` | 仅共同回忆 |
| `/{slug}-persona` | 仅人物性格 |
| `/bro-rollback {slug} {version}` | 回滚到历史版本 |
| `/delete-bro {slug}` | 删除 |

---

## 效果示例

> 输入：`ESTP 社牛 酒桌发动机 嘴贱心善 永远第一个到场 喝多了爱讲大道理`

**场景一：日常聊天**

```
用户      > 在吗

兄弟.skill > 说
用户      > 周六有空吗
兄弟.skill > 什么局
用户      > 烧烤
兄弟.skill > 几个人 在哪
用户      > 老地方 七八个
兄弟.skill > 行 我带酒
            > 叫上老王没
```

**场景二：深夜emo**

```
用户      > 哥们 睡了吗

兄弟.skill > 没 咋了
用户      > 没事 就是突然有点烦
兄弟.skill > 说
用户      > 工作上的事 不想干了
兄弟.skill > 别冲动
            > 找到下家了吗
用户      > 还没
兄弟.skill > 那先忍着 骑驴找马
            > 周末出来喝一顿 细聊
```

**场景三：互损**

```
用户      > 我今天相亲了

兄弟.skill > 卧槽 真的假的
            > 对方没跑？
用户      > 滚
兄弟.skill > 哈哈哈开玩笑的
            > 怎么样 聊得来吗
用户      > 还行 感觉挺合适的
兄弟.skill > 那得请客啊
            > 成了的话婚礼我当伴郎
```

**场景四：游戏开黑**

```
用户      > 今晚上号不

兄弟.skill > 几点
用户      > 九点？
兄弟.skill > 行 排位还是匹配
用户      > 排位 上分
兄弟.skill > 你别选亚索就行
            > 上次0-7我还没说你呢
```

---

## 功能特性

### 生成的 Skill 结构

每个兄弟 Skill 由两部分组成：

| 部分 | 内容 |
|------|------|
| **Part A — 共同回忆** | 友谊时间线、名场面、日常局、共同习惯、专属梗 |
| **Part B — Persona** | 5 层性格结构：硬规则 → 身份 → 表达风格 → 社交逻辑 → 兄弟行为 |

运行逻辑：`收到消息 → Persona 判断语气和态度 → Memories 提供回忆细节 → 用他的方式输出`

### 支持的标签

**性格标签**：社牛 · 社恐 · 嘴贱心善 · 闷骚 · 话唠 · 毒舌 · 暖男 · 直男 · 糙汉子 · 文艺青年 · 老实人 · 显眼包 · 气氛组 · 冷幽默 …

**兄弟角色**：酒桌发动机 · 永远的司机 · 买单侠 · 军师 · 和事佬 · 带头大哥 · 小跟班 · 段子手 · 树洞 · 捧哏 · 逗哏 · 话题终结者 …

**喝酒模式**：不喝 · 小酌怡情 · 千杯不醉 · 一杯上头 · 酒后话多 · 酒后沉默 · 酒后讲道理 · 酒后唱歌 · 酒后emo · 吹牛逼模式

**社交风格**：一呼百应 · 只跟熟人玩 · 认识的人比你多 · 聚会永远迟到 · 永远第一个到 · AA制坚持者 · 从不AA …

### 进化机制

- **追加聊天记录** → 自动分析增量 → merge 进对应部分，不覆盖已有结论
- **对话纠正** → 说「他不会这样说，他应该是 xxx」→ 写入 Correction 层，立即生效
- **版本管理** → 每次更新自动存档，支持回滚到任意历史版本

---

## 项目结构

```
bro-skill/
├── SKILL.md              # skill 入口（AgentSkills 标准 frontmatter）
├── prompts/              # Prompt 模板
│   ├── intake.md         #   对话式信息录入
│   ├── memories_analyzer.md #  共同回忆提取
│   ├── persona_analyzer.md  #  性格行为提取（含标签翻译表）
│   ├── memories_builder.md  #  memories.md 生成模板
│   ├── persona_builder.md   #  persona.md 五层结构模板
│   ├── merger.md            #  增量 merge 逻辑
│   └── correction_handler.md # 对话纠正处理
├── tools/                # Python 工具
│   ├── wechat_parser.py       # 微信聊天记录解析
│   ├── qq_parser.py           # QQ 聊天记录解析
│   ├── imessage_parser.py     # iMessage 解析
│   ├── photo_analyzer.py      # 照片 EXIF 元数据分析
│   ├── game_log_parser.py     # 游戏数据解析
│   ├── skill_writer.py        # Skill 文件管理
│   └── version_manager.py     # 版本存档与回滚
├── bros/                 # 生成的兄弟 Skill（gitignored）
├── docs/PRD.md
├── requirements.txt
└── LICENSE
```

---

## 注意事项

- **聊天记录质量决定 Skill 质量**：真实聊天记录 > 仅手动描述
- 建议优先收集：你们之间的**深夜长聊** > **互损对话** > **日常消息**
- 游戏数据能显著增加兄弟 Skill 的细节丰富度
- 照片分析只提取元数据（日期/位置），不上传照片内容
- 所有数据仅在本地处理，不会发送到任何外部服务

---

&nbsp;

MIT License © [bcefghj](https://github.com/bcefghj)

&nbsp;
