# PUA Defender — AI 反 PUA 话术技能

> 🛡️ 识别 PUA 话术 · 生成反击回复 · 评估关系风险

一个用于 [Cursor](https://cursor.com) / [Claude Code](https://claude.ai) 的 Agent Skill，帮助用户鉴别生活和职场中的 PUA（心理操控）话术，并提供有力的应对策略。

## 这是什么？

PUA（Pick-Up Artist）已从最初的社交技巧演变为一套系统化的心理操控方法论。PUA 话术广泛存在于亲密关系、职场、亲子关系等场景中，对受害者造成深重的心理伤害。

**PUA Defender** 是一个 AI Agent Skill，可以：

- **鉴别分析**：识别对话中的 PUA 类型（煤气灯效应、情感绑架、价值贬低等 11 种分类）
- **反击话术**：为每种 PUA 话术生成温和/坚定/强硬三个层次的回应
- **关系评估**：综合评估一段关系中的 PUA 程度和风险等级
- **防御知识**：提供系统的反 PUA 知识体系和心理建设指南

## 覆盖场景

| 场景 | 典型 PUA 话术 |
|------|--------------|
| 亲密关系 | "你太敏感了"、"除了我谁要你"、"你走了我就去死" |
| 职场 | "年轻人别只看钱"、"大家都加班就你走？"、"这谁都能做" |
| 亲子关系 | "我这辈子都为了你"、"别人家孩子多听话" |
| 社交 | "开个玩笑而已"、"你连玩笑都开不起？" |

## 安装方式

### Cursor IDE

将本项目克隆到 Cursor 的 Skills 目录：

```bash
# 个人级别（所有项目可用）
git clone https://github.com/bcefghj/pua-defender-skill.git ~/.cursor/skills/pua-defender

# 或项目级别（仅当前项目可用）
git clone https://github.com/bcefghj/pua-defender-skill.git .cursor/skills/pua-defender
```

### Claude Code

```bash
git clone https://github.com/bcefghj/pua-defender-skill.git ~/.claude/skills/pua-defender
```

## 使用方法

安装后，在对话中使用以下方式触发：

```
/pua 帮我分析这句话："你太敏感了，我只是开玩笑而已"

/anti-pua 我老板总说"年轻人别只看钱，要看成长"，然后让我加班到很晚

/pua 我男朋友说"如果你真的爱我，就不该去参加你朋友的聚会"
```

或者直接描述情况：

```
帮我分析一下这段对话是不是PUA：
他说："我为你付出了这么多，你居然还想出去和朋友玩？你太自私了。别人家女朋友都不会这样。"
```

## 输出示例

```
📝 原文："你太敏感了，我只是开个玩笑而已"

🔍 PUA 类型：煤气灯效应（Gaslighting）+ 伪装攻击（Disguised Insults）
⚙️ 操控手法：否定你的感受 + 用"玩笑"包装伤害
🎯 操控目的：让你怀疑自己的判断，放弃表达不满
💡 心理机制：当你开始相信"是我太敏感"，你就会停止反抗
⚠️ 危险等级：中

💬 反击话术：

  🟢 温和版：
  "也许你觉得是玩笑，但我确实感到不舒服了。我希望你能尊重我的感受。"

  🟡 坚定版：
  "我的感受不需要你来定义。好的玩笑双方都会笑，只有你笑的叫嘲讽。"

  🔴 强硬版：
  "别用'开玩笑'来给伤害打掩护。我不敏感，是你越界了。"

🛡️ 防御提示：如果一个人总是说你"太敏感"，说明 ta 在持续做让你不舒服的事却不愿意为此负责。
```

## PUA 话术分类体系

本 Skill 覆盖 **5 大类 11 种** PUA 话术：

### 一、情感操控类
1. 煤气灯效应（Gaslighting）
2. 情感绑架（Emotional Blackmail）
3. 间歇性强化（Intermittent Reinforcement）

### 二、价值贬低类
4. 打压否定（Negging / Put-downs）
5. 伪装攻击（Disguised Insults）

### 三、控制隔离类
6. 社交隔离（Social Isolation）
7. 追踪监控（Surveillance & Control）

### 四、职场 PUA 类
8. 否定成就（Achievement Denial）
9. 画饼与 PUA（Empty Promises）
10. 道德绑架式加班（Guilt-Driven Overwork）

### 五、亲子关系 PUA
11. 牺牲式控制（Sacrifice-Based Control）

## 求助资源

如果你正在经历严重的心理操控或家暴，请寻求专业帮助：

- 全国心理援助热线：**400-161-9995**
- 北京心理危机研究与干预中心：**010-82951332**
- 希望24热线：**400-161-9995**
- 生命热线：**400-821-1215**
- 全国妇女维权热线：**12338**

## 免责声明

本 Skill 提供的分析和建议仅供参考，不构成专业心理咨询或法律建议。面对严重的心理操控、家暴或其他危险情况，请务必寻求专业心理咨询师或相关机构的帮助。

## License

MIT License — 详见 [LICENSE](LICENSE)
