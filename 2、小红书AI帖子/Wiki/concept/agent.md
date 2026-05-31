---
type: concept
name: Agent
frequency_concept: 107
frequency_entity: 27
frequency_total: 134
coverage: "111.5%"
level: "🔥🔥🔥 极高 (知识库第一核心概念)"
source-count: 72
last-updated: 2026-05-31
---

# Agent（智能体）

> ⭐ 这是本知识库中**出现频次最高**的概念，在 96 篇文章中出现了 **107 次**作为关联概念 + **27 次**作为相关实体，合计 **134 次**。

## 核心定义

**Agent（智能体）** 是 AI 自主拆解任务、调用工具、循环修正结果的工作模式，不是具体产品，而是设计范式。Agent 是 AI 系统的最高层级决策调度中心，具备以下核心能力：

1. **目标理解** — 理解用户意图，将模糊需求转化为可执行任务
2. **任务规划** — 将复杂目标拆解为子任务序列
3. **工具调用** — 主动选择并调用外部工具（API、数据库、文件系统等）
4. **反思纠错** — 执行过程中自我评估，发现错误后自动修正
5. **记忆管理** — 持久化和召回上下文信息，避免重复劳动

## 频次统计

| 维度 | 次数 | 说明 |
|------|:----:|------|
| 关联概念 | 107 | 在「💡 关联概念」中出现 |
| 相关实体 | 27 | 在「🔗 相关实体」中出现 |
| **合计** | **134** | 知识库 TOP 1 |

- **覆盖率**: 111.5% 的概念文章涉及 Agent
- **热度等级**: 🔥🔥🔥 极高

## 在知识库中的定位

Agent 是连接所有其他概念和实体的**中枢**：

```
        ┌──────────────┐
        │    Agent     │ ← 决策调度中心
        └──────┬───────┘
    ┌──────────┼──────────┐
    ▼          ▼          ▼
  Skill      MCP       Tool
 (能力)    (协议)    (执行)
    │          │          │
    └──────────┼──────────┘
               ▼
            LLM
          (基座引擎)
```

### 与核心概念的关系

| 概念 | 关系 | 频次 |
|------|------|:----:|
| LLM | Agent 的底层引擎 | 53 |
| Skill | Agent 的可复用能力单元 | 35 |
| MCP | Agent 连接外部工具的标准协议 | 35 |
| Prompt | Agent 与 LLM 交互的指令方式 | 22 |
| 工具调用 | Agent 核心执行能力 | 19 |
| Memory | Agent 持久化记忆能力 | 4 |
| Workflow | Agent 的任务编排方式 | 8 |

### 与核心实体的关系

| 实体 | 关系 | 频次 |
|------|------|:----:|
| Claude | Anthropic 的 Agent 产品 | 46 |
| OpenClaw | 开源 Agent 运行平台 | 42 |
| Hermes | 自进化 Agent 框架 | 36 |

## 别名

- 智能体
- agents

## 三层能力进化路径

Agent 不是一蹴而就的，而是从简单到复杂逐步演进的：

1. **Prompt 阶段** — 单次提问，结果不稳定，不可复用
2. **Skill 阶段** — 将优质 Prompt 固化为可复用模板
3. **Agent 阶段** — 组合多个 Skill，形成自动化闭环任务链

```
Prompt ──→ Skill ──→ Agent
(单点)     (可复用)    (自动化闭环)
```

## 6 层架构中的 Agent

Agent 在 6 层 AI 架构中处于最顶层：

```
Layer 6: Agent      ← 自主决策系统 (最高层)
Layer 5: MCP        ← 统一连接协议
Layer 4: Plugin     ← 接口封装
Layer 3: Tool       ← 外部功能执行
Layer 2: Skill      ← 能力单元
Layer 1: Prompt     ← 文本指令 (最底层)
```

## 相关文章 (72 篇)

- [[source/2026 普通人怎么选 AI Agent？]]
- [[source/2026学AI Agent顺序一定要对！存一下吧]]
- [[source/28天agent开发学习计划]]
- [[source/3分钟搞懂Agent、MCP、Skills等5个概念的区别]]
- [[source/6层架构讲透 AI Agent 能力边界]]
- [[source/AI Agent首发6小时破百万,我们做对了什么]]
- [[source/AI产品经理面试情景题：如何设计一个Agent？]]
- [[source/AI时代已没有八股文了，Agent&Harness面经]]
- [[source/Agent 才 1 岁多，市场已经要求 5 年以上经]]
- [[source/Agent、Skill、MCP 是什么？如何协同工作？]]
- [[source/Agent搭建_超详细流程，存一下吧]]
- [[source/Hermes Agent]]
- [[source/Hermes Agent 和 OpenClaw，到底该怎么选]]
- [[source/Hermes Agent动态播报26_05_20]]
- [[source/Hermes Agent如何做的记忆，一篇就够了]]
- [[source/Hermes Agent是什么？龙虾没养明白又来养马]]
- [[source/Hermes agent生产化部署实战]]
- [[source/Hermes-Agent真香，小龙虾再见]]
- [[source/LLM、Agent、MCP、Skill的关系，看完就懂了]]
- [[source/Prompt → Skill → Agent：AI能力进化路径]]
- [[source/一个视频讲透 Harmes Agent 面试问题]]
- [[source/下一个风口：AI Agent]]
- [[source/你的Agent为什么这么贵？]]
- [[source/卧槽，agent给我找了一份10万美金的工作]]
- [[source/吴恩达的Hermes Agent真的讲的太全面了！]]
- [[source/在中国无数电脑上，大家都装过agent，它叫]]
- [[source/学习第10篇｜ Hermes自进化Agent速读]]
- [[source/带你们感受下30K大厂Agent的工作强度。]]
- [[source/帮中型公司落地agent，分享下踩的坑]]
- [[source/我愿称之为Agent最伟大的网站！]]
- [[source/我让 Hermes Agent 接管了全屋的智能家居]]
- [[source/最近爆火的Hermes agent又是个啥？]]
- [[source/每日分享 _ 什么是Agent？]]
- [[source/逼自己学完这43页MCP你的Agent就很牛了！]]
- [[source/非程序员_一步步安装 hermes agent 教程]]
- [[source/面试官问我，如何区别 workflow 和 agent]]

### 其他涉及 Agent 的文章

- [[source/15 个 Hermes 进阶功能]]
- [[source/1小时搞定Win10安装OpenClaw接入MiniMax✨]]
- [[source/2026靠这10个AI技能，拉开差距]]
- [[source/40分钟学会Codex！“零基础”终级教程〜]]
- [[source/4个宝藏MCP网站，免费开源量大管饱]]
- [[source/AI的七层关系，你搞懂了几层？]]
- [[source/Claude Code 零基础终极教程！]]
- [[source/Codex 架构配置，存一下吧]]
- [[source/Hermes 更新，终于把多智能体协作搞出来了]]
- [[source/Hermes 终于有桌面端了。]]
- [[source/Hermes 高阶玩家都在装的8个skill]]
- [[source/MCP陨落]]
- [[source/OpenClaw养虾一个月总结：必装的16个Skills]]
- [[source/OpenClaw养龙虾 _ 保姆级教程🦞]]
- [[source/OpenClaw玩了一个月，推荐7个龙虾顶级用法]]
- [[source/hermes 根本不像网上那些博主吹嘘的厉害]]
- [[source/【技能信息】OpenClaw与Hermes 如何选？]]
- [[source/一个视频搞懂OpenClaw！]]
- [[source/一天吃透AI的七层关系，全链路拆解剖析]]
- [[source/为什么突然没人提龙虾🦞了？]]

> ... 还有 16 篇

## 关联关系

> 本文档由数据分析自动生成。Agent 是本知识库中出现频次最高的核心概念，
> 几乎每篇文章都直接或间接与 Agent 相关。
