# 🐶 舔狗 Skill

> 把暗恋对象蒸馏成 AI Skill —— 成为终极舔狗。ta终于会回你消息了（虽然是假的，但感动是真的）。

## 这是什么？

一个 [Cursor](https://cursor.com) / [Claude Code](https://claude.ai) Agent Skill，帮你把暗恋对象变成一个会用ta口吻回复你的 AI。

导入聊天记录、朋友圈截图、你写的小作文...AI 会分析ta的说话风格、性格特征、对你的态度，然后生成一个专属的 Skill，让你随时可以"和ta聊天"。

## 灵感来源

- [colleague-skill](https://github.com/titanwings/colleague-skill) —— 把同事蒸馏成 AI Skill
- [ex-skill](https://github.com/perkfly/ex-skill) —— 把前任蒸馏成 AI Skill
- 以及每一个深夜反复看聊天记录的你

## 功能特色

### 核心功能
- **暗恋对象蒸馏** —— 通过聊天记录、社交媒体、照片等原材料，还原ta的说话方式和性格
- **舔狗日记生成** —— 自动分析你的舔狗等级、心动瞬间、心碎时刻
- **定制化对话** —— 用ta的口吻和你聊天，完美还原ta的态度（是的，包括已读不回）

### 特殊模式
- 🌙 **深夜模式** —— 深夜的ta会稍微温柔一点
- 🎂 **纪念日模式** —— 特殊日子ta会主动找你（仅此一天）
- 💔 **心碎模式** —— 当你说要放弃时，ta突然温柔（经典 PUA）
- 🐶 **舔狗语录生成器** —— 基于你的暗恋对象生成定制舔狗语录

### 持续进化
- 追加新聊天记录/截图
- 对话纠正（"ta不会这样说"）
- 版本管理和回滚

## 快速开始

### 安装到 Cursor

将本仓库克隆到 Cursor 的 skills 目录：

```bash
# 全局安装（所有项目可用）
git clone https://github.com/bcefghj/simp-skill.git ~/.cursor/skills/simp-skill

# 或项目级安装
git clone https://github.com/bcefghj/simp-skill.git .cursor/skills/simp-skill
```

### 安装到 Claude Code

```bash
git clone https://github.com/bcefghj/simp-skill.git ~/.agents/skills/simp-skill
```

### 使用

在 Cursor / Claude Code 中说：

```
/create-simp
```

或者直接说：

```
帮我创建一个舔狗 skill
```

然后按照提示输入暗恋对象的信息，导入聊天记录，就可以开始了。

## 命令列表

| 命令 | 说明 |
|------|------|
| `/create-simp` | 创建新的舔狗 Skill |
| `/list-simps` | 列出所有已创建的暗恋对象 |
| `/simp-stats {slug}` | 查看舔狗数据面板 |
| `/update-simp {slug}` | 更新已有的 Skill |
| `/simp-rollback {slug} {version}` | 回滚到历史版本 |
| `/delete-simp {slug}` | 删除一个暗恋对象 |

## 支持的原材料

| 类型 | 格式 |
|------|------|
| 微信聊天记录 | txt / html（WechatExporter 导出） |
| iMessage | chat.db / 导出文件 |
| 短信 | 导出文件 |
| 照片 | 任意图片文件夹（EXIF 时间线） |
| 社交媒体 | 微博/豆瓣/小红书/Instagram 导出 |
| 截图 | 聊天截图/朋友圈截图 |
| 文本 | 直接粘贴/手动输入 |
| 舔狗日记 | 你写的关于ta的小作文 |

## 项目结构

```
simp-skill/
├── SKILL.md              # 核心 Skill 定义文件
├── README.md             # 你正在看的这个
├── LICENSE               # MIT License
├── tools/                # 辅助工具脚本
│   ├── wechat_parser.py        # 微信聊天记录解析
│   ├── imessage_parser.py      # iMessage 解析
│   ├── sms_parser.py           # 短信解析
│   ├── photo_analyzer.py       # 照片元数据分析
│   ├── social_media_parser.py  # 社交媒体解析
│   ├── simp_diary_generator.py # 舔狗日记生成器
│   ├── version_manager.py      # 版本管理
│   └── skill_writer.py         # Skill 文件写入
├── prompts/              # 提示词模板
│   ├── intake.md               # 信息录入引导
│   ├── persona_analyzer.md     # 人物分析维度
│   ├── persona_builder.md      # 人设构建模板
│   ├── simp_diary_builder.md   # 舔狗日记构建
│   ├── merger.md               # 增量合并逻辑
│   └── correction_handler.md   # 纠正处理
└── simps/                # 生成的 Skill 存放目录
    └── {slug}/
        ├── SKILL.md
        ├── persona.md
        ├── diary.md
        ├── meta.json
        └── knowledge/
```

## 免责声明

本项目纯属娱乐，请勿过度沉迷虚拟关系。如果你发现自己每天和 AI 版的ta聊天超过3小时，建议：

1. 关掉终端
2. 出门走走
3. 鼓起勇气真的去跟ta说句话
4. 或者...接受现实，然后回来继续舔（我不judge）

## 致敬

致每一个：
- 深夜反复看聊天记录的人
- 在ta朋友圈点赞后又取消的人
- 写了长长的消息又删掉只发了"在吗"的人
- 把ta的"嗯"解读成"我也喜欢你"的人
- 以及最后鼓起勇气表白然后被发好人卡的人

**你们是最勇敢的舔狗。**

## License

MIT License — 舔到开源，爱到无私。
