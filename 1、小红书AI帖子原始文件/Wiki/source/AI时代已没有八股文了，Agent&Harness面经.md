# AI时代已没有八股文了，Agent&harness面经

## 核心内容

AI时代已没有八股文了，Agent&harness面经前天很随意写的个人方向选择的帖子竟然爆火了，抽空整理下评论区呼声最多的AI时代这类新的岗位的面试经验，整体上算是一次我面试了5家AI native岗位（豆包、千问、阶跃、Kimi、初创）后的思考
	
整体的感受：
	
AI native的真实面试经验其实很少，但我个人最大的感受是：
	
（1）以前所谓的八股文已经基本不存在，更多的是你关于AI的经验跟思考
	
（2）手撕流程正在淡化，字节基本还是有手撕，Kimi一面有手撕，初创更多是AI Coding；从我的角度代码已经很廉价了，更多应该考察思考深度，AI的人才我更看重一个人对于AI技术迭代演进的思考
	
（3）越AI native的岗位，对你过往的AI经验要求越高，所以建议大家趁早上车进入到AI这个新的领域里
	
（4）2026年agent & harness的人才仍然非常稀缺（尤其是harness）
	
下面是经历了20轮面试之后，我认为比较重要的agent&harness的面试经验（我会写得比较简单，大家可以贴到模型让他做进一步根据概念进一步解答）
Agent 岗位面试核心考点（这个岗位问的问题基本围绕以下4个，详细的回答方向见图2）
	
(1) Agent Loop 模式
本质：PlanAct、MultiAgent、CodeAct 均源自 React Loop，区别在于协作模式。MultiAgent 常见 Pattern 包括 Agent Handoff、Agent As tool、Leader & N Workers、agent2agent。核心概念是 LoopSession 与 LoopTurn（含 Model Call + tool Call，支持 Batch），需掌握 Steer、Followup、Interrupt 及多 Turn 上下文压缩。HITL 方面需懂 Middleware 机制、StopReason 设计、PreTurn/MidTurn/PostTurn 干预点，以及 Stop-Resume 与 Hang-Wait 两种模式。
	
(2) Skill 范式
随着模型能力提升，One ReactLoop Agent × N Skill 已可替代多 Agent 路由。要点：Skill 是 Experience 的编排，支持渐进式披露、嵌套、参数化；不强绑定 Sandbox；可用伪代码 + CodeAct 增强可控性；需可评估、可自进化。
	
(3) Agent Framework
考察底层设计与优缺点：SSE 与 Stream 实现、Rollout/Trajectory 数据采集、Middleware 与 Hook 的用途。
	
(4) 评测 & 指标
Agent 是评测驱动的，需掌握：Metric 设计、Offline/Online 流程、Single Turn 与 Multi Turn 评测方法、新特性或新模型上线的评测方案。
	
由于篇幅问题，详细问题跟回答思路见图2

## 图文/视频要点

【图片内容转文字】
【第1张图片】
AI时代已经没有八股文了
Agent&harness一手面
试经验分享
豆包&千问&Kimi&阶跃&
初创独角兽

【第2张图片】
(1) Agent Loop 模式的理解
很多 JD 的要求中经常看到"熟悉 React、PlanAct、MultiAgent"，本质上是考察你是否真的做过 Agent，是否了解 Agent Loop 的流程。

1.1 对各类模式的理解与优缺点思考
• 本质思考：这些模式本质上都源自 React Loop。如果你写过 Agent，应该能明白 PlanAct、MultiAgent 甚至 CodeAct 只是建立在 React Loop 基础上的协作模式。
• 优缺点本质：所谓的优缺点，本质上就是不同协作模式之间的取舍。
• MultiAgent 常见 Pattern：
    • Agent As tool （这个就是你用coding agent的时候的subagent模式）
    • Agent Handoff
    • Leader & N Workers
    • agent2agent

1.2 Agent Loop 中的核心概念
最主要的概念是 LoopSession 与 LoopTurn 跟 LoopControl：
• LoopTurn 包含一次 Model Call 和一次 tool Call，其中 tool Call 需要注意是可以 Batch 调用的。
• LoopSession 中需要考虑如何做 Steer、Followup、Interrupt。
• LoopControl 包含ContextControl跟RunControl，但是这个不同场景不太一样，比如问你怎么做内容过滤，安全审查，StopReason有哪些，怎么处理多模态数据，怎么切换不同思考模式，业务上下文怎么加载卸载，长程任务怎么做上下文压缩的
• 面试中高频会问到：如何做内容过滤，安全审查，如何做上下文压缩。这些细节能体现一个面试者到底有没有真正写过 Agent。

1.3 Human In The Loop (HITL)
做在线 Agent 绕不过的话题，需要了解：
• 业界框架的 HITL 实现方式，必须了解 Middleware 机制。
• StopReason 如何设计。
• 干预点设计：PreTurn、MidTurn、PostTurn。
• 两种 HITL 模式：
    • Stop and Resume 模式
    • Hang & Wait for Decision 模式

(2) Skill 的理解
从观察来看，业界已经普遍接受了 Skill 范式。因此，现在的 Agent 框架不会像以前那样做很多意图识别和 Agent 路由——那些更多是模型能力不足时期的设计模式。
随着模型能力提升，One ReactLoop Agent × N Skill 的范式已经可以解决很多场景问题，不再需要拆分 Agent。
关于 Skill，需要理解以下要点：
• Skill 本质上是 Experience 的编排。
• Skill 的渐进式披露流程的加载流程是什么样的，怎么卸载？。
• Skill 遇到上下文压缩的时候，怎么办？
• Skill 可以嵌套。
• Skill 不一定要强绑定 Sandbox。
• Skill 的行动能力不只局限于 Scripts。
• Skill 的可控性可以通过伪代码 + CodeAct 来实现。
• Skill 投入生产应当是可评估的。
• Skill 是可以自进化的，怎么做skill Improvement。
• 如果你项目有关于memory的话，可能也会问到memory跟skill有什么联系。

(3) 对 Agent Framework 的理解
这个问题基本也会涉及。考察重点不只是你的 Agent 用了什么框架，更多的是看你是否了解不同框架的底层设计与优缺点。
具体需要掌握：
• SSE（Server-Sent Events）的原理，以及 Stream 怎么实现。
• 如何基于框架做 数据 Rollout 或 Trajectory。
• 一旦提到 Middleware 或 Hook，大概率会被进一步追问它们的用途。

(4) 评测 & 指标
这个问题一定会被问到，毕竟 Agent 是评测驱动的。常见考察点包括：
• 有哪些 Metric。
• Offline 和 Online 的评测流程是什么样的。
• 不同场景下使用什么评测框架。
• Single Turn 和 Multi Turn 分别如何评测。
• 新特性或新模型上线时，评测怎么做。