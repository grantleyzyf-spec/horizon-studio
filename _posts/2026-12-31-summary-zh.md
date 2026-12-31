---
layout: default
title: "Horizon Summary: 2026-12-31 (ZH)"
date: 2026-12-31
lang: zh
---

{% raw %}
> 从 32 条内容中筛选出 5 条重要资讯。

---

**科技新闻**
1. [NIST 发布加密算法迁移时间表](#item-tech-news-1) ⭐️ 7.0/10
2. [Terminal Graphics Kit：在终端内渲染动态图形](#item-tech-news-2) ⭐️ 7.0/10
3. [Ladybird 浏览器引擎发布 Windows Alpha 版](#item-tech-news-3) ⭐️ 7.0/10
4. [Beeping Busy Beaver 新纪录：BBB\(3,3\) 超过 10↑↑↑3](#item-tech-news-4) ⭐️ 7.0/10

**中文科技与 AI 情报**
1. [阿里发布 Qwen-Audio-4 与 Qwen-Image-3.5](#item-cn-tech-1) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [NIST 发布加密算法迁移时间表](https://csrc.nist.gov/projects/crypto-transitions) ⭐️ 7.0/10

NIST 的加密算法迁移页面列出了后量子迁移与弃用时间表：小于 384 位的椭圆曲线（包括 P-256 和 Ed25519）现已弃用，而 RSA 以及 P-384 及更大曲线上的椭圆曲线密码将在 2028 年 12 月 31 日之后弃用。该页面是标准参考而非新研究成果，但为规划长期安全基础设施的工程师提供了权威时间线。

hackernews · jacobedawson · 12月30日 22:47 · [社区讨论](https://news.ycombinator.com/item?id=51125724)

**「背景」** 据外部报道，NIST IR 8547 于 2026 年 10 月 28 日发布，为美国联邦系统确立了 RSA 和椭圆曲线密码的正式弃用时间表，这些时间表也将影响全球供应商与采购预期。

**「影响」** 使用 RSA 或椭圆曲线密码的系统和软件团队需要据此规划迁移，因为小于 384 位的曲线已被弃用，而 P-384 及更大曲线上的椭圆曲线和 RSA 将在 2028 年底之后弃用。

**「社区讨论」** 有评论者认为 2028 年底的时间表过于宽松，在变化如此迅速的领域不应再设定两年后的期限；也有人推测 NIST 可能在 1 月中旬公布更具体的内容，并指出目前信息与上个月相比变化不大。另有评论者建议关注页面底部的 JSON 链接，将其作为定期检查变更的参照。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.pacific.london/insights/nist-ir-8547-post-quantum-cryptography-migration-roadmap-rsa-elliptic-curve-deprecation-harvest-now-decrypt-later-ncsc-2028-deadline-cryptographic-inventory-uk-mid-market">Quantum Computers Can&#x27;t Break Your... | Pacific Technology Group</a></li>

</ul>
</details>

**标签**: `#cryptography`, `#post-quantum`, `#NIST`, `#security`, `#standards`

---

<a id="item-tech-news-2"></a>
### [Terminal Graphics Kit：在终端内渲染动态图形](https://www.tgk.dev/) ⭐️ 7.0/10

Terminal Graphics Kit（tgk）是一个用于在终端和终端编码代理中内联渲染全动态图形的开源框架，目前提供两条渲染管线：Ladybird 用于进程外渲染网页内容、WebGL/WebGPU、图像和视频；wgpu 用于构建混合终端/UI 应用，可将图形控件与终端文本渲染融合，包括在终端文本下方渲染。项目作者称其面向希望构建图形化终端应用和工具的 Rust 开发者，并支持键盘和鼠标交互。

hackernews · Rezo · 12月30日 19:51 · [社区讨论](https://news.ycombinator.com/item?id=51123381)

**「背景」** tgk 是一个 Rust 库，旨在让开发者把原生终端文本与 Web UI 或 wgpu 图形混合，在 shell 中呈现图表、面板和动态效果。其 Ladybird 管线在独立进程中运行浏览器引擎以渲染网页、图表、WebGL 和 SVG，wgpu 管线则每帧向开发者提供 wgpu 纹理，再由 tgk 显示在终端中。

**「影响」** 对使用终端作为多代理工作区组织者的开发者而言，tgk 提供了一种让编码代理生成图形化预览适配器的途径，例如让代理为应用预览编写 TGK 适配器。

**「社区讨论」** 部分评论者质疑在终端中塞入图形是否合理，认为普通 GUI 或通过 SSH 端口转发已是现成方案，并追问何时不如直接构建 GUI 应用。也有评论者认为，既然 GUI 正变得越来越像终端，探索终端变得更像 GUI 的项目仍有价值，并指出 tgk 的编码代理集成对以终端组织多个代理工作区的用户很有用。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://tgk.dev/">tgk: Terminal Graphics Kit</a></li>
<li><a href="https://github.com/terminal-graphics/tgk">GitHub - terminal-graphics/tgk: Framework for full motion ...</a></li>

</ul>
</details>

**标签**: `#terminal`, `#graphics`, `#rendering`, `#coding-agents`, `#open-source`

---

<a id="item-tech-news-3"></a>
### [Ladybird 浏览器引擎发布 Windows Alpha 版](https://ladybird.org/posts/windows-alpha/) ⭐️ 7.0/10

独立浏览器引擎 Ladybird 发布了 Windows 平台的 Alpha 版本，面向希望尝试非 Chromium 内核浏览器的用户。该版本仍处于早期 Alpha 阶段，官方页面提示 Windows 会显示“Windows 已保护你的电脑”的发布者警告，需要用户手动选择继续运行。

hackernews · frabjoused · 12月30日 16:50 · [社区讨论](https://news.ycombinator.com/item?id=51120999)

**「背景」** Ladybird 是一个从零开始构建的独立浏览器引擎，由一家 501\(c\)\(3\) 非营利组织支持，免费开源，目前提供 Windows、macOS 和 Linux 的 Alpha 版本。

**「社区讨论」** 有评论者认为 Ladybird 是首个适合嵌入的非 Chromium 引擎，并称其性能好、运行时小、API 完善且许可证合适，已将其用作终端图形框架的渲染后端。另有用户报告在 macOS 上部分重度 canvas 站点和 wasm 乐器比 Chrome 略慢，同时提到可通过 Firefox 签名的 uBlock Origin 扩展实现广告拦截；还有用户实测首次启动约 112MB、打开 YouTube 播放视频约 570MB，关闭重负载站点后内存可回落。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://ladybird.org/">Ladybird is a truly independent web browser , backed by a non-profit.</a></li>

</ul>
</details>

**标签**: `#browser engines`, `#open source`, `#Windows`, `#web platform`, `#software engineering`

---

<a id="item-tech-news-4"></a>
### [Beeping Busy Beaver 新纪录：BBB\(3,3\) 超过 10↑↑↑3](https://nickdrozd.github.io/2026/12/08/beeping-busy-beaver-record.html) ⭐️ 7.0/10

Nick Drozd 报告了 Beeping Busy Beaver 的一个新纪录：BBB\(3,3\) &gt; 10↑↑↑3。该结果采用一种修改后的图灵机模型，用无限“spinout”循环取代通常的停机状态，即机器读到空白带并重复自身，从而形成最简单的无限循环。作者称所有停机判定方法都可以改造用于判定 spinout，但从编程角度看 spinout 比停机更有力，判定方法往往效果更差、对应的 BB 类数值也更高。

hackernews · nickdrozd · 12月30日 22:09 · [社区讨论](https://news.ycombinator.com/item?id=51125212)

**「背景」** Busy Beaver 问题研究的是：在给定状态数下，能产生最长有限输出的图灵机程序，其输出长度是多少；任何能产生更长输出的程序必然永不终止。Beeping Busy Beaver 是这一问题的变体，Drozd 此前已在该方向发表过相关记录。

**「社区讨论」** 有评论者指出 10↑↑↑3 是一个难以想象的大数，其高度本身就是一个 10 层幂塔；另一位评论者用超运算（从后继、加法、乘法、乘方逐级递推）解释了上箭头记号的含义。也有评论者认为，把停机状态换成“spinout”规则在概念上合理，而且 spinout 状态在正常执行过程中也可能有用。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Busy_beaver">Busy beaver - Wikipedia</a></li>
<li><a href="https://nickdrozd.github.io/2020/08/13/beeping-busy-beavers.html">Beeping Busy Beavers - Something Something Programming nickdrozd (Nick Drozd) · GitHub Shtetl-Optimized » Blog Archive » Striking new Beeping Busy ... Busy beaver - Wikipedia 3-상태 3-색 Turing machine, Beeping Busy Beaver 기록을 펜테이션급...</a></li>

</ul>
</details>

**标签**: `#busy-beaver`, `#computability-theory`, `#turing-machines`, `#research`, `#hyperoperators`

---

## 中文科技与 AI 情报

<a id="item-cn-tech-1"></a>
### [阿里发布 Qwen-Audio-4 与 Qwen-Image-3.5](https://sspai.com/post/121983) ⭐️ 7.0/10

12 月 30 日，阿里巴巴发布 Qwen-Audio-4 系列语音模型（Live、TTS、ASR）与 Qwen-Image-3.5 图像模型。三款语音模型已通过千问 AI 平台提供 API，Live 每分钟低至 0.18 元；TTS 支持 138 种语言、24 种方言，ASR 可识别 153 种语言。Qwen-Image-3.5 已通过阿里云百炼开放 API，国际版定价为输入图片每张 0.008 美元，输出 1K/2K 图片每张 0.012/0.024 美元，支持原生 RGBA 透明背景输出与最多 10 张参考图。

rss · 少数派 · 12月31日 00:41

**「背景」** 这是阿里在 2026 年末集中更新 Qwen 语音与图像产品线的一次发布，语音三件套与图像模型同日上线 API，部分语音模型后训练在阿里自研平头哥真武 AI 芯片上完成。

**「实际影响」** 对开发者而言，语音交互、语音合成与识别、图像编辑可分别按量调用，Live 0.18 元/分钟与图像 0.008–0.024 美元/张的定价降低了实时语音与批量出图的接入门槛；原生 RGBA 输出和 100 轮以上编辑一致性，则直接面向海报、网页与游戏素材的生产流程。

<details><summary>参考链接</summary>
<ul>
<li>派早报：阿里巴巴推出 Qwen 系列新款模型等 - 少数派</li>
<li>Daily AI Brief, Dec 30: Qwen-Audio-4 Live at ¥0.18/min</li>
<li>Alibaba&#x27;s Qwen launches Qwen-Image-3.5, claiming 100-plus edit rounds without drift｜N环球</li>

</ul>
</details>

**标签**: `#Qwen`, `#语音模型`, `#图像生成`, `#模型发布`, `#API定价`

---
{% endraw %}
