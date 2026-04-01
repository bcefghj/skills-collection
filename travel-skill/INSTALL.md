# 安装说明

## Claude Code

重要：Claude Code 从 git 仓库根目录的 `.claude/skills/` 查找 skill。请在正确的位置执行。

```bash
# 安装到当前项目（在 git 仓库根目录执行）
mkdir -p .claude/skills
git clone https://github.com/bcefghj/travel-skill .claude/skills/create-trip

# 或安装到全局（所有项目都能用）
git clone https://github.com/bcefghj/travel-skill ~/.claude/skills/create-trip
```

## Cursor

```bash
# 安装到 Cursor skills 目录
mkdir -p ~/.cursor/skills-cursor
git clone https://github.com/bcefghj/travel-skill ~/.cursor/skills-cursor/travel
```

然后在 Cursor 的 Agent Skills 配置中添加该 skill 的路径。

## OpenClaw

```bash
git clone https://github.com/bcefghj/travel-skill ~/.openclaw/workspace/skills/create-trip
```

## 依赖（可选）

```bash
pip3 install -r requirements.txt
```

`pypinyin` 用于将中文目的地名转为 slug（如 "东京" → `tokyo`）。如果不安装，需手动指定英文 slug。

## 验证安装

安装完成后，在 Claude Code 中输入：

```
/create-trip
```

如果看到提示"我来帮你规划一场完美旅行！"，说明安装成功。

## 常见问题

**Q：我没有 Claude Code，可以用吗？**
A：核心的 SKILL.md 和 prompts 目录可以作为 prompt 模板使用。tools 目录的 Python 脚本可以独立运行。

**Q：工具脚本报错怎么办？**
A：确保 Python 3.10+ 已安装。运行 `pip3 install -r requirements.txt` 安装依赖。

**Q：生成的行程文件在哪？**
A：在项目目录下的 `trips/{slug}/` 文件夹中。
