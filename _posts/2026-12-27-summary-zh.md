---
layout: default
title: "Horizon Summary: 2026-12-27 (ZH)"
date: 2026-12-27
lang: zh
---

{% raw %}
> 从 29 条内容中筛选出 2 条重要资讯。

---

**科技新闻**
1. [Asahi Linux 7.4 进展报告详解 Apple 硬件逆向工程](#item-tech-news-1) ⭐️ 8.0/10
2. [JSON Huang：在 GPU 上并行解析 JSON 的算法](#item-tech-news-2) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Asahi Linux 7.4 进展报告详解 Apple 硬件逆向工程](https://asahilinux.org/2026/12/progress-report-7-4/) ⭐️ 8.0/10

Asahi Linux 发布 7.4 进展报告，详细记录了针对 Apple 硬件的逆向工程工作，涵盖触控板 Taptic Engine 的波前干涉机制以及采样率相关研究。报告以技术深度和透明度著称，但并非范式转变式的发布公告。

hackernews · hjun1052 · 12月27日 10:13 · [社区讨论](https://news.ycombinator.com/item?id=51072336)

**「背景」** Asahi Linux 致力于在 Apple Silicon 设备上运行 Linux，其进展报告通常披露对 Apple 专有硬件的逆向工程细节，帮助开发者理解并实现驱动支持。

**「社区讨论」** 有评论者称赞报告对 Apple 触控板的拆解比以往所见更深入，并特别提到 Taptic Engine 通过精确计时振动使波前在触控板表面任意点相长干涉的说明。另有用户表示在 NixOS 上使用 M1 Pro 时更偏好 Asahi Linux，也有人表示会等到 Touch ID 支持后再安装，并希望 M1 Pro 届时仍在支持列表中。多位评论者认为这种沟通方式本身就是 Asahi 最有价值的部分，值得其他开源项目借鉴。

**标签**: `#Asahi Linux`, `#Linux kernel`, `#Apple Silicon`, `#reverse engineering`, `#open source`

---

<a id="item-tech-news-2"></a>
### [JSON Huang：在 GPU 上并行解析 JSON 的算法](http://chunkofcoal.com/posts/gpu-json/) ⭐️ 7.0/10

技术博客文章介绍了 JSON Huang，一种在 GPU 上解析 JSON 的算法，其核心是并行前缀和（parallel prefix sum）与单子状态机（monadic state machine）的结合。作者表示，该系列文章的目的是分享 GPU 解析 JSON 的底层算法，并顺带展示其库 pleasant。作者称正在本地优化该解析器，目标是让它在原始吞吐量和能效上超过 simdjson，并使用 graph.profile\(\) 分析计算图中各阶段的 GPU 耗时；但文章目前尚未提供与 simdjson 的基准测试数据。

hackernews · matthewmatthew · 12月27日 16:51 · [社区讨论](https://news.ycombinator.com/item?id=51075712)

**「背景」** GPU 上的字符串处理已有先例：StringZilla 的 v6 候选版本在主分支上已提供 SIMD CPU 与 GPU（NVIDIA、AMD、Apple）后端，其作者称在 UStore 数据库引擎中用它把行式 JSON 文档经 io\_uring/SPDK/cuFile 暂存到 GPU 显存以做分析。JSON Huang 则聚焦于用并行前缀和与单子状态机在 GPU 上完成 JSON 解析本身。

**「实际影响」** 对考虑采用 GPU 解析 JSON 的工程师而言，评论指出小文档不太可能受益，因为开销会吃掉收益；更有意义的是确定大文件与批处理场景下的性能阈值，尤其是在解析结果留在 GPU 上时。由于目前缺少计入数据传输开销的测量数据，该算法更适合作为并行扫描的演示，而非可直接替换现有解析器的方案。

**「社区讨论」** 有评论者认为，性能关键且达数 GB 的数据本应使用某种紧凑二进制格式，而非 JSON；也有评论者认为这是对并行前缀和与单子状态机的很好讲解。另有评论者分享了在数据库引擎中用 GPU 解析 JSON 的实际用例，并指出 StringZilla 已提供多平台 GPU 后端。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://news.ycombinator.com/item?id=51075712">JSON Huang: an algorithm for parsing JSON on GPUs | Hacker News</a></li>
<li><a href="https://github.com/ashvardanian/stringzilla">GitHub - ashvardanian/ StringZilla : SIMD, SWAR &amp; GPU kernels for...</a></li>

</ul>
</details>

**标签**: `#gpu-computing`, `#json-parsing`, `#parallel-algorithms`, `#performance-engineering`, `#simd`

---
{% endraw %}
