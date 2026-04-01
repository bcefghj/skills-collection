# 安装说明

## 快速安装

### Cursor

```bash
# 方式一：安装到当前项目
mkdir -p .cursor/skills
git clone https://github.com/bcefghj/gift-skill .cursor/skills/create-gift

# 方式二：安装到全局（所有项目可用）
git clone https://github.com/bcefghj/gift-skill ~/.cursor/skills/create-gift
```

### Claude Code

```bash
# 方式一：安装到当前项目
mkdir -p .claude/skills
git clone https://github.com/bcefghj/gift-skill .claude/skills/create-gift

# 方式二：安装到全局
git clone https://github.com/bcefghj/gift-skill ~/.claude/skills/create-gift
```

### OpenClaw

```bash
git clone https://github.com/bcefghj/gift-skill ~/.openclaw/workspace/skills/create-gift
```

---

## 依赖安装（可选）

基础推荐功能不需要任何依赖。如果需要使用数据分析功能（聊天记录解析、社交媒体分析等），请安装依赖：

```bash
cd <skill-directory>
pip3 install -r requirements.txt
```

---

## 数据源配置

### 微信聊天记录

需要先用第三方工具导出聊天记录：

1. **WechatExporter**（推荐）：https://github.com/BlueMatthew/WechatExporter
   - 支持 macOS/Windows
   - 导出为 txt 或 html 格式

2. **留痕**：https://github.com/LC044/WeChatMsg
   - 支持 Windows
   - 导出为 txt/csv/html

导出后，在使用 Skill 时选择"聊天记录"选项并提供文件路径。

### 社交媒体

- **微博**：设置 → 账号安全 → 数据下载
- **小红书**：我 → 设置 → 账号与安全 → 个人数据下载
- **Instagram**：设置 → 你的活动 → 下载你的信息
- **豆瓣**：暂无官方导出，可用浏览器插件

### 购物记录

- 截图淘宝/京东/拼多多的购物车或订单页面
- Skill 会通过图片识别分析购物偏好

---

## 验证安装

安装完成后，在 Cursor Agent 或 Claude Code 中输入：

```
/create-gift
```

如果看到 Skill 的引导问题，说明安装成功！

---

## 常见问题

### Q: Skill 没有被识别？

确认文件夹结构正确：
```
.cursor/skills/create-gift/
├── SKILL.md      ← 必须有这个文件
├── prompts/
├── tools/
└── ...
```

### Q: Python 工具报错？

```bash
pip3 install -r requirements.txt
```

### Q: 如何更新到最新版？

```bash
cd <skill-directory>
git pull origin main
```
