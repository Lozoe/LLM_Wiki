# Codex 架构配置，存一下吧

## 核心内容

Codex 架构配置，存一下吧Layer 1：记忆层（agent.md）                                                    ✨关键价值：统一命名、结构、仓库规范，让 AI 团队所有成员对齐底层规则；
💡核心作用：全局配置、项目级规则、代码规范、工程红线，是写死的团队共识；
-
Layer 2：知识层（skill/）
✨关键价值：沉淀团队最佳实践，避免重复造轮子，让 AI 按场景匹配能力；
💡核心作用：工作流提取，让 Agent 自动识别、按需调用，变得更聪明、更懂你；
-
Layer 3：护栏层（hooks/）
✨关键价值：事前拦截风险、事后留痕记录，确保 AI 操作安全可控；
💡核心作用：特定行为前后自动执行，防危险命令、自动化操作、部署通知，是安心可控的安全护栏；
-
Layer 4：委派层（subagent/）
✨关键价值：每个子agent有独立上下文窗口、自定义工具与权限，结果回传主线程，保持主线逻辑干净；
💡核心作用：子agent，独立上下文、并行执行、互不干扰，提升开发效率与质量；
-
Layer 5：分发层（plugin/）
✨关键价值：支持 NPM 包分发、版本可控，一键安装实现全队配置同步；
💡核心作用：团队统一安装，技能、规则、子agent一键同步，确保团队配置完全一致。

## 图文/视频要点

【图片内容转文字】
【第1张图片】
**1. 图片文字内容提取**

**标题部分：**
我的 Codex 架构配置

**第一部分（红色系）：**
agent.md
Layer 1 Claude.md (memory Layer)
└── Claude.md/
    ├── architecture.rules
    ├── global.md
    └── project.md

（右侧对应说明）
记忆层：全局配置，项目级规划
代码规范，工程红线，不变的团队共识
命名、结构、仓库规范；全局规则，所有项目生效；项目级配置，仅本仓库

**第二部分（黄色系）：**
skill/
Layer 2 skill (Knowledge Layer)
└── skill/
    ├── skill.md
    ├── scripts/
    └── context.md

（右侧对应说明）
知识层：工作流提取，自动识别和调用
让 Agent 更聪明，更懂你
能力描述，自动匹配；脚本与模板；按需提供上下文知识

**第三部分（绿色系）：**
Hooks/
Layer 3 Hooks (Guardrail Layer)
└── Hooks/
    ├── PreToolUse.sh
    └── PostToolUse.sh

（右侧对应说明）
护栏层：特定行为前后自动执行
防危险命令，自动化操作部署通知
执行前：拦截、校验、阻断；执行后：通知、记录、清理

**第四部分（蓝色系）：**
Subagent/
Layer 4 Subagent (Delegation Layer)
└── Subagent/
    ├── code-reviewer.md
    └── text-runner.md

（右侧对应说明）
委派层：子agent，独立上下文执行
互不干扰，提升效率与质量
独立上下文窗口；自定义工具与权限；结果回传，主线更干净

**第五部分（紫色系）：**
plugin/
Layer 5 plugin (Distribution Layer)
└── plugin/
    ├── manifest.json
    └── marketplace.url

（右侧对应说明）
分发层：团队统一安装
技能、规则、子agent完全一致
打包技能、规则、agent；NPM包分装；一键安装，全队同步

---

【第2张图片】
### 1. 图片文字内容提取

**Codex 五层架构配置笔记**

**核心定位**
Codex = 你的专属工程团队，通过 5 个核心配置、五层架构，打造高效、可控、可复用的 AI 开发团队，你是全栈指挥官。

**代码块**
1 codex init my-team
2 codex config 5x

**五层架构拆解**

**Layer 1：记忆层（agent.md/ Claude.md）**
*   **目录结构：**
    *   Claude.md/
        *   architecture.rules：架构规范定义
        *   global.md：全局规则，所有项目生效
        *   project.md：项目级配置，仅本仓库生效

💡 **关键价值：** 统一命名、结构、仓库规范，让 AI 团队所有成员对齐底层规则。
**核心作用：** 全局配置、项目级规则、代码规范、工程红线，是写死的团队共识。

**Layer 2：知识层（skill/）**
*   **目录结构：**
    *   skill/
        *   SKILL.md：能力描述，用于自动匹配场景
        *   scripts/：脚本与模板，复用最佳实践
        *   context.md：按需提供的上下文知识

---

【第3张图片】
### 1. 图片文字内容提取

**（顶部淡蓝色框内文字）**
💡 关键价值：统一命名、结构、仓库规范，让 AI 团队所有成员对齐底层规则。
核心作用：全局配置、项目级规则、代码规范、工程红线，是写死的团队共识。

**Layer 2: 知识层 (skill/)**
*   目录结构：
    *   skill/
        *   SKILL.md ：能力描述，用于自动匹配场景
        *   scripts/ ：脚本与模板，复用最佳实践
        *   context.md ：按需提供的上下文知识

**（中间淡蓝色框内文字）**
💡 关键价值：沉淀团队最佳实践，避免重复造轮子，让 AI 按场景匹配能力。
核心作用：工作流提取，让 Agent 自动识别、按需调用，变得更聪明、更懂你。

**Layer 3: 护栏层 (hooks/)**
*   目录结构：
    *   hooks/
        *   PreToolUse.sh ：执行前：拦截、校验、阻断
        *   PostToolUse.sh ：执行后：通知、记录、清理
        *   SessionStart.sh ：会话初始化脚本

**（下方淡蓝色框内文字）**
💡 关键价值：事前拦截风险、事后留痕记录，确保 AI 操作安全可控。
核心作用：特定行为前后自动执行，防危险命令、自动化操作、部署通知，是安心可控的安全护栏。

**Layer 4: 委派层 (subagent/)**

---

【第4张图片】
以下是针对该图片的详细分析：

### 1. 图片文字内容提取

**Layer 4: 委派层 (subagent/)**
*   **目录结构：**
    *   subagent/
        *   code-reviewer.md : 代码评审子agent
        *   test-runner.md : 测试执行子agent
        *   explorer.md : 项目探索子agent

> **关键价值：** 每个子agent有独立上下文窗口、自定义工具与权限，结果回传主线程，保持主线逻辑干净。
> **核心作用：** 子agent，独立上下文、并行执行、互不干扰，提升开发效率与质量。

**Layer 5: 分发层 (plugin/)**
*   **目录结构：**
    *   plugin/
        *   manifest.json : 插件配置清单
        *   marketplace.url : 插件市场地址
        *   team.install : 团队一键安装脚本

> **关键价值：** 支持 NPM 包分发、版本可控，一键安装实现全队配置同步。
> **核心作用：** 团队统一安装，技能、规则、子agent一键同步，确保团队配置完全一致。

**架构流转逻辑**
agent.md（定规则）→ skill/（给能力）→ hooks/（保安全）
→ subagent/（做分工）→ plugin/（全团队）

@ Bella的AI产品进阶

---

## 有价值的补充讨论

- 你可以把它理解成：Codex 的五层架构是一套现成的“团队管理手册”，而 Claude Code 更像一个“可自定义的工程框架”，你需要自己搭出类似的层。 【Claude Code 的核心配置层】 Claude Code 最核心的配置文件是 Claude.md，它承担了类似 Codex 记忆层和部分知识层的作用。 记忆与规则层（类似 agent.md） Claude.md 是你的项目说明书，用来定义项目结构、代码规范、命名约定和全局规则。 你还可以在项目根目录下创建 skill/ 文件夹，存放可复用的工作流模板，这和 Codex 的知识层逻辑一致。 安全与执行层（类似 Hooks） Claude Code 本身具备工具调用能力，你可以通过编写脚本或配置规则，在执行危险命令前进行拦截和校验。 它的“护栏”更多依赖于你给它的指令和上下文治理，而不是像 Codex 那样有固定的 hooks/ 目录结构。 分工与协作层（类似 Subagent） Claude Code 支持子代理（Subagent），你可以把复杂任务拆解，让不同的子代理并行处理，最后汇总结果。 这和 Codex 的委派层思想完全一致，都是为了保持主线逻辑干净，提升效率。 【如何让 Claude Code 更像 Codex 架构】 如果你想在 Claude Code 里复刻 Codex 的五层架构，可以这样做： Layer 1 记忆层：用 Claude.md 来定义全局配置和项目级规划。 Layer 2 知识层：在项目里新建 skill/ 目录，把常用脚本、模板和上下文知识放进去。 Layer 3 护栏层：通过编写自定义脚本或在 Claude.md 里明确安全规则，实现事前拦截和事后记录。 Layer 4 委派层：利用 Claude Code 的子代理功能，创建独立的代码评审、测试执行等子任务。 Layer 5 分发层：将整套配置（Claude.md + skill/ + 脚本）打包成一个项目模板，团队成员直接克隆使用即可。 ...展开