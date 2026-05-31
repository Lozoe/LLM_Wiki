# 一个视频讲透 Harmes [[agent]] 面试问题

> 抓取时间：2026/5/22 14:09:11

---

## 📎 分享链接

https://www.xiaohongshu.com/explore/69e8cf11000000001b02366d?xsec_[[token]]=ABbAA9mTGxbKjC4YdCIRbx_zRjFRPjhwW0ZfXtSpOp9mU=&xsec_source=pc_search&source=web_search_result_notes

## 🔗 帖子链接

https://www.xiaohongshu.com/explore/69e8cf11000000001b02366d

## 🌐 页面地址

https://www.xiaohongshu.com/explore/69e8cf11000000001b02366d?xsec_[[token]]=ABbAA9mTGxbKjC4YdCIRbx_zRjFRPjhwW0ZfXtSpOp9mU=&xsec_source=pc_search&source=web_search_result_notes

## 📝 正文

一个视频讲透 Harmes [[agent]] 面试问题[[hermes]] [[agent]]已经成为4月底的顶流，很多粉丝催我更新说最近面试常考，不知道怎么回答。
看完本期视频，相信面试官再问你[[hermes]]，你就完全不畏惧了。
	
前言：[[llm]]行业面试考点变化快的应对策略。
架构：介绍了[[hermes]]的架构，其实和[[openclaw]]类似。
记忆模块分成静态记忆和动态记忆两部分，讲解[[agent]]记忆是如何组成，怎么读取，写入，压缩的，这也是任何[[agent]]记忆模块的核心。
	
笔记最后总结了关于[[hermes]] [[agent]]的7个面试常考问题，大家可以照着回答。
	
#[[llm]]应用开发 #[[OpenAI]] #[[llm]] #hermesagent #aiagent #互联网大厂 #[[llm]] #人工智能就业 #[[rag]] #程序员猜你想搜[[agent]]怎么搭建编辑于 04-23 北京

## 📊 互动数据

| 指标 | 数量 |
|------|------|
| ❤️ 点赞 | 225 |
| ⭐ 收藏 | 353 |
| 💬 评论 | 10 |

## 🖼️ 图片 (1 张)

![图片 1](https://sns-webpic-qc.xhscdn.com/202605221406/255fa0269ec3edcc2bbbfd9e54eab2c0/spectrum/1040g0k031v91dvr1is0g5og5rnv41khuchjvtt8!nc_n_webp_mw_1)

## 🎬 视频

[视频链接](https://sns-video-v3.xhscdn.com/stream/79/110/259/01e9e8cf12db65ab010370039db56f8907_259.mp4?sign=602725f26a6b8d422aa17b444a03f4a3&t=6a148fc5)

## 🤖 媒体内容分析

【视频内容转文字】
# 视频分段详细描述

## 00:00 - 00:30
*   **视觉内容**：屏幕显示一个Markdown文档，标题是“11 Harmes [[agent]]”。左侧是目录树，右侧是正文。博主正在滚动页面，光标停留在“11.1 Harmes [[agent]]是什么”部分。页面底部有“前言”、“架构”、“静态记忆”、“动态记忆”的标签。
*   **声音内容**：博主开始介绍今天的主题，提到这是一个2025年的最新面试考点，关于Harmes [[agent]]。他提到很多人问[[openclaw]]和Harmes [[agent]]的区别，以及它们的架构差异。他特别指出，虽然两者都是开源的AI [[agent]]框架，但设计理念和实现细节有很大不同。

## 00:30 - 01:00
*   **视觉内容**：博主继续滚动文档，光标在“11.1 Harmes [[agent]]是什么”部分移动。他高亮了一些关键词，如“[[openclaw]]”、“Harmes”、“[[agent]]”。
*   **声音内容**：博主解释了Harmes [[agent]]的核心概念，它是一个基于[[openclaw]]的二次开发版本，但做了很多改进。他强调Harmes [[agent]]在记忆管理（[[memory]]）方面做了很多创新，这是面试中经常被问到的点。

## 01:00 - 01:30
*   **视觉内容**：博主滚动到“11.2 Harmes 架构”部分。文档中有一个架构图，展示了Message、Heartbeat、Cron等组件。
*   **声音内容**：博主开始讲解Harmes的整体架构。他提到Harmes的架构设计更加模块化，特别是引入了Gateway层，用于处理外部通信。他对比了[[openclaw]]的架构，指出[[openclaw]]相对简单，而Harmes更加复杂但也更强大。

## 01:30 - 02:00
*   **视觉内容**：博主继续讲解架构图，光标在“Gateway”、“[[agent]]”、“[[llm]]”等部分移动。
*   **声音内容**：博主详细解释了Gateway层的作用，它是一个中间件，负责接收来自[[Telegram]]、Discord等平台的请求，并将其转发给[[agent]]。他强调了Gateway的灵活性，可以支持多种通信协议。

## 02:00 - 02:30
*   **视觉内容**：博主滚动到“11.3 Harmes 记忆层”部分。文档中列出了静态记忆和动态记忆的组成部分。
*   **声音内容**：博主开始讲解记忆层，这是Harmes的核心创新点。他将记忆分为静态记忆（Static [[memory]]）和动态记忆（Dynamic [[memory]]）。静态记忆包括Bootstrap Files、[[skill]] Library等，而动态记忆包括Session Transcript、Retrieval Index等。

## 02:30 - 03:00
*   **视觉内容**：博主高亮了“Bootstrap Files”和“[[skill]] Library”。文档中展示了这些文件的目录结构。
*   **声音内容**：博主详细解释了Bootstrap Files的作用，它包含了[[agent]]的初始配置和规则。[[skill]] Library则是[[agent]]可以调用的技能库。他对比了[[openclaw]]，指出Harmes在技能管理方面更加系统化。

## 03:00 - 03:30
*   **视觉内容**：博主滚动到“Session Transcript”和“Retrieval Index”部分。文档中展示了JSON文件的结构。
*   **声音内容**：博主解释了Session Transcript，它记录了[[agent]]与用户的对话历史。Retrieval Index则是用于快速检索记忆的索引。他强调了Harmes在记忆检索方面的效率优势。

## 03:30 - 04:00
*   **视觉内容**：博主继续讲解Retrieval Index，光标在“Vector Store”、“Embedding”等关键词上移动。
*   **声音内容**：博主详细解释了Retrieval Index的实现原理，它使用了向量数据库和嵌入模型来实现语义搜索。他提到这是Harmes相比[[openclaw]]的一个重大改进，使得[[agent]]能够更好地理解上下文。

## 04:00 - 04:30
*   **视觉内容**：博主滚动到“11.4 Harmes 记忆层 - 动态更新机制”部分。文档中列出了Compaction、Reflection等机制。
*   **声音内容**：博主开始讲解动态更新机制，这是Harmes记忆层的另一个核心创新。他提到了Compaction（压缩）机制，用于定期清理和压缩记忆，防止上下文窗口溢出。

## 04:30 - 05:00
*   **视觉内容**：博主高亮了“Reflection”和“Pre-Compaction [[memory]] Flush”。文档中展示了这些机制的流程图。
*   **声音内容**：博主解释了Reflection（反思）机制，[[agent]]会定期回顾自己的对话历史，总结经验教训。Pre-Compaction [[memory]] Flush则是Compaction的前置步骤，用于筛选重要的记忆。

## 05:00 - 05:30
*   **视觉内容**：博主继续讲解Reflection机制，光标在“Self-Correction”、“Knowledge Update”等部分移动。
*   **声音内容**：博主详细解释了Reflection的具体实现，[[agent]]会通过自我对话来修正错误和更新知识。他强调了这一机制对于[[agent]]长期学习的重要性。

## 05:30 - 06:00
*   **视觉内容**：博主滚动到“11.5 Harmes [[agent]] 架构解析”部分。文档中列出了Centralized、Decentralized等架构模式。
*   **声音内容**：博主开始讲解Harmes的架构模式，包括集中式和分布式。他提到Harmes支持多种部署方式，可以根据需求选择合适的架构。

## 06:00 - 06:30
*   **视觉内容**：博主高亮了“Centralized”和“Decentralized”。文档中展示了两种架构的对比表格。
*   **声音内容**：博主对比了集中式和分布式架构的优缺点。集中式架构简单易管理，但扩展性差；分布式架构扩展性好，但管理复杂。他建议根据实际场景选择合适的架构。

## 06:30 - 07:00
*   **视觉内容**：博主继续讲解架构对比，光标在“Scalability”、“Fault Tolerance”等关键词上移动。
*   **声音内容**：博主详细解释了Scalability（可扩展性）和Fault Tolerance（容错性）的概念。他提到Harmes在分布式架构下具有更好的可扩展性和容错性。

## 07:00 - 07:30
*   **视觉内容**：博主滚动到“11.6 常见面试问题”部分。文档中列出了几个常见的面试问题。
*   **声音内容**：博主开始总结常见的面试问题，包括Harmes与[[openclaw]]的区别、Harmes的架构优势、记忆管理机制等。他建议观众在面试前重点复习这些内容。

## 07:30 - 08:00
*   **视觉内容**：博主高亮了“Q1: 对比 Harmes [[agent]] 与 [[openclaw]]”和“Q2: Harmes 的核心优势是什么”。
*   **声音内容**：博主给出了这两个问题的标准答案。Q1的答案是Harmes在记忆管理、架构灵活性、扩展性等方面优于[[openclaw]]。Q2的答案是Harmes的核心优势在于其创新的记忆机制和模块化架构。

## 08:00 - 08:30
*   **视觉内容**：博主继续讲解面试问题，光标在“Q3: 如何处理上下文窗口限制”上移动。
*   **声音内容**：博主解释了如何处理上下文窗口限制，主要依靠Compaction和Retrieval机制。他强调了这两个机制对于保持[[agent]]长期对话能力的重要性。

## 08:30 - 09:00
*   **视觉内容**：博主滚动到“11.7 总结”部分。文档中列出了Harmes的主要特点。
*   **声音内容**：博主进行了总结，强调了Harmes是一个功能强大、架构灵活、记忆管理优秀的AI [[agent]]框架。他鼓励观众深入学习Harmes的源码，以便更好地理解其设计思想。

## 09:00 - 09:30
*   **视觉内容**：博主结束讲解，页面停留在“11.7 总结”部分。
*   **声音内容**：博主感谢观众的观看，并预告了下一期视频的内容。他提到下一期将讲解Harmes的实际应用案例。

---

## 视频整体主题和关键信息

**主题**：
本视频详细对比分析了两个开源AI [[agent]]框架——[[openclaw]]和Harmes [[agent]]，重点讲解了Harmes [[agent]]的架构设计、记忆管理机制及其在面试中的常见问题。

**关键信息**：
1.  **Harmes vs [[openclaw]]**：Harmes是基于[[openclaw]]的改进版本，在记忆管理、架构灵活性、扩展性等方面有显著提升。
2.  **记忆层设计**：Harmes的记忆层分为静态记忆（Bootstrap Files, [[skill]] Library）和动态记忆（Session Transcript, Retrieval Index），实现了更高效的记忆存储和检索。
3.  **动态更新机制**：引入了Compaction（压缩）和Reflection（反思）机制，用于定期清理和更新记忆，防止上下文窗口溢出，并实现自我学习。
4.  **架构模式**：Harmes支持集中式和分布式两种架构模式，用户可根据需求选择合适的部署方式。
5.  **面试重点**：视频总结了常见的面试问题，如Harmes与[[openclaw]]的区别、Harmes的核心优势、如何处理上下文窗口限制等，并提供了标准答案。

该视频适合准备AI [[agent]]相关技术面试的开发者，帮助其深入理解Harmes [[agent]]的设计思想和技术实现。

【图片内容转文字】
【第1张图片】
**1. 图片文字内容提取**

**顶部标题及正文（黄色色块上方）：**
11 [[hermes]] [[agent]]
(写于 2026 年 4 月份说) 如果说 2025 年的风向是 Manus，2026 年初是 [[openclaw]]，那么 2026 年春末以来最火的 [[agent]] 就是 [[hermes]] [[agent]]——它在 OpenRouter 上已经是 top trending coding [[agent]]，仅次于 [[openclaw]]。站在时间维度，[[hermes]] 已经是必须掌握的第二个 [[agent]] 模型：它和 [[openclaw]] 属于同一代产品、不同设计哲学。他和[[openclaw]]是同一产品：他们的使用形式和架构是类似的。但是[[openclaw]]最出圈的一点是他的自我进化能力，就是他看上去能记事，更聪明。招股说明书大家也都知道[[openclaw]]最常争的内容是啥：“和[[openclaw]]

**左侧目录栏：**
10.4.3.2 消息传递
10.4.3.3 会话标识录制
10.4.3.4 状态的聚合
10.5 安全风险
10.6 面试题回顾
10.7 参考文档
11 [[hermes]] [[agent]]
11.1 [[hermes]] [[agent]]是什么
11.2 [[hermes]] 系统架构
11.2.1 底层层 - 通路概... (部分被遮挡)
11.2.2 [[agent]] 层
11.2.3 执行层 (Think)
11.2.3.1 工具执行 (Ac... (部分被遮挡)
11.2.3.2 记忆 ([[memory]]... (部分被遮挡)
11.2.4 架构视图
11.3 [[hermes]] 记忆系统 - 解... (部分被遮挡)
11.3.1 记忆：一个上下... (部分被遮挡)
11.3.2 [[context]] Window... (部分被遮挡)
11.3.3 工作空间 & 文件
11.3.3.1 Bootstrap Files
11.3.3.2 [[memory]]/笔记
11.3.3 [[skill]] Library
11.3.4 Session Transcript
11.3.5 Retrieval Index
11.3.6 Honcho User Model
11.3.7 小结：从记忆心理学看 [[hermes]]... (部分被遮挡)

**中间黄色大字块：**
一个视频讲透
[[hermes]] [[agent]]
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
*   支持 [[Linux]] / [[macOS]] / WSL2 / Termux（[[Windows]] 原生不支持，需要 WSL2）
*   所有数据都存在本地（~/.[[hermes]]/），和 [[openclaw]] 一样不经过云中转
*   MIT 协议开源，与 [[openclaw]] 可通过 ACP 协议互相调用
[[hermes]] 是一个带“自动化闭环”的事件驱动 [[agent]] 执行引擎——[[openclaw]] 做的它都做（多渠道网关、cron、子 [[agent]]），但它额外把“经验沉淀成可用 [[skill]] 库”和“持续学习用户画像”做成了一个公民。

**底部导航条：**
前言 | 架构 | 静态记忆 | 动态记忆
(右下角水印) 小红书

---

**2. 图片视觉内容描述**

*   **整体场景与布局：** 这是一张典型的知识分享类社交媒体（小红书）封面图或首图。背景是一份技术文档或PPT的截图。布局上，左侧是详细的目录导航，占据了约四分之一的宽度；右侧是正文内容。
*   **视觉焦点（黄色色块）：** 图片的视觉中心是一个巨大的、明亮的黄色圆角矩形色块，覆盖在文档的中间位置。色块内用醒目的黑色粗体字写着“一个视频讲透 [[hermes]] [[agent]] 面试高频考点”，这种“大字报”风格旨在第一时间抓住读者的注意力，强调内容的实用性和针对性。
*   **配色风格：**
    *   **背景：** 文档背景为白色，文字主要为黑色和灰色，呈现出一种简洁、专业的技术文档风格。
    *   **强调色：** 黄色（#F4D03F左右）非常抢眼，用于突出核心主题。
    *   **底部：** 底部有一条深灰褐色的横条，上面的文字“前言 | 架构 | 静态记忆 | 动态记忆”为白色，起到了分割和导航的作用。
*   **文字内容细节：**
    *   文档内容涉及 AI [[agent]] 技术，具体提到了 "[[hermes]] [[agent]]" 和 "[[openclaw]]" 的对比。
    *   有趣的是，文档开头标注了“(写于 2026 年 4 月份说)”，这暗示了内容可能具有未来前瞻性，或者是一种基于未来视角的虚构/预测性写作（考虑到当前时间点）。
    *   正文中提到了技术细节，如支持的系统（[[Linux]], [[macOS]], WSL2）、数据存储位置（本地）、开源协议（MIT）以及架构特点（事件驱动、自动化闭环）。
*   **人物与物品：** 图片中没有出现真实的人物或具体的实物物品，纯粹是数字化文档和图形设计的组合。
*   **风格总结：** 图片风格属于“干货分享”类，通过高对比度的颜色和大标题来吸引对 AI 技术、面试准备感兴趣的人群。左侧密集的目录暗示了内容的系统性和深度。

## 💬 评论 (8 条)

### 1. **nora**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31h777tfm3s005nqa7ou0bmc2oumuabo?imageView2/2/w/120/format/jpg|imageMogr2/strip) 老师，有个地方我没太理解。Session 不就是一个对话窗口吗？一个对话窗口里会有多轮对话，也就是多组 query-answer 对，那它为什么还能支持回退呢？而且通常不同 session 的上下文是相互隔离的，删除一个应该不会影响另一个吧？我感觉这个功能和 “回退” 关系不大，更像是用来持久化保存对话，避免程序意外闪退、断开导致上下文丢失，同时还需要定期清理。

### 2. **nora**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31h777tfm3s005nqa7ou0bmc2oumuabo?imageView2/2/w/120/format/jpg|imageMogr2/strip) 看它落盘格式是 JSON，应该只是单纯存储、不做检索，方便用户在同一个对话里继续执行任务？这样管理 session 是为了可以并行执行多个任务吗？还是说，您的意思是可以在一个 session 文件里，从后往前删除对话，删到想要保留的某一轮节点，再让 [[agent]] 从这个位置重新继续执行任务？（纯小白提问，问题可能比较浅显）

### 3. **momo圈**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo30r4omska1i5g5p7dt2k08s430uudbp8?imageView2/2/w/120/format/jpg|imageMogr2/strip) 求文档，礼貌问价

### 4. **太阳的房间**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/be4e54a984a21be925a215a08fb36c8b.jpg?imageView2/2/w/120/format/jpg|imageMogr2/strip) 求文档

### 5. **猪猪心理**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo3115htk186g905p2rluk3om8m0vs7jg0?imageView2/2/w/120/format/jpg|imageMogr2/strip) 求文档

### 6. **红薯🍠🍠🍠🍠**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31evddjsc6e6g5p1bn514ifhv6h2s36o?imageView2/2/w/120/format/jpg|imageMogr2/strip) 求文档

### 7. **Xiao**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/5f453d9a0000000001009427.jpg?imageView2/2/w/120/format/jpg|imageMogr2/strip) 求文档

### 8. **又是学ai的一天**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31jba8ddmj23g5nrqnmf088tg6oki5ng?imageView2/2/w/120/format/jpg|imageMogr2/strip) 求文档

---

> 由小红书浏览器自动抓取生成
