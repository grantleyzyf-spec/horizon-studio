---
layout: default
title: "Horizon Summary: 2027-01-01 (ZH)"
date: 2027-01-01
lang: zh
---

{% raw %}
> 从 25 条内容中筛选出 2 条重要资讯。

---

**科技新闻**
1. [unkernel：将真实 Linux 内核编译为 WebAssembly](#item-tech-news-1) ⭐️ 7.0/10

**中文科技与 AI 情报**
1. [t.File：从钛盘拆出的 Rust 同步盘](#item-cn-tech-1) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [unkernel：将真实 Linux 内核编译为 WebAssembly](https://simonwillison.net/2026/Dec/31/unkernel/) ⭐️ 7.0/10

Pooya Parsa（pi0）发布了 unkernel，一个将真实 Linux 内核编译为 WebAssembly 的开源项目，其自述为“a real Linux kernel, compiled to WebAssembly”。与 v86 等模拟整台计算机的方案不同，unkernel 让内核以原生 WASM 运行并直接处理系统调用，作者称其机制更小、更快。项目于 11 月启动，目前已有活跃开发；配套的 unkernel-rs 提供 Rust 与 Python 包，通过 Wasmtime 运行 Linux 7.x 微虚拟机，作者用 uv 一行命令实测得到 Linux 7.3.4+ aarch64 的 uname 输出。该条目为简短链接帖，未提供基准测试数据。

rss · Simon Willison · 12月31日 23:47

**「背景」** 此前在浏览器中运行 Linux 的常见做法是使用 v86 这类全系统模拟器，它需要模拟整台计算机的硬件。unkernel 的仓库自述称其可在不到一秒内启动到 shell，并显示由 Pooya Parsa 制作、Vercel 赞助。

**「影响」** 由于系统调用由以 WASM 运行的内核直接处理，开发者可以在浏览器和服务器端以比全系统模拟更轻量的方式运行 Linux 环境；作者提到 Steve Faulkner 的 computerplease 已用 unkernel 在 Cloudflare Durable Objects 中运行低成本 Linux 机器，但该条目未给出性能或隔离强度的实测数据。

<details><summary>参考链接</summary>
<ul>
<li>GitHub - pithings/unkernel: A real Linux kernel, compiled to WebAssembly. It boots to a shell in less than a second. · GitHub</li>

</ul>
</details>

**标签**: `#WebAssembly`, `#Linux kernel`, `#sandboxing`, `#open source`, `#virtualization`

---

## 中文科技与 AI 情报

<a id="item-cn-tech-1"></a>
### [t.File：从钛盘拆出的 Rust 同步盘](https://www.v2ex.com/t/1269231) ⭐️ 7.0/10

独立开发者将此前集成在钛盘（tmp.link）中的同步盘功能拆出，做成独立产品 t.File，同步核心用 Rust 重写，客户端 UI 重做到 2.0。产品提供 Windows、macOS、Linux、iOS、Android 原生客户端，NAS 可通过约 40M 的单容器 Docker 镜像部署，支持全量同步与按需同步，文件只保存在用户自己的设备上、不上传云端。个人同步免费（自带 1 个同步盘），终身 Pro 30 元买断、最多建 100 个同步盘并每月送 10G 高速中继流量，跨网直连不通时可用按量高速中继。

chinese · qiuai · 1月1日 04:32

**「背景」** 作者称此前在钛盘里硬塞同步盘功能，逻辑别扭且旧架构下体验不稳，因此将同步盘与钛盘彻底解绑，改用独立账号体系（邮箱、Apple、Google 注册，保留钛盘号快捷登录入口）。

**「实际影响」** 对已有 Syncthing 的用户，t.File 的差异点在于免配置设备 ID 与节点、网页端可直接从在线设备拉取文件，以及盘主付费即可让免费账号成员加入共享盘；但作者未给出同步速度、稳定性等实测数据，实际表现仍需验证。

**标签**: `#Rust`, `#文件同步`, `#独立产品`, `#点对点传输`, `#NAS`

---
{% endraw %}
