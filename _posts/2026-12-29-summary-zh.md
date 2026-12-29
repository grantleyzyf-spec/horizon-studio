---
layout: default
title: "Horizon Summary: 2026-12-29 (ZH)"
date: 2026-12-29
lang: zh
---

{% raw %}
> 从 28 条内容中筛选出 6 条重要资讯。

---

**科技新闻**
1. [Anthropic 移除 Claude Desktop 隐藏反欺诈测试](#item-tech-news-1) ⭐️ 8.0/10
2. [Linux man-pages 因缺乏资金停止维护](#item-tech-news-2) ⭐️ 8.0/10
3. [Ansible Galaxy 官方仓库遭入侵，需核查近期下载](#item-tech-news-3) ⭐️ 8.0/10
4. [OpenSSH 10.7 发布：大量修复并启动经典密码学应对](#item-tech-news-4) ⭐️ 8.0/10
5. [莫里斯蠕虫原始源码在 38 年后被找回并公开存档](#item-tech-news-5) ⭐️ 7.0/10

**中文科技与 AI 情报**
1. [Claude 客户端内置设备扫描模组被移除](#item-cn-tech-1) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Anthropic 移除 Claude Desktop 隐藏反欺诈测试](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) ⭐️ 8.0/10

Anthropic 发布支持文章，说明已从 Claude Desktop 中移除一项隐藏的反欺诈测试。该测试于 12 月 15 日至 27 日期间在不到 10% 的 Free、Pro、Max 和 Ultra 账户上运行，收集了因设备而异的设备数据，Anthropic 表示正在删除测试期间收集的数据。文章未说明具体收集了哪些数据，也未直接回答用户账户是否被纳入测试。

hackernews · matthieu\_bl · 12月29日 01:18 · [社区讨论](https://news.ycombinator.com/item?id=51097445)

**「背景」** 据外部报道，Anthropic 的 Addy Osmani 称该隐藏设备检查是用于识别账户农场和转售者的测试，研究人员曝光其检查硬件、网络和工作场所信息后，Anthropic 将其关闭。

**「影响」** 使用 Claude Desktop 的 Free、Pro、Max 和 Ultra 用户中，被纳入测试的账户数据将被删除；但文章未提供逐账户查询方式，用户无法据此确认自己的设备是否曾被检查。

**「社区讨论」** 评论者质疑文章只列举数据“包括”哪些内容而非完整范围，并批评其未道歉、未承认不当行为，认为移除测试是因为被发现。也有评论指出“不到 10%”仍涉及大量账户，且反欺诈理由不能自动覆盖账户安全之外的数据收集。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://news.sulat.com/2026/12/28/claude-desktop-device-check/">Anthropic turns off Claude Desktop ’s hidden device check</a></li>
<li><a href="https://www.indiatoday.in/technology/news/story/anthropic-caught-secretly-checking-130-pc-details-on-claude-desktop-and-now-turns-it-off-3069816-2026-12-28">Anthropic caught secretly checking 130 PC details on Claude ...</a></li>

</ul>
</details>

**标签**: `#AI policy`, `#privacy`, `#Anthropic`, `#Claude Desktop`, `#security`

---

<a id="item-tech-news-2"></a>
### [Linux man-pages 因缺乏资金停止维护](https://lwn.net/ml/all/ay2sbs7hA4yy04_x@devuan/) ⭐️ 8.0/10

Linux man-pages 项目因缺乏资金而不再维护。该项目是 Linux 系统手册页的主要上游来源，长期由 Michael Kerrisk 维护，后由继任者接手；如今继任者也已停止维护。这一变化影响依赖 man-pages 获取系统调用、库函数和配置文件文档的开发者与发行版维护者。

hackernews · LawnGnome · 12月28日 20:16 · [社区讨论](https://news.ycombinator.com/item?id=51093501)

**「背景」** Linux man-pages 项目自 2004 年起由 Michael Kerrisk 维护，2020 年起 Alejandro Colomar 加入担任共同维护者。社区评论指出，Kerrisk 于 2021 年移交维护工作，如今继任者也已停止维护。

**「影响」** 依赖 man-pages 的发行版和开发者将失去上游文档更新，需要自行维护补丁或寻找替代文档来源。

**「社区讨论」** 有评论者认为技术写作岗位受 AI 冲击最严重，并担忧文档维护的可持续性；也有人分享用 Claude 生成文档的经验，称结果混杂了有用信息、错误内容和过度解释，需要大量人工指导才能达到可用水平。另有评论者回顾了 Kerrisk 多年来的贡献，认为维护工作接连移交是巨大损失。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://news.ycombinator.com/item?id=51093501">Linux man - pages are no longer maintained due to lack of funding</a></li>
<li><a href="https://www.kernel.org/doc/man-pages/maintaining.html">Maintaining Linux man - pages</a></li>

</ul>
</details>

**标签**: `#linux`, `#documentation`, `#open-source`, `#maintenance`, `#funding`

---

<a id="item-tech-news-3"></a>
### [Ansible Galaxy 官方仓库遭入侵，需核查近期下载](https://lava.security/blog/ansible-galaxy-compromise) ⭐️ 8.0/10

Ansible 官方 Galaxy 仓库遭到入侵，攻击者可能通过受信任的 collection 分发恶意更新。报道建议自 12 月 7 日起直接或经由镜像、缓存下载过 collection 的组织核查其完整性。

hackernews · geerlingguy · 12月28日 17:00 · [社区讨论](https://news.ycombinator.com/item?id=51090466)

**「背景」** Ansible Galaxy 是团队下载 Ansible collection 和 role 的公共仓库。据 Lava 的披露，攻击者利用一个零日漏洞入侵了 Galaxy 的生产基础设施，该漏洞于 12 月 7 日被利用，而入侵直到 12 月 26 日才被发现。

**「影响」** 自 12 月 7 日起从 Galaxy 或其镜像、缓存获取过 collection 的组织应尽快核验已安装内容的完整性，因为恶意更新可能已通过受信任的 collection 进入其环境。

**「社区讨论」** 有评论者认为，生成式 AI 让攻击者更容易绕过既有防护，并预计此类事件会增多；也有人表示将重新评估自托管服务的暴露面，考虑改用 VPN 限制访问。另有评论者指出包管理器仓库目前风险最高，并分享了在 Ansible 论坛上查询已安装 collection 与 role 的方法。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://lava.security/blog/ansible-galaxy-compromise">Lava Uncovers Breach of Ansible’s Official Registry | LAVA</a></li>
<li><a href="https://hol.org/blog/ansible-galaxy-compromise">Ansible Galaxy compromise on 7 December 2026, collections to ...</a></li>

</ul>
</details>

**标签**: `#supply-chain-security`, `#ansible`, `#open-source`, `#security-incident`, `#devops`

---

<a id="item-tech-news-4"></a>
### [OpenSSH 10.7 发布：大量修复并启动经典密码学应对](https://www.openssh.org/releasenotes.html) ⭐️ 8.0/10

OpenSSH 10.7 已发布，官方称这是项目首次回应经典密码学（尤其是有限域密码学与 256 位素数域椭圆曲线密码学）日益增长的不确定性。发布说明还指出，该版本包含数量空前的缺陷修复，其中部分具有安全影响：在 10.6 到 10.7 之间的 2.5 个月里，提交的变更数量超过了整个 2025 年。

hackernews · hellcow · 12月28日 13:41 · [社区讨论](https://news.ycombinator.com/item?id=51087429)

**「背景」** OpenSSH 的发布说明此前已预告，未来版本将默认关闭压缩，并在下一版本中于客户端禁用有限域 Diffie-Hellman、在服务端禁用 384 位以下的椭圆曲线 Diffie-Hellman。

**「影响」** 有第三方分析称，升级到 10.7 会破坏 ControlPath 与 KnownHostsCommand 相关配置，运维方在批量部署前应先检查这些配置项。

**「社区讨论」** 有评论者认为，在 SSH 这一层去掉压缩是值得欢迎的，因为压缩长期被视为违反关注点分离，后来还暴露出密码学上的隐患。另有评论者询问，在回归 ECDSA 后是否需要重新担心 nonce 重用，以及是否应遵循诸如为虚拟机配置 virtio-rng 之类的运维指引。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://vinish.dev/openssh-10-7-released-post-quantum-p384">OpenSSH 10.7 Released With P-384 Default Keys and Many ...</a></li>
<li><a href="https://bytesprint.io/blog/openssh-release-changes">OpenSSH 10.7 Release: What Changed and What to Fix First</a></li>

</ul>
</details>

**标签**: `#OpenSSH`, `#cryptography`, `#security`, `#open source`, `#release notes`

---

<a id="item-tech-news-5"></a>
### [莫里斯蠕虫原始源码在 38 年后被找回并公开存档](https://www.stratosphereips.org/blog/2026/12/26/hunting-for-the-worm) ⭐️ 7.0/10

Stratosphere IPS 的一篇博客文章记录了作者在 1988 年莫里斯蠕虫事件 38 年后追踪并找回其原始源码的过程，相关代码现已在线存档。文章称作者先列出 30 多名与蠕虫分析有关的人员并逐一联系，最终获得源码；社区评论指出，文中未说明是否联系过蠕虫作者罗伯特·莫里斯，也未解释为何不能透露档案来源。

hackernews · WaluigiBSOD · 12月28日 22:13 · [社区讨论](https://news.ycombinator.com/item?id=51095312)

**「背景」** 莫里斯蠕虫于 1988 年 11 月 2 日被释放到互联网上，其作者罗伯特·塔潘·莫里斯是密码学家罗伯特·莫里斯的儿子。此前流传的 worm.c、hs.c、cracksome.c 等文件是对 1988 年二进制程序的反编译结果，而非原始源码；据 GitHub 上的存档仓库说明，原始源码于 2026 年 12 月 28 日在第 40 届混沌通信大会（40C3）上公开发布。

**「社区讨论」** 评论者 ssel 给出了 Internet Archive 上的源码存档链接，bentley 则质疑作者是否联系过罗伯特·莫里斯本人，并批评文章篇幅被无关内容占据。ielillo 询问作者是否向美国情报机构提出过信息公开申请，sgnelson 则追问档案的实际持有者以及作者为何称自己“无权透露”。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Morris_worm">Morris worm - Wikipedia</a></li>
<li><a href="https://github.com/dstadulis/morris_worm_source_code_release">Morris Worm Original Source Code (1988) — Historical Archive</a></li>
<li><a href="https://github.com/agiacalone/morris-worm-malware">GitHub - agiacalone/morris-worm-malware: The Morris worm, or ...</a></li>

</ul>
</details>

**标签**: `#security`, `#malware`, `#computer-history`, `#source-code`, `#archival-research`

---

## 中文科技与 AI 情报

<a id="item-cn-tech-1"></a>
### [Claude 客户端内置设备扫描模组被移除](https://sspai.com/post/121835) ⭐️ 7.0/10

开发者 WildVariable 逆向分析 Claude 桌面客户端时发现，Anthropic 内置了一个名为 Umber Finch 的 256KB 加密二进制模块，可远程启动设备扫描并回传报告，报告包含 136 个字段、执行 153 项系统查询，采集范围涵盖 Windows 用户名、GUID、TPM 背书公钥、硬件配置、网络与代理设置、键鼠操作次数、系统运行时间、屏幕锁定状态，以及杀毒软件、磁盘加密、安全启动、Windows 激活状态、开放端口、DNS 和代理设置等。Anthropic 的 Addy Osmani 回应称，该模块用于测试识别批量运营账号及转售 Claude 访问权限的行为，未读取聊天记录；相关测试已停止，若未来纳入正式反滥用机制将进一步披露工作原理，新版本中该模块已被移除。

rss · 少数派 · 12月29日 00:26

**「背景」** Cybernews 报道称，该模块会等待指令、扫描电脑并将报告回传 Anthropic；随后 Anthropic 在 Windows 和 macOS 版 Claude Desktop 中停用了这一设备指纹机制，但尚未说明实际收集了哪些数据以及如何收集（tool-2-1、tool-2-2、tool-2-3）。

**「影响」** 对使用 Claude 桌面客户端的用户而言，该模块的采集范围远超常规遥测：除硬件与系统标识外，还包括代理特征、Hosts 文件修改、调试器与代码注入检测等，且可在用户不知情时远程触发。Anthropic 称测试已停止、新版本已移除该模块，但未公开实际采集的数据范围，用户若关注隐私，可核对客户端版本或使用移除了该模块的第三方构建。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://cybernews.com/security/anthropic-claude-desktop-umber-finch-tracking/">Claude Desktop device-scanning module sparks ... - Cybernews</a></li>
<li><a href="https://tech.yahoo.com/ai/claude/articles/anthropic-disables-hidden-claude-desktop-150500060.html">Anthropic disables hidden Claude Desktop device-inspection ...</a></li>
<li><a href="https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/">Anthropic removes Claude app system scanner after privacy ...</a></li>

</ul>
</details>

**标签**: `#隐私安全`, `#Claude`, `#逆向分析`, `#腾讯混元`, `#具身智能`

---
{% endraw %}
