# 详细安装说明

## Cursor 安装

### 方式一：全局安装（推荐）

所有项目都能使用：

```bash
git clone https://github.com/bcefghj/boyfriend-skill ~/.cursor/skills/boyfriend-coach
```

### 方式二：项目安装

仅当前项目可用：

```bash
# 在项目根目录执行
mkdir -p .cursor/skills
git clone https://github.com/bcefghj/boyfriend-skill .cursor/skills/boyfriend-coach
```

## Claude Code 安装

```bash
# 项目安装
mkdir -p .claude/skills
git clone https://github.com/bcefghj/boyfriend-skill .claude/skills/boyfriend-coach

# 或全局安装
git clone https://github.com/bcefghj/boyfriend-skill ~/.claude/skills/boyfriend-coach
```

## 依赖安装（可选）

仅在需要解析聊天记录文件时安装：

```bash
cd boyfriend-skill
pip3 install -r requirements.txt
```

### 依赖说明

| 包 | 用途 | 是否必须 |
|----|------|---------|
| beautifulsoup4 | 解析 HTML 格式的微信聊天记录 | 仅导入 HTML 记录时 |

## 验证安装

安装完成后，在 Cursor / Claude Code 中输入：

```
/boyfriend-coach 她说"随便"是什么意思
```

如果能看到分析结果，说明安装成功。

## 常见问题

### Q: 安装后找不到 Skill？
A: 确认 clone 到了正确的目录。Cursor 的 skills 目录在 `~/.cursor/skills/`。

### Q: 解析聊天记录报错？
A: 运行 `pip3 install -r requirements.txt` 安装依赖。

### Q: iMessage 读取失败？
A: 需要给 Cursor / 终端 Full Disk Access 权限：系统设置 → 隐私与安全性 → Full Disk Access。
