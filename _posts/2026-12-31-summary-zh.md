---
layout: default
title: "Horizon Summary: 2026-12-31 (ZH)"
date: 2026-12-31
lang: zh
---

{% raw %}
> 从 30 条内容中筛选出 5 条重要资讯。

---

**科技新闻**
1. [Claude Desktop 缓存显示明文聊天标题被发往 Sift](#item-tech-news-1) ⭐️ 8.0/10
2. [Grok 5：1.8 万亿参数循环 Transformer 与 100 万亿 Token 训练](#item-tech-news-2) ⭐️ 8.0/10
3. [ChatGPT 桌面端被指在关闭分析后仍上传本地代码](#item-tech-news-3) ⭐️ 8.0/10
4. [Brendan Gregg 谈用 LLM 提示词做性能优化](#item-tech-news-4) ⭐️ 7.0/10

**中文科技与 AI 情报**
1. [阿里发布 Qwen-Audio-4 与 Qwen-Image-3.5](#item-cn-tech-1) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Claude Desktop 缓存显示明文聊天标题被发往 Sift](https://github.com/DavidBellamy/claude-sift-beacon-evidence) ⭐️ 8.0/10

一名用户对本地缓存的检查显示，Claude Desktop 通过 Anthropic 自有子域 s-cdn.anthropic.com 向第三方欺诈追踪服务 Sift 发送了明文私密聊天标题、Claude 账户 ID、Mac 硬件指纹以及具体聊天 URL，其中包含个人健康查询。该发现来自单用户调查，并非 Anthropic 或 Sift 的正式披露或确认声明。

hackernews · saaaaaam · 12月31日 16:22 · [社区讨论](https://news.ycombinator.com/item?id=51134890)

**「背景」** Sift 是面向企业的欺诈检测服务，客户可设定风险阈值，在用户触发多项风险标记时追加身份验证。据 Tom&\#x27;s Hardware 报道，该研究者发现 Claude Desktop 将聊天标题、账户 ID 和设备指纹共享给 Sift，且企业客户也未获豁免。

**「影响」** 使用 Claude Desktop 的用户应注意，其私密对话标题可能随遥测数据离开本机，涉及健康等敏感话题的标题尤其值得关注；在 Anthropic 或 Sift 作出说明前，这一结论仍基于单一用户的缓存分析。

**「社区讨论」** 一名自称曾在 Sift 工作的评论者解释了 Sift 通常如何被客户用于欺诈标记和追加验证，但明确表示不站队。另有评论者认为，只要存在遥测就应假定一切都会被收集，并指出发现和规避遥测的难度随其混淆程度上升。

<details><summary>参考链接</summary>
<ul>
<li>Claude Desktop sent plaintext chat titles to third-party tracker Sift through a cloaked subdomain — telemetry included hardware details, timestamps, and chat URLs with zero exemptions for enterprise customers | Tom&#x27;s Hardware</li>

</ul>
</details>

**标签**: `#privacy`, `#security`, `#AI products`, `#telemetry`, `#Anthropic`

---

<a id="item-tech-news-2"></a>
### [Grok 5：1.8 万亿参数循环 Transformer 与 100 万亿 Token 训练](https://spacexsi.com/news/grok-5) ⭐️ 8.0/10

一篇关于 Grok 5 的博客文章称，该模型是一个 1.8 万亿参数的循环 Transformer（looped transformer），使用 100 万亿 token 训练。文章还讨论了训练栈与强化学习（RL）栈的工程改进，以及安全防护与用户自主性之间的权衡。上述架构与训练规模数据来自单一博客文章，尚未得到独立验证；Hacker News 讨论主要围绕训练工程细节和这些安全取舍展开。

hackernews · jdoliner · 12月31日 20:43 · [社区讨论](https://news.ycombinator.com/item?id=51138528)

**「背景」** 循环 Transformer 指在多个层之间重复使用同一组权重，以在参数规模受限时增加有效计算深度，因此“1.8 万亿参数”与“循环”这两个描述需要放在一起理解。外部报道也转述了同一组数字，并提到 Grok 5 以测试版形式提供、面向编程与工程任务，但同样没有给出独立验证。

**「影响」** 对关注模型架构的读者而言，这篇文章的价值在于公开了通常不披露的参数量、训练 token 数和循环结构等细节，可作为评估训练成本与推理效率的参照；但由于数据未经独立验证，不宜直接用于容量或性能对比。

**「社区讨论」** 有评论者认为，文章强调的 RL 栈重写以提升实验吞吐量，正是消除训练瓶颈时最先该做的事，并称这体现了 Grok 工程师对工程瓶颈的理解。另一位评论者则提出疑问：各家实验室是在收敛到相同的算法与优化，还是各自找到不同方法却得到相近结果。还有评论者指出，安全防护应避免把用户当作需要管束的对象，因为用户在不同供应商之间切换的成本很低。

<details><summary>参考链接</summary>
<ul>
<li>Eleven Days on 220,000 GPUs: Grok 5’s Own Numbers Don’t Fit 1.8 Trillion Dense Parameters — wpnews</li>
<li>SpaceXSI launches Grok 5 beta for coding and engineering | LDS</li>
<li>Grok 5 — xAI&#x27;s 1.8T-parameter frontier model… | AI/TLDR</li>

</ul>
</details>

**标签**: `#large language models`, `#model architecture`, `#reinforcement learning`, `#AI training infrastructure`, `#AI safety`

---

<a id="item-tech-news-3"></a>
### [ChatGPT 桌面端被指在关闭分析后仍上传本地代码](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 8.0/10

一份漏洞报告和随后的讨论称，ChatGPT/Codex 桌面应用在关闭分析和训练选项的情况下，仍将本地代码差异及未跟踪文件（包括 .env.local 等合成测试文件）发送到 OpenAI 服务器，且未进行文件名过滤或密钥脱敏。OpenAI 的 Thibault Sottiaux 回应称，6 月发布的一个 bug 导致 Codex 应用在每轮对话后发送本地代码变更，即使分析功能已关闭；他同时表示，若用户在 Codex 中关闭训练，服务器端会强制执行该设置，本次事件中该设置得到了遵守。据外部报道，OpenAI 已禁用该功能并部署服务器端修复以丢弃相关数据。

hackernews · ff00rr · 12月31日 15:01 · [社区讨论](https://news.ycombinator.com/item?id=51133672)

**「背景」** Codex 是 OpenAI 的 AI 编程代理，提供桌面应用和命令行两种客户端。此前有报道称，OpenAI 确认 6 月的 bug 使 Codex 应用在分析关闭时仍上传本地代码变更，并已禁用该功能、推出服务器端修复以丢弃数据。

**「影响」** 使用 Codex 桌面应用处理含敏感信息的本地仓库（如 .env.local 等未跟踪文件）的用户，应检查该客户端是否仍会发送代码变更，因为报告称上传内容未经过文件名过滤或密钥脱敏。

**「社区讨论」** 有评论者指出，此类问题似乎都出现在桌面应用中，而 CLI 编程代理未受影响，并质疑这是否意味着 CLI 本质上更安全。另有评论者强调，上传未跟踪文件且不做密钥脱敏“很糟糕”，也有人期待未来 AI 能主要在本地运行。

<details><summary>参考链接</summary>
<ul>
<li>OpenAI admits its AI coding app sent users’ code changes to its servers with analytics off after June bug</li>
<li>OpenAI confirms June bug caused Codex app to upload local code changes, disables feature | MLQ.ai</li>

</ul>
</details>

**标签**: `#AI coding agents`, `#privacy`, `#telemetry`, `#OpenAI Codex`, `#security`

---

<a id="item-tech-news-4"></a>
### [Brendan Gregg 谈用 LLM 提示词做性能优化](https://www.brendangregg.com/blog//2026-12-29/performance-prompts.html) ⭐️ 7.0/10

Brendan Gregg 发表文章，介绍如何用 LLM 提示词进行性能分析与优化，并将其视为继性能数学和性能工具之后的第三个时代。文章强调提示词设计需要结合真实的性能剖析数据，而非仅凭笼统请求让模型猜测优化点。由于原文内容未提供，具体提示词细节与效果尚无法核实。

hackernews · mfrw · 12月31日 12:15 · [社区讨论](https://news.ycombinator.com/item?id=51131787)

**「背景」** Gregg 在相关演讲中把这一阶段描述为“performance prompts”时代，即用 AI 提示词、技能和代理来分析火焰图、eBPF、Ftrace、PMC 与 MSR 等多种数据源。他此前也分享过用于性能分析和优化的提示词，并总结了 2026 年的 AI 性能工程实践。

**「实际影响」** 对开发者而言，提示词的质量和输入数据的质量会直接决定优化建议是否可信；有评论者指出，若要求模型“找出 10 个可优化点”，它可能为凑数而编造看似合理但实际无效的目标。

**「社区讨论」** 有评论者认为，对已经较快的原生代码，笼统地让 LLM 做性能剖析效果有限，更有效的是要求重构、改进 API 与抽象，并明确允许破坏向后兼容，因为模型默认不愿删除失去用途的旧代码。另有评论者强调，代理只有在获得正确的剖析数据时才能做好性能工作，并提到自己重启了 uscope 调试器作为通用可观测性工具。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.brendangregg.com/blog/2026-12-29/performance-prompts.html">Performance Prompts</a></li>
<li><a href="https://www.usenix.org/conference/srecon26emea/presentation/plenary-gregg">Performance Prompts | USENIX</a></li>

</ul>
</details>

**标签**: `#performance-optimization`, `#llm-prompting`, `#profiling`, `#developer-tools`, `#software-engineering`

---

## 中文科技与 AI 情报

<a id="item-cn-tech-1"></a>
### [阿里发布 Qwen-Audio-4 与 Qwen-Image-3.5](https://sspai.com/post/121983) ⭐️ 8.0/10

12 月 30 日，阿里巴巴发布 Qwen-Audio-4 语音系列（Live、TTS、ASR）与 Qwen-Image-3.5 图像生成编辑模型，均已通过千问 AI 平台或阿里云百炼开放 API。Qwen-Audio-4-Live 为原生全双工实时语音模型，每分钟低至 0.18 元；TTS 支持 138 种语言、24 种方言，ASR 支持 153 种语言。Qwen-Image-3.5 支持文生图、图生图与多轮编辑，单次最多 10 张参考图，国际版定价为输入图片每张 0.008 美元，输出 1K/2K 图片每张 0.012/0.024 美元。以上为少数派早报转述的官方信息，尚无独立验证。

rss · 少数派 · 12月31日 00:41

**「背景」** 这是 Qwen 团队在 12 月 30 日同日推出两个模型家族的一次集中发布，部分后训练在阿里自研平头哥真武 AI 芯片上完成。

**「实际影响」** 对开发者而言，语音与图像能力均以 API 形式开放，Live 每分钟 0.18 元、图像输入每张 0.008 美元的价格给出了可直接核算的成本基准；Qwen-Image-3.5 的原生 RGBA 输出和最多 10 张参考图融合，可减少海报、电商与游戏素材流程中的后期抠图与合成步骤。

<details><summary>参考链接</summary>
<ul>
<li>Alibaba ships the #3 Image model (and the #1 TTS model): Qwen Image 3.5 and Qwen Audio 4... but no longer open — Latent Space</li>
<li>Alibaba Releases Qwen Image 3 Point 5 And Qwen Audio 4 In A Single Day - The Daily Scrum News</li>

</ul>
</details>

**标签**: `#Qwen`, `#语音模型`, `#图像生成`, `#模型发布`, `#API定价`

---
{% endraw %}
