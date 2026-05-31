# 逼自己学完这43页mcp你的agent就很牛了！

## 核心内容

逼自己学完这43页mcp你的agent就很牛了！下午好，新做了一个实践！
.
🚀主要是为了从零到一搞清楚基于mcp开发agent应用全流程，🚦方便为研究新的落地场景，做新的AI产品做准备。
.
🔜实践实现的是现在最常见的agent知识库系统，支持检索问答，上手不难，实际验证了一下效果也是很不错的👍🏻
.
完整整理了实现步骤，⏯️按照流程操作可1v1复刻，希望可以帮到大家～

## 图文/视频要点

【图片内容转文字】
【第1张图片】
### 1. 图片文字内容提取

**顶部栏：**
*   飞书云文档
*   ... > mcp 实践：基于 mcp 架构实现知识库答疑系统
*   最近修改：8月1日 18:16
*   分享

**左侧侧边栏（目录）：**
*   一站式AI产品经理入门指南
*   互联网公开
*   [搜索图标] 搜索
*   目录
*   一站式AI产品经理入门指南
*   快速导航
*   智谱 AI技术文档
*   人工智能基础
*   产品基础知识
*   AI产品经理技术进阶
*   AIGC项目案例拆解
    *   mcp 实践案例
        *   Model context protocol
        *   mcp Server的五种主流...
        *   mcp 协议亲和性的技术...
        *   Figma
        *   12306-mcp车票查询工具
        *   支付宝mcp
        *   高德地图 mcp
        *   智谱联网搜索
        *   WeChat读书
        *   mcp是llm的 USB x...
        *   扒下mcp的外衣 -- 揭秘...
        *   AbletonMCP：实现Clau...
        *   10分钟搞定高德地图MC...
        *   开发 Flomo mcp，高效...
        *   AI + 高德mcp：10分钟...
        *   教程：白嫖付费mcp做...
        *   n8n+mcp 让你的 AI 效...
        *   mcp 实践：基于 mcp ... (当前选中项)
        *   华为云AI原生应用运行...
        *   终极 mcp 手册：从基...
        *   小红书自动发布助手！...
        *   本地数据助手！用mcp+...
        *   mcp应用案例1：百度...
        *   MCPYahoo Finance股票...
        *   mcp Flomo笔记助手
        *   AbletonMCP - Ableton L...

**右侧正文内容：**
*   **标题：** mcp 实践：基于 mcp 架构实现知识库答疑系统
*   **作者信息：** Jack | 8月1日修改
*   **1. 前言**
    *   AI 应用的形态不断演进，从早期的 Chat 到 rag，再到现在的 agent。参考 Web 2.0 和移动互联网时代的技术发展，当某种新形态的应用开发需求爆发式增长，会催生新的开发框架和新的标准的建立，AI 应用正在经历这个过程。
    *   目前开发框架还处于百花齐放的状态，Python 是否会成为主流开发语言，哪个开发框架会成为主流，这些都还未知，有待观望。但是近期比较火热的 mcp (Model context protocol) 看起来已成事实标准，特别是近期 OpenAI 也官宣了对 mcp 的支持。
    *   关于 mcp 的介绍不在本文赘述，本着学习的目的，动手做了一个实践，主要为了体验如何基于 mcp 开发一个 agent 应用。
    *   本次实践会实现一个目前最常见的一类 AI 应用即答疑系统，支持基于私有知识库的问答，会对知识库构建和 rag 做一些优化。
*   **2. 整体流程设计**
    *   [流程图文字]
        *   构建知识库 -> 导入文档
        *   (分支) -> Chunk -> 导入 -> 知识库
        *   (分支) -> FAQ -> 导入 -> 知识库
        *   知识库 -> 检索 -> 相关文档 -> llm
        *   知识库 -> 检索 -> 相关 FAQ -> llm
        *   llm -> 检索
        *   llm -> 问答
    *   主要分为两部分：知识库构建 和 检索。
*   **2.1 知识库构建**
    *   文本切段：对文本进行切段，切段后的内容需要保证文本完整性以及语义完整性。
    *   提取 FAQ：根据文本内容提取 FAQ，作为知识库检索的补充，以提升检索效果。
    *   导入知识库：将文本和 FAQ 导入知识库，并进行 Embedding 后导入向量。

---

【第2张图片】
以下是图片中的文字内容提取及视觉内容描述：

### 1. 图片文字内容提取

**顶部导航栏与标题区：**
*   飞书云文档
*   n8n+mcp 让你的 AI 效率翻10倍
*   最近修改：8月1日 18:20
*   分享
*   n8n+mcp 让你的 AI 效率翻10倍
*   Jack | 8月1日修改

**左侧侧边栏（目录）：**
*   一站式AI产品经理入门指南
*   互联网公开
*   搜索
*   目录
*   一站式AI产品经理入门指南
*   快速导航
*   智谱 AI技术文档
*   人工智能基础
*   产品基础知识
*   AI产品经理技术进阶
*   AIGC项目案例拆解
*   mcp 实践案例
    *   Model context protocol
    *   mcp Server的五种主流...
    *   mcp 协议亲和性的技术...
    *   Figma
    *   12306-mcp车票查询工具
    *   支付宝mcp
    *   高德地图 mcp
    *   智谱联网搜索
    *   WeChat读书
    *   mcp是llm的 USB x....
    *   扒下mcp的外衣 -- 揭秘...
    *   AbletonMCP: 实现Clau...
    *   10分钟搞定高德地图MC...
    *   开发 Flomo mcp, 高效...
    *   AI + 高德 mcp: 10分钟...
    *   教程: 白嫖付费mcp做...
    *   n8n+mcp 让你的 AI 效... (当前选中项)
    *   mcp 实践: 基于 mcp ...
    *   华为云AI原生应用运行...
    *   终极 mcp 手册: 从基...
    *   小红书自动发布助手! ...
    *   本地数据助手! 用mcp+...
    *   mcp应用案例1: 百度...
    *   MCPYahoo Finance股票...
    *   mcp Flomo笔记助手
    *   AbletonMCP - Ableton L...

**右侧正文内容：**
*   **引言框（淡紫色背景）：** 今天，我想分享一个完整的实战案例：如何在本地 Docker 环境中部署 n8n，并通过 mcp 协议实现跨平台的智能工作流。
*   **小标题：** 你将学会：
*   **列表内容：**
    *   自动化操作 GitHub（创建Issue、查询项目数据）
    *   处理 Gmail 邮件
    *   在手机端远程控制本地服务
    *   将 n8n 集成到 Cherry Studio、Trae 等AI工具中
*   **段落：** 最让我兴奋的是，通过 mcp，我们可以把 n8n 的能力无缝融入到各种 AI 工具中，真正实现了一次配置，处处可用。
*   **视频截图区域文字（部分可见）：**
    *   mcp Client 工作流
    *   Executions
    *   No executions found
    *   Nothing here yet
    *   00:51 (视频时长)
*   **链接区域：** 工作流文件：https://pan.quark.cn/s/358da02a4528
*   **下一节标题：** 本地部署的烦恼
*   **正文框（淡黄色背景）：**
    *   我选择在本地 Docker 中部署 n8n 进行学习和调试。这种方式的好处是环境隔离、便于管理，但也带来了一个挑战：本地服务如何被外网访问？
    *   想象一下这个场景：你在电脑上搭建好了 n8n 服务（http://localhost:5678），一切运行完美。但当你想用手机测试工作流，或者需要接收 GitHub 的 webhook 回调时，问题来了——外部网络根本找不到你的 localhost！
    *   这就像是在家里建了一座功能强大的智能工厂，却发现快递员无法送货上门。怎么办？

**水印：**
*   图片中多处覆盖有淡淡的水印文字：“THE D1G - 星辰”

---

【第3张图片】
### 1. 图片文字内容提取

**顶部导航栏及元数据：**
*   飞书云文档
*   一站式AI产品经理入门指南
*   互联网公开
*   搜索
*   小红书自动发布助手！用本地Cherry-Studio客户端...
*   最近修改: 7月19日 11:12
*   分享

**左侧目录栏：**
*   目录
*   一站式AI产品经理入门指南
*   快速导航
*   智谱 AI技术文档
*   人工智能基础
*   产品基础知识
*   AI产品经理技术进阶
*   AIGC项目案例拆解
    *   mcp 实践案例
        *   Model context protocol
        *   mcp Server的五种主流...
        *   mcp 协议亲和性的技术...
        *   Figma
        *   12306-mcp车票查询工具
        *   支付宝mcp
        *   高德地图 mcp
        *   智谱联网搜索
        *   WeChat读书
        *   mcp是llm的 USB x...
        *   扒下mcp的外衣 -- 揭秘...
        *   AbletonMCP：实现Clau...
        *   10分钟搞定高德地图MC...
        *   开发 Flomo mcp，高效...
        *   AI + 高德mcp：10分钟...
        *   教程：白嫖付费mcp做...
        *   n8n+mcp 让你的 AI 效...
        *   mcp 实践：基于 mcp ...
        *   华为云AI原生应用运行...
        *   终极 mcp 手册：从基...
        *   小红书自动发布助手！... (当前选中)
        *   本地数据助手! 用mcp+...
        *   mcp应用案例1：百度...
        *   MCPYahoo Finance股票...
        *   mcp Flomo笔记助手
        *   AbletonMCP - Ableton L...

**右侧正文内容：**
*   **标题：** 小红书自动发布助手！用本地Cherry-Studio客户端搭建
*   **作者/时间：** Jack | 7月19日修改
*   **项目说明**
*   **安装**
*   安装 ChromeDriver：
    1. 查找你的 Chrome 浏览器版本（例如 "134.0.6998.166"）
    2. 运行命令下载对应版本：
    *   [代码块 - Python]
        *   1 npx @puppeteer/browsers install chromedriver@134.0.6998.166
    3. 将 ChromeDriver 复制到系统路径或添加路径到环境变量中
*   **登录**
*   在终端运行以下命令（请使用绝对路径指定 PATH_TO_STORE_YOUR_COOKIES，例如 /Users/Bruce/ 。该 mcp 服务器会将你的 cookie 存储在此路径）：
    *   [代码块]
        *   1 env phone=YOUR_PHONE_NUMBER json_path=PATH_TO_STORE_YOUR_COOKIES uvx --fro
*   终端会显示：
    *   [代码块]
        *   1 无效的 cookies，已清理
        *   2 请输入验证码：
*   此时需在终端输入接收到的验证码并回车。
*   **验证登录**
    *   [代码块]
        *   1 env phone=YOUR_PHONE_NUMBER json_path=PATH_TO_STORE_YOUR_COOKIES uvx --fro
*   若成功会显示：
    *   [代码块]
        *   1 使用 cookies 登录成功

*(注：图片背景中有淡淡的水印文字 "THE D1G-星原")*

---

【第4张图片】
### 1. 图片文字内容提取

**左侧导航栏及顶部信息：**
*   飞书云文档
*   AI产品经理知识库
*   互联网公开
*   Q 搜索
*   目录
    *   深度学习
    *   强化学习
    *   多模态
    *   检索增强 rag
    *   agentic llm
    *   AI agent
    *   Transformer
    *   自动驾驶规划-决策-控制
    *   llmllm
    *   kimi-k2
    *   mcp专栏
        *   mcp从零到一入门
            *   mcp是啥，0-1拆解... (当前选中项)
            *   从零到一，详解mcp...
            *   10张动图深度剖析...
            *   8种主流agent框架...
            *   mcp 九种架构设计...
        *   动手实践mcp
            *   mcp 实践：基于 MC...
            *   n8n 自动化工作流，...
            *   cherry studio搭建本...
            *   mcp + 数据库，比R...
            *   Windows本地部署n...
            *   云电脑+mcp，做个...
        *   mcp实用案例
            *   基于mcp+NIM+Dify...
            *   高德mcp 2.0，快速...
            *   6步，用mcp轻松构...
            *   mcp+数据库，rag...
            *   Blender mcp，手搓...
            *   基于mcp快速搭建 R...
            *   基于mcp搭建"私人...
            *   mcp与企业数据集成...
    *   Dify专栏

**顶部文档信息：**
*   ... > mcp是啥，0-1拆解技术原理
*   外部
*   已经保存到云端
*   分享
*   编辑
*   mcp是啥，0-1拆解技术原理
*   Aron Chen | 今天修改

**正文内容：**
*   **一、mcp 基础**
*   mcp（Model context protocol，模型上下文协议）是由 Anthropic 公司（也就是开发 Claude 模型的公司）推出的一个开放标准协议，就像是一个“通用插头”或者“USB接口”，制定了统一的规范。不管是连接数据库、第三方 api、还是本地文件等各种外部资源，目的就是为了解决... (此处文字被编辑工具栏遮挡)

**插图1 (USB接口示意图) 中的文字：**
*   mcp architecture
*   mcp
*   mcp clients / client.py
*   Claude / mcp hosts
*   mcp server
*   Remote services
*   mcp server

**插图1下方正文：**
*   mcp 大概的工作方式：mcp Host，比如 Claude Desktop、Cursor 这些工具，在内部实现了 mcp Client，然后 mcp Client 通过标准的 mcp 协议和 mcp Server 进行交互，由各种三方开发者提供的 mcp Server 负责实现各种和三方资源交互的逻辑，比如访问数据库、浏览器、本地文件，最终再通过 标准的 mcp 协议返回给 mcp Client，最终在 mcp Host 上展示。

**插图2 (架构图) 中的文字：**
*   mcp HOST
*   Claude Desktop, Cursor, Chrome...
*   mcp Client
*   llm (左侧两个图标旁)
*   mcp协议 (连接线上)
*   mcp Server -> 数据库
*   mcp Server -> 浏览器
*   mcp Server -> 本地文件
*   mcp Server -> 外部api

**插图2下方正文：**
*   开发者按照 mcp 协议进行开发，无需为每个模型与不同资源的对接重复编写适配代码，可以大大节省开发工作量，另外已经开发出的 mcp Server，因为协议是通用的，能够直接开放出来给大家使用，这也大幅减少了开发者的重复劳动。
*   首先一步，我们先从 mcp Server 的配置讲起，弄懂 mcp Server 的配置为什么是这样设计的。

*   **二、mcp Server 的配置为何长这样？**
*   我们使用 Cherry Studio 中的 mcp 服务配置来举例，最前面的名称和描述比较好理解，都是用于展示的。

*   **2.1 通信协议**
*   下面我们发现有两个类型， STDIO 和 SSE：
*   (底部有一张包含代码或配置界面的截图，文字较小且模糊，主要显示界面UI元素)

---

【第5张图片】
### 1. 图片文字内容提取

**顶部导航栏及标题区：**
*   飞书云文档
*   ... > mcp与企业数据集成：ERP、CRM、数据仓库的...
*   最近修改：42 分钟前
*   分享

**左侧侧边栏（目录）：**
*   AI产品经理知识库
*   互联网公开
*   搜索
*   目录
*   深度学习
*   强化学习
*   多模态
*   检索增强 rag
*   agentic llm
*   AI agent
*   Transformer
*   自动驾驶规划-决策-控制
*   llmllm
*   kimi-k2
*   mcp专栏
    *   mcp从零到一入门
        *   mcp是啥，技术原理
        *   从零到一，详解mcp...
        *   10张动图深度剖析 ...
        *   8种主流agent框架...
        *   mcp 九种架构设计...
    *   动手实践mcp
        *   mcp 实践：基于 MC...
        *   n8n 自动化工作流，...
        *   cherry studio搭建本...
        *   mcp + 数据库，比R...
        *   Windows本地部署n...
        *   云电脑+mcp，做个...
    *   mcp实用案例
        *   基于mcp+NIM+Dify...
        *   高德mcp 2.0，快速...
        *   6步，用mcp轻松构...
        *   mcp+数据库，rag...
        *   Blender mcp，手搓...
        *   基于mcp快速搭建 R...
        *   基于mcp搭建"私人...
        *   mcp与企业数据集成... （当前选中项，背景高亮）
*   Dify专栏

**右侧正文内容：**
*   **主标题**：mcp与企业数据集成：ERP、CRM、数据仓库的统一接入
*   **作者信息**：Chen | 今天修改
*   **引言框内容**：
    *   随着企业数字化转型的深入推进，各类业务系统如ERP（Enterprise Resource Planning，企业资源规划）、CRM（Customer Relationship Management，客户关系管理）、数据仓库等系统的数据互联互通需求愈发迫切。
    *   传统的点对点集成方式不仅开发成本高昂，维护复杂度也呈指数级增长，更重要的是难以满足实时性和一致性要求。Anthropic推出的mcp（Model context protocol，模型上下文协议）为这一痛点提供了革命性的解决方案。
*   **正文段落**：
    *   mcp通过标准化的协议接口，实现了AI模型与各类企业系统的无缝连接，不仅大幅降低了集成复杂度，更为企业数据的统一管理和智能化应用奠定了坚实基础。
    *   本文将从企业数据源分析建模、主流系统集成实践、数据权限控制合规性保障以及实时数据同步一致性维护四个维度，深入探讨mcp在企业数据集成领域的应用实践，为企业数字化转型提供切实可行的技术路径和最佳实践指导。
*   **章节标题**：
    *   1. 企业数据源分析与建模
    *   1.1 企业数据源全景分析
*   **正文段落**：
    *   现代企业的数据生态系统呈现出多样化、复杂化的特征。从数据来源角度分析，主要包括以下几类：
*   **流程图文字（从上至下，从左至右）**：
    *   根节点：企业数据源
    *   分支1：核心业务系统
        *   ERP系统 (SAP/Oracle/用友)
        *   CRM系统 (Salesforce/HubSpot)
        *   财务系统 (金蝶/浪潮)
        *   HR系统 (Workday/北森)
    *   分支2：外部数据源
        *   市场数据 (Bloomberg/Wind)
        *   社交媒体 (微博/LinkedIn)
        *   政府数据 (统计局/海关)
        *   第三方api (天气/地理位置)
    *   分支3：实时数据流
        *   IoT传感器数据
        *   日志数据流
        *   用户行为数据
        *   交易数据流
    *   分支4：历史数据存储
        *   数据仓库 (Snowflake/Redshift)
        *   数据湖 (Hadoop/S3)
        *   关系型数据库 (MySQL/PostgreSQL)
        *   NoSQL数据库 (MongoDB/Cassandra)

---

【第6张图片】
以下是图片中的文字内容提取及视觉内容描述：

### 1. 图片文字内容提取

**顶部导航栏及左侧边栏：**
*   飞书云文档
*   ... > 基于mcp搭建"私人旅行助手"...
*   AI产品经理知识库
*   互联网公开
*   搜索
*   目录
*   深度学习
*   强化学习
*   多模态
*   检索增强 rag
*   agentic llm
*   AI agent
*   Transformer
*   自动驾驶规划-决策-控制
*   llmllm
    *   kimi-k2
*   mcp专栏
    *   mcp从零到一入门
        *   mcp是啥，技术原理
        *   从零到一，详解mcp...
        *   10张动图深度剖析...
        *   8种主流agent框架...
        *   mcp九种架构设计...
    *   动手实践mcp
        *   mcp实践：基于MC...
        *   n8n自动化工作流，...
        *   cherry studio搭建本...
        *   mcp + 数据库，比R...
        *   Windows本地部署n...
        *   云电脑+mcp，做个...
    *   mcp实用案例
        *   基于mcp+NIM+Dify...
        *   高德mcp 2.0，快速...
        *   6步，用mcp轻松构...
        *   mcp+数据库，rag...
        *   Blender mcp，手搓...
        *   基于mcp快速搭建 R...
        *   基于mcp搭建"私人...
        *   mcp与企业数据集成...
*   Dify专栏

**右侧主要内容区域：**
*   基于mcp搭建"私人旅行助手"agent
*   Aron | 7月18日修改
*   本文结合 AI IDE（以 Cursor 为例），利用 mcp 服务快速搭建一个私人定制的“行旅小助手”系统。
*   **搭建思路**
*   使用高德地图的地点推荐 mcp 服务获取景点信息，再借助 Minimax 的语音生成 mcp 服务合成导览音频，并最终通过 agent 自动生成 HTML 页面，实现一个“旅游景点推介”的一条龙流程。
*   **私人旅行助手开发流程**
*   注册并配置高德地图 mcp 服务：获取城市与景点的推荐接口，实现地点信息检索。
*   注册并配置 Minimax 语音生成 mcp 服务：将文字转为语音，生成导览音频。
*   在 Cursor 中完成 mcp 服务的接入与调用配置：包括填写密钥、Model 兼容性设置、agent 自动运行配置等。
*   编写 prompt 驱动 agent：自动获取西安各类景点介绍，并按类别分条整理。
*   调用 Minimax 生成语音导览：将生成的景点介绍文本自动转为语音文件。
*   生成并部署 HTML 页面：利用 agent 将整理好的文本输出为一个静态网页，并部署到线上。
*   **使用高德开放平台的地图 mcp 服务**
*   高德地图（amap）官方提供了自己的 mcp 服务 sse 接口，要使用它的 mcp 服务，登录高德开放平台，创建一个应用，并获取相应的 key。
*   接口地址：👉高德开放平台
*   （嵌入图片中的文字）：
    *   高德开放平台
    *   产品介绍
    *   解决方案
    *   文档与支持
    *   定价
    *   为什么选择高德
    *   控制台
    *   登录
    *   注册
    *   密码登录
    *   短信登录
    *   子账号登录
    *   二维码登录
    *   手机号/邮箱/用户名
    *   密码
    *   请输入密码，点击登录
    *   登录
    *   下次自动登录
    *   免费注册
    *   忘记密码
*   **注册为高德开放平台开发者**
*   进入个人控制台，会要求先完成开发者认证，这里选择个人开发者。

---

【第7张图片】
### 1. 图片文字内容提取

**顶部导航与面包屑：**
*   飞书云文档
*   ... > mcp 实践：基于 mcp 实现agent知识库系统
*   最近修改：7月16日 17:01
*   分享

**左侧侧边栏（目录）：**
*   AI产品经理知识库
*   互联网公开
*   搜索
*   目录
*   深度学习
*   强化学习
*   多模态
*   检索增强 rag
*   agentic llm
*   AI agent
*   Transformer
*   自动驾驶规划-决策-控制
*   llmllm
    *   kimi-k2
    *   mcp专栏
        *   mcp从零到一入门
            *   mcp是啥，0-1拆解...
            *   从零到一，详解mcp...
            *   10张动图深度剖析...
            *   8种主流agent框架...
            *   mcp 九种架构设计...
        *   动手实践mcp
            *   mcp 实践：基于 MC... （当前选中高亮）
            *   n8n 自动化工作流，...
            *   cherry studio搭建本...
            *   mcp + 数据库，比R...
            *   Windows本地部署n...
            *   云电脑+mcp，做个...
*   mcp实用案例
    *   基于mcp+NIM+Dify...
    *   高德mcp 2.0，快速...
    *   6步，用mcp轻松构...
    *   mcp+数据库，rag...
    *   Blender mcp，手搓...
    *   基于mcp快速搭建 R...
    *   基于mcp搭建"私人...
    *   mcp与企业数据集成...
*   Dify专栏

**右侧主要内容区：**
*   **标题：** mcp 实践：基于 mcp 实现agent知识库系统
*   **作者/时间：** Aron | 7月16日修改
*   **摘要框：** 本文基于 mcp (Model context protocol) 开发一个支持私有知识库的 AI agent 问答系统。
*   **一级标题：** 1、AI agent 问答系统整体流程
*   **流程图内文字：**
    *   功能实现部分：文档导入、检索、问答
    *   知识库：文本切段、提取 FAQ、导入知识库
    *   mcp Server：storeKnowledge、storeFAQ、searchKnowledge、searchFAQ
*   **二级标题：** 1.1 知识库构建流程
*   **小标题①：** ①文本切分
*   **正文①：** 对输入的文本进行切分，确保切分后的文本段在保持完整性和语义连贯性的同时，便于后续处理和检索。
*   **小标题②：** ②FAQ 提取
*   **正文②：** 从文本中提取常见问题及其答案（FAQ），作为知识库的一部分，以增强检索的准确性和效率。
*   **小标题③：** ③知识库导入
*   **正文③：** 将切分后的文本段和提取的 FAQ 导入知识库，并进行 Embedding 处理，将文本转换为向量形式，便于检索。
*   **二级标题：** 1.2 知识检索（rag）流程
*   **小标题（底部截断）：** ①问题拆解

---

【第8张图片】
### 1. 图片文字内容提取

**顶部导航与侧边栏：**
飞书云文档
AI产品经理知识库
互联网公开
搜索
目录
深度学习
强化学习
多模态
检索增强 rag
agentic llm
AI agent
Transformer
自动驾驶规划-决策-控制
llmllm
kimi-k2
mcp专栏
mcp从零到一入门
mcp是啥，0-1拆解...
从零到一，详解mcp...
10张动图深度剖析...
8种主流agent框架...
mcp九种架构设计...
动手实践mcp
mcp 实践：基于 MC...
n8n 自动化工作流，...
cherry studio搭建本...
mcp + 数据库，比R...
Windows本地部署n...
云电脑+mcp，做个...
mcp实用案例
基于mcp+NIM+Dify...
高德mcp 2.0，快速...
6步，用mcp轻松构...
mcp+数据库，rag...
Blender mcp，手搓...
基于mcp快速搭建 R...
基于mcp搭建"私人...
mcp与企业数据集成...
Dify专栏

**主内容区顶部：**
... > n8n 自动化工作流，并与 AI agent 进行集成
最近修改：7月16日 17:02
分享
n8n 自动化工作流，并与 AI agent 进行集成
Aron Chen | 7月16日修改

**正文内容：**
n8n 可以互联的流程包括 Gighub、Google、RSS、Slack、Telegram、Gitlab、Redist、RabbitMq 等。
使用n8n可以方便的实现当A条件发生，触发B服务这样的自动工作流程。

n8n 几个突出优势：
完全可自托管，数据掌握在自己手中 - 400+ 集成
覆盖几乎所有主流服务 - 内置 AI 能力
支持 LangChain 和自定义模型 - 公平代码许可，核心功能完全免费

n8n部署运行
立即尝试使用 npx 的 n8n（需要 Node.js）：
代码块
1 npx n8n

或者使用Docker：
代码块
1 Docker volume create n8n_data
2 Docker run -it --rm --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n d...

解决办法
代码块
1 # 使用Docker 拉取命令
2 Docker pull swr.cn-east-3.myhuaweicloud.com/kubesre/Docker.n8n.io/n8nio/...
3 # 给这个镜像打上标签，在后续就可以直接使用新名字作为镜像了（所以这一步可走可不走
4 Docker tag swr.cn-east-3.myhuaweicloud.com/kubesre/Docker.n8n.io/n8nio/n...
5 # 然后启动

之后运行成功就可以在5678段口看到你的n8n容器了

---

【第9张图片】
**1. 提取的文字内容**

**顶部栏与左侧导航栏：**
*   飞书云文档
*   ... > n8n 自动化工作流，并与 AI agent 进行集成
*   最近修改：7月16日 17:02
*   分享
*   AI产品经理知识库
*   互联网公开
*   搜索
*   目录
*   深度学习
*   强化学习
*   多模态
*   检索增强 rag
*   agentic llm
*   AI agent
*   Transformer
*   自动驾驶规划-决策-控制
*   llmllm
    *   kimi-k2
*   mcp专栏
    *   mcp从零到一入门
        *   mcp是啥，0-1拆解...
        *   从零到一，详解mcp...
        *   10张动图深度剖析...
        *   8种主流agent框架...
        *   mcp 九种架构设计...
    *   动手实践mcp
        *   mcp 实践：基于 MC...
        *   n8n 自动化工作流，...
        *   cherry studio搭建本...
        *   mcp + 数据库，比R...
        *   Windows本地部署n...
        *   云电脑+mcp，做个...
    *   mcp实用案例
        *   基于mcp+NIM+Dify...
        *   高德mcp 2.0，快速...
        *   6步，用mcp轻松构...
        *   mcp+数据库，rag...
        *   Blender mcp，手搓...
        *   基于mcp快速搭建 R...
        *   基于mcp搭建"私人...
        *   mcp与企业数据集成...
*   Dify专栏

**右侧主要内容区：**
*   **标题：** n8n 自动化工作流，并与 AI agent 进行集成
*   **作者/时间：** Aron Chen | 7月16日修改
*   **正文段落1：**
    *   n8n 可以互联的流程包括 Gighub、Google、RSS、Slack、Telegram、Gitlab、Redist、RabbitMq 等。
    *   使用n8n可以方便的实现当A条件发生，触发B服务这样的自动工作流程。
*   **小标题：** n8n 几个突出优势：
*   **列表内容（淡蓝色背景框内）：**
    *   完全可自托管，数据掌握在自己手中 - 400+ 集成
    *   覆盖几乎所有主流服务 - 内置 AI 能力
    *   支持 LangChain 和自定义模型 - 公平代码许可，核心功能完全免费
*   **小标题：** n8n部署运行
*   **说明文字：** 立即尝试使用 npx 的 n8n（需要 Node.js）：
*   **代码块1：**
    *   代码块
    *   1 npx n8n
*   **说明文字：** 或者使用Docker：
*   **代码块2：**
    *   代码块
    *   1 Docker volume create n8n_data
    *   2 Docker run -it --rm --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n d...
*   **小标题：** 解决办法
*   **代码块3：**
    *   代码块
    *   1 # 使用Docker 拉取命令
    *   2 Docker pull swr.cn-east-3.myhuaweicloud.com/kubesre/Docker.n8n.io/n8nio/...
    *   3 # 给这个镜像打上标签，在后续就可以直接使用新名字作为镜像了（所以这一步可走可不走
    *   4 Docker tag swr.cn-east-3.myhuaweicloud.com/kubesre/Docker.n8n.io/n8nio/r...
    *   5 # 然后启动
*   **底部说明：** 之后运行成功就可以在5678端口看到你的n8n容器了

---

【第10张图片】
### 1. 提取的文字内容

**左侧导航栏与目录：**
*   飞书云文档
*   AI产品经理知识库
*   互联网公开
*   搜索
*   目录
*   深度学习
*   强化学习
*   多模态
*   检索增强 rag
*   agentic llm
*   AI agent
*   Transformer
*   自动驾驶规划-决策-控制
*   llmllm
    *   kimi-k2
    *   mcp专栏
        *   mcp从零到一入门
            *   mcp是啥，0-1拆解...
            *   从零到一，详解mcp...
            *   10张动图深度剖析 ...
            *   8种主流agent框架...
            *   mcp 九种架构设计...
        *   动手实践mcp
            *   mcp 实践：基于 MC...
            *   n8n 自动化工作流，...
            *   cherry studio搭建本...
            *   mcp + 数据库，比R...
            *   Windows本地部署n...
            *   云电脑+mcp，做个...
        *   mcp实用案例
            *   基于mcp+NIM+Dify...
            *   高德mcp 2.0，快速...
            *   6步，用mcp轻松构...
            *   mcp+数据库，rag...
            *   Blender mcp，手搓...
            *   基于mcp快速搭建 R... (当前选中)
            *   基于mcp搭建"私人...
            *   mcp与企业数据集成...
*   Dify专栏

**顶部面包屑与标题区：**
*   ... > 基于mcp快速搭建 rag 医疗健康agent
*   最近修改: 7月18日 16:27
*   分享
*   基于mcp快速搭建 rag 医疗健康agent
*   Aron | 7月18日修改

**正文内容：**
*   本文开发一套基于 mcp + FAISS 的 rag 框架，这个 mcp 服务将具备端到端的索引、检索和工具提供能力，是一个非常清晰的原型 rag 系统。

**(流程图部分文字)：**
*   用户 -> 输入 问题 《黑神话：悟空》什么时候发售？游戏大概是什么类型？战斗风格如何？
*   嵌入 -> 文件 -> 索引 -> 向量块 -> 检索
*   输出 -> 回答
    *   不做 rag ...目前，我没有任何关于《黑神话：悟空》的任务信息，您能够提供一些具体的内容吗？
    *   做 rag 黑神话:悟空》目前尚未......公布确切时间。就游戏类型而言，它是一款动作角色扮演游戏，整体战斗风格受到“魂类”或“硬核ARPG”影响，注重高难度Boss战、精准定位与技能搭配。结合《西游记》经典神话背景，玩家可化身悟空，使用棍法、变身和法术等多种招式，在逼真的东方奇幻世界中进行战斗与探索。
    *   llm 生成
        *   问题：《黑神话：悟空》什么时候发售？
        *   请基于以下资料回答上述问题：片段1 片段2 片段3 ...
        *   结合问题提示和检索结果
*   相关文档片段
    *   【文档 A】Game Science（游戏科学）工作室此前的官方公告
    *   【文档 B】媒体对《黑神话:悟空》的预览报道
    *   【文档 C】开发者访谈中的部分游戏特色描述
*   rag 系统流程

*   说起 rag (Retrieval-Augmented Generation，检索增强生成），肯定都不陌生，它是一种将检索与生成结合起来的对话或问答技术。
*   当用户提出问题时，系统先把问题转向量 (Embedding），在事先构建好的向量数据库中检索出与问题最相关的文档片段，再把这些片段连同原始问题一起喂给llm (llm) 生成回答。
*   这样可以让模型“看到”最新、最准确的外部知识，弥补它自身训练数据的盲区或时效性不足。
*   具体流程可以分为三步：
    *   第一步，嵌入 (Embedding) ——将用户问题转化为向量。
    *   第二步，检索 (Retrieval) ——在向量索引中找出与这个向量最相近的若干文档块。
    *   第三步，生成 (Generation) ——把检索到的文档片段和问题一起作为提示，交给llm输出最终答案。
*   通过这种“先检索再生成”的方式，rag 不仅能提升回答的准确度，还能为每一次生成提供可追溯的知识来源。
*   整体思路
*   在这个 mcp 服务提供的 rag 示例中，嵌入 (Embedding) 服务和 检索 (Retrieval) 都以工具的形式通过 mcp 协议提供给 Client （因此我们的 mcp rag 服务器就像是嵌入模型 + 向量数据库的结合）。
*   而最后的生成仍由 Client 端的llm来完成，此外，要进行嵌入的文档也...

---

【第11张图片】
### 1. 图片文字内容提取

**顶部导航与侧边栏：**
*   飞书云文档
*   AI产品经理知识库
*   互联网公开
*   搜索
*   目录
*   深度学习
*   强化学习
*   多模态
*   检索增强 rag
*   agentic llm
*   AI agent
*   Transformer
*   自动驾驶规划-决策-控制
*   llmllm
*   kimi-k2
*   mcp专栏
*   mcp从零到一入门
    *   mcp是啥，0-1拆解...
    *   从零到一，详解mcp...
    *   10张动图深度剖析...
    *   8种主流agent框架...
    *   mcp 九种架构设计...
*   动手实践mcp
    *   mcp 实践：基于 MC...
    *   n8n 自动化工作流，...
    *   cherry studio搭建本...
    *   mcp + 数据库，比R...
    *   Windows本地部署n...
    *   云电脑+mcp，做个...
*   mcp实用案例
    *   基于mcp+NIM+Dify...
    *   高德mcp 2.0，快速...
    *   6步，用mcp轻松构...
    *   mcp+数据库，rag... (当前选中项)
    *   Blender mcp，手搓...
    *   基于mcp快速搭建 R...
    *   基于mcp搭建"私人...
    *   mcp与企业数据集成...
*   Dify专栏

**顶部面包屑与标题区：**
*   ... > mcp+数据库，rag之外的另一种解决方案
*   最近修改：7月4日 15:31
*   分享
*   mcp+数据库，rag之外的另一种解决方案
*   Chen | 7月4日修改

**正文内容：**
*   **什么是mcp**
*   mcp 是一个开放协议，它为应用程序向 llm 提供上下文的方式进行了标准化。它设计出来的目标，主要是统一模型与外部数据源之间的协议，以解决llm因数据孤岛限制而无法充分发挥潜力的难题。在这个统一标准下，应用端只要集成了 **mcp client**，就没有了开发成本，通过配置可以调用任何已经发布的 **mcp server**。因此ai应用有了链接万物的。
*   而qwen3的发布，直接原生支持mcp。我们只要通过配置mcp server，提交给qwen3，就能调用对应的mcp 服务。见 Qwen3 来了！全面超越 DeepSeek R1 ，原生支持 mcp 最后的代码调用。

**中间图示区域文字：**
*   Without mcp
*   With mcp
*   mcp protocol

**图示下方文字：**
*   在没有mcp的时候，我们暴露出来的服务api接口，各个应用平台对接都需要进行适配。如左侧图所示。举个例子，在已经有了高德的api的前提下，各个应用想用高德的api，每个应用都要对接一遍，再有其他的api还要再对接一遍。
*   而有了mcp以后，底层的各个api只需要将接口适配到mcp协议，我们在各个应用中引入一个mcp client 客户端就ok了，只需要对接一次。对于非开发人员还是非常友好的，解决了调用外部工具的技术门槛问题。

**下半部分标题与表格：**
*   **mcp与工具调用的区别**
*   这里有必要说一下和 工具调用 的区别，两者都是为了增强llm与外部数据的交互。但是mcp 不仅适用于llm。

**表格内容：**
*   **对比维度** | **mcp (Model context protocol)** | **工具调用**
*   **性质** | 开放协议，由 Anthropic 发布、社区维护，具备版本管理；标准化定义了消息、资源、工具、提示等多种交互原语 | 功能接口，由 OpenAI（或其他模型厂商）提供，描述函数签名与参数，仅限于该模型家族
*   **范围** | 通用：支持多数据源（文件、数据库、HTTP api 等）和多功能（tool、Resource、prompt、Sampling、Roots、Transports） | 特定场景：侧重“在对话中生成并格式化函数调用 JSON”，主要针对单一函数或工具集合
*   **目标** | 互操作：通过统一协议接入各种后端，形成可复用、可发现的工具 / 资源生态 | 扩展模型：让 llm 在对话中灵活触发外部函数，增强单次交互能力
*   (表格底部截断部分) 协议驱动：Client 与 Server 按 JSON-RPC over StdIO/ ... | api 参数：在 Chat Completion 请求中，通过...

---

【第12张图片】
### 1. 图片文字内容提取

**顶部导航栏与标题区：**
飞书云文档
mcp 九种架构设计模式深度剖析（图解）
最近修改：7月16日 17:06
分享
mcp 九种架构设计模式深度剖析（图解）
Aron | 7月16日修改

**左侧目录栏：**
AI产品经理知识库
互联网公开
搜索
目录
深度学习
强化学习
多模态
检索增强 rag
agentic llm
AI agent
Transformer
自动驾驶规划-决策-控制
llmllm
kimi-k2
mcp专栏
mcp从零到一入门
mcp是啥，0-1拆解...
从零到一，详解mcp...
10张动图深度剖析...
8种主流agent框架...
mcp 九种架构设计...
动手实践mcp
mcp 实践：基于 MC...
n8n 自动化工作流，...
cherry studio搭建本...
mcp + 数据库，比R...
Windows本地部署n...
云电脑+mcp，做个...
mcp实用案例
基于mcp+NIM+Dify...
高德mcp 2.0，快速...
6步，用mcp轻松构...
mcp+数据库，rag...
Blender mcp，手搓...
基于mcp快速搭建 R...
基于mcp搭建"私人...
mcp与企业数据集成...
Dify专栏

**正文内容：**
mcp 是 AI 应用与能力（tool、prompt、resources）之间的通用连接器，类似于 USB-C 为电子设备之间的连接提供了标准化接口。

**[图表1文字]**
Model context protocol
Source agent
Model context protocol (mcp)
tool
Browser
api
Vector DB
Local file

**[图表2文字]**
traditional approach m*n = 9 connections
Model 1
Model 2
Model 3
GitHub
MindsDB
Slack
mcp approach m+n = 6 connections
Model 1
Model 2
Model 3
mcp
GitHub
MindsDB
Slack

mcp 把原来获取数据的 MxN 集成问题，通过统一、标准化的接口打破了这种模式，优化为 M + N 集成问题，大大简化了架构设计和提升了效率。

在企业级实际落地中，mcp 有9种常见的架构设计模式，下文我们详细剖析之。

**H2 1、架构设计模式一：完全本地的 mcp Client**
mcp Client 是 AI 应用（比如：Cursor）中的一个组件，它负责与外部工具建立连接。

**(1) 此架构设计模式的构建流程剖析**

**[图表3文字]**
Developer
Query
Response
Local mcp Host
LlamaIndex agent
Connect
Get tool info
Call tool
mcp Server
tool Calls
add_data
read_data
Tech Stack
LlamaIndex
Ollama
DeepSeek-R1
context
Send context
SQLite
SQLite Database

---

【第13张图片】
### 1. 图片文字内容提取

**顶部导航与侧边栏：**
飞书云文档
AI产品经理知识库
互联网公开
搜索
目录
深度学习
强化学习
多模态
检索增强 rag
agentic llm
AI agent
Transformer
自动驾驶规划-决策-控制
llmllm
kimi-k2
mcp专栏
mcp从零到一入门
mcp是啥，0-1拆解...
从零到一，详解mcp...
10张动图深度剖析 ...
8种主流agent框架...
mcp 九种架构设计...
动手实践mcp
mcp 实践：基于 MC...
n8n 自动化工作流, ...
cherry studio搭建本...
mcp + 数据库，比R...
Windows本地部署n...
云电脑+mcp，做个...
mcp实用案例
基于mcp+NIM+Dify...
高德mcp 2.0，快速...
6步，用mcp轻松构...
mcp+数据库，rag...
Blender mcp，手搓...
基于mcp快速搭建 R...
基于mcp搭建"私人...
mcp与企业数据集成...
Dify专栏

**顶部面包屑与标题区：**
... > 8种主流agent框架与mcp的集成
分享
编辑
8种主流agent框架与mcp的集成
Aron Chen
7月16日修改

**正文内容：**
01 Open AI agent SDK
【框架简介】
OpenAI agent SDK是OpenAI官方推出的轻量级agent开发框架，旨在方便开发者构建多agent协作的agent系统。
该SDK源于 OpenAI 内部实验项目 Swarm ，并在近期正式推出生产版本。

*(流程图中的文字，部分较模糊，尽力辨识)*
Orchestrator 编排者
Databricks 编写
Databricks Planner 解析 DSL 生成 AST
Databricks mcp 文件
Databricks 全局注册表
llm AST
生成 SDK
AST
Databricks 模块详情
api 文档
OpenAPI SDK
用户通过 SDK 调用 OpenAPI

OpenAI agent SDK的特点是：
简单易用、轻量级、专注在最小集功能，并支持转交 (Handoffs) 、护栏 (Guardrails) 等很有特点的功能。

【集成mcp】
以下代码演示了如何将 OpenAI agent 实例连接到一个搜索的 mcp Server ，并将其中的工具集成agent中：

**代码块内容：**
代码块
1 import asyncio, os
2 from agent import agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel
3 from agent.mcp import MCPServerStdio
4
5 async def main():
6 # 1. 创建mcp Server实例
7 search_server = MCPServerStdio(
8 params={
9 "command": "npx",
10 "args": ["-y", "@mcpstools/mcp-tavily"],
11 "env": {**os.environ}
12 }
13 )
14 await search_server.connect()
15

---

【第14张图片】
### 1. 图片文字内容提取

**顶部导航与侧边栏：**
*   飞书云文档
*   AI产品经理知识库
*   互联网公开
*   搜索
*   目录
    *   深度学习
    *   强化学习
    *   多模态
    *   检索增强 rag
    *   agentic llm
    *   AI agent
    *   Transformer
    *   自动驾驶规划-决策-控制
    *   llmllm
        *   kimi-k2
        *   mcp专栏
            *   mcp从零到一入门
                *   mcp是啥，0-1拆解...
                *   从零到一，详解mcp...
                *   10张动图深度剖析 ... （当前选中项，背景高亮）
                *   8种主流agent框架...
                *   mcp 九种架构设计...
            *   动手实践mcp
                *   mcp 实践：基于 MC...
                *   n8n 自动化工作流，...
                *   cherry studio搭建本...
                *   mcp + 数据库，比R...
                *   Windows本地部署n...
                *   云电脑+mcp，做个...
            *   mcp实用案例
                *   基于mcp+NIM+Dify...
                *   高德mcp 2.0，快速...
                *   6步，用mcp轻松构...
                *   mcp+数据库，rag...
                *   Blender mcp，手搓...
                *   基于mcp快速搭建 R...
                *   基于mcp搭建"私人...
                *   mcp与企业数据集成...
    *   Dify专栏

**正文区域：**
*   ... > 10张动图深度剖析 mcp 架构...
*   最近修改: 7月5日 14:50
*   分享 | 编辑
*   **10张动图深度剖析 mcp 架构原理**
*   Aron | 7月5日修改
*   就像 USB-C 提供了一个标准化的方式来连接各种配件一样，mcp 标准化了你的 AI 应用如何连接到不同的数据源和工具。

**第一张图表（What is mcp?）：**
*   What is mcp ?
*   Database
*   Web api
*   GitHub
*   AI
*   AI Application
*   Slack
*   Gmail
*   Local Filesystem
*   (连接线上均有 "mcp" 字样)

**正文中间段落：**
*   让我们稍微深入一点，从技术角度来剖析。
*   mcp 的核心是客户端-服务器架构，一个主机应用可以连接到多个服务器。
*   它有三个关键部分：主机（Host）、客户端（Client）和服务器（Server）。
*   在我们深入之前，先简单了解一下 👇

**第二张图表（Model context protocol...）：**
*   **标题栏：** Model context protocol (mcp), clearly explained
*   **上半部分：**
    *   mcp Host
    *   Claude Desktop
    *   IDE
    *   AI tool
    *   mcp Client -> mcp -> mcp Server -> Local Filesystem
    *   mcp Client -> mcp -> mcp Server -> Database
    *   mcp Client -> mcp -> mcp Server -> Web api -> Internet
*   **下半部分：**
    *   Key Components
    *   Transport Layers
    *   mcp Client
    *   mcp Server
    *   Notification
    *   Sampling
    *   tool
    *   Resources
    *   prompt

---