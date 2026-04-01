# 安装说明

## Claude Code

重要：Claude Code 从 git 仓库根目录的 `.claude/skills/` 查找 skill。请在正确的位置执行。

```bash
# 安装到当前项目（在 git 仓库根目录执行）
mkdir -p .claude/skills
git clone https://github.com/bcefghj/bargain-skill .claude/skills/create-bargain

# 或安装到全局（所有项目都能用）
git clone https://github.com/bcefghj/bargain-skill ~/.claude/skills/create-bargain
```

## OpenClaw

```bash
git clone https://github.com/bcefghj/bargain-skill ~/.openclaw/workspace/skills/create-bargain
```

## 依赖（可选）

```bash
pip3 install -r requirements.txt
```

仅 `pypinyin` 用于中文商品名转 slug，不安装也能正常工作（会使用 fallback 方案）。

## 验证安装

安装后在 Claude Code 中输入 `/create-bargain`，如果能看到砍价活动创建向导，说明安装成功。

## 单独使用砍价引擎

砍价引擎可以脱离 Skill 框架独立使用：

```bash
# 快速测试：模拟 50 人砍价 5999 元商品
python3 tools/bargain_engine.py --price 5999 --people 50 --mode classic

# 批量模拟 100 次
python3 tools/bargain_simulator.py --price 5999 --people 50 --simulations 100

# 使用配置文件
python3 tools/bargain_simulator.py --config bargains/example_apple_iphone/config.json

# 分析模拟结果
python3 tools/bargain_analyzer.py --simulation-result /tmp/simulation.json
```
