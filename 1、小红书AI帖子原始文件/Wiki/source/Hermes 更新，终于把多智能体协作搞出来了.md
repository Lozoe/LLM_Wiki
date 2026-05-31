# hermes 更新，终于把多agent协作搞出来了

## 核心内容

hermes 更新，终于把多agent协作搞出来了这两天我在看 hermes agent 的更新，并上手试了试。
	
最强大以及我觉得重要的功能，其实是 kanban（看板）。
	
它解决的，是：任务做一半中断了怎么办，换个角色继续怎么办，用户要插手怎么办，跑挂了之后怎么接着来。
	
很多人第一眼会把它看成一个和 delegate_task功能一样。
	
看完 release、文档和工具说明后，我的判断很直接：这两个东西不在一个层级。
	
delegate_task 更像一次同步分派。
	
kanban 更像一个真的能持续推进任务的工作队列，并且具有极其强大的作用。
	
如果你最近也在看 agent 系统，我真的建议你重点使用 hermes 这次的 kanban。

## 图文/视频要点

【图片内容转文字】
【第1张图片】
**1. 图片文字内容提取：**

青玉白露
05/09
hermes 这次更新，终于把多agent协作搞出来了！！
这两天我在看 hermes agent 的更新，并上手试了试。
最强大以及我觉得重要的功能，其实是 kanban（看板）。
它解决的，是：任务做一半中断了怎么办，换个角色继续怎么办，用户要插手怎么办，跑挂了之后怎么接着来。
很多人第一眼会把它看成一个和 delegate_task 功能一样。
看完 release、文档和工具说明后，我的判断很直接：这两个东西不在一个层级。
delegate_task 更像一次同步分派。

【第2张图片】
### 1. 图片文字内容提取

**顶部标题：**
kanban 更像一个真的能持续推进任务的工作队列，并且具有极其强大的作用。

**中间图表区域：**
*   右上角水印：青玉白露
*   主标题：delegate_task vs kanban
*   副标题：函数调用 vs 工作队列

**左侧图表 (delegate_task)：**
*   标题标签：delegate_task
*   图示文字：
    *   同步分派
    *   parent agent
    *   parent waits (旁边有时钟图标)
    *   当前回合
    *   subagent
    *   interrupted -> cancelled
*   底部标签：短推理 并行研究 摘要回收

**右侧图表 (kanban)：**
*   标题标签：kanban
*   图示文字：
    *   dispatcher
    *   持久化任务板
    *   任务卡 (方框内文字)
    *   SQLite task row
    *   heartbeat (旁边有心跳线图标)
    *   reclaim (旁边有手掌图标)
    *   retry (旁边有循环箭头图标)
    *   blocked (旁边有红点)
    *   worker
    *   fail (旁边有红叉)
    *   worker
    *   done (旁边有勾号)
*   底部标签：跨回合 跨角色 人类介入 审计轨迹

**下方正文区域：**
先说 `delegate_task` 到底在干嘛
它会拉起一个子 agent，给它独立上下文和独立终端，然后父 agent 等它返回结果。
关键点就在“等它返回”。
也就是说，这件事本质上还是当前回合里的一个函数调用。
它很适合这些场景：
*   当前 agent 需要子问题的推理结果

---

【第3张图片】
以下是针对该图片的详细分析：

### 1. 图片文字内容提取

*   想并行做几段研究，再把摘要收回来
*   中间过程太长，不想把所有工具输出都塞回主上下文

它有一个天然边界：它不耐打断，也不耐长流程。

用户发来一条新消息，或者会话被停掉，这次分派基本就结束了。

`kanban` 为什么完全是另一种东西
hermes 这次推出来的 kanban ，核心点不在“多开几个子 agent”。
它是把任务单独变成了一层可持久化的状态。
每个任务都会落到 SQLite 里。
谁接手了，做到哪一步，卡在什么地方，后来谁补了一条评论，任务有没有被重新认领，都会留下记录。
这就意味着它的运行方式已经变了。
简单说，流程更像这样：
1. 你先创建一个任务，指定给某个 profile。
2. dispatcher 去轮询任务板，发现有 ready 的任务就拉起对应 worker。

---

【第4张图片】
### 1. 图片文字内容提取

1. worker 干活时会持续 heartbeat，任务板知道它还活着。
2. 如果 worker 掉了、超时了、半路退出了，系统可以 reclaim、重试，或者自动 block。
3. 人也可以中途评论、解除阻塞、重新指派。
看到这里，你应该就能感觉到区别了。
delegate_task 解决的是“帮我想一下”。
kanban 解决的是“帮我把这件事推进到结束”。
这才是重点。

hermes Kanban Task Lifecycle - Process Flow
青玉白露

create task
user creates a task and assigns a profile

ready
dispatcher sees ready work on the board

running
worker starts and sends heartbeat
heartbeat per-task retries

timeout
crash
reclaim

retry / reclaim
another worker takes over after crash, timeout, or reclaim
reclaim zombie detection

new worker

need input

blocked
worker asks for human input or gets auto-blocked on incomplete exit
auto-block

unblock

done
task finishes with durable summary and audit trail

目标不是只会答对，而是把任务推进到收口

它比 `delegate_task` 好，好在哪
四个字来形容：更像团队。

---

【第5张图片】
### 1. 图片文字内容提取

**顶部标题与水印：**
更像团队，不像一次性分身
青玉白露

**图表内部文字（从左至右，从上至下）：**
*   **表头栏：**
    *   researcher（配有人物与放大镜图标）
    *   writer（配有人物与笔图标）
    *   人工复核（配有人物与眼睛图标）
    *   comments / summary / history
        *   worker 1 failed
        *   reclaim
        *   worker 2 done
*   **流程卡片（A -> B -> C -> D）：**
    *   **A：** 跨回合继续 (handoff)
        *   下方气泡：Reviewing initial findings
    *   **B：** 跨角色交接 (handoff)
        *   下方气泡：Drafting content
    *   **C：** 人类中途介入 (human-in-loop)
        *   下方气泡：Summary: Human input required for accuracy
    *   **D：** 审计轨迹可复盘 (audit trail)

**底部正文内容：**
kanban 已经更接近真实协作了。
任务在板上公开存在。
谁都能看到这张卡片现在是什么状态。
某个 researcher 做完一半，writer 可以继续接。
卡住了，人可以补评论。
第一次失败了，第二个 worker 还能继续跑。
这带来的变化非常实际。
第一，任务能跨回合活下来。
第二，任务能跨角色交接。
第三，任务能让人类在中途接手。

---

【第6张图片】
**1. 图片文字内容提取：**

第四，任务有审计轨迹，后面复盘时知道问题到底断在哪。
如果你只是让 agent 帮你查个资料，这些能力可能没那么重要。
可一旦你在使用工作流，或者多agent协作，那这个就是神器。
比如写作，可以拆分为灵感收集--灵感筛选--写作---审阅--重写--发布等等
说实话，我现在越来越不关心 agent 会不会讲出特别聪明的话。
我更关心的是，它到底能不能把一件事稳定做完。
尤其是我自己手里这些流程，不管是 openclaw、hermes，还是写作、发布、自动化的小工作流，真正卡住我的，往往不是模型答得不够漂亮。
卡住我的，是任务没有状态，交接没有记录，中断之后要从头捋。
这会直接影响等待时间，也会直接拉高返工次数。

【第7张图片】
**1. 图片文字内容提取：**

所以我看这次 hermes 的 kanban ，真正兴奋的点
不在“多 agent”这三个字。
而在于它终于开始把 agent 从“会帮你想”往“会帮你
推进任务”上推了一大步。
这一步很关键。
如果你最近也在看 agent 系统，我真的建议你重点
使用 hermes 这次的 kanban 。