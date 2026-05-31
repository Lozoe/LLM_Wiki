# 每天吃透一个AI知识点：mcp模型上下文协议

> 抓取时间：2026/5/22 18:15:05

---

## 📎 分享链接

https://www.xiaohongshu.com/explore/69b3ee34000000002102d8b7?xsec_token=ABveQHZv2zb2i8VCd-0f00-ddBWjWKNIlZPou7b6PcLbo=&xsec_source=pc_search&source=web_explore_feed

## 🔗 帖子链接

https://www.xiaohongshu.com/explore/69b3ee34000000002102d8b7

## 🌐 页面地址

https://www.xiaohongshu.com/explore/69b3ee34000000002102d8b7?xsec_token=ABveQHZv2zb2i8VCd-0f00-ddBWjWKNIlZPou7b6PcLbo=&xsec_source=pc_search&source=web_explore_feed

## 📝 正文

每天吃透一个AI知识点：mcp模型上下文协议你有没有发现，现在的AIllm（比如ChatGPT、Claude）虽然很聪明，但它们都有一个共同的痛点：它们像是一个被锁死在浏览器窗口里的大聪明。
	
🤔 你问它：“帮我查查我昨天写的那个Google文档里关于预算的部分。” 它两手一摊：“对不起，我访问不了你的Google文档。”
🤔 你让它：“帮我分析一下我在本地电脑上存的那个CSV表格。” 它无奈地说：“请你先把文件上传给我。”
🤔 你想让它：“直接去我的数据库里查一下上个月的销售数据。” 它只能摇头：“我连不上你的数据库。”
痛点就在于：llm很强，但你的数据很散。 你的数据分散在Google Drive、Slack、Notion、本地硬盘、公司数据库等各个角落。要让llm用到这些数据，你需要一个个地去开发连接器（Integrations）。这就像是给每一种家电都要配一种专门的插座，很麻烦，且割裂。
为了解决这个问题，Anthropic 站出来了：“我们需要一个标准！我们需要一个AI界的USB接口！”
	
于是，mcp (Model context protocol，模型上下文协议) 诞生了。
	
#AI产品经理 #人工智能 #mcp #模型上下文协议 #skill #AI入门 #Claude #openclaw #小龙虾 #mcp猜你想搜chrome-mcp怎么用03-13

## 📊 互动数据

| 指标 | 数量 |
|------|------|
| ❤️ 点赞 | 1705 |
| ⭐ 收藏 | 2072 |
| 💬 评论 | 21 |

## 🖼️ 图片 (12 张)

![图片 1](https://sns-webpic-qc.xhscdn.com/202605221814/3943f965d4f3beece44361017e048ce9/notes_pre_post/1040g3k031tlcvtqone0040o2a7pluopp5c1vd4o!nd_dft_wlteh_webp_3)

![图片 2](https://sns-webpic-qc.xhscdn.com/202605221814/2ea742cd55b9c14c29821505f0a99cfe/notes_pre_post/1040g3k831tlcvv8a720040o2a7pluoppq3to3f8!nd_dft_wlteh_webp_3)

![图片 3](https://sns-webpic-qc.xhscdn.com/202605221814/b98a3a048a1fc4c06dc3fdc2fde73313/notes_pre_post/1040g3k831tlcvv5l780040o2a7pluopptukv208!nd_dft_wlteh_webp_3)

![图片 4](https://sns-webpic-qc.xhscdn.com/202605221814/89cb639a4e3f15f6401f36d476069541/notes_pre_post/1040g3k831tlcvua2nq0040o2a7pluopp2g8a5ug!nd_dft_wlteh_webp_3)

![图片 5](https://sns-webpic-qc.xhscdn.com/202605221814/431973b4228b647eed9d5052bf85390c/notes_pre_post/1040g3k831tlcvv2h720040o2a7pluoppmffaj18!nd_dft_wlteh_webp_3)

![图片 6](https://sns-webpic-qc.xhscdn.com/202605221814/661bdf2f9a153345a57603d95ecfd53d/notes_pre_post/1040g3k831tlcvuvl6u0040o2a7pluopp0c5hnl0!nd_dft_wgth_webp_3)

![图片 7](https://sns-webpic-qc.xhscdn.com/202605221814/16e19e6d5f13521cc835fb2172be463f/notes_pre_post/1040g3k831tlcvuso720040o2a7pluoppv0glmvg!nd_dft_wgth_webp_3)

![图片 8](https://sns-webpic-qc.xhscdn.com/202605221814/fac376087ec8c6f1c2f86b51e5bdf3be/notes_pre_post/1040g3k831tlcvupu780040o2a7pluoppjaf8if8!nd_dft_wlteh_webp_3)

![图片 9](https://sns-webpic-qc.xhscdn.com/202605221814/516b4a70b86f58cd8ea290fdb4ef4f1c/notes_pre_post/1040g3k831tlcvun4mu0040o2a7pluoppu4q3pg8!nd_dft_wlteh_webp_3)

![图片 10](https://sns-webpic-qc.xhscdn.com/202605221814/2fcd2a56052aa66ae2f40fe12a38f63f/notes_pre_post/1040g3k831tlcvukd6u0040o2a7pluopp58t3n88!nd_dft_wlteh_webp_3)

![图片 11](https://sns-webpic-qc.xhscdn.com/202605221814/611dac8c2efd5e8345f88f4c7f9edd2e/notes_pre_post/1040g3k831tlcvui9n20040o2a7pluoppt3n3eqo!nd_dft_wlteh_webp_3)

![图片 12](https://sns-webpic-qc.xhscdn.com/202605221814/15dcccaf64edc0f69c4b8894c6f538f7/notes_pre_post/1040g3k031tlcvuct780040o2a7pluopp73p9jn8!nd_dft_wlteh_webp_3)

## 🤖 媒体内容分析

【图片内容转文字】
【第1张图片】
**1. 图片文字内容提取：**

每天吃透一个
AI知识点
mcp
模型上下文协议

**2. 图片视觉内容描述：**

*   **整体风格与布局**：这是一张极简风格的封面图或标题图，常用于社交媒体（如小红书）的知识分享帖。排版采用垂直居中对齐，视觉焦点集中在中央的文字上。
*   **背景**：背景呈现出一种带有纹理的米白色或浅灰白色，类似于再生纸或旧纸张的质感。上面散布着许多细小的黑色短线条和斑点，模拟了纸张纤维或轻微的磨损痕迹，营造出一种质朴、自然的氛围。
*   **文字设计**：
    *   **顶部标题**：“每天吃透一个”使用黑色的衬线字体（类似宋体），字号适中。
    *   **核心主题**：“AI知识点”紧随其后，其中“AI”两个字母使用了醒目的红色粗体，而“知识点”三个字则是黑色的衬线字体，通过颜色对比突出了AI这一主题。
    *   **重点术语**：“mcp”三个字母使用了非常粗重的黑色无衬线字体（黑体），并且底部垫有一个淡黄色的矩形色块，模仿了荧光笔高亮标记的效果，使其成为视觉的最中心。
    *   **底部解释**：最下方有一行较小的黑色文字“模型上下文协议”，是对上方缩写mcp的中文全称解释，字体较为纤细。
*   **配色**：整体配色简洁，以黑、白（米白）为主，辅以红色（强调AI）和淡黄色（强调mcp），色彩搭配清晰且具有重点。
*   **人物/物品**：图片中没有任何人物或具体的实物物体，完全由文字和背景纹理构成。

【第2张图片】
**1. 图片文字内容提取：**

每天吃透一个AI知识点 —— mcp
(模型上下文协议)

今天修改

你有没有发现，现在的AIllm（比如ChatGPT、Claude）虽然很聪明，但它们都有一个共同的痛点：它们像是一个被锁死在浏览器窗口里的大聪明。

*   🤔 你问它：“帮我查查我昨天写的那个Google文档里关于预算的部分。”它两手一摊：“对不起，我访问不了你的Google文档。”
*   🤔 你让它：“帮我分析一下我在本地电脑上存的那个CSV表格。”它无奈地说：“请你先把文件上传给我。”
*   🤔 你想让它：”直接去我的数据库里查一下上个月的销售数据。”它只能摇头：“我连不上你的数据库。”

痛点就在于：llm很强，但你的数据很散。你的数据分散在Google Drive、Slack、Notion、本地硬盘、公司数据库等各个角落。要让llm用到这些数据，你需要一个个地去开发连接器（Integrations）。这就像是给每一种家电都要配一种专门的插座，很麻烦，且割裂。

为了解决这个问题，Anthropic 站出来了：“我们需要一个标准！我们需要一个AI界的USB接口！”

于是，mcp (Model context protocol，模型上下文协议) 诞生了。

***

**2. 图片视觉内容描述：**

*   **整体风格与布局**：这是一张典型的知识分享类图文笔记（类似小红书或公众号文章截图）。整体设计极简，采用白底黑字，排版清晰，注重阅读体验。
*   **标题部分**：顶部是醒目的大标题“每天吃透一个AI知识点 —— mcp (模型上下文协议)”，字体加粗加大，非常显眼。下方有一行灰色的微小文字“今天修改”，可能是编辑状态的标记。
*   **正文排版**：
    *   正文采用标准的黑色衬线字体（类似宋体），行间距适中。
    *   中间部分使用了列表形式，每个列表项前有一个蓝色的圆点（Bullet point）和一个思考表情符号（🤔，看起来像是一个正在思考或疑惑的人脸）。
    *   列表中的对话内容使用了下划线进行强调，模拟了用户与AI交互的具体场景。
*   **配色与强调**：
    *   主要颜色为黑色（文字）和白色（背景）。
    *   使用了**红色**字体来强调核心痛点和解决方案，例如“llm很强，但你的数据很散”、“连接器”、“mcp”。
    *   使用了**下划线**来标记具体的应用名称（如Google Drive, Slack, Notion）和具体的用户指令，增加了视觉层次感。
*   **视觉元素**：图片中没有真实的人物照片或复杂的插画，主要依靠文字排版、Emoji表情（🤔）以及颜色变化来传递信息。整体给人一种干货满满、条理清晰的感觉。

【第3张图片】
### 1. 图片文字内容提取

**一、啥是mcp?**

mcp是一个开放的标准协议，它规定了AI模型（如Claude）应该如何与外部的数据源和工具（如Google Drive, Slack, 数据库）进行沟通和连接。

**1. 没有mcp的世界：乱成一锅粥**

在mcp出现之前，如果你想开发一个能让Claude访问你的Google Drive的应用，你需要：

*   去读Google Drive的api文档。
*   写一套专门的代码，把Google Drive的数据格式，转换成Claude能看懂的prompt（提示词）。
*   如果明天你想换成让ChatGPT访问Google Drive？对不起，代码得重写，因为ChatGPT的接口不一样。
*   如果你想让Claude访问Slack？对不起，代码得重写，因为Slack的api不一样。

这是一个很费劲的活儿：n个llm，乘以m个数据源，你需要写n*m 种不同的连接代码。

---

### 2. 图片视觉内容描述

**整体风格与布局：**
这是一张典型的科普类信息图或PPT幻灯片截图，设计风格简洁、清晰，旨在通过结构化的排版向读者解释技术概念。背景为纯白色，视觉重心集中在文字内容的层级划分上。

**配色方案：**
*   **背景：** 纯白底色，保持阅读清爽。
*   **标题与正文：** 主要使用深灰色或黑色字体。
*   **强调色：**
    *   **淡黄色框：** 用于突出核心定义，背景为极淡的米黄色/浅橙色。
    *   **红色/橙红色字体：** 在黄色框内，用来强调“mcp是一个开放的标准协议”以及具体的连接对象（如AI模型、外部数据源）。
    *   **蓝色：** 小标题序号“1.”使用了醒目的蓝色，列表前的圆点也是蓝色的。
    *   **黄色：** 左上角有一个亮黄色的灯泡图标。

**具体视觉元素：**
*   **顶部标题：** “一、啥是mcp?”，字体加粗，字号较大，作为页面的主标题。
*   **核心概念框：** 标题下方有一个圆角矩形框，左上角有一个发光的**黄色灯泡图标**，象征着“知识点”或“提示”。框内的文字解释了mcp的定义，通过颜色区分了主语和宾语，便于快速抓取重点。
*   **分点阐述：**
    *   小标题“1. 没有mcp的世界：乱成一锅粥”使用了加粗字体，其中数字“1”为蓝色。
    *   正文段落介绍了背景情况。
    *   下方列出了四个要点，左侧有一条细细的灰色竖线作为视觉引导，每个要点前有一个蓝色实心圆点。
*   **底部总结：** 最后一段文字总结了痛点，使用了数学公式“n*m”来形象说明工作量的巨大。

**人物与物品：**
图片中没有出现真实的人物或具体的实物照片，完全是由排版文字、图标（灯泡）和几何图形（圆角框、线条、圆点）组成的图形化界面。

【第4张图片】
以下是根据图片提取的文字内容和视觉描述：

### 1. 图片文字内容提取

**标题与正文部分：**
2. 有了mcp的世界：一插即用
mcp就像是USB接口。
*   **USB协议规定了：** 不管你是鼠标、键盘、打印机还是U盘，只要你符合USB标准，插到电脑上就能用。
*   **mcp协议规定了：** 不管你是Google Drive、Slack还是本地文件系统，只要你把自己封装成一个 **mcp 服务（mcp Server）**，任何支持mcp的AI客户端（mcp Client，如Claude Desktop App）都能直接连接你、读取你的数据、使用你的功能。
从此，n x m 的灾难，变成了 n + m 的优雅。数据源只需要开发一次 mcp Server，就能被所有支持mcp的AI模型使用。

**图表内部文字：**
*   顶部对话框：10 models x 100 tool = 1,000 connectors to build and maintain.
*   顶部下方文字：Every. Single. One.
*   左侧标签：AI Models
*   左侧列表：Model A, Model B, Model C, Model D, ...
*   中间混乱区域气泡：Which one breaks next?
*   中间下方文字：Custom connector code
*   中间下方标题：The Spaghetti Zone
*   右侧标签：External tool
*   右侧列表：Database, Search api, Email Service, Analytics, ...
*   左下角标签：Before mcp
*   底部说明：Before mcp, every new model-tool pair meant writing a brand new connector from scratch.

**底部标注：**
用 mcp 前

---

### 2. 图片视觉内容描述

**整体布局与风格：**
这是一张典型的科普类知识卡片，采用图文结合的形式。背景为干净的浅米色。整体风格简洁明了，文字部分使用了清晰的无衬线字体，重点内容通过加粗、下划线或红色字体强调。下半部分是一幅手绘风格的示意图，用来形象地解释技术概念。

**视觉元素详情：**

*   **上半部分（文字区）：**
    *   标题“2. 有了mcp的世界：一插即用”使用了醒目的深蓝色。
    *   正文通过类比（USB接口）来解释mcp协议。
    *   第二段文字中，“mcp 服务（mcp Server）”使用了红色字体，且整段关于mcp协议规定的文字下方有细黑线强调，突出了核心概念。

*   **下半部分（示意图区 - "Before mcp"）：**
    *   **左侧（AI Models）：** 排列着四个圆角矩形框，分别标记为 Model A、Model B、Model C、Model D（以及省略号）。这些框使用了淡蓝色背景，图标是大脑或机器人头像，代表不同的AI模型。
    *   **右侧（External tool）：** 排列着四个圆角矩形框，分别标记为 Database（数据库）、Search api（搜索api）、Email Service（邮件服务）、Analytics（分析工具）（以及省略号）。这些框使用了淡紫色背景，配有相应的图标（如圆柱体、放大镜、信封、柱状图）。
    *   **中间（The Spaghetti Zone）：** 这是图表的核心。无数条黑色的曲线像乱麻（意大利面）一样从左侧的模型连接到右侧的工具，形成了一张混乱的网。这象征着在没有统一协议前，每对模型和工具之间都需要单独开发连接器。
    *   **中心人物：** 在混乱的线条中心，有一个简笔画小人，双手摊开，表情困惑/抓狂。他头上的气泡写着 "Which one breaks next?"（下一个坏的是哪个？），表达了维护这些复杂连接的痛苦。
    *   **其他细节：**
        *   顶部有一个小人指着文字 "10 models x 100 tool = 1,000 connectors..."，强调工作量的巨大。
        *   下方有一个剪刀图标和文字 "Custom connector code"，暗示这些连接是定制编写的代码。
        *   左下角有一个黑色的印章风格贴纸，写着 "Before mcp"，表明这是mcp出现之前的混乱状态。

**配色：**
主要使用了黑色（文字、线条）、深蓝色（标题、左侧模型框）、淡紫色（右侧工具框）、红色（强调文字）以及浅米色（背景）。这种配色方案既专业又具有视觉层次感。

【第5张图片】
**1. 图片文字内容提取**

**顶部插图区域：**
*   顶部气泡：Write the integration once. Use it everywhere.
*   左侧标题：AI agent / Clients
*   左侧大括号旁文字：mcp Clients (any agent that speaks mcp)
*   左侧方框内文字：
    *   Claude
    *   ChatGPT
    *   Cursor
    *   Any agent
*   中间连接箭头文字：client requests
*   中间核心方框内容：
    *   mcp
    *   Structured JSON messages
    *   Well-defined interface
*   右侧连接箭头文字：server responses
*   右侧标题：tool Servers
*   右侧方框内文字：
    *   GitHub mcp Server
    *   Database mcp Server
    *   Search mcp Server
    *   Any tool
*   右侧大括号旁文字：mcp Servers (built once, works everywhere)
*   左下角手写大字：With mcp
*   底部手写说明：mcp gave every agent and every tool a shared language. One server, any client. That's it.
*   右下角小人举牌文字：Built once,

**中间分隔文字：**
*   用 mcp 后

**底部正文区域：**
*   标题：二、mcp的构成 —— Client、Server、Host
*   正文：要理解mcp是怎么工作的，我们需要拆解它的三个主要角色。这有点像我们在餐厅点菜的过程。
*   小标题：1. mcp Host（宿主）：那个"点菜的APP"
*   正文：mcp Host是发起连接的程序。目前最典型的Host就是 Claude Desktop App（Claude的桌面客户端），或者像Cursor这样的IDE。
*   列表项：• 角色：它是用户直接交互的界面。它负责管理各种连接，把用户的需求转发给llm，并把llm生成的指令转发给mcp Server。

---

**2. 图片视觉内容描述**

**整体布局与风格：**
这张图片是一张典型的社交媒体（如小红书）知识分享长图，分为上下两个主要部分。
*   **上半部分**是一张手绘风格的架构图（Scribble style），背景为米黄色，线条轻松随意，使用了圆角矩形和简单的图标，旨在用通俗易懂的方式解释技术概念。
*   **下半部分**是标准的白底黑字文本说明，排版清晰，用于详细解释上半部分图表中的概念。

**上半部分（架构图）细节：**
*   **配色：** 主要使用了淡绿色、淡蓝色和淡紫色来区分不同的模块。
    *   **左侧（Clients）：** 列出了“Claude”、“ChatGPT”、“Cursor”以及“Any agent”。这些被归类为“mcp Clients”。
    *   **中间（mcp核心）：** 一个醒目的浅绿色方框，标题为“mcp”，旁边画着插头和扳手的图标。方框内列出了“Structured JSON messages”和“Well-defined interface”，并打上了勾，强调其标准化特性。
    *   **右侧（Servers）：** 列出了“GitHub mcp Server”（绿色框）、“Database mcp Server”（紫色框）、“Search mcp Server”（紫色框）以及“Any tool”。这些被归类为“tool Servers”。
*   **流向：** 箭头从左指向右，标注了“client requests”（客户端请求）和“server responses”（服务器响应），展示了数据交互的过程。
*   **人物插画：**
    *   中间下方有一个简笔画小人，手里拿着类似书本或文件的物品，正走向右侧。
    *   右下角有一个开心的简笔画小人，双手举起一个牌子，牌子上写着“Built once,”。
*   **强调文字：** 左下角有一个被绿色笔触圈出的手写体“With mcp”。底部有一行手写体英文总结：“mcp gave every agent and every tool a shared language. One server, any client. That's it.”（mcp赋予了每个agent和每个工具一种共享语言。一个服务器，任何客户端。就是这样。）

**下半部分（正文）细节：**
*   **标题：** 使用了加粗的大号字体“二、mcp的构成 —— Client、Server、Host”。
*   **正文：** 使用了类比法，将mcp的工作原理比作“在餐厅点菜的过程”。
*   **小标题：** “1. mcp Host（宿主）：那个"点菜的APP"”，使用了蓝色数字编号。
*   **高亮：** 文中提到了“Claude Desktop App”和“Cursor”，并带有蓝色下划线，暗示可能是超链接。
*   **强调色：** 最后的“角色”描述部分，文字变成了红色，重点解释了Host作为用户交互界面和转发指令的功能。

【第6张图片】
**1. 图片文字内容提取：**

*   大白话：它就像是你手机上的外卖APP。你在这个APP里操作，APP负责去联系各个商家。
2. mcp Client（客户端）：APP里的调度员
    Client通常是嵌在Host内部的一个模块。它负责与mcp Server建立通过，维持连接（通常是一对一的连接）。
*   角色：它维持与Server的对话通道，把“我们要查数据”的请求发过去，把Server发回来的“这是数据”的响应接回来。
3. mcp Server（服务器）：具体的商家
    这是最关键的部分。每一个想要被AI访问的数据源，都需要把自己封装成一个mcp Server。
*   角色：它守着自己的那一亩三分地儿（比如本地文件夹、Google Drive）。
*   能力：它通过mcp协议，向外暴露三种核心能力（这被称为mcp的三大支柱，我们后面细说）：
    a. 资源（Resources）：我有什么数据？
    b. 提示（prompt）：你应该怎么问我？
    c. 工具（tool）：我能帮你干什么活？

**2. 图片视觉内容描述：**

*   **整体风格与布局：** 这是一张典型的文字信息图或幻灯片截图，背景为纯白色。排版清晰、整洁，采用了层级分明的列表结构，旨在科普技术知识。
*   **文字与排版：**
    *   主要文字为黑色无衬线字体（类似微软雅黑）。
    *   使用了项目符号（实心圆点）和数字编号（2.、3.）来组织内容，层级分明。
    *   **颜色强调：**
        *   数字编号“2.”和“3.”使用了深蓝色。
        *   在“2. mcp Client”段落中，有一句文字“它负责与mcp Server建立通过，维持连接”被特意标记为**红色**，以示强调（注：原文中“建立通过”疑似“建立通道”的笔误）。
        *   在底部的子列表（a, b, c）中，字母编号使用了深蓝色。
*   **内容结构：** 图片内容主要分为两部分，分别介绍了“mcp Client（客户端）”和“mcp Server（服务器）”。每一部分都通过“大白话/类比”、“角色”和“能力/定义”来进行详细解释。使用了外卖APP、调度员、商家等通俗易懂的比喻来解释抽象的技术概念。

【第7张图片】
**1. 图片文字内容提取：**

*   **大白话：**
    *   一个“Google Drive mcp Server”会告诉Client：“我有读取文档的能力（资源），你可以让我搜文件（工具）。”
    *   一个“本地文件 mcp Server”会告诉Client：“我有访问你D盘的能力，你可以让我读取txt文件。”
    **整个流程是这样的：**
    1.  你在Claude桌面版（Host）里说：“帮我分析D盘那个report.txt。”
    2.  Claude桌面版里的mcp Client，找到了正在运行的“本地文件 mcp Server”。
    3.  Client通过mcp协议发指令：“好嘞，我要读report.txt。”
    4.  Server去D盘读到了内容，通过mcp协议传回给Client。
    5.  Client把内容喂给Claudellm。
    6.  Claude分析完，把结果展示给你。
    全程你不需要写一行代码，也不需要上传文件，一切都在本地或安全的链接中自动完成。

**2. 图片视觉内容描述：**

这是一张以纯文本信息为主的截图，看起来像是某个技术教程、笔记软件（如Notion、Obsidian）或者演示文稿的一页。

*   **布局与排版：** 图片采用典型的层级列表结构。最上方是一个主标题“大白话：”，下面跟随两个带有子层级的解释项。接着是一个小标题“整个流程是这样的：”，下方是按顺序排列的1到6的步骤说明。最后是一段总结性的文字。整体左对齐，层级分明，逻辑清晰。
*   **配色方案：**
    *   **背景：** 纯白色背景，显得干净简洁。
    *   **主要文字：** 大部分正文文字为深黑色或深灰色。
    *   **强调色：**
        *   列表符号：主标题前有一个深蓝色的实心圆点；子项前是橙色的空心圆点。
        *   关键词：文中出现的“Google Drive mcp Server”和“本地文件 mcp Server”使用了橙红色字体，起到强调作用。
        *   编号：步骤1-6的数字使用了蓝色。
    *   **下划线：** 在两个子项的解释中，引号内的核心功能描述部分（如“我有读取文档的能力...”）带有黑色的下划线，用于重点标注。
*   **风格：** 风格非常极简、务实，属于典型的知识分享类图片，旨在通过通俗易懂的语言（“大白话”）和清晰的步骤来解释复杂的技术概念（mcp协议）。没有装饰性图案或人物插图。

【第8张图片】
**1. 图片文字内容提取**

三、mcp Server 的三大能力 ——
Resources、prompt、tool

mcp协议之所以强大，是因为它不仅仅是传数据，它还定义了AI与世界交互的三种标准模式。这就像是它规定了三种握手姿势。

1. Resources（资源）：像读文件一样读世界
这是最基础的模式。它把所有的数据，都抽象成了"文件"。

*   定义：Server向Client暴露一系列可被读取的数据块。
*   抽象：
    *   你的数据库记录，可以被抽象成一个Resource。
    *   你的api返回的JSON，可以被抽象成一个Resource。
    *   你的系统日志，可以被抽象成一个Resource。
*   好处：对于llm来说，它不需要知道这是个SQL数据库还是api，它只需要知道这里有个东西可以读，就像读一个文本文件一样简单。
*   实时性：Resources支持订阅机制（Subscribe）。这意味着，如果数据库里的数据变了，Server可以主动推给Client，让AI实时知道数据更新了。

2. prompt（提示）：把专家经验固化下来
这是为了解决提示词工程（prompt Engineering）太难的问题。

*   痛点：要让AI用好一个复杂的工具（比如代码分析工具），用户通常需要写很长、很专业的提示词。普通用户根本写不出来。

---

**2. 图片视觉内容描述**

*   **整体风格与布局**：这是一张纯文本的信息图表或文档截图，背景为纯白色。排版清晰整洁，采用了典型的层级结构，通过标题、正文、列表和缩进来组织信息，具有很强的教育和技术文档风格。
*   **配色**：
    *   **文字颜色**：主要文字为黑色。为了强调重点，部分关键术语和句子使用了**蓝色**（如“定义了AI与世界交互的三种标准模式”、“数据库记录”、“api返回的JSON”、“系统日志”）和**红色**（如“Server向Client暴露一系列可被读取的数据块”、“它只需要知道这里有个东西可以读”、“订阅机制（Subscribe）”、“提示词工程（prompt Engineering）”）。
    *   **标点符号**：列表前的圆点使用了深蓝色。
*   **视觉元素**：
    *   图片中没有人物、实物或复杂的场景背景。
    *   主要视觉元素是文字排版。使用了加粗字体来突出大标题（“三、mcp Server 的三大能力...”）和小标题（“1. Resources...”、“2. prompt...”）。
    *   使用了层级列表符号（实心圆点和大圆点套小圆圈）来展示从属关系。
*   **内容概括**：图片主要介绍了mcp Server的三大能力中的前两项：Resources（资源）和prompt（提示）。详细解释了Resources的定义、抽象方式（数据库、api、日志）、好处（像读文件一样简单）以及实时性（订阅机制）；简要介绍了prompt是为了解决提示词工程太难的问题，并指出了用户写专业提示词的痛点。

【第9张图片】
### 1. 图片文字内容提取

*   **mcp的解法：** Server的开发者（最懂这个工具的人），可以把最佳的提示词模板（prompt Template）直接写在Server里，通过mcp暴露给用户。
*   **具象过程：**
    *   一个“代码分析 mcp Server”可以提供一个叫 `analyze-bug` 的 prompt。
    *   用户在Claude里不需要写“请你作为一个资深程序员，检查这段代码......”，只需要选择 `analyze-bug` 这个指令。
    *   Claude就会自动加载Server里预设好的那段完美的提示词，用户只需要填入代码片段即可。
*   **意义：** 这让专家经验可以像软件功能一样被分发和复用。

**3. tool（工具）：让 AI 有手有脚**
它让AI从只能看变成了可以动。

*   **定义：** Server暴露一些可执行的函数，并告诉AI这些函数是干嘛的、需要什么参数。
*   **流程：**
    *   a. AI（llm）分析用户的意图，发现需要干活。
    *   b. AI查看当前连接的mcp Server里有哪些tool。
    *   c. AI决定调用某个tool，并生成需要的参数（比如 `search_files(query="budget")` ）。
    *   d. Client把这个调用请求发给Server。

---

### 2. 图片视觉内容描述

*   **整体风格与布局**：这是一张典型的知识分享类幻灯片或笔记截图，采用了极简主义的设计风格。背景为纯白色，文字排版清晰，利用层级缩进和列表符号（实心圆点、空心圆点、字母序号）来构建逻辑结构，阅读体验流畅。
*   **配色方案**：
    *   **文字颜色**：主要文本为深灰色或黑色。
    *   **强调色**：第一部分的重点内容（如“Server的开发者...”、“提示词模板”、“直接写在Server里”、“通过mcp暴露给用户”）使用了醒目的**橙红色**字体进行强调。
    *   **代码/指令高亮**：特定的指令名称（如 `analyze-bug`）和代码示例（如 `search_files(query="budget")`）使用了**浅绿色**背景框和等宽字体，模仿代码编辑器的样式，突出了技术属性。
*   **视觉元素**：
    *   图片中没有人物、插画或复杂的装饰图案。
    *   主要依靠排版符号（蓝色圆点、字母）来引导视线。
    *   数字“3.”使用了蓝色，表明这是系列内容中的第三点。
*   **场景/用途**：这看起来像是一个技术教程、PPT演示文稿的一页，或者是知识付费课程（如小红书帖子提到的“每天吃透一个AI知识点”）的配图，旨在解释mcp（Model context protocol）协议中的“prompt”和“tool”概念。

【第10张图片】
### 1. 图片文字内容提取

e. Server执行真正的代码（比如去调Google api，或者去执行一个Python脚本）。
f. Server把执行结果（比如"找到了3个文件......"）返还给AI。
g. AI根据结果生成最终回答。
• 安全性：mcp协议在设计时非常注重安全。tool的执行通常需要Human-in-the-loop（用户确认），防止AI自作主张删了你的文件。

四、为什么 mcp 是 AI 时代的 HTTP？
你可能会问：“这不就是api吗？或者OpenAI的plugin吗？有什么了不起？”
但其实，mcp的野心和格局，远不止于此。
1. 去中心化与本地优先 (Local-First)
• OpenAI的plugin，通常要求你把数据传到云端，或者服务必须部署在公网上。
• mcp天生支持本地运行。你可以把一个mcp Server跑在你自己的笔记本上，通过标准输入输出（stdin/stdout）和Claude桌面版通信。
• 这意味着：你的隐私数据（如本地代码库、私人日记）永远不出你的电脑，就能被AI处理。这对于企业应用和隐私敏感用户来说，是杀手级的优势。

---

### 2. 图片视觉内容描述

这是一张纯文本的知识分享类截图，看起来像是WeChat公众号文章、技术博客或类似平台的长图截取部分。

*   **布局与排版**：
    *   图片分为上下两个主要部分，中间由一条细灰色的水平分割线隔开。
    *   上半部分是前文列表的延续，包含标号为 e、f、g 的三个条目，以及一个关于“安全性”的加粗段落。
    *   下半部分是一个新的大章节，标题为“四、为什么 mcp 是 AI 时代的 HTTP？”，字号较大且加粗。
    *   紧接着是两段引言式的正文。
    *   随后是一个带编号的小标题“1. 去中心化与本地优先 (Local-First)”，这一行被浅蓝色的背景色块高亮显示。
    *   最后是三个以圆点（•）开头的列表项，详细解释该小标题的内容。

*   **配色与风格**：
    *   **背景**：纯白色背景，非常干净。
    *   **文字颜色**：主体文字为黑色或深灰色。
    *   **强调色**：
        *   列表标号（e, f, g, 1）以及圆点符号使用了蓝色。
        *   关键术语 "Human-in-the-loop" 使用了红褐色字体以示警告或强调。
        *   小标题 "1. 去中心化与本地优先 (Local-First)" 使用了浅蓝色背景高亮，使其在视觉上非常突出。
    *   **字体**：使用了清晰的无衬线字体（类似黑体），符合现代科技类文章的阅读习惯。

*   **视觉元素**：
    *   图片中没有任何人物、插画或复杂的图形元素，完全是以文字排版为主的信息图表。
    *   整体风格专业、严谨，旨在清晰传达技术概念。

【第11张图片】
### 1. 图片文字内容提取

**2. 统一的标准，打破生态壁垒**
*   在此之前，LangChain有自己的工具标准，AutoGPT有自己的，OpenAI有自己的。开发者疲于奔命。
*   Anthropic推出mcp，并将其开源，意在建立一个中立的、跨平台的标准。如果这个生态做起来，以后你写一个mcp Server，就能同时服务于Claude、ChatGPT、Llama等所有模型。

**3. 上下文的流动**
*   mcp的全称是Model context protocol。它强调的是上下文（context）的注入。
*   通过mcp，你的IDE（如Cursor）可以把当前打开的文件、光标的位置、报错的日志，全部打包成context，喂给AI。AI不再是一个瞎子，它能精准地感知到你当前的工作现场。

---

**五、实战——如何拥有一个mcp系统？**
对于普通用户和开发者，现在怎么玩mcp？

**对于普通用户：**
1.  下载Claude Desktop App（目前仅支持macOS和Windows）。
2.  你需要安装一些mcp Servers。
    *   Anthropic官方提供了一些示例Servers（如Google Drive, Postgres, Filesystem）。

---

### 2. 图片视觉内容描述

这是一张典型的**知识科普类信息图**，设计风格极简、清晰，主要用于在社交媒体（如小红书）上高效传递技术知识点。

*   **布局与结构**：
    *   图片采用垂直的长图布局，内容分为上下两个主要板块，中间有一条细微的灰色分割线。
    *   上半部分延续了之前的列表编号（2和3），下半部分开启了一个新的大章节（五）。
    *   整体排版类似于演示文稿（PPT）或技术文档的截图，逻辑性强。

*   **配色方案**：
    *   **背景**：纯白色背景，保证了文字的高对比度和易读性。
    *   **文字颜色**：主要正文为深黑色/深灰色。
    *   **强调色**：
        *   **蓝色**：用于列表编号（如“2.”、“3.”、“1.”、“2.”）以及部分标题的背景高亮（如“统一的标准，打破生态壁垒”和“上下文的流动”使用了浅蓝色背景条）。
        *   **红色**：用于特别强调的关键词，如“上下文（context）的注入”。

*   **字体与排版**：
    *   使用无衬线字体（类似黑体），显得现代、干练。
    *   **层级分明**：
        *   最大的字号用于大标题“五、实战——如何拥有一个mcp系统？”，并且使用了加粗。
        *   次级标题（如“对于普通用户：”）也进行了加粗处理。
        *   正文部分使用了项目符号（圆点）来引导阅读，段落清晰。

*   **视觉元素**：
    *   图片中**没有任何人物、插画或复杂的装饰性图标**。
    *   完全依靠文字的大小、粗细、颜色和背景色块来构建视觉 hierarchy（层级），引导读者视线从上到下阅读。
    *   这是一种典型的“干货”分享风格，旨在让用户在最短时间内获取高密度的信息。

【第12张图片】
**1. 提取图片中的所有文字内容：**

这通常需要一点点命令行的操作（比如配置一个配置文件
Claude_desktop_config.json）。
3. 配置好后，重启Claude App，你就会发现那个回形针图标下，多出了很多能力。你可以直接问它：“查看我电脑里关于旅行的笔记”。
对于开发者：
1. Anthropic提供了TypeScript SDK和Python SDK。
2. 你可以很容易地把你的内部工具封装成一个mcp Server。
    比如，你们公司有一个内部的员工查询系统。你写几十行Python代码，用mcp SDK包装一下，它就变成了一个Server。
    然后，全公司的同事用Claude时，都能直接查员工信息了。
3. 你还可以利用Smithery这样的平台，它像是一个“mcp Server的应用商店”，你可以从中发现和安装各种现成的Server。

**2. 图片视觉内容描述：**

*   **整体风格与布局**：这是一张纯文本内容的截图，看起来像是技术博客、教程文档或社交媒体长文的一部分。背景为纯白色，排版整洁清晰，采用了典型的Markdown或富文本编辑器的列表样式。
*   **文字与排版**：
    *   文本主要采用左对齐方式，分为几个层级。
    *   使用了有序列表（数字1、2、3）和无序列表（圆点）来组织内容，层次分明。
    *   标题“对于开发者：”使用了加粗字体，作为段落的分割。
*   **配色与强调**：
    *   主要文字为黑色或深灰色。
    *   列表编号（1. 2. 3.）使用了淡蓝色。
    *   代码片段 `Claude_desktop_config.json` 被包裹在一个浅绿色的圆角矩形背景框中，以示区分。
    *   关键术语 `TypeScript SDK` 和 `Python SDK` 使用了红棕色字体进行高亮强调。
    *   句子 “查看我电脑里关于旅行的笔记” 下方带有下划线，可能表示这是一个可点击的链接或者是重点引用的内容。
*   **内容主题**：图片内容主要是在讲解关于mcp（Model context protocol）的配置步骤以及针对开发者的使用指南，涉及Claude App、Anthropic SDK、Python代码封装以及Smithery平台等技术与工具。
*   **人物与物品**：图片中没有任何人物、实物或具象的场景插画，完全由文字信息构成。

## 💬 评论 (13 条)

### 1. **AI产品赵哥**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31kv6rc1v2o0040o2a7pluopp0gutc2o?imageView2/2/w/120/format/jpg|imageMogr2/strip) 图文版mcp讲解：AI科普：到底什么是mcp（...

### 2. **沉思岛屿**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31vpjflh7jq005pe8eg3iv0njfdkv398?imageView2/2/w/120/format/jpg|imageMogr2/strip) 关注啦

### 3. **AI产品赵哥**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31kv6rc1v2o0040o2a7pluopp0gutc2o?imageView2/2/w/120/format/jpg|imageMogr2/strip) 可以出几期哲学思辨的吗

### 4. **Amazing**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31c5hbrlr10005pnapsdne2hc76b6r30?imageView2/2/w/120/format/jpg|imageMogr2/strip) 哈哈，讲的很清楚

### 5. **谁从饼干罐拿走了🍪**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31sbppvip5m005niibbc089brj7gs23o?imageView2/2/w/120/format/jpg|imageMogr2/strip) 讲得真不错

### 6. **Ryan**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31vsdkkpniq6g5qc99br8c9jqamn17ao?imageView2/2/w/120/format/jpg|imageMogr2/strip) 讲的好详细

### 7. **地龙国宝宝**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31op2v6856g605p7jbr714m8c2mvc5to?imageView2/2/w/120/format/jpg|imageMogr2/strip) mcp是api的一种吗

### 8. **AI产品赵哥**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31kv6rc1v2o0040o2a7pluopp0gutc2o?imageView2/2/w/120/format/jpg|imageMogr2/strip) 不是，mcp是一种协议，类似于网络协议https

### 9. **小蝉**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31ug59l692g005ngse6q082ai6dtoj68?imageView2/2/w/120/format/jpg|imageMogr2/strip) mcp 协议讲得很清楚！终于理解了，感谢～

### 10. **AI产品赵哥**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31kv6rc1v2o0040o2a7pluopp0gutc2o?imageView2/2/w/120/format/jpg|imageMogr2/strip) 作者04-07北京赞回复

### 11. **吃饱就睡**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31glmt78ujo705osl8ospgrkgnj45nso?imageView2/2/w/120/format/jpg|imageMogr2/strip) 讲的很棒！

### 12. **千万上下文**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31um9nnuajm005nbv4o7g86u8es8j6a0?imageView2/2/w/120/format/jpg|imageMogr2/strip) mcp都要过时啦

### 13. **C.....**

![头像](https://sns-avatar-qc.xhscdn.com/avatar/1040g2jo31eauth53gu004a7275c8772i2v0el8g?imageView2/2/w/120/format/jpg|imageMogr2/strip) 所以tool一般指的是mcp server的能力吗？比如说读取文件的server

---

> 由小红书浏览器自动抓取生成
