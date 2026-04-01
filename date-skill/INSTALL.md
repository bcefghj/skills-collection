# 安装指南

## 快速安装

### Claude Code

```bash
# 安装到当前项目
mkdir -p .claude/skills
git clone https://github.com/bcefghj/date-skill .claude/skills/create-date

# 或安装到全局
git clone https://github.com/bcefghj/date-skill ~/.claude/skills/create-date
```

### OpenClaw

```bash
git clone https://github.com/bcefghj/date-skill ~/.openclaw/workspace/skills/create-date
```

## 依赖安装

### 基础依赖（可选）

```bash
cd .claude/skills/create-date  # 或你安装的路径
pip3 install -r requirements.txt
```

目前唯一的依赖是 `Pillow`，仅在使用照片分析功能时需要。如果不用照片分析，可以跳过。

## 功能说明

| 功能 | 是否需要额外配置 |
|------|----------------|
| 手动输入信息生成 Skill | 不需要 |
| 微信聊天记录解析 | 不需要（需要自行导出聊天记录） |
| iMessage 解析 | 需要 macOS Full Disk Access 权限 |
| 短信解析 | 不需要（需要 Android SMS Backup 导出） |
| 照片分析 | 需要安装 Pillow |
| 社交媒体解析 | 不需要（需要自行导出数据） |

## 微信聊天记录导出

推荐使用以下工具导出微信聊天记录：

1. **WechatExporter**（macOS）
   - GitHub: https://github.com/nicebyte/WechatExporter
   - 导出为 txt 或 html 格式

2. **WeChatMsg**（Windows）
   - GitHub: https://github.com/LC044/WeChatMsg
   - 导出为 txt 或 csv 格式

## iMessage 直接读取

如果要直接读取 macOS 的 iMessage 数据库：

1. 打开 系统偏好设置 → 隐私与安全性 → 完全磁盘访问权限
2. 添加你的终端应用（Terminal / iTerm2 / Warp 等）
3. 重启终端

## 常见问题

### Q: 数据会上传到云端吗？
A: 不会。所有数据处理都在本地完成，不会发送到任何外部服务。

### Q: 可以同时管理多个约会对象吗？
A: 可以。每个约会对象会有独立的目录和 Skill 文件。

### Q: 如何删除已创建的 Skill？
A: 使用 `/delete-date {slug}` 命令，或直接删除 `dates/{slug}/` 目录。
