# llm、agent、mcp、skill的关系，看完就懂了

## 图文/视频要点

【图片内容转文字】
【第1张图片】
以下是图片中的文字内容及视觉内容描述：

### 1. 图片文字内容提取

**标题部分：**
一张图看懂llm、agent、
skill、mcp四者关系

**左侧核心概念框（从上到下）：**
*   **橙色框：**
    llm
    llm(大脑)
*   **蓝色框：**
    agent
    员工本体+循环逻辑
*   **绿色框：**
    skill
    员工手册+专业能力
*   **紫色框：**
    mcp
    公司IT系统+设备接口

**流程连接线上的文字：**
*   （llm指向右侧）：你只用llm
*   （agent指向右侧）：用agent + skill
*   （skill下方连接线）：再加上 mcp

**右侧应用场景框（从上到下）：**
*   **右上角框：**
    聊天机器人
    @轻松学AIllm
*   **右中框：**
    个人自动化
    助理
*   **右下大框：**
    企业级、生产级、可规模化
    的AI系统

---

【第2张图片】
### 1. 图片文字内容提取

**四者的定义：**

**1. llm（llm）**
定义：一种基于海量文本数据训练的深度学习模型（通常基于Transformer架构），核心能力是理解自然语言并生成连贯、合理的文本。它不仅能够回答问题、翻译、总结，还能进行逻辑推理、代码生成等复杂任务。
本质：一个强大的“文本处理与推理引擎”，但本身不具备主动执行外部动作的能力（只输出文本）。

**2. agent（智能代理）**
定义：一个能够自主感知环境、进行规划、做出决策并执行动作的软件系统。
在AI领域，agent通常以llm（llm）为核心，但额外具备记忆、工具调用、任务分解、循环执行（思考-行动-观察）等能力，从而完成用户指定的复杂目标。
本质：一个“自主任务执行器”，它调度llm、skill和外部资源，像人类一样分步完成工作。

**3. skill（技能）**
定义：agent可以调用的原子化功能模块，代表一个具体的、可执行的操作能力。
例如“搜索网页”、“发送邮件”、“计算数学表达式”、“读写文件”等。每个Skil常是实现特定功能的函数或api封装，agent根据任务需求动态选择并调用它们。
本质：agent的“手脚”——具体能力的实现单元，不包含决策逻辑。

**4. mcp（Model context protocol，模型上下文协议）**
定义：由Anthropic公司提出并开源的一个标准化开放协议，用于AI应用（尤其是agent）与外部数据源、工具、服务之间进行统一的连接、发现和调用。它定义了工具的描述格式、请求/响应模式、资源访问方式等，使得开发者可以按照同一标准暴露skill或获取数据，实现“即插即用”。
本质：一个“USB接口标准”——让skill和外部资源能够被agent以统一、可扩展的方式接入，避免为每个工具编写定制代码。

---

【第3张图片】
**1. 图片文字内容提取**

**顶部标题与正文：**
用一个通俗易懂的例子解释

想象一家智能餐厅：
llm:餐厅的总厨。他很聪明，能理解客人想吃什么、分析现有食材、制定烹饪步骤。但他不亲自去搬货、切菜、洗碗。

agent:餐厅经理。他负责接收订单，拆解任务("先备菜，再烹饪，最后上菜")，并调度人手完成。他会判断何时调用哪个技能，处理异常(比如"没青菜了，建议换菠菜")。

skill:具体岗位技能。比如“切菜技能”、“翻炒技能”、“摆盘技能”。它们是具体的、可执行的能力模块。

mcp:标准化的设备接口协议(比如USB接口标准)。它规定了"切菜机如何接入厨房总线"、"洗碗机如何接收指令"。任何符合该协议的设备都能即插即用。

**底部四个卡片内容（从左至右）：**

*   **卡片一：**
    *   llm
    *   (总厨)
    *   理解客人需求、分析食材、制定步骤 (不执行具体操作)

*   **卡片二：**
    *   agent
    *   (经理)
    *   接收订单、拆解任务、调度人手、处理异常

*   **卡片三：**
    *   skill
    *   (岗位技能)
    *   切菜技能
    *   翻炒技能
    *   摆盘技能

*   **卡片四：**
    *   mcp
    *   (设备接口协议)
    *   标准化协议，设备即插即用

---

【第4张图片】
### 1. 图片文字内容提取

**标题**：
四者的技术关系（层次图）

**流程图文本**：
*   用户请求
*   agent 代理
*   推理结果指导
*   llm llm（规划与决策）
*   需要执行什么？
*   skill 技能
*   推理结果指导
*   mcp 协议
*   外部工具/数据源（如数据库、api、文件系统）
*   使用内置能力
*   skill 技能
*   （如计算、搜索、代码运行）
*   原子能力实现（如计算、搜索、代码运行）

---

【第5张图片】
### 1. 图片文字内容提取

**实战训练：用LangChain实现一个简单的agent**

**1. LangChain agent核心架构解析**

1.1 整体架构设计

LangChain agent的核心思想是将llm作为推理引擎，通过工具调用实现与外部系统的交互。下面是完整的架构图：

[流程图文字]
用户输入
agent执行器
llm推理引擎
需要工具调用？
是
工具选择器
工具1-搜索
工具2-计算
工具3-api调用
自定义工具
工具执行结果
结果整合
任务完成？
是
最终输出
否
否
直接回答

1.2 核心组件功能对比

---

【第6张图片】
### 1. 图片文字内容提取

**左侧导航栏：**
<<
LangChain智能...
摘要
1. LangChain agent...
2. 环境配置与依赖安装
3. 核心agent开发实战
4. 工具调用流程优化
5. 企业级部署架构
6. 性能优化与监控
7. 企业级应用案例
8. 成本效益分析
9. 安全性与合规考虑
10. 测评体系与质量保证
总结
参考文档：

**右侧主要内容区：**

**标题：**
1. LangChain agent核心架构解析

**小节 1.1：**
1.1 整体架构设计
LangChain agent的核心思想是将llm作为推理引擎，通过工具调用实现与外部系统的交互。下面是完整的架构图：

**流程图内容（从上至下，从左至右）：**
用户输入
agent执行器
llm推理引擎
需要工具调用？
是（箭头指向下方）
否（箭头指向右侧）
工具选择器
工具1-搜索
工具2-计算
工具3-api调用
自定义工具
工具执行结果
结果整合
任务完成？
是（箭头指向下方）
否（箭头指向上方回到llm推理引擎）
直接回答
最终输出

**小节 1.2：**
1.2 核心组件功能对比

**表格内容：**
| 组件类型 | 功能特性 | 适用场景 | 性能特点 |
| :--- | :--- | :--- | :--- |
| React agent | 推理+行动循环 | 复杂任务分解 | 高准确率，中等速度 |
| Plan-Execute agent | 先规划后执行 | 多步骤工作流 | 高效率，适合长任务 |
| tool Calling agent | 直接工具调用 | 简单工具使用 | 高速度，低延迟 |
| Conversational agent | 对话式交互 | 客服场景 | 高交互性 |

**底部内容：**
2. 环境配置与依赖安装
2.1 环境准备
代码块

---

【第7张图片】
**1. 图片文字内容提取**

<<
LangChain智能...
摘要
1. LangChain agent...
2. 环境配置与依赖安装
3. 核心agent开发实战
4. 工具调用流程优化
5. 企业级部署架构
6. 性能优化与监控
7. 企业级应用案例
8. 成本效益分析
9. 安全性与合规考虑
10. 测评体系与质量保证
总结
参考文档:

2. 环境配置与依赖安装
2.1 环境准备

代码块
1   LangChain==0.1.0
2   LangChain-OpenAI==0.0.5
3   LangChain-community==0.0.10
4   Python-dotenv==1.0.0
5   fastapi==0.104.1
6   uvicorn==0.24.0
7   redis==5.0.1
8   sqlalchemy==2.0.23

代码块
1   import os
2   from dotenv import load_dotenv
3
4   # 加载环境变量
5   load_dotenv()
6
7   class Config:
8       """agent配置管理类"""
9
10      # OpenAI配置
11      OpenAI_api_KEY = os.getenv("OpenAI_api_KEY")
12      OpenAI_api_BASE = os.getenv("OpenAI_api_BASE",
    "https://api.OpenAI.com/v1")
13
14      # 模型配置
15      llm_MODEL = os.getenv("llm_MODEL", "gpt-4-
    turbo")
16      llm_TEMPERATURE =
    float(os.getenv("llm_TEMPERATURE", "0.1"))
17      MAX_token = int(os.getenv("MAX_token",
    "2048"))
18
19      # agent配置
20      MAX_ITERATIONS =
    int(os.getenv("MAX_ITERATIONS", "10"))
21      agent_TIMEOUT = int(os.getenv("agent_TIMEOUT",
    "300"))
22

【第8张图片】
### 1. 图片文字内容提取

**左侧导航栏：**
<<
LangChain智能...
摘要
1. LangChain agent...
2. 环境配置与依赖安装
3. 核心agent开发实战
4. 工具调用流程优化
5. 企业级部署架构
6. 性能优化与监控
7. 企业级应用案例
8. 成本效益分析
9. 安全性与合规考虑
10. 测评体系与质量保证
总结
参考文档:

**右侧主要内容区：**
3. 核心agent开发实战
3.1 基础agent框架构建

**代码块内容：**
代码块
1   from LangChain.agent import initialize_agent,
    AgentType
2   from LangChain_OpenAI import ChatOpenAI
3   from LangChain.tool import tool
4   from LangChain.memory import
    ConversationBufferWindowMemory
5   from LangChain.callbacks import
    StdOutCallbackHandler
6   import logging
7   from typing import List, Dict, Any
8
9   class EnterpriseAgent:
10      """企业级LangChain agent核心类"""
11
12      def __init__(self, config: Config):
13          """
14          初始化agent
15          Args:
16              config: 配置对象
17          """
18          self.config = config
19          self.llm = self._initialize_llm()
20          self.memory = self._initialize_memory()
21          self.tool = []
22          self.agent = None
23          self.logger = self._setup_logger()
24
25      def _initialize_llm(self) -> ChatOpenAI:
26          """初始化llm"""
27          return ChatOpenAI(
28              model=self.config.llm_MODEL,
29              temperature=self.config.llm_TEMPERATURE,
30              max_token=self.config.MAX_token,
31
    OpenAI_api_key=self.config.OpenAI_api_KEY,
32
    OpenAI_api_base=self.config.OpenAI_api_BASE
33          )
34
35      def initialize memory(self) ->

*(注：第35行文字显示不完整，且"initialize"与"memory"之间似有空格或下划线显示不清)*

---

【第9张图片】
**1. 图片文字内容提取**

**左侧导航栏：**
<<
LangChain智能...
摘要
1. LangChain agent...
2. 环境配置与依赖安装
3. 核心agent开发实战
4. 工具调用流程优化
5. 企业级部署架构
6. 性能优化与监控
7. 企业级应用案例
8. 成本效益分析
9. 安全性与合规考虑
10. 测评体系与质量保证
总结
参考文档：

**右侧主要内容区：**
4. 工具调用流程优化
4.1 工具调用流程图

**流程图中的文字（从上至下）：**
用户查询
意图识别
需要工具？
（分支：否）-> 直接llm回答
（分支：是）-> 工具选择
参数提取
工具执行
执行成功？
（分支：否）-> 错误处理 -> 降级策略
（分支：是）-> 结果验证 -> 结果整合 -> 需要更多工具？
（分支：是）-> （回到工具选择）
（分支：否）-> 生成最终回答
（汇聚点）-> 生成最终回答
返回结果
工具调用流程图

4.2 智能工具选择器
代码块
1 from typing import List, Dict, Any, Optional
2 from LangChain.schema import BaseMessage
3 from LangChain_OpenAI import ChatOpenAI
4 import json
5
6 class IntelligentToolSelector:

【第10张图片】
**1. 图片文字内容提取**

**左侧导航栏：**
<<
LangChain智能...
摘要
1. LangChain agent...
2. 环境配置与依赖安装
3. 核心agent开发实战
4. 工具调用流程优化
5. 企业级部署架构
6. 性能优化与监控
7. 企业级应用案例
8. 成本效益分析
9. 安全性与合规考虑
10. 测评体系与质量保证
总结
参考文档：

**右侧主要内容：**
5. 企业级部署架构
5.1 部署架构图

**架构图内文字：**
用户请求
负载均衡层
Nginx负载均衡器
应用层
agent实例3
agent实例2
agent实例1
模型服务
本地模型服务
OpenAI api
监控层
ELK Stack
Prometheus
Grafana
数据库层
PostgreSQL
向量数据库
缓存层
Redis集群
部署架构图

5.2 容器化部署配置

**代码块内容：**
代码块
1 FROM Python:3.11-slim
2
3 # 设置工作目录
4 WORKDIR /app
5
6 # 安装系统依赖
7 RUN apt-get update && apt-get install -y \
8 gcc \
9 g++ \
10 && rm -rf /var/lib/apt/lists/*
11
12 # 复制依赖文件
13 COPY requirements.txt .
14
15 # 安装Python依赖
16 RUN pip install --no-cache-dir -r requirements.txt

---