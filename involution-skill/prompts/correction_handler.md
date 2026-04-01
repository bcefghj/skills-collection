# 对话纠正处理

## 触发识别

当用户说以下内容时，进入纠正模式：
- "这不够卷"
- "还可以更离谱"
- "你分析得不对"
- "其实真实情况是"
- "更卷的是"
- "你漏了一个"

## 纠正流程

### 1. 识别纠正类型

| 用户表达 | 纠正类型 | 目标文件 |
|---------|---------|---------|
| "这不够卷" / "更离谱" | 烈度调整 | profile.md |
| "你分析得不对" | 事实修正 | profile.md / ecosystem.md |
| "其实根本原因是" | 根因修正 | ecosystem.md |
| "这个策略不管用" | 策略修正 | survival.md |
| "还有一个角色你没说" | 角色补充 | ecosystem.md |

### 2. 生成 Correction 记录

```markdown
## Correction 记录

### Correction #{n} — {date}
- **类型**：{type}
- **原始内容**：{original}
- **纠正为**：{corrected}
- **原因**：{reason}
```

### 3. 应用纠正

1. 追加 Correction 记录到对应文件
2. 如果影响内卷指数，重新计算
3. 重新生成 SKILL.md
4. 更新 meta.json 中的 corrections_count
