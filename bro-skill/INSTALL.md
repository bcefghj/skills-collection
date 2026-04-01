# 安装指南

## 快速安装

### Claude Code

```bash
# 安装到当前项目
mkdir -p .claude/skills
git clone https://github.com/bcefghj/bro-skill .claude/skills/create-bro

# 或安装到全局
git clone https://github.com/bcefghj/bro-skill ~/.claude/skills/create-bro
```

### Cursor

```bash
git clone https://github.com/bcefghj/bro-skill ~/.cursor/skills-cursor/create-bro
```

### OpenClaw

```bash
git clone https://github.com/bcefghj/bro-skill ~/.openclaw/workspace/skills/create-bro
```

---

## 依赖安装

核心功能不需要额外依赖。以下依赖为可选：

```bash
pip3 install -r requirements.txt
```

### 可选依赖说明

| 依赖 | 用途 | 是否必需 |
|------|------|---------|
| pypinyin | 中文名自动生成拼音 slug | 可选 |
| Pillow | 更好的照片 EXIF 支持 | 可选 |

---

## 数据来源配置

### 微信聊天记录

推荐使用 [WechatExporter](https://github.com/nicehash/WechatExporter) 导出聊天记录：

1. 使用 iTunes 备份 iPhone
2. 运行 WechatExporter，选择目标联系人
3. 导出为 txt 或 html 格式
4. 提供文件路径给 Skill

### QQ 聊天记录

1. QQ 客户端 → 消息管理器 → 导出聊天记录
2. 选择 txt 格式导出
3. 提供文件路径给 Skill

### iMessage

**方式一：导出文件**
使用第三方工具（如 iMazing）导出聊天记录为 txt/csv 格式。

**方式二：直接读取**（macOS）
需要给终端/Claude Code 授予 Full Disk Access 权限：
1. 系统偏好设置 → 隐私与安全 → Full Disk Access
2. 添加 Terminal / Claude Code

### 照片

直接提供照片文件夹路径即可，工具会自动提取 EXIF 元数据中的日期信息。

### 游戏数据

- **截图**：直接上传游戏战绩截图
- **文本数据**：从 opgg / wegame 等平台复制战绩数据
- **JSON**：如果有结构化数据，支持直接导入

---

## 常见问题

**Q：数据安全吗？**
A：所有数据仅在本地处理，不会发送到任何外部服务。生成的 Skill 文件也保存在本地。

**Q：没有聊天记录也能用吗？**
A：可以，仅凭手动描述（外号、基本信息、性格标签）也能生成 Skill，但质量不如有聊天记录的好。

**Q：支持群聊记录吗？**
A：支持。导入群聊记录时指定 `--target` 参数过滤目标兄弟的消息。

**Q：可以同时创建多个兄弟吗？**
A：可以，每个兄弟独立存储在 `bros/{slug}/` 目录下。
