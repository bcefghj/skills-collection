# 增量 Merge 逻辑

## 目标

当用户追加新的聊天记录或信息时，将增量内容合并到已有的 Skill 文件中，而不是覆盖。

## Merge 原则

1. **只增不删**：新内容补充已有内容，不删除或替换已有结论
2. **冲突处理**：如果新内容与已有结论矛盾，保留两者，标注"最新观察"
3. **时间标记**：增量内容标注追加时间
4. **版本备份**：merge 前必须备份当前版本

## Merge 流程

### Step 1：读取现有文件

```
Read dates/{slug}/memories.md
Read dates/{slug}/persona.md
Read dates/{slug}/strategy.md
Read dates/{slug}/meta.json
```

### Step 2：分析增量内容

对新内容执行与首次创建相同的分析流程：
- memories_analyzer.md → 新的记忆
- persona_analyzer.md → 新的性格发现
- strategy_analyzer.md → 策略更新

### Step 3：对比和合并

#### memories.md 合并规则

- 时间线：按时间顺序插入新节点
- 聊天画像：更新统计数据（主动性、回复速度等可能变化）
- 情感地图：追加新的甜蜜/转折时刻
- 偏好档案：补充新发现的偏好

#### persona.md 合并规则

- Layer 0：仅在发现新的硬规则时追加
- Layer 1：基本不变，除非有重大新发现
- Layer 2：根据新聊天记录更新表达风格统计
- Layer 3：追加新的情绪反应案例
- Layer 4：根据关系发展更新行为模式

#### strategy.md 合并规则

- 关系阶段：可能需要更新（如从"聊天期"推进到"暧昧期"）
- 好感度：根据新的互动重新评估
- 策略建议：根据阶段变化更新
- 约会方案：保留已有方案，补充新方案
- 避雷指南：追加新发现的雷区

### Step 4：写入更新

使用 `Edit` 工具对各文件进行增量更新（非覆盖）。

### Step 5：更新 meta.json

```json
{
  "updated_at": "{new_timestamp}",
  "version": "v{N+1}",
  "knowledge_sources": [...原有列表, ...新增文件]
}
```

### Step 6：重新生成 SKILL.md

合并最新的 memories.md + persona.md + strategy.md 生成新的 `dates/{slug}/SKILL.md`。
