---
layout: default
title: "Horizon Summary: 2026-12-24 (ZH)"
date: 2026-12-24
lang: zh
---

{% raw %}
> 从 28 条内容中筛选出 2 条重要资讯。

---

**科技新闻**
1. [上游 anacron 自 2025 年 12 月起被植入后门](#item-tech-news-1) ⭐️ 8.0/10
2. [Arm Hackintosh 搭配 AMD RDNA3 的自定义 Metal 驱动](#item-tech-news-2) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [上游 anacron 自 2025 年 12 月起被植入后门](https://www.openwall.com/lists/oss-security/2026/12/24/12) ⭐️ 8.0/10

oss-security 邮件列表报告，上游 anacron 的 2.3-46 至 2.3-53 版本存在后门。评论者指出，Debian 稳定版 trixie 仅包含 2.3-43，因此不受影响，但 Ubuntu 26.10 和 Kali Linux 确实发布了受影响的软件包。

hackernews · amlweems · 12月24日 19:48 · [社区讨论](https://news.ycombinator.com/item?id=51041924)

**「背景」** 该后门被追踪为 CVE-2026-159651，据称可通过在 /tmp 中创建匹配特定 SHA-256 哈希的内容，以 root 权限执行本地代码。相关报道称，后门是通过 Debian 的一次提交引入的，并出现在 Ubuntu 26.10 的 2.3-50ubuntu1 和 Kali 的 2.3-53 构建中。

**「影响与处置」** 受影响的系统包括 Ubuntu 26.10 和 Kali Linux 中携带该后门的 anacron 构建；Debian 稳定版 trixie 的 2.3-43 早于受影响范围。Debian 安全团队已在 Sid 中发布 anacron 2.3-53.1 修复版本，但 Forky 的软件包索引仍列出受影响版本。

**「社区讨论」** 有评论者质疑为何一个庞大且无实际价值的改动会被合并进这个老旧稳定的软件包，并怀疑是否只是被草率批准。另有评论者指出，在 /tmp 中查找 4096 字节文件可能找不到已运行的后门，因为 anacron 会添加邮件头使文件约为 4300 字节，并建议用 grep 搜索特定 Message-ID 字符串；该评论者还称 Ubuntu 26.10 桌面版默认安装 anacron，27.04 每日构建和 Debian testing 的 live 镜像也是如此。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.rapid7.com/db/vulnerabilities/cve-2026-159651/">CVE-2026-159651: itzur Anacron: anacron 2.3-46 through 2.3-53 ...</a></li>
<li><a href="https://daily.dev/posts/backdoor-in-upstream-anacron-since-dec-2025-44mt7g3ph">backdoor in upstream anacron since Dec 2025 - daily.dev</a></li>
<li><a href="https://runtimewire.com/article/debian-ships-anacron-backdoor-fix-for-sid">Debian ships Anacron backdoor fix for Sid - runtimewire.com</a></li>
<li><a href="https://www.rapid7.com/db/vulnerabilities/cve-2026-159651/">CVE-2026-159651: itzur Anacron: anacron 2.3-46 through 2.3-53 ...</a></li>
<li><a href="https://hol.org/guard/security/campaigns/debian-anacron-backdoor">There is a backdoor in the anacron package in Debian, which ...</a></li>
<li><a href="https://pkg.kali.org/pkg/anacron">anacron - Kali Linux Package Tracker</a></li>

</ul>
</details>

**标签**: `#supply-chain-security`, `#open-source`, `#linux-distributions`, `#vulnerability`, `#anacron`

---

<a id="item-tech-news-2"></a>
### [Arm Hackintosh 搭配 AMD RDNA3 的自定义 Metal 驱动](https://www.jeffgeerling.com/blog/2026/thelio-astra-hackintosh-with-amd-gpu/) ⭐️ 7.0/10

Jeff Geerling 记录了他构建一台基于 Arm 的 Hackintosh 的过程，并为其编写了支持 AMD RDNA3 GPU 的自定义 Metal 驱动。由于 Metal 没有公开的驱动规范，这一实现属于非平凡的工程工作，主要面向 Hackintosh 与开源图形驱动爱好者。

hackernews · trollied · 12月24日 15:42 · [社区讨论](https://news.ycombinator.com/item?id=51039008)

**「背景」** Hackintosh 通常指在非苹果硬件上运行 macOS；随着苹果转向自研 Arm 芯片并逐步放弃 Intel 支持，这类项目一度被认为难以为继。据 AppleInsider 报道，Geerling 的 Metal 驱动可支持 AMD Polaris、RDNA2 和 RDNA3 独立显卡，而 Metal 本身并不向驱动作者提供公开规范。

**「社区讨论」** 有评论者指出 Metal 相当复杂且缺乏驱动规范，并建议用其 metal2vulkan 一致性测试套件验证该驱动；也有人认为苹果硬件本身出色，问题在于操作系统，还有人感叹 Arm 时代让 Hackintosh 的成本更高。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://appleinsider.com/articles/26/12/24/arm-hackintosh-with-128-cores-hints-at-what-mac-pro-could-have-been">ARM Hackintosh with 128 cores shows Mac Pro&#x27;s lost potential</a></li>

</ul>
</details>

**标签**: `#GPU drivers`, `#Metal`, `#Arm`, `#Hackintosh`, `#open source`

---
{% endraw %}
