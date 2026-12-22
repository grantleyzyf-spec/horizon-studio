# Horizon Studio — GitHub Actions 自托管与二开指南

本项目基于 [`Thysrael/Horizon`](https://github.com/Thysrael/Horizon)（已保留 `upstream` 远程指针）构建，新增 5 项核心能力：

1. **零 API Key 纯聚合模式（`--no-ai` / `ai.enabled: false`）**：不配置任何大模型 API Key 也能完整跑通中文源抓取、本地热度/新鲜度排序、平衡配额、多通道推送与 Web 后台展示。
2. **可插拔中文公开源采集器**（`src/scrapers/chinese.py`）：内置 `v2ex`、`juejin`、`kr36`、`cls`，并新增 `profiles/cn-tech/` 中文科技情报 Profile。
3. **多通道推送中心**（`src/services/notifier_hub.py`）：单次运行并发推送至企业微信、飞书、钉钉（含 HMAC-SHA256 加签）、Telegram Bot、Bark、PushPlus、Server酱及自定义 Webhook，缺失环境变量自动跳过，不阻塞主流程。
4. **静态 JSON API 导出器**（`src/services/web_export.py`）：自动输出 `docs/api/index.json`、`docs/api/digests/<date>.json`、`docs/api/runs.json`。
5. **零服务器 Web 控制台**（`docs/admin/`）：纯原生前端，随 GitHub Pages / Cloudflare Pages 发布，直连 GitHub Contents API 与 Actions Dispatch API 管理源、推送、Profile 并一键触发运行。

## 四档运行模式（从 0 成本到付费 AI）

| 模式 | 需要配置的 Secrets | 触发方式 |
|---|---|---|
| **0 Key 纯聚合（`no-ai`）** | **零 Secret（开箱即跑）** | `auto` 检测到无外部 Key 时自动降级，或手动选 `ai_mode=no-ai`；本地执行 `uv run horizon --config data/config.github.json --no-ai` |
| **GitHub Models 免费 AI（`github-models`）** | **零外部 Secret**（直接复用内置 `GITHUB_TOKEN` + `permissions.models: read`） | 手动触发选 `ai_mode=github-models`（对应 `data/config.github-models.json`） |
| **Gemini 免费层（`gemini-free`）** | `GOOGLE_API_KEY`（Google AI Studio 免费申请） | 填好后 `auto` 自动识别，或手动选 `ai_mode=gemini-free`（对应 `data/config.gemini-free.json`） |
| **DeepSeek / OpenAI / Claude 等** | `DEEPSEEK_API_KEY` 等对应 Secret | 填好后 `auto` 自动使用 `data/config.github.json` |

## 3 分钟上线到 GitHub Actions + Pages

1. 在 GitHub 新建私有或公开仓库，把本目录推送到 `origin main`：
   ```bash
   git remote add origin https://github.com/<你的用户名>/<仓库名>.git
   git push -u origin main
   ```
2. 在仓库 `Settings → Actions → General → Workflow permissions` 开启 **Read and write permissions**。
3. **（可选）** 在 `Settings → Secrets and variables → Actions` 添加 AI Key（如 `GOOGLE_API_KEY` / `DEEPSEEK_API_KEY`）和推送 Webhook Secret（如 `WECOM_WEBHOOK_URL`、`FEISHU_WEBHOOK_URL`、`DINGTALK_WEBHOOK_URL`、`DINGTALK_SECRET`、`TELEGRAM_BOT_TOKEN`、`TELEGRAM_CHAT_ID`）。**一行都不填也可直接跑通。**
4. 进入 `Actions → Daily Horizon Summary → Run workflow`（可选 `ai_mode`：`auto` / `no-ai` / `github-models` / `gemini-free`），运行完成后在 `Settings → Pages` 将发布源设为 `gh-pages` 分支根目录。
5. 访问 `https://<你的用户名>.github.io/<仓库名>/admin/` 打开 Web 控制台，点击右上角「连接 GitHub」填入 Fine-grained PAT（仅授当前仓库 `Contents: Read/Write` + `Actions: Read/Write`）即可在线管理全部配置并一键触发。

## 同步上游更新

```bash
git fetch upstream
git rebase upstream/main
```

## 本地预览 Web 后台

```bash
/usr/bin/python3 -m http.server 8787 --directory docs
# 浏览器访问 http://127.0.0.1:8787/admin/
```
