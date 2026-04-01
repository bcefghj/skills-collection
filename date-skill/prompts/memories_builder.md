# Memories 生成模板

## 输出结构

根据 `memories_analyzer.md` 提取的结果，按以下结构生成 `memories.md`：

```markdown
# {name} - 约会记忆

## 认识时间线

- **认识方式**：{how_met}
- **开始聊天**：{first_chat_date}
- **第一次见面**：{first_meet_date / "尚未见面"}
- **当前阶段**：{current_stage}

### 重要节点

{按时间排列的重要事件}

## 聊天画像

### 节奏特征
- **主动性**：{who_initiates}
- **回复速度**：{reply_speed_pattern}
- **活跃时段**：{active_hours}
- **消息风格**：{message_style}

### 聊天偏好
- **喜欢聊的**：{preferred_topics}
- **回避的话题**：{avoided_topics}
- **专属暗号**：{inside_jokes / "暂无"}

## 情感地图

### 甜蜜时刻
{列出关键的甜蜜互动}

### 转折时刻
{列出关系中的转折点}

### 升温信号
{列出对方释放过的好感信号}

## ta的偏好档案

- **饮食**：{food_preferences}
- **活动**：{activity_preferences}
- **审美**：{aesthetic_preferences}
- **作息**：{schedule}
- **重要日期**：{important_dates}

## Correction 记录
{纠正记录，初始为空}
```

## 生成规则

1. 只包含有证据支撑的内容，不编造
2. 信息不足的部分标注"待补充"
3. 使用轻松的语气，但保持准确
4. 时间线要具体到日期（如果有的话）
5. 情感判断要保守，标注确定程度
