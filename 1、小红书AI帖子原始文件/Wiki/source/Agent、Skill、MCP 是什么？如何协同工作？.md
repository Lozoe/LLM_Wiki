# agent、skill、mcp 是什么？如何协同工作？

## 核心内容

agent、skill、mcp 是什么？如何协同工作？一直弄不清楚 agent、skill 和 mcp 是什么吗？ 这三个概念是当下 AI 系统的“心脏”，它们如何协作让agent更智能、更高效？🌟
简单来说：
agent：负责做决策、执行任务
skill：帮助 agent 完成任务的技巧
mcp：连接 agent 与外部世界的标准化接口

## 图文/视频要点

【图片内容转文字】
【第1张图片】
### 1. 图片文字内容提取

**顶部标题区：**
agent、skill、mcp 是什么？
卡片 1/6
agent, skill, and mcp Basics

**第1板块：**
1. 三个核心定义
agent
面向目标的智能执行体。
会理解任务、规划步骤、调用能力、根据结果继续行动。
Goal-Driven agent

skill
可复用的方法包。
把某类任务的步骤、规则、提示与能力组合沉淀下来。
Reusable skill

mcp
Model context protocol。
让模型标准化连接外部工具、数据与工作流。
Standard protocol

**第2板块：**
2. 三者不要混淆
tool：单个能力，如搜索、数据库、浏览器
skill：完成一类任务的方法与流程
agent：在运行时决定用什么能力完成目标
tool 像零件，skill 像做法，agent 像调度者。

**第3板块：**
3. 一个好记的类比
agent：项目经理
skill：SOP / 作业手册
mcp：USB-C / 通用插座

**第4板块：**
4. 它们分别负责什么？
agent：决策与编排
skill：复用经验与步骤
mcp：标准化连接
三者结合后，模型更容易从“会说”走向“会做”。

**第5板块：**
5. 一句话记住
agent 决定做什么，skill 告诉它怎么更稳地做，mcp 让它能标准化地连到外部世界。

---

【第2张图片】
### 1. 提取的文字内容

**顶部标题区：**
agent 到底是什么？
Inside an agent
卡片 2/6

**第1部分：**
1. agent 的本质
agent = 围绕目标运行的智能系统。
它不只是回答问题，而是会规划、行动、观察，并根据结果继续调整。
关键词：Goal、Plan、Act、Observe、Loop

**第2部分：**
2. 一个最小闭环
接收目标 -> 规划步骤 -> 调用工具 / skill -> 观察结果 -> 继续执行或结束
这是 agent 与一次性问答最大的区别。

**第3部分：**
3. agent 的核心组成
Goal：目标
llm / Reasoning：理解与推理
memory：记忆与状态
tool / mcp：外部能力入口
Feedback Loop：反馈闭环

**第4部分：**
4. agent 与普通聊天模型的区别
普通聊天模型
• 以一次回答为主
• 通常不直接操作外部系统
• 缺少持续执行闭环
VS
agent
• 能拆解任务并多步执行
• 能调用外部能力
• 能根据结果修正下一步

**第5部分：**
5. 一句话记住
agent 不是更会聊天的模型，而是会围绕目标持续行动、直到任务完成的智能执行体。

---

【第3张图片】
**1. 图片文字内容提取**

**标题区域：**
skill 到底是什么？
What a skill Means
卡片 3/6

**第一部分：**
1. skill 的定义
skill 不是单个工具，而是可复用的做事方法。
它通常把提示词、步骤、规则、工具选择和输出格式打包在一起。

**第二部分：**
2. 一个 skill 常包含什么？
适用场景
输入参数
执行步骤
可用工具 / mcp
输出格式与约束

**第三部分：**
3. skill 和 tool 有什么区别？
tool
一个动作或能力。
例如：搜索、发邮件、查数据库。
VS
skill
一套做法。
例如：竞品调研、客户跟进、周报生成。
tool 解决“能做什么”，skill 解决“怎么做更稳”。

**第四部分：**
4. skill 的价值
减少重复提示
提升结果稳定性
让 agent 复用经验
便于团队沉淀能力

**第五部分：**
5. 一句话记住
skill 是把经验沉淀成可复用方法，
让 agent 在相似任务上做得更快、更稳、更一致。

---

【第4张图片】
### 1. 图片文字内容提取

**标题区域：**
mcp 是什么？
Model context protocol
卡片 4/6

**第一部分：**
1. mcp 的一句话定义
mcp 是 AI 应用连接外部系统的开放标准。
你可以把它理解成 AI 世界的 USB-C 接口。

**第二部分：**
2. mcp 的基本结构
agent / App
( mcp Client )
mcp Server
tool / Data / workflow
ⓘ 客户端发起请求，服务端暴露能力。

**第三部分：**
3. mcp 常暴露什么？
tool：
可调用动作
Resources：
可读取数据
prompt：
可复用提示模板

**第四部分：**
4. 为什么 mcp 很重要？
减少重复集成
统一接入方式
更容易替换
模型或系统
权限边界更清晰

**第五部分：**
5. 别把它和 agent、skill 混为一谈
mcp 不是 agent。
mcp 不是 skill。
mcp 是标准连接层。

**底部总结：**
有了 mcp，agent 不必为每个工具都单独学一套接法。

---

【第5张图片】
### 1. 图片文字内容提取

**标题区域：**
agent、skill、mcp 如何协同？
卡片 5/6
How They Work Together

**1. 先记住这个公式**
agent：做决策
skill：给方法
mcp：做连接
tool：真执行
memory：记经验

**2. 一个具体例子**
任务：帮我整理客户会议，并发送跟进邮件
1 agent：理解目标，选择“会后跟进 skill”
2 skill：给出步骤：读日历、提取纪要、生成邮件
3 agent 通过 mcp 连接 Calendar / Docs / Email
4 工具执行并返回结果
5 agent：检查结果，必要时补充或重试

**3. 协同后的好处**
更容易扩展能力
更容易复用经验
更容易标准化接入
更容易持续迭代

**4. 常见误区**
把 skill 当成 tool
把 mcp 当成 agent
只有连接，没有规划
没有权限与安全边界

**5. 一句话记住**
agent 负责想和调度，skill 负责把方法沉淀下来，mcp 负责把外部世界标准化地接进来。

---

【第6张图片】
### 1. 图片文字内容提取

**顶部标题区：**
用 openclaw 与 hermes agent 来理解
卡片 6/6
Two Real Examples
两个近期较受关注的开源 agent 例子

**板块 1：**
1. openclaw 可以这样理解
*   偏个人助理场景的 agent 平台
*   可通过聊天渠道与 agent 交互，处理邮件、日历、文件、网页等任务
*   通常会结合 memory、skill，以及工具 / mcp 接入
角色含义：agent 是主循环，skill 是具体任务做法，mcp 是接外部系统的标准通道之一。

**板块 2：**
2. hermes agent 可以这样理解
*   强调持续学习与自我改进的 agent 框架
*   运行在自己的服务器或环境中
*   强调 persistent memory、auto-generated skill
*   支持 delegates / subagents 处理复杂任务
角色含义：agent 是主体与调度者，skill 是从经验中沉淀并改进的方法，mcp 是连接外部工具与数据的接口标准。

**板块 3：**
3. 两者放在一起看
openclaw：
更像通用个人助理平台
hermes agent：
更像带学习闭环的自成长 agent

**板块 4：**
4. 真正要理解的不是名字，而是角色
agent：
负责决策与执行闭环
skill：
负责复用经验与做法
mcp：
负责标准化连接

**板块 5：**
5. 一句话总结
不管是 openclaw 还是 hermes agent，本质上都能拆成同一套角色：agent 做决策，skill 复用经验，mcp 负责连接。
（底部流程图文字）：agent -> skill -> mcp

---