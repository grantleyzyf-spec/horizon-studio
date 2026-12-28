---
layout: default
title: "Horizon Summary: 2026-12-28 (ZH)"
date: 2026-12-28
lang: zh
---

{% raw %}
> 从 31 条内容中筛选出 4 条重要资讯。

---

**科技新闻**
1. [Asahi Linux 7.4 进展报告：触控板与音频逆向工程](#item-tech-news-1) ⭐️ 8.0/10
2. [M4 Max 运行 Linux：空闲功耗更低，续航最高 2.8 倍](#item-tech-news-2) ⭐️ 7.0/10
3. [JSON Huang：面向 GPU 的 JSON 解析算法](#item-tech-news-3) ⭐️ 7.0/10
4. [SHA-512 缩减轮碰撞攻击推进至 38 步](#item-tech-news-4) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Asahi Linux 7.4 进展报告：触控板与音频逆向工程](https://asahilinux.org/2026/12/progress-report-7-4/) ⭐️ 8.0/10

Asahi Linux 发布了 Linux 7.4 进展报告，重点介绍针对 Apple 硬件的逆向工程工作，包括 Taptic Engine 触控板行为与音频采样率处理。报告详细说明了触控板中 Taptic Engine 的波前时序机制，以及音频采样率相关问题的处理细节。该报告属于项目进展更新，而非已发布的行业级突破。

hackernews · hjun1052 · 12月27日 10:13 · [社区讨论](https://news.ycombinator.com/item?id=51072336)

**「背景」** Asahi Linux 长期为 Apple Silicon 设备提供 Linux 支持，其进展报告通常记录内核驱动与硬件逆向工程的最新成果。据外部报道，本次报告还涉及 M1 笔记本崩溃修复、Apple Media Scaler 与 Rotator 的新 V4L2 驱动，以及触控板 Taptic Engine 的硬件细节。

**「社区讨论」** 有评论者认为 Asahi 的更新信息量很大，尤其赞赏其对 Apple 触控板的拆解比以往所见更深入，并提到 Taptic Engine 通过精确时序使波前在触控板表面相长干涉。另有用户表示因电池续航和睡眠问题（sleep bug）的历史顾虑，尚未在 M1 Air 上安装，并询问近期版本的改进情况；也有人表示在 M1 Pro 上使用 NixOS 的体验优于 Aurora Silicon，但会等到 Touch ID 支持后再考虑安装。

<details><summary>参考链接</summary>
<ul>
<li>Progress Report: Linux 7.4 - Asahi Linux</li>
<li>Asahi Linux Progress Linux 7.4 (asahilinux.org) | Tech Bytes</li>
<li>Asahi Linux&#x27;s Linux 7.4 report spans M3 VMs, MSR video offload, and trackpad fixes | LavX News</li>

</ul>
</details>

**标签**: `#Asahi Linux`, `#Linux kernel`, `#Apple Silicon`, `#reverse engineering`, `#open source`

---

<a id="item-tech-news-2"></a>
### [M4 Max 运行 Linux：空闲功耗更低，续航最高 2.8 倍](https://axxzywastaken.github.io/aurora-feed/) ⭐️ 7.0/10

一份报告称，在 M4 Max MacBook 上运行 Linux 时，空闲功耗为 2.56W，而 macOS 为 4.78W，降低约 46%，对应空闲续航约 39 小时对 21 小时；报告还称静态桌面下 GPU 无唤醒，后台任务运行在能效核上。作者同时说明测试条件有限：屏幕亮度较低，采样间隔为 12 秒，因此“最高 2.8 倍”的标题结论在现有材料中并未得到完整支撑。

hackernews · cwaffles · 12月28日 00:56 · [社区讨论](https://news.ycombinator.com/item?id=51080048)

**「背景」** 在 Apple Silicon 上运行 Linux 需要专门的内核与电源管理支持，休眠状态和空闲功耗调优会直接影响续航表现。Linux 7.5 的开发周期已引入 Apple M4 Pro、M4 Max 和 M5 的初步硬件描述，覆盖九种 MacBook 与桌面配置，为原生支持打下基础。

**「影响」** 如果这些空闲功耗数据在更广泛的负载和亮度条件下成立，M4 Max MacBook 上的 Linux 用户可能获得明显更长的离电使用时间；但当前结果仅来自低亮度、12 秒采样的窄范围测试，尚不足以作为日常续航的保证。

**「社区讨论」** 有评论者认为，若数据成立，Linux 会让 MacBook 成为更强的开发者笔记本，但也指出 macOS 需要安装大量后台工具来修正设计问题。另有评论者回忆早期笔记本在 Windows 下过热、在 Linux 下明显更凉的经历，并有人询问 M1 Max 是否有类似进展。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.linuxjournal.com/content/linux-75-lays-groundwork-native-apple-m4-pro-m4-max-and-m5-mac-support">Linux 7.5 Lays the Groundwork for Native Apple M4 Pro, M4 Max ...</a></li>

</ul>
</details>

**标签**: `#linux`, `#apple-silicon`, `#power-management`, `#hardware`, `#battery-life`

---

<a id="item-tech-news-3"></a>
### [JSON Huang：面向 GPU 的 JSON 解析算法](http://chunkofcoal.com/posts/gpu-json/) ⭐️ 7.0/10

技术博客文章《JSON Huang》介绍了一种在 GPU 上解析 JSON 的算法，其核心是把并行前缀和（prefix sum）与状态机结合，用于并行处理 JSON 结构。作者在评论中说明，该系列的目的是分享 GPU 解析 JSON 的底层算法，并顺带展示其项目 pleasant；他正在本地尝试让该解析器在原始吞吐量和能效上超过 simdjson，并用 graph.profile\(\) 分析计算图各阶段的 GPU 耗时。目前与 simdjson 的基准测试尚未公布，因此这仍是一个算法演示，而非已验证的性能突破。

hackernews · matthewmatthew · 12月27日 16:51 · [社区讨论](https://news.ycombinator.com/item?id=51075712)

**「背景」** GPU 上的 JSON 解析并非全新方向：cuJSON 已在 ASPLOS &\#x27;26 发表，提出一种面向 GPU 架构、减少分支并最大化并行度的 JSON 解析算法（tool-1-1、tool-1-2）。此外，StringZilla v6 的候选版本已在主分支提供 SIMD CPU 与 GPU（NVIDIA、AMD、Apple）后端（tool-2-1、tool-2-2）。本文的贡献在于用前缀和与状态机解释其算法思路，而非宣称首个 GPU JSON 解析器。

**「实际影响」** 对考虑在 GPU 上解析 JSON 的工程师而言，关键限制是数据传输开销：评论指出小文档上 GPU 很难带来收益，更有意义的是确定大文件或批处理的阈值，尤其是解析结果能留在 GPU 上时。作者也承认，与 simdjson 的吞吐量和能效对比仍在本地进行，尚无公开测量结果，因此目前不宜据此做选型决策。

**「社区讨论」** 有评论者认为这是对并行前缀和的很好讲解，并称把前缀和用于状态机的 monad 很有意思；另一位评论者质疑这是否在重复 cuJSON 的工作。还有评论者分享了实际用例：StringZilla v6 候选版本已提供 SIMD CPU 与 GPU 后端，用于在其 UStore 数据库引擎中把行式 JSON 文档经 io\_uring/SPDK/cuFile 暂存到 GPU 常驻缓冲区，以衔接 OLTP 与 OLAP。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/AutomataLab/cuJSON">GitHub - AutomataLab/cuJSON: cuJSON: A Highly Parallel JSON ...</a></li>
<li><a href="https://dl.acm.org/doi/10.1145/3760250.3762222">cuJSON: A Highly Parallel JSON Parser for GPUs</a></li>
<li><a href="https://github.com/ashvardanian/StringZilla">GitHub - ashvardanian/ StringZilla : SIMD , SWAR &amp; GPU kernels for...</a></li>
<li><a href="https://news.ycombinator.com/item?id=51075712">JSON Huang: an algorithm for parsing JSON on GPUs | Hacker News</a></li>
<li><a href="http://chunkofcoal.com/posts/gpu-json/">JSON Huang: an algorithm for parsing JSON on GPUs Part 1 ...</a></li>

</ul>
</details>

**标签**: `#gpu-computing`, `#json-parsing`, `#parallel-algorithms`, `#performance-engineering`, `#simd`

---

<a id="item-tech-news-4"></a>
### [SHA-512 缩减轮碰撞攻击推进至 38 步](https://eprint.iacr.org/2026/3595) ⭐️ 7.0/10

一篇新的密码分析论文报告了针对 37 步和 38 步 SHA-512 的首个实用标准初始值碰撞攻击，并给出了针对 39 步 SHA-512 的改进理论攻击。据社区评论转述，38 步碰撞的代价从 2^99 降至 2^53.58（约 1,479 V100 小时），而 2024 年的实用攻击仅覆盖 28 步。完整 80 步 SHA-512 并未被攻破，因此该结果属于缩减轮密码分析的进展，而非对已部署算法的实际破解。

hackernews · quantumauditlab · 12月27日 11:10 · [社区讨论](https://news.ycombinator.com/item?id=51072633)

**「背景」** SHA-512 是 NIST SHA-2 家族中的 64 位成员，完整算法包含 80 步（rounds）。此前公开的实用碰撞攻击记录为 36 步，本次工作将实用攻击推进到 37 步和 38 步，并改进了 39 步的理论攻击。

**「影响」** 由于攻击仅适用于缩减步数的 SHA-512，部署中的完整 80 步 SHA-512 目前无需采取迁移或更换措施；该结果主要影响对 SHA-2 安全余量的评估，以及后续缩减轮密码分析的研究方向。

**「社区讨论」** 评论者普遍指出标题夸大了结果：完整 80 步 SHA-512 未被攻破，且已有针对 57 步 SHA-512 的已知攻击，因此 38 步攻击距离实用破解仍很远。有评论者认为过去两年进展显著，并主张在算法选择上偏好更大的密钥和内部状态以保留安全余量；另有评论者询问为何哈希文献使用“steps”而非“rounds”这一术语。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://eprint.iacr.org/2026/3595">New Collision Attacks on SHA-512 - eprint.iacr.org</a></li>
<li><a href="https://quantumauditlab.com/en/articles/sha-512-38-step-collision-attack-explained/">SHA-512 38-Step Collision Attack: Is SHA-512 Broken?</a></li>
<li><a href="https://bytesprint.io/blog/sha512-collision-attack">SHA-512 Collision Attack Hits 38 Steps: What It Means</a></li>

</ul>
</details>

**标签**: `#cryptography`, `#SHA-512`, `#collision attacks`, `#security research`, `#hash functions`

---
{% endraw %}
