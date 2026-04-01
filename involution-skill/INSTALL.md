# 内卷.skill 安装说明

---

## 选择你的平台

### A. Claude Code（推荐）

本项目遵循官方 [AgentSkills](https://agentskills.io) 标准，整个 repo 就是 skill 目录。克隆到 Claude skills 目录即可：

```bash
# ⚠️ 必须在 git 仓库根目录执行！
cd $(git rev-parse --show-toplevel)

# 方式 1：安装到当前项目
mkdir -p .claude/skills
git clone https://github.com/bcefghj/involution-skill .claude/skills/create-involution

# 方式 2：安装到全局（所有项目都能用）
git clone https://github.com/bcefghj/involution-skill ~/.claude/skills/create-involution
```

然后在 Claude Code 中说 `/create-involution` 即可启动。

生成的内卷 Skill 默认写入 `./profiles/` 目录。

---

### B. Cursor

```bash
# 克隆到 Cursor 的 skills 目录
git clone https://github.com/bcefghj/involution-skill ~/.cursor/skills/create-involution
```

重启 Cursor，在对话中使用 `/create-involution` 启动。

---

### C. OpenClaw

```bash
# 克隆到 OpenClaw 的 skills 目录
git clone https://github.com/bcefghj/involution-skill ~/.openclaw/workspace/skills/create-involution
```

重启 OpenClaw session，说 `/create-involution` 启动。

---

## 依赖安装

```bash
# 基础（Python 3.9+）
pip3 install pypinyin        # 中文场景名转拼音 slug（可选但推荐）

# 数据分析（可选）
pip3 install pandas          # 考勤数据 CSV/Excel 分析
pip3 install openpyxl        # Excel .xlsx 格式支持
pip3 install matplotlib      # 内卷趋势可视化

# 或一键安装
pip3 install -r requirements.txt
```

---

## 快速验证

```bash
cd ~/.claude/skills/create-involution   # 或你的安装路径

# 测试加班记录解析器
python3 tools/overtime_parser.py --help

# 测试聊天记录解析器
python3 tools/chat_parser.py --help

# 测试内卷指数计算
python3 tools/involution_analyzer.py --help

# 列出已有内卷 Skill
python3 tools/skill_writer.py --action list --base-dir ./profiles
```

---

## 目录结构说明

本项目整个 repo 就是一个 skill 目录（AgentSkills 标准格式）：

```
involution-skill/          ← clone 到 .claude/skills/create-involution/
├── SKILL.md               # skill 入口（官方 frontmatter）
├── prompts/               # 分析和生成的 Prompt 模板
├── tools/                 # Python 工具脚本
├── docs/                  # 文档
│
└── profiles/              # 生成的内卷 Skill 存放处（.gitignore 排除）
    └── {slug}/
        ├── SKILL.md               # 完整 Skill（Profile + Ecosystem + Survival）
        ├── profile.md             # 内卷画像
        ├── ecosystem.md           # 内卷生态
        ├── survival.md            # 反卷指南
        ├── meta.json              # 元数据
        ├── versions/              # 历史版本
        └── knowledge/             # 原始材料归档
```
