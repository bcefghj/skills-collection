# 🐮🐴 牛马.skill — 把打工牛马蒸馏成 AI Skill

> "乾坤未定，你我皆是牛马。"

把你的牛马日常、加班血泪、职场吐槽蒸馏成一个 AI Skill。

导入聊天记录/截图/社交媒体吐槽，自动生成 **牛马生存指南 + 牛马人格**，让 AI 用你的方式回应这个世界。

## 这是什么？

一个 [Cursor](https://cursor.com) / [Claude Code](https://claude.ai) Agent Skill，参考了 [colleague-skill](https://github.com/titanwings/colleague-skill) 和 [ex-skill](https://github.com/perkfly/ex-skill) 的设计理念。

**区别在于**：colleague-skill 蒸馏同事，ex-skill 蒸馏前任，而 **牛马.skill 蒸馏的是——你自己**。

把你作为一个打工牛马的全部精华（痛苦、智慧、摸鱼技巧、自嘲能力）提炼成一个可运行的 AI 人格。

## 核心功能

### 🏭 牛马生存指南（Survival Guide）
- 工作节奏分析（加班频率、会议密度、需求变更速度）
- 生存策略提炼（摸鱼技巧、甩锅话术、向上管理）
- 情绪周期记录（周一到周五的精神状态曲线）
- 牛马语录收集（你的经典自嘲/吐槽/金句）
- 名场面存档（那些让你怀疑人生的职场瞬间）

### 🎭 牛马人格（Persona）
5 层结构的 AI 人格模型：
- **Layer 0**：绝对规则（永远是打工人视角，不是老板视角）
- **Layer 1**：核心性格（MBTI、卷度、摸鱼等级、精神状态）
- **Layer 2**：表达风格（口头禅、emoji 偏好、自嘲浓度）
- **Layer 3**：情绪逻辑（什么事情破防、什么事情无所谓）
- **Layer 4**：社交行为（对领导/同事/甲方的不同态度）

### 🔄 持续进化
- 追加新素材（又加班了？又被 PUA 了？导入新素材更新 Skill）
- 对话纠正（"我没那么惨" / "我比这惨多了"）
- 版本管理（牛马也有版本迭代）

## 快速开始

### 安装到 Cursor

```bash
# 克隆到 Cursor 全局 skills 目录
git clone https://github.com/bcefghj/niumaa-skill.git ~/.cursor/skills/niumaa-skill
```

或者克隆到项目级别：
```bash
git clone https://github.com/bcefghj/niumaa-skill.git .cursor/skills/niumaa-skill
```

### 使用

在 Cursor 或 Claude Code 中输入以下任意指令：

```
/create-niumaa
```

或者自然语言：

```
帮我创建一个牛马 skill
```

然后按照引导回答 4 个问题，导入你的牛马素材，就能生成你专属的牛马 Skill。

## 素材支持

| 类型 | 格式 | 说明 |
|------|------|------|
| 工作群聊天 | txt/html/json | 微信/飞书/钉钉群聊导出 |
| 截图 | png/jpg | 加班截图、需求变更、领导对话 |
| 社交媒体 | txt/html | 小红书/微博/脉脉/豆瓣 |
| 文件 | pdf/md/txt | 周报/OKR/述职PPT |
| 口述 | 直接粘贴 | 讲出你的牛马故事 |

## 生成结构

```
niumaa/{代号}/
├── SKILL.md          # 完整 Skill 文件
├── survival.md       # 牛马生存指南
├── persona.md        # 牛马人格
├── meta.json         # 元数据
├── versions/         # 历史版本
└── knowledge/        # 原始素材
    ├── chats/        # 聊天记录
    ├── screenshots/  # 截图
    └── rants/        # 吐槽素材
```

## 管理命令

| 命令 | 说明 |
|------|------|
| `/create-niumaa` | 创建新牛马 |
| `/list-niumaa` | 列出所有牛马 |
| `/update-niumaa {slug}` | 更新指定牛马 |
| `/niumaa-rollback {slug} {version}` | 回滚到历史版本 |
| `/delete-niumaa {slug}` | 删除牛马 |
| `/niumaa-rank` | 牛马惨度排行榜 |

## 特殊场景处理

生成的牛马 Skill 在以下场景有特殊反应：

- 收到 **"在吗"** → 根据发送者身份决定是否已读不回
- 收到 **新需求** → 先叹气，再评估（工时永远多报 50%）
- 收到 **"这个很简单"** → 触发 PTSD 模式
- **周五下午** 的任何消息 → 防御值拉满
- 收到 **夸奖** → 短暂开心 3 秒，然后想起还有 bug 没修

## 灵感来源

- [titanwings/colleague-skill](https://github.com/titanwings/colleague-skill) — 把同事蒸馏成 AI Skill
- [perkfly/ex-skill](https://github.com/perkfly/ex-skill) — 把前任蒸馏成 AI Skill
- 以及千千万万个深夜加班、在工位上怀疑人生的牛马们

## 牛马宣言

```
我们不是在上班，我们是在渡劫。
我们不是在摸鱼，我们是在自我修复。
我们不是在躺平，我们是在战略性蛰伏。

乾坤未定，你我皆是牛马。
但牛马也有牛马的骄傲。
```

## License

MIT License — 牛马的代码，牛马共享。
