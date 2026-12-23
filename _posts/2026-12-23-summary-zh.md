---
layout: default
title: "Horizon Summary: 2026-12-23 (ZH)"
date: 2026-12-23
lang: zh
---

{% raw %}
> 从 28 条内容中筛选出 2 条重要资讯。

---

**科技新闻**
1. [普通 Rust 配合 SIMD 在特定负载上胜过优化 CUDA](#item-tech-news-1) ⭐️ 7.0/10
2. [Boris Cherny 称 Claude Code 已写出 Anthropic 近全部合并代码](#item-tech-news-2) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [普通 Rust 配合 SIMD 在特定负载上胜过优化 CUDA](https://www.vectorware.com/blog/beating-cuda-with-ordinary-rust/) ⭐️ 7.0/10

Vectorware 的博客文章论证，在某一特定计算负载上，使用普通 Rust 配合 SIMD 可以匹配甚至超过经过优化的 CUDA 实现。文章的核心视角是把 GPU warp 视为 CPU 向量单元，从而用更直观的向量化模型替代 CUDA 的“线程即 SIMT lane”心智模型。该结论仅针对这一负载，并非宣称 Rust 可以普遍替代 CUDA。

hackernews · solaarphunk · 12月23日 16:29 · [社区讨论](https://news.ycombinator.com/item?id=51025260)

**「背景」** CUDA 通常以 SIMT 模型编程，开发者按线程组织代码，由硬件把线程分组为 warp 执行；而 CPU 的 SIMD 指令则直接对向量寄存器中的多个数据元素并行运算。把 warp 理解为向量单元，可以让同一套向量化思路同时适用于 CPU 和 GPU，这也是该文章讨论的出发点。

**「影响」** 对需要跨 CPU 与 GPU 验证数值行为的开发者而言，这种向量化视角便于用一侧实现校验另一侧结果；评论者提到，不同 GPU 上的浮点运算差异可能导致结果无法复现，因此双向验证有实际价值。

**「社区讨论」** 一位评论者称，他把该实现移植到标准 C++26 的 std::simd 后运行了两个版本，校验和相同（66468411924），耗时约为 C++ 5.0–5.2 秒、Rust 5.2–5.8 秒，并指出 Rust 版本需要 \#\!\[feature\(portable\_simd\)\]，目前仅限 nightly，而 std::simd 已进入 C++26 标准。另有评论者分享了在高度并行文本排版与字体渲染中做 CPU 与 GPU 行为交叉验证的经验，并推荐了 Mojo 和 Rayon。

**标签**: `#Rust`, `#CUDA`, `#SIMD`, `#GPU computing`, `#performance optimization`

---

<a id="item-tech-news-2"></a>
### [Boris Cherny 称 Claude Code 已写出 Anthropic 近全部合并代码](https://simonwillison.net/2026/Dec/23/boris-cherny/) ⭐️ 7.0/10

Claude Code 负责人 Boris Cherny 在个人文章中称，Claude Code 于 2025 年 2 月发布时，Claude 只写了 Anthropic 合并代码中的低个位数百分比；十五个月后这一比例超过 80%，如今接近 100%，而他本人已一年多没有手写代码。他还表示，团队最初制定六个月路线图，第一份用了 4 至 6 个月完成，之后依次缩短到 2 至 3 个月和一个月，如今已放弃长期路线图，转而改进迭代和决定下一步做什么的流程。这些是 Cherny 的第一人称说法，未给出统计口径、方法或独立验证。

rss · Simon Willison · 12月23日 10:29

**「背景」** Cherny 的原文题为《We are entering the software singularity》，上述引文出自该文；相关报道也转述了同一组数字，但同样以他的说法为来源。

<details><summary>参考链接</summary>
<ul>
<li>We are entering the software singularity</li>
<li>Claude Code creator Boris Cherny says the &quot;software singularity&quot; has arrived</li>

</ul>
</details>

**标签**: `#AI coding assistants`, `#software engineering`, `#Anthropic`, `#developer productivity`, `#industry commentary`

---
{% endraw %}
