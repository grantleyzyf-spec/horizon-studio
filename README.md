<div align="center">

<h1>🌅 Horizon Studio</h1>

<p><strong>Zero-Server AI News Radar, Chinese Sources, Multi-Channel Push &amp; <code>real200</code> Truth Guard</strong></p>
<p>零服务器中文/全球 AI 情报雷达 · 零 API Key 可跑 · 多通道推送 · 浏览器直连 GitHub 后台 · <code>real200</code> 站点真活联动</p>

[![CI](https://github.com/grantleyzyf-spec/horizon-studio/actions/workflows/ci.yml/badge.svg)](https://github.com/grantleyzyf-spec/horizon-studio/actions/workflows/ci.yml)
[![Daily Summary](https://github.com/grantleyzyf-spec/horizon-studio/actions/workflows/daily-summary.yml/badge.svg)](https://github.com/grantleyzyf-spec/horizon-studio/actions/workflows/daily-summary.yml)
[![real200 live grade](https://makeplum.com/real200/badge?url=https%3A%2F%2Fgrantleyzyf-spec.github.io%2Fhorizon-studio%2F)](https://makeplum.com/real200/?url=https%3A%2F%2Fgrantleyzyf-spec.github.io%2Fhorizon-studio%2F)
[![License: MIT](https://img.shields.io/badge/License-MIT-10B981.svg)](LICENSE)

[**🖥️ 在线 Web 控制台 (Live Admin)**](https://grantleyzyf-spec.github.io/horizon-studio/admin/) · [**📰 每日简报站**](https://grantleyzyf-spec.github.io/horizon-studio/) · [**📡 静态 JSON API**](https://grantleyzyf-spec.github.io/horizon-studio/api/index.json) · [**📖 部署手册**](STUDIO_SETUP.md)

</div>

---

## 这是什么？（与原版 Horizon 的差异）

**Horizon Studio** 基于优秀的开源项目 [`Thysrael/Horizon`](https://github.com/Thysrael/Horizon)（MIT License）二次开发，保留 `upstream` 同步能力，并面向 **GitHub Actions 零服务器自托管、中文信息源、国内多通道推送与站点真活监控** 做了 5 项工程化增强：

| 能力维度 | 原版 Horizon | Horizon Studio 增强 |
|---|---|---|
| **零 API Key 运行** | 需配置至少 1 个大模型 API Key | 新增 **`--no-ai` 纯聚合模式**（本地热度/新鲜度排序），**零 Secret 即可跑通完整流水线**；内置 `github-models` 与 `gemini-free` 两套 $0 免费 AI 模板 |
| **中文信息源** | 需手动找 RSS 源 | 新增可插拔 [`ChineseSourceScraper`](src/scrapers/chinese.py)（内置 **V2EX / 掘金 / 36氪快讯 / 财联社电报**）与中文科技 Profile [`profiles/cn-tech/`](profiles/cn-tech/) |
| **多通道推送** | 单 `webhook` 配置 | 新增 [`MultiChannelNotifier`](src/services/notifier_hub.py)：单次运行并发推送 **企业微信 / 飞书卡片 / 钉钉（含 HMAC-SHA256 加签）/ Telegram / Bark / PushPlus / Server酱 / 自定义 Webhook**，未配密钥自动跳过 |
| **零服务器 Web 后台** | 纯 Markdown / Jekyll 阅读页 | 自动导出 [`docs/api/`](docs/api/index.json) 静态 JSON，配套纯原生 SPA 控制台 [`docs/admin/`](docs/admin/)：筛选阅读、健康与 Token 看板、**直连 GitHub API 改配置/Profile 并一键触发 Actions** |
| **`real200` 真活联动** | 无 | 集成 [`real200`](https://github.com/grantleyzyf-spec/real200) 三层闭环：① 入池链接验活拦截死链与 Soft-404；② 抓取 50 站每日真活异动作为独家数据源；③ 部署后自动审计线上站点并在后台提供 **「real200 站点健康」** 面板 |

---

## 3 分钟零服务器上线（GitHub Actions + Pages）

无需购买服务器，**不填任何 API Key 也能先跑通**：

1. **Fork 本仓库**到你的 GitHub 账号下。
2. **开启工作流写权限**：进入 `Settings → Actions → General → Workflow permissions`，选择 **Read and write permissions** 并保存。
3. **触发首次运行**：进入 `Actions → Daily Horizon Summary → Run workflow`：
   - 保持 `ai_mode = auto`（未配外部 Key 自动走 `--no-ai` 纯聚合）；
   - 或直接选 `ai_mode = github-models`（复用 GitHub 内置 `GITHUB_TOKEN` 跑免费 AI 评分与摘要）。
4. **开启 GitHub Pages**：首次运行通过后，进入 `Settings → Pages`，将 Branch 设为 **`gh-pages` / `/ (root)`** 并保存。
5. **打开 Web 控制台**：访问 `https://<你的用户名>.github.io/horizon-studio/admin/`：
   - 免登录浏览每日简报、运行状态与 `real200` 50 站健康榜；
   - 点击右上角 **「连接 GitHub」** 填入 Fine-grained PAT（仅授 `Contents: Read & Write` + `Actions: Read & Write`，仅存本机浏览器），即可在线增删中文源、RSS、推送通道并一键触发运行。

---

## 四档运行模式（按预算自由切换）

| 运行模式 | 所需 Secrets | 说明 |
|---|---|---|
| **`no-ai`（默认兜底）** | **0 个** | 不调用任何 LLM，按本地热度与新鲜度排序出报、验活并推送 |
| **`github-models`** | **0 个外部 Key** | 复用 Actions 内置 `GITHUB_TOKEN` + `models: read`，对应 [`data/config.github-models.json`](data/config.github-models.json) |
| **`gemini-free`** | `GOOGLE_API_KEY` | Google AI Studio 免费层（`gemini-2.5-flash`），对应 [`data/config.gemini-free.json`](data/config.gemini-free.json) |
| **DeepSeek / OpenAI / Claude** | `DEEPSEEK_API_KEY` 等 | `auto` 模式自动启用 [`data/config.github.json`](data/config.github.json)（实测 DeepSeek 单次约 5.5 万 Tokens） |

### 多通道推送 Secrets（按需填写，未填自动 `skipped`）

| 通道 | Repository Secrets |
|---|---|
| 企业微信群 | `WECOM_WEBHOOK_URL` |
| 飞书群 | `FEISHU_WEBHOOK_URL` |
| 钉钉群 | `DINGTALK_WEBHOOK_URL`（可选加签：`DINGTALK_SECRET`） |
| Telegram Bot | `TELEGRAM_BOT_TOKEN` + `TELEGRAM_CHAT_ID` |
| Bark / PushPlus / Server酱 | `BARK_URL` / `PUSHPLUS_TOKEN` / `SERVERCHAN_KEY` |

---

## 本地开发与预览

```bash
git clone https://github.com/grantleyzyf-spec/horizon-studio.git
cd horizon-studio
uv sync --extra dev

# 零 API Key 本地试跑完整采集、验活与导出
uv run horizon --config data/config.github.json --no-ai --hours 24

# 运行单元测试（含新增中文源、多通道推送、Web 导出、--no-ai 与 real200 联动测试）
uv run pytest

# 本地预览零服务器 Web 后台（打开 http://127.0.0.1:8787/admin/）
python3 -m http.server 8787 --directory docs
```

---

## 每日自动协同时间表（北京时间）

- **07:00**（`0 23 * * *` UTC）：[`real200`](https://github.com/grantleyzyf-spec/real200) 自动审计 50 个知名 AI / 开源 / 云服务站点，更新 `benchmarks/latest.json`。
- **07:30**（`30 23 * * *` UTC）：`horizon-studio` 自动拉取中文源、全球源与当天最新 `real200` 异动 → `real200_guard` 过滤死链/Soft-404 → AI 评分富化（或 `--no-ai`）→ 多通道推送 → 发布 Pages 后调用 `grantleyzyf-spec/real200@main` 自检线上状态。

---

## 配套项目

- **[`real200`](https://github.com/grantleyzyf-spec/real200)** — Zero-dependency CLI, GitHub Action & MCP server auditing ghost downloads, soft-404 shells, empty JSON-LD schemas, and AI crawler access ([在线检测](https://makeplum.com/real200/)).
- **[`50-free-ai-dev-tools`](https://github.com/grantleyzyf-spec/50-free-ai-dev-tools)** — 50 hand-picked official free AI APIs, coding agents & hosting tiers audited daily by `real200`.

## Upstream & License

- Built upon [`Thysrael/Horizon`](https://github.com/Thysrael/Horizon) by [@Thysrael](https://github.com/Thysrael).
- Original English / Chinese / Japanese upstream documentation remains available in [README_zh.md](README_zh.md), [README_ja.md](README_ja.md), and [docs/](docs/).
- Released under the [MIT License](LICENSE).
