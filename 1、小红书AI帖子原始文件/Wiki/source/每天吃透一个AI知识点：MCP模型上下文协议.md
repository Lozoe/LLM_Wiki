# 每天吃透一个AI知识点：mcp模型上下文协议

## 核心内容

每天吃透一个AI知识点：mcp模型上下文协议你有没有发现，现在的AIllm（比如ChatGPT、Claude）虽然很聪明，但它们都有一个共同的痛点：它们像是一个被锁死在浏览器窗口里的大聪明。
	
🤔 你问它：“帮我查查我昨天写的那个Google文档里关于预算的部分。” 它两手一摊：“对不起，我访问不了你的Google文档。”
🤔 你让它：“帮我分析一下我在本地电脑上存的那个CSV表格。” 它无奈地说：“请你先把文件上传给我。”
🤔 你想让它：“直接去我的数据库里查一下上个月的销售数据。” 它只能摇头：“我连不上你的数据库。”
痛点就在于：llm很强，但你的数据很散。 你的数据分散在Google Drive、Slack、Notion、本地硬盘、公司数据库等各个角落。要让llm用到这些数据，你需要一个个地去开发连接器（Integrations）。这就像是给每一种家电都要配一种专门的插座，很麻烦，且割裂。
为了解决这个问题，Anthropic 站出来了：“我们需要一个标准！我们需要一个AI界的USB接口！”
	
于是，mcp (Model context protocol，模型上下文协议) 诞生了。

## 图文/视频要点

【图片内容转文字】
【第1张图片】
**1. 图片文字内容提取：**

每天吃透一个
AI知识点
mcp
模型上下文协议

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