# 一个视频讲透 Harmes agent 面试问题

## 核心内容

一个视频讲透 Harmes agent 面试问题hermes agent已经成为4月底的顶流，很多粉丝催我更新说最近面试常考，不知道怎么回答。
看完本期视频，相信面试官再问你hermes，你就完全不畏惧了。
	
前言：llm行业面试考点变化快的应对策略。
架构：介绍了hermes的架构，其实和openclaw类似。
记忆模块分成静态记忆和动态记忆两部分，讲解agent记忆是如何组成，怎么读取，写入，压缩的，这也是任何agent记忆模块的核心。
	
笔记最后总结了关于hermes agent的7个面试常考问题，大家可以照着回答。

## 图文/视频要点

【视频内容转文字】
# 视频分段详细描述

## 00:00 - 00:30
博主开始介绍今天的主题，提到这是一个2025年的最新面试考点，关于Harmes agent。他提到很多人问openclaw和Harmes agent的区别，以及它们的架构差异。他特别指出，虽然两者都是开源的AI agent框架，但设计理念和实现细节有很大不同。

## 00:30 - 01:00
博主解释了Harmes agent的核心概念，它是一个基于openclaw的二次开发版本，但做了很多改进。他强调Harmes agent在记忆管理（memory）方面做了很多创新，这是面试中经常被问到的点。

## 01:00 - 01:30
博主开始讲解Harmes的整体架构。他提到Harmes的架构设计更加模块化，特别是引入了Gateway层，用于处理外部通信。他对比了openclaw的架构，指出openclaw相对简单，而Harmes更加复杂但也更强大。

## 01:30 - 02:00
博主详细解释了Gateway层的作用，它是一个中间件，负责接收来自Telegram、Discord等平台的请求，并将其转发给agent。他强调了Gateway的灵活性，可以支持多种通信协议。

## 02:00 - 02:30
博主开始讲解记忆层，这是Harmes的核心创新点。他将记忆分为静态记忆（Static memory）和动态记忆（Dynamic memory）。静态记忆包括Bootstrap Files、skill Library等，而动态记忆包括Session Transcript、Retrieval Index等。

## 02:30 - 03:00
博主详细解释了Bootstrap Files的作用，它包含了agent的初始配置和规则。skill Library则是agent可以调用的技能库。他对比了openclaw，指出Harmes在技能管理方面更加系统化。

## 03:00 - 03:30
博主解释了Session Transcript，它记录了agent与用户的对话历史。Retrieval Index则是用于快速检索记忆的索引。他强调了Harmes在记忆检索方面的效率优势。

## 03:30 - 04:00
博主详细解释了Retrieval Index的实现原理，它使用了向量数据库和嵌入模型来实现语义搜索。他提到这是Harmes相比openclaw的一个重大改进，使得agent能够更好地理解上下文。

## 04:00 - 04:30
博主开始讲解动态更新机制，这是Harmes记忆层的另一个核心创新。他提到了Compaction（压缩）机制，用于定期清理和压缩记忆，防止上下文窗口溢出。

## 04:30 - 05:00
博主解释了Reflection（反思）机制，agent会定期回顾自己的对话历史，总结经验教训。Pre-Compaction memory Flush则是Compaction的前置步骤，用于筛选重要的记忆。

## 05:00 - 05:30
博主详细解释了Reflection的具体实现，agent会通过自我对话来修正错误和更新知识。他强调了这一机制对于agent长期学习的重要性。

## 05:30 - 06:00
博主开始讲解Harmes的架构模式，包括集中式和分布式。他提到Harmes支持多种部署方式，可以根据需求选择合适的架构。

## 06:00 - 06:30
博主对比了集中式和分布式架构的优缺点。集中式架构简单易管理，但扩展性差；分布式架构扩展性好，但管理复杂。他建议根据实际场景选择合适的架构。

## 06:30 - 07:00
博主详细解释了Scalability（可扩展性）和Fault Tolerance（容错性）的概念。他提到Harmes在分布式架构下具有更好的可扩展性和容错性。

## 07:00 - 07:30
博主开始总结常见的面试问题，包括Harmes与openclaw的区别、Harmes的架构优势、记忆管理机制等。他建议观众在面试前重点复习这些内容。

## 07:30 - 08:00
博主给出了这两个问题的标准答案。Q1的答案是Harmes在记忆管理、架构灵活性、扩展性等方面优于openclaw。Q2的答案是Harmes的核心优势在于其创新的记忆机制和模块化架构。

## 08:00 - 08:30
博主解释了如何处理上下文窗口限制，主要依靠Compaction和Retrieval机制。他强调了这两个机制对于保持agent长期对话能力的重要性。

## 08:30 - 09:00
博主进行了总结，强调了Harmes是一个功能强大、架构灵活、记忆管理优秀的AI agent框架。他鼓励观众深入学习Harmes的源码，以便更好地理解其设计思想。

## 09:00 - 09:30
博主感谢观众的观看，并预告了下一期视频的内容。他提到下一期将讲解Harmes的实际应用案例。

---

## 视频整体主题和关键信息

**主题**：
本视频详细对比分析了两个开源AI agent框架——openclaw和Harmes agent，重点讲解了Harmes agent的架构设计、记忆管理机制及其在面试中的常见问题。

**关键信息**：
1.  **Harmes vs openclaw**：Harmes是基于openclaw的改进版本，在记忆管理、架构灵活性、扩展性等方面有显著提升。
2.  **记忆层设计**：Harmes的记忆层分为静态记忆（Bootstrap Files, skill Library）和动态记忆（Session Transcript, Retrieval Index），实现了更高效的记忆存储和检索。
3.  **动态更新机制**：引入了Compaction（压缩）和Reflection（反思）机制，用于定期清理和更新记忆，防止上下文窗口溢出，并实现自我学习。
4.  **架构模式**：Harmes支持集中式和分布式两种架构模式，用户可根据需求选择合适的部署方式。
5.  **面试重点**：视频总结了常见的面试问题，如Harmes与openclaw的区别、Harmes的核心优势、如何处理上下文窗口限制等，并提供了标准答案。

该视频适合准备AI agent相关技术面试的开发者，帮助其深入理解Harmes agent的设计思想和技术实现。

【图片内容转文字】
【第1张图片】
**1. 图片文字内容提取**

**顶部标题及正文（黄色色块上方）：**
11 hermes agent
(写于 2026 年 4 月份说) 如果说 2025 年的风向是 Manus，2026 年初是 openclaw，那么 2026 年春末以来最火的 agent 就是 hermes agent——它在 OpenRouter 上已经是 top trending coding agent，仅次于 openclaw。站在时间维度，hermes 已经是必须掌握的第二个 agent 模型：它和 openclaw 属于同一代产品、不同设计哲学。他和openclaw是同一产品：他们的使用形式和架构是类似的。但是openclaw最出圈的一点是他的自我进化能力，就是他看上去能记事，更聪明。招股说明书大家也都知道openclaw最常争的内容是啥：“和openclaw

**左侧目录栏：**
10.4.3.2 消息传递
10.4.3.3 会话标识录制
10.4.3.4 状态的聚合
10.5 安全风险
10.6 面试题回顾
10.7 参考文档
11 hermes agent
11.1 hermes agent是什么
11.2 hermes 系统架构
11.2.1 底层层 - 通路概... (部分被遮挡)
11.2.2 agent 层
11.2.3 执行层 (Think)
11.2.3.1 工具执行 (Ac... (部分被遮挡)
11.2.3.2 记忆 (memory... (部分被遮挡)
11.2.4 架构视图
11.3 hermes 记忆系统 - 解... (部分被遮挡)
11.3.1 记忆：一个上下... (部分被遮挡)
11.3.2 context Window... (部分被遮挡)
11.3.3 工作空间 & 文件
11.3.3.1 Bootstrap Files
11.3.3.2 memory/笔记
11.3.3 skill Library
11.3.4 Session Transcript
11.3.5 Retrieval Index
11.3.6 Honcho User Model
11.3.7 小结：从记忆心理学看 hermes... (部分被遮挡)

**中间黄色大字块：**
一个视频讲透
hermes agent
面试高频考点

**右侧边缘可见文字（被遮挡部分）：**
自动
发、易用
太快
子的有
层面越来
self-
S-

**黄色色块下方正文：**
*   支持 Linux / macOS / WSL2 / Termux（Windows 原生不支持，需要 WSL2）
*   所有数据都存在本地（~/.hermes/），和 openclaw 一样不经过云中转
*   MIT 协议开源，与 openclaw 可通过 ACP 协议互相调用
hermes 是一个带“自动化闭环”的事件驱动 agent 执行引擎——openclaw 做的它都做（多渠道网关、cron、子 agent），但它额外把“经验沉淀成可用 skill 库”和“持续学习用户画像”做成了一个公民。

**底部导航条：**
前言 | 架构 | 静态记忆 | 动态记忆
(右下角水印) 小红书

---