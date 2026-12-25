---
layout: default
title: "Horizon Summary: 2026-12-25 (ZH)"
date: 2026-12-25
lang: zh
---

{% raw %}
> 从 26 条内容中筛选出 6 条重要资讯。

---

**科技新闻**
1. [研究者披露基于 TLS 漏洞的完整零点击 AirDrop 攻击链](#item-tech-news-1) ⭐️ 8.0/10
2. [上游 anacron 自 2025 年 12 月起被植入后门](#item-tech-news-2) ⭐️ 8.0/10
3. [Arm Hackintosh 搭配 AMD RDNA3 的自定义 Metal 驱动](#item-tech-news-3) ⭐️ 7.0/10
4. [IBM 大型机如何运行并延续至今](#item-tech-news-4) ⭐️ 7.0/10
5. [荷兰法院下令 Meta 停止在荷兰销售智能眼镜](#item-tech-news-5) ⭐️ 7.0/10

**中文科技与 AI 情报**
1. [腾讯混元发布 Hy4.1 flash 并开放权重](#item-cn-tech-1) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [研究者披露基于 TLS 漏洞的完整零点击 AirDrop 攻击链](https://calif.io/research/airdrop) ⭐️ 8.0/10

一名研究者公开了一条完整的零点击 AirDrop 攻击链：先利用 TLS 漏洞伪造身份，使 AirDrop 接受并自动打开恶意 PDF，再结合 PDF 查看器漏洞、沙箱逃逸和内核漏洞实现代码执行。该研究属于漏洞披露与演示，而非已确认的大规模在野利用；研究者同时讨论了 iOS 的沙箱机制和 Lockdown Mode 等缓解措施。

hackernews · tech234a · 12月24日 21:42 · [社区讨论](https://news.ycombinator.com/item?id=51043148)

**「背景」** 该攻击链由五个环节组成：TLS 漏洞让攻击设备冒充手机所有者，AirDrop 因此接受并打开 PDF，随后串联 PDF 查看器漏洞、沙箱逃逸和内核漏洞。Lockdown Mode 会限制 iOS 和 iPadOS 应用的安全相关功能，并在接收 AirDrop 文件时要求用户确认，但研究者指出伪造身份仍可生效。

**「影响」** 对 iOS 用户而言，开启 Lockdown Mode 可阻止 AirDrop 自动接收文件，但无法阻止攻击者伪造身份发起请求，因此仍需对看似来自自己设备或联系人的 AirDrop 请求保持警惕。

**「社区讨论」** 有评论者质疑 iOS 为何频繁受到 PDF 查看器类漏洞影响，并认为该组件应被沙箱隔离；也有人指出此类 PDF 漏洞并非 iOS 独有，但 AirDrop 漏洞与 PDF 漏洞的组合尤其危险。另有评论者关注研究者是否已向 Apple 披露其持有的三个关键 iOS 漏洞，包括一个沙箱逃逸。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://calif.io/research/airdrop">A full 0 - click AirDrop chain from a TLS bug , plus a second attack...</a></li>
<li><a href="https://news.ycombinator.com/item?id=51043148">A full 0 - click AirDrop chain from a TLS bug | Hacker News</a></li>
<li><a href="https://support.apple.com/en-us/105120">About Lockdown Mode - Apple Support</a></li>

</ul>
</details>

**标签**: `#security`, `#iOS`, `#AirDrop`, `#TLS`, `#exploit-research`

---

<a id="item-tech-news-2"></a>
### [上游 anacron 自 2025 年 12 月起被植入后门](https://www.openwall.com/lists/oss-security/2026/12/24/12) ⭐️ 8.0/10

一份 oss-security 报告披露，上游 anacron 的 2.3-46 至 2.3-53 版本存在后门，攻击者可让一个符合特定 SHA-256 哈希的 4KB 载荷以 root 身份运行。受影响范围仅限这些较新版本，Debian 稳定版（trixie 为 2.3-43）不受影响，但 Ubuntu 26.10 和 Kali Linux 已发布受影响软件包。

hackernews · amlweems · 12月24日 19:48 · [社区讨论](https://news.ycombinator.com/item?id=51041924)

**「背景」** anacron 是面向不常开机的桌面和笔记本系统的定时任务工具，常作为 task-desktop、task-laptop 等默认任务的依赖被安装。据 oss-security 报告，该后门是在审计 Debian 软件包时发现的，影响 2.3-46 至 2.3-53 版本，可让攻击者以 root 身份运行一个匹配特定 SHA-256 哈希的 4KB 载荷。

**「影响与排查」** Debian 稳定版用户不受影响，但 Ubuntu 26.10 桌面版默认安装 anacron，Ubuntu 27.04 每日构建和 Debian testing 的 live 镜像也包含该软件包，这些环境的用户应核对版本。有评论者指出，按 4096 字节大小在 /tmp 中查找载荷可能失效，因为 anacron 会为文件添加邮件头，使其增长到约 4300 字节；他建议改用 grep 搜索载荷中的特定 Message-ID 字符串，前提是文件尚未被删除。

**「社区讨论」** 有评论者质疑，为何这样一个老旧稳定软件包会合入如此大的改动，并怀疑审查流于形式。另有评论者好奇攻击目标：该后门需要攻击者能向 /tmp 写入文件，且依赖多个环节，因此其实际利用场景并不明确。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.openwall.com/lists/oss-security/2026/12/24/12">oss - security - backdoor in upstream anacron since Dec 2025</a></li>
<li><a href="https://berryheberg.com/blog/anacron-backdoor-debian-ubuntu-26-10">Anacron: a backdoor hidden in Debian for a year, Ubuntu 26.10 ...</a></li>
<li><a href="https://www.cyberkendra.com/2026/12/anacron-backdoor-cve-2026-159651.html">Anacron Backdoor CVE-2026-159651 Hits Ubuntu 26.10, Debian</a></li>
<li><a href="https://securityonline.info/anacron-backdoor-debian-ubuntu/">Anacron Backdoor in Debian and Ubuntu Can Run Code as Root</a></li>

</ul>
</details>

**标签**: `#security`, `#supply-chain`, `#linux`, `#open-source`, `#vulnerability`

---

<a id="item-tech-news-3"></a>
### [Arm Hackintosh 搭配 AMD RDNA3 的自定义 Metal 驱动](https://www.jeffgeerling.com/blog/2026/thelio-astra-hackintosh-with-amd-gpu/) ⭐️ 7.0/10

Jeff Geerling 记录了一台基于 Arm 的 Hackintosh，通过自定义 Metal 驱动让 AMD RDNA3 GPU 在 macOS 下工作。由于 Metal 的驱动要求没有公开文档，这一实现属于技术上的新尝试；文章给出了具体实现细节，并提到可用社区提供的 metal2vulkan 一致性测试套件进行验证。该方案面向 Hackintosh 爱好者，属于小众领域。

hackernews · trollied · 12月24日 15:42 · [社区讨论](https://news.ycombinator.com/item?id=51039008)

**「背景」** Metal 是苹果的图形与计算 API，但苹果并未向 GPU 驱动作者公开其驱动接口规范，因此为第三方 GPU 编写 Metal 驱动需要大量逆向工作。Hackintosh 社区此前主要围绕 Intel 平台，苹果转向自研 Arm 芯片并逐步放弃 Intel 支持后，这类项目一度被认为难以为继。

**「影响」** 对 Hackintosh 用户而言，这意味着在 Arm 平台上使用 AMD 独立显卡成为可能，但该方案不受苹果支持，且依赖未公开的驱动接口，兼容性和稳定性需要自行验证。

**「社区讨论」** 评论者 steelbrain 指出 Metal 缺少面向 GPU 驱动作者的规范，并建议用其 metal2vulkan 一致性测试套件验证该驱动。另有评论者认为，苹果放弃 Intel 支持后 Hackintosh 并未终结，但成本可能更高；也有人质疑这一方向，认为苹果硬件本身已是最佳选择。

**标签**: `#hackintosh`, `#gpu-drivers`, `#metal`, `#arm`, `#amd-rdna3`

---

<a id="item-tech-news-4"></a>
### [IBM 大型机如何运行并延续至今](https://arstechnica.com/information-technology/2023/07/the-ibm-mainframe-how-it-runs-and-why-it-survives/) ⭐️ 7.0/10

Ars Technica 的一篇技术解析文章介绍了 IBM 大型机的运行方式及其持续使用的原因，内容涵盖 z/OS、逻辑分区（LPAR）、s390x 上的 Linux 以及容错特性。文章发表于 2023 年，其中将 z16 描述为最新机型，但评论者指出该机型已被 z17 取代。

hackernews · abixb · 12月24日 03:58 · [社区讨论](https://news.ycombinator.com/item?id=51032936)

**「背景」** 大型机长期用于银行和金融等对可靠性要求高的场景，其架构通过逻辑分区和专用操作系统支持多工作负载隔离运行。该文章在 2023 年 7 月曾于 Hacker News 引发讨论，本次是同一文章的再次分享。

**「影响」** 对于评估大型机平台的用户，文章中的机型信息已过时，需以 z17 等当前产品为准；同时，评论者提到 s390x 上的 Linux 使用正在增加，并可与 LPAR 结合复用硬件资源。

**「社区讨论」** 有评论者认为文章已略显过时，并分享在大型机上运行 OpenShift 和安装 RHEL 的正面体验，称 LPAR 与 Linux 的组合能复用大量硬件。另有从业者指出，高端 Power 服务器也具备类似大型机的容错能力，例如在时钟、服务处理器或整个 CPU 核心失效时继续运行，但该评论者提醒这并非其专业领域。还有评论者询问大型机是否用于银行金融之外的科研或工程计算，以及可靠性优势是否值得。

**标签**: `#mainframes`, `#IBM`, `#Linux`, `#systems architecture`, `#high availability`

---

<a id="item-tech-news-5"></a>
### [荷兰法院下令 Meta 停止在荷兰销售智能眼镜](https://www.reuters.com/world/dutch-court-orders-meta-halt-sales-smart-glasses-netherlands-2026-12-24/) ⭐️ 7.0/10

荷兰一家法院于 12 月 24 日下令 Meta 立即停止在荷兰销售其智能眼镜，裁定这些内置摄像头的设备对隐私构成威胁。法院认为，消费者日常佩戴 Meta 眼镜会使旁观者不得不自行判断对方戴的是普通眼镜还是 Meta 眼镜，并检查能否看到 LED 指示灯，以确认自己是否正在被拍摄。该命令要求立即执行，但报道未说明禁令的适用范围、期限或 Meta 是否会上诉。

hackernews · jacquesm · 12月24日 11:23 · [社区讨论](https://news.ycombinator.com/item?id=51036098)

**「背景」** Meta 的智能眼镜将摄像头集成在 Ray-Ban 等外观接近普通眼镜的镜框中，并配有用于提示拍摄状态的 LED 指示灯。此前荷兰消费者团体已就此类设备提起诉讼，法院此次裁定正是围绕旁观者难以分辨设备是否在录制这一问题展开。

**「影响」** 对荷兰消费者而言，该命令意味着 Meta 智能眼镜的销售渠道需立即中止，购买和佩戴相关产品的可得性受到影响；对 Meta 而言，这是其可穿戴设备在欧盟市场遭遇的直接销售限制。

**「社区讨论」** 有评论者援引判决理由，认为要求旁观者自行辨认眼镜类型和 LED 指示灯，把判断是否被拍摄的负担转嫁给了公众。另一些评论者质疑，商店监控和口袋里的手机摄像头同样在拍摄，为何只针对 Meta 眼镜；也有人指出，荷兰刑法第 139a–b 条和第 441b 条已禁止秘密拍摄陌生人及录制音频，相关行为本就违法。还有评论者提到，诉讼对象除 Meta 外还包括眼镜制造商 Luxottica，而 Meta 设备所依托的 Ray-Ban 品牌在男性中颇具号召力。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cnbc.com/2026/12/24/dutch-court-meta-halt-sales-smart-glasses-netherlands.html">Dutch court orders Meta to halt sales of smart glasses in ...</a></li>
<li><a href="https://www.reuters.com/world/dutch-court-orders-meta-halt-sales-smart-glasses-netherlands-2026-12-24/">Meta ordered to halt sales of smart glasses in the Netherlands</a></li>
<li><a href="https://wtop.com/world/2026/12/dutch-court-bans-sales-of-meta-glasses-in-the-netherlands-citing-privacy-concerns/">Dutch court bans sales of Meta glasses in the Netherlands ...</a></li>

</ul>
</details>

**标签**: `#privacy`, `#wearables`, `#regulation`, `#Meta`, `#surveillance`

---

## 中文科技与 AI 情报

<a id="item-cn-tech-1"></a>
### [腾讯混元发布 Hy4.1 flash 并开放权重](https://sspai.com/post/121513) ⭐️ 7.0/10

腾讯混元于 12 月 24 日发布并开放 Hy4.1 flash 模型权重。该模型采用 MoE 架构，总参数约 2200 亿（含约 640 亿 Engram 参数），每 Token 激活约 120 亿，原生支持文本与图像输入，上下文窗口最长 100 万 Token。官方称其在办公、前端编程和自动电脑操作上较 Hy4 flash 提升，OSWorld 2.1 任务成功率由 68.1% 升至 74.9%，API 定价维持每百万 Token 输入 0.5 元、输出 2 元、缓存命中 0.02 元。第三方 Arena 数据显示其 Agent Arena Index 为 1106 分、82 款模型中排第 39，但单次任务中位成本由 0.03 美元升至 0.06 美元。

rss · 少数派 · 12月25日 00:49

**「背景」** Hy4.1 flash 是 Hy4 flash 的迭代版本，腾讯称此次扩大了后训练规模，并将 WorkBuddy 的智能体运行框架引入强化学习过程。模型已接入 WorkBuddy、元宝、ima、企业微信智能助理大圆、QQ、Marvis 和腾讯新闻等产品，并通过腾讯云 TokenHub、OpenRouter 提供 API，同时支持 OpenCode、Hermes Agent 等开发工具。

**「实际影响」** 开发者可通过 Hugging Face、ModelScope 和 AtomGit 获取标准版及 INT4 量化版权重，vLLM 和 SGLang 已完成适配，本地部署与自建推理的门槛降低。但按 Arena 数据，单次任务中位成本翻倍，长上下文与智能体场景的实际开销需自行评估。

**标签**: `#腾讯混元`, `#MoE`, `#模型发布`, `#Agent`, `#基准评测`

---
{% endraw %}
