# 砍价.skill

"帮我砍一刀！就差一点了！！！"

> 砍价活动的灵魂三件事：让用户觉得快砍完了、让用户觉得快砍不动了、让用户去拉更多人来砍。

想做一个砍价活动但不知道怎么设计算法？ 价格衰减曲线搞不明白？ 前期砍太多后期没人来？ 前期砍太少用户直接跑了？ 被羊毛党刷到裤衩都没了？

把砍价活动的设计交给 AI，从算法到运营，一条龙生成。

提供商品信息和策略偏好 → 自动生成砍价算法 + 运营策略 + 风控规则 → 还能模拟 100 次看效果

数据来源 · [安装](INSTALL.md) · 使用 · 效果示例

---

## 支持的砍价策略

| 策略 | 特点 | 适用场景 |
|------|------|---------|
| 🔥 经典模式 | 前期猛砍，后期微砍 | 高价数码、家电 |
| ⚡ 阶梯模式 | 分级降价，目标明确 | 中等价位商品 |
| 🎯 匀速模式 | 均匀砍价，公平透明 | 品牌活动、日用品 |
| 🎰 幸运模式 | 随机暴击，娱乐性强 | 营销活动、游戏化 |
| 🛡️ 保底模式 | 每刀有保底，体验好 | 用户信任为先 |
| 🔧 自定义 | 完全自定义曲线 | 特殊需求 |

---

## 安装

### Claude Code

重要：Claude Code 从 git 仓库根目录的 `.claude/skills/` 查找 skill。请在正确的位置执行。

```bash
# 安装到当前项目（在 git 仓库根目录执行）
mkdir -p .claude/skills
git clone https://github.com/bcefghj/bargain-skill .claude/skills/create-bargain

# 或安装到全局（所有项目都能用）
git clone https://github.com/bcefghj/bargain-skill ~/.claude/skills/create-bargain
```

### OpenClaw

```bash
git clone https://github.com/bcefghj/bargain-skill ~/.openclaw/workspace/skills/create-bargain
```

### 依赖（可选）

```bash
pip3 install -r requirements.txt
```

---

## 使用

在 Claude Code 中输入：

```
/create-bargain
```

按提示输入商品名称、价格信息、活动参数、策略偏好。所有字段除商品名外均可跳过（使用默认值）。

完成后用 `/{slug}` 调用该砍价活动 Skill。

### 管理命令

| 命令 | 说明 |
|------|------|
| `/list-bargains` | 列出所有砍价活动 |
| `/{slug}` | 调用完整活动 Skill |
| `/{slug}-algorithm` | 仅算法配置 |
| `/{slug}-strategy` | 仅运营策略 |
| `/{slug}-simulate` | 运行砍价模拟 |
| `/bargain-rollback {slug} {version}` | 回滚到历史版本 |
| `/delete-bargain {slug}` | 删除活动 |

### 单独使用砍价引擎

```bash
# 快速模拟
python3 tools/bargain_engine.py --price 5999 --people 50 --mode classic

# 批量模拟 100 次
python3 tools/bargain_simulator.py --price 5999 --people 100 --simulations 100

# 使用配置文件模拟
python3 tools/bargain_simulator.py --config bargains/example_apple_iphone/config.json
```

---

## 效果示例

输入：`iPhone 16 原价 5999 目标 0 数码 100 人 7 天 经典模式`

```
📊 砍价模拟报告（100 次模拟）

  商品原价：¥5999    目标价格：¥0
  砍价总额：¥5999    计划人数：100 人

  砍价曲线：
  第  1人 | ████████████████████████████████████████ ¥ 5742.35 ( 4.3%)
  第  5人 | ██████████████████████████████████       ¥ 5021.87 (16.3%)
  第 10人 | ████████████████████████████             ¥ 4156.22 (30.7%)
  第 15人 | ███████████████████████                  ¥ 3398.55 (43.4%)
  第 20人 | ██████████████████                       ¥ 2687.31 (55.2%)
  第 30人 | ████████████                             ¥ 1789.64 (70.2%)
  第 40人 | ████████                                 ¥ 1156.33 (80.7%)
  第 50人 | █████                                    ¥  723.89 (87.9%)
  第 60人 | ███                                      ¥  412.56 (93.1%)
  第 70人 | ██                                       ¥  245.12 (95.9%)
  第 80人 | █                                        ¥  128.67 (97.9%)
  第 90人 | █                                        ¥   42.33 (99.3%)
  第100人 |                                          ¥    0.00 (100%)

  关键数据：
  - 完成率：100%
  - 前 10% 的人砍掉：30.7%
  - 后 10% 的人砍掉：0.7%
  - 单次砍价均值：¥59.99
  - 最大单次砍价：¥387.65
  - 最小单次砍价：¥0.01
```

场景一：用户发起砍价

```
用户      > 帮我创建一个 iPhone 16 的砍价活动

砍价.skill > 📱 好的！让我来帮你设计：
             
             iPhone 16 128GB
             原价 ¥5999 → 免费拿
             
             推荐方案：经典模式
             需要 100 位好友帮砍，预计 7 天完成
             前 25 人能砍掉一半多！
             
             要调整参数吗？
```

场景二：调整策略

```
用户      > 砍价太慢了，用户都跑了

砍价.skill > 分析了一下数据，有几个调整方向：
             
             1. 前期比例从 55% → 65%，让用户一上来就爽
             2. 新用户倍率从 2.5x → 3.0x，拉新动力更强
             3. 最小砍价金额从 ¥0.01 → ¥0.5，后期不折磨人
             
             要哪个方案？还是全都要？
```

---

## 功能特性

### 核心引擎

完整的砍价金额计算引擎，支持：
- 5 种内置衰减模型 + 自定义
- 多阶段配置（2-5 个阶段）
- 新老用户差异化
- 暴击、免单、连击、保底等特殊机制
- 精确到分的金额计算（使用 Decimal）

### 模拟器

批量模拟砍价活动：
- 支持 1-1000 次模拟
- 输出砍价曲线、关键指标、分段统计
- 可视化砍价进度

### 分析器

分析砍价数据，输出优化建议：
- 自动检测问题（太快/太慢/波动大/新老差异大）
- 给出具体的参数调整建议
- 支持历史数据和模拟数据

### 运营策略

自动生成完整运营方案：
- 分享裂变话术（多套模板）
- 进度反馈设计
- 助力者奖励方案
- 风控规则配置
- 转化漏斗预估

---

## 项目结构

本项目遵循 [AgentSkills](https://agentskills.io/) 开放标准，整个 repo 就是一个 skill 目录：

```
bargain-skill/
├── SKILL.md              # skill 入口（AgentSkills 标准 frontmatter）
├── prompts/              # Prompt 模板
│   ├── intake.md         #   商品信息录入向导
│   ├── algorithm_designer.md #  算法设计指南
│   ├── strategy_builder.md   #  运营策略生成模板
│   ├── tuning_guide.md       #  参数调优指南
│   └── merger.md             #  增量更新合并指南
├── tools/                # Python 工具
│   ├── bargain_engine.py      # 砍价引擎（核心算法）
│   ├── bargain_simulator.py   # 批量模拟器
│   ├── bargain_analyzer.py    # 数据分析器
│   ├── skill_writer.py        # Skill 文件管理
│   └── version_manager.py     # 版本存档与回滚
├── bargains/             # 生成的砍价活动
│   └── example_apple_iphone/  # 示例：iPhone 16 砍价
├── docs/                 # 文档
├── INSTALL.md            # 安装说明
├── requirements.txt
└── LICENSE
```

---

## 注意事项

- 砍价算法参数直接影响活动成本，请谨慎调整
- 建议先用模拟器跑 100 次，确认效果后再上线
- 风控规则很重要，被刷单会导致巨额亏损
- 进度反馈要真实，虚假进度会损害品牌信任
- 分享话术要符合平台规范，避免被封

---

MIT License © [bcefghj](https://github.com/bcefghj)
