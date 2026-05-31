# 吴恩达的hermes agent真的讲的太全面了！

## 图文/视频要点

【图片内容转文字】
【第1张图片】
**1. 图片文字内容提取：**

ByteDance
字节跳动
吴恩达的
hermes agent
是我看过最好的教程
全程干货无废话

【第2张图片】
**1. 图片文字内容提取**

**顶部导航栏及状态栏：**
飞书云文档
... > hermes agent 官方入...
已经保存到云端
分享
NS

**左侧侧边栏（目录区域）：**
AI产品经理知识库
互联网公开
搜索
问问知识库
目录
AI agent全集
llmllm
llm技术
llm基础
skill专栏
Open Claw
Claude Code
Claude code安装使用
Claude Code源码解析
Claude Code 本地可运行版...
产品经理Claude Code工作流
hermes agent 官方入门指南
第一章：hermes agent...
第二章：hermes agent...
第三章：Hermse agent...
第四章：hermes agent...
第五章：hermes agent...
第六章：hermes agent...
第七章：Learning Pat
安卓系统上使用Termux...
hermes agent更新与卸载（注：底部文字被部分遮挡）

**右侧正文区域：**
hermes agent 官方入门指南
hermes-agent
Quickstart 快速入门
This guide walks you through installing hermes agent, setting up a provider, and having your first conversation.
By the end, you'll know the key features and how to explore further.
这份指南将带你完成 hermes agent 的安装、服务提供商配置，并开启你的首次对话。读完后，你将了解其核心功能以及后续探索方法。
Install hermes agent
Run the one-line installer:
运行一键安装命令：
代码块
1 # Linux / macOS / WSL2 / Android (Termux)
2 curl -fsSL https://raw.githubusercontent.com/h
Android / Termux
If you're installing on a phone, see the dedicated Termux guide for the tested manual path, supported extras, and current Android-specific limitations.
如果你是在手机上进行安装，请参阅专门的Termux指南，其中包含经过测试的手动安装方法、支持的附加功能以及当前针对Android系统的特定限制。

---

【第3张图片】
### 1. 图片文字内容提取

**顶部导航栏及左侧边栏：**
*   飞书云文档
*   AI产品经理知识库
*   互联网公开
*   搜索
*   问问知识库
*   目录 +
*   AI agent全集
*   llmllm
    *   llm技术
    *   llm基础
    *   skill专栏
    *   Open Claw
    *   Claude Code
    *   Claude code安装使用
    *   Claude Code源码解析
    *   Claude Code 本地可运行版...
    *   产品经理Claude Code工作流
    *   hermes agent 官方入门指南
        *   第一章：hermes agent...
        *   第二章：hermes agent...
        *   第三章：Her mse agent...
        *   第四章：hermes agent...
        *   第五章：hermes agent...
        *   第六章：hermes agent...
        *   第七章：Learning Pat
        *   安卓系统上使用Termux...
        *   hermes agent更新与前瞻

**右侧主文档区域：**
*   ... > 第一章：hermes agent...
*   最近修改：几秒前
*   分享
*   第一章：hermes agent 概述
*   hermes agent 具备丰富的功能，远远超越了基本的聊天功能。从持久记忆和文件感知上下文文到浏览器自动化和语音对话，这些功能共同作用，使 hermes 成为一个强大的自主助手
*   [嵌入图片内的文字]
    *   hermes agent 教室
    *   v0.7.0 2024年4月
    *   hermes agent
    *   从入门到精通
    *   第一个出“就带围墙的”AI agent
    *   Nous Research 开源框架实战指南
    *   它不是一个 agent 工具
*   核心
*   工具与工具集 — 工具是扩展代理能力的功能。它们被组织成逻辑工具集，可按平台启用或禁用，涵盖网络搜索、终端执行、文件编辑、内存、委托等。
*   技能系统 — 按需知识文档，代理可在需要时加载。技能遵循渐进式披露模式，以尽量减少令牌使用，并与 agentskills.io 开放标准兼容。
*   持久内存 — 有界的、经过整理的内存，可在会话之间持久存在。hermes 会记住你的偏好、项目、环境以及通过和学到的东西。 memory.mdUSER.md
*   上下文文件 — hermes会自动发现并加载项目上下文文件（.hermes.md、agent.md、Claude.md、SOUL.md、cursorrules），这些文件决定了它在您项目中的行为方式。 .hermes.md、agent.md、Claude.md、SOUL.md、cursorrules

---

【第4张图片】
**1. 图片文字内容提取**

**左侧侧边栏：**
飞书云文档
AI产品经理知识库
互联网公开
搜索
问问知识库
目录
AI agent全集
llmllm
llm技术
llm基础
skill专栏
Open Claw
Claude Code
Claude code安装使用
Claude Code源码解析
Claude Code 本地可运行版...
产品经理Claude Code工作流
hermes agent 官方入门指南
第一章：hermes agent...
第二章：hermes agent...
第三章：Hermse agent...
第四章：hermes agent...
第五章：hermes agent...
第六章：hermes agent...
第七章：Learning Pat
安卓系统上使用Termux...
hermes agent更新与卸载

**右侧主内容区顶部导航：**
... > 第二章：hermes agent... 外 分享 ... NS
已经保存到云端

**右侧正文内容：**
第二章：hermes agent 安装
安装
使用单行安装程序在两分钟内启动并运行 hermes agent，或按照手动步骤进行完全控制。
快速安装
Linux / macOS / WSL2
代码块
1 curl -fsSL https://raw.githubusercontent.com/No
安卓 / Termux
现在，hermes也提供了一个支持Termux的安装路径：
代码块
1 curl -fsSL https://raw.githubusercontent.com/No
安装程序会自动检测Termux并切换到经过测试的安卓流程：
• 使用 Termux 软件包 来处理系统依赖项（ git 、 Python 、 Node.js 、 ripgrep 、 ffmpeg 、构建工具）
• 创建虚拟环境与 Python-m venv
• 自动导出 ANDROID_api_LEVEL 用于 Android wheel 构建
• 安装一个精心挑选的 [termux] 额外组件，使用 pip
• 默认跳过未经测试的浏览器/WhatsApp引导程序

---

【第5张图片】
**1. 图片文字内容提取：**

**顶部栏与侧边栏顶部：**
飞书云文档
... > 第四章: hermes agent——Persistent Mem...
已经保存到云端
分享
AI产品经理知识库
互联网公开
Q 搜索
问问知识库

**左侧目录栏：**
目录 +
AI agent全集
llmllm
llm技术
llm基础
skill专栏
Open Claw
Claude Code
Claude Code安装使用
Claude Code源码解析
Claude Code 本地可运行版...
产品经理Claude Code工作流
hermes agent 官方入门指南
第一章: hermes agent...
第二章: hermes agent...
第三章: Hermse agent...
第四章: hermes agent...
第五章: hermes agent...
第六章: hermes agent...
第七章: Learning Pat
安卓系统上使用Termux...
hermes agent更新与前瞻（部分遮挡）

**右侧正文内容：**
第四章: hermes agent
——Persistent memory

hermes agent拥有有界的、经过整理的记忆，这些记忆会在不同会话中持续存在。这使得能够记住你的偏好、你的项目、你的环境以及它所学过的东西。

工作原理
代理的记忆由两个文件组成：

[表格内容]
文件 | 目的
memory.md | 代理的个人笔记——环境、所学知识
用户手册 | 用户资料 — 您的偏好、期望

两者都存储在系统提示中，并在会话开始时作为冻结快照注入系统提示。代理通过工具管理自己的内存——它可以添加、替换或删除条目。 ~/.hermes/memories/memory

信息
字符限制有助于集中内存。当内存满时，代理会合并或替换条目，以便为新信息腾出空间。

记忆如何在系统提示中呈现
在每个会话开始时，内存条目会从磁盘加载，并作为一个固定块渲染到系统提示中：

代码块
1 memory (your personal notes) [67% - 1,474/2,20...
2
3 User's project is a Rust web service at ~/code/...
4

---

【第6张图片】
### 1. 图片文字内容提取

**顶部导航栏与侧边栏：**
*   飞书云文档
*   第七章: Learning...
*   外
*   分享
*   NS
*   AI产品经理知识库
*   互联网公开
*   搜索
*   问问知识库
*   目录
*   llm基础
*   skill专栏
*   Open Claw
*   Claude Code
*   Claude code安装使用
*   Claude Code源码解析
*   Claude Code 本地可运行版...
*   产品经理Claude Code工作流
*   hermes agent 官方入门指南
    *   第一章: hermes agent...
    *   第二章: hermes agent...
    *   第三章: Hermse agent...
    *   第四章: hermes agent...
    *   第五章: hermes agent...
    *   第六章: hermes agent...
    *   第七章: Learning Pat
    *   安卓系统上使用Termux...
    *   hermes agent更新与卸载
*   Obsidian从零基础到精通学...
*   AI实战项目与实践
*   产品经理技术进阶

**右侧正文内容：**
*   **标题：** 第七章：Learning Pat
*   **正文段落：** hermes agent 功能多样，包括 cli 助手、Telegram/Discord 机器人、任务自动化、强化学习训练等。本页面将根据你的经验水平和目标，帮助你确定从何处入手以及阅读哪些内容。
*   **小标题：** 从这里开始
*   **正文段落：** 如果您尚未安装 hermes agent，请先查看 安装指南，然后按照 快速入门 进行操作。以下所有内容均假定您已成功安装。
*   **大标题：** 如何使用本页面
*   **列表内容：**
    *   了解自己的水平？ 跳转到 经验等级表，并按照您所在等级的阅读顺序进行。
    *   有特定目标？ 跳转到 按用例 并找到匹配的场景。
    *   只是随便看看？ 查看 主要特性 表，快速概览 hermes agent 的所有功能。
*   **大标题：** 按经验水平
*   **表格表头：** 级别 | 目标 | 推荐（部分显示）

---