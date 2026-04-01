# 增量 Merge 逻辑

## 目标

当用户追加新的聊天记录或信息时，将新内容融合进已有的档案中，不覆盖已有结论。

## 原则

1. **只加不减**：新信息只能补充和修正，不能删除已有内容
2. **冲突处理**：如果新信息与旧结论矛盾，标注为"更新"并保留旧结论作为参考
3. **时间标记**：每次 merge 标注时间和来源
4. **变化追踪**：记录哪些维度发生了变化

## Merge 流程

### Step 1：读取现有档案
- `Read` communication.md
- `Read` persona.md

### Step 2：分析新内容
- 按 communication_analyzer.md 和 persona_analyzer.md 的维度分析新内容
- 标注哪些是新发现，哪些与现有结论一致，哪些矛盾

### Step 3：生成 Merge Diff

```markdown
## Merge 报告 — {date}

### 新发现
- {新的沟通特征}
- {新的性格特征}

### 加强确认
- {与现有结论一致的发现，增强置信度}

### 需要更新
- 旧结论：{xxx}
- 新发现：{xxx}
- 建议：{更新/保留/标注待确认}

### 无变化
- {未发现新信息的维度}
```

### Step 4：执行 Merge

用 `Edit` 工具将新内容追加到对应文件的对应章节。

### Step 5：重新生成 SKILL.md

合并最新的 communication.md + persona.md → 重新生成 girlfriends/{slug}/SKILL.md
