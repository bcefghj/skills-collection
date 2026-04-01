---
name: create-bargain
description: "Create AI-powered bargain/haggle activities. Configure products, algorithms, and strategies, generate complete bargain campaigns with realistic price decay. | 创建 AI 驱动的砍价活动。配置商品、算法和策略，生成带真实价格衰减的完整砍价活动方案。"
argument-hint: "[product-name-or-slug]"
version: "1.0.0"
user-invocable: true
allowed-tools: Read, Write, Edit, Bash
---

> **Language / 语言**: This skill supports both English and Chinese. Detect the user's language from their first message and respond in the same language throughout. Below are instructions in both languages — follow the one matching the user's language.
>
> 本 Skill 支持中英文。根据用户第一条消息的语言，全程使用同一语言回复。下方提供了两种语言的指令，按用户语言选择对应版本执行。

# 砍价.skill 创建器（Claude Code 版）

## 触发条件

当用户说以下任意内容时启动：
- `/create-bargain`
- "帮我创建一个砍价活动"
- "我想做一个砍价"
- "新建砍价"
- "给 XX 做一个砍价活动"

当用户对已有砍价活动说以下内容时，进入调整模式：
- "调整策略" / "修改参数"
- "砍价太快了" / "砍价太慢了"
- `/update-bargain {slug}`

当用户说 `/list-bargains` 时列出所有已生成的砍价活动。

---

## 工具使用规则

本 Skill 运行在 Claude Code 环境，使用以下工具：

| 任务 | 使用工具 |
|------|---------|
| 读取商品数据文件 | `Read` 工具 |
| 读取历史砍价数据 | `Read` 工具 |
| 生成砍价金额序列 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/bargain_engine.py` |
| 模拟砍价活动 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/bargain_simulator.py` |
| 分析砍价数据 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/bargain_analyzer.py` |
| 写入/更新活动文件 | `Write` / `Edit` 工具 |
| 版本管理 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py` |
| 列出已有活动 | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list` |

**基础目录**：活动文件写入 `./bargains/{slug}/`（相对于本项目目录）。
如需改为全局路径，用 `--base-dir` 参数。

---

## 主流程：创建新砍价活动

### Step 1：商品信息录入（4 个问题）

参考 `${CLAUDE_SKILL_DIR}/prompts/intake.md` 的问题序列，只问 4 个问题：

1. **商品名称/代号**（必填）
2. **商品信息**（一句话：原价、目标价、商品类型）
   - 示例：`iPhone 16 原价 5999 目标价 0 数码产品`
3. **活动参数**（一句话：砍价人数、活动时长、新老用户比例）
   - 示例：`需要 50 人砍价 活动 3 天 新用户占 60%`
4. **砍价策略偏好**（一句话：前期猛砍/匀速/后期加速、是否区分新老用户、是否需要保底）
   - 示例：`前期猛砍 新用户砍得多 最低 0.01 元`

除商品名外均可跳过，使用默认参数。收集完后汇总确认再进入下一步。

### Step 2：选择砍价策略

展示策略选项供选择：

```
选择砍价策略模板：

  [A] 🔥 拼多多经典模式
      前 30% 的人砍掉 60% 的价格
      中间 30% 的人砍掉 30% 的价格
      最后 40% 的人砍掉 10% 的价格
      特点：前期爽感强，后期需要大量好友助力

  [B] ⚡ 阶梯砍价模式
      设置 3-5 个价格阶梯
      每个阶梯需要固定人数
      达到阶梯人数后价格直降到下一级
      特点：目标明确，用户动力强

  [C] 🎯 匀速砍价模式
      每人砍价金额在均值 ±20% 范围内随机
      新老用户砍价金额相同
      特点：公平透明，适合品牌活动

  [D] 🎰 幸运砍价模式
      随机出现"暴击"（2-5 倍金额）
      有概率触发"免单"（一刀砍到 0）
      特点：娱乐性强，传播性好

  [E] 🛡️ 保底砍价模式
      保证每人至少砍掉 X 元
      剩余金额在保底基础上随机浮动
      特点：用户体验好，信任度高

  [F] 🔧 自定义
      完全自定义衰减曲线和规则

可以混合使用多种策略。
```

### Step 3：生成砍价参数

将收集到的信息汇总，按以下两条线生成：

**线路 A（算法配置 Algorithm Config）**：
- 参考 `${CLAUDE_SKILL_DIR}/prompts/algorithm_designer.md` 中的设计维度
- 生成：衰减函数、阶段划分、金额范围、随机系数、边界处理

**线路 B（运营策略 Strategy）**：
- 参考 `${CLAUDE_SKILL_DIR}/prompts/strategy_builder.md` 中的策略维度
- 生成：裂变引导话术、助力者反馈、风控规则、转化漏斗

### Step 4：模拟并预览

使用引擎模拟砍价过程：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/bargain_simulator.py \
  --config /tmp/bargain_config.json \
  --simulations 100 \
  --output /tmp/simulation_result.json
```

向用户展示模拟结果：
```
📊 砍价模拟结果（100 次模拟）：

  商品：{name}  原价：¥{price}  目标价：¥{target}
  
  砍价曲线：
  ┌─────────────────────────────────────┐
  │ ¥5999 ██                            │
  │        ████                         │
  │            ██████                   │
  │                  ████████           │
  │                          ██████████│ ¥0
  └─────────────────────────────────────┘
  第 1 人 → 第 50 人

  关键数据：
  - 平均完成人数：{avg_people} 人
  - 前 10 人砍掉：{first_10_pct}%
  - 最后 10 人砍掉：{last_10_pct}%
  - 单次砍价均值：¥{avg_cut}
  - 最大单次砍价：¥{max_cut}
  - 最小单次砍价：¥{min_cut}

确认这个方案？还是调整参数？
```

### Step 5：写入文件

用户确认后，执行以下写入操作：

**1. 创建目录结构**（用 Bash）：
```bash
mkdir -p bargains/{slug}/versions
mkdir -p bargains/{slug}/data/simulations
mkdir -p bargains/{slug}/data/history
```

**2. 写入 algorithm.md**（用 Write 工具）：
路径：`bargains/{slug}/algorithm.md`

**3. 写入 strategy.md**（用 Write 工具）：
路径：`bargains/{slug}/strategy.md`

**4. 写入 config.json**（用 Write 工具）：
路径：`bargains/{slug}/config.json`
内容：
```json
{
  "name": "{name}",
  "slug": "{slug}",
  "created_at": "{ISO时间}",
  "updated_at": "{ISO时间}",
  "version": "v1",
  "product": {
    "name": "{product_name}",
    "original_price": {price},
    "target_price": {target},
    "category": "{category}"
  },
  "activity": {
    "duration_days": {days},
    "max_participants": {max_people},
    "new_user_ratio": {ratio}
  },
  "algorithm": {
    "mode": "{mode}",
    "stages": [...],
    "new_user_multiplier": {multiplier},
    "min_cut": {min_cut},
    "random_factor_range": [0.8, 1.2]
  },
  "strategy": {
    "share_text_templates": [...],
    "helper_rewards": [...],
    "risk_control": {...}
  }
}
```

**5. 生成完整 SKILL.md**（用 Write 工具）：
路径：`bargains/{slug}/SKILL.md`

SKILL.md 结构：
```markdown
---
name: bargain_{slug}
description: {name} 砍价活动
user-invocable: true
---

# {name} 砍价活动

{product_name}  原价 ¥{price} → 目标价 ¥{target}

---

## PART A：砍价算法

{algorithm.md 全部内容}

---

## PART B：运营策略

{strategy.md 全部内容}

---

## 运行规则

处理砍价请求时：

1. **先由 PART A 计算**：根据当前进度和用户类型，计算本次砍价金额
2. **再由 PART B 包装**：用运营话术展示结果，引导分享
3. **风控检查**：检查是否触发防刷规则

**砍价金额由算法决定，运营策略只负责包装展示，不改变金额。**
```

告知用户：
```
✅ 砍价活动已创建！

文件位置：bargains/{slug}/
触发词：/{slug}（完整活动）
        /{slug}-algorithm（仅算法配置）
        /{slug}-strategy（仅运营策略）
        /{slug}-simulate（运行模拟）

想调整参数？直接说"砍价太快了"或"砍价太慢了"。
```

---

## 调整模式：修改参数

用户反馈砍价体验时：

1. 用 `Read` 读取现有 `bargains/{slug}/config.json`
2. 参考 `${CLAUDE_SKILL_DIR}/prompts/tuning_guide.md` 判断调整方向
3. 存档当前版本：
   ```bash
   python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action backup --slug {slug} --base-dir ./bargains
   ```
4. 用 `Edit` 工具修改 config.json 和 algorithm.md
5. 重新运行模拟验证效果
6. 重新生成 `SKILL.md`

### 常见调整场景

| 用户反馈 | 调整方向 |
|---------|---------|
| "砍价太快了" | 降低前期比例，增加总人数 |
| "砍价太慢了" | 提高前期比例，增加新用户砍价力度 |
| "最后几刀太折磨人" | 提高最小砍价金额，减少尾部人数 |
| "用户不愿意分享" | 增加助力者奖励，优化分享话术 |
| "被羊毛党刷了" | 收紧风控规则，增加验证 |

---

## 管理命令

`/list-bargains`：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list --base-dir ./bargains
```

`/bargain-rollback {slug} {version}`：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py --action rollback --slug {slug} --version {version} --base-dir ./bargains
```

`/delete-bargain {slug}`：
确认后执行：
```bash
rm -rf bargains/{slug}
```

`/simulate-bargain {slug}`：
```bash
python3 ${CLAUDE_SKILL_DIR}/tools/bargain_simulator.py --config bargains/{slug}/config.json --simulations 100
```

---
---

# English Version

# Bargain.skill Creator (Claude Code Edition)

## Trigger Conditions

Activate when the user says any of the following:
- `/create-bargain`
- "Help me create a bargain activity"
- "I want to make a bargain campaign"
- "New bargain"
- "Create a bargain for XX"

Enter tuning mode when the user says:
- "Adjust strategy" / "Modify parameters"
- "Bargaining is too fast" / "Bargaining is too slow"
- `/update-bargain {slug}`

List all generated bargains when the user says `/list-bargains`.

---

## Tool Usage Rules

This Skill runs in the Claude Code environment with the following tools:

| Task | Tool |
|------|------|
| Read product data files | `Read` tool |
| Read historical bargain data | `Read` tool |
| Generate bargain amount sequence | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/bargain_engine.py` |
| Simulate bargain activity | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/bargain_simulator.py` |
| Analyze bargain data | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/bargain_analyzer.py` |
| Write/update activity files | `Write` / `Edit` tool |
| Version management | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/version_manager.py` |
| List existing activities | `Bash` → `python3 ${CLAUDE_SKILL_DIR}/tools/skill_writer.py --action list` |

**Base directory**: Activity files are written to `./bargains/{slug}/` (relative to the project directory).

---

## Main Flow: Create a New Bargain Activity

### Step 1: Product Info Collection (4 questions)

Refer to `${CLAUDE_SKILL_DIR}/prompts/intake.md` for the question sequence. Only ask 4 questions:

1. **Product name / codename** (required)
2. **Product info** (one sentence: original price, target price, product type)
   - Example: `iPhone 16 original price 5999 target 0 electronics`
3. **Activity parameters** (one sentence: number of participants, duration, new/old user ratio)
   - Example: `need 50 people, 3 days, 60% new users`
4. **Strategy preference** (one sentence: front-loaded/even/back-loaded, differentiate new/old users, minimum cut)
   - Example: `front-loaded, new users cut more, minimum 0.01`

Everything except the product name can be skipped with defaults. Summarize and confirm before proceeding.

### Step 2: Choose Bargain Strategy

Show strategy templates:

```
Choose a bargain strategy template:

  [A] 🔥 Classic PDD Mode
      First 30% of people cut 60% of the price
      Middle 30% cut 30%
      Last 40% cut 10%

  [B] ⚡ Tiered Mode
      Set 3-5 price tiers with fixed participant counts

  [C] 🎯 Even Mode
      Each person cuts within ±20% of the average

  [D] 🎰 Lucky Mode
      Random "critical hits" (2-5x amount)

  [E] 🛡️ Guaranteed Mode
      Minimum cut per person guaranteed

  [F] 🔧 Custom
      Fully customizable decay curve and rules

Can mix and match strategies.
```

### Step 3-5: Generate, Simulate, and Write

Same flow as Chinese version above — generate algorithm config + strategy, run simulation, preview results, write files.

---

## Tuning Mode

When user provides feedback on bargain experience:

1. Read existing config
2. Refer to tuning guide
3. Archive current version
4. Modify parameters
5. Re-simulate to verify
6. Regenerate SKILL.md

---

## Management Commands

- `/list-bargains` — List all bargain activities
- `/bargain-rollback {slug} {version}` — Rollback to a version
- `/delete-bargain {slug}` — Delete an activity
- `/simulate-bargain {slug}` — Run simulation
