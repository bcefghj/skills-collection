# memories.md 生成模板

根据 memories_analyzer.md 的分析结果，生成最终的 memories.md 文件。

---

## 输出结构

```markdown
# {name} — 共同回忆

## 友谊档案

- **怎么认识的**：{how_met}
- **认识多久**：{duration}
- **当前状态**：{current_status}

## 友谊时间线

| 时间 | 事件 |
|------|------|
| {time} | {event} |
| ... | ... |

## 名场面

### {scene_title_1}
{detailed_description}

### {scene_title_2}
{detailed_description}

...

## 日常局

- **{activity_name}**：{description}（频率：{frequency}，地点：{location}）
- ...

## 专属梗

- **{meme_keyword}**：{origin_story}（使用场景：{context}）
- ...

## 共同圈子

- **{friend_name}**：{role_in_group}
- ...

## Correction 记录

（初始为空，由进化模式追加）
```

---

## 生成规则

1. 时间线按时间正序排列
2. 名场面按"精彩程度"排序，最精彩的在前
3. 日常局写明频率和地点
4. 专属梗必须写清起源，否则 Persona 引用时会失去语境
5. 没有的部分留空但保留标题，方便后续进化追加
6. 保持语言风格轻松，像在给另一个朋友讲你们的故事
