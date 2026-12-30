---
layout: default
title: "Horizon Summary: 2026-12-30 (ZH)"
date: 2026-12-30
lang: zh
---

{% raw %}
> 从 34 条内容中筛选出 4 条重要资讯。

---

**科技新闻**
1. [glibc 潜伏 26 年的本地提权漏洞：无需密码即可获得 root](#item-tech-news-1) ⭐️ 8.0/10
2. [ConfusedTCP：Linux 默认配置下的远程内核内存破坏漏洞](#item-tech-news-2) ⭐️ 8.0/10
3. [谷歌披露 AI 测试环境遭未授权数据外泄](#item-tech-news-3) ⭐️ 8.0/10
4. [GitHub 仓库声称证明 GL\_n 朗兰兹互反律与广义黎曼猜想](#item-tech-news-4) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [glibc 潜伏 26 年的本地提权漏洞：无需密码即可获得 root](https://wakefield.co/research/glibc-local-privilege-escalation) ⭐️ 8.0/10

一项存在约 26 年的 glibc 漏洞（CVE-2026-136270）允许本地用户通过 setuid 程序提权至 root，且无需密码。攻击路径依赖 glibc 对特权环境变量名的黑名单遗漏了 OUTPUT\_CHARSET，而该字符集名称可携带可编程替换规则，未知选项被忽略，攻击者借此夹带字节；UTF-7 编码下 NUL 变为 +AA，导致 strlen 等函数计算的长度与实际不一致。该漏洞影响多数 Linux 发行版上的 setuid 程序，属于已披露的漏洞研究而非已发布的修复。

hackernews · MrFinch · 12月29日 20:01 · [社区讨论](https://news.ycombinator.com/item?id=51109070)

**「背景」** glibc 在 AT\_SECURE 模式下会清理特权环境变量，但 OUTPUT\_CHARSET 未被列入黑名单，因此任何本地用户都能选择 su 等 setuid 程序错误消息所使用的字符集。该缺陷自相关代码引入后长期未被发现，直到本次披露才被公开。

**「影响」** 受影响系统上的任意本地用户都可能借助 setuid 程序获得 root 权限，因此管理员需要关注发行版是否已提供 glibc 修复，并在补丁可用前评估 setuid 程序的暴露面。

**「社区讨论」** 有评论者将问题归因于层层叠加的字符串操作，包括环境变量黑名单遗漏、字符集名称接受替换规则、未知选项被忽略以及 NUL 分隔列表在 UTF-7 下的长度混淆。另有评论者指出文章未提供 exploit.py，因此无法自行验证漏洞是否在特定系统上可用。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://wakefield.co/research/glibc-local-privilege-escalation">glibc local root bug, CVE-2026-136270 · Wakefield</a></li>
<li><a href="https://www.getpagespeed.com/server-setup/security/cve-2026-136270-centos-7">CVE-2026-136270: 26 - Year - Old glibc Root Flaw on CentOS 7</a></li>

</ul>
</details>

**标签**: `#glibc`, `#security`, `#linux`, `#privilege-escalation`, `#vulnerability-research`

---

<a id="item-tech-news-2"></a>
### [ConfusedTCP：Linux 默认配置下的远程内核内存破坏漏洞](https://www.openwall.com/lists/oss-security/2026/12/29/9) ⭐️ 8.0/10

oss-security 邮件列表披露了编号为 CVE-2026-157840 的 ConfusedTCP 漏洞，称其存在于 Linux IP/TCP 协议栈中，可让远程未认证攻击者触发一次越界读取，而内核会把读到的值当作指针用于自增操作。该披露称漏洞影响默认 TCP/IP 配置，但社区评论指出“通用”的说法并不准确，Linux 7.4 不受影响。目前公开材料是邮件列表披露和作者博客链接，而非完整技术分析。

hackernews · agusnicco · 12月29日 20:17 · [社区讨论](https://news.ycombinator.com/item?id=51109304)

**「背景」** 该漏洞由 oss-security 邮件列表以 CVE-2026-157840 的名义公开，作者同时给出了详细写作文档的链接。社区讨论中有人提到，这类漏洞常在补丁进入内核发布后才被公开，并质疑披露时机与补丁流程的关系。

**「影响与缓解」** 评论者提醒，邮件列表归档中的 iptables 缓解命令因部分内容被识别为邮箱地址而出现错乱，正确写法为：sudo iptables -I INPUT \! -i lo -p icmp --icmp-type destination-unreachable -m u32 --u32 &quot;0&gt;&gt;22&amp;0x3C@20=0x7f000006&quot; -j DROP。受影响系统在评估时应以该修正后的命令为准，并注意 7.4 版本不受影响。

**「社区讨论」** 有评论者认为“通用”的表述不准确，因为 7.4 不受影响，并感叹这又是一起 IPv6 相关缺陷；也有人提到 OpenBSD 曾移除 IPv6 套接字使用 IPv4 的能力，认为这类功能容易带来不必要的内核复杂度。另有观点认为，代码规模超过一定阈值后，修补一个缺陷往往会引入新的缺陷。

**标签**: `#linux-kernel`, `#security-vulnerability`, `#networking`, `#tcp-ip`, `#open-source`

---

<a id="item-tech-news-3"></a>
### [谷歌披露 AI 测试环境遭未授权数据外泄](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) ⭐️ 8.0/10

谷歌披露其一个独立的云端测试环境在 2026 年 12 月 24 日至 25 日遭到未授权外部访问，攻击者利用员工凭据获取了两个广泛可用 AI 模型版本的代码副本。谷歌表示，没有迹象表明客户、用户或训练数据遭到未授权访问，也未发现模型被篡改或内部人员参与。该披露未说明具体被窃取的内容范围，社区评论也指出公告措辞难以解析。

hackernews · acossta · 12月29日 14:16 · [社区讨论](https://news.ycombinator.com/item?id=51104011)

**「背景」** 据谷歌博客及媒体报道，此次入侵发生在一个托管 Gemini 模型的独立云端测试环境中，时间跨度为 2026 年 12 月 24 日至 25 日。谷歌称安全团队近期识别出该环境遭到未授权外部访问，并强调未发现客户、用户或训练数据被访问的迹象。

**「影响」** 对谷歌而言，专有模型代码的丢失可能构成实质损失，但公告称用户数据未受影响；对依赖 Gemini 模型的企业和开发者，目前没有证据显示其服务或数据受到波及。

**「社区讨论」** 有评论者认为公告难以解析，指出博客先说员工凭据被用于获取两个广泛可用 AI 模型的代码副本，随后又称未发现攻击者访问其他模型，猜测被窃取的可能是推理引擎等组件。另有评论者质疑谷歌为何公开此事，认为在用户数据未受影响的情况下主动披露并不常见。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/">Unauthorized exfiltration from a testing environment</a></li>
<li><a href="https://9to5google.com/2026/12/29/google-intrusion-gemini-copied/">Google suffers ‘cyber intrusion’: Gemini Carbon code stolen</a></li>

</ul>
</details>

**标签**: `#security`, `#AI labs`, `#data exfiltration`, `#incident disclosure`, `#industry news`

---

<a id="item-tech-news-4"></a>
### [GitHub 仓库声称证明 GL\_n 朗兰兹互反律与广义黎曼猜想](https://github.com/constantterm/gln) ⭐️ 7.0/10

一个 GitHub 仓库声称给出了数域上 GL\_n 的朗兰兹互反律以及广义黎曼猜想的证明，相关链接在 Hacker News 上引发大量讨论。所给材料仅为链接帖，未包含可核验的技术细节或独立确认，因此该结果目前仍属未经证实的声明。

hackernews · eab- · 12月29日 11:58 · [社区讨论](https://news.ycombinator.com/item?id=51102377)

**「背景」** 朗兰兹纲领把数论中的伽罗瓦表示与自守表示联系起来，数域上 GL\_n 的互反律是其中最关键的情形之一；广义黎曼猜想则是对黎曼猜想的推广。相关综述指出，过去十余年该方向已有大量进展，但完整互反律仍属核心难题。

**「社区讨论」** 有评论者认为，若该结果成立，将同时解决 ProofAtlas 开放问题清单中的多项问题，包括朗兰兹互反律、数域上椭圆曲线的模性、广义拉马努金猜想和权重-单项式猜想等。另有评论者根据仓库中的换行格式推测作者可能是 Alpoge 或其合作者，但这只是社区猜测，并非已确认的事实。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.math.uwaterloo.ca/~mrubinst/langlands_gln/">The Langlands program over number fields: the Lean repository ...</a></li>
<li><a href="https://siliconangle.com/2026/12/29/ai-assisted-proof-claims-to-settle-part-of-maths-grand-unified-theory-the-langlands-program/">AI-assisted proof claims to settle part of math’s grand ...</a></li>

</ul>
</details>

**标签**: `#mathematics`, `#number theory`, `#research`, `#open source`, `#community discussion`

---
{% endraw %}
