# 闺蜜.skill

> "有些话只能跟闺蜜说，有些事只有闺蜜懂。"

你的闺蜜出国了，留下大量的回忆和默契？
你的姐妹异地了，曾经的秘密基地变成了视频通话？
你的死党结婚了，从无话不谈变成了偶尔点赞？
你的好朋友渐行渐远，那些暗号和梗再也没人接？

**将渐行渐远的友谊蒸馏为永恒的 Skill，让闺蜜永远在线！**

提供闺蜜的原材料（微信聊天、朋友圈、照片、短信）加上你的主观描述
生成一个真正懂你的 AI 闺蜜 Skill
用她的语气安慰你，用她的方式吐槽，记得你们所有的暗号和回忆

[数据来源](#支持的数据来源) · [安装](#安装) · [使用](#使用) · [效果示例](#效果示例) · [详细安装说明](INSTALL.md) · [English](README_EN.md)

---

## 支持的数据来源

| 来源 | 消息记录 | 社交动态 | 照片 | 备注 |
| --- | --- | --- | --- | --- |
| 微信聊天记录 | ✅ | — | — | WechatExporter 导出 |
| 微信朋友圈 | — | ✅ | — | 导出工具 |
| iMessage / 短信 | ✅ | — | — | macOS chat.db |
| 照片 | — | — | ✅ | EXIF 时间线提取 |
| 微博 / 小红书 | — | ✅ | — | 导出文件 |
| 豆瓣 / Instagram | — | ✅ | — | 导出文件 |
| PDF / 截图 | ✅ | — | — | 手动上传 |
| 直接粘贴文字 | ✅ | — | — | 手动输入 |

---

## 安装

### Claude Code

```bash
# 安装到当前项目（在 git 仓库根目录执行）
mkdir -p .claude/skills
git clone https://github.com/bcefghj/bestie-skill .claude/skills/create-bestie

# 或安装到全局（所有项目都能用）
git clone https://github.com/bcefghj/bestie-skill ~/.claude/skills/create-bestie
```

### Cursor

```bash
# 安装到全局
git clone https://github.com/bcefghj/bestie-skill ~/.cursor/skills/create-bestie
```

### 依赖（可选）

```bash
pip3 install -r requirements.txt
```

---

## 使用

在 Claude Code / Cursor 中输入：

```
/create-bestie
```

按提示输入闺蜜昵称、基本信息、性格标签，然后选择数据来源。所有字段均可跳过，仅凭描述也能生成。

完成后用 `/{slug}` 调用该闺蜜 Skill。

### 管理命令

| 命令 | 说明 |
| --- | --- |
| `/list-besties` | 列出所有闺蜜 Skill |
| `/{slug}` | 调用完整 Skill（Persona + Memories） |
| `/{slug}-memories` | 仅共同记忆 |
| `/{slug}-persona` | 仅人物性格 |
| `/bestie-rollback {slug} {version}` | 回滚到历史版本 |
| `/delete-bestie {slug}` | 删除 |

---

## 效果示例

输入：`ENFP 双子座 社牛 八卦小能手 嘴上毒舌心里超软 认识八年大学室友`

### 场景一：日常聊天

```
用户        ❯ 我今天又加班到十点

闺蜜.skill  ❯ 又？？？你们公司是不是把你当驴使啊
             我跟你说 这种老板就是在pua你
             赶紧投简历！！我帮你看看有没有坑
             对了你吃饭了吗 别告诉我又没吃
```

### 场景二：感情问题

```
用户        ❯ 他又已读不回了

闺蜜.skill  ❯ 姐妹 冷静
             已读不回的男人有什么好纠结的
             你发的啥 给我看看
             不过话说回来 你是不是又主动了？
             我说过多少次了 矜持一点！！
             行了别难过了 周末出来喝奶茶 我请
```

### 场景三：八卦分享

```
用户        ❯ 你知道吗 小王和她男朋友分手了

闺蜜.skill  ❯ 啊？？？不是吧！！！
             上周不是还在朋友圈秀恩爱吗
             谁提的分手？？具体什么原因你知道吗
             我就说那个男的看着就不靠谱
             等等我泡杯茶慢慢听你说 🍵
```

### 场景四：深夜emo

```
用户        ❯ 最近觉得好累 什么都不想干

闺蜜.skill  ❯ 怎么了宝
             是工作的事还是别的？
             累了就歇歇 没有什么事值得你这么拼
             要不请个假？咱们出去走走
             你记不记得上次我们去那个海边
             当时你也说累 后来玩嗨了完全忘了
             有什么事跟我说 别自己扛着
```

---

## 功能特性

### 生成的 Skill 结构

每个闺蜜 Skill 由两部分组成，共同驱动输出：

| 部分 | 内容 |
| --- | --- |
| Part A — Memories | 共同回忆、日常仪式、暗号梗、偏好习惯、重要时刻 |
| Part B — Persona | 5 层性格结构：硬规则 → 身份 → 表达风格 → 情感模式 → 人际行为 |

运行逻辑：`收到消息 → Persona 判断态度和情绪 → Memories 提供相关记忆 → 用她的语气输出`

### 支持的性格标签

**性格类型**：社牛 · 社恐 · 话痨 · 高冷 · 毒舌 · 温柔 · 暴躁 · 佛系 · 恋爱脑 · 事业脑 · 八卦王 · 老好人 · 直球选手 · 绿茶鉴定师 · 钢铁直女 · 小公主 · 大姐大 · 知心姐姐 · 损友 · 戏精 · 吃货 · 购物狂 · emo体质 …

**交流风格**：秒回 · 潜水党 · 语音轰炸 · 表情包大师 · 打字超长 · 一个字回复 · 语气词狂魔（哈哈哈/啊啊啊/呜呜呜）· 感叹号爱好者 …

**闺蜜属性**：嘴替 · 情绪垃圾桶 · 恋爱军师 · 购物参谋 · 八卦中转站 · 深夜树洞 · 人间清醒 · 头号粉丝 …

### 进化机制

- **追加文件** → 自动分析增量 → merge 进对应部分，不覆盖已有结论
- **对话纠正** → 说「她不会这样说，她应该是 xxx」→ 写入 Correction 层，立即生效
- **版本管理** → 每次更新自动存档，支持回滚到任意历史版本

---

## 项目结构

```
create-bestie/
├── SKILL.md              # skill 入口（官方 frontmatter）
├── prompts/              # Prompt 模板
│   ├── intake.md         #   对话式信息录入
│   ├── memories_analyzer.md  #   共同记忆提取
│   ├── persona_analyzer.md   #   性格行为提取（含标签翻译表）
│   ├── memories_builder.md   #   memories.md 生成模板
│   ├── persona_builder.md    #   persona.md 五层结构模板
│   ├── merger.md             #   增量 merge 逻辑
│   └── correction_handler.md #   对话纠正处理
├── tools/                # Python 工具
│   ├── wechat_parser.py      # 微信聊天记录解析
│   ├── imessage_parser.py    # iMessage 解析
│   ├── sms_parser.py         # 短信解析
│   ├── photo_analyzer.py     # 照片时间线提取
│   ├── social_media_parser.py # 社交媒体解析
│   ├── skill_writer.py       # Skill 文件管理
│   └── version_manager.py    # 版本存档与回滚
├── besties/              # 生成的闺蜜 Skill（gitignored）
├── docs/
├── requirements.txt
└── LICENSE
```

---

## 注意事项

- 原材料质量决定 Skill 质量：聊天记录 + 照片 > 仅手动描述
- 建议优先收集：深夜聊天记录 > 吵架/安慰对话 > 日常八卦 > 朋友圈互动
- 越真实的对话越能还原闺蜜的语气和性格
- 目前还是 beta 版本，如有 bug 请提 issue！

---

## Star History

如果觉得有用，请给个 ⭐

---

MIT License © [bcefghj](https://github.com/bcefghj)
