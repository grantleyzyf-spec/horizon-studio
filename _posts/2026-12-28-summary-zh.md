---
layout: default
title: "Horizon Summary: 2026-12-28 (ZH)"
date: 2026-12-28
lang: zh
---

{% raw %}
> 从 31 条内容中筛选出 3 条重要资讯。

---

**科技新闻**
1. [Linux man-pages 项目因缺乏资金停止维护](#item-tech-news-1) ⭐️ 8.0/10
2. [Ansible 官方 Galaxy 仓库遭入侵，12 月 7 日后下载的集合受影响](#item-tech-news-2) ⭐️ 8.0/10
3. [OpenSSH 10.7 发布：大量安全修复与经典密码学应对](#item-tech-news-3) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Linux man-pages 项目因缺乏资金停止维护](https://lwn.net/ml/all/ay2sbs7hA4yy04_x@devuan/) ⭐️ 8.0/10

Linux man-pages 项目因缺乏资金而不再维护。该项目是 Linux 手册页的主要来源之一，其维护中断意味着这一广泛使用的文档资源将不再获得持续更新。

hackernews · LawnGnome · 12月28日 20:16 · [社区讨论](https://news.ycombinator.com/item?id=51093501)

**「背景」** 手册页（man page）是 Unix 及类 Unix 系统中常见的软件文档形式，Linux man-pages 项目则提供这些手册页的 HTML 渲染版本，并汇集了多个自由软件项目的页面。

**「社区讨论」** 有评论者认为，文档工程岗位受 AI 冲击最严重，许多从业者已被裁员且难以再就业；也有人回忆手册页清晰写作风格的价值，并指出 LLM 虽能辅助写作，但难以稳定复现这种风格。另有评论者提到，Linux man-pages 项目在 2004 至 2021 年间由 Michael Kerrisk 维护，此后交接给继任者，如今继任者也已停止维护，并称这是巨大损失。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Man_page">man page - Wikipedia</a></li>
<li><a href="https://man7.org/linux/man-pages/">Linux man pages online</a></li>

</ul>
</details>

**标签**: `#linux`, `#open-source`, `#documentation`, `#maintenance`, `#funding`

---

<a id="item-tech-news-2"></a>
### [Ansible 官方 Galaxy 仓库遭入侵，12 月 7 日后下载的集合受影响](https://lava.security/blog/ansible-galaxy-compromise) ⭐️ 8.0/10

Ansible 官方 Galaxy 仓库发生安全入侵，自 12 月 7 日以来下载的集合（collections）受到影响。据 Lava 披露，攻击者利用一个零日漏洞入侵了 Galaxy 的生产基础设施，并于 12 月 26 日被发现，Lava 当天向 Red Hat 报告。凡自 12 月 7 日起直接或经由镜像、缓存下载过 Galaxy 集合的组织，都应校验其完整性。

hackernews · geerlingguy · 12月28日 17:00 · [社区讨论](https://news.ycombinator.com/item?id=51090466)

**「背景」** Ansible Galaxy 是 Ansible 官方的集合与角色分发仓库，被广泛用于软件供应链。Lava 称其研究团队于 2026 年 12 月 26 日发现攻击者利用零日漏洞入侵了 Galaxy 的生产基础设施，并指出该入侵提高了恶意更新通过受信任集合分发的风险。

**「影响」** Lava 将此次事件定性为影响全球组织的供应链风险，并称其发现了一个被利用的零日漏洞。受影响组织需要核查自 12 月 7 日起安装的集合及其来源，包括通过镜像或缓存获取的副本。

**「社区讨论」** 有评论者认为，包管理器仓库目前处于最高风险之中，并提到自己已将使用的三个 Ansible Galaxy 模块本地化（vendored），同时避免 linter 调用集合安装器或下载校验模式。另有评论者转发了在 Ansible 论坛上查询已安装集合、版本、路径、来源和日期的说明，因为原评论已无法访问。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://lava.security/blog/ansible-galaxy-compromise">Lava Uncovers Breach of Ansible ’s Official Registry | LAVA</a></li>
<li><a href="https://lava.security/blog/ansible-galaxy-compromise">Lava Uncovers Breach of Ansible ’s Official Registry | LAVA</a></li>

</ul>
</details>

**标签**: `#security`, `#supply-chain`, `#ansible`, `#open-source`, `#incident-response`

---

<a id="item-tech-news-3"></a>
### [OpenSSH 10.7 发布：大量安全修复与经典密码学应对](https://www.openssh.org/releasenotes.html) ⭐️ 8.0/10

OpenSSH 10.7 已发布，包含数量空前的缺陷修复，其中部分具有安全影响。发布说明称，在 10.6 到 10.7 之间的 2.5 个月里，提交的变更数量超过了整个 2025 年。该版本也是 OpenSSH 项目对经典密码学日益增长的不确定性的初步回应，重点关注有限域密码学和 256 位素数域上的椭圆曲线密码学。

hackernews · hellcow · 12月28日 13:41 · [社区讨论](https://news.ycombinator.com/item?id=51087429)

**「背景」** 椭圆曲线密码学是一种基于有限域上椭圆曲线代数结构的公钥密码方法，相比基于有限域模幂运算的密码系统，它可以用更小的密钥提供同等安全性。OpenSSH 10.7 的发布说明明确将有限域密码学和 256 位素数域上的椭圆曲线密码学列为项目初步回应的对象。

**「影响」** 由于 OpenSSH 广泛部署于基础设施，且该版本包含具有安全影响的修复，运维方需要关注升级路径；评论者指出，安全补丁传播到部分发行版可能需要数月，而且通信两端都需要升级。

**「社区讨论」** 有评论者认为，在这一层放弃压缩是值得欢迎的，并称压缩长期存在关注点分离问题，后来还带来了严重的密码学影响。另有评论者询问，在转向 ECDSA 后是否需要再次担心 nonce 重用，并提到 Linux 已修复多数与启动时 urandom 初始化相关的怪癖，同时建议考虑诸如确保所有虚拟机使用 virtio-rng 之类的运维指引。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Elliptic-curve_cryptography">Elliptic - curve cryptography - Wikipedia</a></li>
<li><a href="https://www.openssh.org/txt/release-10.7">openssh .org/txt/ release - 10 . 7</a></li>

</ul>
</details>

**标签**: `#OpenSSH`, `#cryptography`, `#security`, `#open source`, `#infrastructure`

---
{% endraw %}
