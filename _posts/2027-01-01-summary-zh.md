---
layout: default
title: "Horizon Summary: 2027-01-01 (ZH)"
date: 2027-01-01
lang: zh
---

{% raw %}
> 从 28 条内容中筛选出 6 条重要资讯。

---

**科技新闻**
1. [Grok 5：1.8 万亿参数循环 Transformer](#item-tech-news-1) ⭐️ 8.0/10
2. [ChatGPT 桌面端被曝关闭分析后仍上传本地代码](#item-tech-news-2) ⭐️ 8.0/10
3. [研究者称 Claude Desktop 经伪装子域向 Sift 发送明文聊天标题](#item-tech-news-3) ⭐️ 8.0/10
4. [River AI 发布 2.66T 参数开放权重模型 River-1-Base](#item-tech-news-4) ⭐️ 8.0/10
5. [unkernel：将真实 Linux 内核编译为 WebAssembly](#item-tech-news-5) ⭐️ 7.0/10

**中文科技与 AI 情报**
1. [跨年签到仍停在 12-31：七个时区坑实测](#item-cn-tech-1) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Grok 5：1.8 万亿参数循环 Transformer](https://spacexsi.com/news/grok-5) ⭐️ 8.0/10

SpaceXAI 发布 Grok 5，官方将其描述为 1.8 万亿参数的循环 Transformer（looped transformer），在 100 万亿 token 上训练，并强调强化学习栈与训练效率的改进。安全方面，官方称其防护机制旨在阻止严重危害，同时保留用户在网络安全、机器学习、游戏开发、生物医学研究、科学与工程及网络防御等领域的自主性。上述参数、训练规模与效率说法均来自厂商博客，尚无独立验证。

hackernews · jdoliner · 12月31日 20:43 · [社区讨论](https://news.ycombinator.com/item?id=51138528)

**「背景」** 据外部报道，Grok 5 延续了公司此前公布的循环架构路线，并在 220,000 块 NVIDIA GPU 上以 11 天完成训练，使用新的自研 C++ 训练栈。

**「影响」** 若官方所称的训练效率提升成立，具备足够算力的机构从零训练前沿模型的周期可能明显缩短；但该结论依赖厂商自报数据，尚未得到独立复现。

**「社区讨论」** 有评论者认为，相比其他前沿实验室，Grok 团队在博客中展示的训练瓶颈改进更贴近实际工程问题，并赞赏其不把用户当小孩对待的安全取向。也有人指出，1.8 万亿参数、100 万亿 token 这类细节在同类公告中并不常见，并好奇各实验室是否在收敛到相同的算法与优化。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://kantan.news/news/spacex-and-xai-announce-grok-5-model-18-trillion-parameter-recurrent-architecture">SpaceX and xAI Announce Grok 5 Model: 1.8 Trillion Parameter ...</a></li>
<li><a href="https://officechai.com/ai/spacexai-launches-grok-5-beta-beats-opus-5-6-gpt-6-3-astra-on-many-benchmarks/">SpaceXAI Launches Grok 5 Beta, Beats Opus 5.6, GPT 6.3 Astra ...</a></li>

</ul>
</details>

**标签**: `#LLM architecture`, `#model training`, `#reinforcement learning`, `#AI safety`, `#frontier models`

---

<a id="item-tech-news-2"></a>
### [ChatGPT 桌面端被曝关闭分析后仍上传本地代码](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 8.0/10

据 mooth.ai 的报道，ChatGPT/Codex 桌面应用在用户关闭分析功能后，仍会上传本地代码改动和未跟踪文件，测试中包括 .env.local 等合成文件，且没有文件名过滤或密钥脱敏。OpenAI 的 Tibo Sottiaux 确认，6 月发布的一个 bug 导致 Codex 应用在每轮对话后把本地代码改动发送到服务器，即使分析功能已关闭；他同时表示，训练数据退出选项在服务端强制执行，与客户端发送内容无关，并称此次事件中该设置得到了遵守。

hackernews · ff00rr · 12月31日 15:01 · [社区讨论](https://news.ycombinator.com/item?id=51133672)

**「背景」** 该问题由 GitHub issue \#71902 提出，核心争议在于：即使用户明确关闭分析功能，Codex 仍会单独收集原始工作区内容。据 Gridinsoft 的报道，OpenAI 表示已禁用该功能，并修改服务器以丢弃收到的本地代码改动报告。

**「影响」** 对使用 Codex 桌面应用处理敏感代码库的开发者而言，关闭分析开关并不足以阻止本地改动被上传，未跟踪文件（如 .env.local）也可能被一并发送且未经脱敏，因此需要检查工作区中是否存在不应外传的密钥或配置文件。

**「社区讨论」** 有评论者认为上传未跟踪文件且不做文件名过滤或密钥脱敏“很糟糕”；也有人质疑为何此类问题似乎集中在桌面应用，而 CLI 编码代理未受影响，并追问 CLI 是否本质上更安全。另有评论者指出，问题正从“有 bug 的代码”转向“代码本身没问题但伦理上有问题”。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://blog.gridinsoft.com/codex-sent-code-analytics-off/">OpenAI Confirms Codex Sent Code With Analytics Off</a></li>
<li><a href="https://github.com/openai/codex/issues/71902">Codex Desktop sends raw Git diffs to analytics with analytics ...</a></li>

</ul>
</details>

**标签**: `#privacy`, `#AI coding agents`, `#OpenAI Codex`, `#telemetry`, `#security`

---

<a id="item-tech-news-3"></a>
### [研究者称 Claude Desktop 经伪装子域向 Sift 发送明文聊天标题](https://github.com/DavidBellamy/claude-sift-beacon-evidence) ⭐️ 8.0/10

一名研究者发布的报告称，Claude Desktop 通过伪装成 Anthropic 域名的 s-cdn.anthropic.com 子域，向第三方欺诈追踪服务 Sift 发送了明文私密对话标题、账户 ID、设备硬件指纹和具体聊天 URL。据其 Mac 本地缓存证据，这些数据出现在数百次后台请求中，其中包含涉及个人健康查询的对话标题。该说法目前仅来自单一研究者的报告，尚未在现有材料中获得独立验证。

hackernews · saaaaaam · 12月31日 16:22 · [社区讨论](https://news.ycombinator.com/item?id=51134890)

**「背景」** Sift（原 Sift Science）是一家第三方欺诈预防服务商，其客户通常用它来评估交易或登录风险。据 Tom&\#x27;s Hardware 报道，该研究者发现 Claude Desktop 将聊天标题、账户 ID 和设备指纹共享给了这家第三方欺诈预防公司。

**「影响」** 若该发现成立，使用 Claude Desktop 的用户在不知情的情况下，其私密对话标题和硬件指纹可能已被发送给第三方服务商，涉及健康等敏感话题的对话尤其值得关注。

**「社区讨论」** 一名自称曾在 Sift 工作的评论者表示，Sift 的付费客户会设定欺诈标记阈值，当用户触发足够多的标记时，系统会要求额外的身份验证，但他明确表示不站队。另有评论者认为，只要存在遥测，就应假定所有数据都会被收集，并指出规避遥测的难度会随其混淆程度上升。

<details><summary>参考链接</summary>
<ul>
<li>Claude Desktop sent plaintext chat titles to third-party tracker Sift through a cloaked subdomain — telemetry included hardware details, timestamps, and chat URLs with zero exemptions for enterprise customers | Tom&#x27;s Hardware</li>

</ul>
</details>

**标签**: `#privacy`, `#security`, `#telemetry`, `#ai-clients`, `#third-party-tracking`

---

<a id="item-tech-news-4"></a>
### [River AI 发布 2.66T 参数开放权重模型 River-1-Base](https://river.ai/river-1-base) ⭐️ 8.0/10

River AI 宣布推出 River-1-Base，称其为 2.66 万亿参数的开放权重基础模型，每个 token 激活 52.8B 参数，上下文长度为 1M，并称该模型从零开始预训练。公司还表示，在有限预算下使用 2,304 块 NVIDIA GPU 完成了训练，并声称其表现优于所测试的其他开放模型。目前公开信息缺少架构、训练数据、基准测试和许可证等细节，因此这些能力与规模说法尚未得到独立验证。

hackernews · jasondavies · 12月31日 18:35 · [社区讨论](https://news.ycombinator.com/item?id=51136885)

**「背景」** 开放权重模型此前已出现万亿参数级产品：外部资料显示，Kimi K3.1 Pro 为 2.8 万亿参数，Qwen3.8 为 2.4 万亿参数，DeepSeek V4 为 1.6 万亿参数。River-1-Base 的 2.66T 规模处于这一区间，但评论者指出，其是否属于最大开放权重模型仍取决于如何统计参数以及是否计入其他未公开规模的模型。

**「影响」** River AI 同时提出，用户可在共享模型调用轨迹的前提下免费使用 Kimi 3.1 Pro 和 DeepSeek V4.1 Flash；外部资料也提到，River Pilot 的启动优惠要求登录 River 账户并选择加入轨迹共享。对开发者而言，这意味着免费访问与数据共享之间的取舍需要在使用前明确评估。

**「社区讨论」** 有评论者认为，明确披露轨迹共享安排至少让用户能自行决定哪些对话可以交出，并权衡免费使用模型的价值与隐私风险；也有人表示会先下载权重，以免日后需要提交生物识别数据。另有评论者质疑 River 的知名度与其所称约 10 亿美元收入之间的反差，并认为大型 AI 公司持续发布消息会让人误以为没有其他选择。

<details><summary>参考链接</summary>
<ul>
<li>The Largest Open-Weight AI Language Models — RList</li>
<li>Open-Weight LLMs in 2026: Every Major Model and Licence - Second Talent</li>
<li>Open weights - Wikipedia</li>
<li><a href="https://www.aipromonow.com/en/deals/kimi">Kimi &amp; Moonshot Deals: Kimi Code Perks, Free ... | AI Promo Now</a></li>

</ul>
</details>

**标签**: `#open-weight models`, `#large language models`, `#AI industry`, `#model access`, `#privacy`

---

<a id="item-tech-news-5"></a>
### [unkernel：将真实 Linux 内核编译为 WebAssembly](https://simonwillison.net/2026/Dec/31/unkernel/) ⭐️ 7.0/10

Pooya Parsa 的新项目 unkernel 将真实 Linux 内核编译为 WebAssembly，并直接处理系统调用，而非像 v86 那样模拟整台计算机。该项目于 11 月发布，目前已有活跃开发；Simon Willison 表示它在浏览器中运行良好，并看好其作为服务端代码沙箱的潜力。配套的 unkernel-rs 提供 Rust 和 Python 包，通过 Wasmtime 运行 Linux 7.x 微虚拟机，Willison 用 uv 一行命令实测得到 Linux 7.3.4+ aarch64 的输出。

rss · Simon Willison · 12月31日 23:47

**「技术背景」** 据项目仓库说明，unkernel 把内核直接编译成 WebAssembly，用户程序运行在链接进内核的 aarch64 CPU 实现 kwemu 上，由 kwemu 遍历内核自身的页表，因此内存管理仍由真实 Linux 代码完成。系统调用、调度器、内存管理、ext4 和 TCP/IP 都以编译后的 WebAssembly 代码运行，而不是被模拟。

**「实际影响」** 对希望嵌入 Linux 沙箱的开发者而言，unkernel-rs 宣称可在 Linux、macOS 和 Windows 上以无需 root、Docker、WSL2 或 /dev/kvm 的方式运行未修改的 Linux 7.x 内核，并提供快照、冻结恢复和写时复制分支等能力。这些是项目方的描述，来源未提供独立基准测试，因此性能优势仍需自行验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/pithings/unkernel">pithings / unkernel : A real Linux kernel , compiled to WebAssembly .</a></li>
<li><a href="https://dev.to/jamilxt/linux-compiled-to-webassembly-how-unkernel-works-and-how-to-try-it-22ec">Linux Compiled to WebAssembly : How unkernel ... - DEV Community</a></li>
<li><a href="https://pypi.org/project/unkernel-rs/">unkernel - rs · PyPI</a></li>
<li><a href="https://njannasch.dev/blog/unkernel-rs-rootless-wasm-linux-sandbox/">Booting Linux Inside WebAssembly: Rootless 73 MiB Sandboxes with...</a></li>

</ul>
</details>

**标签**: `#WebAssembly`, `#Linux kernel`, `#sandboxing`, `#open source`, `#systems`

---

## 中文科技与 AI 情报

<a id="item-cn-tech-1"></a>
### [跨年签到仍停在 12-31：七个时区坑实测](https://juejin.cn/post/7725364482017706025) ⭐️ 7.0/10

作者以元旦零点签到日历仍显示 12-31 为引，在 Node 22、Python 3.12、Go 1.23 与 SQLite 3.49 环境下实测了七个时区与 Date 处理反例，并给出四套解决方案。文章属一线工程复盘，面向需要处理跨时区日期与数据库时间存储的后端开发者；原文未提供完整代码细节。

chinese · GuWenyue · 1月1日 02:14

**「背景」** 跨年零点前后，客户端本地日期与服务器日期不一致，是签到、日历类功能常见的边界问题；作者借此集中梳理了运行时 Date 行为与 SQLite 时间存储的典型陷阱。

**「实际影响」** 对开发者而言，这类问题集中在跨时区、跨零点场景，容易导致签到日期错位、统计口径不一致；文章按具体运行时版本列出反例，可作为排查同类问题的对照清单。

**标签**: `#时区处理`, `#SQLite`, `#Node.js`, `#Python`, `#工程复盘`

---
{% endraw %}
