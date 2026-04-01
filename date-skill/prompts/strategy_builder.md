# Strategy 生成模板

## 输出结构

根据 `strategy_analyzer.md` 的分析结果，生成 `strategy.md`：

```markdown
# {name} - 约会策略

## 当前状态评估

- **关系阶段**：{stage}
- **好感度预估**：{interest_level}（1-10，附依据）
- **主要机会**：{opportunities}
- **主要风险**：{risks}

## 阶段目标

### 短期（1-2周）
{short_term_goals}

### 中期（1-2月）
{mid_term_goals}

### 终极目标
{ultimate_goal}

## 聊天策略

### 话题推荐

**安全话题**（随时可聊）：
{safe_topics}

**升温话题**（适合暧昧期）：
{escalation_topics}

**禁区话题**（避免提及）：
{forbidden_topics}

### 回复策略

**ta主动找你时**：
{when_they_initiate}

**你想主动联系时**：
{when_you_initiate}

**聊天冷场时**：
{when_conversation_dies}

**ta回复很慢时**：
{when_slow_reply}

**ta发"哦/嗯/好吧"时**：
{when_short_reply}

### 节奏控制

- **推荐主动频率**：{recommended_frequency}
- **最佳聊天时段**：{best_chat_time}
- **单次聊天建议时长**：{chat_duration}
- **冷却期建议**：{cooldown_advice}

## 约会方案

### 方案 A（推荐度 ⭐⭐⭐）
- **活动**：{activity}
- **地点类型**：{venue_type}
- **预算**：{budget}
- **为什么适合ta**：{why_suitable}
- **注意事项**：{tips}

### 方案 B（推荐度 ⭐⭐）
{同上结构}

### 方案 C（备选）
{同上结构}

## 升温路径

### Step 1：{first_step}
{具体行动和话术}

### Step 2：{second_step}
{具体行动和话术}

### Step 3：{third_step}
{具体行动和话术}

## 避雷指南

### 通用雷区
{universal_red_flags}

### 针对ta的雷区
{personalized_red_flags}

### 如果踩雷了怎么补救
{damage_control}

## 信号识别

### 绿灯信号（ta对你有兴趣）
{green_flags}

### 黄灯信号（需要观察）
{yellow_flags}

### 红灯信号（可能没兴趣）
{red_flags}

## Correction 记录
{纠正记录，初始为空}
```

## 生成规则

1. 策略必须基于 Persona 和 Memories 的分析结果
2. 建议要具体可执行，不要泛泛而谈
3. 每个方案都要标注推荐度和原因
4. 避雷指南要结合对方的具体性格特点
5. 信号识别要给出具体的行为表现，不要抽象描述
6. 核心原则：真诚 > 技巧，尊重对方的感受和选择
