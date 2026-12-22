# Horizon Studio — GitHub Actions 自托管与二开指南

本项目基于 [`Thysrael/Horizon`](https://github.com/Thysrael/Horizon)（已保留 `upstream` 远程指针）构建，新增 4 项核心能力：

1. **可插拔中文公开源采集器**（`src/scrapers/chinese.py`）：内置 `v2ex`、`juejin`、`kr36`、`cls`，并新增 `profiles/cn-tech/` 中文科技情报 Profile。
2. **多通道推送中心**（`src/services/notifier_hub.py`）：单次运行并发推送至企业微信、飞书、钉钉（含 HMAC-SHA256 加签）、Telegram Bot、Bark、PushPlus、Server酱及自定义 Webhook，缺失环境变量自动跳过，不阻塞主流程。
3. **静态 JSON API 导出器**（`src/services/web_export.py`）：自动输出 `docs/api/index.json`、`docs/api/digests/<date>.json`、`docs/api/runs.json`。
4. **零服务器 Web 控制台**（`docs/admin/`）：纯原生前端，随 GitHub Pages / Cloudflare Pages 发布，直连 GitHub Contents API 与 Actions Dispatch API 管理源、推送、Profile 并一键触发运行。

## 5 分钟上线到 GitHub Actions + Pages

1. 在 GitHub 新建私有或公开仓库，把本目录推送到 `origin main`：
   ```bash
   git remote add origin https://github.com/<你的用户名>/<仓库名>.git
   git push -u origin main
   ```
2. 在仓库 `Settings → Secrets and variables → Actions` 添加所需 Secrets：
   - **必填其一（AI 模型）**：`DEEPSEEK_API_KEY`、`GOOGLE_API_KEY`、`OPENAI_API_KEY`、`ANTHROPIC_API_KEY` 等；
   - **按需填写（推送通道）**：`WECOM_WEBHOOK_URL`、`FEISHU_WEBHOOK_URL`、`DINGTALK_WEBHOOK_URL`、`DINGTALK_SECRET`、`TELEGRAM_BOT_TOKEN`、`TELEGRAM_CHAT_ID`、`BARK_URL`、`PUSHPLUS_TOKEN`、`SERVERCHAN_KEY`、`CUSTOM_WEBHOOK_URL`。
3. 在仓库 `Settings → Actions → General → Workflow permissions` 开启 **Read and write permissions**。
4. 进入 `Actions → Daily Horizon Summary → Run workflow` 手动触发首次运行，随后在 `Settings → Pages` 将发布源设为 `gh-pages` 分支根目录。
5. 访问 `https://<你的用户名>.github.io/<仓库名>/admin/` 打开 Web 控制台，点击右上角「连接 GitHub」填入 Fine-grained PAT（仅授当前仓库 `Contents: Read/Write` + `Actions: Read/Write`）即可在线管理全部配置。

## 同步上游更新

```bash
git fetch upstream
git rebase upstream/main
```

## 继续二开扩展位置

- **新增中文源**：在 `src/scrapers/chinese.py` 编写异步解析函数并注册到 `_PROVIDER_HANDLERS`，同步在 `src/models.py` 的 `ChineseProviderConfig.name` 放开字面量。
- **新增推送通道**：在 `src/services/notifier_hub.py` 的 `_build_request()` 与 `_inspect_response()` 扩展分支。
- **本地预览 Web 后台**：
  ```bash
  /usr/bin/python3 -m http.server 8787 --directory docs
  # 浏览器访问 http://127.0.0.1:8787/admin/
  ```
