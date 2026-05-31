# 学习第10篇｜ hermes自进化agent速读

## 核心内容

学习第10篇｜ hermes自进化agent速读#🤖agent #🧠memory #🛠️skill #📌技术干货猜你想搜hermes agent必备技能推荐4天前 北京

## 图文/视频要点

【图片内容转文字】
【第1张图片】
### 1. 图片文字内容提取

学习第10篇 |
🚀 hermes自
进化agent速懂

---

【第2张图片】
### 1. 图片文字内容提取

hermes agent 为什么能越用越顺？agent Loop、
memory、skill、自我复盘一次讲清。

详细笔记请见“某乎”hermes agent 架构学习报
告：......

先说结论

hermes 的亮点不是“把llm接上工具”这么简单。
它更像一个完整的 agent Runtime：负责多轮对话、
工具调用、记忆、技能沉淀、错误恢复、上下文压
缩，以及后台自我复盘。

一句话理解：

hermes 不训练模型权重，而是持续优化自己
的运行环境。

1 页

---

【第3张图片】
### 1. 图片文字内容提取

1. agent Loop 是核心大脑
hermes 的主循环在
AIAgent.run_conversation()。
它每次处理一条用户消息，但内部会跑完整闭环，基本模式是完整React模式：
User Message -> Build api Messages -> Call llm with tool
tool_calls -> Execute tool -> Append tool messages (箭头回指 Build api Messages)
text only -> Final Response
关键点：
模型不真正执行工具。
模型只是决定：用哪个工具，传什么参数。
真正的执行、校验、重试、异常恢复，都由 hermes runtime 完成。
2 页

---

【第4张图片】
**1. 图片文字内容提取：**

2. 多轮对话不是一个无限长函数
run_conversation() 处理的是一个“用户回合”。
多轮对话靠外层管理：
■ cli 通常复用同一个 AIAgent
■ Gateway 会按消息调度，并通过 session cache 尽量复用 agent
■ 历史记录存进 SessionDB
所以 hermes 的多轮连续感来自：
session_id, conversation_history, SessionDB,
memory, skill, system prompt snapshot
这就是为什么代码里有很多“恢复状态”的逻辑：
3 页

【第5张图片】
**1. 图片文字内容提取：**

当前回合可能是新 agent 实例，但它要继续旧
session。

3. messages 和 api_messages 是关键边界

hermes 里最重要的状态边界是这两个列表。

messages

这是内部真实历史，会被保存、恢复、继续使用。

它可能包含：

■ user / assistant / tool 消息

■ tool calls

■ tool results

4 页

【第6张图片】
### 1. 图片文字内容提取

■ reasoning

■ 内部恢复标记

api_messages

这是每次请求模型前临时构造的副本。

它会额外处理：

■ 注入外部 memory recall

■ 注入 plugin context

■ 插入 prefill messages

■ 添加 system prompt

■ 添加 Anthropic cache_control

■ 把内部 reasoning 转成 provider 能接受的字段

5 页

---

【第7张图片】
**1. 图片文字内容提取：**

■ 删除 provider 不接受的内部字段

一句话：
messages 是长期真实历史，api_messages
是当前 api 请求版本。

这个边界保证了 hermes 既能做临时增强，又不会污染长期会话。

4. tool 是模型“看见能力”的方式
hermes 每次调用模型时，会把启用工具的完整
schema 放到 api 的 tool 参数里。
模型看到工具说明后，决定是否返回 tool_calls 。

6 页

【第8张图片】
**1. 图片文字内容提取：**

工具链路大概是：

toolsets.py →
model_tool.get_tool_definitions() →
tool.registry → self.tool → llm api

所以：
带不带 tool，由 hermes 决定。调不调用工具，由模型决定。工具怎么执行，由 hermes 决定。

这也是 agent 架构里的核心分工：

llm 负责决策，Runtime 负责执行。

5. memory：记事实，不记流程
hermes 的记忆分两层。

7 页

***

【第9张图片】
**1. 图片文字内容提取：**

内置 MemoryStore
写入本地文件：
■ memory.md
■ USER.md
适合保存：
用户偏好，稳定事实，环境约定，工具 quirks
不适合保存：
一次性任务进度，PR 号 / commit hash，临时状态，7
天后就会过期的信息
内置 memory 不是向量检索，而是小而精的 curated
memory，会整体注入后续 system prompt。
外部 memory Provider
外部 provider 才可能做语义检索、远程记忆库、用
8 页

【第10张图片】
**1. 图片文字内容提取：**

户画像等能力。

但 hermes 很克制：外部 recall 不进 system
prompt，而是临时注入当前 user message，避免破
坏 prefix cache。

6. skill：真正的程序性记忆

如果说 memory 记“事实”，那 skill 记“怎么做”。

hermes 通过 skill_manage 把经验沉淀成技能包：
skill.md, references/, templates/, scripts/

适合保存：

9 页

***

【第11张图片】
**1. 提取图片中的所有文字内容**

调试流程，常见坑，验证步骤，项目工作流，可复用脚本，
模板配置

这才是 hermes 自进化最关键的一层：

把一次任务里学到的做法，变成未来可复用的
能力。

7. Prefix Cache：为了省钱和提速

Anthropic / OpenRouter 的 prefix cache 不是
embedding 缓存。
更接近：

服务端保存模型读完某段前缀后的内部可续算
状态。

10 页

【第12张图片】
以下是图片的文字内容提取及视觉描述：

### 1. 文字内容提取

hermes 会给： system prompt 和 最近 3 条非
system 消息，打 cache_control 标记。

这样下次请求如果前缀没变，服务端可以复用已计算
状态，不用从第一个 token 重新算。

所以 hermes 很在意稳定 prefix：

■ system prompt 尽量不变

■ plugin context 不写进 system prompt

■ memory recall 不写进 system prompt

■ 临时内容只进 api_messages

目标很现实：

降低 token 成本，提高多轮对话速度。

11 页

---

【第13张图片】
### 1. 图片文字内容提取

**标题与正文：**
8. 自进化闭环：hermes 怎么越用越顺
hermes 的“自进化”不是在线训练模型，而是 runtime-level learning loop。

**流程图内容（从上至下，从左至右）：**
- 主任务执行
- 发现偏好/坑点/流程
- 最终回答返回用户
- 主 agent 可直接调用 memory/skill_manage
- 后台 self-improvement review
- create/patch skill
- 写 USER.md / memory.md
- skill_usage telemetry
- 后续会话加载
- Curator 整理 agent-created skill

**页码：**
12 页

---

【第14张图片】
以下是图片中的文字内容提取及视觉内容描述：

### 1. 文字内容提取

一句话：

hermes 不是训练模型本身，而是在训练自己的上下文环境。

9. Background Review：后台复盘器

run_conversation() 结束后，如果满足条件，会触发 _spawn_background_review()。

它会 fork 一个后台 agent：

■ 使用相同模型和 provider

■ 只启用 memory 和 skill

■ 不修改主对话历史

13 页

---

【第15张图片】
### 1. 图片文字内容提取

■ 不阻塞用户回答

■ 复盘刚才的 conversation snapshot

这个设计很聪明：

用户任务优先，自我改进后台做。

既不拖慢主任务，也避免自我复盘污染当前对话。

10. Curator: 防止技能库变垃圾场

如果 agent 一直创建 skill，迟早会重复、过期、膨胀。

所以 hermes 有 Curator 机制。

Curator 负责：

14 页

---

【第16张图片】
### 1. 图片文字内容提取

■ 维护 agent-created skill

■ 标记 stale

■ archive 长期不用的技能

■ 合并 / patch 重叠技能

■ 不自动删除

■ pinned skill 不碰

■ 用户创建的 skill 不碰

这背后有 provenance 机制：

■ 用户要求创建的 skill 属于用户

■ 后台 review 创建的 skill 属于 agent-created

15 页

---

【第17张图片】
**1. 图片文字内容提取：**

Curator 只管理 agent-created skill
这保证了一个边界：
agent 可以整理自己沉淀的东西，但不能随便动用户资产。
最后记住这张图
hermes 的自进化不是玄学，而是这条工程链路：
任务执行 → 发现经验 → 写入 memory / skill → 后台复盘 → Curator 维护 → 后续会话加载 → 行为变好
真正值得借鉴的是它的分层：
16 页

【第18张图片】
### 1. 图片文字内容提取

■ agent Loop 负责执行
■ tool 负责行动
■ memory 负责事实
■ skill 负责流程
■ SessionDB 负责历史
■ Prefix Cache 负责成本
■ Background Review 负责复盘
■ Curator 负责长期维护

17 页

---