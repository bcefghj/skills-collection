# 安装指南

## 快速安装

### Claude Code

```bash
# 项目级安装
mkdir -p .claude/skills
git clone https://github.com/bcefghj/bestie-skill .claude/skills/create-bestie

# 全局安装
git clone https://github.com/bcefghj/bestie-skill ~/.claude/skills/create-bestie
```

### Cursor

```bash
# 全局安装
git clone https://github.com/bcefghj/bestie-skill ~/.cursor/skills/create-bestie
```

## 依赖安装

```bash
cd create-bestie  # 或你 clone 到的目录
pip3 install -r requirements.txt
```

### 依赖说明

| 包 | 用途 | 是否必须 |
|---|------|---------|
| `requests` | HTTP 请求 | 必须 |
| `pypinyin` | 中文昵称转 slug | 可选（不装则手动输入 slug） |
| `Pillow` | 照片 EXIF 解析 | 可选（不用照片功能可不装） |
| `beautifulsoup4` | HTML 聊天记录解析 | 可选（不用 HTML 格式可不装） |

## 验证安装

安装完成后，在 Claude Code / Cursor 中输入：

```
/create-bestie
```

如果看到 Skill 启动的欢迎消息，说明安装成功。

## 数据导出工具推荐

### 微信聊天记录

推荐使用 [WechatExporter](https://github.com/BlueMatthew/WechatExporter) 导出：

1. 下载并安装 WechatExporter
2. 选择要导出的联系人
3. 导出为 txt 或 html 格式
4. 在 Skill 中选择方式 A，提供文件路径

### iMessage

macOS 用户可直接读取本机数据库（需授权 Full Disk Access）。

### 照片

准备一个文件夹，把和闺蜜的合照放进去，Skill 会自动提取 EXIF 时间线。

## 常见问题

**Q: 支持哪些操作系统？**
A: macOS、Linux 均可。Windows 用户建议使用 WSL。

**Q: 聊天记录格式有要求吗？**
A: 支持 WechatExporter 导出的 txt/html、纯文本粘贴、PDF 截图等多种格式。

**Q: 没有聊天记录也能用吗？**
A: 可以！仅凭手动描述也能生成，只是质量会差一些。建议至少提供性格标签。

**Q: 数据安全吗？**
A: 所有数据都在本地处理，不会上传到任何服务器。生成的 Skill 文件也在本地。
