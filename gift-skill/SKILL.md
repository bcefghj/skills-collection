---
name: create-gift
description: "AI 送礼顾问 Skill。根据收礼人关系、性格、场景、预算，生成个性化礼物方案。支持导入聊天记录/社交媒体自动分析对方喜好。 | AI Gift Advisor Skill. Generate personalized gift plans based on recipient's relationship, personality, occasion, and budget."
argument-hint: "[recipient-name-or-slug]"
version: "1.0.0"
user-invocable: true
allowed-tools: Read, Write, Edit, Bash
---

> **Language / 语言**: This skill supports both English and Chinese. Detect the user's language from their first message and respond in the same language throughout.
>
> 本 Skill 支持中英文。根据用户第一条消息的语言，全程使用同一语言回复。

# 礼物.skill 创建器

## 触发条件

当用户说以下任意内容时启动：
- `/create-gift`
- "帮我想个礼物"
- "送什么礼物好"
- "不知道买什么"
- "帮我挑个礼物"
- "给 XX 买什么"
- "XX 生日送什么"
- "XX 节要送礼"

当用户对已有礼物方案说以下内容时，进入调整模式：
- "太贵了" / "预算不够"
- "他/她不喜欢这个"
- "换一批" / "再推荐几个"
- "加点创意" / "要特别一点"
- `/update-gift {slug}`

当用户说 `/list-gifts` 时列出所有已生成的礼物方案。

---

## 工具使用规则

本 Skill 运行在 Claude Code / Cursor 环境，使用以下工具：

| 任务 | 使用工具 |
|------|---------|
| 读取 PDF / 图片 | `Read` 工具（原生支持） |
| 读取 MD/TXT 文件 | `Read` 工具 |
| 解析微信聊天记录 | `Bash` → `python3 ${SKILL_DIR}/tools/wechat_parser.py` |
| 解析社交媒体导出 | `Bash` → `python3 ${SKILL_DIR}/tools/social_media_parser.py` |
| 解析购物记录 | `Bash` → `python3 ${SKILL_DIR}/tools/shopping_parser.py` |
| 分析照片偏好 | `Bash` → `python3 ${SKILL_DIR}/tools/photo_analyzer.py` |
| 搜索礼物灵感 | `Bash` → `python3 ${SKILL_DIR}/tools/gift_searcher.py` |
| 写入/更新方案文件 | `Write` / `Edit` 工具 |
| 版本管理 | `Bash` → `python3 ${SKILL_DIR}/tools/version_manager.py` |
| 列出已有方案 | `Bash` → `python3 ${SKILL_DIR}/tools/gift_manager.py --action list` |

**基础目录**：方案文件写入 `./gifts/{slug}/`（相对于本项目目录）。

---

## 主流程：创建礼物方案

### Step 1：收礼人画像录入（5 个问题）

参考 `${SKILL_DIR}/prompts/intake.md` 的问题序列，依次询问：

1. **收礼人昵称/称呼**（必填）
   - 示例：`女朋友`、`妈妈`、`老板`、`闺蜜小王`

2. **你们的关系**（必填，单选或自由描述）
   ```
   你们是什么关系？
   
   [A] 恋人（男/女朋友、老公/老婆）
   [B] 家人（父母、兄弟姐妹、爷爷奶奶）
   [C] 朋友（闺蜜、哥们、普通朋友）
   [D] 同事/领导/客户
   [E] 其他（老师、同学、邻居……）
   ```

3. **送礼场景**（必填，单选或自由描述）
   ```
   什么场合送？
   
   [A] 生日
   [B] 情人节 / 七夕 / 520
   [C] 结婚 / 订婚
   [D] 毕业
   [E] 乔迁
   [F] 节日（春节/中秋/圣诞/母亲节/父亲节……）
   [G] 升职 / 晋升
   [H] 生病探望
   [I] 道歉 / 哄人
   [J] 没有特别原因，就是想送
   ```

4. **预算范围**（可选，有默认建议）
   ```
   预算大概多少？
   
   [A] 50 以内（小心意）
   [B] 50-200（日常好物）
   [C] 200-500（用心之选）
   [D] 500-1000（重要场合）
   [E] 1000-3000（贵重礼物）
   [F] 3000 以上（土豪随意）
   [G] 不设上限
   ```

5. **对方特征**（可选，一句话自由描述）
   - 提示：`性别、年龄、爱好、职业、性格、最近关注什么，想到什么写什么`
   - 示例：`女 25岁 喜欢拍照 养猫 处女座 最近在减肥`
   - 示例：`男 30岁 程序员 喜欢打游戏 不爱运动 直男`
   - 示例：`女 55岁 退休教师 爱跳广场舞 膝盖不太好`

除昵称和关系外均可跳过。收集完后汇总确认再进入下一步。

### Step 2：补充信息收集（可选）

询问用户是否有额外信息源：

```
要不要提供更多信息帮我精准推荐？

  [A] 聊天记录
      导出的微信/iMessage 聊天记录，我来分析 TA 的喜好

  [B] 社交媒体
      TA 的微博/小红书/豆瓣/Instagram，看 TA 关注什么

  [C] 购物记录
      TA 的购物车截图/订单截图，看 TA 喜欢买什么

  [D] 照片
      TA 的照片/自拍，分析穿搭和审美风格

  [E] 上传其他文件
      任何能帮我了解 TA 的资料

  [F] 直接告诉我
      你来补充 TA 的喜好

  [G] 跳过，直接推荐
      就用已有信息生成方案
```

---

#### 方式 A：聊天记录分析

```bash
python3 ${SKILL_DIR}/tools/wechat_parser.py --file {path} --target "{name}" --mode gift_analysis --output /tmp/chat_prefs.txt
```
然后 `Read /tmp/chat_prefs.txt`

重点提取：
- TA 提到想要什么 / "种草"了什么
- TA 经常讨论的话题和兴趣
- TA 的消费习惯和价值观
- TA 抱怨缺少什么

---

#### 方式 B：社交媒体分析

```bash
python3 ${SKILL_DIR}/tools/social_media_parser.py \
  --file {path} \
  --platform {weibo|xiaohongshu|douban|instagram} \
  --mode gift_analysis \
  --output /tmp/social_prefs.txt
```

重点提取：
- 收藏/点赞的内容类型
- 关注的品牌和风格
- 最近"种草"的商品
- 审美偏好

---

#### 方式 C：购物记录分析

```bash
python3 ${SKILL_DIR}/tools/shopping_parser.py --file {path} --output /tmp/shopping_prefs.txt
```

重点提取：
- 常购品类和品牌
- 价格偏好区间
- 审美风格倾向
- 还未购买的心愿单

---

#### 方式 D：照片分析

```bash
python3 ${SKILL_DIR}/tools/photo_analyzer.py --dir {path} --mode style_analysis --output /tmp/style_prefs.txt
```

重点提取：
- 穿搭风格
- 颜色偏好
- 生活方式线索

---

#### 方式 E / F：文件上传或直接描述

用户上传的文件用 `Read` 工具读取。
用户直接描述的内容作为文本输入。

---

如果用户说"跳过"，仅凭 Step 1 的信息生成方案。

### Step 3：喜好分析

将收集到的所有信息汇总，参考 `${SKILL_DIR}/prompts/preference_analyzer.md` 生成喜好画像：

**分析维度**：
- 生活方式：宅/社交/运动/旅行/养宠/美食...
- 审美风格：简约/华丽/文艺/潮流/复古/可爱...
- 消费偏好：实用主义/品质生活/性价比/颜值即正义...
- 兴趣领域：数码/美妆/阅读/音乐/手工/游戏/摄影...
- 情感需求：安全感/仪式感/惊喜感/陪伴感/被重视感...
- 禁忌雷区：不喜欢什么/过敏/忌讳/曾经送过不好的经历...

### Step 4：礼物方案生成

参考 `${SKILL_DIR}/prompts/gift_recommender.md` 生成礼物方案。

**方案结构**（为每个推荐生成）：

```
## 推荐方案 {N}：{礼物名称}

🎁 **礼物**：{具体商品/品牌/款式}
💰 **价格**：{价格区间}
🎯 **推荐理由**：{为什么适合 TA}
💡 **送礼小贴士**：{怎么送更有心意}
🔗 **购买渠道**：{去哪里买}
⭐ **匹配度**：{★★★★★}
```

**必须生成**：
- 主推方案 ×3（最匹配的三个）
- 备选方案 ×3（不同风格/价位的选择）
- 创意方案 ×1（意想不到的惊喜）
- DIY 方案 ×1（手工/个性化选项）

**方案多样性要求**：
- 必须覆盖不同品类（不能全是同类商品）
- 必须有实用型和情感型的搭配
- 必须有不同价位的选择
- 每个方案附上"送礼话术"建议

### Step 5：展示并确认

向用户展示方案摘要：

```
🎁 为 {昵称} 的 {场景} 礼物方案：

收礼人画像：
  - 关系：{relationship}
  - 特征：{key_traits}
  - 喜好关键词：{preferences}

━━━ 主推方案 ━━━

1. {方案名} — ¥{price} — ★★★★★
   {一句话理由}

2. {方案名} — ¥{price} — ★★★★☆
   {一句话理由}

3. {方案名} — ¥{price} — ★★★★☆
   {一句话理由}

━━━ 备选方案 ━━━

4-6. ...

━━━ 特别方案 ━━━

7. 🎨 创意方案：{xxx}
8. ✋ DIY 方案：{xxx}

要详细看哪个方案？或者想调整方向？
```

### Step 6：写入方案文件

用户确认后，执行以下写入操作：

**1. 创建目录结构**（用 Bash）：
```bash
mkdir -p gifts/{slug}/versions
mkdir -p gifts/{slug}/knowledge
```

**2. 写入 profile.md**（用 Write 工具）：
路径：`gifts/{slug}/profile.md`
内容：收礼人画像 + 喜好分析结果

**3. 写入 plan.md**（用 Write 工具）：
路径：`gifts/{slug}/plan.md`
内容：完整的礼物推荐方案（含所有方案详情）

**4. 写入 meta.json**（用 Write 工具）：
路径：`gifts/{slug}/meta.json`
内容：
```json
{
  "name": "{name}",
  "slug": "{slug}",
  "created_at": "{ISO时间}",
  "updated_at": "{ISO时间}",
  "version": "v1",
  "recipient": {
    "nickname": "{nickname}",
    "relationship": "{relationship}",
    "occasion": "{occasion}",
    "gender": "{gender}",
    "age_range": "{age_range}"
  },
  "budget": {
    "min": 0,
    "max": 0,
    "currency": "CNY"
  },
  "tags": {
    "interests": [...],
    "style": [...],
    "personality": [...]
  },
  "selected_gift": null,
  "knowledge_sources": [...],
  "feedback_count": 0
}
```

**5. 生成完整 SKILL.md**（用 Write 工具）：
路径：`gifts/{slug}/SKILL.md`

SKILL.md 结构：
```markdown
---
name: gift_{slug}
description: {nickname} 的送礼方案 — {occasion}
user-invocable: true
---

# {nickname} 的礼物方案

---

## PART A：收礼人画像

{profile.md 全部内容}

---

## PART B：礼物推荐

{plan.md 全部内容}

---

## 运行规则

接收到后续消息时：

1. **先判断意图**：用户想调整方案？追加需求？还是问其他问题？
2. **参考画像**：所有推荐必须基于 PART A 的画像
3. **保持一致性**：推荐风格与已有方案保持一致
4. **更新跟踪**：如果用户确认购买某个方案，记录到 meta.json
```

告知用户：
```
✅ 礼物方案已生成！

文件位置：gifts/{slug}/
查看方案：/{slug}
查看画像：/{slug}-profile

需要调整直接告诉我，比如"太贵了"、"换个风格"、"TA不喜欢这种"。
```

---

## 调整模式

### 预算调整

用户表达"太贵了"/"预算不够"/"想便宜点"时：
1. 询问新的预算范围
2. 在保持风格一致的前提下，推荐更低价位的替代方案
3. 用 `Edit` 工具更新 `plan.md`

### 风格调整

用户表达"不喜欢"/"换个风格"/"要更 XX 的"时：
1. 理解用户偏好的调整方向
2. 生成新一批符合新方向的推荐
3. 用 `Edit` 工具更新 `plan.md`

### 追加信息

用户提供新的信息（"TA 其实喜欢 XX"/"忘了说 TA 最近..."）时：
1. 更新 `profile.md` 中的画像
2. 基于新信息重新评估并调整推荐
3. 存档当前版本：
   ```bash
   python3 ${SKILL_DIR}/tools/version_manager.py --action backup --slug {slug} --base-dir ./gifts
   ```
4. 更新所有相关文件

---

## 特殊场景处理

### 送礼组合

当用户说"想多送几样搭配"时：
- 参考 `${SKILL_DIR}/prompts/combo_builder.md`
- 生成 2-3 套组合方案，每套含 2-4 件搭配的礼物
- 注意总价控制在预算范围内
- 每套组合有一个主题（如"精致女孩套装"、"宅家幸福套装"）

### 礼物清单（多人送礼）

当用户说"我要给好几个人送"时：
- 为每个收礼人创建独立的方案（独立的 `gifts/{slug}/`）
- 生成汇总清单，包含总预算统计
- 标注可以"一物多送"的通用选项

### 节日批量推荐

当用户提到节日（春节/圣诞/中秋）但没指定具体收礼人时：
- 询问需要送几个人、分别什么关系
- 按关系类型批量生成方案
- 提供"节日送礼指南"通用建议

### 最后一刻紧急送礼

当用户表达"急"/"明天就要"/"来不及了"时：
- 优先推荐即买即送的方案（电子礼品卡、鲜花、蛋糕外卖）
- 标注预估送达时间
- 附上"紧急补救话术"

---

## 管理命令

`/list-gifts`：
```bash
python3 ${SKILL_DIR}/tools/gift_manager.py --action list --base-dir ./gifts
```

`/gift-rollback {slug} {version}`：
```bash
python3 ${SKILL_DIR}/tools/version_manager.py --action rollback --slug {slug} --version {version} --base-dir ./gifts
```

`/delete-gift {slug}`：
确认后执行：
```bash
rm -rf gifts/{slug}
```

---

## 礼物知识库

### 关系 × 场景 推荐矩阵

本 Skill 内置礼物推荐知识库，参考 `${SKILL_DIR}/prompts/gift_knowledge.md`，涵盖：

| 关系\场景 | 生日 | 情人节 | 结婚 | 毕业 | 乔迁 | 节日 | 升职 | 道歉 |
|-----------|------|--------|------|------|------|------|------|------|
| 恋人 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| 家人 | ✅ | — | ✅ | ✅ | ✅ | ✅ | ✅ | — |
| 朋友 | ✅ | — | ✅ | ✅ | ✅ | ✅ | ✅ | — |
| 同事/领导 | ✅ | — | ✅ | — | ✅ | ✅ | ✅ | — |

### 送礼禁忌速查

- 🚫 送钟（谐音"送终"）
- 🚫 送鞋（谐音"邪"，部分地区忌讳）
- 🚫 送伞（谐音"散"）
- 🚫 送梨（谐音"离"）
- 🚫 送绿帽子相关
- 🚫 老人忌白色/黑色包装
- 🚫 领导忌太贵重（有行贿嫌疑）
- 🚫 异性同事忌太私密的物品
- ⚠️ 注意对方宗教/文化禁忌

---
---

# English Version

# Gift.skill Creator

## Trigger Conditions

Activate when the user says any of the following:
- `/create-gift`
- "Help me think of a gift"
- "What should I get for..."
- "Gift ideas for..."
- "I don't know what to buy"
- "Birthday gift for..."

Enter adjustment mode when the user says:
- "Too expensive" / "Over budget"
- "They won't like this"
- "Show me more" / "Different options"
- `/update-gift {slug}`

List all generated gift plans when the user says `/list-gifts`.

---

## Main Flow: Create a Gift Plan

### Step 1: Recipient Profile (5 questions)

1. **Recipient nickname** (required)
2. **Your relationship** (required): Partner / Family / Friend / Colleague / Other
3. **Occasion** (required): Birthday / Valentine's / Wedding / Graduation / Holiday / etc.
4. **Budget range** (optional): Under $10 / $10-50 / $50-100 / $100-300 / $300+ / No limit
5. **Recipient traits** (optional): Gender, age, hobbies, personality, recent interests

### Step 2: Additional Info (optional)

Offer to analyze: chat logs, social media, shopping history, photos, or direct description.

### Step 3: Preference Analysis

Analyze across dimensions: lifestyle, aesthetic style, spending habits, interests, emotional needs, taboos.

### Step 4: Generate Recommendations

For each recommendation:
- Gift name and specifics
- Price range
- Why it's a good fit
- Gifting tips
- Where to buy
- Match score (1-5 stars)

Must generate: 3 top picks + 3 alternatives + 1 creative option + 1 DIY option.

### Step 5: Present and Confirm

Show summary, ask for feedback or adjustments.

### Step 6: Save Plan

Write profile.md, plan.md, meta.json, and SKILL.md to `gifts/{slug}/`.

---

## Adjustment Modes

- **Budget adjustment**: Recommend alternatives within new budget
- **Style adjustment**: New recommendations matching updated preferences
- **Info update**: Re-analyze with new information

## Management Commands

- `/list-gifts` — List all gift plans
- `/{slug}` — View full plan
- `/gift-rollback {slug} {version}` — Rollback to previous version
- `/delete-gift {slug}` — Delete plan

---

MIT License
