# mcp陨落

> 抓取时间：2026/5/22 18:19:40

---

## 📎 分享链接

https://www.xiaohongshu.com/explore/69ba3dae000000001f001866?xsec_token=ABGxtjCdliK-7tpiCjmhuXRhB5VVZQ5pd4MLbZajAtEwY=&xsec_source=pc_search&source=web_explore_feed

## 🔗 帖子链接

https://www.xiaohongshu.com/explore/69ba3dae000000001f001866

## 🌐 页面地址

https://www.xiaohongshu.com/explore/69ba3dae000000001f001866?xsec_token=ABGxtjCdliK-7tpiCjmhuXRhB5VVZQ5pd4MLbZajAtEwY=&xsec_source=pc_search&source=web_explore_feed

## 📝 正文

mcp陨落mcp因上下文成本高、配置繁琐等问题被巨头抛弃，cli凭借透明性、可组合性和生态优势成为开发者首选。cli通过直接操作本地系统，实现高效交互，成为AI agent工具交互的最优解。猜你想搜cli与mcp的区别03-18

## 📊 互动数据

| 指标 | 数量 |
|------|------|
| ❤️ 点赞 | 1500 |
| ⭐ 收藏 | 1745 |
| 💬 评论 | 193 |

## 🖼️ 图片 (6 张)

![图片 1](https://sns-webpic-qc.xhscdn.com/202605221818/34fdeac354e958cfbb12710764f8ec18/notes_pre_post/1040g3k831tri758h72705opkan365bu3l79aeqg!nd_dft_wlteh_webp_3)

![图片 2](https://sns-webpic-qc.xhscdn.com/202605221818/f06d4a9d0f5e1b9632c8debac07204e4/notes_pre_post/1040g3k831tri758h727g5opkan365bu31q6rlio!nd_dft_wlteh_webp_3)

![图片 3](https://sns-webpic-qc.xhscdn.com/202605221818/510a4d8a2801e1842a49ba6cf79bca06/notes_pre_post/1040g3k831tri758h72805opkan365bu39n3tsv0!nd_dft_wlteh_webp_3)

![图片 4](https://sns-webpic-qc.xhscdn.com/202605221818/c205a04536e504733df70bf5e913a89f/notes_pre_post/1040g3k831tri758h728g5opkan365bu343oi168!nd_dft_wlteh_webp_3)

![图片 5](https://sns-webpic-qc.xhscdn.com/202605221818/d17f4826dc9f78ffd5dc5a497f85e126/notes_pre_post/1040g3k831tri758h72905opkan365bu3l5ehul0!nd_dft_wlteh_webp_3)

![图片 6](https://sns-webpic-qc.xhscdn.com/202605221818/82d4c7b4139913af9a6dcb293ae62704/notes_pre_post/1040g3k831tri758h729g5opkan365bu3klst010!nd_dft_wlteh_webp_3)

## 🤖 媒体内容分析

【图片内容转文字】
【第1张图片】
**1. 图片文字内容提取**

mcp陨落

2024年11月，Anthropic推出mcp协议，喊出“AI世界的USB-C”口号，试图统一llm与外部工具的连接标准，初期引爆AI社区，GitHub上数千个mcp Server应声而出。但仅一年多后，估值180亿美元的Perplexity宣布放弃mcp、拥抱api与cli，开源爆款openclaw更是从诞生起就拒绝支持mcp。从万众追捧到巨头倒戈，mcp的陨落背后，是AI agent工具交互模式的博弈，而历经半个世纪考验的终端cli，正成为行业公认的最优解。

mcp的诞生瞄准了核心痛点：llm向agent进化时，需连接各类外部工具，但不同工具适配标准混乱，开发者重复造轮子成本极高。其核心构想是基于JSON-RPC 2.0打造通用标准，实现“一次适配，全网通用”，这也是它初期走红的关键。

***

**2. 图片视觉内容描述**

*   **整体风格**：这是一张极简主义风格的纯文本图片，设计非常干净，类似于新闻报道、博客文章或社交媒体（如小红书、WeChat公众号）的长图文排版。
*   **布局**：采用垂直布局。顶部是醒目的大标题，下方紧跟着两段正文。文字整体左对齐，段落之间有适当的间距。
*   **配色**：采用了经典的黑白配色方案。背景为纯白色，所有文字均为黑色，对比度高，易于阅读。
*   **字体与排版**：
    *   **标题**：“mcp陨落”四个字使用了非常粗的黑色无衬线字体（类似黑体），字号极大，占据了图片上方约1/5的空间，视觉冲击力强。
    *   **正文**：使用了标准的黑色无衬线中文字体（看起来像思源黑体或微软雅黑），字号适中，行距宽松，阅读体验良好。英文单词（如Anthropic, mcp, USB-C, GitHub, Server, Perplexity, api, cli, openclaw, AI agent, JSON-RPC 2.0）与中文混排自然。
*   **人物/物品**：图片中没有出现任何人物、插画、图标或具体的实物照片，完全由文字构成。
*   **场景**：无具体场景，属于纯粹的信息展示界面。

【第2张图片】
**1. 图片文字内容提取：**

但底层设计的致命缺陷，让这一愿景彻底落空，其中最核心的是线性上下文成本，上下文窗口是llm的稀缺资源，而mcp需将所有工具的名称、参数Schema、示例全部注入上下文，每新增一个工具就会消耗大量token。有开发者反馈，仅加载一个Playwright mcp Server就会占用200K上下文窗口的8%，多工具连接会直接导致推理能力下降、成本飙升。更具讽刺的是，Anthropic自身提出的“Code Execution with mcp”方案，让agent通过写代码而非调用工具交互，直接将token消耗降低98.7%，相当于自我否定了mcp的核心价值。

日常使用中的三大痛点更是加速了mcp的衰落：一是初始化繁琐，配置错误、端口占用等问题频发，开发者大量时间耗费在调试重启上；二是认证疲劳，每个mcp工具需单独授权，认证信息频繁失效；三是权限控制粗糙，仅有“完全信任”和“完全不用”两个选项，存在严重安全隐患。

更尴尬的是，多数mcp Server只是现有api的简单套壳，在REST api外增加JSON-RPC中间

**2. 图片视觉内容描述：**

*   **整体风格与布局**：这是一张纯文本图片，呈现出典型的社交媒体长图切分或文档截图的样式。背景为纯白色，文字为黑色，采用了清晰的无衬线字体（类似黑体），排版整齐，左对齐，段落之间有明显的间距。
*   **视觉元素**：
    *   **人物/物品**：图片中没有任何人物、插画、图标或装饰性物品，完全由文字构成。
    *   **场景**：无具体场景，属于信息展示类的平面图像。
*   **配色**：极简的黑白配色，对比度高，旨在突出文字信息的可读性。
*   **内容暗示**：从文字内容来看，这是一篇关于技术分析的帖子，讨论了“mcp”（Model context protocol）技术的缺陷、成本问题以及使用痛点，语气带有批判性（使用了“致命缺陷”、“彻底落空”、“讽刺”、“衰落”、“尴尬”等词汇）。

【第3张图片】
**1. 图片文字内容提取：**

层，不仅未带来新能力，反而增加了出错风险。
GitHub上“写mcp Server的人远多于用的人”，也印证了其落地价值的缺失。此外，mcp的安全模型存在先天缺陷，易遭遇prompt Injection攻击，而带白名单的cli沙箱，安全性反而更优且可实时审计。

mcp的种种问题已成行业共识，头部玩家的选择印证了cli的优势。Perplexity的转向是重要标志，其CTO在2026年3月宣布全面放弃mcp，改用api+cli组合模式，这是经过实际验证的“止损”决策。

开源爆款openclaw则从根源上否定了mcp，其核心的skill系统与mcp形成鲜明对比：mcp预加载工具定义导致上下文膨胀，仅解决“能连接”问题；而skill系统按需加载，不仅通过cli+api实现操作系统级别的无限扩展，还融入领域知识，教会agent“用好工具”。

2025年，Anthropic、Google、OpenAI三大巨头同步布局cli：Claude Code推出Claude命令、Gemini cli推出开源的gemini命令、OpenAI推出codex cli，三者均不依赖mcp，

**2. 图片视觉内容描述：**

*   **整体风格与布局**：这是一张纯文本的截图，背景为纯白色，文字为黑色。排版整洁，采用标准的左对齐段落格式，行间距适中，非常适合移动端阅读。这看起来像是一篇科技类文章或博客的长截图的一部分。
*   **文字内容**：图片主要包含四段中文文本，讨论了技术领域的趋势，特别是关于“mcp”（Model context protocol）与“cli”（Command Line Interface）的对比。文中提到了多个知名的科技公司和项目，如GitHub、Perplexity、openclaw、Anthropic、Google、OpenAI等。
*   **配色**：极简风格，仅使用了黑白两色（白底黑字），没有任何装饰性图案、插图或彩色高亮。
*   **人物与物品**：图片中没有任何人物形象或具体的实物物品，纯粹是信息的文字展示。

【第4张图片】
以下是针对该图片的详细分析与描述：

### 1. 图片文字内容提取

而是直接执行Shell命令，将操作系统作为天然“工具服务器”，足以见得行业对cli模式的高度认可。

mcp的衰落与cli的崛起，是技术逻辑的必然，其核心优势集中在三点：

一是透明可调试，cli命令的输入输出一目了然，开发者可快速排查问题；而mcp的交互隐藏在JSON-RPC内部，调试链条冗长，效率极低。二是可组合性极强，Unix管道可串联多个cli命令完成复杂任务，无需额外开发中间层；mcp则需开发多个Server，且反复消耗上下文资源。三是借力现有生态，主流llm在man手册、Shell脚本中训练过，天生“会用”常用cli工具；而mcp工具需模型重新学习Schema，易出现理解偏差，且生态从零构建成本极高。

此外，优质cli工具的参数验证、权限提示并不亚于mcp，而“市场选择”才是真正的标准，cli的简单直接，使其成为开发者日常交互的首选。

mcp与cli之争，本质是AI agent架构的范式转移：mcp时代，agent是“调度员”，需通过

---

### 2. 图片视觉内容描述

*   **整体风格与布局**：这是一张纯文本截图，风格极简。背景为纯白色，文字为深黑色，采用了标准的无衬线字体（类似黑体或系统默认字体），排版整洁，段落分明，阅读体验清晰。这种排版常见于备忘录截图、长图生成工具或简洁的文档阅读器。
*   **场景与人物**：图片中没有任何人物、物品或具体的场景描绘，完全由文字构成。
*   **内容结构**：
    *   图片展示的是一段技术文章的中间部分，显然是连续内容的截取。
    *   第一段承接上文，论述cli模式被行业认可。
    *   第二段作为总起，提出“mcp衰落与cli崛起”的观点，并列出三点核心优势。
    *   第三段是长段落，详细阐述了三点优势：透明可调试、可组合性极强（Unix管道）、借力现有生态。
    *   第四段补充论述，提到cli工具的参数验证优势及“市场选择”的重要性。
    *   第五段开头总结了mcp与cli之争的本质是架构范式转移，并在最后一句“需通过”处截断，表明下方还有内容。
*   **配色**：经典的白底黑字，高对比度，没有任何装饰性色彩或图标。

【第5张图片】
**1. 提取的文字内容：**

mcp Server代理交互，能力被Server限制；
cli时代，agent是“操作员”，通过cli直接操作本地操作系统，能力上限与本地系统一致。

这场转移的核心，是解决了“描述与执行”的矛盾：mcp用JSON Schema“描述”工具能力，描述存在损耗，易出现理解偏差；cli让模型直接生成并执行命令，“执行结果”成为最好的反馈，模型可动态调整操作，比静态描述更准确。

openclaw的skill系统则完美适配这一范式，按需加载技能、融入本地领域知识、底层走cli，实现“上层管策略，下层管执行”，摒弃了mcp多余的中间协议层，成为行业最优落地方案。

mcp并未彻底消亡，而是从“通用标准”下沉为“企业集成中间件”：在非技术用户产品、企业IT集成、跨组织交互场景中，其标准化优势仍能发挥作用；但在开发者日常本地工具交互场景中，cli已毫无悬念胜出。

2026年初的GitHub生态印证了这一点：openclaw、OpenCode等cli agent成为爆款，curl、grep等经典cli工具迎来第二春，开发

**2. 图片视觉内容描述：**

*   **整体风格**：这是一张极简风格的纯文本图片，看起来像是手机备忘录、文档阅读器或者社交媒体长图的一部分截图。
*   **配色**：背景为纯白色，文字为深黑色，对比度高，清晰易读。
*   **排版布局**：文字采用左对齐的方式排列，分为五个明显的段落，段落之间有适当的间距。字体为标准的无衬线字体（类似黑体），字号统一，没有明显的大小标题区分（除了首行缩进或段落分隔）。
*   **视觉元素**：图片中没有任何人物、插图、图标或装饰性图案，完全由中文字符、英文单词（如mcp, Server, cli, agent, JSON Schema, openclaw, skill, GitHub, OpenCode, curl, grep）以及标点符号组成。
*   **内容暗示**：从文字内容来看，这是一篇关于技术趋势分析的文章，讨论了mcp（Model context protocol）与cli（命令行界面）在AI agent领域的应用对比，并预测了未来的技术走向。

【第6张图片】
1. **图片中的文字内容：**
者借助AI，能充分发挥本地cli工具的威力，形成
高效的开发工作流。

2. **图片视觉内容描述：**
*   **整体风格**：这是一张极简风格的图片，类似于文档截图、PPT页面或社交媒体（如小红书）中的纯文本卡片。
*   **布局与背景**：背景为纯白色，占据了画面的绝大部分。文字集中在图片的左上角/顶部区域，下方留有大量的空白空间。
*   **文字特征**：文字为黑色，使用的是常见的无衬线字体（类似黑体），清晰易读。
*   **内容含义**：文字内容涉及技术开发领域，提到了“AI”、“本地cli工具”和“开发工作流”，似乎是在讲述如何利用人工智能辅助命令行工具来提升工作效率。开头的“者”字暗示这可能是上一句话（如“开发者”或“使用者”）的后半部分。

## 💬 评论 (16 条)

### 1. **跟着小爱学AI**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31tvb2ljfn2005pjq5f6hoj51on58ng0?imageView2/2/w/120/format/jpg|imageMogr2/strip) 说mcp陨落有点早了，更准确的说法是mcp在本地开发场景确实被cli/skill蚕食了，但在远程服务集成场景下mcp的价值还是不可替代的。你总不能让agent通过cli去调第三方SaaS的api吧，还是得有一层标准化的工具描述协议。我觉得最终格局大概率是：本地工具走cli（快、透明），远程服务走mcp（标准化、可发现），两者共存而不是取代关系。真正的问题是mcp的auth和权限模型太弱了，生产环境用起来心里没底

### 2. **十六**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31rth4ues26505phrl89gu3fkmr2ag70?imageView2/2/w/120/format/jpg|imageMogr2/strip) 说白了，skill这个东西是给有独立运行环境的agent用的，才能把cli优势发挥到极致；mcp也不是一无是处，比如电商平台做一个导购，总不可能每次搜索商品去让模型执行SQL查库或者单独写一个查询商品的cli工具在沙箱里运行吧？这种情况下还是需要使用传统mcp或工具调用

### 3. **Jiggersaw**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31pprab28ju6040qn7k98d5jfgmcuj50?imageView2/2/w/120/format/jpg|imageMogr2/strip) 可以做成rest api让agent call啊

### 4. **vyfe**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/6420349c2c6e32dfc417cd43.jpg?imageView2/2/w/120/format/jpg|imageMogr2/strip) skill比mcp好用太多了，主要是现在模型性能上去了，当初整的这一套为了消除幻觉协议反而成为了掣肘。未来mcp可能还是会逐渐随着模型能力提升进化，因为他确实比skill标准。

### 5. **我去吃饭咯**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/5f5c24e590c6850001941c59.jpg?imageView2/2/w/120/format/jpg|imageMogr2/strip) mcp不可能没用

### 6. **小瑞姐爱Schreiner**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/5efd2f59d097900001c5f2ef.jpg?imageView2/2/w/120/format/jpg|imageMogr2/strip) 作为码农，不应该对某个特定工具和术语产生迷恋。在ai技术发展中，变化是永恒的真理。快速识别、学习、应用，是最强武功。

### 7. **咔嗒库栗**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31s960a83m8005noifop080o37vuaoe8?imageView2/2/w/120/format/jpg|imageMogr2/strip) mcp本质是基于api的统一对接规范，对api进行了一层封装，它不完美，但是它也让过去沉淀的经验和能力可以复用，不必重复造轮子

### 8. **有个小店**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31rjbu52m2a005opkan365bu364chnbo?imageView2/2/w/120/format/jpg|imageMogr2/strip) 业务场景最实用的

### 9. **云游四海**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo313v1elnqhm005pbfkpuma28gteo6f58?imageView2/2/w/120/format/jpg|imageMogr2/strip) 我觉得你简化了mcp，api和cli之间的关系。 他们还没有到互相取代或者对立的地步，是use case不同

### 10. **momo**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31n3d5av25m005na1o7eki5em9au85m0?imageView2/2/w/120/format/jpg|imageMogr2/strip) mcp 已死你这刚从uc那边下班吧

### 11. **啊叶大人**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/61fb50e583a243c463c9d85e.jpg?imageView2/2/w/120/format/jpg|imageMogr2/strip) 你这是刚用上mcp吧 你用过你就知道了 虽然很标准的协议并但是他说的确实也是痛点

### 12. **不多东**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo310t4hj086a605o8j7qpg87a6qmvlbvg?imageView2/2/w/120/format/jpg|imageMogr2/strip) mcp感觉已经变成一个组件了

### 13. **有个小店**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31rjbu52m2a005opkan365bu364chnbo?imageView2/2/w/120/format/jpg|imageMogr2/strip) 就是接口服务

### 14. **小红薯623072B0**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/53ba1722242c3e9344db7b0fc2e1005f.jpg?imageView2/2/w/120/format/jpg|imageMogr2/strip) mcp不是解决skill这样的问题，是解决不能操作软件的问题

### 15. **一个谜**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31pcfbe2d26004a13djmi8ai1vbr9j20?imageView2/2/w/120/format/jpg|imageMogr2/strip) 过年前还准备了组内技术分享 《基于llm mcp 的 nlu 效果测试方案》 拖拖拉拉不愿意弄 节后回来一看龙虾🦞 好嘛 没必要分享了 省事了

### 16. **阿德**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31b99tvs0ng005o657u4gbp1to59tkmg?imageView2/2/w/120/format/jpg|imageMogr2/strip) 龙虾节前就已经很大规模在传播了，一月二十八号左右吧

---

> 由小红书浏览器自动抓取生成
