# 旅行.skill

"世界那么大，让 AI 帮你做攻略。"

懒得做攻略？一打开小红书就刷到停不下来？
收藏了 100 篇游记，出发前一篇都没看？
每次旅行都是"随便走走"，回来才发现错过了好多？

把你的旅行需求蒸馏成 Skill，让 AI 帮你规划一切。

输入目的地、旅行风格、预算 → 生成个性化行程 + 旅行人设 + 预算明细
可以导入攻略、笔记、预订信息，让行程更精准
行程不满意？直接说"不想去这里"，实时调整

[数据来源](#支持的数据来源) · [安装](#安装) · [使用](#使用) · [效果示例](#效果示例) · [详细安装说明](INSTALL.md)

---

## 支持的数据来源

| 来源 | 类型 | 备注 |
|------|------|------|
| 小红书攻略 | ✅ 笔记/收藏导出 | JSON/HTML 格式 |
| 马蜂窝游记 | ✅ 游记导出 | HTML/TXT 格式 |
| 携程攻略 | ✅ 攻略导出 | HTML/PDF 格式 |
| Google Maps 收藏 | ✅ 地图收藏 | GeoJSON/CSV 导出 |
| 高德地图收藏 | ✅ 地图收藏 | JSON/CSV 导出 |
| 航班确认邮件 | ✅ 预订信息 | EML/TXT 格式 |
| 酒店预订截图 | ✅ 预订信息 | 图片/PDF/TXT |
| PDF / 图片 | ✅ 通用 | 手动上传 |
| 直接粘贴文字 | ✅ 通用 | 手动输入 |

---

## 安装

### Claude Code

重要：Claude Code 从 git 仓库根目录的 `.claude/skills/` 查找 skill。

```bash
# 安装到当前项目
mkdir -p .claude/skills
git clone https://github.com/bcefghj/travel-skill .claude/skills/create-trip

# 或安装到全局
git clone https://github.com/bcefghj/travel-skill ~/.claude/skills/create-trip
```

### Cursor

```bash
mkdir -p ~/.cursor/skills-cursor
git clone https://github.com/bcefghj/travel-skill ~/.cursor/skills-cursor/travel
```

### OpenClaw

```bash
git clone https://github.com/bcefghj/travel-skill ~/.openclaw/workspace/skills/create-trip
```

### 依赖（可选）

```bash
pip3 install -r requirements.txt
```

---

## 使用

在 Claude Code 中输入：

```
/create-trip
```

按提示输入目的地、出行时间、天数、旅行风格、特殊需求。除目的地外均可跳过。

完成后用 `/{slug}` 调用该旅行 Skill。

### 管理命令

| 命令 | 说明 |
|------|------|
| `/list-trips` | 列出所有旅行 Skill |
| `/{slug}` | 调用完整 Skill（行程+人设+预算） |
| `/{slug}-itinerary` | 仅行程安排 |
| `/{slug}-persona` | 仅旅行偏好 |
| `/{slug}-budget` | 仅预算明细 |
| `/trip-rollback {slug} {version}` | 回滚到历史版本 |
| `/delete-trip {slug}` | 删除 |

---

## 效果示例

输入：`东京+京都 7天 两人蜜月 中高预算 喜欢美食和文化体验 樱花季`

### 场景一：生成行程

```
用户      > 帮我规划一个东京京都的旅行

旅行.skill > 好的！我来帮你规划 🗺️

            📍 东京+京都 7天深度游
            📅 樱花季（3月底-4月中旬）
            👥 两人蜜月
            💰 中高预算

            Day 1：抵达东京，新宿御苑赏樱 🌸
            Day 2：浅草寺 → 上野公园 → 银座（寿司晚餐预约好了）
            Day 3：涩谷原宿 → 目黑川夜樱
            Day 4：新干线去京都 → 伏见稻荷 → 祇园
            Day 5：金阁寺 → 岚山竹林 → 清水寺
            Day 6：和服体验 → 哲学之道 → 怀石料理
            Day 7：最后购物 → 关西机场

            人均预算：约 ¥27,000（不含机票）

            确认生成？还是需要调整？
```

### 场景二：实时调整

```
用户      > 我不想去秋叶原，换个地方

旅行.skill > 了解！Day 2 下午的秋叶原换成什么风格？

            推荐替代：
            [A] 🏛️ 东京国立近代美术馆（文化路线）
            [B] 🌸 千鸟之渊（樱花划船，季节限定）
            [C] 🍰 谷根千（文艺小街，猫咖+甜品）

用户      > 千鸟之渊！

旅行.skill > ✅ 已更新！Day 2 下午改为千鸟之渊划船赏樱 🚣‍♀️
             预约建议：现场排队约 30 分钟，¥800/30分钟/船
```

### 场景三：追加信息

```
用户      > 我订好酒店了，新宿 Hyatt Regency

旅行.skill > 收到！已更新行程：

            📍 Hyatt Regency Tokyo
            📌 位置：新宿西口，靠近都厅
            ✅ Day 1-3 住宿已确认

            行程微调：
            - Day 1 晚上改为步行到思い出横丁（酒店走路 5 分钟）
            - 每天早上可以在新宿站附近吃早餐
```

---

## 功能特性

### 生成的 Skill 结构

每个旅行 Skill 由三部分组成：

| 部分 | 内容 |
|------|------|
| Part A — 行程规划 | 每日详细安排、景点信息、餐厅推荐、交通方案、实用信息 |
| Part B — 旅行人设 | 5 层偏好结构：硬性规则 → 身份 → 节奏 → 消费 → 偏好矩阵 |
| Part C — 预算明细 | 分类预算、每日预估、总预算、省钱 tips |

运行逻辑：`收到问题 → Persona 判断偏好 → Itinerary 提供方案 → Budget 控制预算 → 输出推荐`

### 支持的标签

**体验类型**：美食探店 · 文化历史 · 自然风光 · 购物扫货 · 户外运动 · 休闲放松 · 夜生活 · 拍照打卡 · 当地体验 · 亲子乐园

**旅行风格**：穷游背包 · 经济实惠 · 舒适品质 · 奢华高端 · 蜜月浪漫 · 亲子家庭 · 独行探索 · 闺蜜团

**节奏偏好**：暴走刷景点 · 适中有计划 · 慢旅行闲逛 · 度假放空

### 进化机制

- 追加攻略/预订信息 → 自动分析增量 → 合并进行程，不覆盖已有安排
- 实时纠正 → 说"不想去这里""换一个" → 立即调整行程
- 版本管理 → 每次更新自动存档，支持回滚到任意历史版本

---

## 项目结构

本项目遵循 [AgentSkills](https://agentskills.io/) 开放标准：

```
travel-skill/
├── SKILL.md              # Skill 入口（AgentSkills 标准 frontmatter）
├── prompts/              # Prompt 模板
│   ├── intake.md         #   对话式信息录入（5 个问题）
│   ├── itinerary_analyzer.md #  行程分析维度
│   ├── persona_analyzer.md   #  旅行人设提取（含标签翻译表）
│   ├── itinerary_builder.md  #  行程生成模板
│   ├── persona_builder.md    #  人设生成模板（5 层结构）
│   ├── merger.md             #  增量合并逻辑
│   └── correction_handler.md #  实时纠正处理
├── tools/                # Python 工具
│   ├── travel_note_parser.py  # 旅行笔记/攻略解析
│   ├── poi_parser.py          # 地图收藏/POI 解析
│   ├── booking_parser.py      # 预订信息解析
│   ├── budget_calculator.py   # 预算计算器
│   ├── skill_writer.py        # Skill 文件管理
│   └── version_manager.py     # 版本存档与回滚
├── trips/                # 生成的旅行 Skill（gitignored）
│   └── example_tokyo/    # 示例：东京京都 7 天
├── docs/PRD.md           # 产品需求文档
├── requirements.txt
├── INSTALL.md
└── LICENSE
```

---

## 注意事项

- 价格信息可能因季节、汇率变动，建议出发前二次确认
- 热门餐厅建议提前 1-2 周预约
- 攻略质量决定行程质量：真实游记 > 笔记收藏 > 仅手动描述
- 目前为 v1.0 版本，欢迎提 issue！

---

MIT License © [bcefghj](https://github.com/bcefghj)
